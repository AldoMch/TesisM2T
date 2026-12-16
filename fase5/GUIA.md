# Verificación posterior a M2T

Fase 5 inspecciona archivos existentes sin reparar candidatos ni regenerar diagramas. La revisión local predeterminada no consulta modelos; las opciones `--juez-l1` y `--juez-l2` habilitan esas consultas. No cambia F1–F4. Solo usa biblioteca estándar. El código anterior comprobaba cantidades: una arista invertida podía pasar. La revisión nueva compara la proyección completa y separa las dimensiones de evidencia.

## Inspección y contrato real

Se revisaron F1–F5, README, dependencias, pruebas, SmartRecipe (JSON, PUML, requisitos y referencia) y la implementación local del benchmark. **No existe JSON Schema en este pipeline**: F3 aplica reglas Python. No se añade uno ni se endurece silenciosamente F3.

F1 prepara cada registro JSONL `req_id`/`requirement` como `ID: Texto`; no transmite categoría ni `source`. Importar su función inicializa Gemini, por lo que F5 implementa la misma selección de campos sin importar el cliente. Exige registros bien formados y compara sin normalizar IDs ni textos, contra `requirements[].id/description`. La preservación puede fallar aunque F3 haya aceptado y los conteos coincidan.

En el contrato actual documentado, **R_A son los IDs únicos del candidato**; no es un subconjunto filtrado por relevancia arquitectónica. La cobertura declarada usa la intersección de R_A con las referencias `tracesTo`, informa numerador/denominador y no acredita satisfacción. Con denominador cero devuelve `null`; F3 rechaza esos candidatos.

La proyección verificable de F4 es:

- Componentes ordenados por ID. De cada ID se conservan los caracteres para los que `str.isalnum()` es verdadero (incluye Unicode). Las colisiones se resuelven, en ese orden, con `_1`, `_2`, etc., comprobando alias ya usados. Un ID sin caracteres alfanuméricos no tiene proyección válida. Una colisión resuelta conforme al contrato se informa y no constituye un fallo por sí misma.
- Una declaración `component "nombre" as alias` por componente.
- Una flecha sólida dirigida `origen --> destino : etiqueta` por conector. Etiqueta: primer texto no vacío entre `type`, `protocol`, `name`, `description`; en su defecto `relates_to`. La prioridad no concatena campos.
- Nombres/etiquetas: se duplica cada barra invertida, se escapan comillas con barra y se reemplaza cada CR/LF por un espacio. No se recortan los valores ni se usa `unicode_escape`.
- Conectores ordenados por origen, destino y etiqueta. La fidelidad ignora el orden físico y compara multiconjuntos: conserva duplicados del modelo y relaciones paralelas con etiquetas distintas. Duplicados adicionales se reportan como inesperados.
- `requirements`, `tracesTo`, `layer`, `responsibility` y campos de conector no seleccionados quedan fuera de esta proyección visual. Las capas no pueden evaluarse como conservadas visualmente.

El parser observado es independiente del emisor. No llama al generador como oráculo. Solo reconoce el subconjunto anterior y conserva los textos escapados para compararlos, sin decodificación genérica. Una línea `rectangle` podría ser PlantUML válido y aun así incumplir este contrato. El parser restringido **no se aplica al Ground Truth**.

## Organización

- `verificacion_m2t.py`: parser, proyección esperada independiente, diferencias con multiplicidades y conservación de requisitos.
- `motor_plantuml.py`: procesos, capacidades, clasificación conservadora de errores y evidencias de cada intento.
- `benchmark_adapter.py`: alineación L1, métricas jerárquicas y evaluación L2 con ReqCov mediante las funciones locales de R2ABench.
- `juez_codex.py`: transporte opcional de las consultas del juez a Codex CLI con autenticación de ChatGPT.
- `reporte_validacion.py`: lectura y hashes, elegibilidad, orquestación y reportes Markdown/JSON. Conserva funciones públicas usadas por las pruebas previas y el resumen operativo de compatibilidad. Ese resumen no constituye una conclusión global de corrección.
- `tests/test_verificacion_m2t.py`: alteraciones con conteos iguales, colisiones, escapes, multiplicidades, motor con dobles, requisitos, estados, códigos de salida y adaptador offline.

## Motor

Se detecta `plantuml` en PATH o `java -jar` con `PLANTUML_JAR`/`--plantuml-jar` (se conserva la prioridad histórica del ejecutable en PATH). Se registran las invocaciones `-version` y `-help`. Solo se usa `-checkonly` si la ayuda de esa instalación lo anuncia. Render SVG usa `-charset UTF-8 -tsvg`, opciones también empleadas por el L0 local de R2ABench.

Cada comprobación registra argumentos, versión, retorno, stdout/stderr, timeout y duración. Sintaxis y render son resultados independientes; un fallo de entorno no acredita sintaxis inválida. Las causas incluyen sintaxis explícita en diagnóstico, dependencia ausente, permisos, entorno, timeout y causa indeterminada. Un código cero requiere además ausencia de diagnósticos de error reconocidos y un SVG nuevo que no sea una imagen de error.

Cada render se hace sobre el contenido inspeccionado en un temporal nuevo. La evidencia válida se copia a `proyectos/<lenguaje>/<proyecto>/evidencias_fase5/<lenguaje>_<proyecto>_<fecha_hora>.svg` dentro de la carpeta de resultados. La fecha y hora corresponden a America/Lima y usan el formato `AAAA-MM-DD_HH-MM-SS_microsegundos`. No se escribe junto al PUML original ni dentro del benchmark. Los archivos que no pasan gramática local o pertenecen a rechazos previos no se envían al motor; conservan `not_run`. `--sin-render` produce `not_run`, y motor ausente produce `unavailable`, nunca `passed`.

Integración real ejecutada con PlantUML 1.2020.02: 16 salidas elegibles pasaron comprobación sintáctica y renderizado. También se mantienen pruebas con dobles. El motor se ejecuta sin DISPLAY para funcionar sin servidor gráfico. La ayuda y versión se clasifican por retorno del proceso, sin confundir las descripciones de opciones con diagnósticos del diagrama. La prueba real solo se omite cuando el motor no está instalado.

## R2ABench: interfaz y límites confirmados localmente

Cada evaluación usa `salidas_evaluacion/<lenguaje>/<proyecto>/4_codigo_final.puml` como predicción. L1 recibe también `AD/ad.puml` y `checked_srs.md`. L2 recibe el PlantUML y el SRS. ReqCov utiliza además `req_final.jsonl` como lista de requisitos a evaluar. Se incluyen las salidas aceptadas por F3 y fieles al JSON. La conservación textual de requisitos se reporta por separado, lo que permite identificar casos como `Python/asp`.

**L1.** El adaptador obtiene el alineamiento mediante el mismo resolvedor v2 que usa `evaluate_l1` y llama a `evaluate_hierarchy`. La variante `l1-hierarchy-offline-v1` incluye relaciones dirigidas explícitas con contenedores. Los grupos de entidades alineadas dan anclas a los ancestros para comparar aristas en la dirección original. El JSON incluye la versión, los conteos, la auditoría de aristas y la procedencia de la alineación. Precisión, recall y F1 de relaciones están en escala de 0 a 1.

Un piloto L1 con una alineación existente se puede ejecutar sin proveedor:

```bash
python3 -m fase5 --sin-render --proyecto JAVA/SmartRecipe \
  --l1-cache-root /ruta/caches --reporte fase5/resultados/benchmark/general/SmartRecipe_L1.md
```

La convención de entrada es `/ruta/caches/<lenguaje>/<proyecto>/alignment.json`. R2ABench valida el fingerprint de la alineación con el prompt, SRS y entidades. Fase 5 registra además los hashes de los archivos de entrada. Las alineaciones generadas por Fase 5 quedan dentro de `proyectos/<lenguaje>/<proyecto>/evidencias_benchmark/` y se reutilizan al repetir el comando con el mismo modelo, proveedor y contenido.

**L2.** El adaptador llama a `evaluate_l2` para obtener completitud, fidelidad al SRS, racionalidad arquitectónica, trazabilidad y legibilidad, con escala de 1 a 5. ReqCov es un juicio separado que calcula el porcentaje sobre todos los requisitos curados. Se guardan las razones y las evidencias por requisito. Si falla ReqCov después de una rúbrica válida, el reporte conserva las cinco puntuaciones con estado `partial`. Las respuestas completas se reutilizan cuando pasan la verificación de vigencia de R2ABench.

**Piloto con un juez.** Exporta en la terminal `OPENAI_BASE_URL`, `OPENAI_MODEL` y `OPENAI_API_KEY` del proveedor elegido. La URL base debe ser la anterior a `/chat/completions`. L1 necesita soporte para `response_format: json_schema` y L2 para `response_format: json_object`. El evaluador local de L2 incluye un parámetro `thinking` para ciertos proveedores. Si tu proveedor lo rechaza, puedes ejecutar con `L2_DISABLE_THINKING=0`.

```bash
python3 -m fase5 --sin-render --proyecto JAVA/SmartRecipe \
  --juez-l1 --juez-l2 --reporte fase5/resultados/benchmark/general/SmartRecipe_L1_L2.md
```

Las dos opciones de juez son independientes. Cada una habilita llamadas al proveedor elegido, que puede cobrar por ellas. L1 envía el texto del SRS y las entidades a alinear. L2 y ReqCov envían el SRS y el PlantUML generado. ReqCov añade los registros de requisitos curados. Las llamadas usan las credenciales exportadas en la terminal. La revisión local predeterminada y `--l1-cache-root` por sí sola pueden ejecutarse sin red.

**Alternativa con ChatGPT y Codex CLI.** `--proveedor-juez codex` sustituye el transporte de API por `codex exec`. No requiere `OPENAI_API_KEY`, `OPENAI_BASE_URL` ni `OPENAI_MODEL`. El adaptador comprueba que `codex login status` confirme una sesión de ChatGPT. Cada proceso de evaluación ignora la configuración de usuario, exige el proveedor OpenAI y autenticación ChatGPT, y recibe el modelo y el esfuerzo como argumentos explícitos. Se excluyen del proceso hijo las variables de claves de API y la URL base. Este uso está sujeto al cupo de la suscripción. [Documentación oficial del modo no interactivo](https://learn.chatgpt.com/docs/non-interactive-mode).

```bash
python3 -m fase5 --sin-render --proyecto JAVA/SmartRecipe \
  --proveedor-juez codex --codex-bin /usr/lib/chatgpt/resources/codex \
  --modelo-codex gpt-6.2-sol --esfuerzo-codex medium \
  --juez-l1 --juez-l2 --reporte fase5/resultados/codex/general/SmartRecipe_L1_L2.md
```

El adaptador abre un servidor temporal accesible únicamente en `127.0.0.1`, con una credencial aleatoria local, para conservar las funciones originales de evaluación y sus validaciones. Solo acepta la ruta de consultas del evaluador. No publica un servicio en la red. El texto de la consulta se envía por entrada estándar a Codex, ejecutado desde un directorio temporal con sandbox de solo lectura. La respuesta se solicita con `--output-schema` y se recupera con `--output-last-message`. Los fallos del CLI se registran como fallos de consulta; no se convierten en puntuaciones.

L1 conserva el esquema JSON original, sus intentos de validación y la reparación de grupos de alineación. L2 y ReqCov usan los prompts originales y esquemas de salida que expresan sus formatos esperados; sus respuestas pasan por los validadores de R2ABench. El transporte CLI no reproduce parámetros de API como `temperature`, `max_tokens` o `thinking`: se fija el esfuerzo de razonamiento. Por eso se registra `codex-cli`, modelo y esfuerzo en la evidencia, y deben mantenerse constantes para un lote comparable. La identidad de la caché incluye esos valores y los textos de entrada. El puerto local temporal se reemplaza por esa identidad estable al calcular la firma de vigencia de L2. Un fallo de cuota suspende las consultas posteriores; se pueden reutilizar las respuestas completas válidas.

Para evaluar el lote, omite `--proyecto` y usa otro nombre de reporte, por ejemplo `fase5/resultados/codex/general/TODOS_L1_L2.md`. Las pruebas del transporte simulan el CLI y comprueban los evaluadores originales, el rechazo de respuestas inválidas y la reutilización entre puertos diferentes. La evaluación real con el modelo se ejecuta aparte; aprobar las pruebas no acredita la calidad semántica de los diagramas.

Al solicitar una evaluación, se genera `*_BENCHMARK.csv`, además del Markdown y el JSON. Cada ejecución reemplaza esos archivos cuando se usa el mismo nombre base. Los ejemplos usan `SmartRecipe_L1` para la lectura de una alineación existente y `SmartRecipe_L1_L2` para la evaluación conjunta. La evidencia se guarda por separado en `proyectos/<lenguaje>/<proyecto>/evidencias_benchmark/`. Los estados se informan por proyecto y las celdas sin evaluación quedan vacías en el CSV. La evidencia L1 y las respuestas L2 se guardan junto al reporte para su revisión. Usa `--proyecto` varias veces para elegir un subconjunto y omítelo para revisar el lote. Los conteos descriptivos de Fase 5 y los juicios L1 y L2 se interpretan por separado. La variante jerárquica mide correspondencia con una referencia y L2 evalúa la adecuación que se puede observar en el PlantUML frente al SRS.

El adaptador hace hasta dos reintentos ante errores HTTP 502, 503 y 504, con esperas de 5 y 10 segundos. En L2 repite la evaluación completa automáticamente solo si fallaron temporalmente ambas consultas. Un HTTP 429 suspende las siguientes evaluaciones del lote que requieren al juez. Se mantiene el resultado fallido que causó la suspensión y las evaluaciones posteriores quedan `not_run` con el motivo registrado. Como L1 solo expone el código HTTP en ese error, la suspensión se aplica a cualquier 429 y requiere comprobar la cuota antes de ejecutar de nuevo. Una nueva ejecución crea un control nuevo y puede recuperar las evidencias válidas de la misma carpeta.

## Procedencia, estados y agregación

No se encontraron identificadores de intento ni manifiestos en `salidas_evaluacion`; los metadatos de `R2ABench/Output` corresponden a otras ejecuciones. La unidad reportada es **una carpeta por proyecto**, no el número de intentos de generación. `execution_id` permanece desconocido. El identificador del reporte identifica la revisión F5, no una ejecución del LLM.

Los rechazos F2/F3 impiden aceptar artefactos posteriores. Si conviven, la procedencia se marca ambigua. Un PUML histórico puede inspeccionarse, pero no cuenta como salida actual aceptada. Se registran hashes SHA-256 de bytes leídos; estos no prueban que los archivos procedan del mismo intento. No se usan fechas de modificación como prueba de procedencia.

Las dimensiones separan estado previo, conservación, gramática, fidelidad, motor/sintaxis, render, disponibilidad de referencia, L1 y L2. La revalidación F3 no certifica un intento F2 histórico. Un fallo de lectura de la referencia no invalida la fidelidad local. Las tablas muestran total de carpetas, elegibles, evaluados y conteos por estado. Los promedios omiten valores inexistentes y muestran `n` en la tabla descriptiva; cero no reemplaza valores ausentes.

## Ejecución y salidas

Desde la raíz:

```bash
python3 -m fase5 --reporte fase5/resultados/validacion_local/general/RESULTADOS_VALIDACION.md
python3 -m fase5 --sin-render --estricto
python3 -m fase5 --plantuml-jar /ruta/plantuml.jar
python3 -m unittest discover -s tests -v
PYTHONPATH=R2ABench python3 -m unittest discover -s R2ABench/evaluation_script/tests -v
```

Se conservan `--dataset`, `--salidas`, `--reporte`, `--plantuml-jar`, `--sin-render`. `--reporte` designa el Markdown consolidado; JSON usa el mismo nombre base. También se escribe un reporte por proyecto y un índice, como explica la [guía de organización](README.md). El valor predeterminado ya no fija un número de proyectos: `fase5/resultados/general/RESULTADOS_VALIDACION.md/json`. El antiguo reporte de 17 proyectos queda conservado.

Códigos: **0** revisión completada, incluso con fallos de artefactos; **1** con `--estricto` ante fallo de comprobación local o procedencia ambigua; **2** error de configuración/ejecución (también dataset sin proyectos, antes devolvía 1). El modo estricto conserva el criterio de fallos locales. Los estados L1 y L2 se consultan en los reportes. Un error de referencia tampoco altera el resultado local. `argparse` conserva código 2 para argumentos inválidos.

Ejemplos completos generados con los archivos reales: [Markdown](resultados/validacion_local/general/RESULTADOS_VALIDACION.md) y [JSON](resultados/validacion_local/general/RESULTADOS_VALIDACION.json). La revisión encontró 17 carpetas, 16 modelos F3 elegibles y fieles; 15 conservan exactamente los requisitos. En AwesomeMusic hay un rechazo F3 y un PUML histórico de procedencia ambigua. Después de instalar PlantUML, 16 salidas pasaron sintaxis y renderizado; la corrida de ejemplo registra L1 como pendiente. En Python/asp se conservaron los 11 IDs pero se modificaron los 11 textos. Las diferencias concretas de requisitos figuran en ambos reportes.

Pruebas locales: 76 aprobadas, incluida la ejecución real de PlantUML, los rechazos de anotaciones alteradas, la reanudación sin abrir Codex y el comando completo de Fase 5 con Codex simulado. Las pruebas del adaptador CLI usan únicamente HTTP en localhost y respuestas sintéticas; no consultan modelos. También se conservaron las 110 pruebas del evaluador de R2ABench verificadas anteriormente. La evaluación real del lote completo está en el [índice de resultados](resultados/codex/INDICE.md).

## Contrato enriquecido del piloto

El contrato `m2t-enriquecido-v1` se selecciona explícitamente mediante `--formato enriquecido`; el contrato plano conserva su comportamiento. Añade un `package` por capa declarada y una nota por componente. Cada nota transcribe `responsibility` y las trazas `tracesTo`, relacionando cada requisito curado con sus `source.ids`. El grafo de componentes y conectores, sus alias y sus etiquetas se conserva.

El parser enriquecido admite solo los bloques de capa y nota definidos por ese contrato. La fidelidad compara por separado el grafo, las capas, la pertenencia a capas y el contenido de las notas, incluyendo multiplicidades. La comprobación de anotaciones no llama al emisor. Un ID de fuente debe existir en el SRS y corresponder a los metadatos del requisito; esta comprobación no acredita satisfacción semántica. No se habilitan consultas al juez si la fidelidad falla.

El [piloto](README.md#piloto-de-representación-enriquecida) congela las entradas de SmartRecipe y ModelSharePlatform y sus evidencias originales, genera la variante enriquecida, comprueba ambas versiones con PlantUML y produce una comparación. La configuración de modelo y esfuerzo se obtiene de la línea base. Se conserva la variante `l1-hierarchy-offline-v1`; el evaluador de R2ABench y sus prompts no se modifican. El manifiesto registra las huellas de las entradas originales y de los artefactos congelados del experimento.
