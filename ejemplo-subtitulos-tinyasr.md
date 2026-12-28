# Ejemplo: subtítulos multilingües con TinyASR y traducción local

> [!todo] Probar en el Legion con un vídeo real y anotar tiempos y errores.

Idea: TinyASR pasa la voz a texto sin conexión —unos 34 MB por paquete, 75 idiomas, cifras de su anuncio de diciembre de 2026 sin verificar— y un modelo local de Ollama traduce los subtítulos. Nada sale del equipo.

## Pasos

1. Extraer el audio del vídeo:

```bash
ffmpeg -i video.mp4 -ar 16000 -ac 1 audio.wav
```

2. Transcribir con TinyASR guardando marcas de tiempo y generar `original.srt` (comando según su repositorio, a confirmar en la prueba).
3. Traducir cada bloque del `.srt` con el modelo local, conservando numeración y marcas:

```bash
python3 traducir-srt.py original.srt es.srt --modelo qwen3:8b
```

4. Repetir por idioma destino y comprobar en el reproductor que los subtítulos cuadran con la voz.

## Qué medir en la prueba

- Tiempo de transcripción por minuto de vídeo y errores por idioma.
- Si la traducción conserva marcas y sentido, o se come líneas.
- Resultado:
