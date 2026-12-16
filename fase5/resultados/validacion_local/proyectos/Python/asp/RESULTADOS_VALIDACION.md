# Resultados de validación: 1 proyecto E-R2A

Generado por `fase5_reporte_validacion.py` el 2026-11-17 14:45 (America/Lima).

## Resumen

- Proyectos E-R2A evaluados: **1**
- Modelos aceptados en la fase 3 (`3_modelo_validado.json`): **1/1**
- Modelos con Cobertura(R_A) = 100 %: **1/1**
- Salidas elegibles conformes a gramática local: **1/1**
- Archivos históricos inspeccionados por separado: **0**
- PlantUML renderizados a SVG: **1/1**
- Proyectos con F3, conservación, gramática y fidelidad aprobados: **0/1**
- Renderizador: `/usr/bin/plantuml`

Unidad: carpeta de proyecto; no hay identificadores de intento en estas salidas.
Hashes identifican contenido, no demuestran procedencia común.

| Proyecto | F2/F3 | Conservación | Gramática local | Fidelidad | Motor/sintaxis | Render | Referencia | L1 | L2 |
|---|---|---|---|---|---|---|---|---|---|
| Python/asp | passed | failed | passed | passed | passed | passed | passed | not_run | not_run |

Total carpetas: 1; elegibles tras F3: 1.
- prior: passed 1/1 totales; evaluados 1/1; estados {'passed': 1}.
- requirements: passed 0/1 totales; evaluados 1/1; estados {'failed': 1}.
- grammar: passed 1/1 totales; evaluados 1/1; estados {'passed': 1}.
- fidelity: passed 1/1 totales; evaluados 1/1; estados {'passed': 1}.
- syntax: passed 1/1 totales; evaluados 1/1; estados {'passed': 1}.
- render: passed 1/1 totales; evaluados 1/1; estados {'passed': 1}.
- reference: passed 1/1 totales; evaluados 1/1; estados {'passed': 1}.
- l1: passed 0/1 totales; evaluados 0/1; estados {'not_run': 1}.
- l2: passed 0/1 totales; evaluados 0/1; estados {'not_run': 1}.

### Diferencias y evidencias por proyecto

#### Python/asp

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
      "comp-achievement-service": "compachievementservice",
      "comp-analytics-service": "companalyticsservice",
      "comp-api-gateway": "compapigateway",
      "comp-backup-management-system": "compbackupmanagementsystem",
      "comp-data-ingestion-pipeline": "compdataingestionpipeline",
      "comp-hybrid-storage-engine": "comphybridstorageengine",
      "comp-institution-service": "compinstitutionservice",
      "comp-interaction-service": "compinteractionservice",
      "comp-misconduct-detection-service": "compmisconductdetectionservice",
      "comp-nlp-search-engine": "compnlpsearchengine",
      "comp-recommendation-service": "comprecommendationservice",
      "comp-search-conversational-service": "compsearchconversationalservice",
      "comp-user-management": "compusermanagement"
    },
    "status": "passed"
  },
  "requirements": {
    "status": "failed",
    "missing_requirements": [],
    "unexpected_requirements": [],
    "modified_requirements": [
      {
        "id": "asp-R001",
        "expected": "The system shall allow users to register accounts with basic personal information and log in using account credentials; allow logged-in regular users to submit scholar certification information for administrator approval before receiving scholar permissions; allow scholars to edit their nickname, email address, and institutional affiliation; and display scholars' basic information, academic achievements, and cooperation networks.",
        "observed": "User registration, scholar certification, profile editing, and display of achievements and cooperation networks."
      },
      {
        "id": "asp-R002",
        "expected": "The system shall retrieve literature across dimensions including keywords, disciplines, institutions, and authors; support natural-language and multi-turn conversational search using semantic error correction and cross-language term mapping, with multilingual results and translation support for Chinese, English, Japanese, and German literature; and allow users to filter results and sort them by relevance, citation count, and publication time.",
        "observed": "Literature retrieval across multiple dimensions, conversational/natural-language search, semantic correction, multilingual support, filtering, and sorting."
      },
      {
        "id": "asp-R003",
        "expected": "The system shall support academic interaction through user comments on achievement pages that are publicly displayed after review and approval, questions from regular users and scholars to authors on literature detail pages, point-to-point private messaging after both participants pass two-way identity verification, following scholars, collaborative annotations, and sharing analysis reports.",
        "observed": "Academic interaction including moderated comments, Q&A, encrypted 1-to-1 private messaging with mutual verification, following, annotations, and sharing."
      },
      {
        "id": "asp-R004",
        "expected": "The system shall manage academic achievements through dynamically constructed multi-level academic field classifications, scholar claims with verification of the association between claimant identity and achievement and binding of confirmed achievements to scholars, and claim appeals handled through system preliminary review, expert review, and management final review.",
        "observed": "Academic achievement management, hierarchical field classification, claim verification, and multi-stage claim appeal workflow."
      },
      {
        "id": "asp-R005",
        "expected": "The system shall support applications to join or create research institutions, review by institutional or system administrators, and dynamic management of a three-level university, institute, and laboratory relationship tree.",
        "observed": "Institution membership and creation workflows, administrative review, and three-level institution hierarchy (university, institute, laboratory)."
      },
      {
        "id": "asp-R006",
        "expected": "The system shall periodically collect scholar profiles and literature from public databases through web crawlers and APIs, standardize, deduplicate, and structure the collected data, synchronize incremental academic achievement updates daily, and periodically generate research hotspot analysis reports and influence profiles from the collected academic data.",
        "observed": "Periodic data collection via crawlers/APIs, deduplication/cleaning, daily incremental sync, hotspot analysis, and influence profiles."
      },
      {
        "id": "asp-R007",
        "expected": "The system shall use user profiles to personalize content recommendations and literature presentation and recommend promising researchers from other disciplines when repeated same-field searches trigger diversity rules.",
        "observed": "Personalized content and literature recommendations, including interdisciplinary diversity rules."
      },
      {
        "id": "asp-R008",
        "expected": "The system shall protect access to and disclosure of academic data by requiring institutional administrator authorization to view unpublished achievements, delaying disclosure of sensitive information such as influence rankings for three months, protecting private messaging through an encrypted communication channel, and protecting sensitive user and academic achievement data using AES-256 encryption.",
        "observed": "Access control for unpublished works, 3-month delayed disclosure for sensitive rankings, encrypted messaging, and AES-256 data protection."
      },
      {
        "id": "asp-R009",
        "expected": "The system shall provide persistent hybrid storage for relational and unstructured data, including literature entries and user behavior logs, with daily full backups and hourly incremental backups retained for 30 days.",
        "observed": "Persistent hybrid storage for relational and unstructured data, with daily full and hourly incremental backups kept for 30 days."
      },
      {
        "id": "asp-R010",
        "expected": "The system shall provide academic misconduct detection mechanisms including draft plagiarism checking and blacklist filtering.",
        "observed": "Academic misconduct detection via draft plagiarism checking and blacklist filtering."
      },
      {
        "id": "asp-R011",
        "expected": "The system shall separate user-facing business logic in an application layer, shared academic services in a support layer called by the application layer, and underlying computing, data acquisition, and persistence in an infrastructure layer.",
        "observed": "Three-tier architecture separating application layer, support services layer, and infrastructure layer."
      }
    ],
    "input_count": 11,
    "candidate_count": 11,
    "declared_coverage": {
      "universe": "R_A = IDs del candidato (contrato actual F3)",
      "numerator": 11,
      "denominator": 11,
      "percent": 100.0,
      "zero_policy": "undefined (null)"
    }
  },
  "engine": {
    "version": {
      "command": [
        "/usr/bin/plantuml",
        "-version"
      ],
      "returncode": 0,
      "stdout": "PlantUML version 1.2020.02 (Sun Mar 01 05:22:07 PET 2020)\n(GPL source distribution)\nJava Runtime: OpenJDK Runtime Environment\nJVM: OpenJDK 64-Bit Server VM\nJava Version: 21.0.12.1+1-1-24.04.4-Ubuntu\nOperating System: Linux\nDefault Encoding: UTF-8\nLanguage: es\nCountry: PE\nMachine: pop-os\nPLANTUML_LIMIT_SIZE: 4096\nProcessors: 8\nMax Memory: 6,257,901,568\nTotal Memory: 398,458,880\nFree Memory: 390,264,808\nUsed Memory: 8,194,072\nThread Active Count: 1\n\nThe environment variable GRAPHVIZ_DOT has not been set\nDot executable is /usr/bin/dot\nDot version: dot - graphviz version 2.43.0 (0)\nInstallation seems OK. File generation OK\n",
      "stderr": "",
      "timeout_seconds": 120,
      "timed_out": false,
      "environment_overrides": {
        "DISPLAY": ""
      },
      "status": "passed",
      "cause": null,
      "duration_seconds": 0.21926722899979723
    },
    "capabilities": {
      "command": [
        "/usr/bin/plantuml",
        "-help"
      ],
      "returncode": 0,
      "stdout": "Usage: java -jar plantuml.jar [options] -gui\n\t(to execute the GUI)\n    or java -jar plantuml.jar [options] [file/dir] [file/dir] [file/dir]\n\t(to process files or directories)\n\nYou can use the following wildcards in files/dirs:\n\t*\tmeans any characters but '/'\n\t?\tone and only one character but '/'\n\t**\tmeans any characters (used to recurse through directories)\n\nwhere options include:\n    -gui\t\tTo run the graphical user interface\n    -tpng\t\tTo generate images using PNG format (default)\n    -tsvg\t\tTo generate images using SVG format\n    -teps\t\tTo generate images using EPS format\n    -tpdf\t\tTo generate images using PDF format\n    -tvdx\t\tTo generate images using VDX format\n    -txmi\t\tTo generate XMI file for class diagram\n    -tscxml\t\tTo generate SCXML file for state diagram\n    -thtml\t\tTo generate HTML file for class diagram\n    -ttxt\t\tTo generate images with ASCII art\n    -tutxt\t\tTo generate images with ASCII art using Unicode characters\n    -tlatex\t\tTo generate images using LaTeX/Tikz format\n    -tlatex:nopreamble\tTo generate images using LaTeX/Tikz format without preamble\n    -o[utput] \"dir\"\tTo generate images in the specified directory\n    -DVAR1=value\tTo set a preprocessing variable as if '!define VAR1 value' were used\n    -Sparam1=value\tTo set a skin parameter as if 'skinparam param1 value' were used\n    -r[ecurse]\t\trecurse through directories\n    -I/path/to/file\tTo include file as if '!include file' were used\n    -I/path/to/*.puml\tTo include files with pattern\n    -charset xxx\tTo use a specific charset (default is UTF-8)\n    -e[x]clude pattern\tTo exclude files that match the provided pattern\n    -metadata\t\tTo retrieve PlantUML sources from PNG images\n    -nometadata\t\tTo NOT export metadata in PNG/SVG generated files\n    -checkmetadata\t\tSkip PNG files that don't need to be regenerated\n    -version\t\tTo display information about PlantUML and Java versions\n    -checkversion\tTo check if a newer version is available for download\n    -v[erbose]\t\tTo have log information\n    -quiet\t\tTo NOT print error message into the console\n    -debugsvek\t\tTo generate intermediate svek files\n    -h[elp]\t\tTo display this help message\n    -testdot\t\tTo test the installation of graphviz\n    -graphvizdot \"exe\"\tTo specify dot executable\n    -p[ipe]\t\tTo use stdin for PlantUML source and stdout for PNG/SVG/EPS generation\n    -encodesprite 4|8|16[z] \"file\"\tTo encode a sprite at gray level (z for compression) from an image\n    -computeurl|-encodeurl\tTo compute the encoded URL of a PlantUML source file\n    -decodeurl\t\tTo retrieve the PlantUML source from an encoded URL\n    -syntax\t\tTo report any syntax error from standard input without generating images\n    -language\t\tTo print the list of PlantUML keywords\n    -checkonly\t\tTo check the syntax of files without generating images\n    -failfast\t\tTo stop processing as soon as a syntax error in diagram occurs\n    -failfast2\t\tTo do a first syntax check before processing files, to fail even faster\n    -pattern\t\tTo print the list of Regular Expression used by PlantUML\n    -duration\t\tTo print the duration of complete diagrams processing\n    -nbthread N\t\tTo use (N) threads for processing\n    -nbthread auto\tTo use 8 threads for processing\n    -timeout N\t\tProcessing timeout in (N) seconds. Defaults to 15 minutes (900 seconds).\n    -author[s]\t\tTo print information about PlantUML authors\n    -overwrite\t\tTo allow to overwrite read only files\n    -printfonts\t\tTo print fonts available on your system\n    -enablestats\tTo enable statistics computation\n    -disablestats\tTo disable statistics computation (default)\n    -htmlstats\t\tTo output general statistics in file plantuml-stats.html\n    -xmlstats\t\tTo output general statistics in file plantuml-stats.xml\n    -realtimestats\tTo generate statistics on the fly rather than at the end\n    -loopstats\t\tTo continuously print statistics about usage\n    -splash\t\tTo display a splash screen with some progress bar\n    -progress\t\tTo display a textual progress bar in console\n    -pipeimageindex N\tTo generate the Nth image with pipe option\n    -stdlib\t\tTo print standard library info\n    -extractstdlib\tTo extract PlantUML Standard Library into stdlib folder\n    -filename \"example.puml\"\tTo override %filename% variable\n    -preproc\t\tTo output preprocessor text of diagrams\n    -cypher\t\tTo cypher texts of diagrams so that you can share them\n\nIf needed, you can setup the environment variable GRAPHVIZ_DOT.\n",
      "stderr": "",
      "timeout_seconds": 120,
      "timed_out": false,
      "environment_overrides": {
        "DISPLAY": ""
      },
      "status": "passed",
      "cause": null,
      "duration_seconds": 0.12591759799988722
    },
    "syntax": {
      "command": [
        "/usr/bin/plantuml",
        "-charset",
        "UTF-8",
        "-checkonly",
        "/tmp/tesis_m2t_sypi_qv8/candidate.puml"
      ],
      "returncode": 0,
      "stdout": "",
      "stderr": "",
      "timeout_seconds": 120,
      "timed_out": false,
      "environment_overrides": {
        "DISPLAY": ""
      },
      "status": "passed",
      "cause": null,
      "duration_seconds": 1.1806095980000464
    },
    "render": {
      "command": [
        "/usr/bin/plantuml",
        "-charset",
        "UTF-8",
        "-tsvg",
        "/tmp/tesis_m2t_sypi_qv8/candidate.puml"
      ],
      "returncode": 0,
      "stdout": "",
      "stderr": "",
      "timeout_seconds": 120,
      "timed_out": false,
      "environment_overrides": {
        "DISPLAY": ""
      },
      "status": "passed",
      "cause": null,
      "duration_seconds": 2.9877331810002943,
      "artifact_sha256": "cbcbf80cd7cb724521e35f44f11f5a98f8af324e46ccc09f33dff0b69f801215",
      "artifact": "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/fase5/resultados/validacion_local/proyectos/Python/asp/evidencias_fase5/2026-11-17_14-45-22_378578/Python_asp_2026-11-17_14-45-30_233231.svg"
    }
  },
  "l1": {
    "status": "not_run",
    "reason": "L1 requiere --l1-cache-root o --juez-l1."
  },
  "l2": {
    "status": "not_run",
    "reason": "L2 requiere --juez-l2 y un juez configurado."
  },
  "hashes": {
    "R2ABench/Dataset/E-R2A/Python/asp/req_final.jsonl": "681adf82534eb20d1e5da4bc467495d77971b1343b77ed08edb255c5cbe60b76",
    "R2ABench/Dataset/E-R2A/Python/asp/AD/ad.puml": "bac1c0eba3780568aa69be42178258b262f1d9d5fb238fcae4890efc17ba6a3f",
    "salidas_evaluacion/Python/asp/3_modelo_validado.json": "3b7b1f4b356beb5cfb615d99c17aeacc9cc3b115b4307034d099499b8ec47571",
    "salidas_evaluacion/Python/asp/4_codigo_final.puml": "d0c1d2d85d1b04187da2554f11ec74d40237afd81f7c1710f56cb4e9da72649a"
  }
}
```


## Tabla comparativa

| # | Lenguaje | Proyecto | Estado operativo | \|R\| entrada | \|R_A\| | \|C\| | \|K\| | Cobertura(R_A) | Revisión estructural | Render SVG | Nodos GT | Relaciones GT | \|C\|/Nodos GT | \|K\|/Rel. GT |
|---:|---|---|---|---:|---:|---:|---:|---:|:---:|:---:|---:|---:|---:|---:|
| 1 | Python | asp | F3 aceptado | 11 | 11 | 13 | 14 | 100.0 % | Conforme | Satisfactorio | 24 | 28 | 0.54 | 0.50 |
| | | **Promedio** | | 11 | 11 | 13 | 14 | 100.0 % | | | 24 | 28 | 0.54 | 0.50 |


## Estadísticas descriptivas

| Métrica | n | Media | Mediana | Mín. | Máx. |
|---|---:|---:|---:|---:|---:|
| \|R_A\| (requisitos del modelo) | 1 | 11.0 | 11.0 | 11.0 | 11.0 |
| \|C\| (componentes generados) | 1 | 13.0 | 13.0 | 13.0 | 13.0 |
| \|K\| (conectores generados) | 1 | 14.0 | 14.0 | 14.0 | 14.0 |
| Cobertura(R_A) % | 1 | 100.0 | 100.0 | 100.0 | 100.0 |
| Nodos GT | 1 | 24.0 | 24.0 | 24.0 | 24.0 |
| Relaciones GT | 1 | 28.0 | 28.0 | 28.0 | 28.0 |
| \|C\| / Nodos GT | 1 | 0.54 | 0.54 | 0.54 | 0.54 |
| \|K\| / Relaciones GT | 1 | 0.50 | 0.50 | 0.50 | 0.50 |

## Desglose del Ground Truth (`AD/ad.puml`)

| Proyecto | `rectangle` | `component` | `database` | `package` | `node` | `interface` | **Nodos** | `-->` | `..>` | `--` | `..` | **Relaciones** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| asp | 7 | 14 | 3 | 0 | 0 | 0 | **24** | 28 | 0 | 0 | 0 | **28** |
| **Promedio** | 7.0 | 14.0 | 3.0 | 0.0 | 0.0 | 0.0 | 24.0 | 28.0 | 0.0 | 0.0 | 0.0 | 28.0 |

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
