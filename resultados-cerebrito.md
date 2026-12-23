# 📱 Cerebrito de bolsillo — resultados reales

Mediciones del tutorial «Cerebrito de bolsillo» en equipos reales.
Se anota lo que salió, también cuando el cerebrito se equivoca: eso
también es el experimento.

## 2026-12-23 · Redmi Note 13 4G · Qwen3 1.7B oficial Q8_0

- Equipo: Redmi Note 13 4G (Snapdragon 685, 8 GB de RAM física).
- Aplicación: PocketPal AI.
- Modelo: `Qwen/Qwen3-1.7B-GGUF`, fichero `Qwen3-1.7B-Q8_0.gguf`
  (1,83 GB), con `/no_think`.
- Primera pregunta del tutorial (explicar en español, en menos de
  80 palabras, qué es un modelo de lenguaje local, con una ventaja
  y un inconveniente).
- **Velocidad: 5,16 tokens/s** (194 ms/token).
- **Tiempo hasta la primera palabra (TTFT): 4.961 ms**, casi
  5 segundos.
- Batería tras la respuesta: **22 %** (estaba al 28 % al cargar el
  modelo, a las 19:25; captura del resultado a las 20:18).

### Valoración honesta

La velocidad es usable para leer sin desesperar, pero es ritmo de
cerebrito, no de asistente ágil: en el Legion, qwen3:8b —un modelo
mucho mayor— genera varias veces más rápido.

La respuesta fue breve y en español, como se pedía, pero con un
error de concepto importante: definió «modelo de lenguaje local»
como «entrenado en un idioma específico» y dio como ventaja que
«mejora la precisión en ese idioma». No es eso: «local» significa
que se ejecuta en el propio dispositivo, sin enviar los datos a la
nube. El inconveniente que dio, el consumo de recursos, sí es
correcto.

Conclusión de esta primera medición: el 1.7B en Q8_0 cabe y
responde en un móvil modesto, a unos 5 tokens/s, pero hay que
comprobar lo que dice: fluidez no es lo mismo que acierto.

## 2026-12-23 · iPad de 9ª generación · Qwen3 0.6B oficial Q8_0

- Equipo: iPad de 9ª generación (chip A13, 3 GB de RAM).
- Aplicación: PocketPal AI.
- Modelo: `Qwen/Qwen3-0.6B-GGUF`, fichero `Qwen3-0.6B-Q8_0.gguf`
  (0,64 GB), con `/no_think`.
- Misma primera pregunta del tutorial que en el Redmi.
- **Velocidad: 37,07 tokens/s** (27 ms/token).
- **Tiempo hasta la primera palabra (TTFT): 1.284 ms**.

### Valoración honesta

La respuesta también fue breve y en español, pero la definición fue
peor que la del 1.7B: «una computación que se basa en un lenguaje de
programación para generar contenido». La ventaja que dio era
tautológica —no explicaba nada— y el inconveniente, velocidad y
calidad limitadas, sí era correcto.

### El compromiso velocidad/calidad, en dos equipos

| Equipo y modelo | Velocidad | Primera palabra |
| --- | ---: | ---: |
| Redmi Note 13 4G · Qwen3 1.7B Q8_0 | 5,16 tokens/s | 4.961 ms |
| iPad 9ª gen. · Qwen3 0.6B Q8_0 | 37,07 tokens/s | 1.284 ms |

Ojo: cambian a la vez el equipo y el modelo, así que no es una
comparación pura de tamaños. Aun así, el contraste enseña el
compromiso: el pequeño en el iPad responde unas siete veces más
rápido y empieza en poco más de un segundo, pero se equivoca más;
el mediano en el Redmi va a ritmo de lectura tranquila y tampoco
acierta la definición, aunque se acerca más.

Para gente cercana, la lección práctica es elegir según el equipo y
no fiarse por la fluidez: a estos tamaños, el cerebrito sirve para
probar, resumir y jugar, comprobando siempre lo que afirma.
