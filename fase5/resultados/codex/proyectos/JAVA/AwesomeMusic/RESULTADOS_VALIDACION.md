# Resultados de validación: 1 proyecto E-R2A

Generado por `fase5_reporte_validacion.py` el 2026-11-23 17:13 (America/Lima).

## Resumen

- Proyectos E-R2A evaluados: **1**
- Modelos aceptados en la fase 3 (`3_modelo_validado.json`): **0/1**
- Modelos con Cobertura(R_A) = 100 %: **0/0**
- Salidas elegibles conformes a gramática local: **0/1**
- Archivos históricos inspeccionados por separado: **1**
- PlantUML renderizados a SVG: **0/1**
- Proyectos con F3, conservación, gramática y fidelidad aprobados: **0/1**
- Renderizador: deshabilitado mediante --sin-render

Unidad: carpeta de proyecto; no hay identificadores de intento en estas salidas.
Hashes identifican contenido, no demuestran procedencia común.

| Proyecto | F2/F3 | Conservación | Gramática local | Fidelidad | Motor/sintaxis | Render | Referencia | L1 | L2 |
|---|---|---|---|---|---|---|---|---|---|
| JAVA/AwesomeMusic | failed | not_run | not_run | not_run | not_run | not_run | passed | not_run | not_run |

Total carpetas: 1; elegibles tras F3: 0.
- prior: passed 0/1 totales; evaluados 1/1; estados {'failed': 1}.
- requirements: passed 0/1 totales; evaluados 0/1; estados {'not_run': 1}.
- grammar: passed 0/1 totales; evaluados 0/1; estados {'not_run': 1}.
- fidelity: passed 0/1 totales; evaluados 0/1; estados {'not_run': 1}.
- syntax: passed 0/1 totales; evaluados 0/1; estados {'not_run': 1}.
- render: passed 0/1 totales; evaluados 0/1; estados {'not_run': 1}.
- reference: passed 1/1 totales; evaluados 1/1; estados {'passed': 1}.
- l1: passed 0/1 totales; evaluados 0/1; estados {'not_run': 1}.
- l2: passed 0/1 totales; evaluados 0/1; estados {'not_run': 1}.

### Diferencias y evidencias por proyecto

#### JAVA/AwesomeMusic

Procedencia: ambiguous: rechazo y artefactos posteriores sin manifiesto de intento. ID de ejecución: desconocido.

```json
{
  "fidelity": {
    "status": "not_run",
    "reason": "No solicitado"
  },
  "requirements": {
    "status": "not_run",
    "reason": "No solicitado"
  },
  "engine": {
    "syntax": {
      "status": "not_run",
      "reason": "No solicitado"
    },
    "render": {
      "status": "not_run",
      "reason": "No solicitado"
    }
  },
  "l1": {
    "status": "not_run",
    "reason": "Salida excluida por rechazo previo."
  },
  "l2": {
    "status": "not_run",
    "reason": "Salida excluida por rechazo previo."
  },
  "hashes": {
    "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/R2ABench/Dataset/E-R2A/JAVA/AwesomeMusic/req_final.jsonl": "edbe33b0d75ee8ec421681f6eca90db6d435236540161c1c15b98f2ccef3ea4c",
    "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/R2ABench/Dataset/E-R2A/JAVA/AwesomeMusic/AD/ad.puml": "803cd0b209a55e728f0c08204cde92795d081c3fc3c3405feced63b36bf4e998",
    "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/salidas_evaluacion/JAVA/AwesomeMusic/4_codigo_final.puml": "fd3a9ca6fbe0e0e3368cb505e40aa78be3386a8c6a08d236fed4d5c5b87501f6",
    "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/salidas_evaluacion/JAVA/AwesomeMusic/reporte_de_errores_fase3.json": "8b3382f1dcd46054bded0284a06ef313fd3dd07ffac45e2c15e4c049e48206a0",
    "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/R2ABench/Dataset/E-R2A/JAVA/AwesomeMusic/checked_srs.md": "00537e4ea559b60273b5b9b2e237d331d0ad6c06e3d988a7f358461127ebb3e6"
  }
}
```


## Tabla comparativa

| # | Lenguaje | Proyecto | Estado operativo | \|R\| entrada | \|R_A\| | \|C\| | \|K\| | Cobertura(R_A) | Revisión estructural | Render SVG | Nodos GT | Relaciones GT | \|C\|/Nodos GT | \|K\|/Rel. GT |
|---:|---|---|---|---:|---:|---:|---:|---:|:---:|:---:|---:|---:|---:|---:|
| 1 | JAVA | AwesomeMusic | Rechazado F3 | 12 | — | — | — | — | Conforme (archivo histórico) | — | 36 | 2 | — | — |
| | | **Promedio** | | 12 | — | — | — | — | | | 36 | 2 | — | — |


## Estadísticas descriptivas

| Métrica | n | Media | Mediana | Mín. | Máx. |
|---|---:|---:|---:|---:|---:|
| \|R_A\| (requisitos del modelo) | 0 | — | — | — | — |
| \|C\| (componentes generados) | 0 | — | — | — | — |
| \|K\| (conectores generados) | 0 | — | — | — | — |
| Cobertura(R_A) % | 0 | — | — | — | — |
| Nodos GT | 1 | 36.0 | 36.0 | 36.0 | 36.0 |
| Relaciones GT | 1 | 2.0 | 2.0 | 2.0 | 2.0 |
| \|C\| / Nodos GT | 0 | — | — | — | — |
| \|K\| / Relaciones GT | 0 | — | — | — | — |

## Desglose del Ground Truth (`AD/ad.puml`)

| Proyecto | `rectangle` | `component` | `database` | `package` | `node` | `interface` | **Nodos** | `-->` | `..>` | `--` | `..` | **Relaciones** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| AwesomeMusic | 33 | 0 | 2 | 1 | 0 | 0 | **36** | 2 | 0 | 0 | 0 | **2** |
| **Promedio** | 33.0 | 0.0 | 2.0 | 1.0 | 0.0 | 0.0 | 36.0 | 2.0 | 0.0 | 0.0 | 0.0 | 2.0 |

## Incidencias

- **JAVA/AwesomeMusic** (Rechazado F3):
  - El id de requisito 'AwesomeMusic-R008' está duplicado en requirements.
  - ambiguous: rechazo y artefactos posteriores sin manifiesto de intento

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
