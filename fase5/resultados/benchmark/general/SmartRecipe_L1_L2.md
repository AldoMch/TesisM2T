# Resultados de validación: 1 proyectos E-R2A

Generado por `fase5_reporte_validacion.py` el 2026-11-18 12:30 (America/Lima).

## Resumen

- Proyectos E-R2A evaluados: **1**
- Modelos aceptados en la fase 3 (`3_modelo_validado.json`): **1/1**
- Modelos con Cobertura(R_A) = 100 %: **1/1**
- Salidas elegibles conformes a gramática local: **1/1**
- Archivos históricos inspeccionados por separado: **0**
- PlantUML renderizados a SVG: **n/d**
- Proyectos con F3, conservación, gramática y fidelidad aprobados: **1/1**
- Renderizador: no disponible: verificaciones locales sin motor

Unidad: carpeta de proyecto; no hay identificadores de intento en estas salidas.
Hashes identifican contenido, no demuestran procedencia común.

| Proyecto | F2/F3 | Conservación | Gramática local | Fidelidad | Motor/sintaxis | Render | Referencia | L1 | L2 |
|---|---|---|---|---|---|---|---|---|---|
| JAVA/SmartRecipe | passed | passed | passed | passed | not_run | not_run | passed | failed | failed |

Total carpetas: 1; elegibles tras F3: 1.
- prior: passed 1/1 totales; evaluados 1/1; estados {'passed': 1}.
- requirements: passed 1/1 totales; evaluados 1/1; estados {'passed': 1}.
- grammar: passed 1/1 totales; evaluados 1/1; estados {'passed': 1}.
- fidelity: passed 1/1 totales; evaluados 1/1; estados {'passed': 1}.
- syntax: passed 0/1 totales; evaluados 0/1; estados {'not_run': 1}.
- render: passed 0/1 totales; evaluados 0/1; estados {'not_run': 1}.
- reference: passed 1/1 totales; evaluados 1/1; estados {'passed': 1}.
- l1: passed 0/1 totales; evaluados 1/1; estados {'failed': 1}.
- l2: passed 0/1 totales; evaluados 1/1; estados {'failed': 1}.

### Diferencias y evidencias por proyecto

#### JAVA/SmartRecipe

Procedencia: unverified: sin manifiesto de intento. ID de ejecución: desconocido.

```json
{
  "fidelity": {
    "missing_components": [],
    "unexpected_components": [],
    "component_name_mismatches": [],
    "alias_mismatches": [],
    "alias_collisions": [],
    "missing_connectors": [],
    "unexpected_connectors": [],
    "model_duplicate_connectors": [],
    "parse_errors": [],
    "expected_aliases": {
      "CMP_AI_RECOGNITION_SERVICE": "CMPAIRECOGNITIONSERVICE",
      "CMP_API_GATEWAY": "CMPAPIGATEWAY",
      "CMP_AUTH_SERVICE": "CMPAUTHSERVICE",
      "CMP_CACHE_MANAGER": "CMPCACHEMANAGER",
      "CMP_COMMUNITY_MERCHANT_SERVICE": "CMPCOMMUNITYMERCHANTSERVICE",
      "CMP_MOBILE_APP": "CMPMOBILEAPP",
      "CMP_NUTRITION_DIET_SERVICE": "CMPNUTRITIONDIETSERVICE",
      "CMP_OBJECT_STORAGE": "CMPOBJECTSTORAGE",
      "CMP_PRIMARY_DATABASE": "CMPPRIMARYDATABASE",
      "CMP_RECIPE_SERVICE": "CMPRECIPESERVICE",
      "CMP_RECOMMENDATION_SERVICE": "CMPRECOMMENDATIONSERVICE"
    },
    "status": "passed"
  },
  "requirements": {
    "status": "passed",
    "missing_requirements": [],
    "unexpected_requirements": [],
    "modified_requirements": [],
    "input_count": 21,
    "candidate_count": 21,
    "declared_coverage": {
      "universe": "R_A = IDs del candidato (contrato actual F3)",
      "numerator": 21,
      "denominator": 21,
      "percent": 100.0,
      "zero_policy": "undefined (null)"
    }
  },
  "engine": {
    "syntax": {
      "status": "not_run",
      "reason": "Deshabilitado mediante --sin-render."
    },
    "render": {
      "status": "not_run",
      "reason": "Deshabilitado mediante --sin-render."
    }
  },
  "l1": {
    "status": "failed",
    "reason": "alignment judge request failed: HTTP 503"
  },
  "l2": {
    "status": "failed",
    "model": "gemini-flash-latest",
    "source": "judge",
    "evidence_file": "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/fase5/resultados/benchmark/proyectos/JAVA/SmartRecipe/evidencias_benchmark/l2-c6bfba84530c2b3e3093db104448192f7bce556c3ebb9564b100957127917f8f.json",
    "metrics": {
      "l2_status": "failed",
      "l2_completeness_score": null,
      "l2_completeness_reasoning": null,
      "l2_faithfulness_score": null,
      "l2_faithfulness_reasoning": null,
      "l2_architectural_rationality_score": null,
      "l2_architectural_rationality_reasoning": null,
      "l2_traceability_score": null,
      "l2_traceability_reasoning": null,
      "l2_readability_score": null,
      "l2_readability_reasoning": null,
      "l2_asr_coverage": null,
      "l2_unsupported_inference_rate": null,
      "l2_raw_json": null,
      "l2_raw_response": null,
      "l2_normalized_json": null,
      "l2_format_repaired": false,
      "l2_error": "judge request failed: 503 [{\n  \"error\": {\n    \"code\": 503,\n    \"message\": \"This model is currently experiencing high demand. Spikes in demand are usually temporary. Please try again later.\",\n    \"status\": \"UNAVAILABLE\"\n  }\n}\n]",
      "l2_requirement_coverage": null,
      "l2_requirement_coverage_percent": null,
      "l2_requirement_coverage_status": "failed_judge",
      "l2_requirement_coverage_error": "judge request failed: 503 [{\n  \"error\": {\n    \"code\": 503,\n    \"message\": \"This model is currently experiencing high demand. Spikes in demand are usually temporary. Please try again later.\",\n    \"status\": \"UNAVAILABLE\"\n  }\n}\n]",
      "l2_requirement_coverage_version": "reqcov-main-responsibility-v1",
      "l2_requirement_count": 21,
      "l2_covered_requirement_count": null,
      "l2_requirement_assessments_json": null,
      "l2_requirement_coverage_raw_response": null,
      "l2_input_signature": "40bb5145cf019b68521e909415f02169f520597b4ac6a24206d4f8d51a8e8371"
    }
  },
  "hashes": {
    "R2ABench/Dataset/E-R2A/JAVA/SmartRecipe/req_final.jsonl": "2331c1a50df7fcff5bb0ce5ef91a90176e94cc194efd72e65b81df45e2e917a7",
    "R2ABench/Dataset/E-R2A/JAVA/SmartRecipe/AD/ad.puml": "3737f70c5575977b2b5f16fd78d123b66ab2ad4cce932edffd9a140f90a0519d",
    "salidas_evaluacion/JAVA/SmartRecipe/3_modelo_validado.json": "80ea79e32e1cb867884057eecb6c0081f09e285ffa15cae2508381b47f009fa4",
    "salidas_evaluacion/JAVA/SmartRecipe/4_codigo_final.puml": "482d3c2f212a05a1ec80e52feb6aa9b7ddb2cc637795bdd647ce583ff311efc2",
    "R2ABench/Dataset/E-R2A/JAVA/SmartRecipe/checked_srs.md": "08865ef07fc09fdcd93691d95b0bb8c9f413377d6175b2808cf28eb59b8df9ed"
  }
}
```


## Tabla comparativa

| # | Lenguaje | Proyecto | Estado operativo | \|R\| entrada | \|R_A\| | \|C\| | \|K\| | Cobertura(R_A) | Revisión estructural | Render SVG | Nodos GT | Relaciones GT | \|C\|/Nodos GT | \|K\|/Rel. GT |
|---:|---|---|---|---:|---:|---:|---:|---:|:---:|:---:|---:|---:|---:|---:|
| 1 | JAVA | SmartRecipe | F3 aceptado | 21 | 21 | 11 | 17 | 100.0 % | Conforme | — | 20 | 4 | 0.55 | 4.25 |
| | | **Promedio** | | 21 | 21 | 11 | 17 | 100.0 % | | | 20 | 4 | 0.55 | 4.25 |

## Evaluación R2ABench

L1 jerárquico usa proporciones de 0 a 1. Las cinco dimensiones de L2 usan escala de 1 a 5. ReqCov se informa en porcentaje.

| Proyecto | L1 | Precisión | Recall | F1 | L2 | Completitud | Fidelidad al SRS | Racionalidad | Trazabilidad | Legibilidad | ReqCov % |
|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|
| JAVA/SmartRecipe | failed | — | — | — | failed | — | — | — | — | — | — |

## Estadísticas descriptivas

| Métrica | n | Media | Mediana | Mín. | Máx. |
|---|---:|---:|---:|---:|---:|
| \|R_A\| (requisitos del modelo) | 1 | 21.0 | 21.0 | 21.0 | 21.0 |
| \|C\| (componentes generados) | 1 | 11.0 | 11.0 | 11.0 | 11.0 |
| \|K\| (conectores generados) | 1 | 17.0 | 17.0 | 17.0 | 17.0 |
| Cobertura(R_A) % | 1 | 100.0 | 100.0 | 100.0 | 100.0 |
| Nodos GT | 1 | 20.0 | 20.0 | 20.0 | 20.0 |
| Relaciones GT | 1 | 4.0 | 4.0 | 4.0 | 4.0 |
| \|C\| / Nodos GT | 1 | 0.55 | 0.55 | 0.55 | 0.55 |
| \|K\| / Relaciones GT | 1 | 4.25 | 4.25 | 4.25 | 4.25 |

## Desglose del Ground Truth (`AD/ad.puml`)

| Proyecto | `rectangle` | `component` | `database` | `package` | `node` | `interface` | **Nodos** | `-->` | `..>` | `--` | `..` | **Relaciones** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| SmartRecipe | 12 | 0 | 2 | 6 | 0 | 0 | **20** | 4 | 0 | 0 | 0 | **4** |
| **Promedio** | 12.0 | 0.0 | 2.0 | 6.0 | 0.0 | 0.0 | 20.0 | 4.0 | 0.0 | 0.0 | 0.0 | 4.0 |

## Incidencias

Ningún proyecto presentó incidencias.

## Definiciones

- **\|R\| entrada**: registros JSON válidos con req_id/requirement; conservación comparada por ID y texto exactos.
- **\|R_A\|**: IDs únicos de requisitos en `3_modelo_validado.json`. Se compara por ID/texto con \|R\| entrada.
- **\|C\| / \|K\|**: componentes y conectores del modelo validado.
- **Cobertura(R_A)** = \|{r ∈ R_A : ∃ c ∈ C, r ∈ c.tracesTo}\| / \|R_A\| × 100. Es una cobertura *declarada*: no prueba que el componente satisfaga el requisito.
- **Revisión estructural del contrato local (no sintaxis oficial)**: `@startuml`/`@enduml`, nombres escapados, solo líneas `component` y `-->`, alias únicos y conectores entre alias declarados. La fidelidad se comprueba por separado, incluyendo multiplicidades.
- Esta revisión local no sustituye el L0 completo de R2ABench: sin renderizador no se acredita renderizado.
- Un PUML marcado como **histórico** se revisa como archivo, pero no se acepta ni se incluye en las métricas de modelos validados si tiene un reporte de rechazo de una fase previa.
- **Render SVG**: procesamiento real con PlantUML; `not_run`/`unavailable` no equivalen a aprobación. Evidencias en JSON.
- **Nodos GT**: declaraciones `rectangle`, `component`, `database`, `package`, `node`, `interface` en `AD/ad.puml`. Incluye contenedores (`package`), así que no equivale a \|C\|: el generador solo emite `component` planos.
- **Relaciones GT**: `-->` sólida dirigida (incluye `->`, `<--`, `-down->`), `..>` punteada dirigida, `--` sólida no dirigida, `..` punteada no dirigida. Se omiten comentarios, notas y leyendas.
- Los cocientes \|C\|/Nodos GT y \|K\|/Rel. GT comparan **tamaño**, no correspondencia. L1 jerárquico y L2 se reportan cuando están configurados y se ejecutan.
- Proyección M2T: alias por ID, nombres escapados y multigrafo dirigido etiquetado; layer, responsibility y tracesTo no se representan visualmente.
- Denominador de cobertura cero: indefinido (null); F3 rechaza requisitos vacíos.
- Los promedios se calculan sobre los proyectos en los que la métrica existe (ver n en la tabla descriptiva).


## Resultados por proyecto

[Abrir el índice de resultados](../INDICE.md).
