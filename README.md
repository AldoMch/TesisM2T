# Tesis M2T: de requisitos a PlantUML

El proyecto genera un borrador de arquitectura de componentes a partir de requisitos. Usa los **17 proyectos de E-R2A** incluidos en R2ABench: **8 de JAVA y 9 de Python**. Las referencias del benchmark se utilizan únicamente en la revisión posterior.

El pipeline genera el diagrama en cuatro fases y lo revisa en la quinta. Para empezar por esa revisión, abre [Fase 5](#fase-5) o ve directamente a sus [comandos](#comandos-de-la-fase-5).

| Fase                       | Script                                                    | Entrada                                    | Salida o fallo                                                         |
| -------------------------- | --------------------------------------------------------- | ------------------------------------------ | ---------------------------------------------------------------------- |
| 1. Generación             | [fase1_generacion.py](fase1_generacion.py)                 | `req_final.jsonl` de cada proyecto E-R2A | `1_respuesta_llm_candidata.txt`; si falla la API, mensaje en consola |
| 2. Materialización        | [fase2_parseo.py](fase2_parseo.py)                         | Respuesta textual de fase 1                | `2_candidato_materializado.json` o `reporte_de_errores.json`       |
| 3. Validación             | [fase3_validacion.py](fase3_validacion.py)                 | Candidato materializado                    | `3_modelo_validado.json` o `reporte_de_errores_fase3.json`         |
| 4. Transformación M2T     | [fase4_m2t.py](fase4_m2t.py)                               | Modelo aprobado en fase 3                  | `4_codigo_final.puml` o un mensaje de error en consola               |
| 5. Revisión y evaluación | [Fase 5](fase5/README.md) | Modelo, diagrama y archivos del dataset    | [Reportes y evidencias](#resultados-de-la-fase-5)                       |

## Qué hace cada fase

**Fase 1.** El modo actual `metadatos` prepara los registros completos de `req_final.jsonl`, incluidos `category` y `source`, sin cambiar IDs ni textos. No incorpora el SRS completo ni lee `AD/ad.puml`. El modo `basico` conserva la entrada de pares ID/texto. Ambos modos nuevos comparten instrucciones explícitas para capas, responsabilidades y trazas, y una demostración de entrada/salida. Las variantes quedan en carpetas de experimentos separadas. El comando prepara los mensajes por defecto; solo consulta al modelo con `--generar`. La [guía del experimento](experimentos/contexto_jsonl_v1/README.md) explica los archivos y muestra un ejemplo.

La generación usa Codex CLI con la sesión de ChatGPT de forma predeterminada, con `gpt-6.2-sol` y esfuerzo medio. Guarda un único `1_respuesta_llm_candidata.txt` por proyecto. El esquema de salida exige una respuesta JSON, y Fases 2 y 3 siguen materializándola y validando su contenido. La [guía de Codex para Fase 1](experimentos/contexto_jsonl_codex_v1/README.md) contiene los comandos. `--proveedor gemini` conserva la alternativa anterior con `gemini-flash-latest`, temperatura `0.2` y su propia carpeta de experimento.

En Codex no se repite automáticamente la invocación completa cuando falla y un límite de uso suspende el lote sin recurrir a Gemini. La alternativa Gemini hace hasta tres intentos de llamada por proyecto, con esperas fijas de 10 segundos entre fallos. No hay reparación guiada por errores de validación. Preparar los mensajes no consulta a ningún proveedor.

**Fase 2.** Elimina espacios exteriores y los delimitadores de un bloque Markdown JSON, si aparecen. Usa `json.loads()` para leer el texto y lo guarda con dos espacios de sangría. No corrige comas ni completa campos. Poder leerlo como JSON no acredita que cumpla el modelo arquitectónico.

**Fase 3.** Revisa las claves `requirements`, `components` y `connectors`, sus listas, los IDs y las referencias. Exige IDs únicos en requisitos y componentes; cada traza debe apuntar a un requisito declarado y cada extremo de conector a un componente existente. También exige cobertura declarada del 100 %: todos los requisitos del candidato deben aparecer en algún `tracesTo`.

Con `--requisitos-root`, Fase 3 también compara IDs y textos con el catálogo original congelado; rechaza requisitos omitidos, añadidos o modificados. En ese modo exige nombre, capa, responsabilidad y trazas no vacías en cada componente y un tipo no vacío en cada conector. Estas condiciones formales no prueban satisfacción semántica.

Aquí R_A es el conjunto de requisitos declarados en el candidato. Esta fase no compara sus textos ni sus IDs con el archivo original del benchmark y no evalúa si las asociaciones son pertinentes. No utiliza JSON Schema.

**Fase 4.** Ordena componentes por ID y conectores por origen, destino y etiqueta. Limpia los IDs para obtener alias alfanuméricos y resuelve colisiones con sufijos numéricos. Emite una declaración `component` por componente y una flecha dirigida por conector, escapando los nombres. Para la etiqueta usa el primer campo de texto disponible entre `type`, `protocol`, `name` y `description`; si no hay ninguno, usa `relates_to`. `layer` y `responsibility` no se representan visualmente.

## Archivos por proyecto

```text
R2ABench/Dataset/E-R2A/
├── JAVA/<Proyecto>/req_final.jsonl
├── JAVA/<Proyecto>/AD/ad.puml
└── Python/<Proyecto>/...               # misma organización

salidas_evaluacion/
├── JAVA/
│   └── <Proyecto>/
│       ├── 1_respuesta_llm_candidata.txt
│       ├── 2_candidato_materializado.json
│       ├── 3_modelo_validado.json
│       ├── 4_codigo_final.puml
│       └── 4_codigo_final.svg         # posible artefacto histórico; F5 nuevo usa evidencias_fase5/
└── Python/
    └── <Proyecto>/...                 # mismos nombres
```

Un rechazo en fase 2 genera `reporte_de_errores.json`; en fase 3, `reporte_de_errores_fase3.json`. Los artefactos posteriores pueden faltar. Un PlantUML antiguo puede seguir existiendo después de una revalidación fallida: el reporte lo identifica como histórico y lo excluye de los resultados aceptados.

## Ejecución

La preparación y la generación mediante Codex no requieren el SDK de Google. Para la alternativa Gemini, las dependencias se instalan desde la raíz con Python 3.12:

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements-generation.txt
```

La preparación de Fase 1 funciona sin credenciales ni dependencias de Gemini. La opción predeterminada de generación requiere Codex CLI autenticado con ChatGPT. Solo si eliges `--proveedor gemini`, configura `GEMINI_API_KEY` en `.env`, siguiendo [.env.example](.env.example), o en el entorno. Ningún cliente se crea al importar el script.

```bash
python3 fase1_generacion.py --proveedor codex \
  --proyecto JAVA/SmartRecipe --proyecto JAVA/ModelSharePlatform
```

El comando anterior prepara los mensajes en `experimentos/contexto_jsonl_codex_v1/entradas/` sin consultar al proveedor. Las instrucciones para generar candidatos reales, materializarlos, validar el catálogo y transformar el modelo en formato enriquecido están en la [guía de generación con Codex](experimentos/contexto_jsonl_codex_v1/README.md#cómo-ejecutar). Fase 2 admite `--root` para procesar esa carpeta de salidas sin mezclarla con la línea base.

Cada fase omite las salidas ya procesadas. La fase 2 y la fase 3 también omiten proyectos con su reporte de error; la fase 4 omite aquellos que no tienen modelo aprobado. Los comandos anteriores de Fases 2–4, sin opciones nuevas, siguen trabajando sobre `salidas_evaluacion`. Para aplicar reglas básicas nuevas de fase 3 a resultados existentes:

```bash
python3 fase3_validacion.py --revalidar
```

La revalidación conserva el contenido de los candidatos que cumplen las reglas. Si uno deja de cumplirlas, elimina su antiguo `3_modelo_validado.json` y guarda el reporte de rechazo. No borra su PlantUML histórico.

## Fase 5

La Fase 5 revisa las salidas de las fases anteriores y prepara un reporte por proyecto. La evaluación con R2ABench se puede activar desde el mismo comando.

### Cómo se verifica el diagrama

1. El script busca el JSON aprobado en Fase 3 y el PlantUML generado en Fase 4. Los proyectos que tienen un rechazo previo quedan registrados como tales.
2. Compara los IDs y los textos del JSON con los requisitos originales. Después compara el diagrama con el JSON para saber si la transformación conservó componentes, alias, nombres y conectores. Por ejemplo, detecta si se invirtió una flecha aunque el número de conectores siga siendo el mismo.
3. Si PlantUML está disponible, el motor comprueba la sintaxis cuando su versión ofrece esa opción y genera el SVG. El reporte registra ambos estados para saber qué se pudo verificar. [Comprobación con PlantUML](fase5/motor_plantuml.py#L73).

### Cómo se evalúa con R2ABench

- **L1** alinea las entidades de  `4_codigo_final.puml` con las del `AD/ad.puml` del mismo proyecto. Después calcula precisión, recall y F1 de las relaciones dirigidas. La variante jerárquica también considera relaciones con paquetes. [Implementación de L1](fase5/benchmark_adapter.py#L106) · [Protocolo de R2ABench](R2ABench/evaluation_script/L1_HIERARCHY_OFFLINE.md).
- **L2** compara el PlantUML con el documento de requisitos `checked_srs.md` y da cinco puntuaciones, de 1 a 5. Evalúa completitud, fidelidad al documento, racionalidad arquitectónica, trazabilidad y legibilidad. ReqCov agrega el porcentaje de requisitos de `req_final.jsonl` para los que el juez encontró evidencia en el diagrama. [Implementación de L2](fase5/benchmark_adapter.py#L174) · [Evaluador de R2ABench](R2ABench/evaluation_script/l2_semantic.py#L76).

### Qué significa cada métrica

La revisión local comprueba la conservación de los requisitos, la fidelidad de la transformación, la sintaxis y el renderizado. L1 y L2 agregan evidencia sobre la arquitectura propuesta. Sus resultados se interpretan según el aspecto que evalúa cada métrica.

**Las métricas principales de L1 comparan las relaciones de ambos diagramas.** Antes de calcularlas, el juez identifica qué entidades corresponden entre la propuesta y la referencia, considerando sus responsabilidades y su contexto.

| Métrica                 | Qué mide                                                                                                      | Cómo se interpreta                                                                                          |
| ------------------------ | -------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------ |
| Precisión de relaciones | Divide las relaciones generadas que tienen correspondencia entre el total de relaciones generadas comparables. | Un valor alto indica que gran parte de las relaciones propuestas encuentra correspondencia en la referencia. |
| Recall de relaciones     | Divide las relaciones de referencia recuperadas entre el total de relaciones de referencia comparables.        | Un valor alto indica que la propuesta representa gran parte de las relaciones de la referencia.              |
| F1 de relaciones         | Combina precisión y recall con la fórmula `2 × precisión × recall / (precisión + recall)`.             | Un valor alto requiere buenos resultados en ambas métricas.                                                 |

Estas métricas usan valores entre 0 y 1. Por ejemplo, `0.80` equivale al 80 %. La variante jerárquica permite comparar una relación entre paquetes con relaciones más detalladas entre sus entidades. Cada lado tiene su propio numerador. El cálculo conserva la dirección de las flechas y utiliza los pares de extremos, mientras que las etiquetas quedan fuera del criterio de correspondencia. Los cocientes con denominador cero quedan sin valor definido. [Definiciones y casos límite de L1](R2ABench/evaluation_script/L1_HIERARCHY_OFFLINE.md).

**L2 evalúa cinco dimensiones de la propuesta frente a los requisitos.** El juez asigna una puntuación entera de 1 a 5 y explica la evidencia que la sustenta.

| Dimensión                           | Qué examina                                                                                                                                                            |
| ------------------------------------ | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Completitud                          | Si aparecen las funciones, restricciones de calidad, sistemas externos, almacenamiento y otras necesidades arquitectónicas explícitas en los requisitos.              |
| Fidelidad al documento de requisitos | Si los componentes, tecnologías, protocolos y relaciones están sustentados en el documento. Los supuestos sin evidencia reducen la puntuación.                       |
| Racionalidad arquitectónica         | Si las responsabilidades están bien distribuidas, las dependencias son coherentes y la separación de responsabilidades y el nivel de abstracción resultan adecuados. |
| Trazabilidad                         | Si los elementos arquitectónicos pueden vincularse con requisitos que realmente los respaldan. También revisa los identificadores citados.                            |
| Legibilidad                          | Si los nombres, relaciones, agrupaciones y notación permiten comprender y revisar el diagrama con claridad.                                                            |

En esta escala, 1 representa una propuesta débil o inconsistente, 3 una propuesta parcialmente aceptable con deficiencias claras y 5 una propuesta sólidamente respaldada por evidencia. El juez recibe el texto PlantUML y el documento de requisitos, por lo que su valoración de legibilidad se basa en esa representación. [Rúbrica de puntuación de L2](R2ABench/evaluation_script/l2_semantic.py#L172).

**ReqCov calcula la cobertura de las responsabilidades principales de los requisitos.** El juez examina cada registro de `req_final.jsonl` y determina si su responsabilidad funcional principal o preocupación de calidad está representada en el PlantUML. Cuando considera un requisito cubierto, debe citar evidencia del diagrama. El programa valida las respuestas y calcula `requisitos representados / total de requisitos curados × 100`. Por ejemplo, si encuentra evidencia para 8 de 10 requisitos, el resultado es 80 %. El valor describe la representación arquitectónica de esas responsabilidades. [Criterios de ReqCov](R2ABench/evaluation_script/reqcov_prompt.txt).

El JSON también incluye métricas complementarias de L1 para revisar con mayor detalle las correspondencias y diferencias.

| Métrica                               | Qué aporta                                                                                                                                                                                                                   |
| -------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Cobertura de entidades de referencia   | La fracción de entidades de referencia cuyas responsabilidades están cubiertas por la propuesta.                                                                                                                            |
| Correspondencia de entidades generadas | La fracción de entidades generadas que corresponden a conceptos de la referencia.                                                                                                                                            |
| Acuerdo de capas o fronteras           | La fracción de grupos alineados que mantienen roles de capa o frontera coherentes.                                                                                                                                           |
| Similitud estructural                  | Un índice calculado como `100 × (1 − D/Z)`. `D` suma entidades y relaciones sin correspondencia y desacuerdos de capa. `Z` suma las entidades de ambos diagramas, sus relaciones comparables y los grupos alineados. |
| God ratio                              | La proporción de entidades cuyo número de conexiones supera la media en más de dos desviaciones estándar y es mayor que dos. Ayuda a identificar una concentración excepcional de conexiones.                            |

Las definiciones de entidades y capas proceden de los [cálculos de L1 v2](R2ABench/evaluation_script/l1_metrics.py#L178). Las relaciones y la similitud estructural se recalculan con el [protocolo jerárquico](R2ABench/evaluation_script/L1_HIERARCHY_OFFLINE.md).

La cobertura declarada de la revisión local cuenta los requisitos del JSON referenciados mediante `tracesTo`. ReqCov examina la evidencia de sus responsabilidades en el diagrama. Fase 4 conserva `tracesTo` en el JSON y lo omite en la representación PlantUML, lo que puede limitar la evidencia disponible para la puntuación de trazabilidad de L2.

Para interpretar una puntuación, revisa primero el estado de la evaluación. Si el proveedor devuelve errores de servicio o de cuota, el reporte registra el fallo y deja las métricas ausentes. Esos casos se presentan como evaluaciones pendientes, con su motivo, en lugar de asignarles una puntuación de cero.

### Comandos de la fase 5

Todo el código, las pruebas, la guía y los resultados de esta fase están agrupados en [fase5/](fase5/README.md). El comando `python3 fase5_reporte_validacion.py` sigue disponible como acceso compatible. Ejecuta los comandos desde la raíz del repositorio.

**Revisión local de todos los proyectos.** Comprueba las salidas existentes y genera un consolidado y un reporte por proyecto. No consulta modelos.

```bash
python3 -m fase5
```

**Evaluación completa con Codex.** Utiliza la sesión de ChatGPT ya iniciada y la misma configuración del piloto. El modelo y el esfuerzo se fijan en el comando.

```bash
python3 -m fase5 --sin-render \
  --proveedor-juez codex --codex-bin /usr/lib/chatgpt/resources/codex \
  --modelo-codex gpt-6.2-sol --esfuerzo-codex medium \
  --juez-l1 --juez-l2 \
  --reporte fase5/resultados/codex/general/TODOS_L1_L2.md
```

Para evaluar solo SmartRecipe, añade `--proyecto JAVA/SmartRecipe` y usa `SmartRecipe_L1_L2.md` como nombre del reporte. Al repetir la misma configuración se reutilizan las evidencias válidas del proyecto. Las consultas nuevas consumen el cupo disponible de Codex. Puedes omitir `--codex-bin` si el ejecutable está en el PATH.

**L1 con una alineación guardada.** Si ya tienes `JAVA/SmartRecipe/alignment.json` dentro de una carpeta de alineaciones, puedes calcular L1 sin consultar al juez:

```bash
python3 -m fase5 --sin-render --proyecto JAVA/SmartRecipe \
  --l1-cache-root /ruta/caches \
  --reporte fase5/resultados/alineaciones/general/SmartRecipe_L1.md
```

**Evaluación mediante API.** Se conserva `--proveedor-juez api`, el valor predeterminado. Esta alternativa requiere `OPENAI_BASE_URL`, `OPENAI_MODEL` y `OPENAI_API_KEY`. Las opciones `--juez-l1` y `--juez-l2` son independientes. La [guía técnica](fase5/GUIA.md#r2abench-interfaz-y-límites-confirmados-localmente) explica la configuración.

**Pruebas locales.** Incluye las pruebas agrupadas dentro de Fase 5 y usa consultas simuladas.

```bash
python3 -m unittest discover -s tests -v
```

### Resultados de la fase 5

El consolidado reúne todos los proyectos seleccionados. Además, cada proyecto tiene su propio Markdown, JSON y, al solicitar el benchmark, CSV. Las evidencias del juez y los SVG se guardan dentro de la carpeta del proyecto. Los reportes comparten el identificador de revisión y se generan a partir de la misma evaluación.

- [Resultados del piloto con Codex](fase5/resultados/codex/INDICE.md).
- [SmartRecipe: reporte general](fase5/resultados/codex/general/SmartRecipe_L1_L2.md).
- [SmartRecipe: reporte individual](fase5/resultados/codex/proyectos/JAVA/SmartRecipe/RESULTADOS_VALIDACION.md).
- [Validación local de los 17 proyectos y sus SVG](fase5/resultados/validacion_local/INDICE.md).
- [Evaluación anterior con consultas fallidas](fase5/resultados/benchmark/INDICE.md).
- [Reporte inicial de los 17 proyectos](fase5/resultados/historicos/RESULTADOS_VALIDACION_17_PROYECTOS.md).

La [guía de la carpeta Fase 5](fase5/README.md) muestra la estructura, explica los resultados de SmartRecipe y detalla los comandos para un proyecto y para el lote. El [documento técnico](fase5/GUIA.md) describe la metodología. Las incidencias de la generación inicial están en el [reporte de Gemini](REPORTE_GEMINI.md).

También se dispone de un [piloto de representación enriquecida](fase5/README.md#piloto-de-representación-enriquecida) para SmartRecipe y ModelSharePlatform. Compara el mismo modelo con capas, responsabilidades y trazas visibles, conservando las salidas y evaluaciones anteriores. La [tabla de comparación](fase5/resultados/piloto_m2t/v1/COMPARACION.md) reúne sus resultados.

## Comparación pareada con generación directa

`experimento_direct.py` usa el mismo GPT-6.2-Sol con esfuerzo medio y la
misma información de entrada de los 17 proyectos de la tesis. Comprueba que
el catálogo, el SRS, la referencia y el PlantUML de la propuesta coincidan
con los artefactos del reporte original. Después prepara una consulta que
pide PlantUML directamente, con responsabilidades e identificadores de
requisitos en notas. Esta es una adaptación de Direct al catálogo curado
y a los artefactos de esta tesis. El SRS completo se utiliza al evaluar.

Desde la raíz del repositorio, prepara las consultas sin usar cuota:

```bash
python3 experimento_direct.py
```

Prueba un solo proyecto con tu sesión de Codex y PlantUML:

```bash
python3 experimento_direct.py --proyecto JAVA/SmartRecipe --generar --evaluar \
  --codex-bin /usr/lib/chatgpt/resources/codex
```

Quita `--proyecto JAVA/SmartRecipe` para ejecutar los 17 casos. Si Codex
está en el PATH, puedes omitir `--codex-bin`. Las opciones `--generar` y
`--evaluar` también pueden ejecutarse por separado. Una reanudación
conserva las respuestas originales y reutiliza la evidencia compatible
del juez. El comparativo queda en `experimentos/direct_codex_e_r2a/` con
una fila por proyecto. Cada diferencia es propuesta menos Direct. Los
fallos y resultados pendientes conservan su estado y sus métricas vacías.

Ambas condiciones se valoran con L1, L2 y ReqCov y con la comprobación
de PlantUML. La fidelidad JSON–PlantUML aplica al flujo con transformación.
La pertinencia de cada enlace requisito–componente requiere una revisión
propia. Las diferencias observadas corresponden a estas configuraciones
del flujo, que emplean instrucciones de generación distintas.

### Ejecutar en Windows

Puedes consultar directamente el [CSV de Direct](experimentos/direct_codex_e_r2a/COMPARACION_PAREADA.csv) y los [reportes de la propuesta](fase5/resultados/contexto_jsonl_codex_e_r2a/INDICE.md).
Para grabar la evidencia de ejecución, sigue la [guía de Windows para el video](README_VIDEO_WINDOWS.md).

Instala Git, Python 3.12, Java y [PlantUML](https://plantuml.com/download).
También instala [Codex CLI](https://learn.chatgpt.com/docs/cli) e inicia sesión
con ChatGPT si vas a ejecutar la evaluación pareada. Desde PowerShell:

```powershell
git clone -c core.autocrlf=false https://github.com/AldoMch/TesisM2T.git
Set-Location TesisM2T
py -3.12 -m pip install tzdata
$env:PLANTUML_JAR = "C:\Herramientas\plantuml.jar"
java -jar "$env:PLANTUML_JAR" -testdot
```

Ajusta la ruta del JAR a donde lo guardaste. La opción de Git conserva
los saltos de línea que utiliza la comprobación de huellas de los archivos.
Para verificar la preparación de los 17 catálogos puedes ejecutar:

```powershell
py -3.12 .\experimento_direct.py
```

Para evaluar las respuestas Direct archivadas, comprueba la sesión y
empieza con SmartRecipe:

```powershell
codex login status
py -3.12 .\experimento_direct.py --proyecto JAVA/SmartRecipe --evaluar
```

Para procesar los 17 proyectos, quita `--proyecto JAVA/SmartRecipe`.
La ejecución actualiza el reporte de la selección y puede consultar al juez
si falta evidencia compatible. Trabaja en un clon de demostración para
conservar una copia de los reportes originales. La opción `--generar` consulta
al generador únicamente para los proyectos sin respuesta archivada.
