#!/usr/bin/env python3
"""
Inventario local de publicaciones de Raspberry Pi Press (v1).

Qué hace
--------
Recorre una carpeta (y sus subcarpetas) buscando ficheros PDF, comprueba
de forma básica que cada uno parece un PDF completo, calcula su huella
SHA-256 y trata de identificar la publicación a partir del nombre del
fichero y de las carpetas que lo contienen.

Qué NO hace
-----------
No descarga nada, no renombra, no mueve y no borra ningún fichero.
Solo escribe dos ficheros de registro en la carpeta indicada:
``inventario-raspberry-pi.json`` (para que lo lea un programa) e
``inventario-raspberry-pi.md`` (para que lo leamos nosotros).

Uso
---
    python3 inventariar-raspberry-pi_v1.py "/ruta/a/la/carpeta"

Si no se indica carpeta, usa la carpeta actual. Con ``--salida`` se
puede guardar el registro en otra carpeta distinta de la inventariada.

Solo usa la biblioteca estándar de Python. Si en el equipo está
instalado ``pypdf`` (o el antiguo ``PyPDF2``), lo aprovecha para contar
las páginas; si no, ese dato queda como «sin contar» y no pasa nada.

Referencias: documentación oficial de Python para ``hashlib`` y
``pathlib`` (docs.python.org) y FIPS 180-4 del NIST, el estándar que
define SHA-256.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
import unicodedata
from collections import defaultdict
from datetime import datetime
from pathlib import Path

VERSION_REGISTRO = 1
NOMBRE_JSON = "inventario-raspberry-pi.json"
NOMBRE_MD = "inventario-raspberry-pi.md"

# Series conocidas de Raspberry Pi Press y cómo pueden aparecer en un
# nombre de fichero o de carpeta. El orden importa: primero las más
# específicas.
SERIES = [
    ("Hello World", [r"hello[\s_-]*world"]),
    ("HackSpace", [r"hack[\s_-]*space"]),
    ("Wireframe", [r"wire[\s_-]*frame"]),
    ("The MagPi", [r"mag[\s_-]*pi"]),
    (
        "Raspberry Pi Official Magazine",
        [
            r"raspberry[\s_-]*pi[\s_-]*official[\s_-]*magazine",
            r"official[\s_-]*magazine",
            r"rpi[\s_-]*mag",
            r"raspberry[\s_-]*pi[\s_-]*magazine",
        ],
    ),
]

MESES = {
    "january": 1, "jan": 1, "enero": 1, "ene": 1,
    "february": 2, "feb": 2, "febrero": 2,
    "march": 3, "mar": 3, "marzo": 3,
    "april": 4, "apr": 4, "abril": 4, "abr": 4,
    "may": 5, "mayo": 5,
    "june": 6, "jun": 6, "junio": 6,
    "july": 7, "jul": 7, "julio": 7,
    "august": 8, "aug": 8, "agosto": 8, "ago": 8,
    "september": 9, "sep": 9, "sept": 9, "septiembre": 9, "setiembre": 9,
    "october": 10, "oct": 10, "octubre": 10,
    "november": 11, "nov": 11, "noviembre": 11,
    "december": 12, "dec": 12, "diciembre": 12, "dic": 12,
}


def normalizar(texto: str) -> str:
    """Minúsculas y sin acentos, para comparar nombres sin sorpresas."""
    texto = unicodedata.normalize("NFKD", texto)
    texto = "".join(c for c in texto if not unicodedata.combining(c))
    return texto.lower()


def huella_sha256(ruta: Path) -> str:
    """Huella SHA-256 del fichero, leído por trozos para no cargar
    en memoria un PDF grande entero."""
    resumen = hashlib.sha256()
    with ruta.open("rb") as fichero:
        for trozo in iter(lambda: fichero.read(1024 * 1024), b""):
            resumen.update(trozo)
    return resumen.hexdigest()


def estado_pdf(ruta: Path, tamano: int) -> str:
    """Comprobación básica y honesta: cabecera %PDF- y marca %%EOF.

    Devuelve «valido», «sospechoso» (cabecera sí, final no: puede estar
    incompleto) o «no_es_pdf». No garantiza que un lector lo abra sin
    errores; para eso haría falta abrirlo de verdad.
    """
    if tamano == 0:
        return "no_es_pdf"
    with ruta.open("rb") as fichero:
        cabecera = fichero.read(1024)
        if b"%PDF-" not in cabecera:
            return "no_es_pdf"
        fichero.seek(max(0, tamano - 4096))
        cola = fichero.read()
    return "valido" if b"%%EOF" in cola else "sospechoso"


def contar_paginas(ruta: Path) -> int | None:
    """Número de páginas si hay una biblioteca PDF instalada."""
    for modulo in ("pypdf", "PyPDF2"):
        try:
            biblioteca = __import__(modulo)
        except ImportError:
            continue
        try:
            with ruta.open("rb") as fichero:
                return len(biblioteca.PdfReader(fichero).pages)
        except Exception:
            return None
    return None


def identificar(ruta_relativa: Path) -> dict:
    """Intenta deducir serie, número y fecha del nombre y las carpetas.

    Es una deducción, no una certeza: por eso cada resultado lleva su
    nivel de confianza y lo no identificado queda marcado para revisar
    a mano en vez de inventarse un dato.
    """
    texto = normalizar(str(ruta_relativa.with_suffix("")))
    nombre = normalizar(ruta_relativa.stem)

    serie = None
    for nombre_serie, patrones in SERIES:
        if any(re.search(patron, texto) for patron in patrones):
            serie = nombre_serie
            break

    numero = None
    patrones_numero = [
        r"(?:issue|numero|num|nº|n°|#)[\s_-]*(\d{1,3})\b",
        r"[\s_-](\d{1,3})[\s_-](?:19|20)\d{2}\b",
        r"[\s_-](\d{1,3})$",
        r"[\s_-](\d{1,3})[\s_-]",
    ]
    for patron in patrones_numero:
        coincidencia = re.search(patron, nombre)
        if coincidencia:
            candidato = int(coincidencia.group(1))
            if 1 <= candidato <= 999:
                numero = candidato
                break

    fecha = None
    coincidencia = re.search(
        r"(?<!\d)((?:19|20)\d{2})[-_](0[1-9]|1[0-2])(?!\d)", texto
    )
    if coincidencia:
        fecha = f"{coincidencia.group(1)}-{coincidencia.group(2)}"
    else:
        for mes, numero_mes in MESES.items():
            coincidencia = re.search(
                rf"\b{mes}\b[\s_-]*((?:19|20)\d{{2}})(?!\d)", texto
            ) or re.search(rf"(?<!\d)((?:19|20)\d{{2}})[\s_-]*{mes}\b", texto)
            if coincidencia:
                fecha = f"{coincidencia.group(1)}-{numero_mes:02d}"
                break

    if serie and numero is not None:
        confianza = "alta"
    elif serie:
        confianza = "media"
    else:
        confianza = "baja"

    return {
        "serie": serie,
        "numero": numero,
        "fecha": fecha,
        "confianza_identificacion": confianza,
    }


def tamano_legible(bytes_: int) -> str:
    valor = float(bytes_)
    for unidad in ("B", "KB", "MB", "GB"):
        if valor < 1024 or unidad == "GB":
            return f"{valor:.1f} {unidad}".replace(".0 ", " ")
        valor /= 1024
    return f"{valor:.1f} GB"


def escapar(texto: object) -> str:
    return str(texto).replace("|", "\\|")


def construir_informe(registro: dict) -> str:
    entradas = registro["ficheros"]
    validos = [e for e in entradas if e["estado"] == "valido"]
    sospechosos = [e for e in entradas if e["estado"] != "valido"]
    sin_identificar = [
        e for e in entradas if e["confianza_identificacion"] == "baja"
    ]
    total_bytes = sum(e["tamano_bytes"] for e in entradas)

    lineas = [
        "# Inventario de la carpeta de Raspberry Pi Press",
        "",
        f"- Generado: {registro['generado']}",
        f"- Carpeta inventariada: `{registro['carpeta']}`",
        f"- PDF encontrados: **{len(entradas)}** "
        f"({len(validos)} válidos, {len(sospechosos)} a revisar)",
        f"- Tamaño total: **{tamano_legible(total_bytes)}**",
        f"- Sin identificar por el nombre: **{len(sin_identificar)}**",
        "",
        "Este inventario no ha descargado, renombrado, movido ni borrado "
        "nada. La identificación de serie y número se deduce del nombre "
        "del fichero y de sus carpetas; lo marcado con confianza baja "
        "hay que confirmarlo a mano antes de darlo por presente.",
        "",
        "## Ficheros",
        "",
        "| Fichero | Serie | Nº | Fecha | Estado | Páginas | Tamaño | "
        "Confianza | SHA-256 (inicio) |",
        "|---|---|---|---|---|---|---|---|---|",
    ]
    for entrada in entradas:
        paginas = entrada["paginas"]
        lineas.append(
            "| {fichero} | {serie} | {numero} | {fecha} | {estado} | "
            "{paginas} | {tamano} | {confianza} | `{huella}` |".format(
                fichero=escapar(entrada["ruta_relativa"]),
                serie=escapar(entrada["serie"] or "—"),
                numero=entrada["numero"] if entrada["numero"] is not None else "—",
                fecha=entrada["fecha"] or "—",
                estado=entrada["estado"],
                paginas=paginas if paginas is not None else "sin contar",
                tamano=tamano_legible(entrada["tamano_bytes"]),
                confianza=entrada["confianza_identificacion"],
                huella=entrada["sha256"][:12],
            )
        )

    lineas += ["", "## Duplicados exactos (misma huella)", ""]
    if registro["duplicados_exactos"]:
        for grupo in registro["duplicados_exactos"]:
            lineas.append(f"- Huella `{grupo['sha256'][:12]}…`:")
            for ruta in grupo["ficheros"]:
                lineas.append(f"  - `{ruta}`")
    else:
        lineas.append("Ninguno.")

    lineas += [
        "",
        "## Posibles duplicados (misma serie y número, huella distinta)",
        "",
        "Pueden ser ediciones corregidas o copias distintas del mismo "
        "número. Se señalan para decidir a mano; el script no borra nada.",
        "",
    ]
    if registro["posibles_duplicados"]:
        for grupo in registro["posibles_duplicados"]:
            lineas.append(f"- {grupo['serie']} nº {grupo['numero']}:")
            for ruta in grupo["ficheros"]:
                lineas.append(f"  - `{ruta}`")
    else:
        lineas.append("Ninguno.")

    if registro["avisos"]:
        lineas += ["", "## Avisos", ""]
        lineas += [f"- {aviso}" for aviso in registro["avisos"]]

    lineas.append("")
    return "\n".join(lineas)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description=(
            "Inventaría los PDF de una carpeta de Raspberry Pi Press: "
            "validez básica, huella SHA-256, serie y número deducidos "
            "del nombre, y duplicados. No descarga ni borra nada."
        )
    )
    parser.add_argument(
        "carpeta",
        nargs="?",
        default=".",
        help="carpeta a inventariar (por defecto, la actual)",
    )
    parser.add_argument(
        "--salida",
        default=None,
        help="carpeta donde guardar el registro (por defecto, la misma)",
    )
    argumentos = parser.parse_args(argv)

    carpeta = Path(argumentos.carpeta).expanduser()
    if not carpeta.is_dir():
        print(f"No encuentro la carpeta: {carpeta}", file=sys.stderr)
        return 2
    salida = (
        Path(argumentos.salida).expanduser() if argumentos.salida else carpeta
    )
    salida.mkdir(parents=True, exist_ok=True)

    entradas = []
    avisos = []
    for ruta in sorted(carpeta.rglob("*")):
        if ruta.suffix.lower() != ".pdf":
            continue
        relativa = ruta.relative_to(carpeta)
        if ruta.is_symlink():
            avisos.append(
                f"`{relativa}` es un enlace simbólico: se salta para no "
                "leer fuera de la carpeta."
            )
            continue
        if not ruta.is_file():
            continue
        try:
            tamano = ruta.stat().st_size
            entrada = {
                "ruta_relativa": str(relativa),
                "estado": estado_pdf(ruta, tamano),
                "tamano_bytes": tamano,
                "sha256": huella_sha256(ruta),
                "paginas": contar_paginas(ruta),
            }
        except OSError as error:
            avisos.append(f"No se pudo leer `{relativa}`: {error}")
            continue
        entrada.update(identificar(relativa))
        entradas.append(entrada)

    por_huella: dict[str, list[str]] = defaultdict(list)
    por_serie_numero: dict[tuple[str, int], list[dict]] = defaultdict(list)
    for entrada in entradas:
        por_huella[entrada["sha256"]].append(entrada["ruta_relativa"])
        if entrada["serie"] and entrada["numero"] is not None:
            por_serie_numero[(entrada["serie"], entrada["numero"])].append(
                entrada
            )

    duplicados_exactos = [
        {"sha256": huella, "ficheros": ficheros}
        for huella, ficheros in sorted(por_huella.items())
        if len(ficheros) > 1
    ]
    posibles_duplicados = [
        {
            "serie": serie,
            "numero": numero,
            "ficheros": [e["ruta_relativa"] for e in grupo],
        }
        for (serie, numero), grupo in sorted(por_serie_numero.items())
        if len({e["sha256"] for e in grupo}) > 1
    ]

    registro = {
        "version_registro": VERSION_REGISTRO,
        "generado": datetime.now().astimezone().isoformat(timespec="seconds"),
        # Solo el nombre de la carpeta, no la ruta completa: el informe
        # se puede compartir sin enseñar la estructura del disco.
        "carpeta": carpeta.resolve().name,
        "ficheros": entradas,
        "duplicados_exactos": duplicados_exactos,
        "posibles_duplicados": posibles_duplicados,
        "avisos": avisos,
    }

    ruta_json = salida / NOMBRE_JSON
    ruta_md = salida / NOMBRE_MD
    ruta_json.write_text(
        json.dumps(registro, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    ruta_md.write_text(construir_informe(registro), encoding="utf-8")

    validos = sum(1 for e in entradas if e["estado"] == "valido")
    print(f"PDF encontrados: {len(entradas)} ({validos} válidos)")
    print(f"Duplicados exactos: {len(duplicados_exactos)} grupos")
    print(f"Posibles duplicados: {len(posibles_duplicados)} grupos")
    print(f"Registro para programas: {ruta_json}")
    print(f"Informe para leer:       {ruta_md}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
