#!/usr/bin/env python3
"""Revisa un curso en Markdown con un modelo local de Ollama, documento a documento."""
import pathlib, sys, json, urllib.request

carpeta = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else '.')
modelo = sys.argv[2] if len(sys.argv) > 2 else 'qwen3:8b'
imagenes = sorted(str(p.relative_to(carpeta)) for p in carpeta.rglob('*')
                  if p.suffix.lower() in ('.png', '.jpg', '.jpeg', '.webp', '.svg', '.gif'))
PROMPT = """Eres un revisor de cursos técnicos. Analiza el documento que te paso
de un curso en español, escrito en Markdown.

Devuelve solo estas secciones, en este orden:
1. Resumen en dos frases: qué enseña y a quién.
2. Enlaces internos rotos o que apuntan a ficheros que no existen.
3. Imágenes referenciadas que no constan en la lista de imágenes.
4. Afirmaciones sin fecha que puedan haber caducado.
5. Términos técnicos usados sin explicar antes.
6. Si el documento es mínimo (menos de 300 palabras o solo un título):
   dilo y propón fusionarlo, moverlo a borradores o desarrollarlo.
7. Una sola mejora prioritaria.

Reglas: no inventes enlaces ni cifras; si algo no consta, escribe
«no consta». Cita la línea exacta de cada problema. Sé breve.

Lista de imágenes existentes:
{imagenes}

Documento:
{documento}"""

salida = carpeta / 'revision-local.md'
with salida.open('w', encoding='utf-8') as informe:
    for doc in sorted(carpeta.rglob('*.md')):
        if doc == salida:
            continue
        print('Revisando', doc.relative_to(carpeta))
        peticion = json.dumps({"model": modelo, "stream": False,
            "prompt": PROMPT.format(imagenes='\n'.join(imagenes),
                                    documento=doc.read_text(encoding='utf-8', errors='ignore'))}).encode()
        req = urllib.request.Request('http://localhost:11434/api/generate', data=peticion,
                                     headers={'Content-Type': 'application/json'})
        respuesta = json.load(urllib.request.urlopen(req))['response']
        informe.write(f"\n## {doc.relative_to(carpeta)}\n\n{respuesta}\n")
print('Informe en', salida)
