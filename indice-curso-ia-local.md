# Curso: Asistente/agente con IA local

## Idea del curso

Aprender, montándolo paso a paso, cómo funciona un asistente de inteligencia artificial ejecutado en nuestro propio equipo, y cómo convertirlo después en un agente capaz de usar herramientas y en la base de aplicaciones propias.

El curso empieza **totalmente en local**: sin enviar las conversaciones ni los documentos a servicios externos. La conexión con APIs externas se tratará al final como ampliación opcional.

El **nivel inicial es muy, muy bajo**: no se da por sabido programar, usar la terminal ni conocer las siglas de informática. Cada término nuevo se explica en lenguaje normal la primera vez que aparece y se recoge en el glosario final.

Un solo libro, cuatro itinerarios: el **exprés** —la receta para impacientes del capítulo 0— y, para el resto, las secciones sin marca son el camino **básico** —lo imprescindible, que nunca depende de lo demás—; las marcadas «· Medio» añaden el porqué, las comparativas y los ajustes; y las «· Profundiza» recogen el diario de novedades, los casos límite y los especialistas. En la web se puede filtrar por nivel desde la cabecera; en el PDF basta saltar lo marcado. El itinerario básico es algo más de la mitad del texto actual.

## Capítulos

0. **Antes de empezar, sin miedo** — 100 % — ordenador, archivos, carpetas, terminal y comandos explicados desde cero.
1. **Posibles usos de un asistente/agente con IA local** — 100 % — qué se puede hacer, qué no conviene esperar y cómo se construye por capas.
2. **Hardware necesario y cómo identificar el que tenemos** — 100 % — CPU, RAM, GPU, VRAM, disco y memoria unificada en Linux, Windows y macOS.
3. **Instalación base desde cero** — 100 % — controladores, Ollama u otra alternativa, primer modelo y comprobación de que usa la GPU.
4. **Elegir modelos** — 100 % — tamaño, cuantización, ventana de contexto y modelos para chat, código, visión y embeddings.
5. **Interfaz de chat local** — 100 % — Open WebUI u otra interfaz, instrucciones del sistema, perfiles y gestión de conversaciones.
6. **Trabajar con nuestros documentos (RAG)** — 0 % — indexar PDF, apuntes y webs guardadas para preguntar sobre ellos sin subirlos a internet.
7. **Herramientas y agentes** — 0 % — llamada a funciones, MCP, permisos, límites y seguridad cuando el modelo puede actuar; OpenClaw como plataforma de agente personal en local.
8. **Asistente personal** — 0 % — archivos, notas, tareas, calendario/correo en local cuando sea posible, voz a texto y texto a voz; canales de mensajería con OpenClaw.
9. **Programación asistida en local** — 0 % — integración con VS Code, autocompletado, explicación y revisión de código, agentes de programación.
10. **Domótica con Home Assistant** — 0 % — control por lenguaje natural y asistente de voz local.
11. **Desarrollo de aplicaciones con IA local** — 0 % — API de Ollama, Python/JavaScript, respuestas estructuradas y evaluación.
12. **Servidor doméstico y acceso en red local** — 0 % — Docker, varios dispositivos, usuarios y acceso remoto seguro.
13. **Seguridad, privacidad y mantenimiento** — 0 % — copias de seguridad, actualizaciones, registros, permisos y límites del sistema.
14. **Ampliación híbrida** — 0 % — cuándo merece la pena usar una API externa, enrutado entre modelo local y externo, costes y privacidad.
15. **Proyecto final** — 0 % — diseño, montaje y presentación de un asistente o aplicación completa.

**Apéndice. Glosario** — en crecimiento (capítulos 0–5 recogidos) — todos los términos usados en el curso, explicados en lenguaje normal y con el capítulo donde aparecen por primera vez. Se irá ampliando capítulo a capítulo.

## Proyectos transversales

**Descarga automática de todas las publicaciones gratuitas de Raspberry Pi Press**: comprobar periódicamente el catálogo oficial, descargar el PDF cuando sea gratuito para todo el mundo —revistas, *Hello World*, libros, guías y anuarios—, verificarlo, archivarlo con nombre sistemático, avisar, resumirlo e indexarlo para poder preguntar sobre la colección. Incluye también **todo el archivo histórico gratuito**: primero se hará un inventario completo del catálogo y después se descargará por tandas, con pausa y reanudación, comprobando el espacio en disco y sin repetir lo que ya tengamos. Los títulos de pago, de acceso anticipado o solo para contribuyentes quedarán pendientes hasta que pasen a ser gratuitos. La descarga y el archivo los hará un script determinista programado; el modelo local se encargará de resumir, etiquetar e indexar. Se introduce en el capítulo 1 y se construye por piezas en los capítulos 6, 7, 11, 12 y 13, pudiendo servir como proyecto final.

**«Second brain» al estilo Karpathy**: wiki personal en Markdown mantenida por el modelo local a partir de nuestras fuentes (capas `raw/`/`wiki/`/esquema; ingerir, preguntar y revisar), leída en Obsidian. Se introduce en el capítulo 1 y se construye en los capítulos 5, 6, 7 y 13.

**Revisor automático de trabajos de alumnos**: trabajos descargados a una carpeta, comparación entre sí buscando duplicados y copias, indicios de uso de IA como evidencia revisable —nunca veredicto— y primera valoración según enunciado y rúbrica detallada, con el docente poniendo la nota. Se introduce en el capítulo 1 y se construye en los capítulos 6, 7, 11 y 13.

**Ciclo de cine clásico en dominio público**: el modelo propone la lista del ciclo según criterios —género, época, directores, duración—, se comprueba cada título y el agente busca y descarga solo copias en dominio público o con licencia libre verificada en archivos públicos como Internet Archive o Wikimedia Commons, archivándolas ordenadas con su ficha y sin repetir lo ya descargado. Se introduce en el capítulo 1 y se construye en los capítulos 5, 7, 11 y 13.

**Microproyecto: el escaneador de tickets**: fotografiar tickets de la compra y convertirlos en una tabla —fecha, tienda, productos, precios y total— comparando OCR clásico con un modelo de visión, con el agente vigilando la carpeta de fotos y avisando si la suma no cuadra. Se introduce en el capítulo 1 y se construye en los capítulos 4, 7 y 11.

Los cuatro proyectos y el microproyecto comparten piezas —carpetas, extracción de texto, embeddings, instrucciones estables y permisos limitados— y se enlazan en los capítulos ya escritos.

## Forma de trabajo

Cada capítulo combinará:

- explicación de los conceptos imprescindibles, sin dar nada por sabido;
- montaje práctico paso a paso;
- comprobación de que funciona;
- errores frecuentes;
- una actividad breve;
- notas para adaptarlo a alumnado con equipos distintos;
- términos nuevos añadidos al glosario.

## Formato del PDF final

El PDF final tendrá un formato elegante en **tonos azules**, con portada, índice, cabeceras y pies de página, numeración y cajas destacadas con significado fijo:

- **azul oscuro** para comandos de terminal;
- **azul claro** para código de programas;
- **celeste con borde** para ideas clave;
- **caja de aviso** para precauciones y errores frecuentes.

La plantilla se prepara desde el principio y se prueba con los capítulos ya redactados, para que el documento crezca ya con su aspecto definitivo.

## Estado

Versión del libro: **0.4.92**. Será 0.9 cuando estén redactados todos los capítulos y 1.0 tras la revisión completa.

Completación del libro: **6 de 16 capítulos redactados (38 %)**. Los capítulos 0 a 5 están al 100 % de redacción; quedan prácticas opcionales pendientes en el 4 (visión con `gemma3:4b` y Muse Glimmer 1.5) y en el 5 (instalar Open WebUI y crear los perfiles).

- Capítulo 0: segunda versión redactada, para nivel inicial muy bajo.
- Capítulo 1: octava versión redactada, con el revisor automático de trabajos de alumnos como tercer proyecto transversal (comparación entre trabajos, indicios de IA sin veredicto y primera valoración con rúbrica), con el «second brain» al estilo Karpathy como segundo proyecto transversal (capas raw/wiki/esquema, ingerir-preguntar-revisar, versión local en Obsidian), con la ventaja de no depender de cuotas ni límites diarios de acceso —con el ejemplo de descargar el correo de Gmail a local— y el caso transversal de descarga automática de todas las publicaciones gratuitas de Raspberry Pi Press, incluido todo el archivo histórico gratuito.
- Capítulo 2: cuarta versión redactada, con la ficha real completa del equipo de referencia (Lenovo Legion con Ryzen 7 250, RTX 5060 Laptop de 8 GB de VRAM, 32 GB de RAM y 119 GB libres) y la elección del primer modelo en la clase 7–8B Q4_K_M.
- Capítulo 3: séptima versión redactada, con el desglose real de VRAM por procesos de `nvidia-smi` y el experimento antes/después completo: tras reiniciar con el escritorio limpio, `qwen3:8b` pasó de 84 % a 100 % GPU, la generación de 15,13 a 18,40 tokens/s y la lectura de la pregunta de 1,60 a 96,00 tokens/s. Compara Ollama, llama.cpp y LM Studio, elige Ollama como motor principal del curso y explica su instalación desde cero en Linux, Windows y macOS, la descarga de `qwen3:8b`, la comprobación de GPU —con la salida real del equipo de referencia: 6,0 GB, 84 % GPU y contexto 4096— y la API local.
- Capítulo 4: quinta versión redactada, con la comparación real `qwen3:8b` frente a `qwen3:4b` en el equipo de referencia (escritura casi igual, 22,3 frente a 21,9 tok/s; el 4B gastó las respuestas en borrador interno en inglés y no llegó a responder) y apéndice que explica el script `comparar-modelos.py`. Parámetros, cuantización, ventana de contexto y capacidades (herramientas, razonamiento, visión, embeddings); caja de herramientas propuesta para 8 GB de VRAM y práctica de comparación con `qwen3:4b` y `gemma3:4b`.
- Capítulo 5: redactado, con Open WebUI sobre Docker, cuenta administradora, instrucciones del sistema y perfiles, actualización y copia del volumen; práctica de instalación pendiente en el equipo de referencia.
- Glosario: recoge los capítulos 0 a 5, con duplicados fusionados y un solo capítulo por término —el de su primera explicación—; seguirá creciendo en cada capítulo.
- El curso es un diario de uso: las novedades que aparezcan mientras lo componemos se anotan con fecha en el capítulo correspondiente y, si el equipo lo permite, se prueban y se cuenta el resultado.
- Todos los capítulos cierran con «Para saber más», referencias en el texto dando crédito a las personas y equipos cuyo trabajo usamos, y una lista de comprobación de lo que debe estar decidido, instalado y operativo antes de seguir; se mantendrá en los capítulos futuros.
- Plantilla PDF en azules: en preparación, con prueba sobre los capítulos actuales.
- Resto de capítulos: índice provisional, se irán ajustando según avancemos en el montaje.
