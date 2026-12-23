# 🍞 Pulgarcito paso a paso — framework de tutoriales

Anotada el 23/12/2026, idea del usuario en el chat principal.

El reproductor es siempre el mismo y lo que cambia son los datos del
tutorial: cada paso se presenta como una pantalla («paso primero, lo
que tienes que hacer»), con lo que hay que copiar y pegar a mano,
botón de siguiente al terminar y botón de ayuda para errores donde
pegar el código de error o una captura, que va contra la IA local con
el contexto del paso. Extensible a recetas de cocina («huele a
quemado», foto de las lentejas).

Prototipo con el tutorial exprés del curso:
`docs/tutorial.html` (reproductor genérico) +
`docs/tutorial-expres.json` (datos), `docs/tutorial-lentejas.json`
(receta de ejemplo, `tutorial.html?t=lentejas`) y
`docs/tutorial-cerebrito.json` (IA diminuta en móvil/tableta,
`tutorial.html?t=cerebrito`, con enlaces directos a Google Play y
App Store en el paso de instalación). Publicado en
https://javacasm.github.io/curso-ia-local/tutorial.html

## Formato de datos (un JSON por tutorial)

Tutorial: `titulo`, `subtitulo`, `intro`, `materiales` (lista previa),
`creditos` (autoría/referencias, norma del usuario) y `final`.

Cada paso, todo opcional salvo `titulo` y `texto`. `texto` puede ser
un párrafo o una lista de párrafos; para pasos largos se combina con
`puntos` (lista con viñetas), `imagen` (`src`, `alt`, `pie`) y
`apartados` (cajas con `titulo` y `texto`), en vez de un bloque
apelotonado. El pie visible es corto: créditos y otros tutoriales
van en una ventana emergente al pulsar su botón.

- `comando`: texto con botón de copiar (comando, enlace…).
- `enlace` + `enlace_texto`: botón grande que abre una URL
  (tiendas de aplicaciones, descargas…). También dentro de
  cada variante.
- `variantes`: `{ "Linux": {"comando": …, "nota": …}, "Windows": … }`.
- `comprobar`: comando de comprobación con botón de copiar.
- `cantidades`: lista (ingredientes de ese paso, materiales…).
- `temporizador_segundos`: cuenta atrás con aviso sonoro y vibración.
- `ver` / `oler` / `oir`: qué deberías percibir si va bien.
- `errores`: `[{"sintoma": …, "rescate": …}]`, botones rápidos en el
  panel de ayuda con rescate inmediato sin IA.
- `ayuda`: problema por defecto si el usuario no escribe nada.

El panel «Algo ha fallado» construye la consulta con el contexto del
paso (qué hacer, comando, cantidades, qué deberías ver/oler) y la
envía a Ollama local configurable (dirección y modelo recordados;
aviso de CORS/HTTPS y de modelo sin visión si se sube imagen), o deja
copiarla para pegarla en cualquier chat.
