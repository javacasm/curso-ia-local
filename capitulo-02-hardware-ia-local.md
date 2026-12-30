# Capítulo 2. Hardware necesario y cómo identificar el que tenemos

## 2.1. La pregunta correcta

Antes de instalar nada hay que responder a tres preguntas:

1. **¿Cuánta memoria rápida tengo para cargar el modelo?** Normalmente VRAM de la tarjeta gráfica o memoria unificada en un Mac con Apple Silicon.
2. **¿Cuánta RAM y disco tengo?** Para el sistema, las aplicaciones, los documentos y los modelos descargados.
3. **¿Qué velocidad necesito?** No es lo mismo una respuesta ocasional que un asistente de voz o un agente que hace muchas llamadas seguidas.

La tarjeta gráfica no es obligatoria: un modelo pequeño puede funcionar solo con CPU. Pero la GPU suele marcar la diferencia entre «funciona» y «resulta cómodo de usar».

## 2.2. Piezas que importan

### GPU y VRAM

Como ya vimos, la **VRAM** es la memoria propia de la tarjeta gráfica. Si el modelo cabe entero en VRAM, la generación suele ser mucho más rápida. Si no cabe, parte del trabajo pasa a la RAM y a la CPU, y la velocidad puede caer mucho.

Importan dos cosas:

- **Cantidad de VRAM**: decide qué tamaño de modelo cabe.
- **Ancho de banda de memoria**: cuántos datos puede mover la memoria por segundo; influye en la velocidad de generación, que se mide en **tokens por segundo**. Un token es el trocito de texto con el que trabaja el modelo —a veces una palabra entera, a veces media palabra o un signo—; lo detallamos en 2.3.

![Figura 2.1. Una frase troceada en tokens](images/figura-token.svg)

*Figura 2.1. El modelo lee trozos, no palabras.*

En portátiles con gráfica NVIDIA hay que mirar el modelo exacto: dos portátiles «con RTX» pueden tener VRAM y límites de potencia muy distintos.

¿Por qué en este curso verás casi siempre NVIDIA? No es solo la tarjeta: es **CUDA**, la tecnología de NVIDIA para usar la gráfica como calculadora, para la que casi todo el software de IA se escribe primero. Ollama y llama.cpp funcionan también con gráficas de otras marcas, pero el camino con menos tropiezos hoy es NVIDIA. Por eso el equipo de referencia lleva una RTX.

La otra vía cómoda es Apple: en los Mac con chip Apple Silicon no hay tarjeta separada ni VRAM propia, sino **memoria unificada** compartida entre procesador y gráfica. Un Mac con 32 o 64 GB puede cargar modelos que no caben en una tarjeta doméstica normal, y por eso es una de las máquinas de IA local más queridas. Su límite no es la memoria, sino la velocidad del chip.

### RAM

La RAM se usa para el sistema operativo, la interfaz, los documentos y, si el modelo no cabe en la GPU, también para parte del modelo.

Orientación práctica:

- **8 GB**: solo modelos pequeños y con paciencia.
- **16 GB**: mínimo razonable para empezar.
- **32 GB**: cómodo para trabajar con modelos medianos, Docker —el sistema de contenedores del capítulo 5—, VS Code —el editor de código— y documentos a la vez.
- **64 GB o más**: útil para modelos grandes en CPU, varias herramientas o un servidor doméstico.

### CPU

La CPU importa para cargar el modelo, procesar documentos, ejecutar herramientas y, si no hay GPU suficiente, generar texto. Un procesador moderno con varios núcleos ayuda, pero para modelos de lenguaje la memoria suele ser el límite antes que la CPU.

### Disco

Cada modelo descargado ocupa varios gigabytes. Conviene tener un SSD —el disco rápido moderno, sin piezas móviles, frente al disco duro clásico— y dejar espacio libre:

- modelos pequeños: unos 2–5 GB cada uno;
- modelos de 7–8 mil millones de parámetros cuantizados: alrededor de 5 GB;
- modelos de 14B: alrededor de 9–10 GB;
- modelos de 32B: alrededor de 20 GB.

Si vamos a probar varios modelos, 50–100 GB libres no son exagerados. No hace falta descargarlos todos: empezaremos con uno adecuado al equipo.

### Red, consumo y temperatura

Para uso en un solo equipo no hace falta una red especial. Si el asistente va a atender a otros dispositivos de casa, importan la red local, que el equipo pueda estar encendido y su consumo.

En un portátil, trabajar enchufado y con buena ventilación es importante: un modelo grande puede mantener la GPU ocupada durante minutos.

## 2.3. Tamaño del modelo y memoria necesaria

Los modelos se describen por su número de parámetros: 3B, 8B, 14B, 32B, 70B… La «B» viene de *billion* en inglés: mil millones.

El tamaño en memoria depende también de la **cuantización**, una compresión de los pesos del modelo:

- **FP16**: precisión alta, ocupa unos 2 bytes por parámetro.
- **Q8**: alrededor de 1 byte por parámetro.
- **Q4_K_M**: alrededor de 0,55–0,60 GB por cada 1.000 millones de parámetros; es el equilibrio habitual para uso local.

Regla rápida para Q4:

```text
Memoria de los pesos ≈ parámetros en miles de millones × 0,6 GB
```

A eso hay que añadir memoria para la conversación, el programa y un margen de seguridad. Para entenderlo hay que conocer dos palabras:

- Un **token**, como adelantamos en 2.2, es el trocito de texto con el que trabaja el modelo: a veces una palabra entera, a veces media palabra o un signo. En español, una página de texto son unos 400–500 tokens. La velocidad del modelo se mide en tokens por segundo.
- El **contexto**, o ventana de contexto, es todo el texto que el modelo puede tener «en la cabeza» a la vez: nuestra pregunta, la conversación anterior y los documentos que le pasemos. Se mide en tokens: un contexto de 4.096 tokens es como unas ocho páginas; uno de 128.000, un libro corto. Cuando la conversación supera la ventana, lo más antiguo se cae y el modelo lo «olvida».

Ese contexto ocupa memoria mientras se usa: es la llamada **KV cache**, que crece con la ventana de contexto. Una ventana muy larga puede consumir varios gigabytes extra, y por eso un modelo que cabe con contexto corto puede dejar de caber si alargamos mucho la conversación.

### Tabla orientativa en Q4

Vamos a ver en esta tabla qué tamaño de modelo podemos esperar usar con comodidad:

| Tamaño del modelo | Pesos aprox. | Memoria rápida recomendable | Uso típico |
|---|---:|---:|---|
| 1–4B | 1–2,5 GB | 4 GB VRAM o 8–16 GB RAM | Pruebas, clasificación, equipos modestos, Raspberry Pi potentes |
| 7–8B | 4,5–5 GB | **8 GB VRAM** o Mac con 16 GB | Primer asistente serio; chat y código básico |
| 12–14B | 8–9,5 GB | **12–16 GB VRAM** o Mac con 24 GB | Mejor razonamiento y programación |
| 24–32B | 14–20 GB | **24 GB VRAM** o Mac con 32–36 GB o más | Agentes y código más exigentes |
| 70B | unos 40–43 GB | 48 GB VRAM o Mac con 64 GB o más | Servidor doméstico o equipo especializado |

Estas cifras son orientativas: el contexto, la cuantización exacta y el motor utilizado pueden cambiarlas. Conviene dejar un 20–30 % de margen sobre el tamaño del archivo del modelo.

### Modelos MoE: muchos parámetros, pocos trabajando · Profundiza

En un modelo normal —**denso**, como nuestro `qwen3:8b`— todos los parámetros trabajan en cada token. En un **MoE** (*Mixture of Experts*, mezcla de expertos), gran parte del modelo está repartida en «expertos»: bloques especializados, como departamentos de una empresa. Cuando llega un token, un pequeño componente llamado **enrutador** decide qué expertos se ocupan de él —normalmente unos pocos de entre decenas o cientos— y el resto duerme. Por eso un MoE se anuncia con dos cifras: parámetros totales y activos. Por ejemplo, un modelo «35B-A3B» tiene 35.000 millones de parámetros en total, pero solo unos 3.000 millones trabajan en cada token.

La decisión se toma token a token: el token «gato» puede ir a unos expertos y el siguiente, «duerme», a otros. De ahí salen dos consecuencias:

- La **velocidad** depende sobre todo de los parámetros activos, porque son los que hay que leer de la memoria para cada token: un 35B-A3B puede generar tan rápido como un modelo denso de 3B, con un conocimiento más cercano al de uno grande.
- La **memoria para guardarlo** depende de los totales: cualquier experto puede ser llamado en el siguiente token, así que todos tienen que estar en algún sitio accesible.

Y aquí entra lo que depende del **motor de inferencia**, el programa que ejecuta el modelo. Todos los motores reparten el modelo por capas entre VRAM y RAM si no cabe entero —Ollama y LM Studio lo hacen solos—, pero el reparto fino de expertos MoE, dejar unos expertos en RAM o disco y subir solo los que el enrutador llama, pide un motor con más control, como llama.cpp: por eso un MoE de 35B no cabe en un equipo con 8 GB de VRAM por la vía de Ollama y sí puede encajar por la de llama.cpp. Con ese control se puede repartir: los expertos que menos se usan pueden quedarse en la RAM —o incluso en el disco— y solo suben a la VRAM cuando el enrutador los llama. Se gana que quepa; se paga que, cuando un experto tiene que viajar desde la RAM o el disco, ese token tarda más. Si el reparto está bien hecho, casi ni se nota; si está mal, la generación va a tirones.

> Idea clave: en un MoE, los parámetros activos mandan en la velocidad, los totales mandan en la memoria, y el motor decide cuánto de esa memoria tiene que ser rápida —VRAM— y cuánto puede ser lenta —RAM o disco—.

¿Y un sobremesa frente a un portátil «equivalente»? En general, sí: gana el sobremesa, y a veces por goleada. Una tarjeta de sobremesa de la misma gama suele tener más VRAM, puede gastar muchos más vatios y se refrigera mejor; la de portátil vive limitada por el calor y el consumo —la RTX 5060 Laptop del equipo de referencia trabaja con un límite de 30 W, como veremos en el capítulo 3—. A cambio, el portátil se lleva a cualquier sitio. Para este curso no hace falta cambiar de equipo: basta saber que el nombre de la tarjeta no lo dice todo y que los vatios mandan mucho.

## 2.4. Qué se puede hacer según el equipo

| Equipo típico | Qué esperar |
|---|---|
| Sin GPU dedicada, 16 GB RAM | Modelos de 3–8B en CPU; útil para aprender, velocidad limitada |
| GPU con 6 GB VRAM | Modelos de 7–8B muy ajustados o modelos menores con contexto corto |
| GPU con 8 GB VRAM | Zona cómoda para 7–8B en Q4 |
| GPU con 12 GB VRAM | 12–14B en Q4 con margen razonable |
| GPU con 16 GB VRAM | 14B cómodo; algunos modelos mayores con cuantización fuerte |
| GPU con 24 GB VRAM | 32B en Q4 y agentes más capaces |
| Mac Apple Silicon 16 GB | Modelos de 7–8B; hay que dejar memoria para macOS |
| Mac Apple Silicon 24–32 GB | Modelos de 12–14B y, según el caso, mayores |
| Mac Apple Silicon 64 GB o más | Modelos grandes gracias a la memoria unificada |

En Apple Silicon no hay una VRAM separada: CPU y GPU comparten la **memoria unificada**. Por eso un Mac con mucha RAM puede cargar modelos que no caben en una tarjeta gráfica normal, aunque la velocidad dependa del chip y de su ancho de banda.

## 2.5. Cómo saber qué hardware tenemos

Vamos a tratar de conseguir más detalles sobre nuestro hardware. Para ello anotaremos siempre estos datos:

- sistema operativo;
- procesador;
- RAM total;
- tarjeta gráfica y VRAM, o chip y memoria unificada en Mac;
- espacio libre en disco;
- versión del controlador gráfico, si es NVIDIA.

::: linux

**Linux (ejemplo: Linux Mint).**

Abre una terminal y ejecuta:

```bash
nvidia-smi --query-gpu=name,memory.total,driver_version --format=csv
free -h
lscpu | grep -E 'Model name|^CPU\(s\)'
df -h ~
lspci | grep -iE 'vga|3d|display'
```

Veamos qué significa el resultado de cada comando:

- `nvidia-smi`: modelo de la GPU NVIDIA, VRAM total en MiB y versión del controlador. Es el dato principal si hay tarjeta NVIDIA.
- `free -h`: RAM total y disponible.
- `lscpu`: procesador y número de núcleos.
- `df -h ~`: espacio ocupado y disponible en el disco duro.
- `lspci`: tarjetas gráficas detectadas; útil si `nvidia-smi` no funciona o hay gráficos integrados y dedicados.

Si `nvidia-smi` da un error, puede que el controlador propietario de NVIDIA no esté instalado o no esté en uso. En Linux Mint se revisa en **Administración → Gestor de controladores**. No instalaremos nada a ciegas: primero identificaremos la tarjeta con `lspci`.

Conversión rápida: 8.192 MiB son 8 GB de VRAM; 12.288 MiB son 12 GB; 16.384 MiB son 16 GB. En la práctica, `nvidia-smi` puede mostrar cifras como 8.188 MiB en una tarjeta comercial de 8 GB.

:::

::: windows

**Windows.**

La forma visual más fiable:

1. Abre el **Administrador de tareas** con `Ctrl + Mayús + Esc`.
2. Ve a **Rendimiento → GPU**.
3. Anota el modelo y la **memoria de GPU dedicada**.

Si la tarjeta es NVIDIA, también funciona en PowerShell o en el Símbolo del sistema:

```powershell
nvidia-smi --query-gpu=name,memory.total,driver_version --format=csv
```

Para procesador y RAM:

```powershell
Get-CimInstance Win32_Processor | Select-Object Name, NumberOfCores
[math]::Round((Get-CimInstance Win32_ComputerSystem).TotalPhysicalMemory / 1GB)
```

Precaución: el campo `AdapterRAM` de Windows puede mostrar como máximo unos 4 GB aunque la tarjeta tenga más. Para NVIDIA, el dato fiable es `nvidia-smi` o la memoria dedicada del Administrador de tareas.

También se puede usar `dxdiag`, pero hay que distinguir la memoria dedicada de la memoria compartida: la compartida es RAM del sistema y no equivale a VRAM.

:::

::: macos

**macOS.**

La forma visual:

1. Menú Apple → **Acerca de este Mac**.
2. Anota el chip (por ejemplo, Apple M1, M2, M3 o M4, y si es Pro/Max/Ultra) y la memoria total.

Desde Terminal:

```bash
system_profiler SPHardwareDataType | grep -E 'Chip|Memory'
system_profiler SPDisplaysDataType
df -h ~
```

En un Mac con Apple Silicon no busques una cifra separada de VRAM: el dato que importa es la **memoria unificada total**, dejando varios gigabytes para macOS y las aplicaciones.

En Mac Intel antiguos con gráfica dedicada, `system_profiler SPDisplaysDataType` puede mostrar la VRAM de esa tarjeta; esos equipos suelen ser mucho más limitados para modelos actuales.

:::

### AMD e Intel en Linux · Profundiza

Si la gráfica no es NVIDIA:

```bash
lspci | grep -iE 'vga|3d|display'
rocm-smi --showproductname --showmeminfo vram
```

El segundo comando solo funciona si ROCm está instalado y la tarjeta es compatible. Con gráficos integrados Intel o AMD, normalmente se trabaja con modelos pequeños usando RAM del sistema.

## 2.6. Ficha de hardware del alumno

Completa una ficha como esta antes de elegir modelo:

```text
Sistema operativo:
Equipo:
Procesador:
RAM total:
Tarjeta gráfica:
VRAM / memoria unificada:
Disco libre:
Controlador gráfico:
Uso principal previsto:
```

### Equipo de referencia del curso

```text
Sistema operativo: Linux Mint
Equipo: Lenovo Legion
Procesador: AMD Ryzen 7 250 (16 hilos)
RAM total: 30 GiB (32 GB comerciales)
Tarjeta gráfica dedicada: NVIDIA GeForce RTX 5060 Laptop GPU
VRAM: 8.151 MiB (8 GB comerciales)
Gráfica integrada: AMD Radeon 780M (Phoenix3)
Disco: SSD NVMe de 468 GB, con 119 GB libres (NVMe es el tipo de conexión rápida de los SSD modernos)
Controlador NVIDIA: 595.112.07
Software ya instalado: Ollama, VS Code, Docker y Home Assistant
```

Aunque parte del software ya esté instalado, el curso explicará la instalación desde cero para que pueda seguirlo quien parta de un equipo limpio.

### Qué significa esta ficha

- La **RTX 5060 Laptop con 8 GB de VRAM** es la pieza que manda: la zona cómoda son los modelos de **7–8B en Q4_K_M**, que ocupan unos 5 GB y dejan margen para la conversación y los programas.
- Los **32 GB de RAM** dan mucho aire para VS Code, Docker, documentos y para probar modelos algo mayores repartiendo el trabajo entre GPU y CPU, aunque esos irán más lentos.
- Los **119 GB libres** permiten guardar varios modelos y, más adelante, la colección de Raspberry Pi Press, las fuentes y la wiki del *second brain* y las carpetas de trabajos del revisor automático, sin ir justos de disco.
- La gráfica integrada AMD se encargará normalmente de la pantalla; la NVIDIA dedicará su memoria al modelo.

> Idea clave: con 8 GB de VRAM, el primer modelo del curso será de 7–8B en Q4_K_M. Como referencia, `qwen3:8b` en Ollama descarga unos 5,2 GB y cabe con contexto corto o moderado; si alargamos mucho la conversación, la memoria necesaria crece y puede tocar repartir trabajo con la CPU.

Un detalle de la salida anterior: el comando de `lscpu` buscaba «Model name» en inglés y el sistema respondió en español, por eso no salió el modelo exacto del procesador. En un sistema en español se puede pedir así:

```bash
lscpu | grep -i 'nombre del modelo'
```

### Diario de uso: ¿y un Mac actual, frente a nuestro Legion? · Medio

*Nota del 26 de diciembre de 2026. Precios de Apple España consultados ese día; los Mac no se han probado en este curso, así que lo de abajo es ficha técnica y aritmética, no medición.*

Nuestro equipo de referencia es un portátil con gráfica NVIDIA de 8 GB de VRAM y 32 GB de RAM aparte. La alternativa Apple juega a otra cosa: memoria unificada, una sola mesa compartida entre procesador y gráfica. Comparados en lo que importa para modelos locales —cuánta memoria puede usar el modelo y a qué velocidad se mueve—:

| Equipo | Memoria para el modelo | Ancho de banda | Precio orientativo |
|---|---|---|---|
| Lenovo Legion (referencia) | 8 GB de VRAM (+32 GB de RAM lentos) | el de una RTX 5060 de portátil | ya lo tenemos |
| Mac mini M6, 32 GB | 32 GB unificados | 170 GB/s | 1.509 € |
| Mac mini M5 Pro, 64 GB | 64 GB unificados | 307 GB/s | 3.119 € |
| MacBook Pro 14" M6, 32 GB | 32 GB unificados | 170 GB/s | 2.769 € |
| Mac Studio M5 Max, 128 GB | 128 GB unificados | 614 GB/s | 5.889 € |

> [!todo] Verificar: en el apéndice de precios, el Mac mini M6 de 1.509 € figura como 24 GB/512 GB, no 32 GB. Dejar la configuración correcta en ambos sitios contra la ficha de la tienda. Y la memoria para modelos de 24–32B: la tabla de 2.3 pide Mac de 32–36 GB y el apéndice dice que un 27B cabe en 24 GB; reconciliar con margen de contexto incluido.

La lectura honesta: con 32 GB unificados, un Mac mini M6 carga entero un modelo de 27–30B en Q4, que en el Legion ni en reparto entra cómodo; a cambio, su ancho de banda de 170 GB/s es modesto y un modelo de 8B probablemente escriba más despacio que en la RTX, donde ya medimos 18–22 tokens/s. Es el intercambio de siempre: **el Mac gana en qué cabe, la gráfica dedicada gana en velocidad con lo que cabe**. El portátil Apple con la misma memoria cuesta casi el doble que el mini: pagas pantalla, batería y teclado, no más IA. Y el Studio de 128 GB es otra liga —modelos de 70B enteros—, a precio de otra liga.

Para este curso no hace falta comprar nada: el Legion basta para todo lo que montaremos. Pero si algún día el asistente debe vivir encendido en un rincón, silencioso y con modelos grandes, el mini es el candidato natural a servidor doméstico del capítulo 12.

### Apéndice: comparativa de hardware para IA local, con precios · Profundiza

*Nota de diario del 26 de diciembre de 2026. Precios comprobados ese día en tiendas de España; caducan rápido y sirven como foto de un momento, no como recomendación de compra. Ningún equipo de esta tabla se ha probado en el curso salvo nuestro Legion.*

Si algún día queremos dar el salto desde el equipo de referencia —8 GB de VRAM—, hay cuatro caminos, y cada uno gana en una cosa distinta.

**Mac mini: el precio y el silencio.** El M4 de 24 GB/512 GB se encontraba a 1.299 € en K-tuin —últimas unidades, PVP 1.409 €— y el de 16/512 a 1.039 €; su ancho de banda es 120 GB/s. El actual, M6 de 24/512, cuesta 1.509 € en K-tuin y en Apple España, con 170 GB/s, Wi-Fi 7 y Ethernet de 2,5 Gb/s —gigabits por segundo, la velocidad del cable de red—; el M6 base de 16/256 bajaba a 956,90 € en PcComponentes. El M5 Pro parte de 2.019 € con 307 GB/s. Con 24 GB unificados cabe entero un modelo de unos 27B en Q4: eso, en un equipo silencioso del tamaño de una fiambrera, no lo da ningún PC de ese precio.

**Strix Halo: qué cabe por euro.** Los mini-PC con AMD Ryzen AI Max+ 395 llevan memoria unificada LPDDR5X —un tipo de memoria rápida y de bajo consumo, la de los portátiles finos; aquí va soldada, no ampliable— con 256 GB/s de ancho de banda. El GMKtec EVO-X2 de 64 GB/1 TB costaba 2.099,99 € y el de 128 GB, 3.449,99 €; en 64 GB caben modelos de unos 70B cuantizados a 4 bits. El Framework Desktop con Ryzen AI Max 385 y 32 GB salía por 1.724 € sin sistema operativo. Frente a eso, el NVIDIA DGX Spark de 128 GB costaba 7.999 €: misma idea, otro precio.

**PC con NVIDIA: velocidad si cabe.** Un premontado con RTX 5070 Ti de 16 GB partía de 2.609,99 € —con procesador antiguo, ojo— y uno con RTX 5080, de 3.399 €; la RTX 5090 de 32 GB suelta costaba 8.185 €. La 5070 Ti mueve unos 896 GB/s: con un modelo que quepa en sus 16 GB de VRAM, escribe mucho más rápido que cualquier memoria unificada y tiene CUDA, el camino fácil del capítulo 2.2. Pero 16 GB es el techo: lo que no cabe, no cabe.

**La RTX 3090 de segunda mano ya no es ganga.** Era el truco clásico —24 GB de VRAM por poco dinero—, pero el 26 de diciembre de 2026 en Wallapop se pedían 1.250–1.490 € solo con recogida en persona y en eBay España 1.500–1.690 € más envío, con vendedores recientes y sin envío protegido. Por 1.400 € solo la tarjeta, sin equipo, frente a un Mac mini completo de 24 GB por precio parecido: ya no compensa.

La lectura en una frase: **Mac para precio y silencio con 24 GB, Strix Halo para que quepa mucho por euro, NVIDIA para velocidad si el modelo cabe en la VRAM**. Y nuestro Legion, con sus 8 GB, sigue bastando para todo este curso.

Referencias de precios, consultadas el 26 de diciembre de 2026: K-tuin (Mac mini M4 y M6), Apple España, PcComponentes, GMKtec España, Alternate, Wallapop y eBay España.


### Diario de uso: ¿equipo propio o suscripción? · Profundiza

*Nota del 27 de diciembre de 2026. Precios de suscripción en España consultados ese día; caducan como los del apéndice.*

La comparación que todo el mundo hace: ¿cuántos meses de suscripción cuesta el equipo? Con Claude Pro a 21,78 €/mes, Claude Max a 108,90 €/mes y Claude Ultra a 217,80 €/mes —ChatGPT Plus, 23 €, y Pro, desde 103 €, juegan en la misma liga—:

| Equipo | Precio | = meses de Pro | = meses de Max |
|---|---|---|---|
| Mac mini M4 24/512 | 1.299 € | 60 (5,0 años) | 12 (1,0 año) |
| Mac mini M6 24/512 | 1.509 € | 69 (5,8 años) | 14 (1,2 años) |
| Strix Halo 64 GB | 2.100 € | 96 (8,0 años) | 19 (1,6 años) |
| PC con RTX 5070 Ti | 2.610 € | 120 (10 años) | 24 (2,0 años) |

En cinco años, Pro suma unos 1.307 € y Max unos 6.534 €. La luz apenas mueve la cuenta: un equipo de 100 W trabajando 8 horas al día gasta unos 292 kWh al año.

Pero la comparación es tramposa en los dos sentidos. A favor de la suscripción: el modelo de la nube es mucho más capaz que cualquier cosa que quepa en casa, se actualiza solo y no hay que mantener nada; el equipo, en cambio, envejece y su modelo se queda donde estaba. A favor del equipo: no hay cuotas ni límites de uso, los datos no salen de casa, funciona sin internet y el equipo sirve para todo lo demás —y se puede vender—. La lectura honesta: **si tu uso cabe en un plan Pro, comprar equipo para «ahorrar la suscripción» no sale a cuenta en menos de cinco años; si vives en los límites de un Max, el equipo se paga en poco más de un año**. Y la opción que sigue este curso es la tercera: equipo que ya tienes, coste cero, y suscripción solo si un mes la necesitas.

## 2.7. Errores frecuentes al interpretar el hardware

- **Confundir RAM con VRAM**: 32 GB de RAM no equivalen a 32 GB de VRAM.
- **Mirar solo el nombre comercial**: «RTX» sin modelo ni VRAM no dice casi nada.
- **Olvidar el contexto**: un modelo que cabe con contexto corto puede no caber con un contexto muy largo.
- **Descargar el modelo más grande posible**: un modelo algo menor, rápido y con margen suele dar mejor experiencia que uno enorme que se arrastra.
- **Usar el portátil con batería**: muchos limitan la potencia de la GPU si no están enchufados.
- **No dejar margen**: el sistema, la interfaz y otras aplicaciones también consumen memoria.

### Diario de uso: otra forma de funcionar, cerebro en la nube y oficina prestada · Profundiza

*Nota del 24 de diciembre de 2026, a partir de una pregunta del autor: «¿qué capacidad tiene tu PC donde tú trabajas?».*

Este curso monta el asistente **en local**: el cerebro —el modelo— y los ficheros viven en tu ordenador. Pero hay otra forma de funcionar que conviene conocer para comparar: un asistente en la nube **con ordenador propio**. Es el caso de Muse, el asistente con el que se está escribiendo este curso, y sus números reales, comprobados ese día, son instructivos.

Su «oficina» es una **máquina virtual** —un ordenador simulado dentro de un servidor ajeno— muy modesta: 4 núcleos de un procesador AMD EPYC, 7,8 GB de RAM, 150 GB de disco y **ninguna tarjeta gráfica**. Ahí guarda ficheros, ejecuta scripts y usa un navegador. Su «cerebro», en cambio, no vive en esa oficina: es Muse Spark, un modelo de Meta que corre en la nube, en servidores de la empresa. De su tamaño no constan cifras públicas, y no hacen falta para la comparación.

La diferencia práctica se resume en tres líneas:

- **Local**: sin cuota ni conexión, tus ficheros no salen de casa; a cambio, el tamaño del cerebro lo manda tu hardware —en el equipo de referencia, 8 GB de VRAM, modelos de 7–8B—.
- **Nube con oficina**: cerebro gigante sin comprar gráfica y un ordenador siempre encendido que trabaja aunque el tuyo duerma; a cambio, hay cuota de uso —esa mañana el autor llevaba consumido el 59 % de su límite semanal— y tus ficheros viven, al menos en parte, en casa ajena.
- **La moraleja**: no es mejor ni peor; es decidir dónde quieres que vivan tu cerebro y tus ficheros. Y nada impide mezclar: es justo la ampliación híbrida del capítulo 14.

Y entre «en casa» y «en la nube de una empresa» hay todo un **espectro**, no un interruptor. Tres escalones intermedios, con precios orientativos comprobados el 24 de diciembre de 2026:

- **VPS sin GPU**: un **VPS** —servidor privado virtual, un ordenador simulado que alquilas por meses— desde unos 8–13 €/mes con 8–16 GB de RAM. Allí instalas Ollama y Open WebUI igual que en casa, con un modelo pequeño que irá lento por no tener gráfica. A cambio, asistente siempre encendido y accesible desde cualquier sitio. El modelo sigue siendo tuyo y abierto, pero la máquina y tus datos viven en casa de otro.
- **GPU alquilada por horas**: tarjetas como una RTX 4090 de 24 GB desde unos 0,26–0,39 $/hora, o una A100 de 80 GB desde unos 0,75–1,51 €/hora —precios tal como los anunciaba cada proveedor, unos en dólares y otros en euros; compáralos convertidos antes de decidir—, con plantillas de Ollama y Open WebUI listas para arrancar. Con 24 GB caben modelos de 27B que en el equipo de referencia no entran. Se paga mientras esté encendida, se use o no: ideal para una tarde de pruebas grandes, caro como asistente permanente.
- **Google Colab**: un cuaderno de programación en la nube de Google que presta GPU; en el nivel gratuito suele tocar una NVIDIA T4 de 16 GB. Sí se puede ejecutar un modelo: hay kits que instalan Ollama dentro y conversan con un Qwen de 14B a unos 17,7 tokens/s. La letra pequeña manda: sesiones de máximo 12 horas, cierre por inactividad, disco efímero que se borra al desconectar y límites que Google no publica. Vale para probar un modelo grande una tarde; como asistente permanente, no, porque ni la máquina es tuya ni dura.

En casa mandas tú y no hay cuota;

> [!todo] Profundizar en el uso de Google Colab (itinerario Profundiza): qué es, cómo se elige GPU, instalar Ollama dentro paso a paso, límites del nivel gratuito —sesiones de máximo 12 h, cierre por inactividad, disco efímero— y para qué vale y para qué no. Pedido por el autor el 24/12/2026. en máquina alquilada el cerebro sigue siendo tuyo pero duerme en casa ajena; en Colab, ni eso. Elegir escalón es elegir cuánta soberanía cambias por cuánta memoria.

> Idea clave: en la nube, la oficina puede ser pequeña porque el cerebro está fuera. En local, oficina y cerebro son el mismo ordenador, y por eso este capítulo entero trata de su memoria.

## 2.8. Actividad del capítulo

1. Identifica tu procesador, RAM, GPU/VRAM y disco libre con el método de tu sistema operativo.
2. Completa la ficha de hardware.
3. Con la tabla de tamaños, decide qué tamaño de modelo sería razonable para empezar: 3–4B, 7–8B, 12–14B o mayor.
4. Justifica la elección dejando margen para el contexto y el resto de programas.

## 2.9. Resumen

- La VRAM o la memoria unificada decide qué modelo cabe con comodidad.
- En Q4, calcula unos 0,6 GB por cada 1.000 millones de parámetros y añade margen para contexto y programas.
- 8 GB de VRAM es una buena puerta de entrada para modelos de 7–8B; 12–16 GB abre la puerta a 14B; 24 GB permite pensar en 32B.
- En NVIDIA, `nvidia-smi` da el modelo y la VRAM exacta en Linux y Windows.
- En Mac con Apple Silicon se anota el chip y la memoria unificada total.
- Antes de instalar, completaremos la ficha de hardware y elegiremos un primer modelo acorde con ella.

## Para saber más · Profundiza

- **NVIDIA**: documentación oficial de `nvidia-smi`, la herramienta que usamos para ver modelo, VRAM y procesos en las tarjetas GeForce y RTX. <https://docs.nvidia.com/deploy/nvidia-smi/>
- **Apple**: páginas de soporte sobre cómo ver el chip y la memoria de un Mac y sobre la memoria unificada de Apple Silicon. <https://support.apple.com>
- **AMD**: fichas técnicas oficiales de los procesadores Ryzen y las gráficas Radeon, para contrastar núcleos, hilos y memoria. <https://www.amd.com>
- **DebugBar**: comparativa de VPS para IA, precios de proveedores comprobados el 7 de diciembre de 2026. <https://debugbar.com/es/mejor-vps-para-ia>
- **Pulsar y Hostinger**: GPU alquilada por horas con Ollama y Open WebUI. <https://pulsar.host/es/articles/ollama-and-open-webui-on-a-gpu> · <https://www.hostinger.com/es/gpu-hosting>
- **Guías de Google Colab** (inematds y Binmage): GPU gratuita, Ollama dentro de Colab y límites de sesión según las FAQ de Colab leídas el 22 de diciembre de 2026. <https://inematds.github.io/google-free/guia/es> · <https://binmage.com/es/google-colab-gpu-gratis>
- **llmfit**, conocido por jasiel (@kobjas, 30/12/2026): herramienta gratuita y de código abierto que detecta el hardware del equipo y muestra qué modelos encajan, con puntuación, velocidad estimada y nivel de ajuste. <https://x.com/kobjas/status/2138148513330679961>
- **Proyecto llama.cpp / ggml** (Georgi Gerganov y comunidad): su documentación de cuantización explica con detalle cuánto ocupa cada formato Q4, Q5 u Q8. <https://github.com/ggml-org/llama.cpp>

## Lista de comprobación del capítulo

- [ ] He identificado mi procesador, su número de hilos y la RAM total de mi equipo.
- [ ] He identificado mi GPU y su VRAM exacta —o el chip y la memoria unificada, si es un Mac— con la herramienta de mi sistema, no de memoria.
- [ ] Sé cuánto espacio libre tengo en disco y si me basta para varios modelos y los proyectos.
- [ ] He completado mi ficha de hardware por escrito.
- [ ] Sé estimar cuánto ocupa un modelo en Q4 —unos 0,6 GB por cada 1.000 millones de parámetros, más margen—.
- [ ] He decidido qué tamaño de modelo es razonable para empezar en mi equipo y puedo justificarlo.
- [ ] Entiendo que la VRAM útil para el modelo es la que queda libre tras el escritorio y los programas abiertos; en el capítulo 3 aprenderé a mirar qué la ocupa.
