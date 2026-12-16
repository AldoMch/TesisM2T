# Ejecución de Fase 1 a Fase 5 con Codex

Se completó la ejecución real de SmartRecipe y ModelSharePlatform. Se generó un candidato por proyecto con Codex CLI y se conservaron los requisitos íntegros. Ambos candidatos pasaron materialización, validación contextual, transformación enriquecida, comprobación sintáctica, renderizado y evaluación L1/L2/ReqCov.

Generador y juez: `gpt-6.2-sol`, esfuerzo `medium`, autenticación de ChatGPT. No se utilizó Gemini. El generador recibió el catálogo curado con categorías y fuentes, sin el contenido del SRS completo ni el diagrama de referencia. El evaluador recibió el SRS y, para L1, la referencia original.

## Métricas de relaciones y cobertura

| Proyecto | Requisitos representados | ReqCov | Precisión L1 | Recall L1 | F1 L1 |
|---|---:|---:|---:|---:|---:|
| SmartRecipe | 21/21 | 100.00 % | 0.474 | 0.500 | 0.486 |
| ModelSharePlatform | 20/20 | 100.00 % | 0.184 | 0.500 | 0.269 |

## Dimensiones L2

| Dimensión | SmartRecipe | ModelSharePlatform |
|---|---:|---:|
| Completitud | 2/5 | 3/5 |
| Fidelidad al SRS | 3/5 | 3/5 |
| Racionalidad arquitectónica | 3/5 | 3/5 |
| Trazabilidad | 3/5 | 3/5 |
| Legibilidad | 3/5 | 3/5 |

## Comparación con el piloto anterior enriquecido

| Proyecto | ReqCov anterior → nuevo | F1 anterior → nuevo |
|---|---:|---:|
| SmartRecipe | 85.71 % → 100.00 % | 0.000 → 0.486 |
| ModelSharePlatform | 95.00 % → 100.00 % | 0.333 → 0.269 |

La comparación es exploratoria: cambiaron el modelo generador, las instrucciones y el uso de metadatos. Se mantuvo la representación enriquecida y la configuración del juez. No permite atribuir las diferencias únicamente a los metadatos.

## Cómo interpretar los resultados

ReqCov de 100 % significa que el juez encontró representación de la responsabilidad principal de cada requisito curado. No demuestra satisfacción completa de cada condición de aceptación ni corrección de la arquitectura. L2 examina además el SRS completo, de mayor alcance que el catálogo entregado al generador.

SmartRecipe mejoró la correspondencia de relaciones respecto al piloto anterior, aunque mantiene omisiones del SRS: tecnologías exigidas, distinción de capas de control/servicio y algunas responsabilidades no incluidas en el catálogo curado. La fidelidad y la racionalidad también tienen observaciones sobre inferencia, persistencia y políticas de caché.

ModelSharePlatform aumentó la cobertura, pero su precisión de relaciones bajó: el modelo añadió más relaciones que no tienen correspondencia con la referencia. El juez también señala que faltan escenarios de rendimiento, fiabilidad y mantenimiento del SRS, y que varias relaciones de sincronización y recuperación requieren justificación.

Ambos modelos conservan trazabilidad y legibilidad en 3/5. Las notas permiten localizar responsabilidades, pero los IDs curados y sus fuentes no sustituyen una justificación precisa de cada decisión y relación. Se trata de dos candidatos y un mismo modelo configurado para generación y evaluación; las justificaciones deben contrastarse con revisión humana.

## Archivos para revisar

- [Reporte completo](general/EVALUACION_L1_L2.md).
- [Detalle JSON](general/EVALUACION_L1_L2.json).
- [Tabla CSV](general/EVALUACION_L1_L2_BENCHMARK.csv).
- [Índice de proyectos](INDICE.md).

| Proyecto | Candidato original de Fase 1 | Modelo validado | Diagrama SVG |
|---|---|---|---|
| SmartRecipe | [Abrir TXT](../../../experimentos/contexto_jsonl_codex_v1/salidas/JAVA/SmartRecipe/1_respuesta_llm_candidata.txt) | [Abrir JSON](../../../experimentos/contexto_jsonl_codex_v1/salidas/JAVA/SmartRecipe/3_modelo_validado.json) | [Abrir SVG](proyectos/JAVA/SmartRecipe/evidencias_fase5/JAVA_SmartRecipe_2026-11-24_07-08-17_954211.svg) |
| ModelSharePlatform | [Abrir TXT](../../../experimentos/contexto_jsonl_codex_v1/salidas/JAVA/ModelSharePlatform/1_respuesta_llm_candidata.txt) | [Abrir JSON](../../../experimentos/contexto_jsonl_codex_v1/salidas/JAVA/ModelSharePlatform/3_modelo_validado.json) | [Abrir SVG](proyectos/JAVA/ModelSharePlatform/evidencias_fase5/JAVA_ModelSharePlatform_2026-11-24_07-08-17_760978.svg) |

Se recalcularon las métricas L1 desde las alineaciones guardadas, se comprobó la vigencia de L2, se validaron los IDs y las citas de ReqCov y se verificaron los hashes de los SVG, sin consultas adicionales al juez. Los archivos anteriores registrados al iniciar la ejecución permanecieron intactos.
