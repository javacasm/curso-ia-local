# Capítulo 3. Instalación base desde cero: elegir motor y arrancar el primer modelo

## 3.1. Qué vamos a instalar exactamente

Un modelo de lenguaje es un archivo grande, pero por sí solo no hace nada. Necesitamos un programa que lo cargue en memoria, reciba nuestras preguntas y genere las respuestas. Ese programa es el **motor de inferencia**.

En este capítulo:

1. Compararemos tres motores: **Ollama**, **llama.cpp** y **LM Studio**.
2. Elegiremos uno como motor principal del curso y explicaremos por qué.
3. Lo instalaremos desde cero en Linux, Windows y macOS.
4. Descargaremos el primer modelo, `qwen3:8b`.
5. Comprobaremos que responde y que usa la tarjeta gráfica.
6. Veremos cómo hablar con él desde otros programas mediante su API local —una API es la forma ordenada en que un programa pide cosas a otro: en vez de teclear en una ventana, le manda peticiones escritas con un formato acordado y recibe respuestas en ese formato—.

> Idea clave: el motor y el modelo son cosas distintas. El motor es el reproductor; el modelo es la película. Podemos cambiar de modelo sin cambiar de motor, y casi todo lo que aprendamos servirá si algún día cambiamos de motor.

## 3.2. Las alternativas · Medio

### Ollama: el camino sencillo y automatizable

Ollama es un programa que descarga modelos, los ejecuta y los ofrece a otros programas a través de una API local. Se maneja con comandos muy cortos:

```bash
ollama run qwen3:8b
```

Ese único comando descarga el modelo si no lo tenemos, lo carga y abre una conversación en la terminal.

Ventajas:

- Instalación muy sencilla en Linux, Windows y macOS.
- Descargar, actualizar y borrar modelos es trivial: `ollama pull`, `ollama list`, `ollama rm`.
- Detecta la GPU y reparte el trabajo entre GPU y CPU sin que tengamos que ajustar capas a mano —las capas son los pisos internos del modelo; repartirlas es decidir cuántos pisos viven en la tarjeta y cuántos en el procesador—.
- Queda funcionando como servicio en segundo plano, listo para que otros programas lo usen.
- Su API local es la que usan Open WebUI, Home Assistant, muchas extensiones de VS Code y las herramientas de agentes que veremos en capítulos posteriores.

Inconvenientes:

- Esconde parte de los ajustes finos: contexto, capas en GPU o muestreo —cómo elige el modelo la siguiente palabra entre las probables; de ahí sale la «temperatura» del capítulo 4— se configuran, pero con menos detalle que en llama.cpp.
- Los modelos se guardan en su propio almacén, no como archivos sueltos que podamos mover a mano con facilidad.

### llama.cpp: el motor de fondo, con control total

llama.cpp es el motor de código abierto que hay debajo de muchas aplicaciones de IA local. Trabaja con modelos en formato **GGUF**, un archivo único que podemos descargar, copiar y mover como cualquier otro fichero.

Ventajas:

- Control total: capas en GPU, tamaño de contexto, cuantización de la KV cache, muestreo y muchos más ajustes.
- Muy ligero y rápido; funciona en casi cualquier equipo, de una Raspberry Pi a un servidor.
- Su servidor, `llama-server`, ofrece una API compatible con la de OpenAI y una pequeña interfaz web.
- Es la referencia cuando queremos exprimir el hardware o entender qué pasa por dentro.

Inconvenientes:

- Más piezas que entender: hay que elegir el archivo GGUF adecuado, la cuantización y los parámetros de arranque.
- Actualizar y organizar los modelos es trabajo nuestro.
- Para un primer contacto, la curva de aprendizaje es mayor.

### LM Studio: todo con ventanas, sin terminal

LM Studio es una aplicación de escritorio con buscador de modelos, chat integrado y servidor local. Todo se hace con clics y deslizadores.

Ventajas:

- La opción más visual: buscar, descargar y probar modelos sin tocar la terminal.
- Muestra de un vistazo si un modelo cabe en nuestro equipo.
- Permite ajustar contexto y reparto GPU/CPU con deslizadores antes de cargar el modelo.
- También ofrece una API local compatible con OpenAI.

Inconvenientes:

- Es una aplicación cerrada: dependemos de lo que su interfaz permita hacer.
- Automatizar tareas con ella es más incómodo que con comandos; para un agente que trabaja solo, encaja peor.
- En Linux se distribuye como AppImage y su soporte es menos pulido que en Windows o macOS.

### Otras opciones que veremos de pasada · Profundiza

- **vLLM** y **SGLang**: motores pensados para servidores que atienden a muchos usuarios a la vez. Potentes, pero excesivos para un portátil y para aprender.
- **MLX**: el marco de Apple para sus chips; interesante en Mac, pero no es multiplataforma.
- **Motores especialistas**, una generación nueva que cambia portabilidad por velocidad en un hardware concreto. Los conocimos por el vídeo de AlehandoroVR sobre Qwen4 (diciembre de 2026) y los investigamos para este curso:
  - **Strata** (Niko1221, MIT): para MoE gigantes en PC de consumo, repartiendo el modelo entre VRAM, RAM y SSD, con los expertos en RAM y una caché en la gráfica que aprende cuáles se usan más. Pide 12 GB de VRAM y 48–64 GB de RAM para lo útil: fuera de la zona de nuestro equipo de referencia.
  - **Basalt** (Jesús Gulfo, MIT, derivado de Strata): solo funciona en NVIDIA Blackwell —la serie RTX 50, como la 5060 del equipo de referencia— y exprime su formato NVFP4 de 4 bits, dejando en RAM los expertos que no caben en VRAM. Es el especialista que más nos toca, pero sus paquetes de modelo son enormes y el proyecto es jovencísimo: para vigilar y probar algún día, no para montar el asistente.
  - **Gufo** (MIT): motor vertical para AMD Strix Halo —Ryzen AI MAX+ con hasta 128 GiB de memoria unificada—, con texto, voz, imagen y vídeo en un solo binario. La misma idea que Apple, en versión AMD.
- **Magnitude** (Apache 2.0): motor abierto que reparte un modelo MoE entre VRAM, RAM y SSD, precargando expertos antes de que la gráfica los pida; tiene instalador Linux, así que sí podríamos probarlo en el equipo de referencia frente a Ollama con un modelo que no quepa entero en 8 GB. Lo conocimos por el «supertutorial para impacientes» de Pablo Ochoa (@OchoaLabs, diciembre de 2026), que lo presentaba como «el de Windows»: al mirar el proyecto resultó ser multiplataforma.
- **Tintero** (MIT), anotado el 23 de diciembre de 2026: servidor local de inferencia que ejecuta Qwen4-35B-A3B —e Inkling-2-Mini— en un PC, con chat en el navegador y API compatible con OpenAI en `http://127.0.0.1:8085/v1`. Se construye sobre el motor Inkling de Project Maya, que a su vez surgió de Strata: la familia de motores especialistas se ramifica. Su README afirma 190,6 tokens/s en una RTX 4070 de 12 GB con el preset de programación —cifra suya, sin verificar aquí—. Pide RTX serie 30/40/50 con 12–16 GB de VRAM y 32 GB de RAM: nuestro Legion, con 8 GB, queda por debajo, así que de momento es para vigilar. Lo conocimos por Javi Santos (@javadex_), que el 22 de diciembre de 2026 contaba 71 tokens/s con Qwen4-35B-A3B en Q4 y 64k de contexto en una RTX 5070 Ti de 16 GB con LM Studio, y por la recomendación de @SergioGMN en sus respuestas.
- **oMLX** (Apache 2.0): servidor solo para Apple Silicon, con la caché KV en dos niveles —RAM y SSD— persistente entre peticiones. Referencia para quien tenga Mac; sin práctica posible en nuestro equipo.

> Ojo: Docker no es un motor de inferencia, aunque aparece en casi todos los tutoriales. Es una forma de empaquetar programas; lo usaremos en capítulos posteriores para la interfaz web y otros servicios, pero quien ejecuta el modelo seguirá siendo Ollama o llama.cpp.

### Tabla comparativa

| Criterio | Ollama | llama.cpp | LM Studio |
|---|---|---|---|
| Facilidad inicial | Muy alta | Media | Muy alta |
| Control fino | Medio | Total | Medio |
| Automatización y agentes | Muy buena | Buena | Limitada |
| Interfaz visual incluida | Básica | Básica en el servidor | Completa |
| Formato de modelo | Su almacén propio | GGUF suelto | GGUF |
| API local | Sí, puerto 11434 | Sí, compatible OpenAI | Sí, puerto 1234 |
| Código abierto | Sí | Sí | No |
| Reparto CPU/GPU | Lo decide él | Lo decides tú, capa a capa | Deslizadores |
| Modelos MoE grandes | Reparte por capas, pero sin reparto fino de expertos: un MoE grande no encaja en poca VRAM | Puede dejar expertos en RAM o disco y subirlos al usarlos | Reparte por capas con deslizadores, sin reparto fino de expertos |
| Contexto | Se configura, con menos detalle | Exacto, token a token | Deslizadores |
| Ideal para | Aprender y construir el asistente | Exprimir y entender el motor | Probar modelos con clics |

Y un dato que pone la tabla en su sitio: Ollama ejecuta los modelos con tecnología de llama.cpp por dentro —lo comprobaremos en este mismo capítulo al mirar `ollama ps`—. No son rivales, son capas: llama.cpp es el motor, Ollama es el coche completo con salpicadero sencillo.

> Idea clave: la regla práctica del curso es Ollama para el día a día y el agente; llama.cpp cuando un modelo no cabe o queremos exprimir el hardware —por ejemplo, un MoE grande repartiendo expertos entre VRAM, RAM y disco, como vimos en el capítulo 2—; y LM Studio para curiosear modelos sin terminal.

## 3.3. Nuestra elección para el curso: Ollama

El motor principal del curso será **Ollama**, por tres razones:

1. **El objetivo es construir un asistente, no pelearnos con el motor.** Ollama nos deja llegar antes a lo interesante: interfaz, documentos, agentes y domótica.
2. **Se automatiza bien.** Todo se hace con comandos y con su API, que es justo lo que necesitarán el agente de Raspberry Pi Press, el mantenedor del *second brain* y el revisor de trabajos: tres programas nuestros hablando con el modelo sin tocar el chat.
3. **Funciona igual en los tres sistemas.** Lo que aprendamos en Linux Mint servirá en Windows y en macOS.

Eso no cierra ninguna puerta: en capítulos posteriores abriremos llama.cpp para entender el control fino, y quien prefiera ventanas puede probar LM Studio en paralelo. Los modelos son los mismos; cambia el reproductor.

> Ojo: instalar dos motores a la vez es posible, pero cada uno descargará sus propias copias de los modelos y ocupará disco. Para empezar, uno solo.

## 3.4. Antes de instalar: tres comprobaciones

1. **Espacio en disco.** El motor ocupa poco; el primer modelo, unos 5,2 GB. Deja al menos 15–20 GB libres para empezar con margen.
2. **Controlador gráfico.** En NVIDIA, `nvidia-smi` debe responder mostrando tu tarjeta. Si no responde, primero hay que arreglar el controlador; sin él, el modelo funcionará solo con CPU y muy despacio.
3. **Conexión a internet para la primera descarga.** Después, el modelo funciona sin conexión. Esa es la gracia de lo local.

En el equipo de referencia ya está todo comprobado: RTX 5060 Laptop con controlador funcionando y 119 GB libres. Aun así, explicaremos la instalación desde cero, como si partiéramos de un equipo limpio.

## 3.5. Instalar Ollama

::: linux

**Linux (ejemplo: Linux Mint).**

Abre una terminal y ejecuta el instalador oficial:

```bash
curl -fsSL https://ollama.com/install.sh | sh
```

:::

::: windows

**Windows.**

Dos caminos equivalentes:

- Descargar `OllamaSetup.exe` desde la página oficial de descargas y ejecutarlo.
- O, en PowerShell:

```powershell
irm https://ollama.com/install.ps1 | iex
```

:::

::: macos

**macOS.**

Descarga la aplicación desde la página oficial, ábrela y arrástrala a Aplicaciones. En el primer arranque ofrecerá enlazar el comando `ollama` para poder usarlo desde la terminal; acepta.

También funciona el mismo instalador que en Linux:

```bash
curl -fsSL https://ollama.com/install.sh | sh
```

:::

### Lo común a los tres sistemas

El comando de Linux y macOS merece explicación pieza a pieza, porque lo veremos más veces: `curl` descarga un archivo de internet, la dirección es el instalador oficial de Ollama, la barra `|` entrega lo descargado al siguiente programa y `sh` ejecuta ese instalador. En Windows, `irm` e `iex` hacen lo mismo en PowerShell: descargar y ejecutar.

> Precaución: ejecutar un script descargado de internet es una decisión de confianza. Hazlo solo desde la dirección oficial. Si quieres revisarlo antes, descárgalo añadiendo `-o install.sh` al comando, ábrelo con un editor de texto y ejecútalo después con `sh install.sh`.

Y en los tres sistemas el resultado es el mismo: Ollama queda funcionando en segundo plano —como servicio del sistema en Linux, en la bandeja junto al reloj en Windows y como aplicación residente en macOS—, arranca solo al encender el equipo y espera peticiones sin que tengamos que abrir nada.

### Comprobar la instalación

En cualquier sistema:

```bash
ollama --version
ollama list
```

El primer comando muestra la versión instalada. El segundo lista los modelos descargados; recién instalado, la lista estará vacía, y eso es normal.

## 3.6. Descargar y arrancar el primer modelo

Con el hardware del capítulo anterior —8 GB de VRAM—, el primer modelo será `qwen3:8b`: unos 5,2 GB de descarga, buen español y capacidad de usar herramientas, que necesitaremos más adelante.

```bash
ollama pull qwen3:8b
```

`pull` significa «traer»: descarga el modelo y lo guarda en el almacén de Ollama. Tardará lo que tarde tu conexión en bajar unos 5 GB.

Después, a conversar:

```bash
ollama run qwen3:8b
```

La primera respuesta tardará unos segundos, porque el modelo tiene que cargarse en la memoria de la tarjeta gráfica. A partir de ahí, la conversación es inmediata. Para salir, escribe `/bye` o pulsa `Ctrl + D`.

Prueba a preguntarle algo como:

```text
Explícame en dos frases qué es un asistente de IA local.
```

> Idea clave: todo esto ha ocurrido en tu ordenador. La única conexión a internet ha sido la descarga inicial del modelo. Puedes desconectar el wifi y seguir conversando.

## 3.7. Comprobar que usa la GPU

Mientras el modelo está cargado, abre otra terminal y ejecuta:

```bash
ollama ps
```

La salida muestra el modelo en memoria y cómo se reparte entre procesador y tarjeta gráfica. Lo que queremos ver es que la mayor parte —idealmente todo— está en la GPU.

En Linux con NVIDIA también puedes mirar la memoria ocupada en la tarjeta:

```bash
nvidia-smi
```

Si el modelo aparece ocupando varios gigabytes de VRAM, todo va bien. Si solo trabaja la CPU y la respuesta va muy lenta, revisa el controlador gráfico antes de culpar al modelo.

El modelo se descarga de la memoria al cabo de unos minutos sin uso, para no ocupar la tarjeta gráfica cuando no hace falta. Es el comportamiento normal.

### Ejemplo real en el equipo de referencia

En el Lenovo Legion del curso, con la RTX 5060 Laptop de 8 GB, la primera comprobación dio esto:

```text
NAME        ID              SIZE      PROCESSOR          CONTEXT    RUNNER      UNTIL
qwen3:8b    500a1f067a9f    6.0 GB    16%/84% CPU/GPU    4096       llamacpp    4 minutes from now
```

Cómo se lee:

- **SIZE 6.0 GB:** el modelo cargado ocupa 6 GB en total, más que los 5,2 GB de la descarga, porque en memoria se suman la KV cache del contexto y el espacio de trabajo.
- **16%/84% CPU/GPU:** el 84 % trabaja en la tarjeta gráfica y un 16 % queda en el procesador. No siempre entra el 100 % en la GPU: parte de la VRAM la ocupan el escritorio, el navegador y otros programas, y Ollama deja un margen de seguridad.
- **CONTEXT 4096:** la ventana de contexto cargada es de 4.096 tokens. Alargarla ocuparía más memoria.
- **RUNNER llamacpp:** por dentro, Ollama ejecuta el modelo con tecnología de llama.cpp. Es la prueba de que los motores no son mundos separados.
- **UNTIL:** el modelo se descargará de memoria en unos minutos si no se usa.

Un reparto 84 % GPU es perfectamente usable, pero deja una lección importante: con 8 GB de VRAM, un modelo de 8B va justo. Cerrar programas que ocupen la tarjeta gráfica puede acercarlo al 100 % GPU y hacerlo más rápido. Lo veremos con detalle en el capítulo de elección de modelos.

La misma comprobación con `nvidia-smi` mostró dónde estaba el resto de la VRAM:

| Proceso | VRAM ocupada |
|---|---:|
| Ollama (`llama-server`) | 4.950 MiB |
| Xorg, el servidor gráfico | 641 MiB |
| Firefox | 382 MiB |
| Bambu Studio | 223 MiB |
| Cinnamon, el escritorio | 48 MiB |
| Otro programa gráfico | 108 MiB |
| **Total** | **6.435 MiB de 8.151 MiB** |

> [!todo] Verificar contra la salida original de `nvidia-smi`: las filas de la tabla suman 6.352 MiB y el total anotado es 6.435 MiB; falta un proceso o sobra una cifra.

Es decir: el escritorio y los programas abiertos ocupaban unos 1,4 GB de VRAM antes de contar el modelo. Por eso un modelo de 6 GB no entra entero en una tarjeta de 8 GB: la tarjeta no está vacía cuando el modelo llega. La GPU trabajaba al 90 %, a 58 °C y con un límite de potencia de 30 W, propio del modo de energía de un portátil.

> Idea clave: la VRAM útil para el modelo no es la VRAM total de la ficha técnica. Es la que queda libre después del escritorio y los programas abiertos. Cerrar el navegador y las aplicaciones gráficas pesadas antes de cargar el modelo puede cambiar el reparto CPU/GPU.

### Medir la velocidad: tokens por segundo

Para saber si el modelo va rápido o lento no basta la sensación: se mide. Añadiendo `--verbose` al comando de conversación, Ollama muestra al terminar un resumen de tiempos:

```bash
ollama run qwen3:8b --verbose
```

En el equipo de referencia, con el reparto 84 % GPU y los programas gráficos abiertos, una respuesta larga dio:

```text
total duration:       1m41.93s
load duration:        568.763µs
prompt eval count:    17 token(s)
prompt eval duration: 10.62s
prompt eval rate:     1.60 tokens/s
eval count:           1382 token(s)
eval duration:        1m31.31s
eval rate:            15.13 tokens/s
```

Cómo se lee:

- **eval rate, 15,13 tokens/s:** la velocidad a la que escribe la respuesta. Como un token viene a ser unas tres cuartas partes de una palabra, son unas 11 palabras por segundo: más rápido de lo que leemos, así que para conversar es cómodo.
- **eval count, 1.382 tokens:** la respuesta fue larga, unas mil palabras. Por eso tardó minuto y medio: no es lentitud, es longitud.
- **prompt eval rate, 1,60 tokens/s:** la velocidad a la que procesó la pregunta antes de empezar a responder. Es la cifra débil: con parte del modelo en CPU, «leer» la pregunta cuesta. Con documentos largos —lo veremos en el capítulo 6, el de RAG: buscar fragmentos de nuestros documentos y pasárselos al modelo para que responda desde ellos— este número importa mucho.
- **load duration, casi cero:** el modelo ya estaba cargado en memoria. La primera pregunta tras encender tarda más, porque hay que cargarlo.

> Idea clave: hay dos velocidades distintas, la de leer la pregunta (*prompt eval*) y la de escribir la respuesta (*eval*). Un modelo repartido entre CPU y GPU puede escribir a velocidad aceptable y aun así tardar en empezar. Medir ambas es la forma de comparar modelos y ajustes sin dejarse llevar por impresiones.

### El experimento completo: antes y después de reiniciar · Medio

Tras reiniciar el equipo y cargar el modelo con el escritorio limpio, la misma comprobación dio:

```text
NAME        ID              SIZE      PROCESSOR    CONTEXT    RUNNER      UNTIL
qwen3:8b    500a1f067a9f    5.6 GB    100% GPU     4096       llamacpp    4 minutes from now
```

El modelo pasó de 84 % a **100 % GPU** sin cambiar ni el modelo ni la tarjeta: solo cambió lo que ocupaba la VRAM antes de cargarlo. También bajó el tamaño total de 6,0 a 5,6 GB, porque ya no hace falta el espacio extra de coordinación entre CPU y GPU.

La lección práctica: si un modelo que debería caber aparece repartido entre CPU y GPU, antes de culpar al modelo hay que mirar qué más ocupa la tarjeta gráfica y, si hace falta, cargar el modelo con el escritorio limpio.

Y la velocidad lo confirma. Repitiendo la misma pregunta de 17 tokens con el modelo ya entero en GPU:

| Medida | 84 % GPU | 100 % GPU | Mejora |
|---|---:|---:|---:|
| Lectura de la pregunta | 1,60 tokens/s | 96,00 tokens/s | 60 veces |
| Escritura de la respuesta | 15,13 tokens/s | 18,40 tokens/s | +22 % |
| Tiempo en empezar a responder | 10,62 s | 0,18 s | de espera a instantáneo |

La escritura mejora un 22 %, que se nota, pero lo espectacular es la lectura: la pregunta pasó de tardar más de diez segundos a procesarse en menos de dos décimas. El cuello de botella de un modelo repartido no es escribir, es leer. Para conversar con preguntas cortas es una molestia; para trabajar con documentos largos sería la diferencia entre usable e inusable.

## 3.8. Hablar con el modelo desde otros programas: la API local · Medio

Ollama no solo sirve para conversar en la terminal. Queda escuchando en tu propio equipo, en la dirección `http://localhost:11434`. «Localhost» significa «este mismo ordenador»: esa dirección no sale a internet; también se escribe como `127.0.0.1`, que es la misma dirección en números. El `11434` final es el **puerto**: dentro de un ordenador, cada programa que escucha usa una «puerta» numerada distinta, para que las peticiones lleguen al programa correcto. Y recuerda qué es una API, de 3.1: la forma ordenada en que un programa pide cosas a otro. Aquí, otros programas le pedirán respuestas al modelo mandando peticiones a esa dirección, en un formato de texto llamado JSON —llaves, comillas y pares nombre-valor, como en el ejemplo de abajo—.

Podemos comprobarlo con un comando que pide la lista de modelos:

```bash
curl http://localhost:11434/api/tags
```

Y pedirle una respuesta con un pequeño programa o con `curl`:

```bash
curl http://localhost:11434/api/generate -d '{
  "model": "qwen3:8b",
  "prompt": "Di hola en una frase",
  "stream": false
}'
```

Esta API es la puerta por la que entrarán, en capítulos posteriores, la interfaz web, VS Code, Home Assistant y nuestros propios programas. Por eso la elección del motor importaba: casi todas las herramientas saben hablar con Ollama.

> Precaución: por defecto, Ollama solo escucha en tu propio equipo. No lo expongas a internet ni a toda la red local sin entender las consecuencias; lo trataremos en el capítulo de seguridad.

## 3.9. Comandos que usaremos a menudo

| Comando | Para qué sirve |
|---|---|
| `ollama list` | Ver los modelos descargados y su tamaño |
| `ollama pull nombre` | Descargar un modelo |
| `ollama run nombre` | Conversar con un modelo en la terminal |
| `ollama ps` | Ver qué modelo está cargado y dónde |
| `ollama stop nombre` | Descargar el modelo de la memoria y liberar la VRAM sin esperar a que caduque solo |
| `ollama show nombre` | Ver la ficha de un modelo: parámetros, cuantización y ventana de contexto de fábrica |
| `ollama rm nombre` | Borrar un modelo y liberar su espacio |
| `ollama --version` | Ver la versión de Ollama |

Con `ollama show qwen3:8b` se ve la ficha completa del modelo, y merece la pena saber leerla, porque responde de un vistazo a casi todo lo que decidimos en el capítulo 4:

- **Arquitectura y parámetros**: de qué familia es y su tamaño real —8,2 mil millones en nuestro 8B, no los 8 redondos del nombre—.
- **Cuantización**: en qué formato están guardados los pesos, normalmente Q4_K_M, la compresión que hace que quepa.
- **Ventana de contexto** de fábrica: cuántos tokens puede tener en cuenta a la vez entre tu pregunta, el historial y su respuesta. Es el dato que hay que mirar cuando una interfaz se queja de que el prompt es más largo que el contexto disponible, tropiezo que veremos en el capítulo 5. Ojo: es el máximo del modelo, no el que se usa por defecto al ejecutarlo, que suele ser menor y se ajusta con `num_ctx`.
- **Capacidades**: si sabe usar herramientas —*tool calling*—, si razona pensando en voz alta o si acepta imágenes. Es la forma rápida de comprobar si un modelo sirve para agentes antes de descargarlo entero.
- **Plantilla de chat y parámetros por defecto**: el formato exacto con el que espera las conversaciones y valores como la temperatura que trae de fábrica. Si un modelo responde raro, con marcas extrañas o sin parar, la plantilla es la primera sospechosa.
- **Licencia y prompt de sistema** que trae incorporado, si lo trae.

Y dos variantes útiles: `ollama show --modelfile nombre` enseña la receta completa con la que se construyó el modelo —de ahí saldremos en el capítulo 5 para crear perfiles propios— y `ollama show --license nombre` muestra solo la licencia.

## 3.10. Errores frecuentes

- **«command not found» al escribir `ollama`.** La instalación no terminó o la terminal es anterior a instalar. Cierra la terminal, abre una nueva y reinténtalo.
- **La descarga se corta.** Vuelve a ejecutar `ollama pull qwen3:8b`: continúa donde iba.
- **Responde muy despacio.** Probablemente está trabajando solo la CPU. Comprueba `nvidia-smi` y `ollama ps`, y enchufa el portátil: con batería, muchos limitan la GPU.
- **En portátiles híbridos, el modo gráfico manda.** No hace falta el modo NVIDIA para que Ollama use la tarjeta: en modo híbrido o bajo demanda (`on-demand`), la pantalla la lleva la gráfica integrada y Ollama despierta la dedicada al calcular. Pero en modo solo integrada —en Linux Mint, `prime-select query` dice `intel` aunque la integrada sea AMD— la dedicada queda apagada, `nvidia-smi` ni responde y Ollama cae a CPU en silencio, con `ollama ps` al 0 % en GPU. Nos pasó el 20 de diciembre de 2026 comparando modelos: velocidades a la mitad sin ningún aviso. Arreglo: `sudo prime-select on-demand`, reiniciar y comprobar con `ollama ps` que el modelo entra en GPU. Al hacerlo, el mismo «Di hola» pasó de 9,64 a 21,00 tokens/s, con la VRAM casi vacía —15 MiB de 8.151— porque la pantalla la lleva la integrada y la dedicada solo calcula.
- **Se queda sin memoria al cargar.** El modelo no cabe con ese contexto. Prueba un modelo menor, por ejemplo `qwen3:4b`, o cierra programas que ocupen la tarjeta gráfica.
- **La API no responde.** Comprueba que el servicio está en marcha; en Linux, `systemctl status ollama`. En Windows y macOS, mira si la aplicación está abierta en la bandeja o la barra de menús.

### Modo gráfico, perfil de energía y Windows · Medio

Conviene no confundir dos ajustes distintos:

- **El modo gráfico es permanente.** En Linux Mint, `sudo prime-select on-demand` queda guardado y sobrevive a los reinicios; solo cambia si lo cambiamos. También se puede cambiar sin terminal: el **applet NVIDIA Prime** de la bandeja del sistema muestra qué gráfica manda y permite elegir modo desde su menú —pide contraseña y reiniciar—. Si el icono no aparece, el paquete se llama `nvidia-prime-applet`. Otra vía gráfica es la página **PRIME Profiles** de NVIDIA X Server Settings, cuando está instalada.

![Menú del applet NVIDIA Prime en Linux Mint, con el perfil activo «NVIDIA a petición»](images/modo-grafico-mint-applet.png)

*Figura 3.1. El applet NVIDIA Prime en Linux Mint: arriba, la gráfica integrada; «Perfil activo: NVIDIA a petición» es el modo híbrido (`on-demand`) que recomendamos; debajo, las opciones para cambiar a solo integrada o a NVIDIA rendimiento.*

- **El perfil de energía es otra cosa.** Ahorro de energía, Balanceado y Rendimiento regulan cuánto puede gastar el equipo —límites de potencia y ventiladores—, pero no encienden ni apagan la tarjeta dedicada. En Ahorro, Ollama seguirá usando la GPU, con un techo de potencia más bajo y algo más lento. Para medir velocidad, Rendimiento y equipo enchufado; para el día a día, Balanceado basta.

En **Windows** el equivalente al modo híbrido se llama **Optimus**: en Lenovo Vantage, «Modo híbrido» activado equivale a nuestro `on-demand` y desactivado deja la dedicada mandando también en pantalla, como el modo NVIDIA de Mint. Los perfiles de energía son los planes de Windows y los modos térmicos del fabricante —en muchos Legion, Fn+Q alterna silencioso, equilibrado y rendimiento—. Ollama en Windows usa la dedicada sin tocar nada mientras el modo híbrido o el dedicado estén activos.

## 3.11. Actividad del capítulo

1. Instala Ollama con el método de tu sistema operativo.
2. Comprueba la versión con `ollama --version`.
3. Descarga `qwen3:8b` —o un modelo acorde con tu ficha de hardware— y conversa con él.
4. Con `ollama ps`, comprueba dónde se ha cargado el modelo.
5. Desconecta el wifi y hazle otra pregunta. Anota qué ha pasado.

## 3.12. Resumen

- El motor de inferencia carga el modelo y genera las respuestas; motor y modelo son piezas distintas.
- Ollama es sencillo y automatizable; llama.cpp da control total; LM Studio es todo ventanas.
- El curso usará Ollama como motor principal, sin cerrar la puerta a los demás.
- `ollama pull` descarga el modelo y `ollama run` conversa con él.
- Con 8 GB de VRAM, `qwen3:8b` es un primer modelo cómodo.
- La API local en `http://localhost:11434` será la puerta para el resto de herramientas.

## Para saber más · Profundiza

- **Equipo de Linux Mint**: applet NVIDIA Prime y modo bajo demanda en las notas de Linux Mint 20. https://www.linuxmint.com/rel_ulyana_mate_whatsnew.php

- **Ollama** (equipo de Ollama y comunidad): documentación, biblioteca de modelos y referencia de su API local, en su web y su repositorio oficial.
- **Georgi Gerganov y la comunidad ggml**: llama.cpp y la biblioteca ggml, el motor de código abierto que hace posible ejecutar modelos grandes en hardware modesto y que Ollama usa por dentro. <https://github.com/ggml-org/llama.cpp>
- **LM Studio** (equipo de LM Studio): documentación de su aplicación y de su servidor local, en su web oficial.
- **Niko1221**: Strata, motor MIT para MoE gigantes repartidos entre VRAM, RAM y SSD. <https://github.com/Niko1221/Strata>
- **Jesús Gulfo**: Basalt, motor MIT solo para NVIDIA Blackwell, derivado de Strata. <https://github.com/jesdga95/basalt>
- **Equipo Gufo**: motor MIT para AMD Ryzen AI con memoria unificada. <https://github.com/gufo-org/gufo>
- **AlehandoroVR**: «Qwen4 35B ¡IA LOCAL a 300 tokens por segundo!» (2026), el vídeo por el que conocimos estos motores especialistas. <https://youtu.be/T2g_1S69FOM>
- **Equipo Magnitude**: motor abierto que reparte modelos MoE entre VRAM, RAM y SSD. <https://github.com/magnitudedev/magnitude>
- **Equipo oMLX**: servidor de inferencia para Apple Silicon con caché KV en RAM y SSD. <https://github.com/jundot/omlx>
- **Sergio Gimeno (@SergioGMN / GodGMN) y equipo Tintero**: servidor local para Qwen4-35B-A3B sobre el motor Inkling de Project Maya, derivado de Strata. <https://github.com/GodGMN/tintero>
- **Javi Santos (@javadex_)**: 71 tokens/s con Qwen4-35B-A3B en una RTX 5070 Ti de 16 GB, 22 de diciembre de 2026. <https://x.com/javadex_/status/2135479858281242955>
- **Pablo Ochoa (@OchoaLabs)**: «supertutorial para impacientes» del 22 de diciembre de 2026, por el que conocimos Magnitude, oMLX y Hermes Agent. <https://x.com/OchoaLabs/status/2135324076725911930>
- **Hugging Face**: la plataforma donde la comunidad publica modelos, fichas y variantes cuantizadas; mucho del ecosistema local se apoya en su trabajo. <https://huggingface.co>

## Lista de comprobación del capítulo

- [ ] · Medio: he decidido el motor —Ollama en este curso— sabiendo qué ofrecen llama.cpp y LM Studio y por qué no los elegimos ahora. (En el itinerario básico basta saber que el motor elegido es Ollama.)
- [ ] Ollama está instalado y responde a `ollama --version` en una terminal nueva.
- [ ] El primer modelo está descargado y aparece en `ollama list`.
- [ ] El modelo responde en el chat de terminal con una pregunta en español.
- [ ] He comprobado con `ollama ps` qué parte del modelo va en GPU y cuánto ocupa cargado.
- [ ] He medido la velocidad con `--verbose` y he anotado lectura y escritura en tokens por segundo.
- [ ] Sé cerrar los programas que ocupan VRAM si el modelo no entra entero en la GPU.
- [ ] · Medio: la API local responde en `http://localhost:11434` y sé para qué servirá.
- [ ] Sé parar el modelo con `ollama stop` y liberar la memoria cuando termino.
