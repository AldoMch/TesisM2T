# Piloto de representación M2T

Estado: `completed`.

Se comparan el mismo JSON, requisitos, SRS y referencia. Se conservan los componentes, conectores y etiquetas; se añaden capas y notas tomadas de los datos existentes.

Juez: `gpt-6.2-sol`; esfuerzo `medium`.

La versión original reutiliza los juicios válidos de la línea base. La variante enriquecida se evalúa con consultas nuevas o con sus propias evidencias vigentes.

| Proyecto | Métrica | Original | Enriquecido | Diferencia |
|---|---|---:|---:|---:|
| SmartRecipe | Precisión L1 | 0.000 | 0.000 | 0.000 |
| SmartRecipe | Recall L1 | 0.000 | 0.000 | 0.000 |
| SmartRecipe | F1 L1 | 0.000 | 0.000 | 0.000 |
| SmartRecipe | Completitud L2 | 2.000 | 2.000 | 0.000 |
| SmartRecipe | Fidelidad al SRS L2 | 2.000 | 2.000 | 0.000 |
| SmartRecipe | Racionalidad L2 | 2.000 | 2.000 | 0.000 |
| SmartRecipe | Trazabilidad L2 | 2.000 | 3.000 | 1.000 |
| SmartRecipe | Legibilidad L2 | 3.000 | 3.000 | 0.000 |
| SmartRecipe | ReqCov % | 52.381 | 85.714 | 33.333 |
| ModelSharePlatform | Precisión L1 | 0.250 | 0.250 | 0.000 |
| ModelSharePlatform | Recall L1 | 0.500 | 0.500 | 0.000 |
| ModelSharePlatform | F1 L1 | 0.333 | 0.333 | 0.000 |
| ModelSharePlatform | Completitud L2 | 2.000 | 2.000 | 0.000 |
| ModelSharePlatform | Fidelidad al SRS L2 | 2.000 | 2.000 | 0.000 |
| ModelSharePlatform | Racionalidad L2 | 2.000 | 2.000 | 0.000 |
| ModelSharePlatform | Trazabilidad L2 | 2.000 | 3.000 | 1.000 |
| ModelSharePlatform | Legibilidad L2 | 3.000 | 3.000 | 0.000 |
| ModelSharePlatform | ReqCov % | 70.000 | 95.000 | 25.000 |

## Reportes y diagramas

- [Versión original](original/resultados/INDICE.md).
- [Versión enriquecida](enriquecido/resultados/INDICE.md).
- [Entradas y hashes](MANIFIESTO.json).

| Proyecto | SVG original | SVG enriquecido |
|---|---|---|
| SmartRecipe | [Abrir SVG](original/resultados/proyectos/JAVA/SmartRecipe/evidencias_fase5/JAVA_SmartRecipe_2026-11-24_05-27-29_842761.svg) | [Abrir SVG](enriquecido/resultados/proyectos/JAVA/SmartRecipe/evidencias_fase5/JAVA_SmartRecipe_2026-11-24_05-27-32_757665.svg) |
| ModelSharePlatform | [Abrir SVG](original/resultados/proyectos/JAVA/ModelSharePlatform/evidencias_fase5/JAVA_ModelSharePlatform_2026-11-24_05-27-29_883990.svg) | [Abrir SVG](enriquecido/resultados/proyectos/JAVA/ModelSharePlatform/evidencias_fase5/JAVA_ModelSharePlatform_2026-11-24_05-27-32_774456.svg) |

Los índices enlazan también a los JSON con las evidencias completas. Las trazas siguen siendo declaraciones del modelo; comprobar su transcripción y los IDs no demuestra satisfacción.

## Interpretación

El piloto tiene dos proyectos y un juicio por versión. El alineamiento L1 se obtiene de nuevo cuando cambia la jerarquía. Las diferencias pueden reflejar la representación y la variación del juez. No se introducen relaciones para imitar la referencia ni se cambian los criterios de evaluación. ReqCov alto no implica fidelidad, legibilidad o equivalencia estructural altas.
