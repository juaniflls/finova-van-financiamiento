"""Ejecuta las celdas del notebook FINOVA y genera index.html localmente."""
import json
import os
from pathlib import Path

carpeta = Path(__file__).resolve().parent
notebook = carpeta / 'FINOVA_Generador.ipynb'
os.chdir(carpeta)
contexto = {'__name__': '__main__'}
for numero, celda in enumerate(json.loads(notebook.read_text(encoding='utf-8'))['cells'], 1):
    if celda['cell_type'] == 'code':
        exec(compile(''.join(celda['source']), f'{notebook.name}:celda{numero}', 'exec'), contexto)
assert (carpeta / 'index.html').is_file()
