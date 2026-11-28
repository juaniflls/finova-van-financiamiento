# Publicación de FINOVA

Repositorio: https://github.com/juaniflls/finova-van-financiamiento — rama `main`.
Dirección pública: https://juaniflls.github.io/finova-van-financiamiento/.

## 1. Publicación estática

1. Suba el paquete completo preservando el historial del repositorio. Use `herramientas/publicar_finova.sh` si desea una actualización desde Terminal. El script clona el remoto en una carpeta temporal, superpone el paquete sin borrar otros archivos, muestra los cambios y solicita confirmación antes de hacer commit y push. No fuerza el push.
2. En GitHub, abra **Settings → Pages → Build and deployment → Source → GitHub Actions**. No seleccione publicación desde una rama para este flujo personalizado.
3. En **Actions**, abra **Publicar FINOVA en GitHub Pages** y ejecute **Run workflow** en `main` si el primer push no inició el despliegue. El workflow genera la aplicación con Python, prepara `_site` con los recursos públicos y despliega un artefacto estático.
4. Abra la dirección publicada y compruebe importar un Excel de demostración, calcular VAN, Solver y exportar.

## 2. Cotizaciones bancarias

La acción independiente **Actualizar cotizaciones de Costa Rica** se programa cada cuatro horas (UTC) y puede iniciarse manualmente. Requiere Actions habilitado y permiso de escritura del token del workflow sobre `main`. Si la protección de rama impide el push, no lo fuerce: adapte la política de actualización de datos o utilice una rama de datos específica y cambie la URL del lector.

El extractor consulta primero el servicio público SDDE del BCCR; Playwright queda como respaldo. La consulta real del 28 de noviembre de 2026 recuperó 37 entidades. De forma opcional, si dispone de acceso autorizado a Aster, configure `ASTER_API_KEY` en **Settings → Secrets and variables → Actions → New repository secret**. No introduzca esta clave en el notebook o el navegador. El respaldo autenticado no ha sido validado. Una acción verde de Pages no demuestra por sí sola que las cotizaciones estén disponibles.

El archivo `datos/cotizaciones_bccr.json` solo se actualiza con datos válidos y fechados. FINOVA, en el dominio `juaniflls.github.io`, lee la copia pública de `main` por una URL raw. Esto evita depender de un nuevo despliegue de Pages tras cada actualización automática (los commits del `GITHUB_TOKEN` no disparan otro workflow de Pages). Si falla la extracción, el workflow conserva la última copia; la interfaz indica antigüedad de los registros. Si nunca hubo una consulta válida, se muestra la indisponibilidad. No se distribuye una tabla simulada como real.

Para probar localmente con conexión a Internet:

```bash
python3 -m pip install playwright
python3 -m playwright install chromium
python3 generar.py
python3 recursos/servidor_finova.py
```

El servidor escucha en `127.0.0.1:8765`, no en Internet. Para obtener solo un archivo de datos: `python3 recursos/actualizar_cotizaciones.py`.

## 3. Social Preview

En **Settings → General → Social preview**, cargue `docs/marca/social-preview.jpg` (1280 × 640, menos de 1 MB). La portada de máxima calidad ya está enlazada en README. El script `herramientas/generar_portada.py` reproduce la composición desde la captura original y el SVG de FINOVA; necesita Pillow, NumPy y CairoSVG.

Referencias oficiales: https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site y https://docs.github.com/en/pages/getting-started-with-github-pages/using-custom-workflows-with-github-pages.
