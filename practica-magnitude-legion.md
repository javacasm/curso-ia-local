# Práctica: probar Magnitude en el Legion y medir frente a Ollama

Receta preparada el 23/12/2026. Equipo: Lenovo Legion, Linux Mint,
RTX 5060 Laptop 8 GB VRAM, 32 GB RAM. Objetivo: comprobar si Magnitude
repartiendo un MoE entre VRAM/RAM/SSD merece sitio junto a Ollama.
Crédito de la pista: Pablo Ochoa (@OchoaLabs, 22/12/2026). Instalación
según la documentación oficial de Magnitude (magnitudedev/magnitude,
Apache 2.0).

## 0. Antes de empezar

- Modo gráfico en `on-demand` (applet NVIDIA Prime) y equipo enchufado,
  perfil Rendimiento: si no, medimos el modo, no el motor.
- Cierra Bambu Studio y pestañas pesadas: la VRAM libre manda.
- Comprueba espacio libre: el modelo MoE de prueba puede ocupar
  20–35 GB en disco. `df -h ~`
- Anota la línea base de Ollama con qwen3:8b (ya la tenemos:
  ~18–22 tok/s de escritura en GPU).

## 1. Instalar solo la CLI (sin app de escritorio)

```bash
curl -fsSL https://magnitude.dev/install.sh | sh
export PATH="$HOME/.magnitude/bin:$PATH"
magnitude --version
```

Ojo de seguridad: es un script de internet ejecutándose en tu equipo.
La fuente es el dominio oficial del proyecto; si prefieres, descarga
antes el .deb de Linux x64 desde magnitude.dev y revísalo. Para la
prueba, la CLI basta; la app de escritorio no hace falta.

## 2. Que perfíle el equipo y recomiende

```bash
magnitude status
magnitude models recommend
```

Guarda la salida: qué detecta (GPU, VRAM, RAM, SSD) y qué modelos
recomienda para este hardware. Eso ya es material de diario.

## 3. Elegir el modelo de la prueba

La gracia es un MoE que NO quepa entero en 8 GB: Qwen4-35B-A3B.
Primero mira las cuantizaciones y tamaños:

```bash
magnitude models show qwen4-35b-a3b
```

Elige una cuantización pequeña (IQ2/IQ3 o la que recomiende para
32 GB de RAM); evita de entrada la NVFP4 de ~21 GB si el disco va
justo. Descarga:

```bash
magnitude models pull <id-del-modelo-elegido>
magnitude models list
```

## 4. Cargar y primera conversación

```bash
magnitude models load <id-del-modelo-elegido>
```

Anota cuánto tarda en cargar y qué reparto VRAM/RAM/SSD anuncia.
Con el servicio en marcha, la API compatible con OpenAI queda en
http://localhost:10100/inference/v1 — se puede probar con curl:

```bash
curl http://localhost:10100/inference/v1/chat/completions \
  -H 'Content-Type: application/json' \
  -d '{"model":"<id>","messages":[{"role":"user","content":"Di hola en una frase"}],"max_tokens":64}'
```

## 5. Medir como medimos en el curso

- Las mismas cuatro preguntas de `comparar-modelos.py`, contexto
  corto (4.096 si se puede fijar), y anotar: tiempo hasta el primer
  token, tokens/s de escritura, memoria ocupada (`nvidia-smi` en
  otra terminal) y si las respuestas completan y en español.
- Comparación honesta: Ollama con qwen3:8b es un modelo denso de 8B
  entero en GPU; Magnitude con Qwen4-35B-A3B es un MoE de 35B
  repartido. No es la misma liga: lo que medimos es si el reparto
  da un modelo «grande» usable en este equipo, y a qué velocidad.
- Si va por debajo de ~10 tok/s o a tirones, la conclusión también
  vale: queda para equipos con más VRAM/RAM, y se anota con fecha.

## 6. Cerrar y limpiar

- Para el servicio de Magnitude y comprueba que Ollama sigue como
  estaba: `ollama ps` y un «Di hola» con qwen3:8b.
- Si no convence, se desinstala y se borra el modelo descargado
  para recuperar el disco; nada del curso depende de Magnitude.

## Qué pasarme para anotarlo en el diario

Salida de `magnitude status` y `models recommend`, modelo y
cuantización elegidos, tiempo de carga, reparto anunciado,
tokens/s medidos y una captura si quieres. Con eso actualizo la
nota del capítulo 3 con el resultado real, salga bien o mal.
