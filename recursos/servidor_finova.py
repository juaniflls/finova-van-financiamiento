from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from pathlib import Path
from threading import Lock
from time import monotonic
import webbrowser
from actualizar_cotizaciones import actualizar

ROOT=Path(__file__).resolve().parent.parent
DEST=ROOT/'datos/cotizaciones_bccr.json'
LOCK=Lock()
ultima_consulta=-1e9
error_anterior=False
class Servidor(SimpleHTTPRequestHandler):
    def __init__(self,*args,**kwargs): super().__init__(*args,directory=str(ROOT),**kwargs)
    def do_GET(self):
        global ultima_consulta,error_anterior
        if self.path.split('?')[0]=='/datos/cotizaciones_bccr.json':
            with LOCK:
                if monotonic()-ultima_consulta>900:
                    ultima_consulta=monotonic()
                    try: actualizar(DEST); error_anterior=False
                    except (SystemExit,Exception): error_anterior=True
                if error_anterior:
                    self.send_error(503,'Fuente temporalmente no disponible'); return
        super().do_GET()
if __name__=='__main__':
    if not (ROOT/'index.html').is_file(): raise SystemExit('Genere index.html primero con el notebook.')
    servidor=ThreadingHTTPServer(('127.0.0.1',8765),Servidor)
    print('FINOVA: http://127.0.0.1:8765/index.html')
    webbrowser.open('http://127.0.0.1:8765/index.html')
    try: servidor.serve_forever()
    except KeyboardInterrupt: servidor.server_close()
