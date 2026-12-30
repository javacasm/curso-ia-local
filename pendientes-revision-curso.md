# Pendientes: revisión del curso (segunda pasada)

Curso IA local — revisión del 26 de diciembre de 2026. La primera pasada ya está aplicada en las fuentes (v0.4.55, sin regenerar). Esto es lo que queda; marca al resolver.

## Cifras a verificar contra las salidas originales

- [ ] Capítulo 3: la tabla de VRAM suma 6.352 MiB y no los 6.435 del total. Revisar la salida de `nvidia-smi`.
> [!todo] Capítulo 3: la tabla de VRAM suma 6.352 MiB y no los 6.435 del total. Revisar la salida de `nvidia-smi`.
- [ ] Capítulo 2: el Mac mini M6 de 1.509 € figura como 32 GB en la tabla y como 24/512 en el apéndice. Dejar el correcto.
> [!todo] Capítulo 2: el Mac mini M6 de 1.509 € figura como 32 GB en la tabla y como 24/512 en el apéndice. Dejar el correcto.
- [ ] Capítulo 2: memoria para 24–32B incoherente entre tabla (32–36 GB) y apéndice («27B en 24 GB»).
> [!todo] Capítulo 2: memoria para 24–32B incoherente entre tabla (32–36 GB) y apéndice («27B en 24 GB»).
- [ ] Capítulo 4: pesos del 8B con cuatro cifras (4,8 / 5,2 / 5,6 / 6,0 GB) sin explicar qué incluye cada una; 18,40 frente a 22,3 tok/s sin contextualizar.
> [!todo] Capítulo 4: pesos del 8B con cuatro cifras (4,8 / 5,2 / 5,6 / 6,0 GB) sin explicar qué incluye cada una; 18,40 frente a 22,3 tok/s sin contextualizar.

## Términos sin glosa en el básico (norma: explicar antes de usar)

- [ ] Exprés (cap. 0): RAM, tarjeta gráfica, chip Apple, hardware, motor y wifi antes de explicarse; avisar de la posible contraseña de administrador y dónde abrir la terminal en Windows/macOS.
> [!todo] Exprés (cap. 0): RAM, tarjeta gráfica, chip Apple, hardware, motor y wifi antes de explicarse; avisar de la posible contraseña de administrador y dónde abrir la terminal en Windows/macOS.
- [ ] Cuantización y «Q4» antes de la tabla de tamaños (cap. 0/1): un 8B «ocupa unos 5 GB» presupone compresión.
> [!todo] Cuantización y «Q4» antes de la tabla de tamaños (cap. 0/1): un 8B «ocupa unos 5 GB» presupone compresión.
- [ ] Capítulo 1: inferencia, VS Code, Home Assistant, IMAP, Markdown, wiki, LLM, IoT, MQTT, JSON, instrucciones del sistema.
> [!todo] Capítulo 1: inferencia, VS Code, Home Assistant, IMAP, Markdown, wiki, LLM, IoT, MQTT, JSON, instrucciones del sistema.
- [ ] Capítulo 2: «tokens por segundo» antes de definir token; Docker, VS Code, SSD, NVMe, LPDDR5X.
> [!todo] Capítulo 2: «tokens por segundo» antes de definir token; Docker, VS Code, SSD, NVMe, LPDDR5X.
- [ ] Capítulo 3: API y RAG sin definir; la 3.8 explica localhost pero nunca qué es una API; `127.0.0.1`, puerto y JSON.
> [!todo] Capítulo 3: API y RAG sin definir; la 3.8 explica localhost pero nunca qué es una API; `127.0.0.1`, puerto y JSON.
- [ ] Capítulo 4: *benchmarks*, ablación, mmproj, concordancia Top-1, programa arnés, intervalos de confianza, NVFP4, temperatura del modelo.
> [!todo] Capítulo 4: *benchmarks*, ablación, mmproj, concordancia Top-1, programa arnés, intervalos de confianza, NVFP4, temperatura del modelo.
- [ ] Capítulo 5: `sudo` y grupo `docker`, puerto, imagen de Docker frente a contenedor, `alpine`, `tar czf`.
> [!todo] Capítulo 5: `sudo` y grupo `docker`, puerto, imagen de Docker frente a contenedor, `alpine`, `tar czf`.

## Glosario

- [ ] Fusionar duplicados: Embedding/Embeddings, MoE/MoE (mezcla de expertos), Parámetro/Parámetros (B), Contexto/Ventana de contexto.
> [!todo] Fusionar duplicados: Embedding/Embeddings, MoE/MoE (mezcla de expertos), Parámetro/Parámetros (B), Contexto/Ventana de contexto.
- [ ] Columna «Capítulo»: un solo capítulo por término o redefinir la columna (API «1, 11», Docker «1, 12», Tool calling «7», MCP «7»).
> [!todo] Columna «Capítulo»: un solo capítulo por término o redefinir la columna (API «1, 11», Docker «1, 12», Tool calling «7», MCP «7»).
- [ ] Términos que el glosario estrena sin explicación en el texto: decodificación especulativa, perplejidad, LoRA, modelo denso, multimodal.
> [!todo] Términos que el glosario estrena sin explicación en el texto: decodificación especulativa, perplejidad, LoRA, modelo denso, multimodal.
- [ ] Orden alfabético: una decena de inversiones; faltan clave secreta, puerto, imagen, temperatura, preset, thinking, base.
> [!todo] Orden alfabético: una decena de inversiones; faltan clave secreta, puerto, imagen, temperatura, preset, thinking, base.

## Itinerarios y listas de comprobación

- [ ] El básico presupone secciones Medio (alucinación, razonamiento, herramientas; proyectos 1.6–1.10) en resumen y checklist sin marca.
> [!todo] El básico presupone secciones Medio (alucinación, razonamiento, herramientas; proyectos 1.6–1.10) en resumen y checklist sin marca.
- [ ] Checklists que exigen lo no enseñado: parar el modelo (`ollama stop` no aparece en el cap. 3); saber qué ocupa VRAM se exige en el 2 y se enseña en el 3.
> [!todo] Checklists que exigen lo no enseñado: parar el modelo (`ollama stop` no aparece en el cap. 3); saber qué ocupa VRAM se exige en el 2 y se enseña en el 3.
- [ ] Secciones Medio (3.2, 3.8) exigidas en la checklist del capítulo 3; MoE es Profundiza en el 2 y el 3 lo da por visto.
> [!todo] Secciones Medio (3.2, 3.8) exigidas en la checklist del capítulo 3; MoE es Profundiza en el 2 y el 3 lo da por visto.

## Coherencia y detalle

- [ ] «Nuestros tres proyectos» (cap. 0) frente a cuatro transversales más el microproyecto de tickets (cap. 1), que desaparece del resumen.
> [!todo] «Nuestros tres proyectos» (cap. 0) frente a cuatro transversales más el microproyecto de tickets (cap. 1), que desaparece del resumen.
- [ ] Definiciones circulares de agente/asistente/contexto; servidor «otro ordenador» y luego «tu propio ordenador».
> [!todo] Definiciones circulares de agente/asistente/contexto; servidor «otro ordenador» y luego «tu propio ordenador».
- [ ] Título 1.6 «de una revista» desactualizado; papeles script/agente confusos en el proyecto Raspberry Pi Press.
> [!todo] Título 1.6 «de una revista» desactualizado; papeles script/agente confusos en el proyecto Raspberry Pi Press.
- [ ] Tesseract «mantenido por Google» inexacto; MOSS/JPlag sobreprometidos.
> [!todo] Tesseract «mantenido por Google» inexacto; MOSS/JPlag sobreprometidos.
- [ ] Open WebUI «de código abierto» sin matiz de licencia; actualización y copia con el contenedor en marcha.
> [!todo] Open WebUI «de código abierto» sin matiz de licencia; actualización y copia con el contenedor en marcha.
- [ ] Errata «código de código abierto» (cap. 1); «Ethernet de 2,5 Gb» sin /s; precios $/h y €/h mezclados.
> [!todo] Errata «código de código abierto» (cap. 1); «Ethernet de 2,5 Gb» sin /s; precios $/h y €/h mezclados.

## Términos de glosario pendientes (28/12/2026)

Del glosario visual de Dean W. Perkins (@deanwperkins), «50 AI words everyone uses and nobody explains» (27/12/2026), con crédito por el formato: adoptar la frase de ejemplo de uso («escucharás…») en las entradas del glosario e ir metiendo, cada uno con su capítulo, los términos que aún no tenemos: sicofancia, grounding, destilación, compactación, computer use, sandbox, latencia y horizonte temporal.

- [ ] Conceptos de Roberto Z (@RobertoZqmsk, 28/12/2026): de sus 10, faltan en el glosario fine-tuning y aprendizaje por refuerzo; prompt de sistema consta como instrucción del sistema. Formato ficha por concepto con «Prueba esto».
> [!todo] Añadir fine-tuning y aprendizaje por refuerzo al glosario con su capítulo.
