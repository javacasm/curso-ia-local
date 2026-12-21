# Capítulo 0. Antes de empezar, sin miedo

## 0.0 ¿De qué va este curso?

En este curso queremos aprender a montar un agente de IA local, algo de lo que todo el mundo habla. Vamos a explicarlo despacio:
* Un agente, es un asistente que utiliza IA para resolver tareas que le proponemos
* Local: sin necesidad de que nuestros datos o ficheros salgan de nuestro ordenador. También el procesamiento y hasta el cerebro de la IA estará en nuestro ordenador, usando recursos de procesamiento locales.

Para ello necesitaremos aprender muchas cosas, ... pero no te preocupes, lo hemos diseñado para comenzar desde 0.

Realmente este contenido es un diario cómo he ido aprendiendo y montando todo el sistema, paso a paso. Por eso es un camino personal, pero creo que puede ser útil a quien quiera intentarlo.

Soy un usuario bastante intensivo de IA y llevaba tiempo con la idea de montar un sistema de IA local. Pero fue al trabajar con Muse (el asistente de Meta) que vi realmente su potencial. Ahora ya quiero tener un asistente disponible que me ayude todo el tiempo, pero quiero el máximo de privacidad y el máximo de disponibilidad, sin cuotas.

Como todo lo relacionado con la tecnología es algo que cambia muy rápido, tan rápido que a medida que lo iba montando iban cambiando cosas. Eso no quiere decir que ya no sirva, todo lo que vayas aprendiendo te será útil más adelante, cuando tu sistema evolucione y crezca.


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
- **Arquitectura** es el «idioma» que entiende un procesador: las instrucciones que sabe ejecutar. Las dos grandes en ordenadores son **x86-64** (Intel y AMD de toda la vida) y **ARM** (móviles, Raspberry Pi y Mac actuales). Un programa compilado para una arquitectura no funciona tal cual en la otra; por eso, al descargar herramientas, a veces hay que elegir la versión adecuada. También oirás hablar de **RISC-V**, una arquitectura abierta que está creciendo en placas y microcontroladores.

[!todo] Comentar las características de ordenadores como el típico MacBook o mi portatil Lenovo 

[!todo] Añadir referencia a las diferencias y similitudes de un teléfono móvil o tablet con el PC.

[!todo] ¿Son adecuados los dispositivos móviles para meterles una IA local?

En el capítulo 2 veremos cómo saber qué piezas tiene tu equipo. No necesitas memorizar nada ahora.

## 0.4. Programas, aplicaciones y sistema operativo

Un **programa** o **aplicación** es una herramienta que hace algo: el navegador, un editor de texto o el programa que ejecutará nuestro modelo de IA.

[!todo] No enlazar "herramienta" con el glosario, mejor hacerlo cuando se hable de las tools de los agentes

El **sistema operativo** es el programa principal que organiza todo el ordenador: Windows, macOS o Linux. Es quien abre programas, guarda archivos y habla con el teclado, la pantalla y la tarjeta gráfica.

Linux merece una frase aparte: no es un único sistema, sino una familia. El núcleo —el **kernel**, creado por Linus Torvalds en 1991— es común, y sobre él cada comunidad construye su **distribución**: Ubuntu, Debian, Fedora, Arch o Linux Mint, que es la del equipo de referencia de este curso. Cada distribución tiene además sus **versiones** (por ejemplo, Linux Mint 22 o Ubuntu 24.04), que se suceden cada cierto tiempo. Cuando un paso dependa de la distribución, lo diremos; casi todo lo del curso funciona igual en cualquiera.

[!todo] Comentar los sistemas operativos de móviles y tablets

[!todo] Dejar claro que el sistema operativo no siempre viene determinado por el hardware y comentar los sistemas operativos disponibles para los sistemas de los que hemos hablado

**Instalar** un programa significa dejarlo preparado en el disco para poder abrirlo cuando queramos. **Descargar** es traer un archivo desde internet. Son cosas distintas: primero se descarga y después, a veces, se instala.

## 0.5. Archivos, carpetas y rutas

Un **archivo** o fichero es una unidad guardada en el disco: una foto, un documento, un PDF o un programa.

Una **carpeta** o directorio es un contenedor de archivos y de otras carpetas, como una carpeta de papel dentro de un archivador.

Algunas de las cosas que tenemos que usar depende del sistema operativo de nuestro ordenador. 


Si usas un sistema operativo tipo Linux o macOS, una **ruta** es la dirección completa de un archivo o carpeta. Por ejemplo:

```text
/home/ana/Documentos/revistas/raspberry-pi_172.pdf
```


Esas carpetas serán, más adelante, el taller de nuestros tres proyectos: la colección de Raspberry Pi Press, el *second brain* y la carpeta de trabajos de alumnos del revisor automático. Se lee de izquierda a derecha: dentro de `home`, dentro de `ana`, dentro de `Documentos`, dentro de `revistas`, está el archivo `raspberry-pi_172.pdf`.

En Windows las rutas suelen empezar por una letra de unidad:

```text
C:\Users\Ana\Documentos\revistas\raspberry-pi_172.pdf
```

No te preocupes por la diferencia: cuando un paso dependa del sistema operativo, daremos la versión para Linux, Windows y macOS.

## 0.6. Qué es la terminal y qué es un comando

La **terminal** es una ventana en la que damos órdenes escritas al ordenador. En vez de hacer clic en botones, escribimos una frase corta y pulsamos **Intro** (también llamada Enter o Return).

[!todo] Incluir imagen de un terminal
[!todo] referir otros términos similares: consola, ¿pantallita negra?

Cada orden escrita se llama **comando**. Por ejemplo, este comando pregunta qué tarjeta gráfica NVIDIA hay y cuánta memoria tiene:

```bash
nvidia-smi --query-gpu=name,memory.total --format=csv
```

No necesitas entenderlo todavía. En el curso, cada comando irá acompañado de:

1. Para qué sirve, en lenguaje normal;
2. Dónde hay que escribirlo;
3. Qué resultado deberías ver;
4. Qué hacer si aparece un error.

### Reglas de seguridad con comandos

- Copia los comandos del curso tal cual, sin cambiar letras ni espacios, hasta que entiendas qué hace cada parte.
- No pegues en la terminal comandos que te dé una página desconocida sin entenderlos. Un comando puede borrar archivos o cambiar el sistema.
- Si un comando pide tu contraseña, es normal que **no se vean asteriscos ni letras** mientras escribes. Es una medida de seguridad: escribe la contraseña y pulsa Intro.
- Si algo sale mal, no pasa nada por parar. Copia el mensaje de error completo: ese texto es la mejor pista para arreglarlo.
[!todo] Incluir cómo detener la ejecución de un comando

## 0.7. Copiar y pegar

Usaremos mucho copiar y pegar para no cometer errores al teclear comandos largos.

- **Copiar**: selecciona el texto y pulsa `Ctrl + C` en Linux y Windows, o `Cmd + C` en Mac.
- **Pegar**: pulsa `Ctrl + V` en Linux y Windows, o `Cmd + V` en Mac. En algunas terminales de Linux hay que usar `Ctrl + Mayús + V`.

Cuando digamos «pega la salida del comando», queremos decir: selecciona el texto que ha aparecido en la terminal después de ejecutar el comando, cópialo y pégalo donde te lo pidamos.

## 0.8. Internet, red local y «en local»

**Internet** es la red mundial que conecta ordenadores de todo el planeta.

La **red local** es la red de tu casa o tu aula: tu ordenador, tu móvil, la impresora y el router conectados entre sí.

Decimos que algo funciona **en local** cuando se ejecuta en tu propio equipo, sin enviar los datos a un servidor de una empresa en internet. Nuestro asistente será local: el modelo de IA vivirá en tu ordenador.

[!todo] Incluir revisado este texto: Un servidor no es otra cosa que otro ordenador que está conectado a través de Internet y al que te conecta de alguna forma para que realice algún trabajo por tí.

Ojo: descargar el modelo la primera vez sí necesita internet, igual que descargar un programa. Después podrá trabajar sin conexión.

## 0.9. A qué nos referimos con Inteligencia Artificial en este curso

Cuando decimos **modelo de IA** o **modelo de lenguaje**, nos referimos a un archivo grande, entrenado con muchísimo texto, que ha aprendido a predecir qué palabras vienen después de otras. Al hacerlo muy bien, parece que conversa, resume, traduce o programa.

No es una persona, no tiene conciencia y no «sabe» como sabemos nosotros. Puede equivocarse e inventarse datos con total seguridad aparente. Por eso aprenderemos también a comprobar sus respuestas.

Un **asistente** es ese modelo rodeado de una interfaz cómoda y de instrucciones para una tarea. Un **agente** es un asistente al que además le damos herramientas para actuar: buscar en archivos, descargar una revista o encender una luz, siempre con los permisos que decidamos.

[!todo] Conectar este "herramientas" con el glosario

[!todo] Incluir algún comentario sobre los modelos generadores de imágenes o vídeo

## 0.10. Actividad del capítulo

1. Abre el explorador de archivos de tu equipo y localiza tu carpeta personal y la carpeta de Descargas.
2. Crea dentro de tu carpeta personal una carpeta llamada `curso-ia-local`.
3. Abre una terminal y déjala abierta: la usaremos en el capítulo 2 para identificar tu hardware.

No hace falta que sepas hacer nada más por ahora. De eso se encarga el curso.

## 0.11. Resumen

- No necesitas experiencia previa: explicaremos cada término y cada paso.
- Archivo, carpeta y ruta son las direcciones con las que nos moveremos por el disco.
- La terminal es una ventana para dar órdenes escritas; cada orden es un comando.
- «En local» significa que el modelo de IA trabaja en tu equipo, sin enviar tus datos fuera.
- El glosario y las cajas de colores te acompañarán durante todo el curso.

## Para saber más

- **Ashish Vaswani, Noam Shazeer, Niki Parmar, Jakob Uszkoreit, Llion Jones, Aidan Gomez, Łukasz Kaiser e Illia Polosukhin** (Google): «Attention Is All You Need» (2017), el artículo que presentó el Transformer, la arquitectura de casi todos los modelos de lenguaje actuales. <https://arxiv.org/abs/1706.03762>
[!todo] Buscas una referencia o vídeo de un nivel más adecuado al curso para ilustrar estos conceptos. Dejar la referencia para un nivel más avanzado
- **Andrej Karpathy**: sus vídeos y cursos gratuitos —como *Neural Networks: Zero to Hero*— son una de las mejores puertas de entrada a cómo funcionan las redes neuronales por dentro. <https://karpathy.ai>
- **3Blue1Brown (Grant Sanderson)**: serie visual sobre redes neuronales y Transformers, ideal para ver las ideas antes de leer las fórmulas. <https://www.3blue1brown.com>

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
