from pathlib import Path
from datetime import datetime, timezone
import argparse, json, os, re, unicodedata
from urllib.request import Request, urlopen

OFICIAL='https://sdd.bccr.fi.cr/es/IndicadoresEconomicos/Inicio/Personalizado/2039?Cuadro=1015'
API='https://aster.astranexo.com/api/v1/exchange-rates/entities'

def normalizar(s):
    return ''.join(c for c in unicodedata.normalize('NFKD',str(s).lower()) if not unicodedata.combining(c))

def numero(v):
    s=re.sub(r'[^0-9.,-]','',str(v))
    if ',' in s and '.' in s:
        s=s.replace('.','').replace(',','.') if s.rfind(',')>s.rfind('.') else s.replace(',','')
    elif ',' in s: s=s.replace(',','.')
    return float(s)

def fecha(s):
    s=str(s or '')
    m=re.search(r'\d{4}-\d{2}-\d{2}',s)
    if m: return m.group()
    m=re.search(r'(\d{1,2})[/.-](\d{1,2})[/.-](\d{4})',s)
    if m: return f'{int(m[3]):04d}-{int(m[2]):02d}-{int(m[1]):02d}'
    return ''

def validar(filas):
    salida={}
    for r in filas:
        try:
            nombre=str(r['entidad']).strip(); compra=numero(r['compra']); venta=numero(r['venta']); dia=fecha(r.get('fecha'))
            if not nombre or not dia or not (0<compra<=venta<100000) or r.get('fallback'): continue
            datetime.strptime(dia,'%Y-%m-%d')
            if dia>datetime.now(timezone.utc).date().isoformat(): continue
            if normalizar(nombre) in ('bccr','banco central de costa rica'): continue
            salida[normalizar(nombre)]={'entidad':nombre,'compra':compra,'venta':venta,'fecha':dia,'tipo':str(r.get('tipo','')),'desactualizada':bool(r.get('desactualizada',False))}
        except (ValueError,TypeError,KeyError): continue
    if not salida: raise ValueError('No se encontraron cotizaciones por entidad con compra, venta y fecha válidas.')
    return sorted(salida.values(),key=lambda x:x['entidad'])

def desde_tablas(tablas):
    filas=[]
    for tabla in tablas:
        for i, encabezado in enumerate(tabla):
            h=[normalizar(v) for v in encabezado]
            def buscar(p): return next((j for j,v in enumerate(h) if p(v)),None)
            c=buscar(lambda v:'compra' in v); v=buscar(lambda v:'venta' in v); n=buscar(lambda v:any(x in v for x in ('entidad','intermediario','institucion','nombre'))); d=buscar(lambda v:any(x in v for x in ('fecha','actualizacion','vigencia')))
            if None in (c,v,n,d) or len({c,v,n,d})!=4: continue
            for row in tabla[i+1:]:
                if len(row)<=max(c,v,n,d): continue
                filas.append({'entidad':row[n],'compra':row[c],'venta':row[v],'fecha':row[d]})
            break
    return validar(filas)

def oficial_datos():
    from datetime import timedelta
    from urllib.parse import urlencode
    base='https://apim.bccr.fi.cr/SDDE/api/Bccr.GE.SDDE.IndicadoresSitioExterno'
    headers={'Origin':'https://sdd.bccr.fi.cr','Referer':'https://sdd.bccr.fi.cr/','Accept':'application/json, text/plain, */*','User-Agent':'FINOVA/1.0 (consulta publica de ventanilla)'}
    def obtener(url, h):
        with urlopen(Request(url,headers=h),timeout=25) as respuesta:
            return respuesta.read().decode('utf-8-sig')
    token=obtener(base+'.ServiciosUsuario.API/Token/GenereCSRF',headers).strip().strip('"')
    if not token or '.' not in token:
        raise ValueError('Token público de consulta no disponible.')
    dia=(datetime.now(timezone.utc)-timedelta(hours=6)).date().isoformat()
    consulta=base+'.GrupoVariables.API/CuadroPersonalizadoGrupoVariables/ObtenerDatosCuadroPersonalizado?'+urlencode({'idGrupoVariable':1015,'fechaAConsultar':dia})
    respuesta=json.loads(obtener(consulta,{**headers,'token_csrf':token}))
    datos=respuesta.get('datos') or {}
    if not respuesta.get('estado') or not isinstance(datos.get('indicadores'),list):
        raise ValueError('El cuadro de ventanilla no está disponible.')
    filas=[]
    grupo=''
    for fila in datos['indicadores']:
        if not isinstance(fila,list):
            continue
        celdas=[' '.join(str(c.get('valorEspanol') or '').split()) if isinstance(c,dict) else '' for c in fila]
        if len(celdas)==1:
            grupo=celdas[0]
        elif len(celdas)>=5:
            filas.append({'entidad':celdas[0],'compra':celdas[1],'venta':celdas[2],'fecha':celdas[4],'tipo':grupo})
    return validar(filas)

def oficial():
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        browser=p.chromium.launch(headless=True)
        try:
            page=browser.new_page(locale='es-CR')
            response=page.goto(OFICIAL,wait_until='domcontentloaded',timeout=45000)
            if not response or response.status>=400: raise RuntimeError('El BCCR no respondió correctamente.')
            page.wait_for_function("""() => [...document.querySelectorAll('table')].some(t => /compra/i.test(t.innerText) && /venta/i.test(t.innerText) && t.querySelectorAll('tr').length>3)""",timeout=30000)
            tablas=[]
            for frame in page.frames:
                tablas.extend(frame.locator('table').evaluate_all("ts=>ts.map(t=>[...t.rows].map(r=>[...r.cells].map(c=>c.innerText.trim())))"))
            return desde_tablas(tablas)
        finally: browser.close()

def aster():
    key=os.environ.get('ASTER_API_KEY','').strip()
    if not key: raise RuntimeError('No se configuró ASTER_API_KEY.')
    req=Request(API,headers={'Authorization':'Bearer '+key,'Accept':'application/json'})
    with urlopen(req,timeout=30) as r: j=json.load(r)
    if j.get('success') is not True: raise ValueError('Respuesta sin éxito.')
    data=j['data']; rows=data if isinstance(data,list) else data.get('entities',[])
    return validar([{'entidad':r.get('entity'),'compra':r.get('buy'),'venta':r.get('sell'),'fecha':r.get('date'),'tipo':r.get('type',''),'fallback':r.get('fallback'),'desactualizada':r.get('stale')} for r in rows])

def actualizar(destino):
    errores=[]
    for nombre,func,url in [('BCCR · ventanilla (SDDE)',oficial_datos,OFICIAL),('BCCR · ventanilla',oficial,OFICIAL),('Aster · ventanilla',aster,API)]:
        try:
            filas=func(); obj={'esquema':'finova-bancos-1','moneda':'USD','contramoneda':'CRC','fuente':nombre,'url':url,'consultado':datetime.now(timezone.utc).isoformat(),'cotizaciones':filas}
            destino.parent.mkdir(parents=True,exist_ok=True); temporal=destino.with_suffix('.tmp'); temporal.write_text(json.dumps(obj,ensure_ascii=False,indent=2),encoding='utf-8'); temporal.replace(destino)
            print(f'{len(filas)} entidades · {nombre}'); return
        except Exception as e: errores.append(f'{nombre}: {type(e).__name__}')
    raise SystemExit('Sin actualización; se conserva el último archivo si existe. '+'; '.join(errores))

if __name__=='__main__':
    parser=argparse.ArgumentParser(); parser.add_argument('--salida',type=Path,default=Path('datos/cotizaciones_bccr.json')); args=parser.parse_args(); actualizar(args.salida)
