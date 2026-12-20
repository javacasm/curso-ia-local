# Fuentes del curso «Asistente/agente con IA local» — paquete v4

Últimas versiones a 20 de diciembre de 2026. En la raíz solo quedan las versiones vigentes; las anteriores van a la carpeta `Old`. Capítulos 0 a 4 redactados (5 de 16, 31 % del libro).

## Normas de versiones y carpetas

- Versión mayor para contenido nuevo o cambios de fondo (v5 → v6); versión menor para correcciones sin cambiar lo que se enseña (v5 → v5.1 → v5.2). Al llegar la siguiente mayor, el menor vuelve a cero.
- Al guardar una versión nueva, la anterior pasa a `Old`, tanto en Drive como en la copia de trabajo.
- La subcarpeta `publicación` de Drive contiene lo último para compartir (PDF y scripts vigentes); es la única compartida con Rosa y Mariluz, con edición. Al publicar versiones nuevas se actualiza `publicación`.
- El PDF no se regenera a cada paso: solo cuando se pide o al añadir un capítulo nuevo.

## Contenido vigente

- `indice-curso-ia-local_v25.md` — índice con porcentaje de completación por capítulo, estado, los tres proyectos transversales y la regla de diario de uso.
- `capitulo-00-antes-de-empezar_v5.1.md` — incluye la sección «0.0 ¿De qué va este curso?».
- `capitulo-01-usos-ia-local_v11.md` — incluye los tres proyectos: Raspberry Pi Press (con inventario previo de los números ya descargados), *second brain* al estilo Karpathy y revisor automático de trabajos de alumnos.
- `capitulo-02-hardware-ia-local_v6.md`
- `capitulo-03-instalacion-base_v9.md`
- `capitulo-04-elegir-modelos_v9.md` — incluye la nota de diario de Muse Glimmer 1.5 (19 de diciembre de 2026).
- `glosario-curso-ia-local_v11.md`
- `portada-curso-ia-local_v1.webp` y `.jpg` — ilustración de portada.
- `plantilla-pdf-curso_v3.css` — formato azul del PDF, con porcentaje en el índice.
- `generar-pdf-curso_v14.1.py` — generador del PDF desde Markdown + CSS, ya apuntando al capítulo 0 v5.1; la próxima generación producirá `curso-ia-local_v15.pdf`.
- `plantilla-latex-curso_v1.tex` — plantilla LaTeX equivalente.
- `comparar-modelos_v2.py` — práctica del capítulo 4; repite la comparación en condiciones más justas.
- `inventariar-raspberry-pi_v1.py` y `guia-inventario-raspberry-pi_v1.md` — inventario previo del proyecto Raspberry Pi Press.
- `resultados-modelos-2026-12-17_v1.md` — informe real de la primera comparación.
- `curso-ia-local_v14.pdf` — último PDF generado (60 páginas); todavía no incluye la sección 0.0 del capítulo 0 v5.1.

## Cómo regenerar el PDF

El PDF no se genera con LaTeX: se genera desde los Markdown con Python, `markdown` y `weasyprint`.

```bash
python3 -m venv .venv-pdf
.venv-pdf/bin/pip install markdown weasyprint
.venv-pdf/bin/python generar-pdf-curso_v14.1.py
```

El generador espera los ficheros con los nombres exactos de este paquete, en la misma carpeta. Si renombras un capítulo a una versión nueva, actualiza su nombre en la lista `CAPITULOS` del generador, el porcentaje del índice y sube la versión del generador y del PDF; la versión anterior del capítulo pasa a `Old`.

Cada capítulo cierra con «Para saber más» y referencias en el texto, dando crédito a las personas y equipos cuyo trabajo usamos. Conviene mantener una sola fuente principal —los Markdown— para que el PDF, Obsidian y la plantilla LaTeX no se desincronicen.
