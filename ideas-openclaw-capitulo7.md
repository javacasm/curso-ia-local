# OpenClaw en el Legion: plan de prueba para el capítulo 7

Preparado el 21 de diciembre de 2026, tras decidir usar OpenClaw como plataforma de agente personal en local (capítulo 7) y sus canales de mensajería (capítulo 8). Sin tocar el repo: es una ficha de viabilidad y de prueba segura para cuando lleguemos ahí.

## El dato que cambia el plan

Nuestro modelo principal, `qwen3:8b`, tiene contexto máximo de 40K (tabla del capítulo 4). OpenClaw, en cambio, está pensado para contextos grandes:

- La configuración automática descarta modelos con ventana efectiva por debajo de 16.384 tokens.
- Con Ollama, OpenClaw pide 32.768 tokens por defecto.
- La documentación de Ollama sugiere al menos 64.000 tokens para agentes y herramientas de programación, y las recetas de llama.cpp gestionado de OpenClaw cargan con 65.536.

Conclusión: con `qwen3:8b` podemos trabajar a 32K —dentro de su máximo—, pero nunca llegar a los 64K recomendados. Eso no lo invalida para automatizaciones sencillas, pero hay que medirlo y contarlo, no darlo por supuesto. Además, a 32K la KV cache ocupa memoria extra sobre los 5,6 GB que ya ocupa el modelo a 4K: hay que comprobar con `ollama ps` si sigue entero en los 8 GB de VRAM o si reparte con CPU.

## Candidatos a probar en el Legion (8 GB VRAM + 32 GB RAM)

1. **`qwen3:8b` a 32.768 tokens** — el que ya tenemos; sirve de línea base y de diario de uso («esto es lo que da nuestro modelo de siempre»).
2. **`qwen3.5:4b`** — la receta de OpenClaw para equipos de 8 GiB; descarga de 3,3 a 4,0 GB en Ollama, Apache 2.0, con llamadas a herramientas. Al ser pequeño deja sitio para contexto de 64K en VRAM.
3. **`qwen3.5:9b`** — receta para 16 GiB, contexto nativo de 256K, descarga de 6,6 a 7,6 GB: en el Legion probablemente reparta entre GPU y RAM a 64K; interesante como experimento de «qué pasa si nos pasamos».

La comparación justa: mismas tareas de agente con los tres (leer un fichero de la carpeta acotada, resumirlo, crear una nota, programar un recordatorio), anotando aciertos de llamada a herramientas, tiempo y reparto CPU/GPU. Como en el capítulo 4: medir velocidad sin leer el resultado engaña.

## Instalación: la vía corta y sus trampas

- `ollama launch openclaw` instala OpenClaw, configura Ollama como proveedor y arranca el Gateway. No fija la longitud de contexto: hay que ponerla nosotros.
- OpenClaw habla con la API nativa de Ollama en `http://127.0.0.1:11434`. **Nunca** la dirección `/v1` compatible con OpenAI: rompe las llamadas a herramientas.
- Requiere Node.js reciente (24.16+ en la línea 24, o 26.1+): comprobar `node --version` en Mint antes de empezar, es un buen «error frecuente» para el capítulo.
- La búsqueda web que el lanzador activa con modelos locales exige `ollama signin`: en el curso, desactivarla o explicarla, porque rompe el «todo local» del principio.

## Seguridad: el orden importa

La propia documentación de OpenClaw avisa de que con modelos pequeños el riesgo de inyección de instrucciones (que un texto que el agente lee le ordene hacer otra cosa) es alto, y el sandbox viene desactivado por defecto: el agente puede ejecutar comandos como nuestro usuario. Por eso la prueba se hace por fases, y así se contará en el capítulo:

1. **Sin canales**: solo terminal/web local, carpeta de trabajo acotada y vacía de cosas importantes, aprobaciones de herramientas activadas.
2. **Sandbox activado** (Docker, que ya tenemos del capítulo 5) antes de darle ficheros reales.
3. **Un canal** (Telegram, por ejemplo) solo al final, con emparejamiento de remitente aprobado; nada de conectar WhatsApp el primer día.
4. Nada de correo o web sin filtrar con el modelo pequeño hasta medir cómo se comporta: es justo el caso que la documentación desaconseja.

## Qué anotar para el diario de uso

- Fecha, versión de OpenClaw y de Ollama, modelo y contexto exactos.
- `ollama ps` en cada prueba: tamaño cargado y reparto CPU/GPU.
- Las tareas que salieron, las que no, y los fallos literales (llamadas a herramientas mal formadas, bucles, etc.).
- Crédito: OpenClaw es de Peter Steinberger, licencia MIT; citar su documentación y la de Ollama en «Para saber más».

## Referencias consultadas el 21/12/2026

- Documentación de OpenClaw sobre modelos locales y seguridad, resumida en: https://clawdocs.org/guides/local-models
- Guía de modelos locales para OpenClaw (recetas por memoria, tamaños y licencias): https://solorack.com/es/blog/best-local-models-for-openclaw/
- Guía de OpenClaw con Ollama (contexto de 64k, sandbox desactivado por defecto, Node): https://hearthscale.com/blog/openclaw-local-model
- Qué es OpenClaw (autor, licencia MIT, origen como Clawdbot en noviembre de 2025): https://www.datacamp.com/es/blog/what-is-openclaw


## Hermes Agent como alternativa (añadido el 23/12/2026)

Conocido por el post de Pablo Ochoa (@OchoaLabs, 22/12/2026). Agente personal abierto (MIT) de Nous Research: https://github.com/NousResearch/hermes-agent — memoria persistente, habilidades reutilizables que escribe tras las tareas, tareas programadas y pasarela a Telegram/Discord/Slack/WhatsApp; funciona con modelos en la nube o endpoint local (Ollama, llama.cpp…).

**Trampa de contexto:** exige un modelo con al menos 64.000 tokens de contexto y rechaza al arrancar los que no llegan. Nuestro qwen3:8b en Ollama anuncia 40.960, así que tal cual no arrancaría: habría que subir num_ctx asumiendo la memoria extra de la KV cache en 8 GB de VRAM, o elegir otro modelo. Comparar en el capítulo 7 junto a OpenClaw, con seguridad y permisos como requisito previo.

## Profundizar: razonamiento y herramientas (24/12/2026)

Pedido por el usuario tras la explicación cualitativa añadida al
capítulo 0 («¿Y cómo razona? ¿Y cómo usa herramientas?»): en el
capítulo 7, ya sabiendo más, profundizar en qué son las herramientas
(tools), el ciclo pedir-ejecutar-devolver, formatos de llamada,
errores típicos de modelos pequeños al dictar la petición y cómo se
comprueba que la herramienta se ejecutó de verdad.

## Ejemplo: la boda de los agentes de OpenAI (diciembre de 2026)

Anotado como diario en el capítulo 1. Para el capítulo 7: límites explícitos, criterio de fin comprobable y supervisión de lo que los subagentes se dicen entre ellos.

## Complemento: los artículos de santi sobre harness engineering (28/12/2026)

A petición del autor, como complemento del capítulo de agentes. Crédito a santi (@santtiagom_):

- «Harness Engineering: explicado desde cero» (12/09/2026, artículo largo): https://x.com/santtiagom_/status/2098782814837543075
- «Harness engineering en 5 páginas» (27/12/2026, versión visual): https://x.com/santtiagom_/status/2137208118866043232

Idea a desarrollar con palabras propias: el modelo solo recibe y devuelve texto, decide y pide; el harness —el envoltorio, todo lo que rodea al modelo y ejecuta por él— hace el resto. Nueve piezas: seis que da al modelo (herramientas, bucle, memoria, contexto, un lugar donde trabajar y objetivo con verificación) y tres que da a la persona (permisos y límites, observabilidad y evaluaciones). Dato de su resumen visual: mejorando solo el harness, un agente pasó del 52,8 % al 66,5 % en 89 tareas; de 13 pasos, el harness hace 8, el modelo 3 y la persona 2. Casos que cita: producto interno de OpenAI sin código humano, LangChain del puesto 30 al top 5 de Terminal Bench 2.0 sin cambiar el modelo y Anthropic con el mismo modelo rindiendo distinto según la configuración. Fuentes originales que enlaza: openai.com/index/harness-engineering, langchain.com/blog/improving-deep-agents-with-harness-engineering, langchain.com/blog/the-anatomy-of-an-agent-harness, anthropic.com/engineering/harness-design-long-running-apps, anthropic.com/engineering/effective-harnesses-for-long-running-agents y anthropic.com/engineering/effective-context-engineering-for-ai-agents. Al redactar el capítulo: presentar «harness» en llano antes de usar el término y citar a santi en «Para saber más».

## Ruta de SONIA para el primer agente (29/12/2026)

Crédito a SONIA (@soniacuts), «tu primer agente de IA en 10 páginas y sin programar» (28/12/2026): https://x.com/soniacuts/status/2137623972606779581

Ruta a seguir en el capítulo 7, con palabras propias: elegir una tarea pequeña, repetida y reversible; escribir el encargo en cinco partes —objetivo, pasos, límites, dudas y entrega—; darle solo las herramientas necesarias; nota fija de memoria sin secretos; límites en tres niveles —solo, preguntar, nunca—; entender el bucle mira-decide-hace-comprueba; probarlo con cinco casos —fácil, dato ausente, publicidad, persona molesta y orden escondida— anotando fallos y corrigiendo con una frase por fallo; programar el horario tras superar las pruebas; y mejorar con una regla por error.

## Voz para el capítulo 8: speech-to-speech de Hugging Face

Anotado el 2 de enero de 2027 a partir del post de Miguel Ángel Durán (@midudev) del 31 de diciembre de 2026: **speech-to-speech**, proyecto abierto de Hugging Face (Apache 2.0) para montar agentes de voz en local que escuchan, piensan y responden hablando, con interrupción mientras hablan y compatibilidad con la API Realtime de OpenAI. Pide unos 16 GB de VRAM —en Windows y Linux recomienda 24 GB con NVIDIA—, así que en el Legion de 8 GB no entra tal cual: en el capítulo 8 habrá que montar el bucle con piezas que sí caben, TinyASR para escuchar y ZONOS3-Mini para hablar, y citar este proyecto como referencia de cómo se estructura. Crédito a midudev por darlo a conocer y a Hugging Face por el proyecto. <https://x.com/midudev/status/2138622499524862253> y <https://github.com/huggingface/speech-to-speech>
