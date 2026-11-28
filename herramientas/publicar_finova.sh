#!/usr/bin/env bash
set -euo pipefail
REPO='https://github.com/juaniflls/finova-van-financiamiento.git'
ORIGEN="${1:-}"
if [[ -z "$ORIGEN" ]]; then
  ORIGEN="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
fi
if [[ ! -e "$ORIGEN" ]]; then echo "No existe: $ORIGEN" >&2; exit 1; fi
TRABAJO="$(mktemp -d "${TMPDIR:-/tmp}/finova-publicacion.XXXXXX")"
trap 'echo "Carpeta de trabajo conservada: $TRABAJO"' EXIT
mkdir -p "$TRABAJO/paquete"
python3 - "$ORIGEN" "$TRABAJO/paquete" <<'PY'
import pathlib,sys,zipfile,shutil
src=pathlib.Path(sys.argv[1]).resolve(); dst=pathlib.Path(sys.argv[2]).resolve()
if src.is_file():
    with zipfile.ZipFile(src) as z:
        for member in z.infolist():
            path=pathlib.PurePosixPath(member.filename)
            if path.is_absolute() or '..' in path.parts: raise SystemExit('ZIP con ruta insegura')
            if any(part in {'.git','__MACOSX','.ipynb_checkpoints','.DS_Store','__pycache__'} or part.startswith('._') for part in path.parts): continue
            if member.is_dir(): continue
            target=dst.joinpath(*path.parts); target.parent.mkdir(parents=True,exist_ok=True);target.write_bytes(z.read(member))
else:
    shutil.copytree(src,dst,dirs_exist_ok=True,ignore=shutil.ignore_patterns('.git','__MACOSX','.ipynb_checkpoints','.DS_Store','__pycache__','._*','.env','.env.*'))
PY
if [[ -f "$TRABAJO/paquete/FINOVA_Generador.ipynb" ]]; then PAQUETE="$TRABAJO/paquete"; else PAQUETE="$(find "$TRABAJO/paquete" -name FINOVA_Generador.ipynb -type f -print -quit | xargs -I{} dirname '{}')"; fi
[[ -f "$PAQUETE/README.md" && -f "$PAQUETE/.github/workflows/pages.yml" && -f "$PAQUETE/.github/workflows/cotizaciones.yml" ]] || { echo 'Paquete incompleto' >&2; exit 1; }
# gh puede configurar credenciales de Git si ya hay una sesión activa.
if command -v gh >/dev/null && gh auth status >/dev/null 2>&1; then gh auth setup-git; fi
git clone --branch main --single-branch "$REPO" "$TRABAJO/repositorio"
python3 - "$PAQUETE" "$TRABAJO/repositorio" <<'PY'
import pathlib,sys,shutil
src,dst=map(pathlib.Path,sys.argv[1:]); permitidos=['README.md','CHANGELOG.md','.gitattributes','LICENSE','SECURITY.md','CONTRIBUTING.md','PRIVACIDAD.md','.gitignore','FINOVA_Generador.ipynb','generar.py','index.html','recursos','demostraciones','docs','manual','herramientas','.github']
for name in permitidos:
    s=src/name; t=dst/name
    if s.is_dir():
        shutil.copytree(s,t,dirs_exist_ok=True,ignore=shutil.ignore_patterns('.git','.DS_Store','__MACOSX','__pycache__','.ipynb_checkpoints','._*','.env','.env.*','incidencias'))
    elif s.is_file(): shutil.copy2(s,t)
PY
cd "$TRABAJO/repositorio"
python3 generar.py
# Stage only the release paths. Existing archive and history remain intact.
git add -- README.md LICENSE SECURITY.md CONTRIBUTING.md PRIVACIDAD.md .gitignore FINOVA_Generador.ipynb generar.py index.html recursos demostraciones docs manual herramientas .github/workflows/pages.yml .github/workflows/cotizaciones.yml
for f in CHANGELOG.md .gitattributes .github/workflows/release.yml; do [[ ! -f "$f" ]] || git add -- "$f"; done
if git diff --cached --quiet; then echo 'No hay cambios nuevos.'; exit 0; fi
git --no-pager diff --cached --stat
printf '\n¿Confirmar commit y push al repositorio público (main)? [s/N] '
read -r respuesta
case "$respuesta" in s|S|si|SI|sí|SÍ) ;; *) echo 'Publicación cancelada; no se realizó push.'; exit 0;; esac
git commit -m 'FINOVA: plataforma empresarial, documentación y GitHub Pages'
git push origin main
printf '\nPublicación del código completada. En Settings > Pages seleccione GitHub Actions.\nLuego revise Actions y ejecute los dos flujos si corresponde.\n'
