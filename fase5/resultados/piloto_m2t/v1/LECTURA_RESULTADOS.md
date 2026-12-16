# Lectura del piloto de representación M2T

El piloto se completó para SmartRecipe y ModelSharePlatform. Las dos versiones de cada proyecto pasaron conservación de requisitos, gramática local, fidelidad de proyección y compilación/renderizado con PlantUML. Las evaluaciones anteriores se conservaron y los juicios de la versión original se reutilizaron desde sus evidencias válidas.

## Resultados principales

| Proyecto | ReqCov original | ReqCov enriquecido | Cambio | Trazabilidad L2 | F1 original → enriquecido |
|---|---:|---:|---:|---:|---:|
| SmartRecipe | 11/21: 52,38 % | 18/21: 85,71 % | +33,33 puntos porcentuales | 2/5 → 3/5 | 0,000 → 0,000 |
| ModelSharePlatform | 14/20: 70,00 % | 19/20: 95,00 % | +25,00 puntos porcentuales | 2/5 → 3/5 | 0,333 → 0,333 |

En ambos proyectos, completitud, fidelidad al SRS y racionalidad arquitectónica permanecieron en 2/5. La legibilidad permaneció en 3/5. Ningún requisito que antes se consideraba cubierto pasó a no cubierto. La [comparación completa](COMPARACION.md) incluye precisión, recall y las cinco dimensiones de L2.

## Qué cambió y qué se conservó

Se mostraron las capas, las responsabilidades y las trazas ya declaradas en los JSON. Cada traza incluye el ID del requisito curado y sus referencias `source.ids` al SRS. El formato enriquecido conserva los mismos nombres, alias, conectores y etiquetas. SmartRecipe mantiene 11 componentes y 17 conectores; ModelSharePlatform mantiene 14 componentes y 25 conectores. Las relaciones paralelas con los mismos extremos pueden contarse una sola vez en L1, según su protocolo.

Los JSON de ambos brazos son idénticos byte por byte a los modelos originales. También se conservaron los textos de requisitos, SRS y referencia. Las entradas y sus hashes están en el [manifiesto](MANIFIESTO.json). El manifiesto acredita la instantánea y la transformación de este piloto; no reconstruye la procedencia de la generación inicial del candidato.

La línea base conserva los juicios existentes. La variante enriquecida se evaluó con GPT-6.2-Sol y esfuerzo medio, manteniendo los prompts y validadores de R2ABench. Después se verificó que reabrir el piloto reutiliza las evidencias y conserva las puntuaciones sin abrir Codex ni consultar la red.

## Ejemplos revisados

- **SmartRecipe-R001-B, administración por lotes de cuentas:** pasó de no cubierto a cubierto. La responsabilidad ya figuraba en el JSON del servicio de autenticación. La nota la hace visible y el juez cita esa descripción, la comprobación de permisos del gateway y su conexión al servicio.
- **SmartRecipe-R004-B, restricciones entre ingredientes:** pasó de no cubierto a cubierto. Las nuevas notas explicitan las reglas de compatibilidad y la persistencia de reglas nutricionales; no se añadió un servicio nuevo.
- **ModelSharePlatform-R009-B, interfaz en chino e inglés:** pasó de no cubierto a cubierto. La responsabilidad del cliente web ya decía «multilingüe (Chino/Inglés)» y ahora aparece en la nota del componente.

Estos casos apoyan la interpretación de que parte de la cobertura ausente procedía de información omitida al representar el modelo. ReqCov evalúa la representación de la responsabilidad principal: no acredita implementación, cumplimiento de cada condición de aceptación ni satisfacción en ejecución.

## Problemas que siguen presentes

En SmartRecipe siguen sin cobertura la visualización de ubicaciones en un mapa, la recuperación tras fallos y el despliegue del backend en sistemas operativos comunes. En ModelSharePlatform sigue sin cobertura la eliminación de contenido ilegal por administradores autenticados.

Los juicios de L2 también señalan relaciones sin trazas propias, decisiones tecnológicas o de protocolos sin respaldo y asociaciones demasiado amplias entre fuentes y componentes. Algunos IDs citados existen, pero no justifican la responsabilidad o decisión que se les atribuye. Mostrar una asociación no corrige una asociación incorrecta.

Las notas extensas mejoran la posibilidad de auditar el modelo, pero ocupan espacio y repiten referencias; el juez mantuvo la legibilidad en 3/5. La [comparación](COMPARACION.md#reportes-y-diagramas) incluye enlaces directos a los cuatro SVG. Los reportes [original](original/resultados/INDICE.md) y [enriquecido](enriquecido/resultados/INDICE.md) contienen las evidencias completas.

## Alcance de la conclusión

En estos dos casos, recuperar información del JSON mejoró ReqCov y trazabilidad observada, sin mejorar las métricas de relaciones ni las otras puntuaciones L2. No se regeneraron los candidatos ni se corrigió su arquitectura. El piloto tiene una evaluación por versión y proyecto, por lo que incluye variabilidad del juez y no demuestra una mejora general del generador.

Para ampliar el formato enriquecido al conjunto sería necesario garantizar capas y responsabilidades explícitas en los demás modelos. El formato actual exige esos campos y rechaza su ausencia en lugar de inventarlos.
