#!/usr/bin/env python3
"""Lista las tareas anotadas en los Markdown del curso.

Convención: una línea con <!-- TAREA: descripción --> en cualquier
capítulo. No se ve en el PDF ni en la web; este script las recoge.
Uso: python3 listar-tareas.py
"""
import pathlib, re
for f in sorted(pathlib.Path('.').glob('*.md')):
    for n, linea in enumerate(f.read_text(encoding='utf-8').splitlines(), 1):
        m = re.search(r'<!--\s*TAREA:\s*(.*?)-->', linea)
        if m:
            print(f"{f.name}:{n}: {m.group(1).strip()}")
