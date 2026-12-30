#!/usr/bin/env python3
"""Genera la versión web del curso en docs/index.html (GitHub Pages).

Lee los capitulo-*.md y el glosario, y produce una sola página con
barra lateral de contenidos, popup del glosario y navegación.
Uso: python3 generar-web.py   (necesita el paquete markdown)
"""
import html
import json
import re
from pathlib import Path

import markdown

BASE = Path(__file__).resolve().parent
SALIDA = BASE / "docs" / "index.html"


def slug(texto: str) -> str:
    texto = texto.lower()
    for a, b in zip("áéíóúñü", "aeiounu"):
        texto = texto.replace(a, b)
    return re.sub(r"[^a-z0-9]+", "-", texto).strip("-")


def terminos_glosario():
    """Devuelve {término: (definición_html, url_ampliación)}."""
    terminos = {}
    for linea in (BASE / "glosario-curso-ia-local.md").read_text(encoding="utf-8").splitlines():
        m = re.match(r"\| \*\*(.+?)\*\* \| (.+?) \|", linea)
        if not m:
            continue
        termino, definicion = m.group(1), m.group(2)
        url = ""
        enlace = re.search(r"\[↗\]\((https?://[^)]+)\)", definicion)
        if enlace:
            url = enlace.group(1)
            definicion = definicion[: enlace.start()].strip()
        definicion_html = markdown.markdown(definicion).strip()
        definicion_html = re.sub(r"^<p>|</p>$", "", definicion_html)
        terminos[termino] = (definicion_html, url)
    return terminos


def enlazar_terminos(html_texto: str, terminos) -> str:
    """Marca la primera aparición de cada término por capítulo para el popup."""
    usados = set()
    # No tocar código, enlaces ni títulos: se procesa solo texto entre etiquetas
    # fuera de pre/code/a/h1-h3.
    partes = re.split(r"(<[^>]+>)", html_texto)
    profundidad_prohibida = 0
    orden = sorted(terminos, key=len, reverse=True)
    patron = re.compile(
        r"\b(" + "|".join(re.escape(t.split(" / ")[0].split(" (")[0]) for t in orden) + r")\b",
        re.IGNORECASE,
    )
    mapa = {t.split(" / ")[0].split(" (")[0].lower(): t for t in orden}

    def reemplazo(m):
        clave = mapa[m.group(1).lower()]
        if clave in usados:
            return m.group(0)
        usados.add(clave)
        return f'<button class="termino" data-termino="{html.escape(clave, quote=True)}">{m.group(0)}</button>'

    salida = []
    for parte in partes:
        if parte.startswith("<"):
            etiqueta = re.match(r"</?(\w+)", parte)
            nombre = etiqueta.group(1).lower() if etiqueta else ""
            if nombre in ("pre", "code", "a", "h1", "h2", "h3"):
                if parte.startswith("</"):
                    profundidad_prohibida = max(0, profundidad_prohibida - 1)
                elif not parte.endswith("/>"):
                    profundidad_prohibida += 1
            salida.append(parte)
        elif profundidad_prohibida == 0 and parte.strip():
            salida.append(patron.sub(reemplazo, parte))
        else:
            salida.append(parte)
    return "".join(salida)


def cajas(html_texto: str) -> str:
    """Aplica las cajas de colores como en el PDF."""
    def caja_comando(m):
        clase = "comando" if m.group(1) in ("bash", "sh", "shell", "powershell") else (
            "ejemplo" if m.group(1) == "text" else "codigo")
        return f'<pre class="caja {clase}"><code>{m.group(2)}</code></pre>'
    html_texto = re.sub(
        r'<pre><code class="language-(\w+)">(.*?)</code></pre>',
        caja_comando, html_texto, flags=re.S)
    html_texto = re.sub(
        r"<blockquote>\s*<p>(Idea clave:|Ojo:|Precaución:)",
        lambda m: f'<blockquote class="caja {"idea" if m.group(1).startswith("Idea") else "aviso"}"><p><strong>{m.group(1)}</strong>',
        html_texto)
    return html_texto


def pestanas_so(html_texto):
    patron=re.compile(r"<p>::: (linux|windows|macos)</p>(.*?)<p>:::</p>",re.S)
    bloques=list(patron.finditer(html_texto))
    if not bloques: return html_texto
    # agrupar consecutivos
    grupos=[]; actual=[bloques[0]]
    for b in bloques[1:]:
        if html_texto[actual[-1].end():b.start()].strip()=="": actual.append(b)
        else: grupos.append(actual); actual=[b]
    grupos.append(actual)
    nombres={"linux":"Linux","windows":"Windows","macos":"macOS"}
    for grupo in reversed(grupos):
        botones="".join(f'<button class="pestana-so" data-so="{b.group(1)}">{nombres[b.group(1)]}</button>' for b in grupo)
        paneles="".join(f'<div class="panel-so" data-so="{b.group(1)}">{b.group(2)}</div>' for b in grupo)
        html_texto=html_texto[:grupo[0].start()]+f'<div class="pestanas-so"><div class="barra-so">{botones}</div>{paneles}</div>'+html_texto[grupo[-1].end():]
    return html_texto


def main():
    terminos = terminos_glosario()
    capitulos = sorted(BASE.glob("capitulo-*.md")) + [BASE / "glosario-curso-ia-local.md"]
    nav, cuerpo = [], []
    for ruta in capitulos:
        texto = ruta.read_text(encoding="utf-8")
        titulo = re.search(r"^# (.+)$", texto, re.M).group(1)
        id_cap = slug(titulo)
        html_cap = markdown.markdown(texto, extensions=["tables", "fenced_code"])
        html_cap = pestanas_so(cajas(html_cap))
        # Anclas en títulos de sección para la barra lateral
        secciones = []
        def ancla(m):
            titulo_html = m.group(2)
            texto_titulo = re.sub(r"<[^>]+>", "", titulo_html)
            nivel = "basico"
            for sufijo, nombre in ((" · Exprés", "expres"), (" · Medio", "medio"), (" · Profundiza", "profundiza")):
                if texto_titulo.endswith(sufijo):
                    nivel = nombre
                    texto_titulo = texto_titulo[: -len(sufijo)]
                    titulo_html = titulo_html[: -len(sufijo)] + f' <span class="pastilla {nombre}">{sufijo[3:]}</span>'
                    break
            id_sec = id_cap + "--" + slug(texto_titulo)
            secciones.append((int(m.group(1)), id_sec, texto_titulo, nivel))
            return f'<h{m.group(1)} id="{id_sec}" data-nivel="{nivel}">{titulo_html}</h{m.group(1)}>'
        html_cap = re.sub(r"<h([123])>(.*?)</h\1>", ancla, html_cap)
        if "glosario" not in ruta.name:
            html_cap = enlazar_terminos(html_cap, terminos)
        nav.append((id_cap, titulo, secciones[1:]))
        html_cap=html_cap.replace('src="images/','src="https://raw.githubusercontent.com/javacasm/curso-ia-local/main/images/')
        cuerpo.append(f'<section class="capitulo" id="{id_cap}">{html_cap}</section>')

    nav_html = []
    for id_cap, titulo, secciones in nav:
        # Árbol de dos niveles: secciones (h2) con sus subsecciones (h3)
        rango = {"expres": 0, "basico": 1, "medio": 2, "profundiza": 3}
        items, i = [], 0
        while i < len(secciones):
            nivel, id_sec, tit_sec, nivel_lectura = secciones[i]
            subs = []
            i += 1
            while i < len(secciones) and secciones[i][0] == 3:
                subs.append(secciones[i]); i += 1
            def efectivo(niv_sub):
                return niv_sub if rango[niv_sub] > rango[nivel_lectura] else nivel_lectura
            pastilla = (f' <span class="pastilla {nivel_lectura}">'
                        f'{"Exprés" if nivel_lectura == "expres" else "Medio" if nivel_lectura == "medio" else "Profundiza"}</span>'
                        if nivel_lectura != "basico" else "")
            if subs:
                sub_items = "".join(
                    f'<li data-nivel="{efectivo(sn)}"><a href="#{si}">{html.escape(st)}</a></li>'
                    for _, si, st, sn in subs)
                items.append(
                    f'<li data-nivel="{nivel_lectura}"><details class="sub"><summary>'
                    f'<a href="#{id_sec}">{html.escape(tit_sec)}</a>{pastilla}</summary>'
                    f"<ul>{sub_items}</ul></details></li>")
            else:
                items.append(f'<li data-nivel="{nivel_lectura}"><a href="#{id_sec}">{html.escape(tit_sec)}</a>{pastilla}</li>')
        nav_html.append(
            f'<details><summary><a href="#{id_cap}">{html.escape(titulo)}</a></summary>'
            f"<ul>{''.join(items)}</ul></details>")

    datos = {t: {"def": d, "url": u} for t, (d, u) in terminos.items()}
    pagina = PLANTILLA.replace("{{NAV}}", "".join(nav_html))
    pagina = pagina.replace("{{CUERPO}}", "\n".join(cuerpo))
    pagina = pagina.replace("{{GLOSARIO}}", json.dumps(datos, ensure_ascii=False))
    SALIDA.parent.mkdir(exist_ok=True)
    SALIDA.write_text(pagina, encoding="utf-8")
    (BASE / "docs" / ".nojekyll").write_text("", encoding="utf-8")
    print(f"Web generada: {SALIDA} ({SALIDA.stat().st_size // 1024} KB)")


PLANTILLA = """<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Crea tu agente local — curso de IA en tu propio ordenador, desde cero</title>
<style>
:root{--azul:#14508c;--azul-claro:#e8f1fa;--texto:#1c2733;--fondo:#fdfefe;--superficie:#fff;--borde:#d7e3ef;--ejemplo:#eef2f6;--idea:#e6f4fb;--aviso:#fdf3e0;--pie:#5a6b7a}
html[data-tema="oscuro"]{--azul:#7db8ec;--azul-claro:#16324f;--texto:#e6eef6;--fondo:#0d1622;--superficie:#13202f;--borde:#27435f;--ejemplo:#16283c;--idea:#12304a;--aviso:#3a2f16;--pie:#9db4c8}
*{box-sizing:border-box}body{margin:0;font-family:system-ui,-apple-system,'Segoe UI',Roboto,sans-serif;color:var(--texto);background:var(--fondo);line-height:1.65}
header{position:sticky;top:0;background:var(--azul);color:#fff;padding:.6rem 1rem;display:flex;justify-content:space-between;align-items:center;z-index:30}
header{flex-wrap:wrap;gap:.4rem}
[hidden]{display:none!important}
.caja{position:relative}.botones-caja{position:absolute;top:.35rem;right:.35rem;display:flex;gap:.3rem}.botones-caja button{background:rgba(20,80,140,.14);border:0;border-radius:.4rem;padding:.32rem .45rem;cursor:pointer;line-height:0;color:#14508c}.botones-caja button:hover{background:rgba(20,80,140,.28)}html[data-tema="oscuro"] .botones-caja button{background:rgba(169,207,242,.18);color:#dbeafe}html[data-tema="oscuro"] .botones-caja button:hover{background:rgba(169,207,242,.34)}pre.caja.comando .botones-caja button{background:rgba(219,234,254,.18);color:#dbeafe}pre.caja.comando .botones-caja button:hover{background:rgba(219,234,254,.34)}
.pastilla{font-size:.68em;font-weight:700;vertical-align:middle;border-radius:1em;padding:.08em .6em;white-space:nowrap}
.pastilla.expres{background:#e6f4ea;color:#137333}.pastilla.medio{background:#dcebf7;color:#14508c}
.pastilla.profundiza{background:#f7e3bb;color:#7a5200}
html[data-tema="oscuro"] .pastilla.expres{background:#173d24;color:#8fd6a4}.pastilla.medio{background:#16324f;color:#a9cff2}
html[data-tema="oscuro"] .pastilla.profundiza{background:#4a3a14;color:#f2d492}
nav#indice .pastilla{font-size:.72rem}
#selector-nivel{background:#fff;color:#14508c;border:0;border-radius:.5rem;padding:.45rem .5rem;font-size:1rem;cursor:pointer}
header .titulo{font-family:system-ui,sans-serif;font-weight:700}
#boton-indice,#boton-tema,.boton-letra{background:#fff;color:#14508c;border:0;border-radius:.5rem;padding:.45rem .9rem;font-size:1rem;cursor:pointer}
.control-letra{display:flex;align-items:center;gap:.25rem;background:#fff;border-radius:.5rem;padding:.15rem .3rem}
.control-letra .boton-letra{padding:.2rem .55rem}
.control-letra .a{color:#14508c;font-weight:700;font-family:system-ui,sans-serif}
.cabecera-botones{display:flex;gap:.4rem;flex-wrap:wrap;justify-content:flex-end}
html[data-tema="oscuro"] header{background:#101724}
@media(max-width:640px){header{padding:.5rem .6rem}#boton-indice,#boton-tema,.boton-letra{padding:.35rem .55rem;font-size:.9rem}#selector-nivel{padding:.35rem .3rem;font-size:.9rem}header .titulo{font-size:.95rem}}
.portada{text-align:center;margin:1rem 0 2rem}
.portada img{width:100%;height:min(46vh,24rem);object-fit:cover;object-position:center 80%;border-radius:.8rem;box-shadow:0 6px 24px rgba(0,0,0,.18)}
html[data-tema="oscuro"] .portada-clara{display:none}
html:not([data-tema="oscuro"]) .portada-oscura{display:none}
nav#indice{position:fixed;top:0;left:0;height:100dvh;width:min(22rem,88vw);background:var(--superficie);color:var(--texto);box-shadow:4px 0 18px rgba(0,0,0,.18);transform:translateX(-105%);transition:transform .25s;overflow:auto;padding:1rem;z-index:40;font-family:system-ui,sans-serif;font-size:.95rem}
#cerrar-indice{float:right;background:none;border:0;font-size:1.4rem;line-height:1;cursor:pointer;color:var(--azul)}
#velo{position:fixed;inset:0;background:rgba(10,30,60,.35);z-index:39;display:none}
#velo.visible{display:block}
@media(min-width:1100px){nav#indice{transform:none;box-shadow:none;border-right:1px solid var(--borde);width:19rem}main,footer{margin-left:19rem}#boton-indice,#cerrar-indice,#velo{display:none!important}}
nav#indice.abierto{transform:none}
nav#indice summary{cursor:pointer;padding:.45rem 0;font-weight:600}
nav#indice ul{list-style:none;margin:.2rem 0 .6rem;padding-left:1rem}
nav#indice li{padding:.22rem 0}
nav#indice details.sub summary{font-weight:400;padding:.1rem 0}
nav#indice details.sub ul{font-size:.9rem;margin:.1rem 0 .3rem;padding-left:1.1rem}
nav#indice a{color:var(--azul);text-decoration:none}
#buscador{width:100%;padding:.55rem .7rem;border:1px solid var(--borde);border-radius:.6rem;background:var(--fondo);color:var(--texto);font-size:1rem;margin:.4rem 0 .8rem}
#resultados-busqueda{list-style:none;margin:0 0 1rem;padding:0}
#resultados-busqueda li{padding:.35rem 0;border-bottom:1px solid var(--borde)}
#resultados-busqueda .donde{display:block;font-size:.8rem;color:var(--pie)}
main{max-width:54rem;margin:0 auto;padding:1rem 1.4rem 4rem}
@media(min-width:1100px){main,footer{margin-left:19rem}}
h1{color:var(--azul);font-size:1.7rem;line-height:1.25}h2{color:var(--azul);margin-top:2.2rem}
section.capitulo{border-top:3px solid var(--azul-claro);padding-top:1rem;margin-top:2.5rem}
table{border-collapse:collapse;width:100%;font-size:.92rem;display:block;overflow-x:auto}
th{background:var(--azul);color:#fff;padding:.4rem .6rem;text-align:left}
td{border-bottom:1px solid var(--borde);padding:.4rem .6rem;vertical-align:top}
.caja{border-radius:.6rem;padding:.8rem 1rem;overflow-x:auto;font-size:.92rem}
pre.caja{white-space:pre-wrap;word-break:break-word}
.caja.comando{background:#123a63;color:#eaf3fc}
.caja.codigo{background:var(--azul-claro)}
.caja.ejemplo{background:var(--ejemplo)}
blockquote.caja.idea{background:var(--idea);border-left:5px solid var(--azul);margin:1rem 0}
blockquote.caja.aviso{background:var(--aviso);border-left:5px solid #d99a26;margin:1rem 0}
button.termino{background:none;border:0;border-bottom:2px dotted var(--azul);color:inherit;font:inherit;padding:0;cursor:pointer}
#popup{position:fixed;left:50%;bottom:1rem;transform:translate(-50%,140%);transition:transform .25s;width:min(34rem,94vw);background:var(--superficie);border:2px solid var(--azul);border-radius:.8rem;box-shadow:0 8px 30px rgba(0,0,0,.25);padding:1rem 1.1rem;z-index:50}
#popup.visible{transform:translate(-50%,0)}
#popup h3{margin:.1rem 0 .4rem;color:var(--azul)}
#popup .cerrar{float:right;border:0;background:none;font-size:1.3rem;cursor:pointer}
img{max-width:100%;height:auto}
main p img{background:#fff;padding:.6rem;border-radius:.6rem;box-sizing:border-box}
footer{max-width:54rem;margin:0 auto;padding:1rem 1.4rem;color:var(--pie);font-size:.9rem}
.pestanas-so{border:1px solid var(--borde,#ccc);border-radius:.6rem;padding:.8rem 1rem;margin:1rem 0}.barra-so{display:flex;gap:.4rem;margin-bottom:.6rem}.pestana-so{border:1px solid var(--borde,#ccc);background:transparent;color:inherit;border-radius:2rem;padding:.25rem .9rem;cursor:pointer}.pestana-so.activa{background:#123a6d;color:#fff}.panel-so{display:none}.panel-so.activa{display:block}
</style>
<link rel="manifest" href="manifest.webmanifest"><meta name="theme-color" content="#123a6d"><meta name="mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-title" content="Agente local">
</head>
<body>
<header><span class="titulo">Crea tu agente local · v0.4.85</span>
<span class="cabecera-botones"><select id="selector-nivel" aria-label="Nivel de lectura"><option value="expres">Exprés</option><option value="basico">Básico</option><option value="medio">Medio</option><option value="todo" selected>Todo</option></select><button id="boton-acerca" aria-label="Acerca de este curso">v0.4.85 ⓘ</button><span class="control-letra"><button class="boton-letra" id="letra-menos" aria-label="Reducir tamaño de letra">−</button><span class="a">A</span><button class="boton-letra" id="letra-mas" aria-label="Aumentar tamaño de letra">+</button></span><button id="boton-tema" aria-label="Cambiar tema claro u oscuro">🌙</button><button id="boton-indice" aria-label="Abrir índice">☰</button></span></header>
<div id="velo"></div>
<nav id="indice"><button id="cerrar-indice" aria-label="Cerrar índice">✕</button><h2>Contenidos</h2><input id="buscador" type="search" placeholder="Buscar en el curso…" aria-label="Buscar en el curso"><ul id="resultados-busqueda" hidden></ul>{{NAV}}</nav>
<main><div class="portada"><img class="portada-clara" src="https://raw.githubusercontent.com/javacasm/curso-ia-local/main/images/portada-casa-chip.webp" alt="Portada del curso: adolescente con su ordenador, un robot a medio montar y una impresora 3D"><img class="portada-oscura" src="https://raw.githubusercontent.com/javacasm/curso-ia-local/main/images/portada-alternativa-hacker.webp" alt="Portada oscura del curso: puesto de trabajo con pantallas de terminal y código"></div>{{CUERPO}}</main>
<footer>Versión 0.4.85, documento en construcción (6 de 16 capítulos). Será 0.9 con todos los capítulos redactados y 1.0 tras la revisión completa. Curso de Jose Antonio Vacas (@javacasm), licencia CC BY-SA 4.0.
Fuentes en <a href="https://github.com/javacasm/curso-ia-local">github.com/javacasm/curso-ia-local</a>.</footer>
<div id="popup" role="dialog" aria-live="polite">
<button class="cerrar" aria-label="Cerrar">×</button>
<h3 id="popup-titulo"></h3><div id="popup-texto"></div><p id="popup-enlace"></p></div>
<script>
const GLOSARIO={{GLOSARIO}};
const aplicarTema=t=>{document.documentElement.dataset.tema=t;document.getElementById('boton-tema').textContent=t==='oscuro'?'☀️':'🌙';try{localStorage.setItem('tema-curso',t)}catch(e){}};
aplicarTema((()=>{try{return localStorage.getItem('tema-curso')}catch(e){return null}})()||(matchMedia('(prefers-color-scheme: dark)').matches?'oscuro':'claro'));
document.getElementById('boton-tema').addEventListener('click',()=>aplicarTema(document.documentElement.dataset.tema==='oscuro'?'claro':'oscuro'));
let tamLetra=parseInt((()=>{try{return localStorage.getItem('letra-curso')}catch(e){return null}})())||100;
const aplicarLetra=()=>{tamLetra=Math.min(140,Math.max(80,tamLetra));document.documentElement.style.fontSize=tamLetra+'%';try{localStorage.setItem('letra-curso',tamLetra)}catch(e){}};
aplicarLetra();
document.getElementById('letra-menos').addEventListener('click',()=>{tamLetra-=10;aplicarLetra()});
document.getElementById('letra-mas').addEventListener('click',()=>{tamLetra+=10;aplicarLetra()});
// Botones copiar/descargar en las cajas de comando y código.
document.querySelectorAll('pre.caja').forEach(pre=>{
  const barra=document.createElement('span');barra.className='botones-caja';
  const texto=()=>pre.querySelector('code').innerText;
  const copiar=document.createElement('button');copiar.innerHTML='<svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="9" y="9" width="12" height="12" rx="2"/><path d="M5 15V5a2 2 0 0 1 2-2h10"/></svg>';copiar.title='Copiar';copiar.setAttribute('aria-label','Copiar');
  copiar.onclick=()=>{navigator.clipboard.writeText(texto()).then(()=>{copiar.textContent='✓';setTimeout(()=>copiar.innerHTML='<svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="9" y="9" width="12" height="12" rx="2"/><path d="M5 15V5a2 2 0 0 1 2-2h10"/></svg>',1200)})};
  const bajar=document.createElement('button');bajar.innerHTML='<svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 3v12m0 0 4-4m-4 4-4-4"/><path d="M4 21h16"/></svg>';bajar.title='Descargar como script';bajar.setAttribute('aria-label','Descargar como script');
  bajar.onclick=()=>{const ext=pre.classList.contains('comando')?'sh':'txt';const a=document.createElement('a');a.href=URL.createObjectURL(new Blob([texto()],{type:'text/plain'}));a.download='script-curso.'+ext;a.click();URL.revokeObjectURL(a.href)};
  barra.append(copiar,bajar);pre.appendChild(barra);
});
// Nivel de lectura: Básico oculta Medio y Profundiza; Medio oculta solo
// Profundiza; Todo lo muestra todo. Se guarda en este navegador.
const RANGO_NIVEL={expres:0,basico:1,medio:2,profundiza:3,todo:3};
const aplicarNivel=nivel=>{
  const permitido=nivel==='expres'?0:nivel==='basico'?1:nivel==='medio'?2:3;
  if(nivel==='expres'){
    document.querySelectorAll('main section.capitulo').forEach(sec=>{
      let dentro=false;
      [...sec.children].forEach(el=>{
        if(el.tagName==='H2') dentro=el.dataset.nivel==='expres';
        el.hidden=!dentro;
      });
    });
  }else document.querySelectorAll('main section.capitulo').forEach(sec=>{
    let ocultoHasta=null;
    [...sec.children].forEach(el=>{
      const m=/^H([123])$/.exec(el.tagName);
      if(m){
        const prof=parseInt(m[1]);
        if(ocultoHasta!==null&&prof>ocultoHasta){el.hidden=true;return}
        ocultoHasta=null;
        if(RANGO_NIVEL[el.dataset.nivel||'basico']>permitido){el.hidden=true;ocultoHasta=prof}
        else el.hidden=false;
      }else el.hidden=ocultoHasta!==null;
    });
  });
  document.querySelectorAll('main section.capitulo').forEach(sec=>{
    sec.hidden=[...sec.children].every(el=>el.hidden);
  });
  document.querySelectorAll('nav#indice li[data-nivel]').forEach(li=>{
    li.hidden=RANGO_NIVEL[li.dataset.nivel]>permitido;
  });
  document.getElementById('selector-nivel').value=nivel;
  try{localStorage.setItem('nivel-curso',nivel)}catch(e){}
};
aplicarNivel((()=>{try{return localStorage.getItem('nivel-curso')}catch(e){return null}})()||'todo');
document.getElementById('selector-nivel').addEventListener('change',e=>aplicarNivel(e.target.value));
// Posición de lectura: se guarda en este navegador y se restaura al volver,
// salvo que la dirección traiga un ancla concreta (#seccion).
let posGuardada=null;try{posGuardada=JSON.parse(localStorage.getItem('posicion-curso'))}catch(e){}
if(posGuardada&&!location.hash){addEventListener('load',()=>{const max=document.documentElement.scrollHeight-innerHeight;scrollTo(0,Math.min(posGuardada.y,Math.max(0,max*posGuardada.f)))})}
let temporizadorPos=null;
const guardarPos=()=>{try{const max=document.documentElement.scrollHeight-innerHeight;localStorage.setItem('posicion-curso',JSON.stringify({y:scrollY,f:max>0?scrollY/max:0}))}catch(e){}};
addEventListener('scroll',()=>{clearTimeout(temporizadorPos);temporizadorPos=setTimeout(guardarPos,400)},{passive:true});
addEventListener('visibilitychange',()=>{if(document.visibilityState==='hidden')guardarPos()});
const indice=document.getElementById('indice'),velo=document.getElementById('velo');
const cerrar=()=>{indice.classList.remove('abierto');velo.classList.remove('visible')};
document.getElementById('boton-indice').addEventListener('click',()=>{indice.classList.toggle('abierto');velo.classList.toggle('visible',indice.classList.contains('abierto'))});
document.getElementById('cerrar-indice').addEventListener('click',cerrar);
velo.addEventListener('click',cerrar);
// Buscador: sobre el índice en pantalla ancha y dentro del desplegable en móvil.
const buscador=document.getElementById('buscador'),resultados=document.getElementById('resultados-busqueda');
const sinAcentos=s=>s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'');
buscador.addEventListener('input',()=>{
  const q=sinAcentos(buscador.value.trim());
  resultados.innerHTML='';
  if(q.length<3){resultados.hidden=true;return}
  let encontrados=0;
  document.querySelectorAll('main section.capitulo').forEach(sec=>{
    if(encontrados>=20)return;
    let titulo=sec.querySelector('h1')?.textContent||'',tituloId=sec.id;
    sec.querySelectorAll('h2,h3,p,li').forEach(el=>{
      if(encontrados>=20)return;
      if(/^H[23]$/.test(el.tagName)){titulo=el.textContent;tituloId=el.id||sec.id}
      const texto=el.textContent.trim();
      if(texto&&sinAcentos(texto).includes(q)){
        const li=document.createElement('li');
        const a=document.createElement('a');a.href='#'+(el.id||tituloId);
        a.textContent=texto.length>90?texto.slice(0,90)+'…':texto;
        const donde=document.createElement('span');donde.className='donde';donde.textContent=titulo;
        li.append(a,donde);resultados.appendChild(li);encontrados++;
      }
    });
  });
  if(!encontrados)resultados.innerHTML='<li>Sin resultados</li>';
  resultados.hidden=false;
});
resultados.addEventListener('click',()=>cerrar());

document.addEventListener('keydown',e=>{if(e.key==='Escape')cerrar()});
indice.addEventListener('click',e=>{if(e.target.tagName==='A')cerrar()});
const popup=document.getElementById('popup');
document.querySelectorAll('button.termino').forEach(b=>b.addEventListener('click',()=>{
  const d=GLOSARIO[b.dataset.termino]; if(!d)return;
  document.getElementById('popup-titulo').textContent=b.dataset.termino;
  document.getElementById('popup-texto').innerHTML=d.def;
  document.getElementById('popup-enlace').innerHTML=d.url?
    '<a href="'+d.url+'" target="_blank" rel="noopener">Ampliar ↗</a>':'';
  popup.classList.add('visible');
}));
popup.querySelector('.cerrar').addEventListener('click',()=>popup.classList.remove('visible'));
document.addEventListener('click',e=>{
  if(popup.classList.contains('visible')&&!popup.contains(e.target)&&
     !e.target.classList.contains('termino'))popup.classList.remove('visible');
});
</script>
<script>
(function(){var actual=(document.title.match(/v([0-9.]+)/)||[])[1]||(document.querySelector('header .titulo').textContent.match(/v([0-9.]+)/)||[])[1];try{fetch(location.pathname+'?v='+Date.now(),{cache:'no-store'}).then(function(r){return r.text()}).then(function(h){var m=h.match(/Crea tu agente local · v([0-9.]+)/);if(m&&m[1]!==actual){var d=document.createElement('div');d.style.cssText='position:fixed;left:50%;transform:translateX(-50%);bottom:1rem;z-index:99;background:#123a6d;color:#fff;padding:.6rem 1rem;border-radius:2rem;box-shadow:0 4px 16px rgba(0,0,0,.3);font-size:.95rem';d.innerHTML='Hay una versión nueva del curso (v'+m[1]+'). <a href="" onclick="location.reload(true);return false" style="color:#ffd166;font-weight:bold">Actualizar</a>';document.body.appendChild(d);}}).catch(function(){});}catch(e){}})();
</script>
<script>
document.getElementById('boton-acerca').addEventListener('click',function(){
 document.getElementById('popup-titulo').textContent='Acerca de este curso';
 document.getElementById('popup-texto').innerHTML='<p><strong>Crea tu agente local</strong>, versión 0.4.72 (6 de 16 capítulos; será 0.9 con todos redactados y 1.0 tras la revisión completa).</p><p>Curso de Jose Antonio Vacas (@javacasm), licencia CC BY-SA 4.0. Fuentes en <a href="https://github.com/javacasm/curso-ia-local">github.com/javacasm/curso-ia-local</a>.</p>';
 document.getElementById('popup-enlace').innerHTML='';
 document.getElementById('popup').classList.add('visible');
});
</script>
<script>
(function(){var so='linux';try{so=localStorage.getItem('so-curso')||so}catch(e){}
function activar(nuevo){so=nuevo;try{localStorage.setItem('so-curso',so)}catch(e){}
 document.querySelectorAll('.pestanas-so').forEach(function(c){
  var hay=c.querySelector('.panel-so[data-so="'+so+'"]');
  var elegido=hay?so:c.querySelector('.panel-so').dataset.so;
  c.querySelectorAll('.pestana-so').forEach(function(b){b.classList.toggle('activa',b.dataset.so===elegido)});
  c.querySelectorAll('.panel-so').forEach(function(p){p.classList.toggle('activa',p.dataset.so===elegido)});});}
document.querySelectorAll('.pestana-so').forEach(function(b){b.addEventListener('click',function(){activar(b.dataset.so)})});
activar(so);})();
</script>
<script>if('serviceWorker' in navigator){navigator.serviceWorker.register('sw.js').catch(function(){})}</script>
</body>
</html>
"""

if __name__ == "__main__":
    main()
