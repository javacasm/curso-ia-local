#!/usr/bin/env python3
"""Genera el PDF del curso «Asistente/agente con IA local» desde los Markdown.

Uso (con el entorno que tenga markdown + weasyprint):
    python generar-pdf-curso.py

Descubre los capítulos capitulo-*.md de esta carpeta, en orden, más el
glosario, y escribe curso-ia-local.pdf junto a este script, usando
plantilla-pdf-curso.css. Los nombres no llevan versión: la lleva git.

Convenciones de cajas según el lenguaje del bloque de código en Markdown:
    ```bash / ```sh / ```powershell  -> caja azul oscuro «Comando»
    ```python / ```js / ```json ...  -> caja azul claro «Código»
    ```text                          -> caja gris azulada «Ejemplo»
    > Idea clave: ...                -> caja celeste «Idea clave»
    > Ojo: ... / > Precaución: ...   -> caja ámbar «Aviso»
"""
import re
import sys
import unicodedata
from pathlib import Path

import markdown
from weasyprint import HTML

BASE = Path(__file__).resolve().parent
CSS = BASE / "plantilla-pdf-curso.css"
SALIDA = BASE / "curso-ia-local.pdf"

# (archivo Markdown, clase extra opcional): capítulos en orden + glosario
CAPITULOS = [(p.name, "") for p in sorted(BASE.glob("capitulo-*.md"))]
CAPITULOS.append(("glosario-curso-ia-local.md", "glossary"))

COMANDOS = {"bash", "sh", "shell", "powershell", "ps1", "console", "terminal"}
CODIGO = {"python", "py", "javascript", "js", "typescript", "ts", "json",
          "yaml", "yml", "html", "css", "c", "cpp", "java"}


def cajas_de_codigo(html: str) -> str:
    def reemplazo(m: re.Match) -> str:
        lenguaje = (m.group(1) or "text").lower()
        contenido = m.group(2)
        if lenguaje in COMANDOS:
            clase, etiqueta = "command", "Comando · terminal"
        elif lenguaje in CODIGO:
            clase, etiqueta = "code", f"Código · {lenguaje}"
        else:
            clase, etiqueta = "example", "Ejemplo"
        return (f'<div class="box {clase}"><div class="box-label">{etiqueta}</div>'
                f"<pre><code>{contenido}</code></pre></div>")

    return re.sub(
        r'<pre><code(?: class="language-([\w-]+)")?>(.*?)</code></pre>',
        reemplazo, html, flags=re.S)


def cajas_de_cita(html: str) -> str:
    def reemplazo(m: re.Match) -> str:
        interior = m.group(1)
        texto = re.sub(r"<[^>]+>", "", interior).strip().lower()
        if texto.startswith(("ojo", "precaución", "precaucion", "aviso", "cuidado")):
            clase, etiqueta = "warning", "Aviso"
        else:
            clase, etiqueta = "key", "Idea clave"
        return (f'<div class="box {clase}"><div class="box-label">{etiqueta}</div>'
                f"{interior}</div>")

    return re.sub(r"<blockquote>(.*?)</blockquote>", reemplazo, html, flags=re.S)


def pestanas_so_pdf(html):
    nombres={"linux":"En Linux","windows":"En Windows","macos":"En macOS"}
    html=re.sub(r"<p>::: (linux|windows|macos)</p>",lambda m:f"<h4>{nombres[m.group(1)]}</h4>",html)
    return html.replace("<p>:::</p>","")

def convertir(md_texto: str) -> str:
    html = markdown.markdown(
        md_texto, extensions=["tables", "fenced_code", "sane_lists"])
    return pestanas_so_pdf(cajas_de_cita(cajas_de_codigo(html)))


def slug(texto):
    texto=unicodedata.normalize('NFKD',texto).encode('ascii','ignore').decode().lower()
    return 'glosario-'+re.sub(r'[^a-z0-9]+','-',texto).strip('-')

def terminos_glosario():
    texto=(BASE/'glosario-curso-ia-local.md').read_text(encoding='utf-8')
    terminos=[]
    for m in re.finditer(r'^\| \*\*(.+?)\*\* \|',texto,re.M):
        nombre=m.group(1).strip(); limpio=re.sub(r'\s*\(.*?\)','',nombre).strip()
        if len(limpio)>=3: terminos.append((limpio,slug(nombre)))
    return sorted(terminos,key=lambda x:-len(x[0]))

def enlazar_glosario(html,terminos):
    usados=set(); partes=re.split(r'(<[^>]+>)',html); dentro=0
    for i,parte in enumerate(partes):
        if parte.startswith('<'):
            if re.match(r'<(pre|code|a|h[1-6])\b',parte): dentro+=1
            if re.match(r'</(pre|code|a|h[1-6])>',parte): dentro=max(0,dentro-1)
            continue
        if dentro: continue
        for termino,ancla in terminos:
            if ancla in usados: continue
            m=re.search(r'(?<![\wáéíóúñ])'+re.escape(termino)+r'(?![\wáéíóúñ])',parte,re.I)
            if m:
                parte=parte[:m.start()]+f'<a class="glossary-link" href="#{ancla}">{m.group(0)}</a>'+parte[m.end():];usados.add(ancla)
        partes[i]=parte
    return ''.join(partes)

def anclas_glosario(html):
    return re.sub(r'<strong>(.+?)</strong>',lambda m:f'<strong id="{slug(re.sub("<[^>]+>","",m.group(1)))}">{m.group(1)}</strong>',html)

PORTADA = """
<section class="cover">
  <div class="kicker">Curso práctico</div>
  <h1>Asistente/agente<br>con IA local</h1>
  <div class="subtitle">Monta tu propio asistente de inteligencia artificial en tu
  ordenador, paso a paso, sin enviar tus datos fuera de casa.</div>
  <div class="rule"></div>
  <div class="meta">
    Nivel inicial muy, muy bajo: no se da nada por sabido.<br>
    Linux, Windows y macOS · Glosario incluido
  </div>
  <div class="badge">Versión 0.4.44 · Documento en construcción · Capítulos 0–5 y glosario</div>
</section>
"""

INDICE = """
<section class="toc">
  <h1>Índice</h1>
  <ul>
    <li><span class="num">0</span> Antes de empezar, sin miedo <span class="pct">100 %</span></li>
    <li><span class="num">1</span> Posibles usos de un asistente/agente con IA local <span class="pct">100 %</span></li>
    <li><span class="num">2</span> Hardware necesario y cómo identificar el que tenemos <span class="pct">100 %</span></li>
    <li><span class="num">3</span> Instalación base desde cero <span class="pct">100 %</span></li>
    <li><span class="num">4</span> Elegir modelos <span class="pct">100 %</span></li>
    <li><span class="num">5</span> Interfaz de chat local <span class="pct">100 %</span></li>
    <li class="pending"><span class="num">6</span> Trabajar con nuestros documentos (RAG) <span class="pct">0 %</span></li>
    <li class="pending"><span class="num">7</span> Herramientas y agentes <span class="pct">0 %</span></li>
    <li class="pending"><span class="num">8</span> Asistente personal <span class="pct">0 %</span></li>
    <li class="pending"><span class="num">9</span> Programación asistida en local <span class="pct">0 %</span></li>
    <li class="pending"><span class="num">10</span> Domótica con Home Assistant <span class="pct">0 %</span></li>
    <li class="pending"><span class="num">11</span> Desarrollo de aplicaciones con IA local <span class="pct">0 %</span></li>
    <li class="pending"><span class="num">12</span> Servidor doméstico y acceso en red local <span class="pct">0 %</span></li>
    <li class="pending"><span class="num">13</span> Seguridad, privacidad y mantenimiento <span class="pct">0 %</span></li>
    <li class="pending"><span class="num">14</span> Ampliación híbrida con APIs externas <span class="pct">0 %</span></li>
    <li class="pending"><span class="num">15</span> Proyecto final <span class="pct">0 %</span></li>
    <li><span class="num">A</span> Glosario <span class="pct">en crecimiento</span></li>
  </ul>
  <p>El porcentaje indica la completación de redacción de cada capítulo: 6 de 16
  capítulos redactados (38 % del libro). Los capítulos en gris aún están por redactar.
  Versión del libro: 0.4.44. Será 0.9 cuando estén redactados todos los capítulos
  y 1.0 tras la revisión completa.</p>
</section>
"""


def main() -> int:
    partes = [PORTADA, INDICE]
    terminos = terminos_glosario()
    for nombre, clase_extra in CAPITULOS:
        ruta = BASE / nombre
        if not ruta.exists():
            print(f"Falta {nombre}", file=sys.stderr)
            return 1
        html = convertir(ruta.read_text(encoding="utf-8"))
        html = anclas_glosario(html) if clase_extra == "glossary" else enlazar_glosario(html, terminos)
        partes.append(f'<section class="chapter {clase_extra}">{html}</section>')

    documento = (
        '<!DOCTYPE html><html lang="es"><head><meta charset="utf-8">'
        "<title>Asistente/agente con IA local</title>"
        f"<style>{CSS.read_text(encoding='utf-8')}</style></head>"
        f"<body>{''.join(partes)}</body></html>")

    HTML(string=documento, base_url=str(BASE)).write_pdf(SALIDA)
    print(f"PDF generado: {SALIDA} ({SALIDA.stat().st_size // 1024} KB)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
