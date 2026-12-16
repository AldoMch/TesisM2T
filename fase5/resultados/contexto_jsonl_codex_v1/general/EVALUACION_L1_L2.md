# Resultados de validación: 2 proyectos E-R2A

Generado por `fase5_reporte_validacion.py` el 2026-11-24 07:08 (America/Lima).

## Resumen

- Proyectos E-R2A evaluados: **2**
- Modelos aceptados en la fase 3 (`3_modelo_validado.json`): **2/2**
- Modelos con Cobertura(R_A) = 100 %: **2/2**
- Salidas elegibles conformes a gramática local: **2/2**
- Archivos históricos inspeccionados por separado: **0**
- PlantUML renderizados a SVG: **2/2**
- Proyectos con F3, conservación, gramática y fidelidad aprobados: **2/2**
- Renderizador: `/usr/bin/plantuml`

Unidad: carpeta de proyecto; no hay identificadores de intento en estas salidas.
Hashes identifican contenido, no demuestran procedencia común.

| Proyecto | F2/F3 | Conservación | Gramática local | Fidelidad | Motor/sintaxis | Render | Referencia | L1 | L2 |
|---|---|---|---|---|---|---|---|---|---|
| JAVA/ModelSharePlatform | passed | passed | passed | passed | passed | passed | passed | passed | passed |
| JAVA/SmartRecipe | passed | passed | passed | passed | passed | passed | passed | passed | passed |

Total carpetas: 2; elegibles tras F3: 2.
- prior: passed 2/2 totales; evaluados 2/2; estados {'passed': 2}.
- requirements: passed 2/2 totales; evaluados 2/2; estados {'passed': 2}.
- grammar: passed 2/2 totales; evaluados 2/2; estados {'passed': 2}.
- fidelity: passed 2/2 totales; evaluados 2/2; estados {'passed': 2}.
- syntax: passed 2/2 totales; evaluados 2/2; estados {'passed': 2}.
- render: passed 2/2 totales; evaluados 2/2; estados {'passed': 2}.
- reference: passed 2/2 totales; evaluados 2/2; estados {'passed': 2}.
- l1: passed 2/2 totales; evaluados 2/2; estados {'passed': 2}.
- l2: passed 2/2 totales; evaluados 2/2; estados {'passed': 2}.

### Diferencias y evidencias por proyecto

#### JAVA/ModelSharePlatform

Procedencia: unverified: sin manifiesto de intento. ID de ejecución: desconocido. Formato: enriquecido.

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
      "CMP_01": "CMP01",
      "CMP_02": "CMP02",
      "CMP_03": "CMP03",
      "CMP_04": "CMP04",
      "CMP_05": "CMP05",
      "CMP_06": "CMP06",
      "CMP_07": "CMP07",
      "CMP_08": "CMP08",
      "CMP_09": "CMP09",
      "CMP_10": "CMP10",
      "CMP_11": "CMP11",
      "CMP_12": "CMP12",
      "CMP_13": "CMP13",
      "CMP_14": "CMP14",
      "CMP_15": "CMP15",
      "CMP_16": "CMP16",
      "CMP_17": "CMP17",
      "CMP_18": "CMP18",
      "CMP_19": "CMP19",
      "CMP_20": "CMP20",
      "CMP_21": "CMP21",
      "CMP_22": "CMP22"
    },
    "status": "passed",
    "annotations": {
      "layers_match": true,
      "component_layers_match": true,
      "responsibilities_and_traces_match": true,
      "source_errors": [],
      "status": "passed"
    }
  },
  "requirements": {
    "status": "passed",
    "missing_requirements": [],
    "unexpected_requirements": [],
    "modified_requirements": [],
    "input_count": 20,
    "candidate_count": 20,
    "declared_coverage": {
      "universe": "R_A = IDs del candidato (contrato actual F3)",
      "numerator": 20,
      "denominator": 20,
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
      "stdout": "PlantUML version 1.2020.02 (Sun Mar 01 05:22:07 PET 2020)\n(GPL source distribution)\nJava Runtime: OpenJDK Runtime Environment\nJVM: OpenJDK 64-Bit Server VM\nJava Version: 21.0.12.1+1-1-24.04.4-Ubuntu\nOperating System: Linux\nDefault Encoding: UTF-8\nLanguage: en\nCountry: null\nMachine: pop-os\nPLANTUML_LIMIT_SIZE: 4096\nProcessors: 8\nMax Memory: 6,257,901,568\nTotal Memory: 398,458,880\nFree Memory: 390,249,888\nUsed Memory: 8,208,992\nThread Active Count: 1\n\nThe environment variable GRAPHVIZ_DOT has not been set\nDot executable is /usr/bin/dot\nDot version: dot - graphviz version 2.43.0 (0)\nInstallation seems OK. File generation OK\n",
      "stderr": "",
      "timeout_seconds": 120,
      "timed_out": false,
      "environment_overrides": {
        "DISPLAY": ""
      },
      "status": "passed",
      "cause": null,
      "duration_seconds": 0.4926614870000776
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
      "duration_seconds": 0.13371975799964275
    },
    "syntax": {
      "command": [
        "/usr/bin/plantuml",
        "-charset",
        "UTF-8",
        "-checkonly",
        "/tmp/tesis_m2t_pe9758_w/candidate.puml"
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
      "duration_seconds": 1.059865315000934
    },
    "render": {
      "command": [
        "/usr/bin/plantuml",
        "-charset",
        "UTF-8",
        "-tsvg",
        "/tmp/tesis_m2t_pe9758_w/candidate.puml"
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
      "duration_seconds": 2.3262383509991196,
      "artifact_sha256": "30238f23eb0757bc21290191bbadc36461a5677d567d57d5bda7ea004fa58399",
      "artifact": "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/fase5/resultados/contexto_jsonl_codex_v1/proyectos/JAVA/ModelSharePlatform/evidencias_fase5/JAVA_ModelSharePlatform_2026-11-24_07-08-17_760978.svg"
    }
  },
  "l1": {
    "status": "passed",
    "metric_variant": "l1-hierarchy-offline-v1",
    "metrics": {
      "l1_metric_version": "l1-hierarchy-offline-v1",
      "l1_status": "completed",
      "l1_reference_node_count": 14,
      "l1_predicted_node_count": 22,
      "l1_reference_edge_count": 2,
      "l1_predicted_edge_count": 42,
      "l1_node_coverage": 1.0,
      "l1_gen_precision": 0.772727,
      "l1_edge_precision": 0.184211,
      "l1_edge_recall": 0.5,
      "l1_edge_f1": 0.269231,
      "l1_boundary_accuracy": 1.0,
      "l1_matched_group_count": 13,
      "l1_structural_similarity": 58.426966,
      "l1_structural_discrepancy": 37,
      "l1_structural_denominator": 89,
      "l1_unmatched_reference_node_count": 0,
      "l1_unmatched_predicted_node_count": 5,
      "l1_matched_node_count": 17,
      "l1_layer_disagreement_count": 0,
      "l1_unmatched_reference_edge_count": 1,
      "l1_unmatched_predicted_edge_count": 31,
      "l1_comparable_reference_edge_count": 2,
      "l1_comparable_predicted_edge_count": 38,
      "l1_covered_reference_edge_count": 1,
      "l1_supported_predicted_edge_count": 7,
      "l1_excluded_internal_reference_edge_count": 0,
      "l1_excluded_internal_predicted_edge_count": 4,
      "l1_reference_grouping_node_count": 4,
      "l1_reference_container_edge_count": 2,
      "l1_reference_undirected_edge_count": 0,
      "l1_reference_duplicate_edge_count": 0,
      "l1_reference_layout_edge_count": 0,
      "l1_predicted_grouping_node_count": 5,
      "l1_predicted_container_edge_count": 0,
      "l1_predicted_undirected_edge_count": 0,
      "l1_predicted_duplicate_edge_count": 0,
      "l1_predicted_layout_edge_count": 0,
      "l1_alignment_metric_version": "l1-correspondence-v2",
      "l1_reference_graph_node_count": 18,
      "l1_reference_unanchored_edge_count": 0,
      "l1_reference_included_container_edge_count": 2,
      "l1_predicted_graph_node_count": 27,
      "l1_predicted_unanchored_edge_count": 23,
      "l1_predicted_included_container_edge_count": 0,
      "l1_god_ratio": 0.045455
    },
    "edge_audit": {
      "precision": 0.18421052631578946,
      "recall": 0.5,
      "f1": 0.2692307692307692,
      "reference_edges": [
        [
          "Browser / Client Layer::Frontend Interface\\n(Bootstrap-Vue)",
          "Server Layer\\n(Spring Boot)::Core Modules"
        ],
        [
          "Server Layer\\n(Spring Boot)::Core Modules",
          "Global::Database Layer\\n(MySQL)"
        ]
      ],
      "predicted_edges": [
        [
          "application::Interfaz de aplicación",
          "application::Servicio de administración"
        ],
        [
          "application::Interfaz de aplicación",
          "business::Servicio de blogs"
        ],
        [
          "application::Interfaz de aplicación",
          "business::Servicio de catálogo de modelos"
        ],
        [
          "application::Interfaz de aplicación",
          "business::Servicio de compra de modelos"
        ],
        [
          "application::Interfaz de aplicación",
          "business::Servicio de conjuntos de datos"
        ],
        [
          "application::Interfaz de aplicación",
          "business::Servicio de cuentas"
        ],
        [
          "application::Interfaz de aplicación",
          "business::Servicio de ejecución de modelos"
        ],
        [
          "application::Interfaz de aplicación",
          "business::Servicio de preguntas y respuestas"
        ],
        [
          "application::Interfaz de aplicación",
          "business::Servicio de recomendaciones"
        ],
        [
          "application::Interfaz de aplicación",
          "business::Servicio de seguimiento"
        ],
        [
          "application::Servicio de administración",
          "business::Servicio de blogs"
        ],
        [
          "application::Servicio de administración",
          "business::Servicio de catálogo de modelos"
        ],
        [
          "application::Servicio de administración",
          "business::Servicio de conjuntos de datos"
        ],
        [
          "application::Servicio de administración",
          "business::Servicio de cuentas"
        ],
        [
          "application::Servicio de administración",
          "business::Servicio de preguntas y respuestas"
        ],
        [
          "application::Servicio de sincronización",
          "presentation::Interfaz web"
        ],
        [
          "business::Servicio de blogs",
          "application::Servicio de sincronización"
        ],
        [
          "business::Servicio de blogs",
          "data::Repositorio de publicaciones"
        ],
        [
          "business::Servicio de catálogo de modelos",
          "application::Servicio de sincronización"
        ],
        [
          "business::Servicio de catálogo de modelos",
          "data::Repositorio de modelos"
        ],
        [
          "business::Servicio de compra de modelos",
          "application::Servicio de sincronización"
        ],
        [
          "business::Servicio de compra de modelos",
          "data::Repositorio de compras"
        ],
        [
          "business::Servicio de conjuntos de datos",
          "application::Servicio de sincronización"
        ],
        [
          "business::Servicio de conjuntos de datos",
          "data::Repositorio de conjuntos de datos"
        ],
        [
          "business::Servicio de cuentas",
          "application::Servicio de sincronización"
        ],
        [
          "business::Servicio de cuentas",
          "data::Repositorio de cuentas"
        ],
        [
          "business::Servicio de ejecución de modelos",
          "business::Servicio de conjuntos de datos"
        ],
        [
          "business::Servicio de preguntas y respuestas",
          "application::Servicio de sincronización"
        ],
        [
          "business::Servicio de preguntas y respuestas",
          "data::Repositorio de publicaciones"
        ],
        [
          "business::Servicio de recomendaciones",
          "business::Servicio de cuentas"
        ],
        [
          "business::Servicio de recomendaciones",
          "data::Repositorio de historial de navegación"
        ],
        [
          "business::Servicio de seguimiento",
          "application::Servicio de sincronización"
        ],
        [
          "business::Servicio de seguimiento",
          "business::Servicio de cuentas"
        ],
        [
          "business::Servicio de seguimiento",
          "data::Repositorio de seguimiento"
        ],
        [
          "operations::Recuperación operativa",
          "application::Interfaz de aplicación"
        ],
        [
          "operations::Supervisión operativa",
          "application::Interfaz de aplicación"
        ],
        [
          "operations::Supervisión operativa",
          "operations::Recuperación operativa"
        ],
        [
          "presentation::Interfaz web",
          "application::Interfaz de aplicación"
        ]
      ],
      "covered_reference_edges": [
        [
          "Server Layer\\n(Spring Boot)::Core Modules",
          "Global::Database Layer\\n(MySQL)"
        ]
      ],
      "supported_predicted_edges": [
        [
          "business::Servicio de blogs",
          "data::Repositorio de publicaciones"
        ],
        [
          "business::Servicio de catálogo de modelos",
          "data::Repositorio de modelos"
        ],
        [
          "business::Servicio de compra de modelos",
          "data::Repositorio de compras"
        ],
        [
          "business::Servicio de conjuntos de datos",
          "data::Repositorio de conjuntos de datos"
        ],
        [
          "business::Servicio de cuentas",
          "data::Repositorio de cuentas"
        ],
        [
          "business::Servicio de preguntas y respuestas",
          "data::Repositorio de publicaciones"
        ],
        [
          "business::Servicio de seguimiento",
          "data::Repositorio de seguimiento"
        ]
      ],
      "unmatched_reference_edges": [
        [
          "Browser / Client Layer::Frontend Interface\\n(Bootstrap-Vue)",
          "Server Layer\\n(Spring Boot)::Core Modules"
        ]
      ],
      "unmatched_predicted_edges": [
        [
          "application::Interfaz de aplicación",
          "application::Servicio de administración"
        ],
        [
          "application::Interfaz de aplicación",
          "business::Servicio de blogs"
        ],
        [
          "application::Interfaz de aplicación",
          "business::Servicio de catálogo de modelos"
        ],
        [
          "application::Interfaz de aplicación",
          "business::Servicio de compra de modelos"
        ],
        [
          "application::Interfaz de aplicación",
          "business::Servicio de conjuntos de datos"
        ],
        [
          "application::Interfaz de aplicación",
          "business::Servicio de cuentas"
        ],
        [
          "application::Interfaz de aplicación",
          "business::Servicio de ejecución de modelos"
        ],
        [
          "application::Interfaz de aplicación",
          "business::Servicio de preguntas y respuestas"
        ],
        [
          "application::Interfaz de aplicación",
          "business::Servicio de recomendaciones"
        ],
        [
          "application::Interfaz de aplicación",
          "business::Servicio de seguimiento"
        ],
        [
          "application::Servicio de administración",
          "business::Servicio de blogs"
        ],
        [
          "application::Servicio de administración",
          "business::Servicio de catálogo de modelos"
        ],
        [
          "application::Servicio de administración",
          "business::Servicio de conjuntos de datos"
        ],
        [
          "application::Servicio de administración",
          "business::Servicio de cuentas"
        ],
        [
          "application::Servicio de administración",
          "business::Servicio de preguntas y respuestas"
        ],
        [
          "application::Servicio de sincronización",
          "presentation::Interfaz web"
        ],
        [
          "business::Servicio de blogs",
          "application::Servicio de sincronización"
        ],
        [
          "business::Servicio de catálogo de modelos",
          "application::Servicio de sincronización"
        ],
        [
          "business::Servicio de compra de modelos",
          "application::Servicio de sincronización"
        ],
        [
          "business::Servicio de conjuntos de datos",
          "application::Servicio de sincronización"
        ],
        [
          "business::Servicio de cuentas",
          "application::Servicio de sincronización"
        ],
        [
          "business::Servicio de ejecución de modelos",
          "business::Servicio de conjuntos de datos"
        ],
        [
          "business::Servicio de preguntas y respuestas",
          "application::Servicio de sincronización"
        ],
        [
          "business::Servicio de recomendaciones",
          "business::Servicio de cuentas"
        ],
        [
          "business::Servicio de recomendaciones",
          "data::Repositorio de historial de navegación"
        ],
        [
          "business::Servicio de seguimiento",
          "application::Servicio de sincronización"
        ],
        [
          "business::Servicio de seguimiento",
          "business::Servicio de cuentas"
        ],
        [
          "operations::Recuperación operativa",
          "application::Interfaz de aplicación"
        ],
        [
          "operations::Supervisión operativa",
          "application::Interfaz de aplicación"
        ],
        [
          "operations::Supervisión operativa",
          "operations::Recuperación operativa"
        ],
        [
          "presentation::Interfaz web",
          "application::Interfaz de aplicación"
        ]
      ],
      "internal_reference_edges": [],
      "internal_predicted_edges": [
        [
          "business::Servicio de compra de modelos",
          "business::Servicio de catálogo de modelos"
        ],
        [
          "business::Servicio de ejecución de modelos",
          "business::Servicio de catálogo de modelos"
        ],
        [
          "business::Servicio de ejecución de modelos",
          "business::Servicio de compra de modelos"
        ],
        [
          "business::Servicio de recomendaciones",
          "business::Servicio de catálogo de modelos"
        ]
      ],
      "reference_witnesses": [
        {
          "edge_index": 1,
          "counterpart_index": 25,
          "source_group": 6,
          "target_group": 5
        }
      ],
      "predicted_witnesses": [
        {
          "edge_index": 17,
          "counterpart_index": 1,
          "source_group": 8,
          "target_group": 1
        },
        {
          "edge_index": 19,
          "counterpart_index": 1,
          "source_group": 11,
          "target_group": 4
        },
        {
          "edge_index": 21,
          "counterpart_index": 1,
          "source_group": 11,
          "target_group": 4
        },
        {
          "edge_index": 23,
          "counterpart_index": 1,
          "source_group": 9,
          "target_group": 2
        },
        {
          "edge_index": 25,
          "counterpart_index": 1,
          "source_group": 6,
          "target_group": 5
        },
        {
          "edge_index": 28,
          "counterpart_index": 1,
          "source_group": 12,
          "target_group": 1
        },
        {
          "edge_index": 33,
          "counterpart_index": 1,
          "source_group": 10,
          "target_group": 3
        }
      ],
      "reference_endpoint_anchors": {
        "Browser / Client Layer::Frontend Interface\\n(Bootstrap-Vue)": [
          0
        ],
        "Database Layer\\n(MySQL)::Blog Data": [
          1
        ],
        "Database Layer\\n(MySQL)::Dataset Data": [
          2
        ],
        "Database Layer\\n(MySQL)::Following Data": [
          3
        ],
        "Database Layer\\n(MySQL)::Model Data": [
          4
        ],
        "Database Layer\\n(MySQL)::Q&A Community Data": [
          1
        ],
        "Database Layer\\n(MySQL)::User Data": [
          5
        ],
        "Global::Browser / Client Layer": [
          0
        ],
        "Global::Database Layer\\n(MySQL)": [
          1,
          2,
          3,
          4,
          5
        ],
        "Global::Server Layer\\n(Spring Boot)": [
          6,
          7,
          8,
          9,
          10,
          11,
          12
        ],
        "Server Layer\\n(Spring Boot)::Core Modules": [
          6,
          7,
          8,
          9,
          10,
          11,
          12
        ],
        "Server Layer\\n(Spring Boot)::Core Modules::Account Management Module": [
          6
        ],
        "Server Layer\\n(Spring Boot)::Core Modules::Admin Module": [
          7
        ],
        "Server Layer\\n(Spring Boot)::Core Modules::Blog Sharing Module": [
          8
        ],
        "Server Layer\\n(Spring Boot)::Core Modules::Dataset Management Module": [
          9
        ],
        "Server Layer\\n(Spring Boot)::Core Modules::Following Management Module": [
          10
        ],
        "Server Layer\\n(Spring Boot)::Core Modules::Model Management Module": [
          11
        ],
        "Server Layer\\n(Spring Boot)::Core Modules::Q&A Community Module": [
          12
        ]
      },
      "predicted_endpoint_anchors": {
        "Global::application": [
          7
        ],
        "Global::business": [
          6,
          8,
          9,
          10,
          11,
          12
        ],
        "Global::data": [
          1,
          2,
          3,
          4,
          5
        ],
        "Global::operations": [],
        "Global::presentation": [
          0
        ],
        "application::Interfaz de aplicación": [],
        "application::Servicio de administración": [
          7
        ],
        "application::Servicio de sincronización": [],
        "business::Servicio de blogs": [
          8
        ],
        "business::Servicio de catálogo de modelos": [
          11
        ],
        "business::Servicio de compra de modelos": [
          11
        ],
        "business::Servicio de conjuntos de datos": [
          9
        ],
        "business::Servicio de cuentas": [
          6
        ],
        "business::Servicio de ejecución de modelos": [
          11
        ],
        "business::Servicio de preguntas y respuestas": [
          12
        ],
        "business::Servicio de recomendaciones": [
          11
        ],
        "business::Servicio de seguimiento": [
          10
        ],
        "data::Repositorio de compras": [
          4
        ],
        "data::Repositorio de conjuntos de datos": [
          2
        ],
        "data::Repositorio de cuentas": [
          5
        ],
        "data::Repositorio de historial de navegación": [],
        "data::Repositorio de modelos": [
          4
        ],
        "data::Repositorio de publicaciones": [
          1
        ],
        "data::Repositorio de seguimiento": [
          3
        ],
        "operations::Recuperación operativa": [],
        "operations::Supervisión operativa": [],
        "presentation::Interfaz web": [
          0
        ]
      },
      "reference_unanchored_edges": [],
      "predicted_unanchored_edges": [
        [
          "application::Interfaz de aplicación",
          "application::Servicio de administración"
        ],
        [
          "application::Interfaz de aplicación",
          "business::Servicio de blogs"
        ],
        [
          "application::Interfaz de aplicación",
          "business::Servicio de catálogo de modelos"
        ],
        [
          "application::Interfaz de aplicación",
          "business::Servicio de compra de modelos"
        ],
        [
          "application::Interfaz de aplicación",
          "business::Servicio de conjuntos de datos"
        ],
        [
          "application::Interfaz de aplicación",
          "business::Servicio de cuentas"
        ],
        [
          "application::Interfaz de aplicación",
          "business::Servicio de ejecución de modelos"
        ],
        [
          "application::Interfaz de aplicación",
          "business::Servicio de preguntas y respuestas"
        ],
        [
          "application::Interfaz de aplicación",
          "business::Servicio de recomendaciones"
        ],
        [
          "application::Interfaz de aplicación",
          "business::Servicio de seguimiento"
        ],
        [
          "application::Servicio de sincronización",
          "presentation::Interfaz web"
        ],
        [
          "business::Servicio de blogs",
          "application::Servicio de sincronización"
        ],
        [
          "business::Servicio de catálogo de modelos",
          "application::Servicio de sincronización"
        ],
        [
          "business::Servicio de compra de modelos",
          "application::Servicio de sincronización"
        ],
        [
          "business::Servicio de conjuntos de datos",
          "application::Servicio de sincronización"
        ],
        [
          "business::Servicio de cuentas",
          "application::Servicio de sincronización"
        ],
        [
          "business::Servicio de preguntas y respuestas",
          "application::Servicio de sincronización"
        ],
        [
          "business::Servicio de recomendaciones",
          "data::Repositorio de historial de navegación"
        ],
        [
          "business::Servicio de seguimiento",
          "application::Servicio de sincronización"
        ],
        [
          "operations::Recuperación operativa",
          "application::Interfaz de aplicación"
        ],
        [
          "operations::Supervisión operativa",
          "application::Interfaz de aplicación"
        ],
        [
          "operations::Supervisión operativa",
          "operations::Recuperación operativa"
        ],
        [
          "presentation::Interfaz web",
          "application::Interfaz de aplicación"
        ]
      ]
    },
    "alignment_source": "judge",
    "alignment_file": "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/fase5/resultados/contexto_jsonl_codex_v1/proyectos/JAVA/ModelSharePlatform/evidencias_benchmark/l1-9249d14f715caa27e56f607a4f9943bad58e9ca6a919790d82b24b2ac27f4bde.json",
    "alignment_provenance": {
      "fingerprint": "96966544d2576c5071cae4115b3d5f8a099f283721b797d03eb32c40f84fb805",
      "model": "gpt-6.2-sol",
      "metric_version": "l1-correspondence-v2",
      "validation_attempts": 1,
      "judge": {
        "transport": "codex-cli",
        "auth": "chatgpt",
        "model": "gpt-6.2-sol",
        "reasoning_effort": "medium"
      }
    },
    "alignment_data_sha256": "5d60e6259075d93d30251a932b9198770fe34f34e6707c7e32b48b308956b34f"
  },
  "l2": {
    "status": "passed",
    "model": "gpt-6.2-sol",
    "source": "judge",
    "evidence_file": "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/fase5/resultados/contexto_jsonl_codex_v1/proyectos/JAVA/ModelSharePlatform/evidencias_benchmark/l2-08f451e89dfb8ccdfda7c67a7571a54e54437d611ffbab7fc443277cf16da1a9.json",
    "metrics": {
      "l2_status": "completed",
      "l2_completeness_score": 3,
      "l2_completeness_reasoning": "Faltan la fiabilidad superior a un año (NFR-007), la ventana de mantenimiento de 1:00 a 4:00 (NFR-008), la capacidad para más de 10 000 usuarios (NFR-009), las 1 000 solicitudes por segundo (NFR-010) y la combinación de algoritmos tradicionales e inteligentes (NFR-015). Los repositorios lógicos dejan implícito el almacén de datos, y no se representan las referencias tecnológicas de C-001 ni las condiciones de CPU, memoria y disco de C-002 a C-004. CMP03 menciona la recuperación por correo sin mostrar el límite de integración correspondiente a FR-003. Los módulos sí cubren las capacidades principales, incluida la entrada en revisión, la compra, la ejecución en línea y la moderación.",
      "l2_faithfulness_score": 3,
      "l2_faithfulness_reasoning": "NFR-004 respalda actualizar las vistas en tres segundos, pero no establece las siete dependencias de notificación hacia CMP20 ni el acoplamiento directo CMP20→CMP01. NFR-011 y NFR-013 respaldan la recuperación operativa, pero no justifican que CMP22 restablezca operaciones a través de CMP02. El aislamiento de ejecución y las consultas parametrizadas son tácticas plausibles para NFR-001 y NFR-002, presentadas como responsabilidades sin identificar su carácter de decisión de diseño. Se estimaron 11 inferencias sin respaldo concreto entre 66 elementos examinados: nueve relaciones de sincronización o recuperación y dos tácticas especificadas en notas. Las responsabilidades de catálogo, compra y ejecución sí se apoyan en FR-018, FR-019, FR-022, FR-024 y DR-006, y el diagrama deja abiertos el canal de pago y el proceso interno de revisión conforme a AD-005.",
      "l2_architectural_rationality_score": 3,
      "l2_architectural_rationality_reasoning": "CMP20 declara el plazo de NFR-004, pero no muestra cómo se propaga o recupera una actualización fallida dentro de ese plazo. CMP22 intenta restablecer el servicio a través de CMP02, que podría estar indisponible durante la caída por sobrecarga de NFR-011. CMP12 declara aislamiento para FR-022 sin mostrar el límite entre la ejecución de modelos y el resto de la aplicación. También falta una decisión que vincule la carga de inferencia con el objetivo de rendimiento de NFR-010. La separación entre catálogo, adquisiciones y ejecución sí permite seguir las verificaciones de titularidad y compra que requieren FR-019 y FR-022.",
      "l2_traceability_score": 3,
      "l2_traceability_reasoning": "Los identificadores ModelSharePlatform-R001, ModelSharePlatform-R010 y otros de la misma serie no aparecen en el SRS proporcionado. Las notas citan identificadores fuente válidos, pero las relaciones carecen de trazas propias y algunas notas aplican referencias demasiado amplias. Por ejemplo, FR-003 justifica el flujo de recuperación en CMP03, mientras que su repetición en CMP04 solo respalda indirectamente el acceso a datos de cuenta. NFR-003 no figura en las trazas de CMP02, CMP03 o CMP19, aunque sus responsabilidades incluyen autenticación o control administrativo. Vínculos como CMP12 con FR-022 y CMP20 con NFR-004 sí son verificables.",
      "l2_readability_score": 3,
      "l2_readability_reasoning": "Las 22 notas extensas repiten bloques de referencias y compiten con 42 relaciones en una sola vista. Las siete flechas que convergen en CMP20 dificultan distinguir las actualizaciones de vistas de las dependencias de negocio. Los nombres similares de CMP01 y CMP02 y la mezcla de nombres de capas en inglés con rótulos en español añaden esfuerzo de lectura. La agrupación por capas y los rótulos de las flechas permiten seguir recorridos como compra y ejecución, aunque la densidad dificulta auditarlos.",
      "l2_asr_coverage": 0.6667,
      "l2_unsupported_inference_rate": 0.1667,
      "l2_raw_json": "{\"scores\": {\"completeness\": {\"score\": 3, \"reasoning\": \"Faltan la fiabilidad superior a un año (NFR-007), la ventana de mantenimiento de 1:00 a 4:00 (NFR-008), la capacidad para más de 10 000 usuarios (NFR-009), las 1 000 solicitudes por segundo (NFR-010) y la combinación de algoritmos tradicionales e inteligentes (NFR-015). Los repositorios lógicos dejan implícito el almacén de datos, y no se representan las referencias tecnológicas de C-001 ni las condiciones de CPU, memoria y disco de C-002 a C-004. CMP03 menciona la recuperación por correo sin mostrar el límite de integración correspondiente a FR-003. Los módulos sí cubren las capacidades principales, incluida la entrada en revisión, la compra, la ejecución en línea y la moderación.\"}, \"faithfulness\": {\"score\": 3, \"reasoning\": \"NFR-004 respalda actualizar las vistas en tres segundos, pero no establece las siete dependencias de notificación hacia CMP20 ni el acoplamiento directo CMP20→CMP01. NFR-011 y NFR-013 respaldan la recuperación operativa, pero no justifican que CMP22 restablezca operaciones a través de CMP02. El aislamiento de ejecución y las consultas parametrizadas son tácticas plausibles para NFR-001 y NFR-002, presentadas como responsabilidades sin identificar su carácter de decisión de diseño. Se estimaron 11 inferencias sin respaldo concreto entre 66 elementos examinados: nueve relaciones de sincronización o recuperación y dos tácticas especificadas en notas. Las responsabilidades de catálogo, compra y ejecución sí se apoyan en FR-018, FR-019, FR-022, FR-024 y DR-006, y el diagrama deja abiertos el canal de pago y el proceso interno de revisión conforme a AD-005.\"}, \"architectural_rationality\": {\"score\": 3, \"reasoning\": \"CMP20 declara el plazo de NFR-004, pero no muestra cómo se propaga o recupera una actualización fallida dentro de ese plazo. CMP22 intenta restablecer el servicio a través de CMP02, que podría estar indisponible durante la caída por sobrecarga de NFR-011. CMP12 declara aislamiento para FR-022 sin mostrar el límite entre la ejecución de modelos y el resto de la aplicación. También falta una decisión que vincule la carga de inferencia con el objetivo de rendimiento de NFR-010. La separación entre catálogo, adquisiciones y ejecución sí permite seguir las verificaciones de titularidad y compra que requieren FR-019 y FR-022.\"}, \"traceability\": {\"score\": 3, \"reasoning\": \"Los identificadores ModelSharePlatform-R001, ModelSharePlatform-R010 y otros de la misma serie no aparecen en el SRS proporcionado. Las notas citan identificadores fuente válidos, pero las relaciones carecen de trazas propias y algunas notas aplican referencias demasiado amplias. Por ejemplo, FR-003 justifica el flujo de recuperación en CMP03, mientras que su repetición en CMP04 solo respalda indirectamente el acceso a datos de cuenta. NFR-003 no figura en las trazas de CMP02, CMP03 o CMP19, aunque sus responsabilidades incluyen autenticación o control administrativo. Vínculos como CMP12 con FR-022 y CMP20 con NFR-004 sí son verificables.\"}, \"readability\": {\"score\": 3, \"reasoning\": \"Las 22 notas extensas repiten bloques de referencias y compiten con 42 relaciones en una sola vista. Las siete flechas que convergen en CMP20 dificultan distinguir las actualizaciones de vistas de las dependencias de negocio. Los nombres similares de CMP01 y CMP02 y la mezcla de nombres de capas en inglés con rótulos en español añaden esfuerzo de lectura. La agrupación por capas y los rótulos de las flechas permiten seguir recorridos como compra y ejecución, aunque la densidad dificulta auditarlos.\"}}, \"metrics\": {\"asr_coverage\": 0.6667, \"unsupported_inference_rate\": 0.1667}}",
      "l2_raw_response": "{\n  \"scores\": {\n    \"completeness\": {\n      \"score\": 3,\n      \"reasoning\": \"Faltan la fiabilidad superior a un año (NFR-007), la ventana de mantenimiento de 1:00 a 4:00 (NFR-008), la capacidad para más de 10 000 usuarios (NFR-009), las 1 000 solicitudes por segundo (NFR-010) y la combinación de algoritmos tradicionales e inteligentes (NFR-015). Los repositorios lógicos dejan implícito el almacén de datos, y no se representan las referencias tecnológicas de C-001 ni las condiciones de CPU, memoria y disco de C-002 a C-004. CMP03 menciona la recuperación por correo sin mostrar el límite de integración correspondiente a FR-003. Los módulos sí cubren las capacidades principales, incluida la entrada en revisión, la compra, la ejecución en línea y la moderación.\"\n    },\n    \"faithfulness\": {\n      \"score\": 3,\n      \"reasoning\": \"NFR-004 respalda actualizar las vistas en tres segundos, pero no establece las siete dependencias de notificación hacia CMP20 ni el acoplamiento directo CMP20→CMP01. NFR-011 y NFR-013 respaldan la recuperación operativa, pero no justifican que CMP22 restablezca operaciones a través de CMP02. El aislamiento de ejecución y las consultas parametrizadas son tácticas plausibles para NFR-001 y NFR-002, presentadas como responsabilidades sin identificar su carácter de decisión de diseño. Se estimaron 11 inferencias sin respaldo concreto entre 66 elementos examinados: nueve relaciones de sincronización o recuperación y dos tácticas especificadas en notas. Las responsabilidades de catálogo, compra y ejecución sí se apoyan en FR-018, FR-019, FR-022, FR-024 y DR-006, y el diagrama deja abiertos el canal de pago y el proceso interno de revisión conforme a AD-005.\"\n    },\n    \"architectural_rationality\": {\n      \"score\": 3,\n      \"reasoning\": \"CMP20 declara el plazo de NFR-004, pero no muestra cómo se propaga o recupera una actualización fallida dentro de ese plazo. CMP22 intenta restablecer el servicio a través de CMP02, que podría estar indisponible durante la caída por sobrecarga de NFR-011. CMP12 declara aislamiento para FR-022 sin mostrar el límite entre la ejecución de modelos y el resto de la aplicación. También falta una decisión que vincule la carga de inferencia con el objetivo de rendimiento de NFR-010. La separación entre catálogo, adquisiciones y ejecución sí permite seguir las verificaciones de titularidad y compra que requieren FR-019 y FR-022.\"\n    },\n    \"traceability\": {\n      \"score\": 3,\n      \"reasoning\": \"Los identificadores ModelSharePlatform-R001, ModelSharePlatform-R010 y otros de la misma serie no aparecen en el SRS proporcionado. Las notas citan identificadores fuente válidos, pero las relaciones carecen de trazas propias y algunas notas aplican referencias demasiado amplias. Por ejemplo, FR-003 justifica el flujo de recuperación en CMP03, mientras que su repetición en CMP04 solo respalda indirectamente el acceso a datos de cuenta. NFR-003 no figura en las trazas de CMP02, CMP03 o CMP19, aunque sus responsabilidades incluyen autenticación o control administrativo. Vínculos como CMP12 con FR-022 y CMP20 con NFR-004 sí son verificables.\"\n    },\n    \"readability\": {\n      \"score\": 3,\n      \"reasoning\": \"Las 22 notas extensas repiten bloques de referencias y compiten con 42 relaciones en una sola vista. Las siete flechas que convergen en CMP20 dificultan distinguir las actualizaciones de vistas de las dependencias de negocio. Los nombres similares de CMP01 y CMP02 y la mezcla de nombres de capas en inglés con rótulos en español añaden esfuerzo de lectura. La agrupación por capas y los rótulos de las flechas permiten seguir recorridos como compra y ejecución, aunque la densidad dificulta auditarlos.\"\n    }\n  },\n  \"metrics\": {\n    \"asr_coverage\": 0.6667,\n    \"unsupported_inference_rate\": 0.1667\n  }\n}",
      "l2_normalized_json": "{\"scores\": {\"completeness\": {\"score\": 3, \"reasoning\": \"Faltan la fiabilidad superior a un año (NFR-007), la ventana de mantenimiento de 1:00 a 4:00 (NFR-008), la capacidad para más de 10 000 usuarios (NFR-009), las 1 000 solicitudes por segundo (NFR-010) y la combinación de algoritmos tradicionales e inteligentes (NFR-015). Los repositorios lógicos dejan implícito el almacén de datos, y no se representan las referencias tecnológicas de C-001 ni las condiciones de CPU, memoria y disco de C-002 a C-004. CMP03 menciona la recuperación por correo sin mostrar el límite de integración correspondiente a FR-003. Los módulos sí cubren las capacidades principales, incluida la entrada en revisión, la compra, la ejecución en línea y la moderación.\"}, \"faithfulness\": {\"score\": 3, \"reasoning\": \"NFR-004 respalda actualizar las vistas en tres segundos, pero no establece las siete dependencias de notificación hacia CMP20 ni el acoplamiento directo CMP20→CMP01. NFR-011 y NFR-013 respaldan la recuperación operativa, pero no justifican que CMP22 restablezca operaciones a través de CMP02. El aislamiento de ejecución y las consultas parametrizadas son tácticas plausibles para NFR-001 y NFR-002, presentadas como responsabilidades sin identificar su carácter de decisión de diseño. Se estimaron 11 inferencias sin respaldo concreto entre 66 elementos examinados: nueve relaciones de sincronización o recuperación y dos tácticas especificadas en notas. Las responsabilidades de catálogo, compra y ejecución sí se apoyan en FR-018, FR-019, FR-022, FR-024 y DR-006, y el diagrama deja abiertos el canal de pago y el proceso interno de revisión conforme a AD-005.\"}, \"architectural_rationality\": {\"score\": 3, \"reasoning\": \"CMP20 declara el plazo de NFR-004, pero no muestra cómo se propaga o recupera una actualización fallida dentro de ese plazo. CMP22 intenta restablecer el servicio a través de CMP02, que podría estar indisponible durante la caída por sobrecarga de NFR-011. CMP12 declara aislamiento para FR-022 sin mostrar el límite entre la ejecución de modelos y el resto de la aplicación. También falta una decisión que vincule la carga de inferencia con el objetivo de rendimiento de NFR-010. La separación entre catálogo, adquisiciones y ejecución sí permite seguir las verificaciones de titularidad y compra que requieren FR-019 y FR-022.\"}, \"traceability\": {\"score\": 3, \"reasoning\": \"Los identificadores ModelSharePlatform-R001, ModelSharePlatform-R010 y otros de la misma serie no aparecen en el SRS proporcionado. Las notas citan identificadores fuente válidos, pero las relaciones carecen de trazas propias y algunas notas aplican referencias demasiado amplias. Por ejemplo, FR-003 justifica el flujo de recuperación en CMP03, mientras que su repetición en CMP04 solo respalda indirectamente el acceso a datos de cuenta. NFR-003 no figura en las trazas de CMP02, CMP03 o CMP19, aunque sus responsabilidades incluyen autenticación o control administrativo. Vínculos como CMP12 con FR-022 y CMP20 con NFR-004 sí son verificables.\"}, \"readability\": {\"score\": 3, \"reasoning\": \"Las 22 notas extensas repiten bloques de referencias y compiten con 42 relaciones en una sola vista. Las siete flechas que convergen en CMP20 dificultan distinguir las actualizaciones de vistas de las dependencias de negocio. Los nombres similares de CMP01 y CMP02 y la mezcla de nombres de capas en inglés con rótulos en español añaden esfuerzo de lectura. La agrupación por capas y los rótulos de las flechas permiten seguir recorridos como compra y ejecución, aunque la densidad dificulta auditarlos.\"}}, \"metrics\": {\"asr_coverage\": 0.6667, \"unsupported_inference_rate\": 0.1667}}",
      "l2_format_repaired": false,
      "l2_error": null,
      "l2_requirement_coverage": 1.0,
      "l2_requirement_coverage_percent": 100.0,
      "l2_requirement_coverage_status": "completed",
      "l2_requirement_coverage_error": null,
      "l2_requirement_coverage_version": "reqcov-main-responsibility-v1",
      "l2_requirement_count": 20,
      "l2_covered_requirement_count": 20,
      "l2_requirement_assessments_json": "[{\"req_id\": \"ModelSharePlatform-R001\", \"main_responsibility\": \"Manage the account lifecycle, including authentication, email-based recovery, profile updates, and persistence.\", \"covered\": 1, \"evidence\": [\"Gestionar el registro, el inicio y cierre de sesión, las solicitudes de recuperación de contraseña por correo electrónico y la actualización de información personal por el titular autenticado.\", \"CMP03 --> CMP04 : persistencia de cuentas\"], \"reason\": \"The account service handles the account lifecycle and delegates storage to the account repository.\"}, {\"req_id\": \"ModelSharePlatform-R002\", \"main_responsibility\": \"Manage and persist user-authored questions and answers, with a save prompt for pending edits.\", \"covered\": 1, \"evidence\": [\"Permitir a usuarios autenticados publicar preguntas y respuestas y editar o eliminar las propias.\", \"CMP05 --> CMP07 : persistencia de preguntas y respuestas\", \"Preguntar si se guardan los cambios pendientes al salir del editor de preguntas o respuestas\"], \"reason\": \"The Q&A service manages author operations, the posts repository stores the content, and the web interface handles the save prompt.\"}, {\"req_id\": \"ModelSharePlatform-R003-A\", \"main_responsibility\": \"Publish, edit, delete, and persist user-authored blog articles.\", \"covered\": 1, \"evidence\": [\"Permitir a usuarios autenticados publicar artículos y modificar o eliminar los propios.\", \"CMP06 --> CMP07 : persistencia de artículos y comentarios\"], \"reason\": \"The blog service manages articles and delegates their persistence to the posts repository.\"}, {\"req_id\": \"ModelSharePlatform-R003-B\", \"main_responsibility\": \"Manage blog comment submission, editing, authorized deletion, persistence, and display refresh.\", \"covered\": 1, \"evidence\": [\"Validar que los comentarios tengan contenido y respeten la longitud permitida.\", \"Permitir la edición al autor del comentario y su eliminación al autor del comentario, al autor del artículo asociado o a un administrador.\", \"CMP06 --> CMP07 : persistencia de artículos y comentarios\", \"incluida la sección de comentarios y las vistas administrativas.\"], \"reason\": \"The blog service owns comment validation and author permissions, with dedicated paths for persistence and comment-area refresh.\"}, {\"req_id\": \"ModelSharePlatform-R004-A\", \"main_responsibility\": \"Manage model uploads, review entry, owner edits and deletions, and persistence of model data.\", \"covered\": 1, \"evidence\": [\"Validar las cargas de usuarios autenticados, incluidos los datos básicos, las instrucciones de uso, los archivos obligatorios, la configuración de venta y el precio.\", \"Colocar cargas válidas en revisión y gestionar el listado, la edición y la eliminación de modelos propios.\", \"CMP08 --> CMP09 : persistencia de archivos, metadatos y revisión\"], \"reason\": \"The model catalog service handles upload validation, review entry, and owner operations, and its repository stores the associated files, metadata, and review state.\"}, {\"req_id\": \"ModelSharePlatform-R004-B\", \"main_responsibility\": \"Process model purchases and payments, record successful acquisitions, and authorize downloads.\", \"covered\": 1, \"evidence\": [\"Gestionar la compra y el pago de modelos para usuarios autenticados.\", \"Registrar la adquisición en la lista del comprador solo tras confirmar el éxito del pago.\", \"Verificar la adquisición antes de habilitar la descarga de archivos\"], \"reason\": \"The model purchase service handles payment and uses the acquisition record to authorize file downloads.\"}, {\"req_id\": \"ModelSharePlatform-R004-C\", \"main_responsibility\": \"Run owned or purchased models online with platform or uploaded datasets and display results.\", \"covered\": 1, \"evidence\": [\"Verificar que el modelo seleccionado pertenece al usuario autenticado o figura entre sus compras.\", \"Ejecutarlo en línea con el conjunto de datos seleccionado de la plataforma o con el archivo cargado para la ejecución, aplicar controles de aislamiento y devolver el resultado a la interfaz.\", \"presentar resultados de ejecución\"], \"reason\": \"The execution service verifies model access, runs the model with either dataset source, and returns the result for display.\"}, {\"req_id\": \"ModelSharePlatform-R004-D\", \"main_responsibility\": \"Recommend models to logged-in users using browsing history and registration data.\", \"covered\": 1, \"evidence\": [\"Registrar y recuperar el historial de navegación por cuenta y combinarlo con la información de registro para seleccionar modelos del catálogo y recomendarlos a usuarios autenticados.\"], \"reason\": \"The recommendation service explicitly combines both account-specific inputs to select models.\"}, {\"req_id\": \"ModelSharePlatform-R005\", \"main_responsibility\": \"Manage dataset uploads, free downloads, owner updates and deletions, and persistent dataset data.\", \"covered\": 1, \"evidence\": [\"Gestionar las cargas y descargas de conjuntos de datos gratuitos.\", \"Comprobar la existencia del conjunto solicitado y la titularidad antes de permitir ediciones o eliminaciones de usuarios.\", \"Persistir nombres, rutas, contenidos, titularidad y disponibilidad para descarga gratuita\"], \"reason\": \"The dataset service manages file operations and checks existence and ownership, while its repository stores dataset contents and metadata.\"}, {\"req_id\": \"ModelSharePlatform-R006\", \"main_responsibility\": \"Manage follow and unfollow relationships, maintain follow lists, and display profiles and follow status.\", \"covered\": 1, \"evidence\": [\"Gestionar altas y bajas de seguimiento, consultar y mantener las listas y combinar el estado de seguimiento con los perfiles abreviados.\", \"CMP17 --> CMP18 : persistencia y consulta de relaciones\", \"mostrar perfiles abreviados y estados de seguimiento\"], \"reason\": \"The follow service maintains relationships and lists, the repository persists them, and the web interface displays the associated profiles and status.\"}, {\"req_id\": \"ModelSharePlatform-R007-A\", \"main_responsibility\": \"Authorize and confirm administrative account cancellation and update the account list.\", \"covered\": 1, \"evidence\": [\"Verificar la identidad y el rol del administrador y exigir confirmación vinculada a la acción y al elemento seleccionado.\", \"CMP19 --> CMP03 : verificación de rol, cancelación de cuenta y consulta de listado\", \"devolver el listado o los datos afectados tras confirmar los cambios.\"], \"reason\": \"The administration service verifies the administrator and confirmation, coordinates cancellation with the account service, and returns the list after the change.\"}, {\"req_id\": \"ModelSharePlatform-R007-B\", \"main_responsibility\": \"Authorize and confirm administrative deletion of illegal content and update the affected data.\", \"covered\": 1, \"evidence\": [\"Verificar la identidad y el rol del administrador y exigir confirmación vinculada a la acción y al elemento seleccionado.\", \"Coordinar la cancelación de cuentas y la eliminación de contenido ilegal con los servicios responsables y devolver el listado o los datos afectados tras confirmar los cambios.\", \"CMP19 --> CMP05 : eliminación administrativa de preguntas y respuestas\", \"CMP19 --> CMP06 : eliminación administrativa de artículos y comentarios\", \"CMP19 --> CMP08 : eliminación administrativa de modelos\", \"CMP19 --> CMP15 : eliminación administrativa de conjuntos de datos\"], \"reason\": \"The administration service verifies identity and confirmation, routes deletions to the relevant domain services, and returns the affected data.\"}, {\"req_id\": \"ModelSharePlatform-R008\", \"main_responsibility\": \"Protect core operations and data against malicious actions and common injection attacks.\", \"covered\": 1, \"evidence\": [\"Validar las entradas y aplicar los controles de acceso correspondientes antes de invocar las operaciones protegidas.\", \"Persistir y consultar preguntas, respuestas, artículos y comentarios con sus asociaciones y autorías mediante operaciones parametrizadas.\"], \"reason\": \"Input validation and authorization guard protected operations, and parameterized data access addresses injection risk.\"}, {\"req_id\": \"ModelSharePlatform-R009-A\", \"main_responsibility\": \"Provide a consistent minimalist interface with easy access to common operations and organized navigation.\", \"covered\": 1, \"evidence\": [\"Presentar las operaciones con un diseño minimalista y consistente, accesos directos a operaciones frecuentes y navegación agrupada.\"], \"reason\": \"The web interface is assigned a consistent presentation, shortcuts for common operations, and grouped navigation.\"}, {\"req_id\": \"ModelSharePlatform-R009-B\", \"main_responsibility\": \"Allow users to switch the interface between Chinese and English.\", \"covered\": 1, \"evidence\": [\"Permitir cambiar entre chino e inglés\"], \"reason\": \"The web interface explicitly owns switching between the two languages.\"}, {\"req_id\": \"ModelSharePlatform-R010\", \"main_responsibility\": \"Keep server-side and front-end data consistent within three seconds.\", \"covered\": 1, \"evidence\": [\"Recibir cambios confirmados en el servidor y coordinar con la interfaz web la actualización o recarga de las vistas afectadas dentro de tres segundos desde la confirmación del cambio\", \"CMP20 --> CMP01 : actualización de vistas afectadas\"], \"reason\": \"The synchronization service receives confirmed server changes and coordinates timely updates of affected front-end views.\"}, {\"req_id\": \"ModelSharePlatform-R011\", \"main_responsibility\": \"Restore platform operation within one hour after an overload-induced crash.\", \"covered\": 1, \"evidence\": [\"identificar fallos automáticamente y señalar caídas asociadas a sobrecarga para activar la recuperación.\", \"CMP21 --> CMP22 : aviso de fallo detectado\", \"Activar la recuperación de los módulos afectados según el fallo detectado y verificar el restablecimiento de la plataforma dentro de una hora tras una caída por sobrecarga.\"], \"reason\": \"Operational monitoring signals overload-related crashes to a recovery component responsible for restoring and verifying operation.\"}, {\"req_id\": \"ModelSharePlatform-R012-A\", \"main_responsibility\": \"Support later business extensions through modular components and extensible interfaces.\", \"covered\": 1, \"evidence\": [\"Exponer contratos extensibles para las operaciones de negocio y dirigir cada petición al módulo responsable.\", \"CMP02 --> CMP05 : operación de preguntas y respuestas\", \"CMP02 --> CMP06 : operación de artículos y comentarios\"], \"reason\": \"The application interface exposes extensible business contracts and routes requests to separate domain modules.\"}, {\"req_id\": \"ModelSharePlatform-R012-B\", \"main_responsibility\": \"Automatically identify faults or handle some faults without manual intervention.\", \"covered\": 1, \"evidence\": [\"Comprobar el estado de los módulos y la disponibilidad de las funciones, identificar fallos automáticamente y señalar caídas asociadas a sobrecarga para activar la recuperación.\", \"CMP21 --> CMP22 : aviso de fallo detectado\"], \"reason\": \"Operational monitoring checks module health and function availability, identifies faults automatically, and signals the recovery component.\"}, {\"req_id\": \"ModelSharePlatform-R013\", \"main_responsibility\": \"Support modern web browsers, with Internet Explorer outside the supported set.\", \"covered\": 1, \"evidence\": [\"component \\\"Interfaz web\\\" as CMP01\", \"funcionar en los navegadores modernos compatibles.\"], \"reason\": \"The web interface explicitly identifies modern browsers as its supported operating environment.\"}]",
      "l2_requirement_coverage_raw_response": "{\n  \"requirement_assessments\": [\n    {\n      \"req_id\": \"ModelSharePlatform-R001\",\n      \"main_responsibility\": \"Manage the account lifecycle, including authentication, email-based recovery, profile updates, and persistence.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Gestionar el registro, el inicio y cierre de sesión, las solicitudes de recuperación de contraseña por correo electrónico y la actualización de información personal por el titular autenticado.\",\n        \"CMP03 --> CMP04 : persistencia de cuentas\"\n      ],\n      \"reason\": \"The account service handles the account lifecycle and delegates storage to the account repository.\"\n    },\n    {\n      \"req_id\": \"ModelSharePlatform-R002\",\n      \"main_responsibility\": \"Manage and persist user-authored questions and answers, with a save prompt for pending edits.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Permitir a usuarios autenticados publicar preguntas y respuestas y editar o eliminar las propias.\",\n        \"CMP05 --> CMP07 : persistencia de preguntas y respuestas\",\n        \"Preguntar si se guardan los cambios pendientes al salir del editor de preguntas o respuestas\"\n      ],\n      \"reason\": \"The Q&A service manages author operations, the posts repository stores the content, and the web interface handles the save prompt.\"\n    },\n    {\n      \"req_id\": \"ModelSharePlatform-R003-A\",\n      \"main_responsibility\": \"Publish, edit, delete, and persist user-authored blog articles.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Permitir a usuarios autenticados publicar artículos y modificar o eliminar los propios.\",\n        \"CMP06 --> CMP07 : persistencia de artículos y comentarios\"\n      ],\n      \"reason\": \"The blog service manages articles and delegates their persistence to the posts repository.\"\n    },\n    {\n      \"req_id\": \"ModelSharePlatform-R003-B\",\n      \"main_responsibility\": \"Manage blog comment submission, editing, authorized deletion, persistence, and display refresh.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Validar que los comentarios tengan contenido y respeten la longitud permitida.\",\n        \"Permitir la edición al autor del comentario y su eliminación al autor del comentario, al autor del artículo asociado o a un administrador.\",\n        \"CMP06 --> CMP07 : persistencia de artículos y comentarios\",\n        \"incluida la sección de comentarios y las vistas administrativas.\"\n      ],\n      \"reason\": \"The blog service owns comment validation and author permissions, with dedicated paths for persistence and comment-area refresh.\"\n    },\n    {\n      \"req_id\": \"ModelSharePlatform-R004-A\",\n      \"main_responsibility\": \"Manage model uploads, review entry, owner edits and deletions, and persistence of model data.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Validar las cargas de usuarios autenticados, incluidos los datos básicos, las instrucciones de uso, los archivos obligatorios, la configuración de venta y el precio.\",\n        \"Colocar cargas válidas en revisión y gestionar el listado, la edición y la eliminación de modelos propios.\",\n        \"CMP08 --> CMP09 : persistencia de archivos, metadatos y revisión\"\n      ],\n      \"reason\": \"The model catalog service handles upload validation, review entry, and owner operations, and its repository stores the associated files, metadata, and review state.\"\n    },\n    {\n      \"req_id\": \"ModelSharePlatform-R004-B\",\n      \"main_responsibility\": \"Process model purchases and payments, record successful acquisitions, and authorize downloads.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Gestionar la compra y el pago de modelos para usuarios autenticados.\",\n        \"Registrar la adquisición en la lista del comprador solo tras confirmar el éxito del pago.\",\n        \"Verificar la adquisición antes de habilitar la descarga de archivos\"\n      ],\n      \"reason\": \"The model purchase service handles payment and uses the acquisition record to authorize file downloads.\"\n    },\n    {\n      \"req_id\": \"ModelSharePlatform-R004-C\",\n      \"main_responsibility\": \"Run owned or purchased models online with platform or uploaded datasets and display results.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Verificar que el modelo seleccionado pertenece al usuario autenticado o figura entre sus compras.\",\n        \"Ejecutarlo en línea con el conjunto de datos seleccionado de la plataforma o con el archivo cargado para la ejecución, aplicar controles de aislamiento y devolver el resultado a la interfaz.\",\n        \"presentar resultados de ejecución\"\n      ],\n      \"reason\": \"The execution service verifies model access, runs the model with either dataset source, and returns the result for display.\"\n    },\n    {\n      \"req_id\": \"ModelSharePlatform-R004-D\",\n      \"main_responsibility\": \"Recommend models to logged-in users using browsing history and registration data.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Registrar y recuperar el historial de navegación por cuenta y combinarlo con la información de registro para seleccionar modelos del catálogo y recomendarlos a usuarios autenticados.\"\n      ],\n      \"reason\": \"The recommendation service explicitly combines both account-specific inputs to select models.\"\n    },\n    {\n      \"req_id\": \"ModelSharePlatform-R005\",\n      \"main_responsibility\": \"Manage dataset uploads, free downloads, owner updates and deletions, and persistent dataset data.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Gestionar las cargas y descargas de conjuntos de datos gratuitos.\",\n        \"Comprobar la existencia del conjunto solicitado y la titularidad antes de permitir ediciones o eliminaciones de usuarios.\",\n        \"Persistir nombres, rutas, contenidos, titularidad y disponibilidad para descarga gratuita\"\n      ],\n      \"reason\": \"The dataset service manages file operations and checks existence and ownership, while its repository stores dataset contents and metadata.\"\n    },\n    {\n      \"req_id\": \"ModelSharePlatform-R006\",\n      \"main_responsibility\": \"Manage follow and unfollow relationships, maintain follow lists, and display profiles and follow status.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Gestionar altas y bajas de seguimiento, consultar y mantener las listas y combinar el estado de seguimiento con los perfiles abreviados.\",\n        \"CMP17 --> CMP18 : persistencia y consulta de relaciones\",\n        \"mostrar perfiles abreviados y estados de seguimiento\"\n      ],\n      \"reason\": \"The follow service maintains relationships and lists, the repository persists them, and the web interface displays the associated profiles and status.\"\n    },\n    {\n      \"req_id\": \"ModelSharePlatform-R007-A\",\n      \"main_responsibility\": \"Authorize and confirm administrative account cancellation and update the account list.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Verificar la identidad y el rol del administrador y exigir confirmación vinculada a la acción y al elemento seleccionado.\",\n        \"CMP19 --> CMP03 : verificación de rol, cancelación de cuenta y consulta de listado\",\n        \"devolver el listado o los datos afectados tras confirmar los cambios.\"\n      ],\n      \"reason\": \"The administration service verifies the administrator and confirmation, coordinates cancellation with the account service, and returns the list after the change.\"\n    },\n    {\n      \"req_id\": \"ModelSharePlatform-R007-B\",\n      \"main_responsibility\": \"Authorize and confirm administrative deletion of illegal content and update the affected data.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Verificar la identidad y el rol del administrador y exigir confirmación vinculada a la acción y al elemento seleccionado.\",\n        \"Coordinar la cancelación de cuentas y la eliminación de contenido ilegal con los servicios responsables y devolver el listado o los datos afectados tras confirmar los cambios.\",\n        \"CMP19 --> CMP05 : eliminación administrativa de preguntas y respuestas\",\n        \"CMP19 --> CMP06 : eliminación administrativa de artículos y comentarios\",\n        \"CMP19 --> CMP08 : eliminación administrativa de modelos\",\n        \"CMP19 --> CMP15 : eliminación administrativa de conjuntos de datos\"\n      ],\n      \"reason\": \"The administration service verifies identity and confirmation, routes deletions to the relevant domain services, and returns the affected data.\"\n    },\n    {\n      \"req_id\": \"ModelSharePlatform-R008\",\n      \"main_responsibility\": \"Protect core operations and data against malicious actions and common injection attacks.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Validar las entradas y aplicar los controles de acceso correspondientes antes de invocar las operaciones protegidas.\",\n        \"Persistir y consultar preguntas, respuestas, artículos y comentarios con sus asociaciones y autorías mediante operaciones parametrizadas.\"\n      ],\n      \"reason\": \"Input validation and authorization guard protected operations, and parameterized data access addresses injection risk.\"\n    },\n    {\n      \"req_id\": \"ModelSharePlatform-R009-A\",\n      \"main_responsibility\": \"Provide a consistent minimalist interface with easy access to common operations and organized navigation.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Presentar las operaciones con un diseño minimalista y consistente, accesos directos a operaciones frecuentes y navegación agrupada.\"\n      ],\n      \"reason\": \"The web interface is assigned a consistent presentation, shortcuts for common operations, and grouped navigation.\"\n    },\n    {\n      \"req_id\": \"ModelSharePlatform-R009-B\",\n      \"main_responsibility\": \"Allow users to switch the interface between Chinese and English.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Permitir cambiar entre chino e inglés\"\n      ],\n      \"reason\": \"The web interface explicitly owns switching between the two languages.\"\n    },\n    {\n      \"req_id\": \"ModelSharePlatform-R010\",\n      \"main_responsibility\": \"Keep server-side and front-end data consistent within three seconds.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Recibir cambios confirmados en el servidor y coordinar con la interfaz web la actualización o recarga de las vistas afectadas dentro de tres segundos desde la confirmación del cambio\",\n        \"CMP20 --> CMP01 : actualización de vistas afectadas\"\n      ],\n      \"reason\": \"The synchronization service receives confirmed server changes and coordinates timely updates of affected front-end views.\"\n    },\n    {\n      \"req_id\": \"ModelSharePlatform-R011\",\n      \"main_responsibility\": \"Restore platform operation within one hour after an overload-induced crash.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"identificar fallos automáticamente y señalar caídas asociadas a sobrecarga para activar la recuperación.\",\n        \"CMP21 --> CMP22 : aviso de fallo detectado\",\n        \"Activar la recuperación de los módulos afectados según el fallo detectado y verificar el restablecimiento de la plataforma dentro de una hora tras una caída por sobrecarga.\"\n      ],\n      \"reason\": \"Operational monitoring signals overload-related crashes to a recovery component responsible for restoring and verifying operation.\"\n    },\n    {\n      \"req_id\": \"ModelSharePlatform-R012-A\",\n      \"main_responsibility\": \"Support later business extensions through modular components and extensible interfaces.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Exponer contratos extensibles para las operaciones de negocio y dirigir cada petición al módulo responsable.\",\n        \"CMP02 --> CMP05 : operación de preguntas y respuestas\",\n        \"CMP02 --> CMP06 : operación de artículos y comentarios\"\n      ],\n      \"reason\": \"The application interface exposes extensible business contracts and routes requests to separate domain modules.\"\n    },\n    {\n      \"req_id\": \"ModelSharePlatform-R012-B\",\n      \"main_responsibility\": \"Automatically identify faults or handle some faults without manual intervention.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Comprobar el estado de los módulos y la disponibilidad de las funciones, identificar fallos automáticamente y señalar caídas asociadas a sobrecarga para activar la recuperación.\",\n        \"CMP21 --> CMP22 : aviso de fallo detectado\"\n      ],\n      \"reason\": \"Operational monitoring checks module health and function availability, identifies faults automatically, and signals the recovery component.\"\n    },\n    {\n      \"req_id\": \"ModelSharePlatform-R013\",\n      \"main_responsibility\": \"Support modern web browsers, with Internet Explorer outside the supported set.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"Interfaz web\\\" as CMP01\",\n        \"funcionar en los navegadores modernos compatibles.\"\n      ],\n      \"reason\": \"The web interface explicitly identifies modern browsers as its supported operating environment.\"\n    }\n  ]\n}",
      "l2_input_signature": "5b287a1e3c9c15a8d09bbb688616ce1a32a2a570dfa80eb6ae6645bce25d2c5e",
      "judge_metadata": {
        "transport": "codex-cli",
        "auth": "chatgpt",
        "model": "gpt-6.2-sol",
        "reasoning_effort": "medium"
      }
    }
  },
  "hashes": {
    "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/R2ABench/Dataset/E-R2A/JAVA/ModelSharePlatform/req_final.jsonl": "c0bb58a6545f5e24887ae0ac2bae2171e090bb80ad1e98a55af6ebd86720ba30",
    "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/R2ABench/Dataset/E-R2A/JAVA/ModelSharePlatform/AD/ad.puml": "db329440b3ea30f3983dbb1cf2b323dfb5cfc38dfa36a86022c3aba47d049516",
    "experimentos/contexto_jsonl_codex_v1/salidas/JAVA/ModelSharePlatform/3_modelo_validado.json": "0794a7a5388442e21347f6966e5457ede8309115fb9ab8cde547c9f4878bed93",
    "experimentos/contexto_jsonl_codex_v1/salidas/JAVA/ModelSharePlatform/4_codigo_final.puml": "650ae3919209182cc6fa5319d538f92dc139cfcf9e735119408a6264cc3fc85f",
    "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/R2ABench/Dataset/E-R2A/JAVA/ModelSharePlatform/checked_srs.md": "0c6a6e2dbcff30f79d16e044e93ae4538868d814d56a992c72144a80d2c78333"
  }
}
```

#### JAVA/SmartRecipe

Procedencia: unverified: sin manifiesto de intento. ID de ejecución: desconocido. Formato: enriquecido.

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
      "CMP_01": "CMP01",
      "CMP_02": "CMP02",
      "CMP_03": "CMP03",
      "CMP_04": "CMP04",
      "CMP_05": "CMP05",
      "CMP_06": "CMP06",
      "CMP_07": "CMP07",
      "CMP_08": "CMP08",
      "CMP_09": "CMP09",
      "CMP_10": "CMP10",
      "CMP_11": "CMP11",
      "CMP_12": "CMP12",
      "CMP_13": "CMP13",
      "CMP_14": "CMP14",
      "CMP_15": "CMP15",
      "CMP_16": "CMP16",
      "CMP_17": "CMP17",
      "CMP_18": "CMP18",
      "CMP_19": "CMP19",
      "CMP_20": "CMP20",
      "CMP_21": "CMP21",
      "CMP_22": "CMP22",
      "CMP_23": "CMP23",
      "CMP_24": "CMP24",
      "CMP_25": "CMP25"
    },
    "status": "passed",
    "annotations": {
      "layers_match": true,
      "component_layers_match": true,
      "responsibilities_and_traces_match": true,
      "source_errors": [],
      "status": "passed"
    }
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
    "version": {
      "command": [
        "/usr/bin/plantuml",
        "-version"
      ],
      "returncode": 0,
      "stdout": "PlantUML version 1.2020.02 (Sun Mar 01 05:22:07 PET 2020)\n(GPL source distribution)\nJava Runtime: OpenJDK Runtime Environment\nJVM: OpenJDK 64-Bit Server VM\nJava Version: 21.0.12.1+1-1-24.04.4-Ubuntu\nOperating System: Linux\nDefault Encoding: UTF-8\nLanguage: en\nCountry: null\nMachine: pop-os\nPLANTUML_LIMIT_SIZE: 4096\nProcessors: 8\nMax Memory: 6,257,901,568\nTotal Memory: 398,458,880\nFree Memory: 390,249,888\nUsed Memory: 8,208,992\nThread Active Count: 1\n\nThe environment variable GRAPHVIZ_DOT has not been set\nDot executable is /usr/bin/dot\nDot version: dot - graphviz version 2.43.0 (0)\nInstallation seems OK. File generation OK\n",
      "stderr": "",
      "timeout_seconds": 120,
      "timed_out": false,
      "environment_overrides": {
        "DISPLAY": ""
      },
      "status": "passed",
      "cause": null,
      "duration_seconds": 0.4926614870000776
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
      "duration_seconds": 0.13371975799964275
    },
    "syntax": {
      "command": [
        "/usr/bin/plantuml",
        "-charset",
        "UTF-8",
        "-checkonly",
        "/tmp/tesis_m2t_tug9mq8r/candidate.puml"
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
      "duration_seconds": 1.1332804360008595
    },
    "render": {
      "command": [
        "/usr/bin/plantuml",
        "-charset",
        "UTF-8",
        "-tsvg",
        "/tmp/tesis_m2t_tug9mq8r/candidate.puml"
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
      "duration_seconds": 2.4459389910007303,
      "artifact_sha256": "da01d4a6bca283c4337a42f03ec2c17b1b4ce7487b2cd6ed74f7f017130ab48c",
      "artifact": "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/fase5/resultados/contexto_jsonl_codex_v1/proyectos/JAVA/SmartRecipe/evidencias_fase5/JAVA_SmartRecipe_2026-11-24_07-08-17_954211.svg"
    }
  },
  "l1": {
    "status": "passed",
    "metric_variant": "l1-hierarchy-offline-v1",
    "metrics": {
      "l1_metric_version": "l1-hierarchy-offline-v1",
      "l1_status": "completed",
      "l1_reference_node_count": 14,
      "l1_predicted_node_count": 25,
      "l1_reference_edge_count": 4,
      "l1_predicted_edge_count": 49,
      "l1_node_coverage": 0.785714,
      "l1_gen_precision": 1.0,
      "l1_edge_precision": 0.473684,
      "l1_edge_recall": 0.5,
      "l1_edge_f1": 0.486486,
      "l1_boundary_accuracy": 0.818182,
      "l1_matched_group_count": 11,
      "l1_structural_similarity": 69.565217,
      "l1_structural_discrepancy": 28,
      "l1_structural_denominator": 92,
      "l1_unmatched_reference_node_count": 3,
      "l1_unmatched_predicted_node_count": 1,
      "l1_matched_node_count": 24,
      "l1_layer_disagreement_count": 2,
      "l1_unmatched_reference_edge_count": 2,
      "l1_unmatched_predicted_edge_count": 20,
      "l1_comparable_reference_edge_count": 4,
      "l1_comparable_predicted_edge_count": 38,
      "l1_covered_reference_edge_count": 2,
      "l1_supported_predicted_edge_count": 18,
      "l1_excluded_internal_reference_edge_count": 0,
      "l1_excluded_internal_predicted_edge_count": 11,
      "l1_reference_grouping_node_count": 6,
      "l1_reference_container_edge_count": 4,
      "l1_reference_undirected_edge_count": 0,
      "l1_reference_duplicate_edge_count": 0,
      "l1_reference_layout_edge_count": 0,
      "l1_predicted_grouping_node_count": 5,
      "l1_predicted_container_edge_count": 0,
      "l1_predicted_undirected_edge_count": 0,
      "l1_predicted_duplicate_edge_count": 0,
      "l1_predicted_layout_edge_count": 0,
      "l1_alignment_metric_version": "l1-correspondence-v2",
      "l1_reference_graph_node_count": 20,
      "l1_reference_unanchored_edge_count": 0,
      "l1_reference_included_container_edge_count": 4,
      "l1_predicted_graph_node_count": 30,
      "l1_predicted_unanchored_edge_count": 4,
      "l1_predicted_included_container_edge_count": 0,
      "l1_god_ratio": 0.04
    },
    "edge_audit": {
      "precision": 0.47368421052631576,
      "recall": 0.5,
      "f1": 0.4864864864864865,
      "reference_edges": [
        [
          "Frontend UI::Recipe App",
          "Global::Business Layer (Spring Boot Framework)"
        ],
        [
          "Global::Business Layer (Spring Boot Framework)",
          "Global::Data Layer"
        ],
        [
          "Global::Data Layer",
          "Global::Database"
        ],
        [
          "Global::Database",
          "Global::Runtime Environment"
        ]
      ],
      "predicted_edges": [
        [
          "application::Interfaz de aplicación del backend",
          "business::Servicio de administración de contenido"
        ],
        [
          "application::Interfaz de aplicación del backend",
          "business::Servicio de administración de cuentas"
        ],
        [
          "application::Interfaz de aplicación del backend",
          "business::Servicio de análisis nutricional"
        ],
        [
          "application::Interfaz de aplicación del backend",
          "business::Servicio de búsqueda de recetas"
        ],
        [
          "application::Interfaz de aplicación del backend",
          "business::Servicio de comunidad"
        ],
        [
          "application::Interfaz de aplicación del backend",
          "business::Servicio de envíos y moderación"
        ],
        [
          "application::Interfaz de aplicación del backend",
          "business::Servicio de identidad y acceso"
        ],
        [
          "application::Interfaz de aplicación del backend",
          "business::Servicio de planificación y seguimiento dietético"
        ],
        [
          "application::Interfaz de aplicación del backend",
          "business::Servicio de recomendaciones"
        ],
        [
          "application::Interfaz de aplicación del backend",
          "business::Servicio de reconocimiento de alimentos"
        ],
        [
          "application::Interfaz de aplicación del backend",
          "data::Repositorio de comercios"
        ],
        [
          "business::Servicio de administración de contenido",
          "business::Servicio de identidad y acceso"
        ],
        [
          "business::Servicio de administración de contenido",
          "data::Repositorio de operaciones administrativas"
        ],
        [
          "business::Servicio de administración de contenido",
          "data::Repositorio de recetas"
        ],
        [
          "business::Servicio de administración de cuentas",
          "data::Repositorio de identidad"
        ],
        [
          "business::Servicio de análisis nutricional",
          "data::Repositorio de actividad y recomendaciones"
        ],
        [
          "business::Servicio de análisis nutricional",
          "data::Repositorio de nutrición y restricciones"
        ],
        [
          "business::Servicio de análisis nutricional",
          "data::Repositorio de recetas"
        ],
        [
          "business::Servicio de búsqueda de recetas",
          "data::Repositorio de actividad y recomendaciones"
        ],
        [
          "business::Servicio de búsqueda de recetas",
          "data::Repositorio de recetas"
        ],
        [
          "business::Servicio de comunidad",
          "data::Repositorio de comercios"
        ],
        [
          "business::Servicio de comunidad",
          "data::Repositorio de comunidad"
        ],
        [
          "business::Servicio de envíos y moderación",
          "business::Servicio de comunidad"
        ],
        [
          "business::Servicio de envíos y moderación",
          "business::Servicio de identidad y acceso"
        ],
        [
          "business::Servicio de envíos y moderación",
          "data::Repositorio de actividad y recomendaciones"
        ],
        [
          "business::Servicio de envíos y moderación",
          "data::Repositorio de comunidad"
        ],
        [
          "business::Servicio de identidad y acceso",
          "data::Repositorio de identidad"
        ],
        [
          "business::Servicio de planificación y seguimiento dietético",
          "data::Repositorio de nutrición y restricciones"
        ],
        [
          "business::Servicio de planificación y seguimiento dietético",
          "data::Repositorio de recetas"
        ],
        [
          "business::Servicio de planificación y seguimiento dietético",
          "data::Repositorio de salud y seguimiento"
        ],
        [
          "business::Servicio de recomendaciones",
          "data::Repositorio de actividad y recomendaciones"
        ],
        [
          "business::Servicio de reconocimiento de alimentos",
          "business::Motor de inferencia de alimentos"
        ],
        [
          "business::Servicio de reconocimiento de alimentos",
          "data::Repositorio de actividad y recomendaciones"
        ],
        [
          "business::Servicio de reconocimiento de alimentos",
          "data::Repositorio de recetas"
        ],
        [
          "data::Repositorio de recetas",
          "data::Caché del backend"
        ],
        [
          "operations::Arranque y recuperación del backend",
          "data::Adaptador de persistencia"
        ],
        [
          "operations::Arranque y recuperación del backend",
          "data::Caché del backend"
        ],
        [
          "presentation::Cliente móvil",
          "application::Interfaz de aplicación del backend"
        ]
      ],
      "covered_reference_edges": [
        [
          "Global::Business Layer (Spring Boot Framework)",
          "Global::Data Layer"
        ],
        [
          "Global::Data Layer",
          "Global::Database"
        ]
      ],
      "supported_predicted_edges": [
        [
          "business::Servicio de administración de contenido",
          "data::Repositorio de operaciones administrativas"
        ],
        [
          "business::Servicio de administración de contenido",
          "data::Repositorio de recetas"
        ],
        [
          "business::Servicio de administración de cuentas",
          "data::Repositorio de identidad"
        ],
        [
          "business::Servicio de análisis nutricional",
          "data::Repositorio de actividad y recomendaciones"
        ],
        [
          "business::Servicio de análisis nutricional",
          "data::Repositorio de nutrición y restricciones"
        ],
        [
          "business::Servicio de análisis nutricional",
          "data::Repositorio de recetas"
        ],
        [
          "business::Servicio de búsqueda de recetas",
          "data::Repositorio de actividad y recomendaciones"
        ],
        [
          "business::Servicio de búsqueda de recetas",
          "data::Repositorio de recetas"
        ],
        [
          "business::Servicio de comunidad",
          "data::Repositorio de comercios"
        ],
        [
          "business::Servicio de comunidad",
          "data::Repositorio de comunidad"
        ],
        [
          "business::Servicio de envíos y moderación",
          "data::Repositorio de actividad y recomendaciones"
        ],
        [
          "business::Servicio de envíos y moderación",
          "data::Repositorio de comunidad"
        ],
        [
          "business::Servicio de identidad y acceso",
          "data::Repositorio de identidad"
        ],
        [
          "business::Servicio de planificación y seguimiento dietético",
          "data::Repositorio de nutrición y restricciones"
        ],
        [
          "business::Servicio de planificación y seguimiento dietético",
          "data::Repositorio de recetas"
        ],
        [
          "business::Servicio de planificación y seguimiento dietético",
          "data::Repositorio de salud y seguimiento"
        ],
        [
          "business::Servicio de recomendaciones",
          "data::Repositorio de actividad y recomendaciones"
        ],
        [
          "data::Repositorio de recetas",
          "data::Caché del backend"
        ]
      ],
      "unmatched_reference_edges": [
        [
          "Frontend UI::Recipe App",
          "Global::Business Layer (Spring Boot Framework)"
        ],
        [
          "Global::Database",
          "Global::Runtime Environment"
        ]
      ],
      "unmatched_predicted_edges": [
        [
          "application::Interfaz de aplicación del backend",
          "business::Servicio de administración de contenido"
        ],
        [
          "application::Interfaz de aplicación del backend",
          "business::Servicio de administración de cuentas"
        ],
        [
          "application::Interfaz de aplicación del backend",
          "business::Servicio de análisis nutricional"
        ],
        [
          "application::Interfaz de aplicación del backend",
          "business::Servicio de búsqueda de recetas"
        ],
        [
          "application::Interfaz de aplicación del backend",
          "business::Servicio de comunidad"
        ],
        [
          "application::Interfaz de aplicación del backend",
          "business::Servicio de envíos y moderación"
        ],
        [
          "application::Interfaz de aplicación del backend",
          "business::Servicio de identidad y acceso"
        ],
        [
          "application::Interfaz de aplicación del backend",
          "business::Servicio de planificación y seguimiento dietético"
        ],
        [
          "application::Interfaz de aplicación del backend",
          "business::Servicio de recomendaciones"
        ],
        [
          "application::Interfaz de aplicación del backend",
          "business::Servicio de reconocimiento de alimentos"
        ],
        [
          "application::Interfaz de aplicación del backend",
          "data::Repositorio de comercios"
        ],
        [
          "business::Servicio de administración de contenido",
          "business::Servicio de identidad y acceso"
        ],
        [
          "business::Servicio de envíos y moderación",
          "business::Servicio de comunidad"
        ],
        [
          "business::Servicio de envíos y moderación",
          "business::Servicio de identidad y acceso"
        ],
        [
          "business::Servicio de reconocimiento de alimentos",
          "business::Motor de inferencia de alimentos"
        ],
        [
          "business::Servicio de reconocimiento de alimentos",
          "data::Repositorio de actividad y recomendaciones"
        ],
        [
          "business::Servicio de reconocimiento de alimentos",
          "data::Repositorio de recetas"
        ],
        [
          "operations::Arranque y recuperación del backend",
          "data::Adaptador de persistencia"
        ],
        [
          "operations::Arranque y recuperación del backend",
          "data::Caché del backend"
        ],
        [
          "presentation::Cliente móvil",
          "application::Interfaz de aplicación del backend"
        ]
      ],
      "internal_reference_edges": [],
      "internal_predicted_edges": [
        [
          "business::Servicio de administración de cuentas",
          "business::Servicio de identidad y acceso"
        ],
        [
          "data::Repositorio de actividad y recomendaciones",
          "data::Adaptador de persistencia"
        ],
        [
          "data::Repositorio de comercios",
          "data::Adaptador de persistencia"
        ],
        [
          "data::Repositorio de comunidad",
          "data::Adaptador de persistencia"
        ],
        [
          "data::Repositorio de identidad",
          "data::Adaptador de persistencia"
        ],
        [
          "data::Repositorio de nutrición y restricciones",
          "data::Adaptador de persistencia"
        ],
        [
          "data::Repositorio de operaciones administrativas",
          "data::Adaptador de persistencia"
        ],
        [
          "data::Repositorio de recetas",
          "data::Adaptador de persistencia"
        ],
        [
          "data::Repositorio de salud y seguimiento",
          "data::Adaptador de persistencia"
        ],
        [
          "operations::Arranque y recuperación del backend",
          "application::Interfaz de aplicación del backend"
        ],
        [
          "presentation::Cliente móvil",
          "presentation::Procesador local de imágenes"
        ]
      ],
      "reference_witnesses": [
        {
          "edge_index": 1,
          "counterpart_index": 12,
          "source_group": 0,
          "target_group": 6
        },
        {
          "edge_index": 2,
          "counterpart_index": 34,
          "source_group": 6,
          "target_group": 7
        }
      ],
      "predicted_witnesses": [
        {
          "edge_index": 12,
          "counterpart_index": 1,
          "source_group": 0,
          "target_group": 6
        },
        {
          "edge_index": 13,
          "counterpart_index": 1,
          "source_group": 0,
          "target_group": 6
        },
        {
          "edge_index": 14,
          "counterpart_index": 1,
          "source_group": 5,
          "target_group": 6
        },
        {
          "edge_index": 15,
          "counterpart_index": 1,
          "source_group": 2,
          "target_group": 6
        },
        {
          "edge_index": 16,
          "counterpart_index": 1,
          "source_group": 2,
          "target_group": 6
        },
        {
          "edge_index": 17,
          "counterpart_index": 1,
          "source_group": 2,
          "target_group": 6
        },
        {
          "edge_index": 18,
          "counterpart_index": 1,
          "source_group": 3,
          "target_group": 6
        },
        {
          "edge_index": 19,
          "counterpart_index": 1,
          "source_group": 3,
          "target_group": 6
        },
        {
          "edge_index": 20,
          "counterpart_index": 1,
          "source_group": 1,
          "target_group": 6
        },
        {
          "edge_index": 21,
          "counterpart_index": 1,
          "source_group": 1,
          "target_group": 6
        },
        {
          "edge_index": 24,
          "counterpart_index": 1,
          "source_group": 0,
          "target_group": 6
        },
        {
          "edge_index": 25,
          "counterpart_index": 1,
          "source_group": 0,
          "target_group": 6
        },
        {
          "edge_index": 26,
          "counterpart_index": 1,
          "source_group": 5,
          "target_group": 6
        },
        {
          "edge_index": 27,
          "counterpart_index": 1,
          "source_group": 2,
          "target_group": 6
        },
        {
          "edge_index": 28,
          "counterpart_index": 1,
          "source_group": 2,
          "target_group": 6
        },
        {
          "edge_index": 29,
          "counterpart_index": 1,
          "source_group": 2,
          "target_group": 6
        },
        {
          "edge_index": 30,
          "counterpart_index": 1,
          "source_group": 4,
          "target_group": 6
        },
        {
          "edge_index": 34,
          "counterpart_index": 2,
          "source_group": 6,
          "target_group": 7
        }
      ],
      "reference_endpoint_anchors": {
        "Business Layer (Spring Boot Framework)::Modules": [
          0,
          1,
          2,
          3,
          4,
          5
        ],
        "Business Layer (Spring Boot Framework)::Modules::Admin Audit": [
          0
        ],
        "Business Layer (Spring Boot Framework)::Modules::Community Sharing": [
          1
        ],
        "Business Layer (Spring Boot Framework)::Modules::Health Management": [
          2
        ],
        "Business Layer (Spring Boot Framework)::Modules::Recipe Search": [
          3
        ],
        "Business Layer (Spring Boot Framework)::Modules::Smart Recommendation": [
          4
        ],
        "Business Layer (Spring Boot Framework)::Modules::User Information": [
          5
        ],
        "Data Layer::Data Cleaning": [],
        "Data Layer::Dataset": [],
        "Data Layer::Read/Write Database": [
          6
        ],
        "Database::MySQL": [],
        "Database::Redis": [
          7
        ],
        "Frontend UI::Recipe App": [
          8
        ],
        "Global::Business Layer (Spring Boot Framework)": [
          0,
          1,
          2,
          3,
          4,
          5
        ],
        "Global::Data Layer": [
          6
        ],
        "Global::Database": [
          7
        ],
        "Global::Frontend UI": [
          8
        ],
        "Global::Runtime Environment": [
          9,
          10
        ],
        "Runtime Environment::Flask Service": [
          9
        ],
        "Runtime Environment::Springboot Service": [
          10
        ]
      },
      "predicted_endpoint_anchors": {
        "Global::application": [
          10
        ],
        "Global::business": [
          0,
          1,
          2,
          3,
          4,
          5,
          9
        ],
        "Global::data": [
          6,
          7
        ],
        "Global::operations": [
          10
        ],
        "Global::presentation": [
          8
        ],
        "application::Interfaz de aplicación del backend": [
          10
        ],
        "business::Motor de inferencia de alimentos": [
          9
        ],
        "business::Servicio de administración de contenido": [
          0
        ],
        "business::Servicio de administración de cuentas": [
          5
        ],
        "business::Servicio de análisis nutricional": [
          2
        ],
        "business::Servicio de búsqueda de recetas": [
          3
        ],
        "business::Servicio de comunidad": [
          1
        ],
        "business::Servicio de envíos y moderación": [
          0
        ],
        "business::Servicio de identidad y acceso": [
          5
        ],
        "business::Servicio de planificación y seguimiento dietético": [
          2
        ],
        "business::Servicio de recomendaciones": [
          4
        ],
        "business::Servicio de reconocimiento de alimentos": [],
        "data::Adaptador de persistencia": [
          6
        ],
        "data::Caché del backend": [
          7
        ],
        "data::Repositorio de actividad y recomendaciones": [
          6
        ],
        "data::Repositorio de comercios": [
          6
        ],
        "data::Repositorio de comunidad": [
          6
        ],
        "data::Repositorio de identidad": [
          6
        ],
        "data::Repositorio de nutrición y restricciones": [
          6
        ],
        "data::Repositorio de operaciones administrativas": [
          6
        ],
        "data::Repositorio de recetas": [
          6
        ],
        "data::Repositorio de salud y seguimiento": [
          6
        ],
        "operations::Arranque y recuperación del backend": [
          10
        ],
        "presentation::Cliente móvil": [
          8
        ],
        "presentation::Procesador local de imágenes": [
          8
        ]
      },
      "reference_unanchored_edges": [],
      "predicted_unanchored_edges": [
        [
          "application::Interfaz de aplicación del backend",
          "business::Servicio de reconocimiento de alimentos"
        ],
        [
          "business::Servicio de reconocimiento de alimentos",
          "business::Motor de inferencia de alimentos"
        ],
        [
          "business::Servicio de reconocimiento de alimentos",
          "data::Repositorio de actividad y recomendaciones"
        ],
        [
          "business::Servicio de reconocimiento de alimentos",
          "data::Repositorio de recetas"
        ]
      ]
    },
    "alignment_source": "judge",
    "alignment_file": "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/fase5/resultados/contexto_jsonl_codex_v1/proyectos/JAVA/SmartRecipe/evidencias_benchmark/l1-3c42dd1cb7cc27a182d9528c033a6e674ccabee8fb26805a037afea32ebca345.json",
    "alignment_provenance": {
      "fingerprint": "d0b9595f631ea475bfad7c6775907967ec1033c85d3b8323603919ab3fe37537",
      "model": "gpt-6.2-sol",
      "metric_version": "l1-correspondence-v2",
      "validation_attempts": 1,
      "judge": {
        "transport": "codex-cli",
        "auth": "chatgpt",
        "model": "gpt-6.2-sol",
        "reasoning_effort": "medium"
      }
    },
    "alignment_data_sha256": "d1b28f367d0b0776370ae3115da5789caf7d90684ca01492f9d8bb0e20038274"
  },
  "l2": {
    "status": "passed",
    "model": "gpt-6.2-sol",
    "source": "judge",
    "evidence_file": "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/fase5/resultados/contexto_jsonl_codex_v1/proyectos/JAVA/SmartRecipe/evidencias_benchmark/l2-11deab74ecd31e04dadc7082c2fc092aabad8cd13c64ead1cc2ab14f4c11c603.json",
    "metrics": {
      "l2_status": "completed",
      "l2_completeness_score": 2,
      "l2_completeness_reasoning": "CMP03, CMP08, CMP22 y CMP23 representan responsabilidades genéricas y omiten las tecnologías obligatorias Spring Boot, Flask, Redis y MySQL (C-006 a C-009). La conexión CMP01 → CMP03 omite Ajax y la interacción directa (C-004), y los paquetes dejan implícita la distinción entre las capas de control y servicio (C-005). Falta el suministro de datos a empresas de restauración (FR-016), y la distribución comunitaria deja ambiguo el envío a otros usuarios tras la aprobación (FR-009). CMP17 aborda la atomicidad del envío comunitario, pero el alta administrativa pasa por CMP20 → CMP10 sin mostrar cómo se confirma en conjunto la receta y su imagen (FR-012, NFR-010). Los flujos principales de reconocimiento, búsqueda, nutrición, moderación y recomendación sí están representados.",
      "l2_faithfulness_score": 3,
      "l2_faithfulness_reasoning": "CMP08 presenta la salida del modelo como una clasificación o un rechazo, mientras que la interfaz del SRS indica que el modelo recibe vectores de matrices de imágenes preprocesadas y calcula recetas. CMP17 atribuye al repositorio el almacenamiento de las propias imágenes, aunque DR-003 solo prescribe guardar sus URL. CMP22 elige el catálogo como ámbito de caché y su invalidación tras cambios, y CMP24 añade la reconstrucción bajo demanda. NFR-004 y NFR-009 respaldan la caché y el reinicio, respectivamente, pero dejan abiertas esas políticas. CMP25 añade persistencia de conjuntos de datos y estados de atención de feedback. El SRS respalda la carga y la atención, pero no prescribe conservar esos datos de esa forma. El preprocesamiento local, la moderación previa a la publicación y las fuentes de recomendación sí tienen apoyo directo en FR-003, FR-009, FR-011 y FR-013.",
      "l2_architectural_rationality_score": 3,
      "l2_architectural_rationality_reasoning": "El motor CMP08 queda dentro del paquete business sin un límite de ejecución que permita verificar la separación entre la lógica Spring Boot y el servicio Flask (C-006, C-007). CMP03 consulta directamente CMP21, con lo que la consulta de comercios atraviesa la capa de datos sin un servicio intermedio, aunque el mismo repositorio ya se usa desde CMP16. CMP04 aplica la verificación con código al inicio de sesión sin resolver cómo se concilia el acceso administrativo de FR-001 con la autenticación exclusivamente por cuenta y contraseña de NFR-007. Las etiquetas de persistencia atómica tampoco delimitan el ciclo de vida de la imagen ni el fallo parcial entre imagen y receta (NFR-010). La separación del preprocesamiento local, la inferencia y la consulta del catálogo, así como la publicación condicionada a la aprobación, asigna responsabilidades coherentes con FR-003 y FR-009.",
      "l2_traceability_score": 3,
      "l2_traceability_reasoning": "Los identificadores SmartRecipe-R no aparecen en el SRS suministrado. Las fuentes adjuntas permiten verificar varios enlaces, como CMP02 con FR-003 y CMP18 con FR-011, AD-004 y DR-014. Otras asociaciones son imprecisas. CMP03 cita NFR-010 para validar la estructura de entradas, lo que no demuestra atomicidad, y CMP25 cita FR-012 y FR-014, que no sustentan la persistencia de conjuntos de datos ni del estado de atención. CMP08, CMP22 y CMP23 carecen de las trazas directas a C-007, C-009 y C-008, respectivamente. Las dependencias llevan etiquetas descriptivas sin referencias propias, lo que dificulta comprobar afirmaciones como la atomicidad de la revisión en CMP15 → CMP17.",
      "l2_readability_score": 3,
      "l2_readability_reasoning": "Los paquetes permiten localizar presentación, negocio, datos y operaciones, pero sus nombres dificultan reconocer las cuatro capas prescritas en C-005. El paquete business agrupa la lógica de dominio y el motor de inferencia sin distinguir sus límites de ejecución. Las notas extensas de los 25 componentes repiten trazas y compiten con las 49 dependencias. Los nombres de componentes en español, los paquetes en inglés y las etiquetas como repository y durable_storage hacen menos inmediata la lectura de recorridos como el de reconocimiento (FR-003) y el de envío, revisión y publicación (FR-009, FR-013).",
      "l2_asr_coverage": 0.5741,
      "l2_unsupported_inference_rate": 0.1216,
      "l2_raw_json": "{\"scores\": {\"completeness\": {\"score\": 2, \"reasoning\": \"CMP03, CMP08, CMP22 y CMP23 representan responsabilidades genéricas y omiten las tecnologías obligatorias Spring Boot, Flask, Redis y MySQL (C-006 a C-009). La conexión CMP01 → CMP03 omite Ajax y la interacción directa (C-004), y los paquetes dejan implícita la distinción entre las capas de control y servicio (C-005). Falta el suministro de datos a empresas de restauración (FR-016), y la distribución comunitaria deja ambiguo el envío a otros usuarios tras la aprobación (FR-009). CMP17 aborda la atomicidad del envío comunitario, pero el alta administrativa pasa por CMP20 → CMP10 sin mostrar cómo se confirma en conjunto la receta y su imagen (FR-012, NFR-010). Los flujos principales de reconocimiento, búsqueda, nutrición, moderación y recomendación sí están representados.\"}, \"faithfulness\": {\"score\": 3, \"reasoning\": \"CMP08 presenta la salida del modelo como una clasificación o un rechazo, mientras que la interfaz del SRS indica que el modelo recibe vectores de matrices de imágenes preprocesadas y calcula recetas. CMP17 atribuye al repositorio el almacenamiento de las propias imágenes, aunque DR-003 solo prescribe guardar sus URL. CMP22 elige el catálogo como ámbito de caché y su invalidación tras cambios, y CMP24 añade la reconstrucción bajo demanda. NFR-004 y NFR-009 respaldan la caché y el reinicio, respectivamente, pero dejan abiertas esas políticas. CMP25 añade persistencia de conjuntos de datos y estados de atención de feedback. El SRS respalda la carga y la atención, pero no prescribe conservar esos datos de esa forma. El preprocesamiento local, la moderación previa a la publicación y las fuentes de recomendación sí tienen apoyo directo en FR-003, FR-009, FR-011 y FR-013.\"}, \"architectural_rationality\": {\"score\": 3, \"reasoning\": \"El motor CMP08 queda dentro del paquete business sin un límite de ejecución que permita verificar la separación entre la lógica Spring Boot y el servicio Flask (C-006, C-007). CMP03 consulta directamente CMP21, con lo que la consulta de comercios atraviesa la capa de datos sin un servicio intermedio, aunque el mismo repositorio ya se usa desde CMP16. CMP04 aplica la verificación con código al inicio de sesión sin resolver cómo se concilia el acceso administrativo de FR-001 con la autenticación exclusivamente por cuenta y contraseña de NFR-007. Las etiquetas de persistencia atómica tampoco delimitan el ciclo de vida de la imagen ni el fallo parcial entre imagen y receta (NFR-010). La separación del preprocesamiento local, la inferencia y la consulta del catálogo, así como la publicación condicionada a la aprobación, asigna responsabilidades coherentes con FR-003 y FR-009.\"}, \"traceability\": {\"score\": 3, \"reasoning\": \"Los identificadores SmartRecipe-R no aparecen en el SRS suministrado. Las fuentes adjuntas permiten verificar varios enlaces, como CMP02 con FR-003 y CMP18 con FR-011, AD-004 y DR-014. Otras asociaciones son imprecisas. CMP03 cita NFR-010 para validar la estructura de entradas, lo que no demuestra atomicidad, y CMP25 cita FR-012 y FR-014, que no sustentan la persistencia de conjuntos de datos ni del estado de atención. CMP08, CMP22 y CMP23 carecen de las trazas directas a C-007, C-009 y C-008, respectivamente. Las dependencias llevan etiquetas descriptivas sin referencias propias, lo que dificulta comprobar afirmaciones como la atomicidad de la revisión en CMP15 → CMP17.\"}, \"readability\": {\"score\": 3, \"reasoning\": \"Los paquetes permiten localizar presentación, negocio, datos y operaciones, pero sus nombres dificultan reconocer las cuatro capas prescritas en C-005. El paquete business agrupa la lógica de dominio y el motor de inferencia sin distinguir sus límites de ejecución. Las notas extensas de los 25 componentes repiten trazas y compiten con las 49 dependencias. Los nombres de componentes en español, los paquetes en inglés y las etiquetas como repository y durable_storage hacen menos inmediata la lectura de recorridos como el de reconocimiento (FR-003) y el de envío, revisión y publicación (FR-009, FR-013).\"}}, \"metrics\": {\"asr_coverage\": 0.5741, \"unsupported_inference_rate\": 0.1216}}",
      "l2_raw_response": "{\n  \"scores\": {\n    \"completeness\": {\n      \"score\": 2,\n      \"reasoning\": \"CMP03, CMP08, CMP22 y CMP23 representan responsabilidades genéricas y omiten las tecnologías obligatorias Spring Boot, Flask, Redis y MySQL (C-006 a C-009). La conexión CMP01 → CMP03 omite Ajax y la interacción directa (C-004), y los paquetes dejan implícita la distinción entre las capas de control y servicio (C-005). Falta el suministro de datos a empresas de restauración (FR-016), y la distribución comunitaria deja ambiguo el envío a otros usuarios tras la aprobación (FR-009). CMP17 aborda la atomicidad del envío comunitario, pero el alta administrativa pasa por CMP20 → CMP10 sin mostrar cómo se confirma en conjunto la receta y su imagen (FR-012, NFR-010). Los flujos principales de reconocimiento, búsqueda, nutrición, moderación y recomendación sí están representados.\"\n    },\n    \"faithfulness\": {\n      \"score\": 3,\n      \"reasoning\": \"CMP08 presenta la salida del modelo como una clasificación o un rechazo, mientras que la interfaz del SRS indica que el modelo recibe vectores de matrices de imágenes preprocesadas y calcula recetas. CMP17 atribuye al repositorio el almacenamiento de las propias imágenes, aunque DR-003 solo prescribe guardar sus URL. CMP22 elige el catálogo como ámbito de caché y su invalidación tras cambios, y CMP24 añade la reconstrucción bajo demanda. NFR-004 y NFR-009 respaldan la caché y el reinicio, respectivamente, pero dejan abiertas esas políticas. CMP25 añade persistencia de conjuntos de datos y estados de atención de feedback. El SRS respalda la carga y la atención, pero no prescribe conservar esos datos de esa forma. El preprocesamiento local, la moderación previa a la publicación y las fuentes de recomendación sí tienen apoyo directo en FR-003, FR-009, FR-011 y FR-013.\"\n    },\n    \"architectural_rationality\": {\n      \"score\": 3,\n      \"reasoning\": \"El motor CMP08 queda dentro del paquete business sin un límite de ejecución que permita verificar la separación entre la lógica Spring Boot y el servicio Flask (C-006, C-007). CMP03 consulta directamente CMP21, con lo que la consulta de comercios atraviesa la capa de datos sin un servicio intermedio, aunque el mismo repositorio ya se usa desde CMP16. CMP04 aplica la verificación con código al inicio de sesión sin resolver cómo se concilia el acceso administrativo de FR-001 con la autenticación exclusivamente por cuenta y contraseña de NFR-007. Las etiquetas de persistencia atómica tampoco delimitan el ciclo de vida de la imagen ni el fallo parcial entre imagen y receta (NFR-010). La separación del preprocesamiento local, la inferencia y la consulta del catálogo, así como la publicación condicionada a la aprobación, asigna responsabilidades coherentes con FR-003 y FR-009.\"\n    },\n    \"traceability\": {\n      \"score\": 3,\n      \"reasoning\": \"Los identificadores SmartRecipe-R no aparecen en el SRS suministrado. Las fuentes adjuntas permiten verificar varios enlaces, como CMP02 con FR-003 y CMP18 con FR-011, AD-004 y DR-014. Otras asociaciones son imprecisas. CMP03 cita NFR-010 para validar la estructura de entradas, lo que no demuestra atomicidad, y CMP25 cita FR-012 y FR-014, que no sustentan la persistencia de conjuntos de datos ni del estado de atención. CMP08, CMP22 y CMP23 carecen de las trazas directas a C-007, C-009 y C-008, respectivamente. Las dependencias llevan etiquetas descriptivas sin referencias propias, lo que dificulta comprobar afirmaciones como la atomicidad de la revisión en CMP15 → CMP17.\"\n    },\n    \"readability\": {\n      \"score\": 3,\n      \"reasoning\": \"Los paquetes permiten localizar presentación, negocio, datos y operaciones, pero sus nombres dificultan reconocer las cuatro capas prescritas en C-005. El paquete business agrupa la lógica de dominio y el motor de inferencia sin distinguir sus límites de ejecución. Las notas extensas de los 25 componentes repiten trazas y compiten con las 49 dependencias. Los nombres de componentes en español, los paquetes en inglés y las etiquetas como repository y durable_storage hacen menos inmediata la lectura de recorridos como el de reconocimiento (FR-003) y el de envío, revisión y publicación (FR-009, FR-013).\"\n    }\n  },\n  \"metrics\": {\n    \"asr_coverage\": 0.5741,\n    \"unsupported_inference_rate\": 0.1216\n  }\n}",
      "l2_normalized_json": "{\"scores\": {\"completeness\": {\"score\": 2, \"reasoning\": \"CMP03, CMP08, CMP22 y CMP23 representan responsabilidades genéricas y omiten las tecnologías obligatorias Spring Boot, Flask, Redis y MySQL (C-006 a C-009). La conexión CMP01 → CMP03 omite Ajax y la interacción directa (C-004), y los paquetes dejan implícita la distinción entre las capas de control y servicio (C-005). Falta el suministro de datos a empresas de restauración (FR-016), y la distribución comunitaria deja ambiguo el envío a otros usuarios tras la aprobación (FR-009). CMP17 aborda la atomicidad del envío comunitario, pero el alta administrativa pasa por CMP20 → CMP10 sin mostrar cómo se confirma en conjunto la receta y su imagen (FR-012, NFR-010). Los flujos principales de reconocimiento, búsqueda, nutrición, moderación y recomendación sí están representados.\"}, \"faithfulness\": {\"score\": 3, \"reasoning\": \"CMP08 presenta la salida del modelo como una clasificación o un rechazo, mientras que la interfaz del SRS indica que el modelo recibe vectores de matrices de imágenes preprocesadas y calcula recetas. CMP17 atribuye al repositorio el almacenamiento de las propias imágenes, aunque DR-003 solo prescribe guardar sus URL. CMP22 elige el catálogo como ámbito de caché y su invalidación tras cambios, y CMP24 añade la reconstrucción bajo demanda. NFR-004 y NFR-009 respaldan la caché y el reinicio, respectivamente, pero dejan abiertas esas políticas. CMP25 añade persistencia de conjuntos de datos y estados de atención de feedback. El SRS respalda la carga y la atención, pero no prescribe conservar esos datos de esa forma. El preprocesamiento local, la moderación previa a la publicación y las fuentes de recomendación sí tienen apoyo directo en FR-003, FR-009, FR-011 y FR-013.\"}, \"architectural_rationality\": {\"score\": 3, \"reasoning\": \"El motor CMP08 queda dentro del paquete business sin un límite de ejecución que permita verificar la separación entre la lógica Spring Boot y el servicio Flask (C-006, C-007). CMP03 consulta directamente CMP21, con lo que la consulta de comercios atraviesa la capa de datos sin un servicio intermedio, aunque el mismo repositorio ya se usa desde CMP16. CMP04 aplica la verificación con código al inicio de sesión sin resolver cómo se concilia el acceso administrativo de FR-001 con la autenticación exclusivamente por cuenta y contraseña de NFR-007. Las etiquetas de persistencia atómica tampoco delimitan el ciclo de vida de la imagen ni el fallo parcial entre imagen y receta (NFR-010). La separación del preprocesamiento local, la inferencia y la consulta del catálogo, así como la publicación condicionada a la aprobación, asigna responsabilidades coherentes con FR-003 y FR-009.\"}, \"traceability\": {\"score\": 3, \"reasoning\": \"Los identificadores SmartRecipe-R no aparecen en el SRS suministrado. Las fuentes adjuntas permiten verificar varios enlaces, como CMP02 con FR-003 y CMP18 con FR-011, AD-004 y DR-014. Otras asociaciones son imprecisas. CMP03 cita NFR-010 para validar la estructura de entradas, lo que no demuestra atomicidad, y CMP25 cita FR-012 y FR-014, que no sustentan la persistencia de conjuntos de datos ni del estado de atención. CMP08, CMP22 y CMP23 carecen de las trazas directas a C-007, C-009 y C-008, respectivamente. Las dependencias llevan etiquetas descriptivas sin referencias propias, lo que dificulta comprobar afirmaciones como la atomicidad de la revisión en CMP15 → CMP17.\"}, \"readability\": {\"score\": 3, \"reasoning\": \"Los paquetes permiten localizar presentación, negocio, datos y operaciones, pero sus nombres dificultan reconocer las cuatro capas prescritas en C-005. El paquete business agrupa la lógica de dominio y el motor de inferencia sin distinguir sus límites de ejecución. Las notas extensas de los 25 componentes repiten trazas y compiten con las 49 dependencias. Los nombres de componentes en español, los paquetes en inglés y las etiquetas como repository y durable_storage hacen menos inmediata la lectura de recorridos como el de reconocimiento (FR-003) y el de envío, revisión y publicación (FR-009, FR-013).\"}}, \"metrics\": {\"asr_coverage\": 0.5741, \"unsupported_inference_rate\": 0.1216}}",
      "l2_format_repaired": false,
      "l2_error": null,
      "l2_requirement_coverage": 1.0,
      "l2_requirement_coverage_percent": 100.0,
      "l2_requirement_coverage_status": "completed",
      "l2_requirement_coverage_error": null,
      "l2_requirement_coverage_version": "reqcov-main-responsibility-v1",
      "l2_requirement_count": 21,
      "l2_covered_requirement_count": 21,
      "l2_requirement_assessments_json": "[{\"req_id\": \"SmartRecipe-R001-A\", \"main_responsibility\": \"User registration, credential and permission validation, and persistence of profiles, roles, and session state.\", \"covered\": 1, \"evidence\": [\"Registrar usuarios, verificar cuenta, contraseña y código en el inicio de sesión, y validar la identidad seleccionada, el estado de sesión y los permisos requeridos para cada operación protegida.\", \"Persistir perfiles, roles y estados de sesión\"], \"reason\": \"The identity service handles registration and login validation, and the identity repository stores profiles, roles, and session state.\"}, {\"req_id\": \"SmartRecipe-R001-B\", \"main_responsibility\": \"Batch management of user accounts restricted to authenticated administrators.\", \"covered\": 1, \"evidence\": [\"Exigir identidad administrativa autenticada antes de ejecutar operaciones por lotes sobre cuentas de usuario y rechazar solicitudes sin los permisos requeridos.\", \"CMP05 --> CMP04 : administrator_authorization\"], \"reason\": \"The account administration service checks administrator authorization before performing batch operations and rejects unauthorized requests.\"}, {\"req_id\": \"SmartRecipe-R002\", \"main_responsibility\": \"Photo-based recipe recognition with local image preprocessing, backend inference, recipe lookup, and non-food rejection feedback.\", \"covered\": 1, \"evidence\": [\"Preprocesar y validar en el dispositivo las fotos destinadas al reconocimiento antes de enviarlas al backend\", \"CMP07 --> CMP08 : model_inference\", \"devolver un motivo de rechazo cuando la imagen no contiene comida y combinar el resultado válido con recetas que incluyan ingredientes y pasos.\"], \"reason\": \"The local processor prepares photos, and the recognition service uses backend inference to return recipe details or explain a rejection.\"}, {\"req_id\": \"SmartRecipe-R003\", \"main_responsibility\": \"Keyword recipe search with relevance ranking and feedback when there are no matches.\", \"covered\": 1, \"evidence\": [\"Buscar recetas por palabras clave para usuarios autenticados, ordenar las coincidencias por relevancia, informar cuando no existan resultados y registrar la actividad de búsqueda.\"], \"reason\": \"The recipe search service explicitly handles keyword matching, relevance ordering, and no-result feedback.\"}, {\"req_id\": \"SmartRecipe-R004-A\", \"main_responsibility\": \"Nutrition and calorie analysis of recognized recipes using retained ingredient data.\", \"covered\": 1, \"evidence\": [\"Calcular el aporte nutricional y calórico de las recetas reconocidas\", \"Conservar y consultar los datos nutricionales y calóricos por ingrediente\", \"CMP11 --> CMP12 : nutrition_and_restriction_lookup\"], \"reason\": \"The nutrition analysis service calculates recipe nutrition and calories using data retained in the nutrition repository.\"}, {\"req_id\": \"SmartRecipe-R004-B\", \"main_responsibility\": \"Storage and application of ingredient-pair restriction rules to warn users about recipe combinations.\", \"covered\": 1, \"evidence\": [\"las reglas de restricción por pares de ingredientes.\", \"evaluar sus pares de ingredientes según las reglas almacenadas y devolver las advertencias aplicables.\"], \"reason\": \"The nutrition repository stores ingredient-pair rules, and the nutrition analysis service applies them and returns warnings.\"}, {\"req_id\": \"SmartRecipe-R004-C\", \"main_responsibility\": \"Personalized nutrition advice and meal-level calorie planning using recipe, nutrition, and retained health data.\", \"covered\": 1, \"evidence\": [\"Combinar datos de recetas, nutrición y salud personal para generar consejos y planes con metas calóricas por comida según las necesidades y condiciones del usuario.\", \"Conservar perfiles de salud, registros de análisis, planes y seguimientos diarios vinculados al usuario\"], \"reason\": \"The dietary planning service combines the required data for personalized advice and plans, and the health repository retains profiles and analysis records.\"}, {\"req_id\": \"SmartRecipe-R004-D\", \"main_responsibility\": \"Daily diet-plan check-ins and end-of-cycle diet evaluation, calorie analysis, and follow-up advice.\", \"covered\": 1, \"evidence\": [\"Registrar el seguimiento diario y, al cerrar el ciclo, usarlo para evaluar la dieta, analizar las calorías y generar consejos posteriores.\"], \"reason\": \"The dietary planning and tracking service records daily follow-up and uses it to evaluate the diet at the end of the cycle.\"}, {\"req_id\": \"SmartRecipe-R005\", \"main_responsibility\": \"Recipe submission, administrator review, outcome notification, and distribution of approved content.\", \"covered\": 1, \"evidence\": [\"Validar los envíos de texto e imágenes de usuarios autenticados, gestionar la aprobación o el rechazo por administradores autorizados, comunicar el resultado al autor y habilitar la distribución comunitaria del contenido aprobado.\", \"CMP15 --> CMP17 : atomic_submission_and_review_persistence\"], \"reason\": \"The moderation service manages the submission and review workflow, and the community repository persists submissions and review decisions.\"}, {\"req_id\": \"SmartRecipe-R006\", \"main_responsibility\": \"Browsing shared recipes and persisting likes and comments.\", \"covered\": 1, \"evidence\": [\"Distribuir y listar recetas compartidas aprobadas, aceptar y registrar reacciones y comentarios sobre ellas\", \"CMP16 --> CMP17 : approved_content_lookup_and_interaction_persistence\"], \"reason\": \"The community service lists shared recipes and records reactions and comments through the community repository.\"}, {\"req_id\": \"SmartRecipe-R007\", \"main_responsibility\": \"Generating and retaining recipe or user recommendations based on recommendation features, activity history, and follows.\", \"covered\": 1, \"evidence\": [\"Generar recomendaciones de recetas o usuarios a partir de características de recomendación, el historial de consultas, búsquedas, análisis y comparticiones, y las relaciones de seguimiento. Guardar las recomendaciones generadas.\", \"CMP18 --> CMP19 : recommendation_inputs_and_results\"], \"reason\": \"The recommendation service uses the specified features, histories, and follows, and its repository retains the inputs and generated recommendations.\"}, {\"req_id\": \"SmartRecipe-R008\", \"main_responsibility\": \"Authorized administrator management of recipe additions, dataset uploads, and user feedback.\", \"covered\": 1, \"evidence\": [\"Verificar los permisos administrativos y gestionar el alta de recetas en el catálogo, la carga de conjuntos de datos y la atención de comentarios de usuarios.\", \"CMP20 --> CMP04 : administrator_authorization\", \"CMP20 --> CMP25 : dataset_and_feedback_persistence\"], \"reason\": \"The content administration service checks administrator authorization and handles catalog additions, dataset uploads, and user feedback.\"}, {\"req_id\": \"SmartRecipe-R009\", \"main_responsibility\": \"Retention of merchant coordinates and display of merchant locations on a map in community or merchant views.\", \"covered\": 1, \"evidence\": [\"Conservar la información de los comercios y sus coordenadas geográficas\", \"Mostrar las ubicaciones de comercios en un mapa al consultar contenido comunitario o comercial\", \"CMP16 --> CMP21 : community_merchant_location_lookup\"], \"reason\": \"The merchant repository supplies stored coordinates, and the mobile client displays merchant locations on a map in the relevant views.\"}, {\"req_id\": \"SmartRecipe-R011\", \"main_responsibility\": \"An Android and iOS mobile interface that communicates with backend services.\", \"covered\": 1, \"evidence\": [\"Ofrecer una interfaz para Android e iOS\", \"CMP01 --> CMP03 : backend_service_request\"], \"reason\": \"The mobile client explicitly targets both platforms and sends requests through the backend application interface.\"}, {\"req_id\": \"SmartRecipe-R012-A\", \"main_responsibility\": \"Usable mobile workflows for uploading photos and obtaining recipe information.\", \"covered\": 1, \"evidence\": [\"con un flujo claro de selección y envío de fotos, consulta de recetas y presentación de ingredientes, pasos y mensajes de rechazo.\", \"CMP01 --> CMP02 : local_image_preprocessing\", \"comunicar al cliente las causas de rechazo local.\"], \"reason\": \"The client is assigned the photo-to-recipe workflow, with on-device preprocessing and actionable rejection feedback.\"}, {\"req_id\": \"SmartRecipe-R012-B\", \"main_responsibility\": \"Immediate restart after non-hardware faults with preservation of persistent data.\", \"covered\": 1, \"evidence\": [\"permitir su reinicio inmediato tras fallos no físicos, reabriendo el estado persistente confirmado\", \"CMP24 --> CMP23 : persistent_state_reopening\"], \"reason\": \"The recovery component restarts the backend and reopens committed state through the persistence adapter.\"}, {\"req_id\": \"SmartRecipe-R013-A\", \"main_responsibility\": \"Protection of personal information and uploaded photos against unauthorized third-party disclosure.\", \"covered\": 1, \"evidence\": [\"limitar el acceso a datos personales y fotografías a operaciones autorizadas.\", \"asociar las solicitudes protegidas con la identidad validada\", \"limitar las respuestas a datos autorizados.\"], \"reason\": \"The backend binds protected requests to validated identities, limits returned data, and restricts access to stored personal information and photos.\"}, {\"req_id\": \"SmartRecipe-R013-B\", \"main_responsibility\": \"Rejection of improper operations and invalid writes, with atomic persistence of recipe and image uploads.\", \"covered\": 1, \"evidence\": [\"comprobar la estructura de las entradas\", \"validar escrituras y confirmar de forma atómica las actualizaciones compuestas.\", \"Guardar de forma atómica el texto, las imágenes y el estado inicial de revisión de cada envío validado.\"], \"reason\": \"The application interface and persistence adapter validate inputs and writes, while the community repository commits each submission as a single unit.\"}, {\"req_id\": \"SmartRecipe-R014-A\", \"main_responsibility\": \"Backend data caching to improve processing performance.\", \"covered\": 1, \"evidence\": [\"CMP10 --> CMP22 : catalog_cache_lookup_and_invalidation\", \"Reutilizar datos de lectura frecuente del catálogo para acelerar su procesamiento e invalidar las entradas afectadas por cambios confirmados.\"], \"reason\": \"The backend cache reuses frequently read catalog data and invalidates entries after confirmed changes.\"}, {\"req_id\": \"SmartRecipe-R014-B\", \"main_responsibility\": \"Backend deployment portability across mainstream operating systems.\", \"covered\": 1, \"evidence\": [\"Iniciar el backend en sistemas operativos de uso común mediante una configuración portable\"], \"reason\": \"The backend startup component uses portable configuration to support common operating systems.\"}, {\"req_id\": \"SmartRecipe-R014-C\", \"main_responsibility\": \"Extensibility of data representations, backend interfaces, and frontend layout.\", \"covered\": 1, \"evidence\": [\"mantener la disposición visual desacoplada de las interfaces del backend.\", \"Exponer contratos extensibles para el cliente móvil\", \"Aislar las representaciones persistentes de los contratos de aplicación\"], \"reason\": \"The client layout and persistence representations are decoupled from application contracts, and the backend interface explicitly supports contract extension.\"}]",
      "l2_requirement_coverage_raw_response": "{\n  \"requirement_assessments\": [\n    {\n      \"req_id\": \"SmartRecipe-R001-A\",\n      \"main_responsibility\": \"User registration, credential and permission validation, and persistence of profiles, roles, and session state.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Registrar usuarios, verificar cuenta, contraseña y código en el inicio de sesión, y validar la identidad seleccionada, el estado de sesión y los permisos requeridos para cada operación protegida.\",\n        \"Persistir perfiles, roles y estados de sesión\"\n      ],\n      \"reason\": \"The identity service handles registration and login validation, and the identity repository stores profiles, roles, and session state.\"\n    },\n    {\n      \"req_id\": \"SmartRecipe-R001-B\",\n      \"main_responsibility\": \"Batch management of user accounts restricted to authenticated administrators.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Exigir identidad administrativa autenticada antes de ejecutar operaciones por lotes sobre cuentas de usuario y rechazar solicitudes sin los permisos requeridos.\",\n        \"CMP05 --> CMP04 : administrator_authorization\"\n      ],\n      \"reason\": \"The account administration service checks administrator authorization before performing batch operations and rejects unauthorized requests.\"\n    },\n    {\n      \"req_id\": \"SmartRecipe-R002\",\n      \"main_responsibility\": \"Photo-based recipe recognition with local image preprocessing, backend inference, recipe lookup, and non-food rejection feedback.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Preprocesar y validar en el dispositivo las fotos destinadas al reconocimiento antes de enviarlas al backend\",\n        \"CMP07 --> CMP08 : model_inference\",\n        \"devolver un motivo de rechazo cuando la imagen no contiene comida y combinar el resultado válido con recetas que incluyan ingredientes y pasos.\"\n      ],\n      \"reason\": \"The local processor prepares photos, and the recognition service uses backend inference to return recipe details or explain a rejection.\"\n    },\n    {\n      \"req_id\": \"SmartRecipe-R003\",\n      \"main_responsibility\": \"Keyword recipe search with relevance ranking and feedback when there are no matches.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Buscar recetas por palabras clave para usuarios autenticados, ordenar las coincidencias por relevancia, informar cuando no existan resultados y registrar la actividad de búsqueda.\"\n      ],\n      \"reason\": \"The recipe search service explicitly handles keyword matching, relevance ordering, and no-result feedback.\"\n    },\n    {\n      \"req_id\": \"SmartRecipe-R004-A\",\n      \"main_responsibility\": \"Nutrition and calorie analysis of recognized recipes using retained ingredient data.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Calcular el aporte nutricional y calórico de las recetas reconocidas\",\n        \"Conservar y consultar los datos nutricionales y calóricos por ingrediente\",\n        \"CMP11 --> CMP12 : nutrition_and_restriction_lookup\"\n      ],\n      \"reason\": \"The nutrition analysis service calculates recipe nutrition and calories using data retained in the nutrition repository.\"\n    },\n    {\n      \"req_id\": \"SmartRecipe-R004-B\",\n      \"main_responsibility\": \"Storage and application of ingredient-pair restriction rules to warn users about recipe combinations.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"las reglas de restricción por pares de ingredientes.\",\n        \"evaluar sus pares de ingredientes según las reglas almacenadas y devolver las advertencias aplicables.\"\n      ],\n      \"reason\": \"The nutrition repository stores ingredient-pair rules, and the nutrition analysis service applies them and returns warnings.\"\n    },\n    {\n      \"req_id\": \"SmartRecipe-R004-C\",\n      \"main_responsibility\": \"Personalized nutrition advice and meal-level calorie planning using recipe, nutrition, and retained health data.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Combinar datos de recetas, nutrición y salud personal para generar consejos y planes con metas calóricas por comida según las necesidades y condiciones del usuario.\",\n        \"Conservar perfiles de salud, registros de análisis, planes y seguimientos diarios vinculados al usuario\"\n      ],\n      \"reason\": \"The dietary planning service combines the required data for personalized advice and plans, and the health repository retains profiles and analysis records.\"\n    },\n    {\n      \"req_id\": \"SmartRecipe-R004-D\",\n      \"main_responsibility\": \"Daily diet-plan check-ins and end-of-cycle diet evaluation, calorie analysis, and follow-up advice.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Registrar el seguimiento diario y, al cerrar el ciclo, usarlo para evaluar la dieta, analizar las calorías y generar consejos posteriores.\"\n      ],\n      \"reason\": \"The dietary planning and tracking service records daily follow-up and uses it to evaluate the diet at the end of the cycle.\"\n    },\n    {\n      \"req_id\": \"SmartRecipe-R005\",\n      \"main_responsibility\": \"Recipe submission, administrator review, outcome notification, and distribution of approved content.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Validar los envíos de texto e imágenes de usuarios autenticados, gestionar la aprobación o el rechazo por administradores autorizados, comunicar el resultado al autor y habilitar la distribución comunitaria del contenido aprobado.\",\n        \"CMP15 --> CMP17 : atomic_submission_and_review_persistence\"\n      ],\n      \"reason\": \"The moderation service manages the submission and review workflow, and the community repository persists submissions and review decisions.\"\n    },\n    {\n      \"req_id\": \"SmartRecipe-R006\",\n      \"main_responsibility\": \"Browsing shared recipes and persisting likes and comments.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Distribuir y listar recetas compartidas aprobadas, aceptar y registrar reacciones y comentarios sobre ellas\",\n        \"CMP16 --> CMP17 : approved_content_lookup_and_interaction_persistence\"\n      ],\n      \"reason\": \"The community service lists shared recipes and records reactions and comments through the community repository.\"\n    },\n    {\n      \"req_id\": \"SmartRecipe-R007\",\n      \"main_responsibility\": \"Generating and retaining recipe or user recommendations based on recommendation features, activity history, and follows.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Generar recomendaciones de recetas o usuarios a partir de características de recomendación, el historial de consultas, búsquedas, análisis y comparticiones, y las relaciones de seguimiento. Guardar las recomendaciones generadas.\",\n        \"CMP18 --> CMP19 : recommendation_inputs_and_results\"\n      ],\n      \"reason\": \"The recommendation service uses the specified features, histories, and follows, and its repository retains the inputs and generated recommendations.\"\n    },\n    {\n      \"req_id\": \"SmartRecipe-R008\",\n      \"main_responsibility\": \"Authorized administrator management of recipe additions, dataset uploads, and user feedback.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Verificar los permisos administrativos y gestionar el alta de recetas en el catálogo, la carga de conjuntos de datos y la atención de comentarios de usuarios.\",\n        \"CMP20 --> CMP04 : administrator_authorization\",\n        \"CMP20 --> CMP25 : dataset_and_feedback_persistence\"\n      ],\n      \"reason\": \"The content administration service checks administrator authorization and handles catalog additions, dataset uploads, and user feedback.\"\n    },\n    {\n      \"req_id\": \"SmartRecipe-R009\",\n      \"main_responsibility\": \"Retention of merchant coordinates and display of merchant locations on a map in community or merchant views.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Conservar la información de los comercios y sus coordenadas geográficas\",\n        \"Mostrar las ubicaciones de comercios en un mapa al consultar contenido comunitario o comercial\",\n        \"CMP16 --> CMP21 : community_merchant_location_lookup\"\n      ],\n      \"reason\": \"The merchant repository supplies stored coordinates, and the mobile client displays merchant locations on a map in the relevant views.\"\n    },\n    {\n      \"req_id\": \"SmartRecipe-R011\",\n      \"main_responsibility\": \"An Android and iOS mobile interface that communicates with backend services.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Ofrecer una interfaz para Android e iOS\",\n        \"CMP01 --> CMP03 : backend_service_request\"\n      ],\n      \"reason\": \"The mobile client explicitly targets both platforms and sends requests through the backend application interface.\"\n    },\n    {\n      \"req_id\": \"SmartRecipe-R012-A\",\n      \"main_responsibility\": \"Usable mobile workflows for uploading photos and obtaining recipe information.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"con un flujo claro de selección y envío de fotos, consulta de recetas y presentación de ingredientes, pasos y mensajes de rechazo.\",\n        \"CMP01 --> CMP02 : local_image_preprocessing\",\n        \"comunicar al cliente las causas de rechazo local.\"\n      ],\n      \"reason\": \"The client is assigned the photo-to-recipe workflow, with on-device preprocessing and actionable rejection feedback.\"\n    },\n    {\n      \"req_id\": \"SmartRecipe-R012-B\",\n      \"main_responsibility\": \"Immediate restart after non-hardware faults with preservation of persistent data.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"permitir su reinicio inmediato tras fallos no físicos, reabriendo el estado persistente confirmado\",\n        \"CMP24 --> CMP23 : persistent_state_reopening\"\n      ],\n      \"reason\": \"The recovery component restarts the backend and reopens committed state through the persistence adapter.\"\n    },\n    {\n      \"req_id\": \"SmartRecipe-R013-A\",\n      \"main_responsibility\": \"Protection of personal information and uploaded photos against unauthorized third-party disclosure.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"limitar el acceso a datos personales y fotografías a operaciones autorizadas.\",\n        \"asociar las solicitudes protegidas con la identidad validada\",\n        \"limitar las respuestas a datos autorizados.\"\n      ],\n      \"reason\": \"The backend binds protected requests to validated identities, limits returned data, and restricts access to stored personal information and photos.\"\n    },\n    {\n      \"req_id\": \"SmartRecipe-R013-B\",\n      \"main_responsibility\": \"Rejection of improper operations and invalid writes, with atomic persistence of recipe and image uploads.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"comprobar la estructura de las entradas\",\n        \"validar escrituras y confirmar de forma atómica las actualizaciones compuestas.\",\n        \"Guardar de forma atómica el texto, las imágenes y el estado inicial de revisión de cada envío validado.\"\n      ],\n      \"reason\": \"The application interface and persistence adapter validate inputs and writes, while the community repository commits each submission as a single unit.\"\n    },\n    {\n      \"req_id\": \"SmartRecipe-R014-A\",\n      \"main_responsibility\": \"Backend data caching to improve processing performance.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"CMP10 --> CMP22 : catalog_cache_lookup_and_invalidation\",\n        \"Reutilizar datos de lectura frecuente del catálogo para acelerar su procesamiento e invalidar las entradas afectadas por cambios confirmados.\"\n      ],\n      \"reason\": \"The backend cache reuses frequently read catalog data and invalidates entries after confirmed changes.\"\n    },\n    {\n      \"req_id\": \"SmartRecipe-R014-B\",\n      \"main_responsibility\": \"Backend deployment portability across mainstream operating systems.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Iniciar el backend en sistemas operativos de uso común mediante una configuración portable\"\n      ],\n      \"reason\": \"The backend startup component uses portable configuration to support common operating systems.\"\n    },\n    {\n      \"req_id\": \"SmartRecipe-R014-C\",\n      \"main_responsibility\": \"Extensibility of data representations, backend interfaces, and frontend layout.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"mantener la disposición visual desacoplada de las interfaces del backend.\",\n        \"Exponer contratos extensibles para el cliente móvil\",\n        \"Aislar las representaciones persistentes de los contratos de aplicación\"\n      ],\n      \"reason\": \"The client layout and persistence representations are decoupled from application contracts, and the backend interface explicitly supports contract extension.\"\n    }\n  ]\n}",
      "l2_input_signature": "bb8668db213eb26f1391b0a34baa5aa85c6c63eb2ae88d03eb482d21752b0404",
      "judge_metadata": {
        "transport": "codex-cli",
        "auth": "chatgpt",
        "model": "gpt-6.2-sol",
        "reasoning_effort": "medium"
      }
    }
  },
  "hashes": {
    "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/R2ABench/Dataset/E-R2A/JAVA/SmartRecipe/req_final.jsonl": "2331c1a50df7fcff5bb0ce5ef91a90176e94cc194efd72e65b81df45e2e917a7",
    "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/R2ABench/Dataset/E-R2A/JAVA/SmartRecipe/AD/ad.puml": "3737f70c5575977b2b5f16fd78d123b66ab2ad4cce932edffd9a140f90a0519d",
    "experimentos/contexto_jsonl_codex_v1/salidas/JAVA/SmartRecipe/3_modelo_validado.json": "c8ea735d09b5e0df450da1cc8c03fb2784f822bd9ef84f76e6d56ac0d7becc07",
    "experimentos/contexto_jsonl_codex_v1/salidas/JAVA/SmartRecipe/4_codigo_final.puml": "0ca374b47453932fbf8ded92c54f970632e51d9aedffdce3d4681c1aab53a64a",
    "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/R2ABench/Dataset/E-R2A/JAVA/SmartRecipe/checked_srs.md": "08865ef07fc09fdcd93691d95b0bb8c9f413377d6175b2808cf28eb59b8df9ed"
  }
}
```


## Tabla comparativa

| # | Lenguaje | Proyecto | Estado operativo | \|R\| entrada | \|R_A\| | \|C\| | \|K\| | Cobertura(R_A) | Revisión estructural | Render SVG | Nodos GT | Relaciones GT | \|C\|/Nodos GT | \|K\|/Rel. GT |
|---:|---|---|---|---:|---:|---:|---:|---:|:---:|:---:|---:|---:|---:|---:|
| 1 | JAVA | ModelSharePlatform | F3 aceptado | 20 | 20 | 22 | 42 | 100.0 % | Conforme | Satisfactorio | 18 | 2 | 1.22 | 21.00 |
| 2 | JAVA | SmartRecipe | F3 aceptado | 21 | 21 | 25 | 49 | 100.0 % | Conforme | Satisfactorio | 20 | 4 | 1.25 | 12.25 |
| | | **Promedio** | | 20.5 | 20.5 | 23.5 | 45.5 | 100.0 % | | | 19 | 3 | 1.24 | 16.62 |

## Evaluación R2ABench

L1 jerárquico usa proporciones de 0 a 1. Las cinco dimensiones de L2 usan escala de 1 a 5. ReqCov se informa en porcentaje.

| Proyecto | L1 | Precisión | Recall | F1 | L2 | Completitud | Fidelidad al SRS | Racionalidad | Trazabilidad | Legibilidad | ReqCov % |
|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|
| JAVA/ModelSharePlatform | passed | 0.184 | 0.500 | 0.269 | passed | 3 | 3 | 3 | 3 | 3 | 100.0 |
| JAVA/SmartRecipe | passed | 0.474 | 0.500 | 0.486 | passed | 2 | 3 | 3 | 3 | 3 | 100.0 |

## Estadísticas descriptivas

| Métrica | n | Media | Mediana | Mín. | Máx. |
|---|---:|---:|---:|---:|---:|
| \|R_A\| (requisitos del modelo) | 2 | 20.5 | 20.5 | 20.0 | 21.0 |
| \|C\| (componentes generados) | 2 | 23.5 | 23.5 | 22.0 | 25.0 |
| \|K\| (conectores generados) | 2 | 45.5 | 45.5 | 42.0 | 49.0 |
| Cobertura(R_A) % | 2 | 100.0 | 100.0 | 100.0 | 100.0 |
| Nodos GT | 2 | 19.0 | 19.0 | 18.0 | 20.0 |
| Relaciones GT | 2 | 3.0 | 3.0 | 2.0 | 4.0 |
| \|C\| / Nodos GT | 2 | 1.24 | 1.24 | 1.22 | 1.25 |
| \|K\| / Relaciones GT | 2 | 16.62 | 16.62 | 12.25 | 21.00 |

## Desglose del Ground Truth (`AD/ad.puml`)

| Proyecto | `rectangle` | `component` | `database` | `package` | `node` | `interface` | **Nodos** | `-->` | `..>` | `--` | `..` | **Relaciones** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| ModelSharePlatform | 8 | 0 | 6 | 4 | 0 | 0 | **18** | 2 | 0 | 0 | 0 | **2** |
| SmartRecipe | 12 | 0 | 2 | 6 | 0 | 0 | **20** | 4 | 0 | 0 | 0 | **4** |
| **Promedio** | 10.0 | 0.0 | 4.0 | 5.0 | 0.0 | 0.0 | 19.0 | 3.0 | 0.0 | 0.0 | 0.0 | 3.0 |

## Incidencias

Ningún proyecto presentó incidencias.

## Definiciones

- **\|R\| entrada**: registros JSON válidos con req_id/requirement; conservación comparada por ID y texto exactos.
- **\|R_A\|**: IDs únicos de requisitos en `3_modelo_validado.json`. Se compara por ID/texto con \|R\| entrada.
- **\|C\| / \|K\|**: componentes y conectores del modelo validado.
- **Cobertura(R_A)** = \|{r ∈ R_A : ∃ c ∈ C, r ∈ c.tracesTo}\| / \|R_A\| × 100. Es una cobertura *declarada*: no prueba que el componente satisfaga el requisito.
- **Revisión estructural del contrato local (no sintaxis oficial)**: el formato plano admite `@startuml`/`@enduml`, nombres escapados, `component` y `-->`. El formato enriquecido añade capas y notas verificadas contra JSON y fuentes del SRS. Ambos comprueban alias, extremos y multiplicidades.
- Esta revisión local no sustituye el L0 completo de R2ABench: sin renderizador no se acredita renderizado.
- Un PUML marcado como **histórico** se revisa como archivo, pero no se acepta ni se incluye en las métricas de modelos validados si tiene un reporte de rechazo de una fase previa.
- **Render SVG**: procesamiento real con PlantUML; `not_run`/`unavailable` no equivalen a aprobación. Evidencias en JSON.
- **Nodos GT**: declaraciones `rectangle`, `component`, `database`, `package`, `node`, `interface` en `AD/ad.puml`. Incluye contenedores (`package`), así que no equivale a \|C\|. Las capas del formato enriquecido se cuentan por separado de los componentes.
- **Relaciones GT**: `-->` sólida dirigida (incluye `->`, `<--`, `-down->`), `..>` punteada dirigida, `--` sólida no dirigida, `..` punteada no dirigida. Se omiten comentarios, notas y leyendas.
- Los cocientes \|C\|/Nodos GT y \|K\|/Rel. GT comparan **tamaño**, no correspondencia. L1 jerárquico y L2 se reportan cuando están configurados y se ejecutan.
- Proyección M2T: alias por ID, nombres escapados y multigrafo dirigido etiquetado; layer, responsibility y tracesTo no se representan visualmente.
- Denominador de cobertura cero: indefinido (null); F3 rechaza requisitos vacíos.
- Los promedios se calculan sobre los proyectos en los que la métrica existe (ver n en la tabla descriptiva).


## Resultados por proyecto

[Abrir el índice de resultados](../INDICE.md).
