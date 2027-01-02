# Pendientes: pruebas y ejecuciones en el Legion

Curso IA local — lista del 26 de diciembre de 2026. Marca cada casilla al resolverla y anota el resultado: se lo pasas a Muse y lo apunta en el diario del capítulo que toque.

## En el Legion

- [ ] Comparativa OCR del escaneador de tickets: correr Tesseract frente a qwen2.5vl:7b (`workspace/comparativa-ocr/`) y pasar tiempos y aciertos.
> [!todo] Comparativa OCR del escaneador de tickets: correr Tesseract frente a qwen2.5vl:7b (`workspace/comparativa-ocr/`) y pasar tiempos y aciertos.
  - Resultado:
- [ ] Probar Nemotron-3.5-Bolt-E4B con las cuatro preguntas de qwen3:8b.
> [!todo] Probar Nemotron-3.5-Bolt-E4B con las cuatro preguntas de qwen3:8b.
  - Resultado:
- [ ] Probar Magnitude con la receta `practica-magnitude-legion.md` del repo y pasar las salidas.
> [!todo] Probar Magnitude con la receta `practica-magnitude-legion.md` del repo y pasar las salidas.
  - Resultado:
- [ ] Instalar Open WebUI (capítulo 5): cuenta administradora, dos perfiles, comprobar GPU y copia del volumen, captura.
> [!todo] Instalar Open WebUI (capítulo 5): cuenta administradora, dos perfiles, comprobar GPU y copia del volumen, captura.
  - Resultado:
- [ ] Probar `gemma3:4b` con una imagen.
> [!todo] Probar `gemma3:4b` con una imagen.
  - Resultado:
- [ ] Ejecutar `inventariar-raspberry-pi.py` sobre la carpeta de revistas y pasar el informe.
> [!todo] Ejecutar `inventariar-raspberry-pi.py` sobre la carpeta de revistas y pasar el informe.
  - Resultado:
- [ ] Captura de terminal de Mint para la Figura 0.1 (`images/terminal-mint.png`, subir al repo).
> [!todo] Captura de terminal de Mint para la Figura 0.1 (`images/terminal-mint.png`, subir al repo).
- [ ] Opcional: repetir la comparativa de modelos en GPU con modo `on-demand`.
> [!todo] Opcional: repetir la comparativa de modelos en GPU con modo `on-demand`.
  - Resultado:
- [ ] Opcional: probar Muse Glimmer 1.5 en reparto CPU/GPU y su IQ2_XXS de 7,96 GB.
> [!todo] Opcional: probar Muse Glimmer 1.5 en reparto CPU/GPU y su IQ2_XXS de 7,96 GB.
  - Resultado:

## En otros equipos

- [ ] Captura de Windows para el capítulo 3.
> [!todo] Captura de Windows para el capítulo 3.
- [ ] Instalar la PWA del curso en el Redmi y en el iPad: ¿deja instalar? ¿icono provisional válido?
> [!todo] Instalar la PWA del curso en el Redmi y en el iPad: ¿deja instalar? ¿icono provisional válido?
  - Resultado:
- [ ] Subir al repo `portada-casa-chip.webp` a `images/` e `icon-192.png` e `icon-512.png` a `docs/`.
> [!todo] Subir al repo `portada-casa-chip.webp` a `images/` e `icon-192.png` e `icon-512.png` a `docs/`.
- [ ] Revisar visualmente selector de niveles y pastillas en iPad y Legion.
> [!todo] Revisar visualmente selector de niveles y pastillas en iPad y Legion.
- [ ] Confirmar que el vídeo de Nate Gentile del capítulo 0 es el esperado.
> [!todo] Confirmar que el vídeo de Nate Gentile del capítulo 0 es el esperado.
- [ ] Configurar el pull automático en Obsidian Git.
> [!todo] Configurar el pull automático en Obsidian Git.

## TinyASR: voz a texto diminuta en local (28/12/2026)

- [] Probar TinyASR en el Legion con audio en español antes de recomendarlo. Anunciado por Álvaro (@alvarombt) el 27/12/2026: reconocimiento de voz abierto, sin conexión, unos 34 MB por paquete, 75 idiomas, en móvil, Mac y navegador; según las pruebas citadas supera la media de Whisper Large v3 pesando casi cien veces menos. Cifras del anuncio, sin verificar. Candidato a nota de diario del capítulo 4 y a la voz del capítulo 8.
  Resultado:

- [ ] Probar Basalt v0.7.0 con Qwen4-35B-A3B NVFP4 en el Legion (RTX 5060 8 GB, 32 GB RAM): post de lemon (@lemonDefi1, 29/12/2026) cita 70 tokens/s sostenidos y picos de 93 frente a 11,45 de llama.cpp, sin verificar y con comparación no equivalente.
> [!todo] Probar Basalt v0.7.0 con Qwen4-35B-A3B NVFP4 en el Legion y anotar tokens/s reales.

- [ ] Probar llmfit en el Legion: qué detecta de la RTX 5060 y los 32 GB, y si su lista de modelos que encajan coincide con lo medido en el curso.
> [!todo] Probar llmfit en el Legion y anotar qué recomienda para nuestro hardware.

- [ ] Basalt-Ada con Muse Glimmer 1.5 30B en 8 GB (post de Magnus, @MagNornsX, 2/1/2027): 21 tok/s programando y hasta 118 con decodificación especulativa en RTX 4060 de portátil, según sus pruebas; solo Linux/WSL2, paquete precompilado para RTX 40 y serie 50 experimental. Resultado:
> [!todo] Probar Basalt-Ada en el Legion si la serie 50 deja de ser experimental: velocidad real y aciertos frente a qwen3:8b y al Glimmer Compact de Magnitude.
