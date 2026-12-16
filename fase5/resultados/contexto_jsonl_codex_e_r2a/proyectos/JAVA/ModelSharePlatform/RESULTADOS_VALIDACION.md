# Resultados de validación: 1 proyecto E-R2A

Generado por `fase5_reporte_validacion.py` el 2026-12-01 19:44 (America/Lima).

## Resumen

- Proyectos E-R2A evaluados: **1**
- Modelos aceptados en la fase 3 (`3_modelo_validado.json`): **1/1**
- Modelos con Cobertura(R_A) = 100 %: **1/1**
- Salidas elegibles conformes a gramática local: **1/1**
- Archivos históricos inspeccionados por separado: **0**
- PlantUML renderizados a SVG: **1/1**
- Proyectos con F3, conservación, gramática y fidelidad aprobados: **1/1**
- Renderizador: `/usr/bin/plantuml`

Unidad: carpeta de proyecto; no hay identificadores de intento en estas salidas.
Hashes identifican contenido, no demuestran procedencia común.

| Proyecto | F2/F3 | Conservación | Gramática local | Fidelidad | Motor/sintaxis | Render | Referencia | L1 | L2 |
|---|---|---|---|---|---|---|---|---|---|
| JAVA/ModelSharePlatform | passed | passed | passed | passed | passed | passed | passed | passed | passed |

Total carpetas: 1; elegibles tras F3: 1.
- prior: passed 1/1 totales; evaluados 1/1; estados {'passed': 1}.
- requirements: passed 1/1 totales; evaluados 1/1; estados {'passed': 1}.
- grammar: passed 1/1 totales; evaluados 1/1; estados {'passed': 1}.
- fidelity: passed 1/1 totales; evaluados 1/1; estados {'passed': 1}.
- syntax: passed 1/1 totales; evaluados 1/1; estados {'passed': 1}.
- render: passed 1/1 totales; evaluados 1/1; estados {'passed': 1}.
- reference: passed 1/1 totales; evaluados 1/1; estados {'passed': 1}.
- l1: passed 1/1 totales; evaluados 1/1; estados {'passed': 1}.
- l2: passed 1/1 totales; evaluados 1/1; estados {'passed': 1}.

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
      "duration_seconds": 0.633303600000545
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
      "duration_seconds": 0.1389161229999445
    },
    "syntax": {
      "command": [
        "/usr/bin/plantuml",
        "-charset",
        "UTF-8",
        "-checkonly",
        "/tmp/tesis_m2t_uovzvw47/candidate.puml"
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
      "duration_seconds": 1.1978413990000263
    },
    "render": {
      "command": [
        "/usr/bin/plantuml",
        "-charset",
        "UTF-8",
        "-tsvg",
        "/tmp/tesis_m2t_uovzvw47/candidate.puml"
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
      "duration_seconds": 3.930223866999768,
      "artifact_sha256": "30238f23eb0757bc21290191bbadc36461a5677d567d57d5bda7ea004fa58399",
      "artifact": "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/fase5/resultados/contexto_jsonl_codex_e_r2a/proyectos/JAVA/ModelSharePlatform/evidencias_fase5/JAVA_ModelSharePlatform_2026-12-01_19-43-55_853481.svg"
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
    "alignment_source": "cache",
    "alignment_file": "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/fase5/resultados/contexto_jsonl_codex_e_r2a/proyectos/JAVA/ModelSharePlatform/evidencias_benchmark/l1-9249d14f715caa27e56f607a4f9943bad58e9ca6a919790d82b24b2ac27f4bde.json",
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
    "source": "cache",
    "evidence_file": "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/fase5/resultados/contexto_jsonl_codex_e_r2a/proyectos/JAVA/ModelSharePlatform/evidencias_benchmark/l2-08f451e89dfb8ccdfda7c67a7571a54e54437d611ffbab7fc443277cf16da1a9.json",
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


## Tabla comparativa

| # | Lenguaje | Proyecto | Estado operativo | \|R\| entrada | \|R_A\| | \|C\| | \|K\| | Cobertura(R_A) | Revisión estructural | Render SVG | Nodos GT | Relaciones GT | \|C\|/Nodos GT | \|K\|/Rel. GT |
|---:|---|---|---|---:|---:|---:|---:|---:|:---:|:---:|---:|---:|---:|---:|
| 1 | JAVA | ModelSharePlatform | F3 aceptado | 20 | 20 | 22 | 42 | 100.0 % | Conforme | Satisfactorio | 18 | 2 | 1.22 | 21.00 |
| | | **Promedio** | | 20 | 20 | 22 | 42 | 100.0 % | | | 18 | 2 | 1.22 | 21.00 |

## Evaluación R2ABench

L1 jerárquico usa proporciones de 0 a 1. Las cinco dimensiones de L2 usan escala de 1 a 5. ReqCov se informa en porcentaje.

| Proyecto | L1 | Precisión | Recall | F1 | L2 | Completitud | Fidelidad al SRS | Racionalidad | Trazabilidad | Legibilidad | ReqCov % |
|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|
| JAVA/ModelSharePlatform | passed | 0.184 | 0.500 | 0.269 | passed | 3 | 3 | 3 | 3 | 3 | 100.0 |

## Estadísticas descriptivas

| Métrica | n | Media | Mediana | Mín. | Máx. |
|---|---:|---:|---:|---:|---:|
| \|R_A\| (requisitos del modelo) | 1 | 20.0 | 20.0 | 20.0 | 20.0 |
| \|C\| (componentes generados) | 1 | 22.0 | 22.0 | 22.0 | 22.0 |
| \|K\| (conectores generados) | 1 | 42.0 | 42.0 | 42.0 | 42.0 |
| Cobertura(R_A) % | 1 | 100.0 | 100.0 | 100.0 | 100.0 |
| Nodos GT | 1 | 18.0 | 18.0 | 18.0 | 18.0 |
| Relaciones GT | 1 | 2.0 | 2.0 | 2.0 | 2.0 |
| \|C\| / Nodos GT | 1 | 1.22 | 1.22 | 1.22 | 1.22 |
| \|K\| / Relaciones GT | 1 | 21.00 | 21.00 | 21.00 | 21.00 |

## Desglose del Ground Truth (`AD/ad.puml`)

| Proyecto | `rectangle` | `component` | `database` | `package` | `node` | `interface` | **Nodos** | `-->` | `..>` | `--` | `..` | **Relaciones** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| ModelSharePlatform | 8 | 0 | 6 | 4 | 0 | 0 | **18** | 2 | 0 | 0 | 0 | **2** |
| **Promedio** | 8.0 | 0.0 | 6.0 | 4.0 | 0.0 | 0.0 | 18.0 | 2.0 | 0.0 | 0.0 | 0.0 | 2.0 |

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
