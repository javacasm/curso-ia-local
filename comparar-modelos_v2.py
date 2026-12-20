#!/usr/bin/env python3
"""
Comparar modelos locales de Ollama en igualdad de condiciones.

Práctica del capítulo 4 del curso de IA local. Hace a cada modelo las
mismas cuatro preguntas en español, con el mismo contexto y la misma
temperatura, y guarda un informe en Markdown con:

- tamaño cargado y porcentaje en GPU (equivalente a «ollama ps»);
- velocidad de lectura de la pregunta y de escritura de la respuesta;
- si cada respuesta terminó o se cortó por el límite de tokens;
- las respuestas completas, para juzgar la calidad, no solo la velocidad.

Cambios de la v2, tras la primera prueba real (17/12/2026): qwen3:4b
gastó los 260 tokens en un borrador interno en inglés y no llegó a
responder. Para que la comparación sea justa, esta versión:

- usa la API de chat (/api/chat) con una instrucción de sistema que
  pide responder directamente en español, sin borradores internos;
- añade el interruptor «/no_think» a los modelos qwen3, además del
  «think: false» que ya enviaba la v1;
- sube el límite a 512 tokens por respuesta (configurable), porque
  260 también cortaba respuestas buenas del modelo de 8B;
- guarda por separado el «pensamiento» si el modelo lo devuelve, y
  avisa en el informe de qué respuestas se cortaron.

No descarga modelos: si falta alguno, dice el comando «ollama pull»
exacto y se detiene. Solo usa la biblioteca estándar de Python.

Uso:
    python3 comparar-modelos_v2.py
    python3 comparar-modelos_v2.py qwen3:8b qwen3:4b gemma3:4b
    python3 comparar-modelos_v2.py --max-tokens 260
"""

import argparse
import json
import os
import re
import statistics
import sys
import urllib.error
import urllib.request
from datetime import datetime

# Las cuatro preguntas de la sección 4.8: explicación, razonamiento,
# código y español con matices. Las mismas para todos los modelos.
PREGUNTAS = [
    (
        "Explicación",
        "Explica en español, para alguien que empieza, qué es la memoria "
        "VRAM de una tarjeta gráfica y por qué importa al ejecutar un "
        "modelo de IA en local. Máximo 150 palabras.",
    ),
    (
        "Razonamiento",
        "Un taller tiene 3 impresoras 3D. Cada una tarda 40 minutos en "
        "imprimir una pieza. Si hay que imprimir 10 piezas y las tres "
        "impresoras trabajan a la vez, ¿cuánto tiempo pasa hasta que "
        "están todas? Explica el razonamiento paso a paso.",
    ),
    (
        "Código",
        "Escribe una función en Python llamada «media» que reciba una "
        "lista de números y devuelva su media aritmética. Si la lista "
        "está vacía, debe devolver 0. Añade un ejemplo de uso.",
    ),
    (
        "Español con matices",
        "Explica la diferencia entre «quedar», «quedarse» y «quedar con "
        "alguien» en español, con un ejemplo de cada uno.",
    ),
]

# La misma instrucción para todos: respuesta directa, en español y sin
# mostrar el borrador interno. Es parte de las «mismas condiciones».
SISTEMA = (
    "Responde directamente en español, sin mostrar borradores internos "
    "ni explicar lo que vas a hacer. Sé claro y breve."
)

CONTEXTO = 4096       # el mismo para todos: comparación justa
MAX_TOKENS = 512      # en la v1 eran 260 y cortaban respuestas buenas
TEMPERATURA = 0.2     # baja: respuestas más estables entre modelos


def normalizar_host(host):
    host = host.strip().rstrip("/")
    if not host.startswith(("http://", "https://")):
        host = "http://" + host
    return host


def peticion(host, ruta, datos=None, timeout=600):
    """GET si datos es None; POST en caso contrario. Devuelve el JSON."""
    cuerpo = None
    cabeceras = {}
    if datos is not None:
        cuerpo = json.dumps(datos).encode("utf-8")
        cabeceras["Content-Type"] = "application/json"
    req = urllib.request.Request(host + ruta, data=cuerpo, headers=cabeceras)
    with urllib.request.urlopen(req, timeout=timeout) as respuesta:
        return json.loads(respuesta.read().decode("utf-8"))


def nombre_base(nombre):
    """«qwen3:8b» y «qwen3:8b:latest» son el mismo modelo."""
    return nombre[:-7] if nombre.endswith(":latest") else nombre


def modelos_instalados(host):
    datos = peticion(host, "/api/tags", timeout=15)
    return {nombre_base(m["name"]) for m in datos.get("models", [])}


def separar_pensamiento(texto, pensamiento):
    """Saca un bloque <think>…</think> del texto, si el modelo lo mete ahí."""
    if not texto:
        return "", pensamiento or ""
    m = re.search(r"<think>(.*?)</think>", texto, re.DOTALL)
    if m:
        pensamiento = (pensamiento or "") + m.group(1).strip()
        texto = (texto[:m.start()] + texto[m.end():]).strip()
    elif "<think>" in texto:  # se cortó dentro del pensamiento
        antes, _, dentro = texto.partition("<think>")
        pensamiento = (pensamiento or "") + dentro.strip()
        texto = antes.strip()
    return texto.strip(), (pensamiento or "").strip()


def generar(host, modelo, pregunta, max_tokens, keep_alive="5m"):
    """Una pregunta por la API de chat, sin «pensamiento» interno."""
    texto = pregunta
    if nombre_base(modelo).startswith("qwen3"):
        # Interruptor suave de Qwen3, además del «think: false» de abajo:
        # en la prueba real, el 4B lo necesitaba para responder directo.
        texto = pregunta + " /no_think"
    r = peticion(host, "/api/chat", {
        "model": modelo,
        "messages": [
            {"role": "system", "content": SISTEMA},
            {"role": "user", "content": texto},
        ],
        "stream": False,
        "think": False,  # sin «pensamiento» interno: misma regla para todos
        "keep_alive": keep_alive,
        "options": {
            "num_ctx": CONTEXTO,
            "num_predict": max_tokens,
            "temperature": TEMPERATURA,
            "seed": 42,
        },
    })
    mensaje = r.get("message") or {}
    respuesta, pensamiento = separar_pensamiento(
        mensaje.get("content") or "", mensaje.get("thinking") or "")
    return {
        "respuesta": respuesta,
        "pensamiento": pensamiento,
        "cortada": r.get("done_reason") == "length",
        "prompt_eval_count": r.get("prompt_eval_count"),
        "prompt_eval_duration": r.get("prompt_eval_duration"),
        "eval_count": r.get("eval_count"),
        "eval_duration": r.get("eval_duration"),
    }


def descargar(host, modelo):
    """Saca el modelo de la memoria para que el siguiente parta limpio."""
    try:
        peticion(host, "/api/generate",
                 {"model": modelo, "prompt": "", "keep_alive": 0},
                 timeout=60)
    except (urllib.error.URLError, TimeoutError):
        pass  # si no se puede descargar, Ollama lo hará solo al rato


def estado_cargado(host, modelo):
    """Equivalente a «ollama ps» para un modelo: tamaño y parte en GPU."""
    datos = peticion(host, "/api/ps", timeout=15)
    for m in datos.get("models", []):
        if nombre_base(m["name"]) == nombre_base(modelo):
            tam = m.get("size") or 0
            vram = m.get("size_vram") or 0
            return {
                "tam_gb": tam / 1e9,
                "gpu_pct": (100 * vram / tam) if tam else 0,
                "contexto": m.get("context_length"),
            }
    return {"tam_gb": 0, "gpu_pct": 0, "contexto": None}


def velocidad(cantidad, duracion_ns):
    if not cantidad or not duracion_ns:
        return 0.0
    return cantidad / (duracion_ns / 1e9)


def probar_modelo(host, modelo, max_tokens):
    print(f"\n=== {modelo} ===")
    print("Calentando (carga inicial, no cuenta en las medidas)…")
    generar(host, modelo, "Di solo: listo", max_tokens)
    estado = estado_cargado(host, modelo)
    print(f"Cargado: {estado['tam_gb']:.1f} GB, "
          f"{estado['gpu_pct']:.0f} % en GPU, "
          f"contexto {estado['contexto']}")

    resultados = []
    for titulo, pregunta in PREGUNTAS:
        print(f"Pregunta de {titulo.lower()}…", end=" ", flush=True)
        r = generar(host, modelo, pregunta, max_tokens)
        lectura = velocidad(r["prompt_eval_count"],
                            r["prompt_eval_duration"])
        escritura = velocidad(r["eval_count"], r["eval_duration"])
        avisos = []
        if r["cortada"]:
            avisos.append("cortada por el límite de tokens")
        if r["pensamiento"]:
            avisos.append("devolvió pensamiento interno")
        if not r["respuesta"]:
            avisos.append("sin respuesta final")
        print(f"lectura {lectura:.1f} tok/s, escritura {escritura:.1f} tok/s"
              + (f"  [{'; '.join(avisos)}]" if avisos else ""))
        resultados.append({
            "titulo": titulo,
            "pregunta": pregunta,
            "respuesta": r["respuesta"],
            "pensamiento": r["pensamiento"],
            "cortada": r["cortada"],
            "lectura": lectura,
            "escritura": escritura,
            "tokens": r["eval_count"] or 0,
        })

    descargar(host, modelo)
    return estado, resultados


def escribir_informe(ruta, datos, max_tokens):
    ahora = datetime.now().strftime("%d/%m/%Y %H:%M")
    lineas = [
        "# Comparación de modelos locales",
        "",
        f"Fecha: {ahora}. Contexto {CONTEXTO} tokens, temperatura "
        f"{TEMPERATURA}, máximo {max_tokens} tokens por respuesta, "
        "sin «pensamiento» interno y con la misma instrucción de "
        "responder directamente en español. Mismas preguntas para todos.",
        "",
        "| Modelo | Cargado | En GPU | Lectura mediana | "
        "Escritura mediana | Respuestas completas |",
        "|---|---:|---:|---:|---:|---:|",
    ]
    for modelo, estado, resultados in datos:
        lectura = statistics.median(r["lectura"] for r in resultados)
        escritura = statistics.median(r["escritura"] for r in resultados)
        completas = sum(1 for r in resultados
                        if r["respuesta"] and not r["cortada"])
        lineas.append(
            f"| `{modelo}` | {estado['tam_gb']:.1f} GB | "
            f"{estado['gpu_pct']:.0f} % | {lectura:.1f} tok/s | "
            f"{escritura:.1f} tok/s | {completas}/{len(resultados)} |"
        )
    lineas += [
        "",
        "> La velocidad no lo es todo: lee las respuestas y anota tu "
        "impresión de calidad (correcta, clara, inventa cosas, español "
        "natural) antes de decidir. Una respuesta «cortada» no es lo "
        "mismo que una respuesta mala: distingue las dos cosas.",
    ]
    for modelo, estado, resultados in datos:
        lineas += ["", f"## {modelo}", ""]
        for r in resultados:
            marca = " — cortada por el límite de tokens" if r["cortada"] else ""
            lineas += [
                f"### {r['titulo']} "
                f"(lectura {r['lectura']:.1f} tok/s, "
                f"escritura {r['escritura']:.1f} tok/s, "
                f"{r['tokens']} tokens{marca})",
                "",
                f"**Pregunta:** {r['pregunta']}",
                "",
                r["respuesta"] or "_(sin respuesta final)_",
                "",
            ]
            if r["pensamiento"]:
                lineas += [
                    "<details><summary>Pensamiento interno que devolvió "
                    "el modelo</summary>",
                    "",
                    r["pensamiento"],
                    "",
                    "</details>",
                    "",
                ]
    with open(ruta, "w", encoding="utf-8") as f:
        f.write("\n".join(lineas) + "\n")


def main():
    parser = argparse.ArgumentParser(
        description="Compara modelos de Ollama con las mismas preguntas.")
    parser.add_argument("modelos", nargs="*",
                        default=["qwen3:8b", "qwen3:4b"],
                        help="modelos a comparar "
                             "(por defecto: qwen3:8b qwen3:4b)")
    parser.add_argument("--salida", default="resultados-modelos.md",
                        help="fichero Markdown del informe")
    parser.add_argument("--max-tokens", type=int, default=MAX_TOKENS,
                        help="límite de tokens por respuesta "
                             f"(por defecto: {MAX_TOKENS})")
    parser.add_argument("--host",
                        default=os.environ.get("OLLAMA_HOST",
                                               "http://localhost:11434"),
                        help="dirección de Ollama")
    args = parser.parse_args()
    host = normalizar_host(args.host)

    try:
        instalados = modelos_instalados(host)
    except (urllib.error.URLError, TimeoutError):
        print(f"No consigo hablar con Ollama en {host}.")
        print("Comprueba que está en marcha con:  ollama list")
        return 1

    faltan = [m for m in args.modelos if nombre_base(m) not in instalados]
    if faltan:
        print("Faltan estos modelos. Descárgalos primero con:")
        for m in faltan:
            print(f"    ollama pull {m}")
        print("Y vuelve a ejecutar este script.")
        return 1

    print("Consejo: cierra Firefox, Bambu Studio y demás programas que "
          "ocupen VRAM, como vimos en el capítulo 3.")
    datos = []
    for modelo in args.modelos:
        estado, resultados = probar_modelo(host, modelo, args.max_tokens)
        datos.append((modelo, estado, resultados))

    escribir_informe(args.salida, datos, args.max_tokens)
    print(f"\nInforme guardado en {args.salida}")
    print("Ábrelo en Obsidian, lee las respuestas y dime qué modelo te "
          "convence más en cada pregunta: con eso montamos la tabla del "
          "capítulo 4.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
