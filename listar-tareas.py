#!/usr/bin/env python3
"""Lista las tareas anotadas en los Markdown del curso.

Convención: un callout de Obsidian > [!todo] descripción en cualquier
capítulo (también vale <!-- TAREA: descripción -->). Este script los recoge.
Uso: python3 listar-tareas.py
"""
import pathlib, re
for f in sorted(pathlib.Path('.').glob('*.md')):
    if f.name.startswith('README'):
        continue  # sus ejemplos no son tareas
    for n, linea in enumerate(f.read_text(encoding='utf-8').splitlines(), 1):
        m = re.search(r'<!--\s*TAREA:\s*(.*?)-->', linea) or re.search(r'>\s*\[!todo\]\s*(.*)', linea, re.I)
        if m:
            print(f"{f.name}:{n}: {m.group(1).strip()}")
