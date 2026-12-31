# Capítulo 0. Antes de empezar, sin miedo

## 0.0 ¿De qué va este curso?

En este curso queremos aprender a montar un agente de IA local, algo de lo que todo el mundo habla. Vamos a explicarlo despacio:

- **Un asistente de IA** es un programa con el que conversamos en lenguaje normal y que responde usando un modelo de IA (lo definiremos en 0.9).
- **Un agente** va un paso más allá: además de responder, puede ejecutar pasos con herramientas —leer ficheros, descargar algo, encender una luz— para completar una tarea, con los permisos que le demos.

![Figura 0.1. El bucle del agente: decide, ejecuta y mira el resultado](images/figura-agente.svg)

*Figura 0.1. El bucle del agente. Formato de figura por concepto inspirado en la serie «12 conceptos de IA» de santi (@santtiagom_).*

- **Local**: sin necesidad de que nuestros datos o ficheros salgan de nuestro ordenador. También el procesamiento y hasta el cerebro de la IA estará en nuestro ordenador, usando recursos de procesamiento locales.

Para llegar a crear nuestro propio agente, vamos a necesitar aprender muchas cosas, ... pero no te preocupes, lo hemos diseñado para comenzar desde 0.

Realmente este contenido es un diario cómo he ido aprendiendo y montando todo el sistema, paso a paso. Por eso es un camino personal, pero creo que puede ser útil a quien quiera intentarlo.

Soy un usuario bastante intensivo de IA y llevaba tiempo con la idea de montar un sistema de IA local. Pero fue al trabajar con Muse (el asistente de Meta) que vi realmente su potencial. Ahora ya quiero tener un asistente disponible que me ayude todo el tiempo, pero quiero el máximo de privacidad y el máximo de disponibilidad, sin cuotas.

Como todo lo relacionado con la tecnología es algo que cambia muy rápido, tan rápido que a medida que lo iba montando iban cambiando cosas. Eso no quiere decir que ya no sirva, todo lo que vayas aprendiendo te será útil más adelante, cuando tu sistema evolucione y crezca.


## Para impacientes: tu primer asistente en 15 minutos · Exprés

¿Quieres verlo funcionando esta tarde y entenderlo después? Este es tu camino: una sola receta completa, sin buscar nada en internet. Al final tendrás un asistente de IA en tu propio ordenador, sin pagar cuota y sin que tus preguntas salgan de casa. Cada paso apunta al capítulo del itinerario básico que lo explica con calma, por si te engancha.

> Ojo: antes de empezar, el **hardware** —las piezas físicas del ordenador—. Esta receta pide un ordenador con **16 GB de RAM como mínimo —32 GB, cómodo— y, a ser posible, tarjeta gráfica con 8 GB de memoria propia**. La RAM es la memoria de trabajo: lo que está abierto ocupa sitio en ella. La tarjeta gráfica es la pieza especializada en muchos cálculos a la vez, y su memoria propia es donde mejor vive el modelo. En un Mac con chip Apple —el procesador que Apple diseña para sus Mac—, 16 GB de memoria total valen para empezar, porque procesador y gráfica la comparten. Con menos, el modelo irá muy lento o no cabrá. Cómo saber qué tienes y qué modelo te conviene según tu equipo: capítulo 2. (En el itinerario básico, todo esto se explica con calma en 0.3; el exprés lo resume en esta caja.)

**Paso 1. Instala Ollama**, el **motor**: el programa que carga el modelo y lo ejecuta. En Linux se instala con un comando en la terminal —la aplicación de texto negro; en Mint se abre con Ctrl+Alt+T—. Antes de pegarlo, qué hace: `curl` es una herramienta que descarga cosas de internet desde la terminal, como un navegador sin ventana; aquí trae el instalador oficial de Ollama y la barra `|` se lo entrega a `sh`, el programa que ejecuta órdenes en Linux, para que lo instale. Es la forma habitual de instalar en Linux, pero ejecutar algo descargado es una decisión de confianza: hazlo solo desde la dirección oficial, como esta. Puede que te pida tu contraseña de administrador —la de tu usuario—: es normal al instalar, y al teclearla no se ven ni letras ni asteriscos. En el capítulo 3 lo desarmamos pieza a pieza.

```bash
curl -fsSL https://ollama.com/install.sh | sh
```

En Windows y macOS, descarga el instalador de [ollama.com/download](https://ollama.com/download) y ábrelo como cualquier programa. Para comprobar que quedó instalado, escribe `ollama --version` en una terminal —en Windows, PowerShell o el Símbolo del sistema; en macOS, la aplicación Terminal—: debe responder con un número. *¿Por qué Ollama y no otro motor? Capítulo 3.*

**Paso 2. Descarga el modelo y haz tu primera pregunta.** El modelo es el «cerebro»; elegimos qwen3:8b porque entiende bien el español y cabe en una gráfica doméstica —la elección completa, con alternativas según tu hardware, está en el capítulo 4—. Son unos 5 GB de descarga, paciencia:

```bash
ollama run qwen3:8b
```

Cuando aparezca el símbolo `>>>`, ya estás hablando con él: escribe «Hola, ¿quién eres y qué sabes hacer?» y pulsa Enter. Para salir, escribe `/bye`. Si tu equipo es justo de memoria, prueba en su lugar `ollama run qwen3:4b`, más ligero.

**Paso 3. Úsalo de verdad, sin instalar nada más.** Vuelve a entrar con `ollama run qwen3:8b` y pídele algo tuyo: resumir un texto que pegues, explicar un tema de clase, redactar un correo. Y la prueba que lo cambia todo: desconecta el wifi —la conexión inalámbrica a internet— y vuelve a preguntar. Sigue respondiendo, porque vive en tu ordenador. *¿Qué más puede hacer un asistente local? Capítulo 1.*

**Paso 4. ¿Quieres una cara bonita tipo ChatGPT?** Se llama Open WebUI y se abre en el navegador, pero en este curso lo instalaremos con Docker, otro programa que hay que instalar y configurar: no cabe en esta receta sin convertirla en un curso. El paso a paso completo, sin buscar nada fuera, está en el capítulo 5; déjalo para cuando la terminal se te quede pequeña.

> Ojo: la letra pequeña, en una caja. El modelo se inventa cosas con mucha seguridad —comprueba lo importante, capítulo 0.9—; y cuando el asistente toque tus archivos, permisos mínimos siempre —capítulo 0.4 y, más adelante, el 13—. El tutorial para impacientes se salta esto; tú ya lo sabes.

¿Te ha gustado? Entonces sigue por el itinerario básico desde 0.1: es el mismo camino, contado con calma y con todos los porqués.

## 0.1. Para quién es este curso

Este curso está pensado para empezar desde un nivel **muy, muy bajo**. No daremos por sabido que conoces la terminal, que programas, que sabes qué es un servidor o que entiendes las siglas que aparecen en informática.

Solo supondremos que sabes encender un ordenador, abrir un navegador web y usar el ratón o el panel táctil. Todo lo demás lo explicaremos cuando haga falta, paso a paso y con palabras normales antes de usar la palabra técnica.

Si ya tienes experiencia, puedes leer este capítulo rápidamente y usarlo como repaso. Si no la tienes, este capítulo es tu red de seguridad: vuelve a él siempre que una palabra o una pantalla te resulte extraña.

## 0.2. Cómo leer este curso

En el PDF final encontrarás cajas de colores con significados fijos:

**Caja azul oscuro: comando.** Texto que se escribe o se pega en la terminal:

```bash
ollama ps
```

**Caja azul claro: código.** Parte de un programa que estamos construyendo:

```python
print("Hola, asistente")
```

> Idea clave: la **caja celeste con borde** guarda lo que conviene recordar de cada apartado.

> Ojo: la **caja de aviso** marca precaución: algo que puede salir mal si no se hace con cuidado.

Y la **caja gris azulada** muestra ejemplos y salidas esperadas, como rutas o lo que debería responder un comando:

```text
/home/ana/curso-ia-local
```


### Cuatro itinerarios: exprés, básico, medio y profundiza

Este curso es un solo libro con cuatro caminos de lectura, como las rutas de un parque natural: mismo terreno, distinta longitud. Cada sección lleva su nivel junto al título:

- **Exprés** —marcado «· Exprés»—: la receta para impacientes, «tu primer asistente en 15 minutos», justo tras la presentación. Primero el resultado, luego la explicación.
- **Básico** —sin marca, es el camino por defecto—: lo imprescindible para montar y usar tu asistente desde cero. Nunca depende de lo demás: si necesita un concepto, se explica ahí en sencillo. Siguiendo solo lo básico llegas a un asistente funcionando.
- **Medio** —marcado «· Medio»—: entender por qué funciona así, comparar alternativas y ajustar. Para cuando lo básico ya te funciona y quieres criterio propio.
- **Profundiza** —marcado «· Profundiza»—: el diario de novedades fechadas, los casos límite y los modelos y motores especialistas. Es la parte que más rápido envejece y la que menos necesitas para empezar; «Para saber más», al final de cada capítulo, es de este nivel.

En la versión web puedes elegir tu nivel en la cabecera y lo que no es de tu itinerario desaparece de la página y del índice. En el PDF, salta sin miedo las secciones marcadas con un nivel superior al tuyo: el hilo básico no se rompe.

Además:

- Las palabras nuevas se explican la primera vez que aparecen y se recogen en el **glosario** del final.
- Cada capítulo termina con una actividad pequeña, un resumen y una sección «Para saber más» con referencias: este curso se apoya en el trabajo de mucha gente y queremos darles crédito y dejarte el camino para seguir leyendo en las fuentes originales.
- Si un paso no te sale, no sigas de largo: casi todo en este curso se apoya en lo anterior. Vuelve al último paso que funcionó y revisa desde ahí.

## 0.3. Qué es un ordenador, en lo que nos importa

Para este curso nos basta una imagen sencilla:

- El **procesador o CPU** es el «cerebro general» que sigue instrucciones.
- La **memoria RAM** es la mesa de trabajo: lo que está abierto ocupa sitio en ella y se borra al apagar.
- El **disco** es el armario: guarda archivos aunque apaguemos el equipo.
- La **tarjeta gráfica o GPU** es un especialista en hacer muchos cálculos a la vez; por eso ayuda tanto con la inteligencia artificial.
- La **VRAM** es la memoria propia de la tarjeta gráfica, su mesa de trabajo particular.

Un poco más de detalle, sin perder la sencillez:

- **Procesadores hay de varias familias.** En ordenadores personales mandan Intel (Core i3, i5, i7, i9 y los nuevos Core Ultra) y AMD (Ryzen 3, 5, 7 y 9): el número orienta sobre la gama, de básica a alta. Apple diseña los suyos para sus Mac (M1, M2, M3, M4…). Y en móviles, tabletas y placas como la Raspberry Pi se usan procesadores ARM, de empresas como Qualcomm o la propia Apple.
- **¿Por qué hay dos memorias, RAM y VRAM?** Porque son mesas de trabajo distintas: la RAM sirve al procesador general y la VRAM, a la tarjeta gráfica, que necesita mover datos mucho más deprisa y en paralelo. La VRAM suele ser más rápida, pero viene soldada a la tarjeta y no se puede ampliar; la RAM, en muchos equipos, sí. En los Mac con chip de Apple no hay dos mesas: procesador y gráfica comparten una sola memoria, llamada **memoria unificada**.
- **Arquitectura** es el «idioma» que entiende un procesador: las instrucciones que sabe ejecutar. Las dos grandes en ordenadores son **x86-64** (Intel y AMD de toda la vida) y **ARM** (móviles, Raspberry Pi y Mac actuales). Un programa compilado para una arquitectura no funciona tal cual en la otra; por eso, al descargar programas, a veces hay que elegir la versión adecuada. También oirás hablar de **RISC-V**, una arquitectura abierta que está creciendo en placas y microcontroladores.

Dos ejemplos reales para aterrizarlo.

* Un **MacBook** típico lleva un chip de Apple (M1, M2, M3 o M4) que junta procesador y gráfica en la misma pieza y comparte una sola memoria unificada: con 16 o 24 GB va muy bien para modelos pequeños y medianos, pero esa memoria no se puede ampliar después de comprarlo.
* El equipo de referencia de este curso, un **Lenovo Legion**, es lo contrario: procesador AMD Ryzen 7, tarjeta gráfica NVIDIA RTX 5060 con 8 GB de VRAM propios y 32 GB de RAM aparte. Más piezas separadas, pero cada una hace su trabajo y la gráfica tiene su mesa solo para ella.

¿Y el móvil o la tableta? Por dentro son primos del ordenador: también tienen procesador (casi siempre ARM), memoria RAM, disco y gráfica, todo apretado en una sola pieza para gastar poca batería. La diferencia no es de naturaleza, es de tamaño y de permiso: menos memoria, menos refrigeración —se calientan y bajan el ritmo— y sistemas que no dejan instalar lo que queramos.

Por eso, ¿puede un dispositivo móvil ejecutar una IA local? Para modelos muy pequeños, sí: hay aplicaciones que ejecutan modelos pequeños en el teléfono.

Vamos a intentar aclarar el tema del tamaño de un modelo de IA, que se mide en **parámetros**: los números internos que ajustó al entrenar, como los mandos de una mesa de mezclas gigante. Se cuentan en miles de millones —la «B» de los nombres viene del inglés *billion*—: en el móvil caben modelos de 1.000–3.000 millones de parámetros (1B–3B) y responden sin conexión, despacio. Pero para el asistente de este curso —que además leerá documentos, descargará revistas y moverá la domótica— el sitio natural es el ordenador. El móvil será su mando a distancia: le pediremos cosas desde él, pero quien pensará será el equipo de casa.

En el capítulo 2 veremos cómo saber qué piezas tiene tu equipo. No necesitas memorizar nada ahora.

## 0.4. Programas, aplicaciones y sistema operativo

Un **programa** o **aplicación** es algo que hace un trabajo: el navegador, un editor de texto o el programa que ejecutará nuestro modelo de IA.

El **sistema operativo** es el programa principal que organiza todo el ordenador: Windows, macOS o Linux. Es quien abre programas, guarda archivos y habla con el teclado, la pantalla y la tarjeta gráfica.

Linux merece una frase aparte: no es un único sistema, sino una familia. El núcleo —el **kernel**, creado por Linus Torvalds en 1991— es común, y sobre él cada comunidad construye su **distribución**: Ubuntu, Debian, Fedora, Arch o Linux Mint, que es la del equipo de referencia de este curso. Cada distribución tiene además sus **versiones** (por ejemplo, Linux Mint 22 o Ubuntu 24.04), que se suceden cada cierto tiempo. Cuando un paso dependa de la distribución, lo diremos; casi todo lo del curso funciona igual en cualquiera.

En móviles y tabletas mandan dos sistemas: **Android** (de Google, en teléfonos de Samsung, Xiaomi, Pixel y muchos más) e **iOS** (de Apple, solo en iPhone; en el iPad se llama iPadOS). Son sistemas más cerrados que los de ordenador: las aplicaciones llegan por su tienda y el acceso a las tripas está limitado, otra razón para que nuestro asistente viva en el ordenador y no en el teléfono.

Y una idea que conviene dejar clara: el sistema operativo no siempre viene impuesto por el hardware. Un mismo PC puede funcionar con Windows o con Linux —el Legion de este curso lleva Linux Mint, pero podría llevar Windows—, y un Mac actual puede ejecutar Windows o Linux dentro de una ventana, con programas de virtualización. En cambio, macOS solo funciona (legalmente) en equipos de Apple, e iOS solo en iPhone. Resumen: en el PC elegimos; en el mundo Apple, el sistema viene con el equipo.

**Instalar** un programa significa dejarlo preparado en el disco para poder abrirlo cuando queramos. **Descargar** es traer un archivo desde internet. Son cosas distintas: primero se descarga y después, a veces, se instala.

### Seguridad y permisos, en dos minutos

Un **permiso** es una autorización: quién puede leer, cambiar o borrar un archivo, o instalar un programa. El sistema operativo distingue entre el **usuario** normal —tú en el día a día— y el **administrador**, que puede tocarlo todo. Por eso, al instalar programas o cambiar ajustes importantes, el sistema pide tu contraseña: es su manera de comprobar que eres tú y de que sabes lo que estás autorizando.

Tres reglas que usaremos en todo el curso:

- Si un programa pide permisos que no encajan con lo que hace —una calculadora que quiere tus contactos—, desconfía.
- No des permisos «a todo» por comodidad: cada programa, y más adelante nuestro agente, debe tener solo los permisos mínimos para su tarea, por ejemplo escribir únicamente en su carpeta de trabajo.
- La contraseña de administrador no se pega en cualquier ventana que la pida: solo cuando tú has iniciado la instalación o el cambio.

## 0.5. Archivos, carpetas y rutas

Un **archivo** o fichero es una unidad guardada en el disco: una foto, un documento, un PDF o un programa.

Una **carpeta** o directorio es un contenedor de archivos y de otras carpetas, como una carpeta de papel dentro de un archivador.

Algunas de las cosas que tenemos que usar depende del sistema operativo de nuestro ordenador. 


Si usas un sistema operativo tipo Linux o macOS, una **ruta** es la dirección completa de un archivo o carpeta. Por ejemplo:

```text
/home/ana/Documentos/revistas/raspberry-pi_172.pdf
```


Las rutas se suelen representar en forma de árbol.

```text
home/
└── ana/
    └── Documentos/
        └── revistas/
            └── raspberry-pi_172.pdf
```

Esas carpetas serán, más adelante, el taller de nuestros proyectos transversales —cuatro, más un microproyecto, presentados en el capítulo 1—: la colección de Raspberry Pi Press, el *second brain*, la carpeta de trabajos de alumnos del revisor automático, el ciclo de cine clásico y la carpeta de fotos del escaneador de tickets. Se lee de izquierda a derecha: dentro de `home`, dentro de `ana`, dentro de `Documentos`, dentro de `revistas`, está el archivo `raspberry-pi_172.pdf`.

En Windows las rutas suelen empezar por una letra de unidad:

```text
C:\Users\Ana\Documentos\revistas\raspberry-pi_172.pdf
```

No te preocupes por la diferencia: cuando un paso dependa del sistema operativo, daremos la versión para Linux, Windows y macOS.

## 0.6. Qué es la terminal y qué es un comando

La **terminal** es una ventana en la que damos órdenes escritas al ordenador. En vez de hacer clic en botones, escribimos una frase corta y pulsamos **Intro** (también llamada Enter o Return).

También la oirás llamar **consola** o, en broma, «la pantallita negra», por su aspecto clásico de letras claras sobre fondo oscuro. Es lo mismo: la ventana donde escribimos órdenes.

> [!todo] Incluir imagen de un terminal (captura de Mint, `images/terminal-mint.png`)

Cada orden escrita se llama **comando**. Por ejemplo, este comando pregunta en un sistema Linux qué tarjeta gráfica NVIDIA hay y cuánta memoria tiene:

```bash
nvidia-smi --query-gpu=name,memory.total --format=csv
```

No necesitas entenderlo todavía y mucho menos memorizarlo. En el curso, cada comando irá acompañado de:

1. Para qué sirve, en lenguaje normal;
2. Dónde hay que escribirlo;
3. Qué resultado deberías ver;
4. Qué hacer si aparece un error.

### Reglas de seguridad con comandos

- Copia los comandos del curso tal cual, sin cambiar letras ni espacios, hasta que entiendas qué hace cada parte.
- No pegues en la terminal comandos que te dé una página desconocida sin entenderlos. Un comando puede borrar archivos o cambiar el sistema.
- Si un comando pide tu contraseña, es normal que **no se vean asteriscos ni letras** mientras escribes. Es una medida de seguridad: escribe la contraseña y pulsa Intro.
- Si algo sale mal, no pasa nada por parar. Copia el mensaje de error completo: ese texto es la mejor pista para arreglarlo.
- **Detener un comando**: si un comando tarda demasiado o te has equivocado, pulsa `Ctrl + C`. Eso le dice «para ahora» y te devuelve el control de la terminal. No rompe nada: es la forma normal de interrumpir. En Mac también es `Ctrl + C` en la terminal (no `Cmd + C`, que es copiar).

## 0.7. Copiar y pegar

Usaremos mucho copiar y pegar para no cometer errores al teclear comandos largos.

- **Copiar**: selecciona el texto y pulsa `Ctrl + C` en Linux y Windows, o `Cmd + C` en Mac.
- **Pegar**: pulsa `Ctrl + V` en Linux y Windows, o `Cmd + V` en Mac. En algunas terminales de Linux hay que usar `Ctrl + Mayús + V`.

Cuando digamos «pega la salida del comando», queremos decir: selecciona el texto que ha aparecido en la terminal después de ejecutar el comando, cópialo y pégalo donde te lo pidamos.

## 0.8. Internet, red local y «en local»

Vamos a ver las diferencias entre los distintos tipos de redes:

* **Internet** es la red mundial que conecta ordenadores de todo el planeta.
* La **red local** es la red de tu casa o tu aula: tu ordenador, tu móvil, la impresora y el router conectados entre sí.
* Decimos que algo funciona **en local** cuando se ejecuta en tu propio equipo, sin enviar los datos a un servidor de una empresa en internet. Nuestro asistente será local: el modelo de IA vivirá en tu ordenador.

Un **servidor** no es una clase especial de máquina: es un papel. Es cualquier ordenador conectado a una red —internet o la de tu casa— que hace un trabajo para otros que se lo piden: guardar tu correo, servir una página web o ejecutar un modelo de IA. Cuando usas un asistente «en la nube», quien piensa es un ordenador de esa empresa haciendo de servidor. En este curso, el servidor será tu propio ordenador haciendo ese papel para ti.

Ojo: descargar el modelo la primera vez sí necesita internet, igual que descargar un programa. Después podrá trabajar sin conexión.

## 0.9. A qué nos referimos con Inteligencia Artificial en este curso

Cuando decimos **modelo de IA** o **modelo de lenguaje**, nos referimos a un archivo grande, entrenado con muchísimo texto, que ha aprendido a predecir qué palabras vienen después de otras. Al hacerlo muy bien, parece que conversa, resume, traduce o programa.

Como ya vimos, su tamaño se mide en **parámetros**, los números internos que el entrenamiento fue ajustando hasta que el modelo aprendió a predecir bien. Más parámetros suele significar más capacidad, pero también más memoria para guardarlo y más trabajo para ejecutarlo. Para hacernos una idea: los modelos que usaremos en este curso tienen unos 8.000 millones (8B), que es lo que cabe en una tarjeta gráfica doméstica; y los modelos gigantes de las empresas llegan a cientos de miles de millones, por eso viven en sus servidores y no en casa. En el capítulo 4 veremos cómo elegir tamaño según el equipo.

Conviene recordar que un modelo de IA no es una persona, no tiene conciencia y no «sabe» como sabemos nosotros. Puede equivocarse e inventarse datos con total seguridad aparente: a eso se le llama **alucinación**, y es la razón de aprender también a comprobar sus respuestas. Y un apunte de tamaño: un modelo de 8.000 millones de parámetros ocuparía unos 16 GB guardado tal cual; los que descargaremos ocupan unos 5 GB porque vienen **cuantizados**, es decir, comprimidos guardando cada parámetro con menos precisión, como una foto en JPEG frente a la foto en bruto. La compresión habitual se llama Q4; lo veremos con detalle en los capítulos 2 y 4.

Un **asistente** es ese modelo rodeado de una interfaz cómoda y de instrucciones para una tarea. Un **agente** es un asistente al que además le damos herramientas para actuar: buscar en archivos, descargar una revista o encender una luz, siempre con los permisos que decidamos.

### ¿Qué sabe un modelo? ¿Se sabe los libros enteros? · Medio

No guarda los libros: guarda los **patrones** que sacó de leerlos. Imagina que lees millones de libros y, en vez de guardarlos, ajustas miles de millones de ruedecitas —los parámetros— para que, dado el principio de una frase, aciertes cómo sigue. Al terminar, los libros se tiran y solo quedan las ruedecitas. Por eso un modelo de 8B ocupa unos 5 GB y no terabytes: dentro no hay textos, hay una compresión con pérdidas de lo que leyó.

Consecuencia práctica: puede recitar de memoria fragmentos muy repetidos —frases célebres, código famoso—, pero si le pides la página 214 de una novela, se la inventará con total seguridad. A eso se le llama **alucinación**: no distingue «lo recuerdo» de «suena plausible», porque para él es lo mismo. Tampoco puede decirte de qué libro sacó un dato: literalmente, ya no lo sabe.

Lo que sí guarda, mezclado en sus parámetros, son tres cosas: el **idioma** —gramática, estilo, cómo se escribe un correo o un poema—, **conocimiento del mundo** —hechos, fechas, fórmulas— y **procedimientos** —cómo se resuelve una ecuación o se estructura un programa—. De ahí salen sus habilidades: un modelo local de 8B programa como un alumno aventajado y resuelve física de instituto o primeros cursos si razona paso a paso, pero se pierde en programas largos y falla en cálculo largo, porque predice texto, no calcula. Los modelos gigantes de las empresas están varios escalones por encima, con el mismo talón de Aquiles: inventan con aplomo.

### ¿Cómo se les entrena? · Medio

El **entrenamiento** tiene tres fases. Primera, el **preentrenamiento**: leer una cantidad absurda de texto —libros, web, código— jugando a predecir la siguiente palabra miles de millones de veces, ajustando las ruedecitas cada vez que falla. Dura meses en miles de tarjetas gráficas y es donde aprende casi todo. Segunda, el **ajuste por instrucciones**: personas le enseñan con ejemplos a responder como asistente y no como un loro que continúa textos. Tercera, el **alineamiento**: personas puntúan sus respuestas y se refuerza lo útil e inofensivo; de aquí salen también los rechazos de los que hablaremos en el capítulo 4. Cuando una empresa «libera» un modelo, nos da el resultado final de ese proceso: las ruedecitas ya ajustadas.

> Idea clave: el conocimiento de un modelo tiene fecha de caducidad, la del fin de su entrenamiento. No sabe nada de después salvo que se lo contemos en la conversación o se lo demos en documentos. Eso es justo el capítulo 6: darle los libros de verdad en el momento de preguntar, en vez de fiarlo todo a su memoria difusa.

### ¿Y cómo razona? ¿Y cómo usa herramientas? · Medio

La clave de todo lo demás: **el modelo solo hace una cosa, predecir el siguiente trozo de texto**. El razonamiento y las herramientas no son módulos aparte dentro de él; son formas de organizar esa predicción desde fuera.

Cuando un modelo «razona», lo que hace es escribirse a sí mismo un borrador antes de responder. Como cada palabra que escribe pasa a formar parte del contexto —lo que tiene «en la cabeza»—, el siguiente paso ya se predice con ese borrador delante. No piensa y luego habla: **habla, y eso le sirve para pensar**. En diciembre de 2026 lo comprobamos con un modelo diminuto en un móvil: sin modo de pensar adivinaba la velocidad de un tren —15 km/h, mal— y pensando en voz alta escribió los pasos y acertó los 90 km/h. No es que ese modo encienda un cerebro matemático: le deja gastar palabras en pasos intermedios, y cada paso hace más fácil predecir bien el siguiente. Por eso razonar cuesta tiempo: son palabras de más. ¿Y cómo aprendió el hábito? En el entrenamiento se le enseñó con millones de problemas resueltos paso a paso, reforzando las cadenas que llevaban a respuestas correctas.

Con las **herramientas** —en inglés, *tools*— pasa algo parecido, y aquí hay una idea que conviene fijar: la búsqueda en internet **no** sale del modelo. Lo que sale del modelo es una *petición escrita* con un formato acordado. El ciclo es así:

1. El programa que envuelve al modelo le dice al principio: «tienes estas herramientas: buscar en internet, leer un fichero, ejecutar un comando; si quieres usar una, escríbela en este formato».
2. El modelo, prediciendo texto, en vez de responder directamente escribe algo como `buscar("precio Mac mini")`. No ha buscado nada: solo ha escrito la petición, igual que escribe cualquier frase.
3. El programa detecta ese formato, **ejecuta la búsqueda de verdad**, fuera del modelo, y le pega el resultado en el contexto, como un mensaje más de la conversación.
4. El modelo continúa prediciendo, ya con esos datos delante, y responde usándolos. Si necesita otra herramienta, repite el ciclo.

Es como un jefe que no toca nada: dicta notas —«busca esto», «lee aquello»— y un ayudante las ejecuta y le trae los papeles. El modelo decide *qué* pedir y *qué hacer* con lo que vuelve; las manos son del programa. Por eso un modelo pequeño usa mal las herramientas: se equivoca al dictar la nota —formato roto, herramienta inventada— o se lía con lo que le traen. En el capítulo 7 montaremos ese ayudante y profundizaremos en las herramientas, una a una.

Este curso se centra en modelos de lenguaje, los que trabajan con texto. Pero hay otras familias muy conocidas: los **modelos generadores de imagen y vídeo**, que crean una imagen —o unos segundos de vídeo— a partir de una descripción escrita. También los hay que se pueden descargar y ejecutar en local, aunque piden bastante tarjeta gráfica. Los mencionaremos cuando encajen, pero el asistente que montamos aquí piensa con palabras.

## 0.10. Actividad del capítulo

1. Abre el explorador de archivos de tu equipo y localiza tu carpeta personal y la carpeta de Descargas.
2. Crea dentro de tu carpeta personal una carpeta llamada `curso-ia-local`.
3. Abre una terminal, comprueba que sabes cerrarla y vuelve a abrirla: la usaremos en los capítulos siguientes, empezando por identificar tu hardware en el 2.

No hace falta que sepas hacer nada más por ahora. De eso se encarga el curso.

## 0.11. Resumen

- No necesitas experiencia previa: explicaremos cada término y cada paso.
- Archivo, carpeta y ruta son las direcciones con las que nos moveremos por el disco.
- La terminal es una ventana para dar órdenes escritas; cada orden es un comando.
- «En local» significa que el modelo de IA trabaja en tu equipo, sin enviar tus datos fuera.
- Un modelo no guarda los libros que leyó: guarda patrones en sus parámetros, puede alucinar —inventarse datos con seguridad aparente— y su conocimiento tiene fecha de caducidad.
- · Medio: razonar es pensar en voz alta: el borrador escrito le sirve para predecir mejor. Y las herramientas las ejecuta el programa que lo envuelve; el modelo solo dicta la petición.
- El glosario y las cajas de colores te acompañarán durante todo el curso.

## Para saber más · Profundiza

- santi (@santtiagom_), «Agentes de IA 101: qué son y cómo funcionan» (5 de diciembre de 2026): [x.com/santtiagom_/status/2129233504357507256](https://x.com/santtiagom_/status/2129233504357507256). Explicación sencilla y poco técnica de qué es un agente, de qué piezas se compone —modelo, instrucciones, herramientas, ciclo, contexto, memoria, permisos y harness— y de cuándo conviene frente a un workflow. Su serie «12 conceptos de IA» inspira además el formato de figura por concepto de este curso. Y su guía sobre AI Engineering from Scratch (29 de diciembre de 2026, [x.com/santtiagom_/status/2137995480676143440](https://x.com/santtiagom_/status/2137995480676143440)) recomienda ese recurso gratuito de 342 lecciones en 20 fases sin hacerlas todas: elegir ruta según nivel y objetivo, construir primero a mano y avanzar solo cuando se puede explicar el resultado.
- **Nivel del curso — Nate Gentile**: «ChatGPT explicado desde cero» (2023), vídeo en español que recorre qué es un modelo de lenguaje sin dar nada por supuesto. <https://www.youtube.com/watch?v=FdZ8LKiJBhQ>
- **Para profundizar — 3Blue1Brown (Grant Sanderson)**: serie visual sobre redes neuronales y Transformers, ideal para ver las ideas antes de leer las fórmulas. <https://www.3blue1brown.com>
- **Para profundizar — Andrej Karpathy**: sus vídeos y cursos gratuitos —como *Neural Networks: Zero to Hero*— son una de las mejores puertas de entrada a cómo funcionan las redes neuronales por dentro. <https://karpathy.ai>
- **Nivel avanzado — Ashish Vaswani, Noam Shazeer, Niki Parmar, Jakob Uszkoreit, Llion Jones, Aidan Gomez, Łukasz Kaiser e Illia Polosukhin** (Google): «Attention Is All You Need» (2017), el artículo que presentó el Transformer, la arquitectura de casi todos los modelos de lenguaje actuales. <https://arxiv.org/abs/1706.03762>

## Lista de comprobación del capítulo

Antes de seguir, marca cada punto solo cuando puedas demostrarlo, no cuando «te suene»:

- [ ] Sé abrir el explorador de archivos y localizar mi carpeta personal y Descargas.
- [ ] He creado la carpeta `curso-ia-local` dentro de mi carpeta personal.
- [ ] Sé abrir una terminal en mi sistema y cerrarla sin miedo.
- [ ] Sé copiar un comando del curso y pegarlo en la terminal sin teclearlo a mano.
- [ ] Entiendo qué significan archivo, carpeta y ruta, y sé leer una ruta de ejemplo.
- [ ] Sé qué quiere decir «en local» y qué diferencia hay con usar un servicio en la nube.
- [ ] Conozco las reglas de seguridad con comandos: leer antes de pegar y desconfiar de lo que no entiendo.
- [ ] Sé dónde está el glosario y cómo se usan las cajas de colores del curso.
- [ ] Entiendo que el modelo no guarda los libros, que puede alucinar y que hay que comprobar sus respuestas.
