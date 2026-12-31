# Capítulo 5. Interfaz de chat local: hablar con el modelo como con una persona

## 5.1. De la terminal a una ventana de chat

Hasta ahora hemos hablado con el modelo desde la terminal: escribimos una pregunta, leemos la respuesta y, al cerrar, la conversación se pierde. Para probar modelos sirve; para usar el asistente cada día, no.

Una **interfaz de chat** es la ventana con la que conversamos: guarda el historial, permite elegir modelo con un clic, adjuntar archivos e imágenes, crear perfiles con instrucciones fijas y retomar conversaciones anteriores. Es la capa que ve la persona; debajo sigue estando Ollama ejecutando el modelo, como en el esquema de capas del capítulo 1.

> Idea clave: la interfaz no piensa. Piensa el modelo, lo ejecuta Ollama y la interfaz solo presenta la conversación y guarda su historial. Cambiar de interfaz no cambia la inteligencia; cambia la comodidad.

## 5.2. Alternativas: cuál elegir y por qué · Medio

Como en el capítulo 3 con los motores, hay varias opciones razonables:

- **Open WebUI**: aplicación web de código abierto —con matices de licencia en sus versiones recientes, que conviene leer si se usa más allá de casa—, pensada para modelos locales. Historial, varios usuarios con permisos, perfiles con instrucciones del sistema, documentos adjuntos y conexión con Ollama. En este curso se instala con Docker y se abre en el navegador: es la vía estable, igual en los tres sistemas y lista para compartirla en casa. El propio proyecto ofrece también **Open WebUI Desktop**, aplicación de escritorio que instala y actualiza Open WebUI sin Docker; a finales de 2026 va por la 0.1.4 y se declara en alfa, así que la anotamos como alternativa a vigilar, no como vía principal. Probada el 31 de diciembre de 2026 en el equipo de referencia: no consiguió instalarse y dejó restos que hubo que limpiar a mano; de momento, no la recomendamos. Es la elegida como interfaz principal del curso.
- **La ventana de LM Studio**: cómoda para probar modelos sueltos, pero es una aplicación cerrada y su chat no está pensado como asistente de diario con usuarios e historial serio.
- **Aplicaciones de escritorio tipo Jan o Msty**: sencillas y bonitas para uso personal en un solo equipo; menos adecuadas si luego queremos compartir el asistente en casa o en el aula, que es hacia donde va el curso.
- **Seguir en la terminal**: cero instalación, pero sin historial ni perfiles. Seguirá siendo útil para pruebas rápidas y scripts.

Elegimos Open WebUI porque su código es abierto —con los matices de licencia ya dichos—, funciona en el navegador de cualquier equipo de la red local, guarda las conversaciones en nuestro disco y nos servirá de base para los capítulos de documentos y agentes.

## 5.3. Qué es Docker, en dos frases

**Docker** es un sistema para ejecutar aplicaciones dentro de **contenedores**: paquetes cerrados que llevan la aplicación y todo lo que necesita, sin ensuciar el resto del ordenador. Se arranca, se para y se borra como una unidad, y sus datos se guardan en **volúmenes**, carpetas especiales que sobreviven aunque el contenedor se recree.

En el equipo de referencia Docker ya está instalado. Si partes de cero, instálalo desde la documentación oficial de Docker para tu sistema operativo —Docker Engine en Linux, Docker Desktop en Windows y macOS— y comprueba que responde:

```bash
docker --version
docker ps
```

Si el segundo comando da error de permisos en Linux, tu usuario aún no está en el grupo `docker` —en Linux, los grupos reparten permisos: pertenecer al grupo `docker` es lo que autoriza a usar Docker sin ser administrador—; la guía oficial de instalación explica cómo añadirse. No uses `sudo` —la palabra que se pone delante de un comando para ejecutarlo como administrador, pidiendo tu contraseña— delante de cada comando como arreglo permanente.

## 5.4. Instalar Open WebUI

Antes de empezar, comprueba que Ollama responde, como en el capítulo 3:

```bash
curl http://localhost:11434/api/tags
```

Debe devolver la lista de modelos descargados. Después generamos una **clave secreta**: una cadena larga y aleatoria con la que Open WebUI firma las sesiones de usuario. Debe ser la misma cada vez que recreemos el contenedor, o todos los usuarios tendrán que volver a entrar.

```bash
openssl rand -hex 32
```

Guarda el resultado en tu gestor de contraseñas. Ahora arrancamos el contenedor, sustituyendo `TU-CLAVE` por la tuya:

```bash
docker run -d -p 3000:8080 \
  --add-host=host.docker.internal:host-gateway \
  -v open-webui:/app/backend/data \
  -e WEBUI_SECRET_KEY="TU-CLAVE" \
  --name open-webui --restart always \
  ghcr.io/open-webui/open-webui:main
```

Qué hace cada pieza:

- `-d`: se ejecuta en segundo plano.
- `-p 3000:8080`: el **puerto** 3000 de nuestro ordenador —la «puerta» numerada por la que escucha un programa, como el 11434 de Ollama— lleva al puerto 8080 del contenedor. Por eso abriremos `http://localhost:3000`.
- `--add-host=...`: permite que el contenedor encuentre a Ollama, que vive fuera, en el ordenador anfitrión.
- `-v open-webui:/app/backend/data`: los datos —usuarios, conversaciones, ajustes— quedan en el volumen `open-webui`, a salvo de recreaciones.
- `--restart always`: si el equipo se reinicia, la interfaz vuelve sola.

La primera vez, Docker descargará la **imagen**; tardará unos minutos según la conexión. Imagen y contenedor no son lo mismo: la imagen es la plantilla guardada en disco —la aplicación empaquetada— y el contenedor es esa plantilla puesta en marcha. De una imagen pueden salir varios contenedores, y borrar el contenedor no borra ni la imagen ni el volumen con los datos.

> Ojo: en Linux hay un tropiezo frecuente. Ollama escucha solo en `127.0.0.1`, la dirección interna del propio equipo, y el contenedor no puede llegar hasta ahí: Open WebUI se abre pero la lista de modelos sale vacía. El arreglo es decirle a Ollama que escuche también en las demás interfaces, con `OLLAMA_HOST=0.0.0.0` en su servicio, y reiniciarlo. Pero la API de Ollama no pide contraseña: al abrirla, cualquiera en tu red local podría usarla. En casa, con red de confianza, es aceptable; nunca la expongas a internet ni abras ese puerto en el router. Lo trataremos en serio en el capítulo 13, el de seguridad.

## 5.5. Primer arranque: la cuenta administradora

Abre en el navegador:

```text
http://localhost:3000
```

La primera cuenta que se crea se convierte en **administradora**: puede crear usuarios, conectar modelos y cambiar ajustes. Créala con tu nombre y una contraseña seria, aunque sea «solo en casa»: esa cuenta manda sobre todas las conversaciones guardadas.

Después, en el selector de modelos de una conversación nueva, debería aparecer `qwen3:8b`. Si no aparece, revisa el aviso anterior sobre `OLLAMA_HOST` y, en el panel de administración, los ajustes de conexiones: Open WebUI busca Ollama en `host.docker.internal:11434` por defecto.

Haz la primera prueba con la pregunta que ya conoces y comprueba en otra terminal que el modelo entra en GPU:

```bash
ollama ps
```

## 5.6. Instrucciones del sistema: darle un papel al asistente

La **instrucción del sistema** —en inglés, *system prompt*— es un texto fijo que el modelo lee antes de cada conversación y que define su papel: quién es, en qué idioma responde, qué tono usa y qué no debe hacer. Es la diferencia entre un modelo genérico y *nuestro* asistente.

Ejemplo para el asistente general del curso:

```text
Eres un asistente personal que responde en español, de forma clara y breve.
Si no sabes algo, dilo en vez de inventarlo.
Cuando expliques un término técnico, defínelo en lenguaje normal la primera vez.
```

En Open WebUI, las instrucciones se guardan en **perfiles de modelo** —también llamados *presets*, ajustes guardados, o modelos personalizados—: un perfil combina un modelo base —el modelo tal cual, sin nuestro papel añadido—, su instrucción del sistema y ajustes como la temperatura —cuánto se arriesga el modelo al elegir la siguiente palabra: baja, respuestas previsibles; alta, más variedad—. Así podemos tener «Asistente general», «Corrector de textos» o «Ayudante de programación» sin reescribir nada cada vez, todos sobre el mismo `qwen3:8b`.

> Idea clave: gran parte de «programar» un asistente es escribir bien sus instrucciones del sistema. Antes de buscar un modelo más grande, prueba a mejorar el papel que le das al que ya tienes.

Recuerda lo aprendido en el capítulo 4: con Qwen3, si las respuestas tardan por el «pensamiento» interno, la instrucción de responder directamente ayuda, y en perfiles donde no necesitemos razonamiento largo podemos pedir brevedad expresa.

## 5.7. Gestionar conversaciones

El historial es memoria de trabajo, no un cajón sin fondo. Buenos hábitos desde el principio:

- **Una conversación por tema.** El modelo tiene presente todo lo hablado en la conversación; mezclar temas gasta contexto y confunde respuestas.
- **Titula o renombra** las conversaciones importantes; dentro de un mes, «Chat 12» no dice nada.
- **Borra** las pruebas y lo que contenga datos que no quieras conservar. Recuerda: el historial vive en el volumen de Docker, en tu disco, y forma parte de tus copias de seguridad.
- **Exporta** lo valioso a tus notas —por ejemplo, a la wiki del *second brain* del capítulo 1— en vez de dejarlo solo en el chat.

## 5.8. Los proyectos transversales en la interfaz · Medio

Este capítulo es donde los proyectos empiezan a tocarse con la persona:

- **Ciclo de cine clásico**: aquí se pide y se corrige la lista en conversación, ajustando criterios —género, época, director— hasta dejarla a nuestro gusto, antes de que ningún agente descargue nada.
- **Second brain**: la interfaz es la ventana para preguntar a la wiki y guardar buenas respuestas como páginas nuevas.
- **Raspberry Pi Press y revisor de trabajos**: de momento solo miramos; sus piezas automáticas llegarán con los agentes. La interfaz servirá para preguntar sobre la colección y revisar informes.

## 5.9. Actualizar y respaldar · Medio

Actualizar Open WebUI es descargar la imagen nueva y recrear el contenedor con el mismo volumen y la misma clave secreta; los datos no se pierden. Los pasos, en orden:

1. Respalda el volumen (abajo), con el contenedor parado para que la copia no pille ficheros a medio escribir: `docker stop open-webui`.
2. Descarga la imagen nueva: `docker pull ghcr.io/open-webui/open-webui:main`.
3. Borra el contenedor viejo —no el volumen—: `docker rm open-webui`.
4. Vuelve a arrancar con el mismo comando de 5.4, con la misma clave secreta y el mismo volumen. Los datos reaparecen tal cual.

La copia del volumen se hace con un contenedor auxiliar diminuto:

```bash
docker run --rm -v open-webui:/data -v "$(pwd)":/backup alpine \
  tar czf /backup/open-webui-copia.tar.gz /data
```

Qué hace: `alpine` es una imagen mínima de Linux, de pocos megabytes, que solo usamos como caja de herramientas desechable (`--rm` la borra al terminar); dentro, `tar czf` empaqueta la carpeta `/data` —nuestro volumen, montado ahí— en un único fichero comprimido, `open-webui-copia.tar.gz`, en la carpeta actual. Es un archivo con todas tus conversaciones y usuarios: guárdalo con tus demás respaldos. La regla de siempre: lo que no está respaldado, no existe.

## 5.10. Errores frecuentes

- **La página no abre.** Comprueba que el contenedor vive con `docker ps` y mira sus mensajes con `docker logs open-webui`.
- **Se abre pero no hay modelos.** Casi siempre es el tropiezo de Linux del apartado 5.4: Ollama escuchando solo en `127.0.0.1`. Revisa también la conexión en el panel de administración.
- **Responde muy despacio.** No es la interfaz: es el modelo en CPU. Vuelve al capítulo 3 y comprueba el modo gráfico y `ollama ps`.
- **Al recrear el contenedor, todos fuera.** Cambiaste la clave secreta. Vuelve a la original o asume que cada usuario entra de nuevo.
- **«El prompt es más largo que el contexto disponible».** Nos pasó el 31 de diciembre de 2026 con una petición cortísima desde el móvil: el problema no era la pregunta, era la ventana de contexto con la que arrancaba el modelo. Tres sospechosos: un `num_ctx` —el tamaño de contexto que la interfaz pide al modelo— demasiado bajo en los parámetros del modelo en Open WebUI (Ajustes → Administración → Modelos → parámetros avanzados; 8192 es un buen valor para un modelo de 4B–8B en 8 GB de VRAM), un prompt de sistema muy largo que ocupa ventana en cada mensaje, o un historial de conversación ya crecido. La prueba rápida: chat nuevo; si ahí responde, era el historial. Y la ficha de fábrica del modelo se mira con `ollama show`, como vimos en el capítulo 3.
- **Puerto ocupado.** Si el 3000 ya lo usa otro programa, publica otro, por ejemplo `-p 3001:8080`, y abre ese.

## 5.11. Actividad del capítulo

1. Instala Open WebUI y crea tu cuenta administradora.
2. Comprueba que `qwen3:8b` aparece y responde, y que `ollama ps` lo muestra en GPU.
3. Crea dos perfiles: «Asistente general», con la instrucción del ejemplo adaptada a ti, y otro a tu elección —corrector, programador, preparador de clases—.
4. Pide en conversación la lista de un ciclo de cine con tus criterios y corrígela dos veces. Guarda la lista final fuera del chat.
5. Haz una copia de seguridad del volumen y anota dónde quedó.

## 5.12. Resumen

- La interfaz presenta y guarda; el modelo piensa y Ollama ejecuta.
- Open WebUI, abierto y en el navegador, es la interfaz principal del curso; se instala con Docker y un volumen para los datos.
- En Linux, si no aparecen modelos, revisa en qué dirección escucha Ollama, sin exponer su API fuera de la red de confianza.
- La instrucción del sistema y los perfiles convierten un modelo genérico en nuestro asistente.
- Historial con orden: una conversación por tema, títulos claros y copia de seguridad del volumen. Los chats se pueden fijar en la barra lateral y etiquetar, y los mensajes concretos marcarse como favoritos con el corazón en la vista general del chat, para volver a una respuesta sin buscar en todo el historial.


> [!note] Diario · 30 de diciembre de 2026: instalado en el Legion
> Open WebUI v0.14.3 quedó instalado con Docker en el equipo de referencia y la cuenta administradora creada, en `http://localhost:3000`, tal como cuenta este capítulo. Quedan por anotar los dos perfiles, la comprobación de GPU y la copia del volumen.

## Para saber más · Profundiza

- **Equipo de Open WebUI**: documentación oficial, instalación con Docker y ajustes de conexión con Ollama. https://docs.openwebui.com
- **Equipo de Open WebUI**: Open WebUI Desktop, aplicación de escritorio en alfa que instala Open WebUI sin Docker. https://github.com/open-webui/desktop
- **Docker, Inc. y comunidad Docker**: documentación oficial de Docker Engine y Docker Desktop, contenedores y volúmenes. https://docs.docker.com
- **Equipo de Ollama**: preguntas frecuentes sobre en qué dirección escucha el servicio y la variable `OLLAMA_HOST`. https://github.com/ollama/ollama/blob/main/docs/faq.md

## Lista de comprobación del capítulo

Marca cada punto solo cuando puedas demostrarlo:

- [ ] Docker responde y el contenedor `open-webui` aparece en `docker ps`.
- [ ] La interfaz abre en `http://localhost:3000` y entras con tu cuenta administradora.
- [ ] `qwen3:8b` aparece en el selector, responde y `ollama ps` lo muestra en GPU.
- [ ] La clave secreta está guardada en tu gestor de contraseñas.
- [ ] Tienes al menos dos perfiles con instrucciones del sistema escritas por ti.
- [ ] Sabes dónde viven las conversaciones y tienes una copia de seguridad del volumen.
- [ ] La API de Ollama no está expuesta fuera de tu red de confianza.
