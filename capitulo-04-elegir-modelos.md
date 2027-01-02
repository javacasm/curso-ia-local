# Capítulo 4. Elegir modelos: tamaño, cuantización, contexto y especialidades

## 4.1. No hay «el mejor modelo», hay el modelo adecuado

Ya tenemos un motor, Ollama, y un primer modelo funcionando entero en la GPU: `qwen3:8b`, a 18,40 tokens por segundo en el equipo de referencia. La pregunta natural es: ¿es este el modelo que usaremos para todo?

La respuesta corta es no. Un asistente completo usa varios modelos, igual que un taller tiene varias herramientas:

- un modelo general para conversar y razonar;
- uno rápido y pequeño para tareas sencillas y frecuentes;
- uno especializado en código para programar;
- uno con visión para entender imágenes;
- uno de *embeddings* para buscar en documentos.

En este capítulo aprenderemos a leer la ficha de un modelo, a decidir si cabe en nuestro equipo y a elegir según la tarea. Y probaremos varios en el equipo de referencia, midiendo como en el capítulo anterior.

> Idea clave: elegir modelo es equilibrar cuatro cosas: calidad, velocidad, memoria y capacidades. Mejorar una suele empeorar otra. El arte está en saber cuál importa en cada tarea.


### Los modelos que descargamos frente a los de la nube

Antes de elegir, conviene situar lo que descargamos en el mapa completo, porque hay cuatro ligas y se confunden:

- **Modelos frontera**: los más capaces del momento —los Claude, GPT o Gemini de gama alta—. Viven solo en los centros de datos de sus empresas, con cientos de miles de millones de parámetros o más, y no se pueden descargar: se usan por suscripción o pagando por uso. Son la referencia de lo que la IA sabe hacer hoy, y también lo que más cuesta y menos privacidad ofrece.
- **Suscripciones**: no compras un modelo, alquilas acceso con límites —mensajes por horas, contexto máximo, funciones—. El plan normal ronda los 22–23 €/mes y el intensivo, los 103–109 €/mes en España a finales de 2026; el cálculo frente a comprar equipo está en el capítulo 2.
- **Versiones gratuitas**: la misma casa, con el grifo más cerrado: modelos menores o el grande con límites estrictos, a veces con anuncios. Sirven para probar y para uso ocasional, pero el límite llega justo cuando el trabajo se pone interesante.
- **Modelos descargables**, los de este curso: pesos que bajas y ejecutas en tu equipo, de 1B a 70B según la memoria que tengas. Son de una a dos generaciones por detrás de la frontera en capacidad —un 8B local no razona como un modelo frontera—, pero a cambio no tienen cuotas, no caducan, funcionan sin internet y tus datos no salen de casa. Además, cada año la distancia se acorta: lo que hoy hace un 70B en casa se parecía a la frontera de hace dos años.

¿Y cuánto miden los de la nube? No lo sabemos: Anthropic, OpenAI y Google no publican el número de parámetros de sus modelos frontera, y todo lo que circula son estimaciones externas con márgenes enormes —de cientos de miles de millones a varios billones según el método—. Lo que sí se puede decir sin inventar: son órdenes de magnitud mayores que lo que cabe en casa —nuestro 8B frente a, como mínimo, decenas o cientos de veces más— y por eso viven repartidos entre muchas gráficas de centro de datos. Cuando veas una cifra exacta de parámetros de un modelo cerrado, trátala como rumor, no como dato.

La forma sensata de combinarlos, y la que practicaremos: lo local para el día a día, lo privado y lo repetitivo; la nube, si se usa, para la tarea difícil puntual que el modelo de casa no resuelve.

## 4.2. Anatomía del nombre de un modelo

Los nombres parecen códigos, pero cada pieza significa algo. Ejemplo: `qwen3:8b`.

- **qwen3**: la familia y su generación. Qwen es la familia de Alibaba; el 3, su tercera generación.
- **8b**: el tamaño, unos 8.000 millones de parámetros. La «b» viene de *billion* en inglés.

Otros ejemplos: `llama3.1:8b` es la familia Llama de Meta, versión 3.1, tamaño 8B. `gemma3:4b` es la familia Gemma de Google, 4B. `qwen2.5-coder:7b` añade «coder»: está especializado en código.

A veces verás sufijos como `-instruct` o `-base`:

- **Base**: el modelo tal cual salió del entrenamiento. Completa texto, pero no está enseñado a conversar ni a seguir instrucciones. Casi nunca es el que queremos.
- **Instruct** (o *chat*): el mismo modelo, enseñado después a responder preguntas y seguir instrucciones. Es el que usamos. En Ollama, las etiquetas normales ya son la versión instruct.

## 4.3. Parámetros: el tamaño del cerebro

Los **parámetros** son los números internos que el modelo ajustó durante su entrenamiento. Son, en cierto modo, su conocimiento y su capacidad de razonar, guardados en forma de cifras.

Regla general: dentro de una misma familia, más parámetros significa respuestas mejores y más lentas, y más memoria ocupada. Un modelo de 4B es rápido y cabe en cualquier sitio, pero se equivoca más y razona peor que su hermano de 14B.

Pero ojo con comparar familias distintas solo por el número: un modelo moderno de 4B puede superar a uno antiguo de 7B, porque el entrenamiento también mejora. El tamaño orienta; no sentencia.

### Modelos MoE: grandes pero con truco · Profundiza

Algunos modelos llevan la etiqueta **MoE** (*Mixture of Experts*, mezcla de expertos). Por dentro tienen muchos parámetros, pero en cada token solo se activa una parte, los «expertos» adecuados para ese trozo de texto.

Ejemplo: un modelo «30B-A3B» tiene 30.000 millones de parámetros en total, pero activa unos 3.000 millones por token. Resultado: responde con velocidad parecida a un modelo de 3B, pero ocupa en memoria como uno de 30B. Para nuestro equipo de 8 GB de VRAM no caben; los mencionamos porque aparecerán en las fichas y conviene no confundirse.

## 4.4. Cuantización: comprimir sin romper

Un parámetro, tal cual sale del entrenamiento, ocupa 2 bytes. Un modelo de 8B ocuparía así unos 16 GB: no cabría en nuestra tarjeta.

La **cuantización** guarda cada parámetro con menos precisión, como guardar una foto en JPEG en vez de en bruto: ocupa mucho menos y apenas se nota la pérdida. Las versiones habituales:

| Cuantización | Bytes por parámetro | Modelo de 8B | Calidad |
|---|---:|---:|---|
| FP16 (sin comprimir) | 2 | ~16 GB | La original |
| Q8_0 | 1 | ~8 GB | Prácticamente igual |
| Q5_K_M | ~0,7 | ~5,6 GB | Muy buena |
| Q4_K_M | ~0,6 | ~4,8 GB | Buena, el equilibrio habitual |
| Q3_K_M | ~0,45 | ~3,6 GB | Se nota la pérdida |
| Q2_K | ~0,35 | ~2,8 GB | Pérdida clara, último recurso |

En Ollama, la etiqueta normal de cada modelo —`qwen3:8b`, por ejemplo— ya viene en **Q4_K_M**, el equilibrio que casi todo el mundo usa. Por eso la descarga fue de 5,2 GB y no de 16.

> [!todo] Aclarar las cuatro cifras del 8B que aparecen en el curso —4,8 GB de pesos en la tabla de arriba, 5,2 GB de descarga, 5,6 GB cargado entero en GPU y 6,0 GB cargado repartido— explicando qué incluye cada una (pesos, fichero con sus extras, KV cache y espacio de trabajo). Y contextualizar 18,40 tokens/s (cap. 3, una respuesta) frente a 22,3 tokens/s (mediana del script, cap. 4).

> Idea clave: ante la duda entre un modelo grande muy comprimido y uno menor en Q4_K_M, suele ganar el menor bien comprimido. Un 14B en Q2 no supera a un 8B en Q4, y encima va más lento.

## 4.5. La ventana de contexto: la memoria de la conversación

La **ventana de contexto** es cuánto texto puede tener presente el modelo a la vez: la conversación, las instrucciones y los documentos que le pasemos. Se mide en tokens.

- 4.096 tokens: unas 3.000 palabras. Para preguntas sueltas basta; para una conversación larga o un documento, se queda corto y el modelo «olvida» el principio.
- 32.768 tokens (32K): unas 24.000 palabras, un informe largo.
- 128K o más: libros enteros, en teoría.

Dos trampas importantes:

1. **El contexto máximo de la ficha no es el que se usa por defecto.** Ollama carga por defecto 4.096 tokens en tarjetas con menos de 24 GB de VRAM, como comprobamos con `ollama ps`. El modelo admite más, pero hay que pedirlo.
2. **El contexto ocupa memoria.** La KV cache crece con cada token de contexto. Un modelo que cabe justo con 4K puede dejar de caber con 32K y pasar a repartirse entre CPU y GPU, con la caída de velocidad que ya medimos.

Por eso elegir modelo y elegir contexto van juntos: en 8 GB de VRAM, un modelo de 4B deja sitio para contextos largos; uno de 8B obliga a contextos cortos o a cerrar todo lo demás.

### La temperatura: cuánto se arriesga al elegir · Medio

El modelo no elige siempre la palabra más probable: sortea entre las probables, y la **temperatura** regula cuánto se arriesga en ese sorteo.

- **0**: casi siempre la más probable. Respuestas previsibles y repetibles; para clasificar, extraer datos de un ticket o responder siempre igual.
- **0,7**: el equilibrio habitual para conversar, resumir o redactar.
- **1 o más**: más variedad y más riesgo de desvarío; para inventar nombres, cuentos o ideas, aceptando que a veces se salga del carril.

La temperatura no hace al modelo más listo ni más tonto: cambia el reparto entre repetir lo seguro y probar lo raro. Por eso, al comparar modelos en este capítulo usamos temperatura baja: queremos medir el modelo, no su suerte en el sorteo.

> [!todo] Experimento en el Legion: la misma pregunta a qwen3:8b con temperatura 0, 0,7 y 1,2, tres veces cada una, y anotar cuánto se repiten las respuestas.

## 4.6. Capacidades: no todos saben hacer lo mismo · Medio

Al leer una ficha, además de tamaño y contexto, hay que mirar las capacidades:

- **Tool calling (llamada a herramientas):** el modelo puede pedir ejecutar funciones concretas —buscar un archivo, encender una luz— en vez de limitarse a responder texto. Imprescindible para agentes; lo veremos en el capítulo 7. Qwen3 y Llama 3.1 lo traen.
- **Thinking (razonamiento):** algunos modelos «piensan» antes de responder, generando un borrador interno. Mejora en problemas difíciles, pero tarda más y gasta contexto. Qwen3 permite activarlo y desactivarlo.
- **Visión:** el modelo acepta imágenes además de texto: describir una foto, leer una captura de pantalla, revisar un esquema. Gemma 3 en sus tamaños 4B, 12B y 27B lo incluye. A los modelos que aceptan más de un tipo de entrada —texto e imagen, por ejemplo— se les llama **multimodales**.
- **Embeddings:** modelos especiales que no conversan: convierten textos en listas de números para medir parecidos de significado. Son la base de buscar en nuestros documentos, capítulo 6.
- **Idiomas:** no todos dominan el español igual. Qwen, Gemma y Llama lo manejan bien; conviene probarlo con nuestras propias preguntas, no fiarse de la ficha.

Dos nombres más que saldrán en fichas y foros. **LoRA**: un adaptador pequeño que se añade a un modelo para cambiar su comportamiento —un estilo, una tarea— sin reentrenarlo entero; ocupa muy poco y se puede activar o quitar. Y la **ablación** —en inglés, *abliterated*—: modificar los pesos para debilitar una conducta aprendida, típicamente la de rechazar peticiones; las versiones «sin censura» se hacen así, y puede dañar otras capacidades, como el razonamiento. Ninguna de las dos cosas la necesitaremos para montar el asistente, pero conviene reconocerlas al leer una ficha.

Y un detalle que no es técnico: la **licencia**. Qwen y Mistral usan licencias permisivas tipo Apache 2.0; Llama y Gemma tienen condiciones propias. Para uso personal y educativo no suele importar; si algún día vendemos una aplicación, habrá que leerla.

### Modelos multimodales: más que texto · Medio

Hasta aquí, el modelo solo leía y escribía texto. Un modelo **multimodal** acepta más de un tipo de entrada —una foto, un audio, un vídeo— además del texto, y responde en texto. La imagen no entra tal cual: una pieza compañera, a veces un fichero aparte como el `mmproj` de llama.cpp, la convierte en algo que el modelo de texto entiende, parecido a como el token trocea las palabras.

Qué modalidades hay en local, de más a menos maduras: **imagen** —describir una foto, leer una captura, sacar la tabla de un ticket, como en el microproyecto del capítulo 1—; **audio** —pasar voz a texto con modelos diminutos como TinyASR, anunciado en diciembre de 2026 con unos 34 MB por paquete y 75 idiomas, cifras de su anuncio sin verificar por nosotros—; y **vídeo**, que en local aún pide equipos grandes, como Muse Glimmer 1.5.

En nuestros 8 GB de VRAM, el multimodal de la caja de herramientas es `gemma3:4b`: 3,4 GB de descarga y visión incluida. La práctica de visión en el Legion —describir una imagen propia y leer un ticket— queda pendiente de medir en tiempo y aciertos antes de recomendarlo para el escaneador de tickets.

> [!todo] Práctica de visión con gemma3:4b en el Legion: describir una imagen y leer un ticket, con tiempo y aciertos.

## 4.7. Candidatos para 8 GB de VRAM

Con la ficha del equipo de referencia —RTX 5060 Laptop de 8 GB, 32 GB de RAM—, estos son los modelos que merece la pena conocer. Tamaños de descarga en Q4_K_M, comprobados en diciembre de 2026:

| Modelo | Descarga | Contexto máximo | Para qué |
|---|---:|---:|---|
| `qwen3:4b` | 2,5 GB | 256K | Rápido, contextos largos, tareas frecuentes |
| `qwen3:8b` | 5,2 GB | 40K | General principal, herramientas y razonamiento |
| `llama3.1:8b` | 4,9 GB | 128K | General clásico, muy buen tool calling |
| `mistral:7b` | 4,4 GB | 32K | General rápido y obediente |
| `gemma3:4b` | 3,4 GB | 128K | Visión y texto en poco espacio |
| `qwen2.5-coder:7b` | 4,7 GB | 32K | Programación |
| `qwen3:14b` | 9,3 GB | 40K | No cabe en GPU: experimento de reparto CPU/GPU |
| `bge-m3` | 1,2 GB | 8K | Embeddings multilingües para documentos |
| `nomic-embed-text` | 0,27 GB | 8K | Embeddings ligeros, el clásico para empezar |
| Muse Glimmer 1.5 (30B) | 17–18 GB en 4 bits | 1M+ | Agentes y código en local; no cabe entero en 8 GB de VRAM |

La estrategia del curso será una **caja de herramientas**, no un único modelo:

- `qwen3:8b` como modelo general principal.
- `qwen3:4b` cuando importe la velocidad o el contexto largo.
- `qwen2.5-coder:7b` para programar.
- `gemma3:4b` para imágenes.
- Un modelo de embeddings para los documentos: servirá para preguntar sobre la colección de Raspberry Pi Press, enlazar el *second brain* y comparar trabajos de alumnos por similitud de significado en el revisor automático.

> Diario del curso, 19 de diciembre de 2026: hoy mismo, mientras estamos componiendo este curso, ha salido Muse Glimmer 1.5. Este libro no se escribe desde una torre de marfil: es un diario de uso, y cuando aparece un modelo nuevo lo anotamos, lo situamos en la lista y, si el equipo lo permite, lo probamos y contamos el resultado con fecha. Así el lector ve también la velocidad a la que se mueve este mundo.

- **Muse Glimmer 1.5**, de Meta Superintelligence Labs (diciembre de 2026), como modelo a vigilar: 30.000 millones de parámetros, pesos abiertos con licencia Apache 2.0, entrada de texto, imagen y vídeo, contexto de más de un millón de tokens y orientación a agentes y programación en local. En 4 bits necesita unos 17 GB de memoria combinada, así que en el equipo de referencia no entraría entero en los 8 GB de VRAM: tocaría repartirlo con la RAM y perder velocidad, o esperar a una tarjeta mayor. Queda en la lista como referencia de hacia dónde va el hardware local, no como modelo principal del curso.
> Diario del curso, 21 de diciembre de 2026: dos días después, @NFT_Chen difundió en X una versión comunitaria «sin censura» de Muse Glimmer 1.5 con cuantizaciones más pequeñas: una IQ2_XXS de 7,96 GB, presentada como apta para equipos con 8 GB de memoria, y una Q4_K_M de 16,94 GB que, según el post, conserva un 94 % de concordancia Top-1 —es decir, en el 94 % de los casos elige la misma siguiente palabra que el modelo sin comprimir; es una forma de medir cuánto daña la compresión, parecida a la **perplejidad**, que mide cuánto se «sorprende» el modelo ante un texto: cuanto menor, mejor lo predice—. También citaba contexto de 262K, entrada de imágenes con un fichero `mmproj` aparte —el fichero compañero que en llama.cpp hace de «ojos» del modelo, convirtiendo la imagen en algo que el modelo de texto entiende— y una ablación de AtomicChat que reduciría los rechazos casi a cero. Son cifras del post, no verificadas por nosotros. Y ojo con el titular: IQ2_XXS cuantiza a unos 2 bits, una compresión muy agresiva que puede costar mucha calidad, y 7,96 GB de fichero en 8 GB de VRAM deja casi nada para el contexto y el escritorio. La lectura honesta es que Glimmer pasa de «modelo a vigilar» a «modelo probable en nuestro equipo», en dos sabores: IQ2_XXS entero en GPU con contexto corto, o Q4_K_M repartido entre VRAM y RAM. La prueba real queda pendiente y, cuando se haga, se contará aquí con fecha.

### Una clasificación independiente de modelos locales · Profundiza

> Diario del curso, 22 de diciembre de 2026: @HBDS791095 difundió en X que Hugging Face ya tiene una clasificación de modelos locales, el *Local LLM Leaderboard* de OpenEvals, anunciada ese día por Niels Rogge, de Hugging Face, tras quemar 12.000 horas de GPU. Hasta ahora, elegir modelo local era un poco a ciegas: cifras del fabricante y vídeos sueltos. Una tabla independiente, con el mismo examen para todos, es justo lo que necesitamos para comparar sin engañarnos, como veremos en la siguiente sección.

La metodología, en sencillo: el índice —*Local AI Intelligence Index*— es la media de dos exámenes de agente programador, **DeepSWE** (113 tareas de ingeniería de software) y **Terminal-Bench** 2.1 (88 tareas de terminal Linux), con un solo intento por tarea, el mismo programa arnés para todos —el programa que pone el examen: presenta cada tarea al modelo, recoge lo que hace y lo puntúa, igual para todos— y un contexto de 262.144 tokens. Y lo más importante para nosotros: cada fila no es «el modelo» en abstracto, es **una cuantización concreta con su motor**, con columnas de memoria, coste y tiempo por tarea. Se puede filtrar por hardware, motor y memoria, buscando el mejor equilibrio entre inteligencia y memoria.

Datos de la primera lectura, con las cautelas de abajo: arriba queda DeepSeek-V4.1-Flash, con 83,4 en su fila de referencia por API —esa no es local— y 82,65 en una cuantización que pide unos 201 GB de VRAM, fuera de cualquier casa. Muse Glimmer 1.5 saca 77,1 en Q8_0 y **70,25 en NVFP4** —un formato de compresión de 4 bits propio de las tarjetas NVIDIA recientes— **ocupando unos 21 GB**, pensado para tarjetas de 24 GB; en nuestro equipo de 8 GB no entra entero, pero sirve de referencia. Dos lecciones que conectan con este capítulo: comprimir demasiado destroza —una cuantización de 1 bit de Qwen4 cae al 17,7 % en DeepSWE— y la copia «sin censura» de Qwen4 puntúa igual que la original (58,8 frente a 58,7), aunque un análisis independiente advierte de que la tabla no mide la seguridad ante instrucciones inyectadas por terceros: ahí la copia abliterada obedeció al atacante en el 35 % de los casos y la original en el 0 %. Capacidad y seguridad son columnas distintas.

> Ojo: es una versión 0.1 en vista previa, con filas provisionales que cambiarán, intervalos de confianza amplios —el margen de error de cada nota: con 113 tareas y un solo intento, la nota «de verdad» podría estar varios puntos arriba o abajo— y mediciones hechas en tarjetas de servidor, no domésticas: la memoria es comparable, la velocidad no. Comprobamos que el enlace es el Space oficial de OpenEvals en Hugging Face; las cifras vienen de la tabla y de quienes la leyeron el 22 de diciembre, no de pruebas nuestras.

### Diario de uso: Nemotron Bolt, el modelo de NVIDIA que cabe en un pendrive · Profundiza

*Nota del 25 de diciembre de 2026, a partir de un vídeo de PCenPasos (@pcenpasos) que trajo el autor.*

El vídeo presentaba una «IA de NVIDIA que pesa 6 GB, cabe en un pendrive y funciona sin wifi», a 270 tokens/s en una RTX 5070 con LM Studio. Al ir a las fuentes, el modelo es **Nemotron-3.5-Bolt-E4B**, publicado por NVIDIA el 23 de octubre de 2026: unos 8B de parámetros totales con 4B «efectivos», post-entrenado por NVIDIA sobre **Gemma 4** de Google —de ahí que el vídeo dijera «por dentro es Gemma 4»—, contexto de 64K y licencia **OpenMDW-1.1**, con uso comercial permitido según su ficha. El GGUF oficial en Q4_K_M ocupa 6,18 GB: el pendrive es marketing, pero el fichero es real.

La lección interesante es otra: **el tamaño del fichero no es la memoria que ocupa al ejecutarse**. En mediciones ajenas con llama.cpp, ese GGUF de 6,18 GB puso solo unos 3,3 GB en la VRAM de una RTX 2060 Super y escribió a 73,5 tokens/s, porque buena parte de sus parámetros son tablas de embeddings —la parte que convierte palabras en números— que el motor puede dejar fuera de la gráfica. En un Mac mini M4 dio 28,9 tokens/s y en un NUC de 2018 sin GPU, 5,0. Los 270 tokens/s del vídeo, en una 5070 de sobremesa, quedan como cifra del vídeo sin verificar: plausible con pocos parámetros efectivos, pero sin saber si es mediana, pico o lectura.

Para nuestro equipo de referencia es un candidato serio a probar: cabría en los 8 GB de VRAM con más holgura de la que sugiere su fichero, entiende español según el vídeo y su licencia permite uso comercial. Queda anotado para la caja de herramientas, pendiente de pasarlo por las mismas cuatro preguntas que a qwen3:8b antes de recomendarlo. La familia Bolt tiene además un hermano mayor, el 74B-A9B —74B totales, 9B activos, visión incluida—, que ni en cuantización de 2 bits baja de 24 GB: otra liga.

## 4.8. Cómo comparar sin engañarnos · Medio

Las clasificaciones y *benchmarks* de internet —exámenes estándar con las mismas preguntas y la misma puntuación para todos los modelos— orientan, pero la comparación que vale es la nuestra, con nuestras preguntas y nuestro equipo. El método:

1. **Mismas preguntas** para cada modelo: una de explicación, una de razonamiento, una de código, una en español con matices.
2. **Mismas condiciones:** escritorio limpio, modelo entero en GPU —comprobado con `ollama ps`— y misma longitud de contexto.
3. **Medir con `--verbose`:** velocidad de lectura y de escritura, como en el capítulo 3.
4. **Juzgar la respuesta:** ¿es correcta?, ¿es clara?, ¿se inventa cosas?, ¿el español suena natural?

> Ojo: un modelo que responde muy rápido pero mal no sirve; uno brillante que tarda un minuto por respuesta, tampoco para conversar. La velocidad mínima cómoda ronda los 10 tokens por segundo; por encima de 20, la conversación se siente inmediata.

Un truco de velocidad que verás citado en fichas: la **decodificación especulativa**. Un modelo pequeño hace de borrador y propone varios tokens de golpe; el modelo grande los comprueba en bloque y acepta los que coinciden con lo que él habría dicho. Se gana velocidad sin cambiar las respuestas, a costa de tener dos modelos cargados. No lo necesitaremos de momento, pero explica algunas cifras de velocidad sorprendentes.

## 4.9. Práctica: probar otros modelos · Medio

Descarguemos dos candidatos y comparémoslos con nuestro `qwen3:8b`. Primero el hermano pequeño:

```bash
ollama pull qwen3:4b
ollama run qwen3:4b --verbose
```

Hazle la misma pregunta que al 8B y anota las dos velocidades. Después, en otra terminal, comprueba el reparto:

```bash
ollama ps
```

Lo esperable: entra entero en GPU con mucho margen, escribe bastante más rápido y deja sitio para contextos largos. La contrapartida se verá en la calidad de las respuestas difíciles.

En el equipo de referencia, la comprobación dio:

```text
NAME        ID              SIZE      PROCESSOR    CONTEXT    RUNNER      UNTIL
qwen3:4b    359d7dd4bcda    3.2 GB    100% GPU     4096       llamacpp    4 minutes from now
```

Cargado ocupa 3,2 GB —frente a los 5,6 GB del 8B— y deja más de la mitad de la tarjeta libre: sitio para contextos mucho más largos o para tener el escritorio y los programas abiertos sin que el modelo se reparta.

Después, el modelo con visión:

```bash
ollama pull gemma3:4b
ollama run gemma3:4b
```

Y dentro de la conversación, pásale una imagen escribiendo su ruta:

```text
Describe esta imagen: /ruta/a/una/foto.jpg
```

Si describe bien una foto de tu taller, tu impresora 3D o una captura de pantalla, ya tienes el ojo del asistente.

### Resultados reales: qwen3:8b frente a qwen3:4b

Con el script del apéndice, mismas cuatro preguntas en español, contexto de 4.096 tokens y respuestas acotadas a 260 tokens, el equipo de referencia dio:

| Modelo | Cargado | En GPU | Lectura mediana | Escritura mediana |
|---|---:|---:|---:|---:|
| `qwen3:8b` | 5,6 GB | 100 % | 921,4 tok/s | 22,3 tok/s |
| `qwen3:4b` | 3,2 GB | 100 % | 1.238,1 tok/s | 21,9 tok/s |

Dos sorpresas y una lección:

- **La escritura es prácticamente igual** —22,3 frente a 21,9 tokens/s— pese a que el 4B tiene la mitad de parámetros. En esta tarjeta, con este límite de potencia, el modelo pequeño no escribe el doble de rápido. La lectura sí mejora, un 34 %.
- **La calidad no fue comparable.** El 8B respondió en español y resolvió bien la explicación y el código. El 4B, en cambio, gastó los 260 tokens en un borrador interno en inglés —«Okay, I need to explain…»— y no llegó a dar la respuesta final en ninguna de las cuatro preguntas, pese a pedirle que no pensara. Es un comportamiento de esta versión del modelo que hay que conocer: con respuestas acotadas, su «pensamiento» se come el espacio.
- **La lección:** medir velocidad sin leer las respuestas habría declarado ganador al 4B. Leyéndolas, el modelo general del curso sigue siendo `qwen3:8b`, y el 4B queda para tareas donde su comportamiento se controle mejor —contextos largos, procesos en segundo plano— o habrá que ajustarle el modo de pensamiento.

> Ojo: que una respuesta se corte a los 260 tokens no siempre es culpa del modelo: también el 8B se quedó a medias en el razonamiento y en la pregunta de español por responder con mucho formato. Acotar la longitud es útil para comparar, pero hay que distinguir «responde mal» de «responde largo».

**Segunda pasada, 20 de diciembre de 2026.** Repetimos la comparación con el script corregido —API de chat, instrucción de responder directamente en español, `/no_think` y 512 tokens por respuesta—. El 8B completó las cuatro respuestas, incluido el razonamiento de las impresoras con su resultado correcto, 160 minutos. El 4B volvió a gastar los 512 tokens en borrador interno en inglés en las cuatro preguntas: 0 de 4 respuestas completas. La conclusión se refuerza: en esta versión, `qwen3:4b` no obedece la orden de no pensar y no sirve como modelo general con respuestas acotadas.

Ojo con un detalle de esta segunda pasada: ambos modelos corrieron al 0 % en GPU, es decir, solo con CPU, y la velocidad del 8B cayó a la mitad —10,8 tokens/s de escritura; el 4B apenas bajó, a 19,2—. Antes de medir hay que comprobar con `ollama ps` que el modelo está en GPU; si no, la comparación mide el procesador, no la tarjeta.

### Práctica opcional de diario: Muse Glimmer 1.5 en reparto CPU/GPU · Profundiza

Anotada el 19 de diciembre de 2026, el mismo día en que el modelo apareció mientras componíamos el curso. La prueba no busca sustituir al modelo principal, sino medir con honestidad qué pasa cuando un modelo de 30B se reparte entre los 8 GB de VRAM y la RAM del equipo:

1. Descargar una versión GGUF solo si hay espacio libre de sobra en disco: la Q4_K_M —unos 17 GB— para el reparto VRAM/RAM o, desde el 21 de diciembre de 2026, la IQ2_XXS de 7,96 GB difundida por @NFT_Chen para probar si de verdad cabe entera en GPU y qué calidad pierde.
2. Cargarla con contexto corto, 4.096 tokens, y escritorio limpio, cerrando los programas que ocupan VRAM.
3. Anotar el reparto CPU/GPU y el tamaño cargado, como hicimos con `ollama ps`.
4. Hacerle las mismas cuatro preguntas de la comparación del capítulo y medir lectura y escritura.
5. Leer las respuestas y comparar calidad y velocidad con `qwen3:8b`: ¿compensa la espera?, ¿para qué tareas sí y para cuáles no?
6. Anotar en el diario la fecha, la versión exacta del modelo, el tamaño descargado y el resultado, salga bien o mal.

Si la velocidad queda muy por debajo de los 10 tokens por segundo, la conclusión también es útil: este modelo queda para equipos con más VRAM, y nuestro curso sigue con la caja de herramientas de 4–8B.

### Diario de uso: Glimmer 1.5 en 7 GB con Magnitude Elastic · Profundiza

El 29 de diciembre de 2026, Tom Greenwald (@tomgreenwald), del equipo de Magnitude, anunció las cuantizaciones Elastic de Muse Glimmer 1.5: Compact, unos 2 bits y 7,0 GB para GPU de 8 GB; Balanced, unos 3 bits y 10,5 GB; y Precise, unos 4 bits y 14,0 GB. Según sus cifras, aún sin verificar en el curso, conservan el 93 %, 98 % y 99 % del rendimiento en código del modelo completo. La idea de fondo es la precisión mixta continua: en vez de un tamaño fijo por capa, una curva de 1 a 8 bits de la que salen los niveles, con destilación para que el modelo cuantizado se recupere de sus errores. Para nuestro Legion, Compact es el primer Glimmer que cabría entero en VRAM.

> [!todo] Probar Glimmer 1.5 Compact de Magnitude en el Legion y anotar velocidad y aciertos frente a qwen3:8b.

## 4.10. Errores frecuentes

- **Descargar el modelo más grande «por si acaso».** Ocupará disco, tardará en bajar y, si no cabe en GPU, irá lento. Empieza por el que cabe entero.
- **Confundir contexto máximo con contexto cargado.** Mira siempre `ollama ps`: ahí está el contexto real.
- **Juzgar un modelo por una sola respuesta.** Los modelos varían entre respuestas; prueba varias preguntas.
- **Olvidar el español.** Muchos benchmarks son en inglés. Nuestras preguntas de prueba deben ser en español.
- **Acumular modelos sin borrar.** Cada uno ocupa varios GB. `ollama list` para verlos y `ollama rm` para liberar espacio.

## 4.11. Actividad del capítulo

1. Descarga `qwen3:4b` y mide su velocidad con la misma pregunta que usaste para el 8B.
2. Comprueba con `ollama ps` su tamaño cargado y su reparto CPU/GPU.
3. Descarga `gemma3:4b` y pídele que describa una imagen tuya.
4. Anota en una tabla: modelo, tamaño, reparto, velocidad de lectura, velocidad de escritura y tu impresión de calidad.

## 4.12. Resumen

- No hay un único modelo para todo: habrá una caja de herramientas.
- Los parámetros dan capacidad; la cuantización Q4_K_M es el equilibrio habitual entre tamaño y calidad.
- La ventana de contexto ocupa memoria: modelo y contexto se eligen juntos.
- Tool calling, razonamiento, visión y embeddings son capacidades distintas que hay que buscar en la ficha.
- En 8 GB de VRAM, la zona cómoda es 4B–8B en Q4_K_M.
- Comparar bien es medir en nuestro equipo, con nuestras preguntas y en español.

## Apéndice del capítulo 4. El script `comparar-modelos.py` · Profundiza

Comparar modelos a mano —hacer las mismas preguntas, copiar velocidades, anotar impresiones— es lento y se presta a errores. Para eso acompaña a este capítulo un pequeño programa en Python, `comparar-modelos.py`, que automatiza la práctica de la sección 4.9. No hay que saber programar para usarlo, y solo necesita Python y Ollama en marcha.

Qué hace, paso a paso:

1. **Comprueba que los modelos están descargados.** Si falta alguno, no lo descarga por su cuenta: dice el comando `ollama pull` exacto y se detiene. Descargar varios gigabytes debe ser siempre decisión nuestra.
2. **Calienta cada modelo** con una petición de prueba, para que la carga inicial no falsee las medidas.
3. **Anota cómo ha cargado:** tamaño en memoria y porcentaje en GPU, lo mismo que muestra `ollama ps`.
4. **Hace las mismas cuatro preguntas en español** —explicación, razonamiento, código y matices del idioma— a cada modelo, con idénticas condiciones: contexto de 4.096 tokens, temperatura baja —la temperatura es el ajuste que regula cuánto se arriesga el modelo al elegir la siguiente palabra: baja, respuestas más previsibles y repetibles; alta, más variedad y más riesgo de desvarío—, respuestas acotadas y sin «pensamiento» interno. Comparar en igualdad de condiciones es lo que hace útil la prueba.
5. **Mide las dos velocidades** de cada respuesta, lectura de la pregunta y escritura, como hicimos a mano con `--verbose` en el capítulo 3.
6. **Descarga el modelo de la memoria** antes de probar el siguiente, para que no se repartan la VRAM entre ellos.
7. **Guarda un informe** en `resultados-modelos.md`: una tabla resumen con tamaño, porcentaje en GPU y velocidades medianas, y después las respuestas completas de cada modelo para juzgar la calidad.

Se ejecuta así:

```bash
python3 comparar-modelos.py
```

Por defecto compara `qwen3:8b` y `qwen3:4b`; se le pueden pedir otros modelos escribiéndolos detrás:

```bash
python3 comparar-modelos.py qwen3:8b qwen3:4b gemma3:4b
```

Por dentro, el script no hace magia: habla con la API local de Ollama que vimos en el capítulo 3, la misma puerta que usarán la interfaz web y nuestros programas. Es, de hecho, nuestro primer programa que usa el modelo local como pieza: un anticipo del capítulo de desarrollo de aplicaciones.

> Ojo: el script mide velocidad, no calidad. El informe incluye las respuestas completas precisamente para leerlas y decidir con criterio: un modelo rápido que se inventa las respuestas no gana la comparación.


> [!note] Diario · Profundiza · 31 de diciembre de 2026: Juan, un modelo que no charla, decide
> Todos los modelos de este capítulo son de conversación. **Sergio Gimeno (@SergioGMN)** —el mismo de Tintero, en el capítulo 3— presentó «Juan», un modelo especializado solo en tomar decisiones: clasificar, elegir entre opciones, responder sí o no, miles de veces seguidas. Tres tamaños según el equipo, motor y harness propios, pesos abiertos en Hugging Face y API compatible con Jev, el modelo de decisiones de referencia. Según su vídeo, con una RTX 4070 toma 1.000 decisiones en unos 11 segundos, y corre en local incluso sin GPU, preguntándole en JSON. Cifras del anuncio, sin verificar en el curso.
>
> El 1 de enero de 2027, **PolloScript (@Pollicox)** presentó «Juan Chiquito» —juan-nano—, una destilación de Juan de 4.000 a 600 millones de parámetros, con un 74,6 % «en el examen» según su anuncio, sin decir cuál, y pesos en Hugging Face. Un especialista así cabría hasta en el móvil.
>
> La idea que nos importa: en un agente no todo lo tiene que pensar el modelo grande. Un especialista diminuto y rápido puede decidir lo repetitivo —¿este correo es publicidad?, ¿esta foto es un ticket?— mientras el modelo de conversación se reserva para lo difícil. Lo retomaremos en el capítulo 7.
>
> > [!todo] Probar Juan en el Legion: decisiones por segundo sin GPU y con la RTX 5060, y aciertos en una clasificación sencilla, por ejemplo correos o tickets.

> [!note] Diario · Profundiza · 2 de enero de 2027: ZONOS3, la voz que habla —y el truco del apellido «Small»
> **Sergio Gimeno (@SergioGMN)** enseñó el 1 de enero un vídeo con **ZONOS3-Small**, de **Zyphra**, como modelo de síntesis de voz —convertir texto en voz hablada— en local, gratis y sin límites. Investigado: es un modelo de audio completo, no solo de voz: habla, transcribe y traduce, en más de 100 idiomas, clona una voz desde una grabación de referencia y diseña voces desde una descripción, con pesos abiertos bajo licencia Apache 2.0. El truco está en el apellido: «Small» es pequeño solo para un centro de datos. Son 61.000 millones de parámetros en total —3.900 millones activos por paso, es un MoE— y pide una gráfica de servidor H100 de 80 GB: unos 73 GB de memoria en su versión recomendada y 40 GB en la más ligera. En nuestro Legion no cabe ni de lejos.
>
> El que sí nos toca es su hermano **ZONOS3-Mini**, el que la propia Zyphra recomienda para portátiles y móviles: 800 millones de parámetros en total y 100 millones activos, 43 idiomas incluido el español, clonación de voz desde una muestra y 27 voces de fábrica, también Apache 2.0, con motores para CPU, GPU y hasta el navegador. Es la otra mitad de TinyASR: aquel escucha y este habla; juntos son la voz del asistente del capítulo 8. Cifras del anuncio, sin verificar en el curso. Y una cautela que no es técnica: clonar la voz de alguien exige su consentimiento explícito; la licencia cubre el modelo, no las voces que le demos.
>
> > [!todo] Probar ZONOS3-Mini en el Legion: voz en español con una de fábrica y clonada con consentimiento, tiempo por frase y si corre en CPU o pide la RTX 5060.

## Para saber más · Profundiza

- **Equipo Qwen (Alibaba)**: «Qwen3 Technical Report» (2025), el informe técnico de la familia de nuestro modelo principal. <https://arxiv.org/abs/2505.09388>
- **Equipo Gemma (Google DeepMind)**: «Gemma 3 Technical Report» (2025), los modelos multimodales que usaremos para visión. <https://arxiv.org/abs/2503.19786>
- **Equipo Llama (Meta)**: «The Llama 3 Herd of Models» (2024). La publicación de los pesos de Llama en 2023 fue el empujón que hizo despegar todo el ecosistema local. <https://arxiv.org/abs/2407.21783>
- **Mistral AI** (Arthur Mensch, Guillaume Lample, Timothée Lacroix y equipo): «Mistral 7B» (2023), un clásico de los modelos pequeños eficientes. <https://arxiv.org/abs/2310.06825>
- **Equipo Qwen (Alibaba)**: «Qwen2.5-Coder Technical Report» (2024), los modelos de programación de nuestra caja de herramientas. <https://arxiv.org/abs/2409.12186>
- **BAAI (Beijing Academy of Artificial Intelligence)**: BGE-M3, modelo de embeddings multilingüe. <https://arxiv.org/abs/2402.03216>
- **Nomic AI**: Nomic Embed, embeddings ligeros y abiertos. <https://arxiv.org/abs/2402.01613>
- **Meta Superintelligence Labs**: Muse Glimmer 1.5, modelo abierto de 30B para agentes y código en local, con licencia Apache 2.0. <https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4>
- **Equipo Unsloth**: versiones GGUF de Muse Glimmer 1.5 y guía de requisitos de RAM/VRAM para ejecutarlo en local. <https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF>
- **@NFT_Chen**: post del 21 de diciembre de 2026 sobre la versión comunitaria de Muse Glimmer 1.5 en 8 GB, con las cuantizaciones IQ2_XXS y Q4_K_M. <https://x.com/NFT_Chen/status/2134972057654054934>
- **AI/ML API y AtomicChat**: GGUF «sin censura» de Muse Glimmer 1.5 citado en ese post y ablación de la dirección de rechazo. <https://huggingface.co/aimlapi/Muse-Glimmer-1.5-30B-Uncensored-GGUF>
- **NVIDIA**: Nemotron-3.5-Bolt-E4B, post-entrenado sobre Gemma 4 de Google, licencia OpenMDW-1.1. <https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-4GB>
- **PCenPasos (@pcenpasos)**: vídeo divulgativo sobre Nemotron Bolt, diciembre de 2026, por el que lo conocimos. <https://www.tiktok.com/@pcenpasos/video/7713699341382339862>
- **OpenEvals y Hugging Face**: *Local LLM Leaderboard*, clasificación independiente de cuantizaciones y versiones ajustadas de modelos abiertos en pruebas de agente. <https://huggingface.co/spaces/OpenEvals/local-llm-leaderboard>
- **@HBDS791095**: post del 22 de diciembre de 2026 que difundió esa clasificación y el dato de Muse Glimmer 1.5 NVFP4. <https://x.com/hbds791095/status/2135404700656889866>
- **Niels Rogge (Hugging Face)**: anuncio del *Local LLM Leaderboard* el 22 de diciembre de 2026, con la metodología del índice. <https://huggingface.co/spaces/OpenEvals/local-llm-leaderboard>
- **Sergio Gimeno (@SergioGMN)**: «Juan», modelo abierto especializado en tomar decisiones, presentado el 31 de diciembre de 2026. <https://x.com/SergioGMN/status/2138423597907497301> y <https://juan.gimeno.dev>
- **Sergio Gimeno (@SergioGMN)**: «La IA local no necesita alcanzar a los modelos frontera», artículo del 1 de enero de 2027: su evolución en dos meses con una Radeon 7900 XTX y Qwen 4, y la tesis de que para el trabajo cotidiano mandan coste, privacidad y control. <https://x.com/SergioGMN/status/2139126609575645679>
- **Zyphra**: ZONOS3-Small, modelo de audio abierto —voz, transcripción y traducción— para gráficas de servidor, y ZONOS3-Mini, su hermano para portátil y móvil, ambos Apache 2.0. Conocidos por el vídeo de Sergio Gimeno (@SergioGMN) del 1 de enero de 2027. <https://github.com/Zyphra/ZONOS3-Small> y <https://x.com/SergioGMN/status/2139090047739593011>
- **Arif (@arifcreationai)**: lista del 29 de diciembre de 2026 de modelos «sin censura» gratuitos por tamaño de equipo, de 1,27 GB para portátil de 8 GB a 16,55 GB para GPU de 24 GB, todos ediciones de la comunidad. Propuesta del curso: comparar sus resultados con los modelos elegidos en nuestra caja de herramientas, con las mismas cuatro preguntas, antes de recomendar ninguno. <https://x.com/arifcreationai/status/2137885536836866283>
- **Comunidad de cuantizadores** —como TheBloke o bartowski en Hugging Face—: su trabajo paciente de convertir y cuantizar modelos es lo que permite que quepan en nuestras tarjetas. <https://huggingface.co>

## Lista de comprobación del capítulo

- [ ] Sé leer el nombre de un modelo: familia, tamaño en parámetros y variante.
- [ ] Entiendo qué es la cuantización y por qué usamos Q4_K_M como punto de partida.
- [ ] Sé qué es la ventana de contexto y que un contexto mayor ocupa más memoria.
- [ ] He decidido mi caja de herramientas: modelo general, rápido, de código, de visión y de embeddings.
- [ ] Los modelos elegidos están descargados y caben en mi VRAM con margen para el contexto.
- [ ] He comparado al menos dos modelos con las mismas preguntas y he leído las respuestas, no solo las velocidades.
- [ ] He comprobado si algún modelo gasta la respuesta en «pensar» y sé cómo se controla.
- [ ] He revisado la licencia de cada modelo que voy a usar y sé qué permite.
- [ ] Sé qué modelo usaré para cada proyecto transversal y por qué.
- [ ] He anotado en el diario del curso, con fecha, cualquier modelo nuevo aparecido mientras lo componíamos y si lo hemos probado o queda pendiente.
