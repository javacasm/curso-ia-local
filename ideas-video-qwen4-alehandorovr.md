# Ideas del vídeo «Qwen4 35B ¡IA LOCAL a 300 tokens por segundo!»

Fuente: AlehandoroVR, YouTube, 8 de diciembre de 2026.
https://www.youtube.com/watch?v=T2g_1S69FOM
Revisado el 21 de diciembre de 2026. Las cifras son las del vídeo, sin verificar de forma independiente.

## Puntos a incorporar y dónde

1. **MoE grande con pocos parámetros activos** (35B totales, 3B activos): un modelo «grande» puede caber y correr rápido en hardware doméstico si solo activa una parte. → Capítulo 4, junto a la nota de diario de Muse Glimmer 1.5; contraste denso frente a MoE.
2. **Reparto VRAM/RAM con motores especializados** (Strata, Basalt para Blackwell/NVFP4, Gufo): más allá de Ollama hay motores que exprimen el reparto CPU/GPU. → Capítulo 3 (alternativas) y capítulo 12 (servidor doméstico).
3. **Cuantización con examen propio**: comparar BF16, FP8, Q8, NVFP4 y Q4_K_XL con 75 tareas y medir aciertos y tiempo; una mala cuantización entra en bucles. → Capítulo 4: ampliar nuestra comparación de modelos con este método y recomendar cuantificaciones probadas (Unsloth).
4. **Prefill frente a generación**: medir también la velocidad de lectura (prefill), clave con agentes y contextos largos. → Capítulos 3 y 4, junto a tokens/s de escritura.
5. **Contexto nativo muy largo** (256K–1M) y visión en el mismo modelo. → Capítulo 4 y capítulo 6 (RAG: cuándo el contexto largo sustituye o complementa a la búsqueda).
6. **Niveles de razonamiento** configurables y su coste en tiempo. → Capítulos 4 y 5 (perfiles).
7. **Pruebas visuales y de programación como examen**: generar escenas 3D, un Tetris jugable, pixel art con lógica; juzgar salidas, no solo benchmarks. → Capítulo 9 (programación asistida) y capítulo 11 (aplicaciones).
8. **El modelo construyendo su propio examen**: sistema de tareas, app y web de resultados hechos por el modelo local; corrección con modelo frontera. → Capítulo 7 (agentes) y capítulo 14 (híbrido: local para trabajar, externo para juzgar).
9. **Coste real de lo local**: electricidad y equipo ya existente frente a suscripciones. → Capítulo 1 (ventajas) y capítulo 14 (costes).
10. **Escepticismo ante benchmarks del fabricante**: «hay que creerlos o no»; medir en casa. → Capítulo 4, refuerza nuestra comparación propia.
11. **Mini-PC con mucha RAM unificada** (128 GB) como alternativa a GPU dedicada para modelos grandes cuantizados. → Capítulo 2 (hardware) y capítulo 12.

## No incorporar

- Patrocinador de licencias y enlaces de afiliado: fuera del curso.
- Cifras de rendimiento sin reproducirlas en nuestro equipo: citarlas como «según el vídeo» hasta probarlas.
