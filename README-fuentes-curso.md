# Fuentes del curso

Este repositorio contiene las fuentes editables del curso «Asistente/agente
con IA local». Los nombres de fichero son estables, sin número de versión:
el historial de git hace de versiones.

## Contenido

- `indice-curso-ia-local.md` — índice con porcentaje de completación por capítulo y los cuatro proyectos transversales.
- `capitulo-00-antes-de-empezar.md` a `capitulo-04-elegir-modelos.md` — capítulos redactados (0 a 4 de 16).
- `glosario-curso-ia-local.md` — glosario en crecimiento.
- `images/` — portada y esquema de arquitectura por capas.
- `plantilla-pdf-curso.css` — formato azul del PDF.
- `generar-pdf-curso.py` — generador del PDF desde Markdown + CSS (WeasyPrint). Descubre los `capitulo-*.md` en orden y enlaza la primera aparición de cada término del glosario.
- `plantilla-latex-curso.tex` — plantilla LaTeX equivalente.
- `comparar-modelos.py` — práctica del capítulo 4.
- `inventariar-raspberry-pi.py` y `guia-inventario-raspberry-pi.md` — inventario previo del proyecto Raspberry Pi Press.
- `listas-ciclo-cine-clasico.md` — listas de prueba del ciclo de cine clásico.
- `resultados-modelos-2026-12-17.md` — informe real de la primera comparación de modelos.

## Proyectos transversales

1. Descarga autónoma de las publicaciones gratuitas de Raspberry Pi Press.
2. «Second brain» local al estilo Karpathy.
3. Revisor automático de trabajos de alumnos en local.
4. Ciclo de cine clásico en dominio público.

## Generar el PDF

Con un entorno que tenga `markdown` y `weasyprint`:

```bash
python generar-pdf-curso.py
```

Escribe `curso-ia-local.pdf` junto al script. El PDF publicado conserva
número de versión al exportarse.

## Licencia

CC BY-SA 4.0. Ver [LICENSE.md](LICENSE.md).

## Tareas dentro del texto

Para dejar una tarea anotada en un capítulo, usa un callout de Obsidian:

    > [!todo] descripción de lo que hay que hacer

Queda visible también en el PDF y en la web hasta hacerla, a propósito.
Muse las recoge con `python3 listar-tareas.py`, las hace y borra la línea.
También vale el comentario invisible `<!-- TAREA: descripción -->`.
