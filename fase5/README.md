# Fase 5: revisión y evaluación

Esta carpeta reúne el código, las pruebas, la guía y los resultados de Fase 5. El programa revisa las salidas existentes de tu pipeline y, cuando lo solicitas, evalúa L1 y L2 con un juez. La [guía técnica](GUIA.md) describe las verificaciones y sus límites.

## Dónde está cada cosa

```text
fase5/
├── reporte_validacion.py     Orquesta la revisión y escribe los reportes
├── verificacion_m2t.py       Compara el JSON con el PlantUML generado
├── verificacion_enriquecida.py  Comprueba capas, responsabilidades y fuentes
├── piloto_m2t.py             Compara dos representaciones del mismo modelo
├── motor_plantuml.py         Comprueba sintaxis y genera los SVG
├── benchmark_adapter.py     Aplica L1, L2 y ReqCov de R2ABench
├── juez_codex.py             Conecta el evaluador con Codex CLI
├── tests/                   Pruebas locales
├── GUIA.md                  Metodología y detalles técnicos
└── resultados/
    ├── validacion_local/    Revisión local que ya habías ejecutado
    ├── benchmark/           Evaluación anterior con consultas fallidas
    ├── historicos/          Reporte inicial de los 17 proyectos
    └── codex/
        ├── INDICE.md
        ├── general/        Resumen de todos los proyectos seleccionados
        └── proyectos/
            └── JAVA/
                └── SmartRecipe/
                    ├── RESULTADOS_VALIDACION.md
                    ├── RESULTADOS_VALIDACION.json
                    ├── RESULTADOS_VALIDACION_BENCHMARK.csv
                    ├── evidencias_benchmark/
                    └── evidencias_fase5/   Se crea al guardar un SVG
```

Abre el [índice de Codex](resultados/codex/INDICE.md) para encontrar el piloto válido o el [índice de la validación local](resultados/validacion_local/INDICE.md) para consultar los 17 proyectos y sus SVG. La [evaluación anterior](resultados/benchmark/INDICE.md) conserva sus estados originales.

Los archivos de entrada siguen en `salidas_evaluacion/` y `R2ABench/Dataset/E-R2A/`, fuera de esta carpeta. El archivo `fase5_reporte_validacion.py` de la raíz es un acceso compatible al código agrupado aquí; los comandos anteriores siguen funcionando.

## Qué indican los resultados de SmartRecipe

El [reporte general del piloto](resultados/codex/general/SmartRecipe_L1_L2.md) contiene una evaluación válida con GPT-6.2-Sol y esfuerzo medio. El [reporte individual](resultados/codex/proyectos/JAVA/SmartRecipe/RESULTADOS_VALIDACION.md) incluye sus evidencias y el detalle de los requisitos.

| Métrica | Resultado |
|---|---:|
| Precisión de relaciones L1 | 0 |
| Recall de relaciones L1 | 0 |
| F1 de relaciones L1 | 0 |
| Entidades de referencia cubiertas | 9 de 14 (64,29 %) |
| Completitud L2 | 2/5 |
| Fidelidad al SRS L2 | 2/5 |
| Racionalidad arquitectónica L2 | 2/5 |
| Trazabilidad L2 | 2/5 |
| Legibilidad L2 | 3/5 |
| ReqCov | 11 de 21 (52,38 %) |

En L1 y L2, `passed` significa que se obtuvo una evaluación válida. La calidad se interpreta con las puntuaciones. En este caso, conservar los 21 requisitos en el JSON no aseguró que sus responsabilidades fueran observables en el diagrama.

La referencia conecta capas y contenedores; tu propuesta conecta servicios individuales en una representación plana. El alineamiento reconoce nueve entidades, pero ninguna de las cuatro relaciones de referencia resulta equivalente a las 17 relaciones generadas bajo el protocolo utilizado. Por eso las tres métricas de relaciones son cero. Esto describe la correspondencia estructural con esa referencia; por sí solo no demuestra que toda decisión de la propuesta sea incorrecta.

El juez señala omisiones en administración y aprobación de publicaciones, limpieza y acceso a datos, recuperación de fallos y atomicidad de cargas. También cuestiona decisiones añadidas, como el gateway y el almacenamiento de medios separado, y la ausencia de evidencia explícita de requisitos en los elementos. Son valoraciones del juez que conviene revisar contra el SRS. Fase 4 actualmente omite capas, responsabilidades y trazas del JSON al emitir PlantUML, lo que limita la evidencia que L2 puede observar. Mejorar esa representación sería un siguiente trabajo; esta reorganización conserva las salidas evaluadas.

Sintaxis y render aparecen como `not_run` porque el piloto utilizó `--sin-render`.

## Cómo ejecutar

Ejecuta estos comandos desde la raíz del repositorio. La revisión local de todos los proyectos se inicia así:

```bash
python3 -m fase5
```

Sin indicar un reporte, el consolidado queda en `fase5/resultados/general/RESULTADOS_VALIDACION.md`. Cada proyecto tiene su Markdown y JSON en `fase5/resultados/proyectos/<lenguaje>/<nombre>/`. Los SVG quedan dentro de la carpeta de su proyecto cuando PlantUML está disponible.

Para repetir el piloto de SmartRecipe con Codex:

```bash
python3 -m fase5 --sin-render --proyecto JAVA/SmartRecipe \
  --proveedor-juez codex --codex-bin /usr/lib/chatgpt/resources/codex \
  --modelo-codex gpt-6.2-sol --esfuerzo-codex medium \
  --juez-l1 --juez-l2 \
  --reporte fase5/resultados/codex/general/SmartRecipe_L1_L2.md
```

Para evaluar todos los proyectos con la misma configuración:

```bash
python3 -m fase5 --sin-render \
  --proveedor-juez codex --codex-bin /usr/lib/chatgpt/resources/codex \
  --modelo-codex gpt-6.2-sol --esfuerzo-codex medium \
  --juez-l1 --juez-l2 \
  --reporte fase5/resultados/codex/general/TODOS_L1_L2.md
```

Este último comando guarda el consolidado en `codex/general/` y crea una carpeta por proyecto en `codex/proyectos/<lenguaje>/<nombre>/`. Incluye los proyectos rechazados con sus estados y motivos. Los reportes general e individuales pertenecen a la misma revisión y se producen sin repetir las consultas al juez. El CSV se escribe cuando se solicita evaluación de benchmark.

Las alineaciones y respuestas válidas se reutilizan si conservas la carpeta de evidencias y mantienes las entradas, el modelo y el esfuerzo. Ya se trasladaron las evidencias del piloto de SmartRecipe para permitir esa reutilización. Codex requiere una sesión de ChatGPT activa; utiliza el cupo disponible del plan.

`--reporte` elige el nombre del consolidado. Si lo sitúas dentro de una carpeta llamada `general`, `proyectos/` e `INDICE.md` quedan a su lado. Si eliges una ruta personalizada fuera de `general`, se crean junto al reporte para conservar la compatibilidad. Al repetir el mismo destino se actualizan los reportes; para conservar campañas distintas, usa otra carpeta, por ejemplo `fase5/resultados/segunda_evaluacion/general/TODOS.md`.

Para comprobar el conjunto de pruebas, incluidas las de Fase 5:

```bash
python3 -m unittest discover -s tests -v
```

Las pruebas de Codex utilizan respuestas simuladas y HTTP en localhost; no consumen consultas al modelo.

## Piloto de representación enriquecida

El [piloto de SmartRecipe y ModelSharePlatform](resultados/piloto_m2t/v1/COMPARACION.md) compara el diagrama original con otro que muestra capas, responsabilidades y trazas existentes. Conserva exactamente los mismos JSON, componentes, conectores y etiquetas. Los requisitos, el SRS y la referencia se copian como instantáneas; el [manifiesto](resultados/piloto_m2t/v1/MANIFIESTO.json) identifica los archivos y sus hashes.

El piloto real está completado: ReqCov pasó de 52,38 % a 85,71 % en SmartRecipe y de 70 % a 95 % en ModelSharePlatform; la trazabilidad subió de 2/5 a 3/5 en ambos. El F1 y las otras dimensiones L2 no cambiaron. La [lectura de resultados](resultados/piloto_m2t/v1/LECTURA_RESULTADOS.md) explica los ejemplos recuperados, las limitaciones y los problemas pendientes.

Las notas dicen «responsabilidad declarada» y «traza declarada» para distinguir lo que afirma el modelo de lo que demuestra una revisión semántica. Cada traza muestra el ID curado y las referencias del SRS registradas en `source.ids`. No se añaden requisitos ni tecnologías. Las capas conservan los valores de `layer` del modelo.

Para preparar o verificar el piloto sin consultas nuevas:

```bash
python3 -m fase5.piloto_m2t
```

Para evaluar la versión enriquecida con la misma configuración de Codex que la línea base:

```bash
python3 -m fase5.piloto_m2t --evaluar
```

El programa recupera los juicios originales desde la caché y se detiene si no son válidos. Antes de consultar por la variante enriquecida exige conservación, fidelidad y renderizado válidos. Los resultados se guardan dentro de `fase5/resultados/piloto_m2t/v1/`, separados en `original/` y `enriquecido/`, con una tabla en `COMPARACION.md` y sus números en `COMPARACION.json`. Se puede reanudar el mismo comando y reutilizar sus evidencias completas. Para otra intervención, utiliza `--destino fase5/resultados/piloto_m2t/v2`; una carpeta congelada con archivos diferentes no se sobrescribe.

El formato plano sigue siendo el predeterminado de Fase 5. Para revisar por separado una salida del piloto se debe indicar `--formato enriquecido`, junto con su dataset y carpeta de salidas. El verificador comprueba las notas contra los datos originales y rechaza capas, responsabilidades o referencias alteradas. Encontrar un ID en el SRS acredita su existencia, no que la responsabilidad realmente satisfaga ese requisito.

El piloto evalúa dos proyectos, sin regenerar sus candidatos. Las nuevas jerarquías requieren un nuevo alineamiento L1. Las variaciones de puntuación reflejan la representación y pueden incluir variabilidad del juez; no constituyen por sí solas una mejora general demostrada del generador.
