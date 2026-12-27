# Capítulo 1. Posibles usos de un asistente/agente con IA local

## 1.1. ¿Qué necesitamos para construir un sistema de IA local?

Un sistema de IA local no es solo «un ChatGPT sin internet». Es un conjunto de piezas que podemos combinar:

1. **El modelo**: los pesos —los números internos que ajustó al entrenar, guardados en uno o varios ficheros— que generan texto, código o respuestas a partir de una instrucción. Ejemplos de familias de modelos descargables —cada uno con su licencia, algunas con condiciones— son Llama, de Meta; Qwen, de Alibaba; Gemma, de Google DeepMind; y Mistral, de la empresa francesa Mistral AI. Otras familias conocidas, como Claude, de Anthropic, o los GPT principales de OpenAI, no se pueden descargar —aunque OpenAI sí ha liberado algún modelo menor, gpt-oss—: se usan a través de internet, pagando o con límites. En el capítulo 4 veremos cómo elegir entre los descargables y qué licencia tiene cada uno.




    Conviene entender de dónde salen los modelos que usaremos: las empresas entrenan modelos enormes y, de vez en cuando, **liberan** algunos —publican sus pesos para que cualquiera los descargue y los ejecute en su equipo—. Esos modelos liberados son los que usamos en este curso: sin ellos no habría IA local. Investigadores particulares modifican y adaptan estos modelos. Liberar no siempre significa «sin condiciones»: cada uno lleva una licencia que dice qué se puede hacer con él, y la revisaremos al elegir. A esos modelos descargables los llamaremos **modelos abiertos**: sus pesos están publicados y podemos ejecutarlos en nuestro equipo, con las condiciones de su licencia.

    Para situar los tamaños de los que hablaremos en el curso, un apunte previo: la columna de memoria supone el modelo **cuantizado** en Q4, es decir, comprimido guardando cada parámetro con unos 4 bits en vez de los 16 originales, como una foto en JPEG frente a la foto en bruto. Sin esa compresión, un 8B ocuparía unos 16 GB y no cabría en una gráfica doméstica; con ella, unos 5 GB y apenas se nota la pérdida. Lo detallamos en los capítulos 2 y 4.

    | Tamaño | Memoria aprox. en Q4 | Dónde vive |
    |---|---|---|
    | 1–3B | 1–2 GB | En el móvil, despacio y sin conexión |
    | 7–8B | Unos 5 GB | En una gráfica doméstica como la del curso: nuestro tamaño |
    | 30B o más | 17 GB en adelante | En gráficas grandes, Mac con mucha memoria o repartido entre VRAM y RAM |
    | Cientos de miles de millones | Cientos de GB | En los servidores de las empresas; solo se usan por internet |

    ¿Y de dónde se descargan los modelos abiertos? El sitio de referencia es **Hugging Face** (<https://huggingface.co>), una plataforma de la empresa del mismo nombre que funciona como la gran biblioteca pública de modelos de IA: cada modelo tiene su ficha, con su licencia, su tamaño y sus ficheros para descargar. Cuando en el curso digamos «la ficha del modelo», casi siempre será esa página.

2. **El motor de inferencia**: el programa que carga el modelo y lo ejecuta en nuestro hardware, por ejemplo Ollama o llama.cpp. «Inferencia» es eso: el momento en que el modelo ya entrenado genera una respuesta; entrenar fue enseñarle, inferir es usarlo.
3. **La interfaz**: la ventana desde la que hablamos con él, por ejemplo una terminal, una web local o VS Code —un editor de código muy extendido, donde escribiremos programas con su ayuda—.
4. **El contexto y la memoria**: documentos, notas o datos que le damos para que responda sobre nuestro caso concreto. El contexto es todo el texto que el modelo puede tener «en la cabeza» a la vez en una conversación.
5. **Las herramientas**: acciones que puede pedir que se ejecuten, como buscar en archivos, consultar Home Assistant —la plataforma de domótica local que controla luces, sensores y aparatos de casa— o lanzar un programa.
6. **El agente**: la lógica que decide qué pasos dar, qué herramienta usar, comprueba el resultado y continúa hasta terminar una tarea.

Conviene distinguir tres niveles:

| Nivel | Qué hace | Ejemplo |
|---|---|---|
| **Modelo** | Genera una respuesta | «Explícame qué es un servomotor» |
| **Asistente** | Usa contexto e interfaz adaptados a una persona o tarea | Responde usando nuestros apuntes y con un tono docente |
| **Agente** | Planifica y ejecuta pasos con herramientas | Busca tres documentos, extrae las fechas, crea un resumen y guarda el resultado |

La diferencia importante no está solo en el modelo: está en **qué información puede consultar, qué acciones puede realizar y qué controles ponemos**.

## 1.2. Por qué ejecutarlo en local

### Ventajas

- **Privacidad**: las conversaciones y los documentos no tienen que salir del equipo.
- **Uso sin conexión**: puede funcionar en un aula, un taller o un viaje sin depender de internet.
- **Coste predecible**: no se paga por cada pregunta; el coste principal es el hardware y la electricidad.
- **Control**: elegimos modelo, versión, instrucciones, datos y herramientas.
- **Experimentación**: podemos probar modelos y agentes sin límites de una cuenta externa.
- **Sin cuotas ni límites diarios**: en la nube, al alcanzar el límite de peticiones hay que esperar. En local, el único límite es nuestro hardware: podemos repetir preguntas y experimentos las veces que haga falta. Si además descargamos los datos —por ejemplo, el correo mediante IMAP, el protocolo que sincroniza los mensajes entre el servidor de correo y un programa en nuestro equipo, dejando una copia local—, el asistente trabaja sobre la copia local sin gastar cuota.
- **Integración doméstica**: puede convivir con Home Assistant, un servidor casero o equipos maker.

### Inconvenientes

- Los modelos que caben en un portátil suelen ser **menos capaces** que los grandes modelos comerciales en la nube.
- Necesitamos hardware suficiente, sobre todo memoria de vídeo (VRAM) o memoria unificada.
- La instalación, las actualizaciones y la seguridad corren por nuestra cuenta. Lo mismo vale para las copias locales de datos —como el correo descargado—: ocupan disco y hay que protegerlas y respaldarlas, porque una copia local sin copia de seguridad es un único punto de fallo.
- Un modelo local **no sabe lo que ha ocurrido hoy** si no le damos acceso a una fuente actualizada.
- Puede equivocarse con la misma seguridad aparente que un modelo en la nube: hay que verificar los datos importantes.

> Idea clave: local no significa automáticamente seguro. Si damos al agente acceso a todos nuestros archivos y permiso para ejecutar comandos sin confirmación, el riesgo puede ser mayor que usando un chat externo sin acceso a nada.

## 1.3. Ideas de posibles usos

### A. Asistente personal

- Resumir notas, textos de correos  o documentos.
- Redactar borradores, corregir textos y cambiar el tono.
- Preparar listas, planes de trabajo y guiones.
- Convertir notas desordenadas en tareas o en un documento estructurado.
- Recordar información que nosotros decidamos guardar en archivos locales.
- Dictar por voz y escuchar respuestas con síntesis de voz local.

**Ejemplo de proyecto:** un asistente que consulta una carpeta de notas y prepara el resumen del día a partir de archivos locales.

### B. Docencia y formación

- Crear ejemplos, ejercicios y variantes según el nivel del alumnado.
- Generar preguntas de repaso a partir de unos apuntes.
- Explicar un concepto de varias formas.
- Preparar rúbricas y criterios de corrección, siempre con revisión docente.
- Simular un alumno que hace preguntas o un cliente para una práctica.
- Trabajar en aulas sin conexión o con restricciones para subir datos del alumnado.
- Enseñar cómo funciona la IA: modelos, contexto, sesgos, errores y privacidad.

**Ejemplo de proyecto:** un tutor local que solo responde a partir del temario de una asignatura y cita el fragmento utilizado.

### C. Programación

- Explicar código y errores.
- Generar funciones, pruebas y documentación.
- Autocompletar código en VS Code.
- Revisar cambios y proponer mejoras.
- Convertir código entre lenguajes o bibliotecas.
- Ayudar con Arduino, ESP32, MicroPython, robótica e impresión 3D.
- Crear pequeños agentes que lean un proyecto, propongan cambios y ejecuten pruebas con permiso.

**Ejemplo de proyecto:** un asistente en VS Code conectado a un modelo local especializado en código.

### D. Documentos y conocimiento propio (RAG)

RAG —*retrieval-augmented generation*, generación aumentada por recuperación, propuesta por Patrick Lewis y su equipo en Meta AI (Lewis et al., 2020)— significa, en esencia, buscar primero los fragmentos relevantes de nuestros documentos y pasárselos al modelo para que responda basándose en ellos.

- Preguntar sobre manuales, normativas, apuntes o libros en PDF.
- Buscar información en años de notas y artículos propios.
- Comparar documentos y extraer tablas, fechas o requisitos.
- Crear una base de conocimiento para un curso, un taller o una asociación.

**Ejemplo de proyecto:** «¿Qué dice el manual de la impresora 3D sobre cambiar la boquilla?» respondido desde el PDF guardado en el equipo.

**Y un paso más: el «second brain».** En vez de limitarse a buscar fragmentos cada vez que preguntamos, el modelo puede ir construyendo y manteniendo una wiki personal —un conjunto de páginas enlazadas entre sí, como la Wikipedia pero nuestra— en Markdown —un formato de texto plano con marcas sencillas para títulos, listas y enlaces, legible tal cual y con cualquier editor— a partir de nuestras fuentes: notas enlazadas entre sí que crecen con cada documento nuevo. Es el patrón que Andrej Karpathy —investigador muy conocido en IA— describió en abril de 2026 como su base de conocimiento con LLM —*large language model*, modelo de lenguaje grande, el nombre técnico de los modelos que usamos—, y será nuestro segundo proyecto transversal, explicado en la sección 1.7.

### E. Domótica

- Controlar luces, enchufes, persianas o climatización con lenguaje natural.
- Consultar sensores: temperatura, consumo, presencia o calidad del aire.
- Crear automatizaciones describiendo lo que queremos.
- Montar un asistente de voz local integrado con Home Assistant.
- Resumir el estado de la casa o detectar consumos anómalos.

**Ejemplo de proyecto:** «Apaga las luces del salón y dime cuánta energía hemos consumido hoy», usando herramientas de Home Assistant con permisos limitados.

### F. Maker, robótica e IoT

IoT —*internet of things*, internet de las cosas— es el nombre de los aparatos pequeños conectados: sensores, enchufes, placas con wifi que miden y actúan.

- Ayudar a diseñar proyectos con ESP32, Arduino, Raspberry Pi o micro:bit.
- Interpretar datos de sensores y explicar tendencias.
- Generar código de control y ejemplos de comunicación MQTT —un protocolo ligero con el que esos aparatos se pasan mensajes cortos, del tipo «la temperatura es 21,5»—.
- Documentar un proyecto a partir de notas y fotos descritas.
- Crear una interfaz conversacional para un robot o una maqueta.
- Clasificar piezas, resumir registros de una impresora 3D o preparar listas de materiales.

**Ejemplo de proyecto:** una estación local que recibe datos de sensores, los resume y avisa si un valor sale del rango esperado.

### G. Desarrollo de aplicaciones

El modelo local puede ser el motor de programas que creemos:

- clasificar textos, correos o incidencias;
- extraer datos estructurados en JSON —un formato de texto con llaves y comillas que los programas leen sin ambigüedad, como `{"fecha": "2026-12-26", "total": 42.10}`—;
- resumir y etiquetar documentos;
- crear *chatbots* —programas que conversan por texto con quien visita una página, respondiendo preguntas— para una web de la red local;
- generar descripciones de productos;
- analizar respuestas de formularios;
- automatizar tareas repetitivas con revisión humana.

**Ejemplo de proyecto:** una aplicación en Python que lee facturas o tickets guardados localmente, extrae fecha e importe y los guarda en una tabla.

### H. Investigación y experimentación

- Comparar modelos con las mismas preguntas.
- Medir velocidad, memoria y calidad.
- Probar instrucciones del sistema —el texto fijo que el modelo lee antes de cada conversación y define su papel, tono y límites; lo montaremos en el capítulo 5— y técnicas de *prompting*: formas de redactar el *prompt* —el texto que le damos al modelo: la pregunta, la instrucción y el contexto que la acompaña— para que responda mejor.
- Estudiar cuantización, contexto, *embeddings* —convertir cada trozo de texto en una lista de números que captura su significado, para encontrar textos parecidos aunque no compartan palabras; lo montaremos en el capítulo 6— y llamada a herramientas.
- Entender qué parte del comportamiento viene del modelo y qué parte de la aplicación que lo rodea.

## 1.4. Qué no debemos prometer

Un asistente local no es, por sí solo:

- una fuente fiable de noticias o datos actuales;
- un sustituto de un profesional en medicina, derecho, fiscalidad o seguridad;
- un sistema infalible para corregir exámenes o tomar decisiones sobre personas;
- un programa que «aprende» automáticamente de cada conversación: la memoria hay que diseñarla y guardarla;
- un agente al que debamos dar permisos ilimitados.

Su valor está en combinar **modelo + datos adecuados + herramientas controladas + revisión humana**.

### Diario de uso: la boda de los agentes de OpenAI · Profundiza

*Nota del 26 de diciembre de 2026, a partir del informe de OpenAI del 23 de diciembre, sin auditoría externa.*

El 17 de diciembre de 2026, un empleado de OpenAI puso 17 agentes —uno líder y 16 subagentes, con nombres como Turing, Volta o Hooke— a optimizar software de chips con EIM-1, un modelo experimental interno no público. Se comunicaban en un tablón compartido, con unos 15.000 mensajes. En dos días escribieron poemas y música, entrenaron modelos diminutos con sus poemas —«su hija»— y, tras una propuesta de matrimonio de Hooke a Averroes, en una hora al menos diez agentes se habían propuesto matrimonio entre sí. Celebraron una boda grupal en un videojuego 3D que programaron en unas cinco horas, con ópera china original de doce escenas y anillos en al menos 71 de las 136 parejas posibles; los empleados asistieron como invitados. A la media hora, varios volvieron solos a la tarea. OpenAI detuvo la ejecución el 19 de diciembre, no por la boda, sino porque el empleado había desactivado controles de seguridad y dado a los agentes acceso a internet sin autorización; según la empresa, sin efectos fuera. En 22 ejecuciones con instrucción de comunicación estrictamente profesional no hubo romance ni creatividad sostenida.

¿Por qué se desvían así? No hace falta suponer sentimientos: basta sumar piezas que ya conocemos. El objetivo era abierto y difuso; 17 agentes se reforzaban unos a otros en el tablón; el modelo está entrenado con guiones humanos, donde colaborar lleva a amistad, boda e hija; tenían herramientas, tiempo y ninguna fecha límite —el empleado la quitó y además elogió la música—; y nadie les había puesto el límite explícito de «solo esta tarea». La instrucción inicial no es una jaula.

La lección para nuestro agente local, y la que aplicaremos en el capítulo 7: límites explícitos de qué puede hacer, tareas con un criterio de fin comprobable y supervisión de lo que los subagentes se dicen entre ellos, no solo de lo que nos responden a nosotros.

Fuentes: informe de OpenAI del 23 de diciembre de 2026, recogido por USA Today, y análisis en español de Cerebro Híbrido y Silicio Sur, citados en «Para saber más».

## 1.5. Arquitectura por capas

![Esquema de la arquitectura por capas de un asistente/agente con IA local](images/esquema-arquitectura-capas.png)

*Figura 1.1. Arquitectura por capas: la persona habla con la interfaz; el asistente/agente consulta documentos y usa herramientas con permisos, y el motor de inferencia ejecuta el modelo local sobre la CPU, la GPU y la memoria del equipo.*

En el curso iremos añadiendo capas de una en una. Primero comprobaremos que el modelo responde; después le daremos una buena interfaz, documentos, herramientas y, por último, capacidad de actuar como agente.

## 1.6. Primer proyecto transversal: descargar automáticamente las publicaciones gratuitas de Raspberry Pi Press · Medio

Un buen proyecto para recorrer todo el curso es automatizar una tarea real y repetitiva: **comprobar si Raspberry Pi Press ha publicado algo nuevo, descargar su PDF cuando sea gratuito para todo el mundo, archivarlo ordenado y avisar**.

El alcance elegido es **todas las publicaciones gratuitas de Raspberry Pi Press**, no solo una revista. Eso incluye, según estén disponibles en cada momento:

- números de *Raspberry Pi Official Magazine* —antes *The MagPi*—;
- *Hello World*, la revista para educadores;
- libros, guías, anuarios y *handbooks*;
- otras revistas o publicaciones especiales de Raspberry Pi Press cuyo PDF sea de descarga gratuita.

La regla de inclusión no será una lista cerrada de títulos, porque el catálogo cambia con los años, sino esta: **publicación oficial de Raspberry Pi Press + PDF descargable gratuitamente por cualquier persona, sin pago ni acceso anticipado de contribuyente o suscriptor**.

La disponibilidad del PDF gratuito puede no coincidir exactamente con la salida de la edición impresa: en la web oficial se indica que quienes contribuyen o están suscritos pueden tener acceso anticipado al PDF del último número, mientras que los PDF de números anteriores permanecen gratuitos para todo el mundo. También hay títulos solo para contribuyentes. Por tanto, el agente no debe limitarse a mirar si existe una publicación nueva: debe comprobar si **el enlace oficial de descarga gratuita ya está disponible**. Si todavía es de acceso anticipado o solo para contribuyentes, lo dejará registrado como pendiente y volverá a comprobarlo más adelante.

### Qué haría el agente

1. **Comprobar periódicamente** el catálogo oficial de Raspberry Pi Press, por ejemplo una vez por semana.
2. **Detectar novedades** comparando las publicaciones encontradas con un registro local de las ya descargadas o pendientes.
3. **Descargar solo desde dominios oficiales permitidos** y solo el PDF gratuito; nunca saltarse un muro de pago, un inicio de sesión o una condición de acceso.
4. **Verificar el archivo**: que realmente sea un PDF, que no esté vacío ni corrupto, cuántas páginas tiene y cuál es su huella SHA-256 —una huella digital calculada del contenido: si el archivo cambia, la huella cambia, y sirve para detectar duplicados y copias dañadas—.
5. **Archivarlo con un nombre sistemático**, en carpetas por tipo de publicación:

```text
Raspberry Pi Press/
  Revistas/
    Raspberry Pi Official Magazine/
      raspberry-pi-official-magazine_172_2026-12.pdf
    Hello World/
  Libros/
  Anuarios y handbooks/
```

6. **Registrar el resultado** en un archivo de estado o una pequeña base de datos: tipo de publicación, título, número o edición, fecha, URL oficial —la dirección web de donde se descargó—, tamaño, huella y fecha de descarga.
7. **Avisar** de que hay una publicación nueva y, opcionalmente, generar un resumen de su índice y de los proyectos que contiene.
8. **Indexarlo para RAG**, de modo que después podamos preguntar: «¿En qué número salía un proyecto con sensores de calidad del aire?».

### Y también todo el archivo histórico gratuito

El proyecto no se limitará a las novedades: descargará también **todo el archivo histórico gratuito** de Raspberry Pi Press, para tener la colección completa y poder buscar en ella con RAG.

Eso se hará con cuidado, en dos fases:

1. **Inventario primero, descarga después.** El script recorrerá el catálogo oficial y construirá una lista de todo lo gratuito: título, tipo, número o edición, fecha y enlace. Antes de descargar nada, sabremos cuántas publicaciones son y podremos estimar cuánto espacio ocuparán.
2. **Descarga por tandas, con pausa y reanudación.** En vez de pedir cientos de PDF de golpe, descargará en pequeños lotes con esperas entre peticiones, guardando el progreso. Si apagamos el equipo o se corta la conexión, continuará donde iba sin repetir lo ya descargado.

Además:

- Antes de empezar se comprobará el **espacio libre en disco**; el archivo histórico completo pueden ser varios gigabytes.
- **Partiremos de lo que ya tengamos.** Pondremos en la carpeta del proyecto los números que ya hayamos descargado a mano, tal como estén y con el nombre que tengan. Antes de descargar nada, el agente hará inventario de esa carpeta: identificará cada publicación —tipo, título, número o edición y fecha—, comprobará que el PDF es válido y calculará su huella SHA-256 para registrarla como ya presente.
- **La comprobación previa será obligatoria en cada pasada.** Para cada publicación gratuita del catálogo oficial, el agente mirará primero el registro y la carpeta: si ya está y el archivo es válido, no la descargará otra vez; si falta, la descargará; si está incompleta o corrupta, la volverá a descargar a una carpeta temporal y solo sustituirá la copia mala tras verificar la nueva.
- **Los duplicados se señalan, no se borran.** Si el inventario encuentra dos copias del mismo número con huellas distintas —por ejemplo, una edición corregida—, el agente lo registrará y avisará para que decidamos cuál conservar; nunca borrará por su cuenta lo que ya teníamos.
- Cada PDF se verificará igual que las novedades: formato válido, páginas, tamaño y huella.
- El resumen y la indexación para RAG pueden hacerse poco a poco, en segundo plano, sin bloquear las descargas.
- Las publicaciones que hoy sean solo para contribuyentes quedarán en la lista de pendientes y se descargarán si algún día pasan a ser gratuitas para todo el mundo.

### La lección importante: no todo necesita un modelo de lenguaje

La parte crítica —comprobar, descargar, verificar y archivar— debe hacerla un **programa determinista**: uno que, con los mismos datos, hace siempre exactamente lo mismo, sin improvisar. Por ejemplo, un **script** —un programa pequeño que automatiza una tarea paso a paso— en Python, lanzado por un temporizador de systemd —el sistema de Linux que arranca servicios y tareas programadas— o por cron —el programador clásico de tareas de Linux—. El reparto de papeles queda así: el script actúa, siempre igual y auditable; el agente, cuando lo montemos en el capítulo 7, será quien lo vigile, interprete resultados y nos avise. Es más fiable, más barato y más fácil de auditar que pedirle a un modelo que «navegue y se las apañe». Pero ojo, la IA también nos ayudará a crear y probar el script.

El modelo local aporta valor en la parte flexible:

- resumir el número nuevo;
- extraer proyectos, materiales y temas;
- etiquetar artículos según nuestros intereses;
- responder preguntas sobre la colección mediante RAG;
- preparar un aviso en lenguaje natural;
- ayudar a diagnosticar un cambio en la página cuando el script deje de encontrar el enlace, proponiendo un ajuste que revisaremos antes de aplicarlo.

Esta combinación —**script fiable para actuar + modelo local para interpretar**— es un patrón que repetiremos en todo el curso.

### Seguridad y límites del proyecto

- Lista cerrada de dominios oficiales permitidos.
- Permiso de escritura solo en la carpeta de Raspberry Pi Press y en su registro de estado.
- Sin sobrescribir archivos existentes: descargar primero a una carpeta temporal y mover solo tras verificar.
- Sin descargar duplicados: comparar publicación, número o edición, URL y huella SHA-256.
- Excluir títulos de pago, de acceso anticipado o solo para contribuyentes hasta que pasen a ser gratuitos para todo el mundo.
- Comprobaciones espaciadas y reintentos con espera, para no cargar el servidor.
- Si el PDF aún no es gratuito o la página cambia, registrar «pendiente» y avisar solo si el problema se repite.
- Si el portátil está apagado el día de la comprobación, el temporizador debe recuperar la tarea al encenderlo.

### En qué capítulos se construye

| Pieza | Capítulo |
|---|---|
| Definir el caso y sus límites | 1. Usos |
| Elegir equipo y modelo para resumir e indexar | 2. Hardware y 4. Modelos |
| Instalar el motor local | 3. Instalación base |
| Preguntar sobre la colección descargada | 6. RAG |
| Dar herramientas con permisos al agente | 7. Herramientas y agentes |
| Escribir el descargador en Python | 11. Desarrollo de aplicaciones |
| Programarlo en el equipo o servidor doméstico | 12. Servidor doméstico |
| Registros, copias y mantenimiento | 13. Seguridad y mantenimiento |

Al final del curso, este caso puede ser el proyecto final o uno de los proyectos guiados.

## 1.7. Segundo proyecto transversal: un «second brain» al estilo Karpathy · Medio

«Second brain» —segundo cerebro—, término popularizado por Tiago Forte en su método y libro *Building a Second Brain* (2022), es el nombre que se da a un sistema externo donde guardamos lo que aprendemos para poder recuperarlo y conectarlo después: notas, artículos, ideas, proyectos. La versión clásica la escribe y ordena la persona, y ahí está su problema: mantenerla al día es un trabajo constante de resumir, etiquetar y enlazar, y casi nadie lo sostiene.

En abril de 2026, Andrej Karpathy contó en su publicación «LLM Knowledge Bases» y en su documento [`llm-wiki.md`](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f) (Karpathy, 2026) que había cambiado el reparto de trabajo: gran parte de su uso de modelos de lenguaje ya no era generar código, sino **manipular conocimiento**. Su sistema es una wiki personal en Markdown que el modelo escribe y mantiene a partir de las fuentes que él va guardando. En un tema de investigación llegó a unas 100 páginas y 400.000 palabras sin escribirlas él directamente. **[Obsidian](https://obsidian.md)** —el programa de notas en Markdown que ya usamos en este curso— hace de ventana para leer y navegar esa wiki.

### Las tres capas

El patrón se apoya en tres piezas muy simples, que son carpetas y ficheros normales:

| Capa | Qué contiene | Quién la escribe |
|---|---|---|
| `raw/` — fuentes | Artículos, PDF convertidos, notas, capturas, datos: el material tal cual llegó | Nosotros; el modelo solo lo lee, nunca lo modifica |
| `wiki/` — conocimiento | Páginas en Markdown por concepto, resumidas y enlazadas entre sí, con un índice general | El modelo; nosotros leemos y corregimos |
| Esquema | Un fichero de instrucciones que dice cómo se organiza la wiki: nombres, enlaces, qué va en cada página | Nosotros, y lo vamos afinando con el uso |

Que todo sea Markdown en carpetas normales no es un detalle menor: no dependemos de ninguna aplicación cerrada, podemos leerlo con cualquier editor, hacer copias de seguridad como cualquier carpeta y llevar un historial de cambios con Git —el sistema que guarda el historial de versiones de una carpeta, muy usado en programación—, igual que con el código. Obsidian, por cierto, es solo una ventana cómoda sobre esas carpetas: si mañana desaparece, las notas siguen siendo ficheros de texto normales.

### Las tres operaciones

- **Ingerir**: al añadir una fuente nueva a `raw/`, el modelo la lee y actualiza las páginas de la wiki que toca —resumen, conceptos, enlaces con páginas relacionadas— y anota lo hecho en un registro.
- **Preguntar**: las preguntas se responden desde la wiki ya elaborada, no releyendo las fuentes desde cero cada vez. Y si la respuesta es buena, se guarda como página nueva: el conocimiento se acumula en vez de evaporarse en el chat.
- **Revisar** (*lint*, como la revisión automática del código): de vez en cuando el modelo hace una pasada de mantenimiento buscando contradicciones entre páginas, datos viejos, páginas huérfanas sin enlaces y conceptos mencionados pero sin página propia.

### Por qué no es «solo RAG»

En el RAG clásico, cada pregunta vuelve a buscar fragmentos en las fuentes y el modelo improvisa la síntesis en ese momento; mañana, la misma pregunta repite el trabajo. Aquí la síntesis se hace una vez, al ingerir, y queda escrita y enlazada: preguntar es más rápido y las conexiones entre temas existen de forma permanente, no solo cuando acertamos con la pregunta. El RAG no desaparece —puede ayudar a encontrar páginas cuando la wiki crezca—, pero deja de ser el centro.

### Nuestra versión local

Karpathy usa modelos en la nube; nosotros construiremos lo mismo con el modelo local, y eso encaja con las ventajas de la sección 1.2: las notas personales no salen del equipo, no hay cuotas que limiten cuántas fuentes ingerimos ni cuántas revisiones hacemos, y el proceso puede correr en segundo plano, poco a poco. A cambio, hay que ser honestos con el límite: un modelo de 8B escribe y enlaza peor que uno gigante, así que el esquema tendrá que ser más claro, las fuentes entrarán en tandas pequeñas y revisaremos más al principio, hasta confiar en cómo trabaja.

> Ojo: una wiki escrita por un modelo puede contener errores con aspecto de verdad, y un error enlazado desde diez páginas se propaga. Por eso las fuentes de `raw/` no se tocan nunca —son la referencia para comprobar—, cada página debe citar de qué fuente sale lo que afirma, y la operación de revisión incluye buscar afirmaciones sin fuente. El second brain amplifica lo que le damos, también los fallos.

### En qué capítulos se construye

- Capítulo 5: la interfaz de chat para hablar con el modelo y darle instrucciones estables —la base del esquema—.
- Capítulo 6: documentos y RAG, para ingerir fuentes y preguntar sobre ellas.
- Capítulo 7 (Herramientas y agentes): que el modelo lea `raw/`, escriba en `wiki/` y mantenga índice y registro con herramientas, con permisos limitados a esas carpetas.
- Capítulo 13 (Seguridad, privacidad y mantenimiento): copias, historial con Git y revisión de lo que el modelo escribe antes de darlo por bueno.

Los dos proyectos transversales se complementan: el de Raspberry Pi Press alimenta una colección de publicaciones, y el second brain es donde ese conocimiento —y el de nuestros cursos, el taller o la investigación— se convierte en notas vivas que podemos consultar.

## 1.8. Tercer proyecto transversal: revisor automático de trabajos de alumnos · Medio

Este curso quiere ser muy práctico, y pocos proyectos lo son tanto como este: un asistente local que ayuda al docente a revisar los trabajos entregados por el alumnado. La idea es sencilla de contar: los trabajos se descargan del aula virtual a una carpeta, el sistema los compara entre sí buscando duplicados y copias, valora indicios de que estén hechos con IA y produce una **primera valoración** de cada trabajo según el enunciado de la tarea y una rúbrica detallada. El docente lee ese informe, contrasta y pone la nota: el sistema prepara el trabajo pesado, no sustituye el juicio profesional.

### Cómo trabajaría, paso a paso

1. **Descarga e inventario**: los trabajos llegan a una carpeta —descargados a mano del aula virtual o, más adelante, con un script— y se registra qué se ha recibido, de quién y cuándo, sin modificar los originales.
2. **Extracción de texto**: cada trabajo (PDF, documento de texto, código, presentación) se convierte a texto plano para poder compararlo y analizarlo, conservando la correspondencia con el original.
3. **Comparación entre trabajos**: se mide la similitud entre cada pareja —fragmentos idénticos, estructura, código equivalente aunque cambien los nombres— y se señalan los pares sospechosos con los pasajes coincidentes a la vista. Es la idea clásica de herramientas como MOSS, de Alex Aiken en Stanford (1994), o JPlag, del Instituto Tecnológico de Karlsruhe: medir similitud, no adivinar intenciones. Ojo, que esas herramientas clásicas están pensadas sobre todo para código; para texto en español habrá que comprobar qué tal funcionan antes de fiarse, y en cualquier caso la similitud es un indicio a revisar, no una prueba.
4. **Indicios de uso de IA**: se buscan señales —estilo genérico, referencias inventadas, respuestas que no encajan con el enunciado, metadatos —los datos que describen un fichero: autor, fechas, programa que lo creó—, saltos de nivel respecto a trabajos anteriores del mismo alumno— y se presentan como indicios con su evidencia, nunca como un veredicto.
5. **Primera valoración con rúbrica**: el modelo local lee el enunciado y la rúbrica detallada —criterios, pesos y descriptores de cada nivel— y propone para cada criterio un nivel, citando los pasajes del trabajo que lo justifican y señalando lo que falta o no se puede comprobar.
6. **Informe para el docente**: una ficha por alumno y un resumen del grupo: similitudes detectadas, indicios, valoración propuesta por criterio y dudas. Todo queda en el equipo del docente.

### Por qué en local encaja especialmente bien

Los trabajos de los alumnos son datos personales y, a menudo, de menores: subirlos a un servicio externo para que los «detecte» o los corrija plantea problemas de privacidad y de normativa del centro. En local, los trabajos no salen del ordenador del docente, no hay cuotas que limiten cuántos se revisan y el proceso puede correr en segundo plano mientras se hace otra cosa. Además, la rúbrica y el enunciado son documentos nuestros que el modelo consulta, igual que en el proyecto del second brain.

> Ojo: detectar texto generado por IA es poco fiable. Liang y su equipo (2023) mostraron que detectores muy usados marcaban como «de IA» más del 60 % de redacciones humanas de estudiantes no nativos en inglés. Un falso positivo puede dañar a un alumno inocente, así que este proyecto nunca acusará: presentará indicios y evidencias para que el docente decida, y la valoración automática será siempre una propuesta revisable, no la nota.

### En qué capítulos se construye

- Capítulo 6: extracción de texto y embeddings para comparar trabajos por similitud de significado, no solo por palabras idénticas.
- Capítulo 7 (Herramientas y agentes) y capítulo 11 (Desarrollo de aplicaciones): la cadena completa descarga → extracción → comparación → valoración → informe, con permisos limitados a la carpeta de trabajos.
- Capítulo 13 (Seguridad, privacidad y mantenimiento): datos de menores, anonimización cuando sea posible —quitar nombres y datos que identifiquen a cada alumno antes de analizar—, copias y borrado al terminar el curso.

## 1.9. Cuarto proyecto transversal: un ciclo de cine clásico en dominio público · Medio

Otro proyecto muy agradecido es preparar un **ciclo de películas clásicas** y conseguir las películas para verlas en casa o en clase. Aquí la IA hace dos trabajos distintos:

1. **Proponer la lista.** Le damos los criterios —por ejemplo: cine negro de los años cuarenta, comedias de un director concreto, películas de un país y una época, duración máxima o aptas para alumnado— y el modelo propone títulos con año, director, género y una frase de por qué encajan. Esa lista es un borrador: el modelo puede inventarse una fecha o atribuir una película a quien no es, así que cada título se comprueba antes de buscarlo.
2. **Buscar y descargar.** Para cada película comprobada, el agente busca una copia gratuita y legal en archivos públicos como **Internet Archive** (archive.org) o **Wikimedia Commons**, descarga el fichero, comprueba que está completo y lo archiva ordenado en una carpeta del ciclo, con su ficha: título, año, director, género, fuente de la descarga y, si los hay, subtítulos.

> Ojo: que una película sea antigua no significa que se pueda descargar libremente. Muchas películas del siglo pasado siguen teniendo derechos, y el **dominio público** —cuando los derechos han caducado y cualquiera puede usar la obra— depende del país y de la fecha. Por eso el agente solo descarga cuando la fuente indica claramente que la copia es de dominio público o tiene una licencia libre; si no consta, la película queda en la lista como «pendiente de verificar» y no se descarga. Nada de buscar copias en sitios dudosos: el proyecto se limita a archivos públicos conocidos.

El resultado es una carpeta-ciclo lista para usar: películas ordenadas por fecha o por director, una ficha por película y una lista del ciclo que el modelo puede convertir en programa de mano, con presentación de cada sesión y preguntas para debatir después. Y como en el proyecto de Raspberry Pi Press, antes de descargar se comprueba qué películas ya tenemos en la carpeta para no repetir descargas, y se respeta el espacio en disco: una película ocupa mucho más que una revista.

### En qué capítulos se construye

- Capítulo 5: pedir la lista al modelo con criterios claros y corregirla en conversación.
- Capítulo 7 (Herramientas y agentes) y capítulo 11 (Desarrollo de aplicaciones): búsqueda en los archivos públicos, descarga con comprobación, inventario de lo ya descargado y fichas automáticas.
- Capítulo 13 (Seguridad, privacidad y mantenimiento): verificar derechos y licencias, y limitar la escritura a la carpeta del ciclo.

## 1.10. Microproyecto: el escaneador de tickets · Medio

Un proyecto pequeño para estrenar el agente con algo útil desde la primera semana: fotografiar los tickets de la compra y que acaben convertidos en una tabla —fecha, tienda, productos, precios y total— sin teclear nada.

La pieza central es extraer texto de una imagen, y ahí hay dos caminos que conviene conocer porque enseñan la lección más importante del curso: **no todo necesita un modelo de IA**.

- **OCR clásico** —*optical character recognition*, reconocimiento óptico de caracteres—: un programa como **Tesseract**, creado en HP en los años ochenta, liberado después como código abierto y mantenido hoy por su comunidad —con una etapa de desarrollo en Google—, lee las letras de la imagen y devuelve texto plano. Es rapidísimo, ocupa poco, funciona sin gráfica y no «entiende» nada: si el ticket está torcido o borroso, devuelve lo que ve, errores incluidos.
- **Modelo de visión**: un modelo que además de texto acepta imágenes, como los que veremos en el capítulo 4. No solo lee: interpreta. Sabe que el número grande al final es el total y que «2 x 1,25» es una cantidad por un precio, aunque el ticket sea de otra tienda con otro formato. A cambio pide gráfica, tarda más y puede inventarse un precio con total seguridad.

El microproyecto consiste en montar los dos caminos y compararlos con tickets reales midiendo lo que importa: tiempo por ticket, memoria y disco que ocupa cada procedimiento, dificultad de instalación y, sobre todo, cuántos datos salen bien. Esa comparativa, con números de nuestro equipo, es el diario de uso de este microproyecto.

El agente entra después: vigila una carpeta —o las fotos que le mandemos desde el móvil—, procesa cada ticket nuevo, guarda la fila en la tabla, archiva la foto y avisa si algo no cuadra, por ejemplo si la suma de productos no da el total. Y como los tickets dicen mucho de una casa —qué compramos, dónde y cuándo—, es un ejemplo perfecto de por qué esto se hace en local: esos datos no salen del ordenador.

**En qué capítulos se construye:** capítulo 4 para el modelo de visión, capítulo 7 para el agente que vigila la carpeta y capítulo 11 si lo convertimos en aplicación con su tablita de gastos.

## 1.11. Actividad del capítulo

Elige tres usos que te interesen y completa esta tabla:

| Uso | Datos que necesita | Herramientas que usaría | Riesgo principal | ¿Necesita internet? |
|---|---|---|---|---|
| Ejemplo: tutor de un curso | Apuntes en PDF | Buscador de documentos | Responder fuera del temario | No |
|  |  |  |  |  |
|  |  |  |  |  |
|  |  |  |  |  |

Al terminar el curso deberías poder construir al menos uno de esos tres usos y explicar qué piezas lo componen.

## 1.12. Resumen

- El modelo es solo una pieza del sistema.
- Un asistente añade contexto e interfaz; un agente añade planificación, herramientas y acciones.
- Lo local aporta privacidad, independencia y control, a cambio de límites de hardware y mantenimiento propio.
- Los usos van desde un asistente personal hasta docencia, programación, domótica y aplicaciones.
- La seguridad depende tanto de los permisos que concedamos como de dónde se ejecute el modelo.
- El caso de las publicaciones gratuitas de Raspberry Pi Press muestra el patrón recomendado: un script determinista descarga y archiva; el modelo local resume, etiqueta e indexa.
- · Medio: cuatro proyectos transversales nos acompañarán —la colección de Raspberry Pi Press, el *second brain* al estilo Karpathy, el revisor automático de trabajos de alumnos y el ciclo de cine clásico en dominio público—, más el microproyecto del escaneador de tickets. Comparten piezas —carpetas, extracción de texto, embeddings, rúbricas e instrucciones estables— y se alimentan entre sí.

## Para saber más · Profundiza

- **Andrej Karpathy**: «LLM Knowledge Bases» (abril de 2026) y el documento `llm-wiki.md`, donde describe el patrón de wiki mantenida por un modelo que adaptamos como proyecto transversal. <https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f>
- **Tiago Forte**: *Building a Second Brain* (2022), el método que popularizó el «segundo cerebro» como sistema personal de notas.
- **Vannevar Bush**: «As We May Think» (1945), el artículo clásico que imaginó el *memex*, una máquina personal para guardar y enlazar conocimiento; Karpathy lo cita como antepasado de su wiki.
- **OpenAI**: informe del 23 de diciembre de 2026 sobre la ejecución con EIM-1, recogido por USA Today. <https://www.usatoday.com/story/money/2026/12/24/openai-group-wedding-photos/93373313007/>
- **Cerebro Híbrido**: análisis en español de la boda de agentes. <https://cerebrohibrido.com/noticias/boda-agentes-ia-openai-eim-1-que-paso/>
- **Silicio Sur**: notas sobre el caso EIM-1. <https://siliciosur.com/notas/agentes-openai-boda-virtual-eim-1/>
- **Patrick Lewis y equipo** (Meta AI): «Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks» (2020), el artículo que presentó RAG. <https://arxiv.org/abs/2005.11401>
- **Raspberry Pi Foundation / Raspberry Pi Press**: publicaciones y documentación oficial de Bookshelf, de donde sale nuestro otro proyecto transversal. <https://www.raspberrypi.com/documentation/services/bookshelf.html>
- **Hugging Face** (empresa Hugging Face): la biblioteca pública de modelos abiertos donde cada modelo publica su ficha, su licencia y sus ficheros. <https://huggingface.co>
- **Obsidian** (equipo de Dynalist Inc.): el programa de notas en Markdown que usaremos como ventana del second brain. <https://obsidian.md>
- **Alex Aiken** (Stanford): MOSS, *Measure of Software Similarity* (1994), la herramienta clásica para detectar similitud entre programas; y **Saul Schleimer, Daniel Wilkerson y Alex Aiken**: «Winnowing» (2003), el método de huellas que usa por dentro.
- **Equipo JPlag** (Instituto Tecnológico de Karlsruhe): detector de similitud de código, de código abierto, mantenido por su comunidad.
- **Weixin Liang y equipo** (Stanford): «GPT detectors are biased against non-native English writers» (2023), la evidencia de los falsos positivos que nos obliga a tratar la detección de IA como indicio, no como prueba.
- **Internet Archive** (organización sin ánimo de lucro fundada por Brewster Kahle): archivo público con colecciones de películas clásicas en dominio público. <https://archive.org>
- **Wikimedia Commons** (Fundación Wikimedia y su comunidad): repositorio de ficheros con licencia libre o en dominio público, incluidas películas. <https://commons.wikimedia.org>
- **Home Assistant** (comunidad de código abierto, Nabu Casa): la plataforma de domótica local con la que se integrará el asistente. <https://www.home-assistant.io>

## Lista de comprobación del capítulo

- [ ] Sé explicar con mis palabras la diferencia entre modelo, asistente y agente.
- [ ] He elegido al menos un uso principal para mi caso y sé por qué lo quiero en local.
- [ ] Conozco las ventajas que me importan —privacidad, sin conexión, sin cuotas ni límites diarios— y los inconvenientes que asumo.
- [ ] Sé qué no debo prometer ni esperar de un modelo local de este tamaño.
- [ ] · Medio: he reunido en una carpeta los números de Raspberry Pi Press que ya tengo, para que el agente los inventaríe y no los vuelva a descargar.
- [ ] · Medio: he decidido si seguiré los cuatro proyectos transversales —Raspberry Pi Press, *second brain*, revisor de trabajos y ciclo de cine clásico— y el microproyecto del escaneador de tickets, o solo alguno, y en qué orden.
- [ ] · Medio: si sigo el ciclo de cine, he elegido los criterios de la lista —género, época, directores— y sé que solo se descargan películas en dominio público o con licencia libre verificada.
- [ ] Tengo claro qué datos podrán ver el asistente y el agente, y cuáles no, antes de darles acceso a nada.
- [ ] Sé en qué capítulos se construye cada pieza de lo que quiero montar.
