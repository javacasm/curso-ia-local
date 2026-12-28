#!/usr/bin/env python3
"""Traduce un .srt con un modelo local de Ollama, conservando marcas."""
import sys, json, urllib.request
entrada, salida = sys.argv[1], sys.argv[2]
modelo = sys.argv[sys.argv.index('--modelo')+1] if '--modelo' in sys.argv else 'qwen3:8b'
bloques = open(entrada, encoding='utf-8').read().strip().split('\n\n')
resultado = []
for bloque in bloques:
    lineas = bloque.splitlines()
    if len(lineas) < 3:
        resultado.append(bloque); continue
    texto = ' '.join(lineas[2:])
    peticion = json.dumps({"model": modelo, "stream": False,
        "prompt": f"Traduce al español, solo la traducción, sin explicaciones:\n{texto}"}).encode()
    req = urllib.request.Request('http://localhost:11434/api/generate', data=peticion,
                                 headers={'Content-Type': 'application/json'})
    traduccion = json.load(urllib.request.urlopen(req))['response'].strip()
    resultado.append('\n'.join(lineas[:2] + [traduccion]))
open(salida, 'w', encoding='utf-8').write('\n\n'.join(resultado) + '\n')
print(f'{len(bloques)} bloques traducidos a {salida}')
