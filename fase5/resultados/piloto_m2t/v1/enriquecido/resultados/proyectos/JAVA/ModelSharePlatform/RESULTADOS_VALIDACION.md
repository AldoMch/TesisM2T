# Resultados de validación: 1 proyecto E-R2A

Generado por `fase5_reporte_validacion.py` el 2026-11-24 05:27 (America/Lima).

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
      "CMP_API_GATEWAY": "CMPAPIGATEWAY",
      "CMP_BLOG_SERVICE": "CMPBLOGSERVICE",
      "CMP_COMMUNITY_SERVICE": "CMPCOMMUNITYSERVICE",
      "CMP_DATASET_SERVICE": "CMPDATASETSERVICE",
      "CMP_FAULT_MONITOR_SERVICE": "CMPFAULTMONITORSERVICE",
      "CMP_FRONTEND": "CMPFRONTEND",
      "CMP_INFERENCE_SERVICE": "CMPINFERENCESERVICE",
      "CMP_MODEL_CATALOG_SERVICE": "CMPMODELCATALOGSERVICE",
      "CMP_OBJECT_STORAGE": "CMPOBJECTSTORAGE",
      "CMP_ORDER_PAYMENT_SERVICE": "CMPORDERPAYMENTSERVICE",
      "CMP_REALTIME_SYNC_SERVICE": "CMPREALTIMESYNCSERVICE",
      "CMP_RECOMMENDER_SERVICE": "CMPRECOMMENDERSERVICE",
      "CMP_RELATIONAL_DATA_STORE": "CMPRELATIONALDATASTORE",
      "CMP_USER_SERVICE": "CMPUSERSERVICE"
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
      "duration_seconds": 0.18390851100048167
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
      "duration_seconds": 0.1302477250001175
    },
    "syntax": {
      "command": [
        "/usr/bin/plantuml",
        "-charset",
        "UTF-8",
        "-checkonly",
        "/tmp/tesis_m2t_r7fy3w_o/candidate.puml"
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
      "duration_seconds": 0.6345178029996532
    },
    "render": {
      "command": [
        "/usr/bin/plantuml",
        "-charset",
        "UTF-8",
        "-tsvg",
        "/tmp/tesis_m2t_r7fy3w_o/candidate.puml"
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
      "duration_seconds": 1.8058097350003663,
      "artifact_sha256": "04a59ef9532ffc7681160d82316497089fb5e5564c8377cce69e187aac700ec1",
      "artifact": "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/fase5/resultados/piloto_m2t/v1/enriquecido/resultados/proyectos/JAVA/ModelSharePlatform/evidencias_fase5/JAVA_ModelSharePlatform_2026-11-24_05-27-32_774456.svg"
    }
  },
  "l1": {
    "status": "passed",
    "metric_variant": "l1-hierarchy-offline-v1",
    "metrics": {
      "l1_metric_version": "l1-hierarchy-offline-v1",
      "l1_status": "completed",
      "l1_reference_node_count": 14,
      "l1_predicted_node_count": 14,
      "l1_reference_edge_count": 2,
      "l1_predicted_edge_count": 25,
      "l1_node_coverage": 0.928571,
      "l1_gen_precision": 0.785714,
      "l1_edge_precision": 0.25,
      "l1_edge_recall": 0.5,
      "l1_edge_f1": 0.333333,
      "l1_boundary_accuracy": 1.0,
      "l1_matched_group_count": 7,
      "l1_structural_similarity": 60.655738,
      "l1_structural_discrepancy": 24,
      "l1_structural_denominator": 61,
      "l1_unmatched_reference_node_count": 1,
      "l1_unmatched_predicted_node_count": 4,
      "l1_matched_node_count": 10,
      "l1_layer_disagreement_count": 0,
      "l1_unmatched_reference_edge_count": 1,
      "l1_unmatched_predicted_edge_count": 18,
      "l1_comparable_reference_edge_count": 2,
      "l1_comparable_predicted_edge_count": 24,
      "l1_covered_reference_edge_count": 1,
      "l1_supported_predicted_edge_count": 6,
      "l1_excluded_internal_reference_edge_count": 0,
      "l1_excluded_internal_predicted_edge_count": 1,
      "l1_reference_grouping_node_count": 4,
      "l1_reference_container_edge_count": 2,
      "l1_reference_undirected_edge_count": 0,
      "l1_reference_duplicate_edge_count": 0,
      "l1_reference_layout_edge_count": 0,
      "l1_predicted_grouping_node_count": 6,
      "l1_predicted_container_edge_count": 0,
      "l1_predicted_undirected_edge_count": 0,
      "l1_predicted_duplicate_edge_count": 0,
      "l1_predicted_layout_edge_count": 0,
      "l1_alignment_metric_version": "l1-correspondence-v2",
      "l1_reference_graph_node_count": 18,
      "l1_reference_unanchored_edge_count": 0,
      "l1_reference_included_container_edge_count": 2,
      "l1_predicted_graph_node_count": 20,
      "l1_predicted_unanchored_edge_count": 17,
      "l1_predicted_included_container_edge_count": 0,
      "l1_god_ratio": 0.071429
    },
    "edge_audit": {
      "precision": 0.25,
      "recall": 0.5,
      "f1": 0.3333333333333333,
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
          "business::Blog & Comments Service",
          "integration::Real-time Synchronization Service"
        ],
        [
          "business::Blog & Comments Service",
          "persistence::Relational Data Store"
        ],
        [
          "business::Community & Q&A Service",
          "integration::Real-time Synchronization Service"
        ],
        [
          "business::Community & Q&A Service",
          "persistence::Relational Data Store"
        ],
        [
          "business::Dataset Management Service",
          "persistence::Distributed Object Storage"
        ],
        [
          "business::Dataset Management Service",
          "persistence::Relational Data Store"
        ],
        [
          "business::Model Catalog & Review Service",
          "persistence::Distributed Object Storage"
        ],
        [
          "business::Model Catalog & Review Service",
          "persistence::Relational Data Store"
        ],
        [
          "business::Online Model Execution Service",
          "business::Dataset Management Service"
        ],
        [
          "business::Online Model Execution Service",
          "persistence::Distributed Object Storage"
        ],
        [
          "business::Order & Payment Service",
          "persistence::Relational Data Store"
        ],
        [
          "business::User & Social Management Service",
          "persistence::Relational Data Store"
        ],
        [
          "cross-cutting::Fault Monitor & Auto-Recovery System",
          "business::Online Model Execution Service"
        ],
        [
          "cross-cutting::Fault Monitor & Auto-Recovery System",
          "security::API Gateway & Security Layer"
        ],
        [
          "presentation::Single Page Web Application",
          "integration::Real-time Synchronization Service"
        ],
        [
          "presentation::Single Page Web Application",
          "security::API Gateway & Security Layer"
        ],
        [
          "security::API Gateway & Security Layer",
          "business::Blog & Comments Service"
        ],
        [
          "security::API Gateway & Security Layer",
          "business::Community & Q&A Service"
        ],
        [
          "security::API Gateway & Security Layer",
          "business::Dataset Management Service"
        ],
        [
          "security::API Gateway & Security Layer",
          "business::Model Catalog & Review Service"
        ],
        [
          "security::API Gateway & Security Layer",
          "business::Online Model Execution Service"
        ],
        [
          "security::API Gateway & Security Layer",
          "business::Order & Payment Service"
        ],
        [
          "security::API Gateway & Security Layer",
          "business::Recommendation Engine"
        ],
        [
          "security::API Gateway & Security Layer",
          "business::User & Social Management Service"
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
          "business::Blog & Comments Service",
          "persistence::Relational Data Store"
        ],
        [
          "business::Community & Q&A Service",
          "persistence::Relational Data Store"
        ],
        [
          "business::Dataset Management Service",
          "persistence::Relational Data Store"
        ],
        [
          "business::Model Catalog & Review Service",
          "persistence::Relational Data Store"
        ],
        [
          "business::Order & Payment Service",
          "persistence::Relational Data Store"
        ],
        [
          "business::User & Social Management Service",
          "persistence::Relational Data Store"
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
          "business::Blog & Comments Service",
          "integration::Real-time Synchronization Service"
        ],
        [
          "business::Community & Q&A Service",
          "integration::Real-time Synchronization Service"
        ],
        [
          "business::Dataset Management Service",
          "persistence::Distributed Object Storage"
        ],
        [
          "business::Model Catalog & Review Service",
          "persistence::Distributed Object Storage"
        ],
        [
          "business::Online Model Execution Service",
          "business::Dataset Management Service"
        ],
        [
          "business::Online Model Execution Service",
          "persistence::Distributed Object Storage"
        ],
        [
          "cross-cutting::Fault Monitor & Auto-Recovery System",
          "business::Online Model Execution Service"
        ],
        [
          "cross-cutting::Fault Monitor & Auto-Recovery System",
          "security::API Gateway & Security Layer"
        ],
        [
          "presentation::Single Page Web Application",
          "integration::Real-time Synchronization Service"
        ],
        [
          "presentation::Single Page Web Application",
          "security::API Gateway & Security Layer"
        ],
        [
          "security::API Gateway & Security Layer",
          "business::Blog & Comments Service"
        ],
        [
          "security::API Gateway & Security Layer",
          "business::Community & Q&A Service"
        ],
        [
          "security::API Gateway & Security Layer",
          "business::Dataset Management Service"
        ],
        [
          "security::API Gateway & Security Layer",
          "business::Model Catalog & Review Service"
        ],
        [
          "security::API Gateway & Security Layer",
          "business::Online Model Execution Service"
        ],
        [
          "security::API Gateway & Security Layer",
          "business::Order & Payment Service"
        ],
        [
          "security::API Gateway & Security Layer",
          "business::Recommendation Engine"
        ],
        [
          "security::API Gateway & Security Layer",
          "business::User & Social Management Service"
        ]
      ],
      "internal_reference_edges": [],
      "internal_predicted_edges": [
        [
          "business::Online Model Execution Service",
          "business::Model Catalog & Review Service"
        ]
      ],
      "reference_witnesses": [
        {
          "edge_index": 1,
          "counterpart_index": 11,
          "source_group": 2,
          "target_group": 1
        }
      ],
      "predicted_witnesses": [
        {
          "edge_index": 1,
          "counterpart_index": 1,
          "source_group": 3,
          "target_group": 1
        },
        {
          "edge_index": 3,
          "counterpart_index": 1,
          "source_group": 6,
          "target_group": 1
        },
        {
          "edge_index": 5,
          "counterpart_index": 1,
          "source_group": 4,
          "target_group": 1
        },
        {
          "edge_index": 7,
          "counterpart_index": 1,
          "source_group": 5,
          "target_group": 1
        },
        {
          "edge_index": 10,
          "counterpart_index": 1,
          "source_group": 5,
          "target_group": 1
        },
        {
          "edge_index": 11,
          "counterpart_index": 1,
          "source_group": 2,
          "target_group": 1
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
          1
        ],
        "Database Layer\\n(MySQL)::Following Data": [
          1
        ],
        "Database Layer\\n(MySQL)::Model Data": [
          1
        ],
        "Database Layer\\n(MySQL)::Q&A Community Data": [
          1
        ],
        "Database Layer\\n(MySQL)::User Data": [
          1
        ],
        "Global::Browser / Client Layer": [
          0
        ],
        "Global::Database Layer\\n(MySQL)": [
          1
        ],
        "Global::Server Layer\\n(Spring Boot)": [
          2,
          3,
          4,
          5,
          6
        ],
        "Server Layer\\n(Spring Boot)::Core Modules": [
          2,
          3,
          4,
          5,
          6
        ],
        "Server Layer\\n(Spring Boot)::Core Modules::Account Management Module": [
          2
        ],
        "Server Layer\\n(Spring Boot)::Core Modules::Admin Module": [],
        "Server Layer\\n(Spring Boot)::Core Modules::Blog Sharing Module": [
          3
        ],
        "Server Layer\\n(Spring Boot)::Core Modules::Dataset Management Module": [
          4
        ],
        "Server Layer\\n(Spring Boot)::Core Modules::Following Management Module": [
          2
        ],
        "Server Layer\\n(Spring Boot)::Core Modules::Model Management Module": [
          5
        ],
        "Server Layer\\n(Spring Boot)::Core Modules::Q&A Community Module": [
          6
        ]
      },
      "predicted_endpoint_anchors": {
        "Global::business": [
          2,
          3,
          4,
          5,
          6
        ],
        "Global::cross-cutting": [],
        "Global::integration": [],
        "Global::persistence": [
          1
        ],
        "Global::presentation": [
          0
        ],
        "Global::security": [],
        "business::Blog & Comments Service": [
          3
        ],
        "business::Community & Q&A Service": [
          6
        ],
        "business::Dataset Management Service": [
          4
        ],
        "business::Model Catalog & Review Service": [
          5
        ],
        "business::Online Model Execution Service": [
          5
        ],
        "business::Order & Payment Service": [
          5
        ],
        "business::Recommendation Engine": [
          5
        ],
        "business::User & Social Management Service": [
          2
        ],
        "cross-cutting::Fault Monitor & Auto-Recovery System": [],
        "integration::Real-time Synchronization Service": [],
        "persistence::Distributed Object Storage": [],
        "persistence::Relational Data Store": [
          1
        ],
        "presentation::Single Page Web Application": [
          0
        ],
        "security::API Gateway & Security Layer": []
      },
      "reference_unanchored_edges": [],
      "predicted_unanchored_edges": [
        [
          "business::Blog & Comments Service",
          "integration::Real-time Synchronization Service"
        ],
        [
          "business::Community & Q&A Service",
          "integration::Real-time Synchronization Service"
        ],
        [
          "business::Dataset Management Service",
          "persistence::Distributed Object Storage"
        ],
        [
          "business::Model Catalog & Review Service",
          "persistence::Distributed Object Storage"
        ],
        [
          "business::Online Model Execution Service",
          "persistence::Distributed Object Storage"
        ],
        [
          "cross-cutting::Fault Monitor & Auto-Recovery System",
          "business::Online Model Execution Service"
        ],
        [
          "cross-cutting::Fault Monitor & Auto-Recovery System",
          "security::API Gateway & Security Layer"
        ],
        [
          "presentation::Single Page Web Application",
          "integration::Real-time Synchronization Service"
        ],
        [
          "presentation::Single Page Web Application",
          "security::API Gateway & Security Layer"
        ],
        [
          "security::API Gateway & Security Layer",
          "business::Blog & Comments Service"
        ],
        [
          "security::API Gateway & Security Layer",
          "business::Community & Q&A Service"
        ],
        [
          "security::API Gateway & Security Layer",
          "business::Dataset Management Service"
        ],
        [
          "security::API Gateway & Security Layer",
          "business::Model Catalog & Review Service"
        ],
        [
          "security::API Gateway & Security Layer",
          "business::Online Model Execution Service"
        ],
        [
          "security::API Gateway & Security Layer",
          "business::Order & Payment Service"
        ],
        [
          "security::API Gateway & Security Layer",
          "business::Recommendation Engine"
        ],
        [
          "security::API Gateway & Security Layer",
          "business::User & Social Management Service"
        ]
      ]
    },
    "alignment_source": "cache",
    "alignment_file": "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/fase5/resultados/piloto_m2t/v1/enriquecido/resultados/proyectos/JAVA/ModelSharePlatform/evidencias_benchmark/l1-3cda20457503948b7ff529ad8f0dd7b8b18e5a7a078527bb42c3b59e75dc4c20.json",
    "alignment_provenance": {
      "fingerprint": "3a4eda6dee9c87d3c890a34b9e2ba67297d4d0b883cde7d35543daee4ba41756",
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
    "alignment_data_sha256": "cd4c50cbb2cfddb4fb4db0bea7f021cf6a67d377c8420f2031a453d5f0a4bdc5"
  },
  "l2": {
    "status": "passed",
    "model": "gpt-6.2-sol",
    "source": "cache",
    "evidence_file": "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/fase5/resultados/piloto_m2t/v1/enriquecido/resultados/proyectos/JAVA/ModelSharePlatform/evidencias_benchmark/l2-232ada1d40738f3f269b8ace2b9f24340e601c5033a6f4262aead5d7d7833d85.json",
    "metrics": {
      "l2_status": "completed",
      "l2_completeness_score": 2,
      "l2_completeness_reasoning": "FR-003 exige enviar un correo para recuperar la contraseña, pero el diagrama solo asigna la recuperación a User & Social Management Service y omite el envío. Recommendation Engine queda sin acceso al historial de navegación y a los datos de registro exigidos por FR-023 y DR-009. Faltan los objetivos de más de un año de tiempo esperado hasta el fallo (NFR-007), mantenimiento de 1:00 a 4:00 (NFR-008), almacenamiento para más de 10 000 usuarios (NFR-009), 1000 solicitudes por segundo (NFR-010) y recuperación en una hora tras una caída por sobrecarga (NFR-011). También faltan las restricciones de CPU, memoria y disco de C-002 a C-004. El diagrama sí representa las principales áreas funcionales, los dos tipos de persistencia y la compatibilidad con navegadores modernos.",
      "l2_faithfulness_score": 2,
      "l2_faithfulness_reasoning": "Las secciones de interfaces y AD-005 dejan sin definir los protocolos y la topología. El diagrama fija gRPC en ocho enlaces, REST/HTTPS, WebSocket, publicación de eventos y llamadas síncronas sin justificar esas elecciones. También presupone una aplicación de página única, un gateway central y almacenamiento de objetos distribuido. NFR-013 respalda la detección automática de fallos, pero no la selección concreta del gateway y del ejecutor como destinos de los chequeos. FR-018 establece la entrada a revisión y AD-005 deja abierto el proceso, mientras que la nota del catálogo afirma gestionar flujos de revisión. Las funciones de ejecución, persistencia, compras y moderación sí tienen respaldo en el SRS.",
      "l2_architectural_rationality_score": 2,
      "l2_architectural_rationality_reasoning": "Recommendation Engine solo recibe peticiones del gateway y carece de dependencias hacia los datos requeridos por FR-023. Order & Payment Service declara autorizar descargas, pero el diagrama no muestra cómo el acceso a los archivos o la ejecución comprueba las compras previas exigidas por FR-019 y FR-022. Real-time Synchronization Service promete consistencia en tres segundos, aunque solo recibe eventos de blogs y Q&A y no muestra cómo mantiene actualizados los demás estados de la interfaz conforme a NFR-004. El gateway y el servicio de usuarios declaran responsabilidades de autenticación sin una relación que aclare quién valida la sesión y cómo se hacen cumplir AD-001 y AD-002. Los chequeos de salud tampoco muestran una ruta de recuperación tras sobrecarga para NFR-011.",
      "l2_traceability_score": 3,
      "l2_traceability_reasoning": "Todas las notas de componente citan IDs de fuente que existen en el extracto. FR-022 y DR-006 respaldan la responsabilidad del ejecutor, y FR-025 a FR-028 y DR-007 respaldan la gestión de datasets. Los identificadores ModelSharePlatform-R001 a ModelSharePlatform-R013 y sus variantes no aparecen en el SRS y no se pueden verificar como IDs de origen. Las relaciones carecen de trazas propias, incluidas las etiquetadas gRPC y WebSocket. NFR-014 justifica interfaces extensibles, pero su cita no respalda por sí sola el gateway. NFR-004 respalda el plazo de tres segundos, pero su cita no justifica el servicio dedicado ni el protocolo elegido.",
      "l2_readability_score": 3,
      "l2_readability_reasoning": "Los 14 componentes se organizan en paquetes que permiten localizar las responsabilidades principales. Las 25 flechas comparten la misma notación para llamadas, eventos, almacenamiento y chequeos de salud. Ocho repiten la etiqueta gRPC y la nota del almacén relacional acumula diez entradas de traza, lo que dificulta seguir los flujos con sus fuentes. La ausencia de actores visibles hace menos clara la distinción entre las operaciones del usuario general y las del administrador, explícita en AD-001 y AD-002.",
      "l2_asr_coverage": 0.25,
      "l2_unsupported_inference_rate": 0.4872,
      "l2_raw_json": "{\"scores\": {\"completeness\": {\"score\": 2, \"reasoning\": \"FR-003 exige enviar un correo para recuperar la contraseña, pero el diagrama solo asigna la recuperación a User & Social Management Service y omite el envío. Recommendation Engine queda sin acceso al historial de navegación y a los datos de registro exigidos por FR-023 y DR-009. Faltan los objetivos de más de un año de tiempo esperado hasta el fallo (NFR-007), mantenimiento de 1:00 a 4:00 (NFR-008), almacenamiento para más de 10 000 usuarios (NFR-009), 1000 solicitudes por segundo (NFR-010) y recuperación en una hora tras una caída por sobrecarga (NFR-011). También faltan las restricciones de CPU, memoria y disco de C-002 a C-004. El diagrama sí representa las principales áreas funcionales, los dos tipos de persistencia y la compatibilidad con navegadores modernos.\"}, \"faithfulness\": {\"score\": 2, \"reasoning\": \"Las secciones de interfaces y AD-005 dejan sin definir los protocolos y la topología. El diagrama fija gRPC en ocho enlaces, REST/HTTPS, WebSocket, publicación de eventos y llamadas síncronas sin justificar esas elecciones. También presupone una aplicación de página única, un gateway central y almacenamiento de objetos distribuido. NFR-013 respalda la detección automática de fallos, pero no la selección concreta del gateway y del ejecutor como destinos de los chequeos. FR-018 establece la entrada a revisión y AD-005 deja abierto el proceso, mientras que la nota del catálogo afirma gestionar flujos de revisión. Las funciones de ejecución, persistencia, compras y moderación sí tienen respaldo en el SRS.\"}, \"architectural_rationality\": {\"score\": 2, \"reasoning\": \"Recommendation Engine solo recibe peticiones del gateway y carece de dependencias hacia los datos requeridos por FR-023. Order & Payment Service declara autorizar descargas, pero el diagrama no muestra cómo el acceso a los archivos o la ejecución comprueba las compras previas exigidas por FR-019 y FR-022. Real-time Synchronization Service promete consistencia en tres segundos, aunque solo recibe eventos de blogs y Q&A y no muestra cómo mantiene actualizados los demás estados de la interfaz conforme a NFR-004. El gateway y el servicio de usuarios declaran responsabilidades de autenticación sin una relación que aclare quién valida la sesión y cómo se hacen cumplir AD-001 y AD-002. Los chequeos de salud tampoco muestran una ruta de recuperación tras sobrecarga para NFR-011.\"}, \"traceability\": {\"score\": 3, \"reasoning\": \"Todas las notas de componente citan IDs de fuente que existen en el extracto. FR-022 y DR-006 respaldan la responsabilidad del ejecutor, y FR-025 a FR-028 y DR-007 respaldan la gestión de datasets. Los identificadores ModelSharePlatform-R001 a ModelSharePlatform-R013 y sus variantes no aparecen en el SRS y no se pueden verificar como IDs de origen. Las relaciones carecen de trazas propias, incluidas las etiquetadas gRPC y WebSocket. NFR-014 justifica interfaces extensibles, pero su cita no respalda por sí sola el gateway. NFR-004 respalda el plazo de tres segundos, pero su cita no justifica el servicio dedicado ni el protocolo elegido.\"}, \"readability\": {\"score\": 3, \"reasoning\": \"Los 14 componentes se organizan en paquetes que permiten localizar las responsabilidades principales. Las 25 flechas comparten la misma notación para llamadas, eventos, almacenamiento y chequeos de salud. Ocho repiten la etiqueta gRPC y la nota del almacén relacional acumula diez entradas de traza, lo que dificulta seguir los flujos con sus fuentes. La ausencia de actores visibles hace menos clara la distinción entre las operaciones del usuario general y las del administrador, explícita en AD-001 y AD-002.\"}}, \"metrics\": {\"asr_coverage\": 0.25, \"unsupported_inference_rate\": 0.4872}}",
      "l2_raw_response": "{\n  \"scores\": {\n    \"completeness\": {\n      \"score\": 2,\n      \"reasoning\": \"FR-003 exige enviar un correo para recuperar la contraseña, pero el diagrama solo asigna la recuperación a User & Social Management Service y omite el envío. Recommendation Engine queda sin acceso al historial de navegación y a los datos de registro exigidos por FR-023 y DR-009. Faltan los objetivos de más de un año de tiempo esperado hasta el fallo (NFR-007), mantenimiento de 1:00 a 4:00 (NFR-008), almacenamiento para más de 10 000 usuarios (NFR-009), 1000 solicitudes por segundo (NFR-010) y recuperación en una hora tras una caída por sobrecarga (NFR-011). También faltan las restricciones de CPU, memoria y disco de C-002 a C-004. El diagrama sí representa las principales áreas funcionales, los dos tipos de persistencia y la compatibilidad con navegadores modernos.\"\n    },\n    \"faithfulness\": {\n      \"score\": 2,\n      \"reasoning\": \"Las secciones de interfaces y AD-005 dejan sin definir los protocolos y la topología. El diagrama fija gRPC en ocho enlaces, REST/HTTPS, WebSocket, publicación de eventos y llamadas síncronas sin justificar esas elecciones. También presupone una aplicación de página única, un gateway central y almacenamiento de objetos distribuido. NFR-013 respalda la detección automática de fallos, pero no la selección concreta del gateway y del ejecutor como destinos de los chequeos. FR-018 establece la entrada a revisión y AD-005 deja abierto el proceso, mientras que la nota del catálogo afirma gestionar flujos de revisión. Las funciones de ejecución, persistencia, compras y moderación sí tienen respaldo en el SRS.\"\n    },\n    \"architectural_rationality\": {\n      \"score\": 2,\n      \"reasoning\": \"Recommendation Engine solo recibe peticiones del gateway y carece de dependencias hacia los datos requeridos por FR-023. Order & Payment Service declara autorizar descargas, pero el diagrama no muestra cómo el acceso a los archivos o la ejecución comprueba las compras previas exigidas por FR-019 y FR-022. Real-time Synchronization Service promete consistencia en tres segundos, aunque solo recibe eventos de blogs y Q&A y no muestra cómo mantiene actualizados los demás estados de la interfaz conforme a NFR-004. El gateway y el servicio de usuarios declaran responsabilidades de autenticación sin una relación que aclare quién valida la sesión y cómo se hacen cumplir AD-001 y AD-002. Los chequeos de salud tampoco muestran una ruta de recuperación tras sobrecarga para NFR-011.\"\n    },\n    \"traceability\": {\n      \"score\": 3,\n      \"reasoning\": \"Todas las notas de componente citan IDs de fuente que existen en el extracto. FR-022 y DR-006 respaldan la responsabilidad del ejecutor, y FR-025 a FR-028 y DR-007 respaldan la gestión de datasets. Los identificadores ModelSharePlatform-R001 a ModelSharePlatform-R013 y sus variantes no aparecen en el SRS y no se pueden verificar como IDs de origen. Las relaciones carecen de trazas propias, incluidas las etiquetadas gRPC y WebSocket. NFR-014 justifica interfaces extensibles, pero su cita no respalda por sí sola el gateway. NFR-004 respalda el plazo de tres segundos, pero su cita no justifica el servicio dedicado ni el protocolo elegido.\"\n    },\n    \"readability\": {\n      \"score\": 3,\n      \"reasoning\": \"Los 14 componentes se organizan en paquetes que permiten localizar las responsabilidades principales. Las 25 flechas comparten la misma notación para llamadas, eventos, almacenamiento y chequeos de salud. Ocho repiten la etiqueta gRPC y la nota del almacén relacional acumula diez entradas de traza, lo que dificulta seguir los flujos con sus fuentes. La ausencia de actores visibles hace menos clara la distinción entre las operaciones del usuario general y las del administrador, explícita en AD-001 y AD-002.\"\n    }\n  },\n  \"metrics\": {\n    \"asr_coverage\": 0.25,\n    \"unsupported_inference_rate\": 0.4872\n  }\n}",
      "l2_normalized_json": "{\"scores\": {\"completeness\": {\"score\": 2, \"reasoning\": \"FR-003 exige enviar un correo para recuperar la contraseña, pero el diagrama solo asigna la recuperación a User & Social Management Service y omite el envío. Recommendation Engine queda sin acceso al historial de navegación y a los datos de registro exigidos por FR-023 y DR-009. Faltan los objetivos de más de un año de tiempo esperado hasta el fallo (NFR-007), mantenimiento de 1:00 a 4:00 (NFR-008), almacenamiento para más de 10 000 usuarios (NFR-009), 1000 solicitudes por segundo (NFR-010) y recuperación en una hora tras una caída por sobrecarga (NFR-011). También faltan las restricciones de CPU, memoria y disco de C-002 a C-004. El diagrama sí representa las principales áreas funcionales, los dos tipos de persistencia y la compatibilidad con navegadores modernos.\"}, \"faithfulness\": {\"score\": 2, \"reasoning\": \"Las secciones de interfaces y AD-005 dejan sin definir los protocolos y la topología. El diagrama fija gRPC en ocho enlaces, REST/HTTPS, WebSocket, publicación de eventos y llamadas síncronas sin justificar esas elecciones. También presupone una aplicación de página única, un gateway central y almacenamiento de objetos distribuido. NFR-013 respalda la detección automática de fallos, pero no la selección concreta del gateway y del ejecutor como destinos de los chequeos. FR-018 establece la entrada a revisión y AD-005 deja abierto el proceso, mientras que la nota del catálogo afirma gestionar flujos de revisión. Las funciones de ejecución, persistencia, compras y moderación sí tienen respaldo en el SRS.\"}, \"architectural_rationality\": {\"score\": 2, \"reasoning\": \"Recommendation Engine solo recibe peticiones del gateway y carece de dependencias hacia los datos requeridos por FR-023. Order & Payment Service declara autorizar descargas, pero el diagrama no muestra cómo el acceso a los archivos o la ejecución comprueba las compras previas exigidas por FR-019 y FR-022. Real-time Synchronization Service promete consistencia en tres segundos, aunque solo recibe eventos de blogs y Q&A y no muestra cómo mantiene actualizados los demás estados de la interfaz conforme a NFR-004. El gateway y el servicio de usuarios declaran responsabilidades de autenticación sin una relación que aclare quién valida la sesión y cómo se hacen cumplir AD-001 y AD-002. Los chequeos de salud tampoco muestran una ruta de recuperación tras sobrecarga para NFR-011.\"}, \"traceability\": {\"score\": 3, \"reasoning\": \"Todas las notas de componente citan IDs de fuente que existen en el extracto. FR-022 y DR-006 respaldan la responsabilidad del ejecutor, y FR-025 a FR-028 y DR-007 respaldan la gestión de datasets. Los identificadores ModelSharePlatform-R001 a ModelSharePlatform-R013 y sus variantes no aparecen en el SRS y no se pueden verificar como IDs de origen. Las relaciones carecen de trazas propias, incluidas las etiquetadas gRPC y WebSocket. NFR-014 justifica interfaces extensibles, pero su cita no respalda por sí sola el gateway. NFR-004 respalda el plazo de tres segundos, pero su cita no justifica el servicio dedicado ni el protocolo elegido.\"}, \"readability\": {\"score\": 3, \"reasoning\": \"Los 14 componentes se organizan en paquetes que permiten localizar las responsabilidades principales. Las 25 flechas comparten la misma notación para llamadas, eventos, almacenamiento y chequeos de salud. Ocho repiten la etiqueta gRPC y la nota del almacén relacional acumula diez entradas de traza, lo que dificulta seguir los flujos con sus fuentes. La ausencia de actores visibles hace menos clara la distinción entre las operaciones del usuario general y las del administrador, explícita en AD-001 y AD-002.\"}}, \"metrics\": {\"asr_coverage\": 0.25, \"unsupported_inference_rate\": 0.4872}}",
      "l2_format_repaired": false,
      "l2_error": null,
      "l2_requirement_coverage": 0.95,
      "l2_requirement_coverage_percent": 95.0,
      "l2_requirement_coverage_status": "completed",
      "l2_requirement_coverage_error": null,
      "l2_requirement_coverage_version": "reqcov-main-responsibility-v1",
      "l2_requirement_count": 20,
      "l2_covered_requirement_count": 19,
      "l2_requirement_assessments_json": "[{\"req_id\": \"ModelSharePlatform-R001\", \"main_responsibility\": \"Gestionar el ciclo de vida de las cuentas de usuario y persistir sus datos.\", \"covered\": 1, \"evidence\": [\"Responsabilidad declarada: Gestionar el registro, autenticación, recuperación de contraseñas, perfiles de usuario, relaciones de seguimiento y baja administrativa de cuentas.\", \"CMPUSERSERVICE --> CMPRELATIONALDATASTORE : repository\"], \"reason\": \"El servicio de usuarios tiene asignadas las funciones principales de la cuenta y se conecta al almacén relacional.\"}, {\"req_id\": \"ModelSharePlatform-R002\", \"main_responsibility\": \"Gestionar la publicación, edición, eliminación y persistencia de preguntas y respuestas.\", \"covered\": 1, \"evidence\": [\"Responsabilidad declarada: Administrar la publicación, edición, eliminación y persistencia de preguntas y respuestas, así como su moderación.\"], \"reason\": \"El servicio de comunidad tiene asignada explícitamente la gestión del contenido de preguntas y respuestas.\"}, {\"req_id\": \"ModelSharePlatform-R003-A\", \"main_responsibility\": \"Gestionar la publicación y el mantenimiento de artículos de blog y persistir su contenido.\", \"covered\": 1, \"evidence\": [\"Responsabilidad declarada: Administrar artículos de blog, control de comentarios (publicación, edición, borrado autorizado) y soporte para actualización de área de comentarios.\", \"CMPBLOGSERVICE --> CMPRELATIONALDATASTORE : repository\"], \"reason\": \"El servicio de blog administra los artículos y dispone de una conexión al repositorio.\"}, {\"req_id\": \"ModelSharePlatform-R003-B\", \"main_responsibility\": \"Gestionar la publicación, edición y eliminación autorizada de comentarios de blog, con persistencia y actualización de la interfaz.\", \"covered\": 1, \"evidence\": [\"Responsabilidad declarada: Administrar artículos de blog, control de comentarios (publicación, edición, borrado autorizado) y soporte para actualización de área de comentarios.\", \"CMPBLOGSERVICE --> CMPRELATIONALDATASTORE : repository\"], \"reason\": \"El servicio de blog gestiona las operaciones sobre comentarios y la actualización de su área, con acceso al repositorio.\"}, {\"req_id\": \"ModelSharePlatform-R004-A\", \"main_responsibility\": \"Gestionar la carga, revisión y mantenimiento de modelos, con persistencia de archivos, metadatos y estado de revisión.\", \"covered\": 1, \"evidence\": [\"Responsabilidad declarada: Gestionar la subida, metadatos, flujos de revisión, modificación, eliminación y venta de modelos de aprendizaje automático.\", \"CMPMODELCATALOGSERVICE --> CMPOBJECTSTORAGE : storage-access\", \"CMPMODELCATALOGSERVICE --> CMPRELATIONALDATASTORE : repository\"], \"reason\": \"El servicio de catálogo y revisión gestiona el ciclo de vida de los modelos y accede a los almacenes de objetos y datos relacionales.\"}, {\"req_id\": \"ModelSharePlatform-R004-B\", \"main_responsibility\": \"Gestionar la compra y el pago de modelos, registrar las adquisiciones y habilitar su descarga.\", \"covered\": 1, \"evidence\": [\"Responsabilidad declarada: Gestionar el flujo de compras, cobros, registro de adquisiciones y autorización para descarga de modelos comprados.\", \"Responsabilidad declarada: Almacenar y entregar archivos binarios correspondientes a datasets y modelos ejecutables.\"], \"reason\": \"El servicio de pedidos y pagos gestiona las adquisiciones y autoriza las descargas, mientras el almacenamiento de objetos entrega los archivos.\"}, {\"req_id\": \"ModelSharePlatform-R004-C\", \"main_responsibility\": \"Ejecutar modelos en línea con conjuntos de datos de la plataforma o del usuario y devolver sus resultados.\", \"covered\": 1, \"evidence\": [\"Responsabilidad declarada: Orquestar la ejecución en línea de modelos utilizando datasets internos o subidos por el usuario y retornar los resultados.\"], \"reason\": \"El servicio de ejecución en línea tiene asignados ambos orígenes de datos y la devolución de resultados.\"}, {\"req_id\": \"ModelSharePlatform-R004-D\", \"main_responsibility\": \"Personalizar las recomendaciones de modelos con información del perfil y el historial de navegación.\", \"covered\": 1, \"evidence\": [\"Responsabilidad declarada: Generar recomendaciones personalizadas de modelos basadas en perfiles e historial de navegación.\"], \"reason\": \"El motor de recomendaciones tiene asignada la personalización con ambos tipos de información.\"}, {\"req_id\": \"ModelSharePlatform-R005\", \"main_responsibility\": \"Gestionar la carga, descarga y mantenimiento autorizado de conjuntos de datos, con validación de existencia y persistencia.\", \"covered\": 1, \"evidence\": [\"Responsabilidad declarada: Gestionar la carga, almacenamiento, descarga de datasets gratuitos, validación de existencia y ciclo de vida de datasets.\", \"CMPDATASETSERVICE --> CMPOBJECTSTORAGE : storage-access\", \"CMPDATASETSERVICE --> CMPRELATIONALDATASTORE : repository\"], \"reason\": \"El servicio de conjuntos de datos gestiona su ciclo de vida y validación, con acceso a ambos almacenes.\"}, {\"req_id\": \"ModelSharePlatform-R006\", \"main_responsibility\": \"Gestionar y persistir las relaciones de seguimiento entre usuarios.\", \"covered\": 1, \"evidence\": [\"Responsabilidad declarada: Gestionar el registro, autenticación, recuperación de contraseñas, perfiles de usuario, relaciones de seguimiento y baja administrativa de cuentas.\", \"Responsabilidad declarada: Persistir datos transaccionales, perfiles de usuario, metadatos, artículos, comentarios, relaciones sociales y compras.\"], \"reason\": \"El servicio de usuarios gestiona las relaciones de seguimiento y el almacén relacional persiste las relaciones sociales.\"}, {\"req_id\": \"ModelSharePlatform-R007-A\", \"main_responsibility\": \"Permitir la baja de cuentas por administradores autenticados.\", \"covered\": 1, \"evidence\": [\"Responsabilidad declarada: Gestionar el registro, autenticación, recuperación de contraseñas, perfiles de usuario, relaciones de seguimiento y baja administrativa de cuentas.\"], \"reason\": \"El servicio de usuarios tiene asignadas explícitamente la autenticación y la baja administrativa de cuentas.\"}, {\"req_id\": \"ModelSharePlatform-R007-B\", \"main_responsibility\": \"Permitir que administradores autenticados eliminen contenido ilegal de la plataforma.\", \"covered\": 0, \"evidence\": [\"Responsabilidad declarada: Administrar la publicación, edición, eliminación y persistencia de preguntas y respuestas, así como su moderación.\", \"Responsabilidad declarada: Administrar artículos de blog, control de comentarios (publicación, edición, borrado autorizado) y soporte para actualización de área de comentarios.\"], \"reason\": \"La vista muestra moderación y borrado autorizado, pero deja sin asignar la facultad administrativa de retirar contenido ilegal.\"}, {\"req_id\": \"ModelSharePlatform-R008\", \"main_responsibility\": \"Proteger las funciones y los datos de la plataforma frente a operaciones maliciosas e inyecciones.\", \"covered\": 1, \"evidence\": [\"component \\\"API Gateway & Security Layer\\\" as CMPAPIGATEWAY\", \"Responsabilidad declarada: Enrutar peticiones, gestionar autenticación perimetral, prevenir inyecciones y mitigar ataques maliciosos.\"], \"reason\": \"La capa de seguridad perimetral tiene asignadas la autenticación, la prevención de inyecciones y la mitigación de ataques.\"}, {\"req_id\": \"ModelSharePlatform-R009-A\", \"main_responsibility\": \"Ofrecer una interfaz coherente y minimalista que facilite localizar y acceder a las operaciones frecuentes.\", \"covered\": 1, \"evidence\": [\"component \\\"Single Page Web Application\\\" as CMPFRONTEND\", \"Proveer una interfaz de usuario minimalista, accesible\"], \"reason\": \"La aplicación web concentra la presentación y tiene asignado un diseño de interfaz minimalista y accesible.\"}, {\"req_id\": \"ModelSharePlatform-R009-B\", \"main_responsibility\": \"Permitir cambiar el idioma de la interfaz entre chino e inglés.\", \"covered\": 1, \"evidence\": [\"Proveer una interfaz de usuario minimalista, accesible y multilingüe (Chino/Inglés)\"], \"reason\": \"La aplicación web tiene asignada la presentación de la interfaz en los dos idiomas requeridos.\"}, {\"req_id\": \"ModelSharePlatform-R010\", \"main_responsibility\": \"Mantener sincronizados los datos del servidor y de la interfaz dentro de tres segundos.\", \"covered\": 1, \"evidence\": [\"Responsabilidad declarada: Garantizar la consistencia de datos entre el servidor y la interfaz dentro del umbral de tres segundos mediante mecanismos en tiempo real.\", \"CMPBLOGSERVICE --> CMPREALTIMESYNCSERVICE : event-publish\", \"CMPFRONTEND --> CMPREALTIMESYNCSERVICE : WebSocket\"], \"reason\": \"Un servicio de sincronización recibe eventos y se conecta con la interfaz mediante WebSocket.\"}, {\"req_id\": \"ModelSharePlatform-R011\", \"main_responsibility\": \"Restaurar la operación dentro de una hora tras una caída por sobrecarga.\", \"covered\": 1, \"evidence\": [\"component \\\"Fault Monitor & Auto-Recovery System\\\" as CMPFAULTMONITORSERVICE\", \"Responsabilidad declarada: Identificar fallos de forma automática, ejecutar mecanismos de recuperación autónomos y garantizar la restauración operativa tras caídas.\"], \"reason\": \"Un componente dedicado tiene asignada la recuperación autónoma del servicio tras caídas.\"}, {\"req_id\": \"ModelSharePlatform-R012-A\", \"main_responsibility\": \"Facilitar la incorporación de capacidades de negocio mediante componentes modulares e interfaces extensibles.\", \"covered\": 1, \"evidence\": [\"package \\\"business\\\" as CAPA_1 {\", \"CMPAPIGATEWAY --> CMPMODELCATALOGSERVICE : gRPC\", \"CMPAPIGATEWAY --> CMPORDERPAYMENTSERVICE : gRPC\", \"CMPAPIGATEWAY --> CMPRECOMMENDERSERVICE : gRPC\"], \"reason\": \"La separación en servicios de negocio con interfaces gRPC diferenciadas detrás de la pasarela proporciona puntos para incorporar nuevas capacidades.\"}, {\"req_id\": \"ModelSharePlatform-R012-B\", \"main_responsibility\": \"Identificar o gestionar fallos automáticamente, sin intervención manual.\", \"covered\": 1, \"evidence\": [\"CMPFAULTMONITORSERVICE --> CMPAPIGATEWAY : health-check\", \"CMPFAULTMONITORSERVICE --> CMPINFERENCESERVICE : health-check\", \"Responsabilidad declarada: Identificar fallos de forma automática, ejecutar mecanismos de recuperación autónomos y garantizar la restauración operativa tras caídas.\"], \"reason\": \"El monitor tiene asignadas la detección automática y la recuperación autónoma, con comprobaciones de estado de dos servicios.\"}, {\"req_id\": \"ModelSharePlatform-R013\", \"main_responsibility\": \"Dar soporte a navegadores web modernos y excluir Internet Explorer del conjunto soportado.\", \"covered\": 1, \"evidence\": [\"component \\\"Single Page Web Application\\\" as CMPFRONTEND\", \"multilingüe (Chino/Inglés) compatible con navegadores modernos\"], \"reason\": \"La anotación de la aplicación web declara explícitamente la compatibilidad con navegadores modernos.\"}]",
      "l2_requirement_coverage_raw_response": "{\n  \"requirement_assessments\": [\n    {\n      \"req_id\": \"ModelSharePlatform-R001\",\n      \"main_responsibility\": \"Gestionar el ciclo de vida de las cuentas de usuario y persistir sus datos.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Responsabilidad declarada: Gestionar el registro, autenticación, recuperación de contraseñas, perfiles de usuario, relaciones de seguimiento y baja administrativa de cuentas.\",\n        \"CMPUSERSERVICE --> CMPRELATIONALDATASTORE : repository\"\n      ],\n      \"reason\": \"El servicio de usuarios tiene asignadas las funciones principales de la cuenta y se conecta al almacén relacional.\"\n    },\n    {\n      \"req_id\": \"ModelSharePlatform-R002\",\n      \"main_responsibility\": \"Gestionar la publicación, edición, eliminación y persistencia de preguntas y respuestas.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Responsabilidad declarada: Administrar la publicación, edición, eliminación y persistencia de preguntas y respuestas, así como su moderación.\"\n      ],\n      \"reason\": \"El servicio de comunidad tiene asignada explícitamente la gestión del contenido de preguntas y respuestas.\"\n    },\n    {\n      \"req_id\": \"ModelSharePlatform-R003-A\",\n      \"main_responsibility\": \"Gestionar la publicación y el mantenimiento de artículos de blog y persistir su contenido.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Responsabilidad declarada: Administrar artículos de blog, control de comentarios (publicación, edición, borrado autorizado) y soporte para actualización de área de comentarios.\",\n        \"CMPBLOGSERVICE --> CMPRELATIONALDATASTORE : repository\"\n      ],\n      \"reason\": \"El servicio de blog administra los artículos y dispone de una conexión al repositorio.\"\n    },\n    {\n      \"req_id\": \"ModelSharePlatform-R003-B\",\n      \"main_responsibility\": \"Gestionar la publicación, edición y eliminación autorizada de comentarios de blog, con persistencia y actualización de la interfaz.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Responsabilidad declarada: Administrar artículos de blog, control de comentarios (publicación, edición, borrado autorizado) y soporte para actualización de área de comentarios.\",\n        \"CMPBLOGSERVICE --> CMPRELATIONALDATASTORE : repository\"\n      ],\n      \"reason\": \"El servicio de blog gestiona las operaciones sobre comentarios y la actualización de su área, con acceso al repositorio.\"\n    },\n    {\n      \"req_id\": \"ModelSharePlatform-R004-A\",\n      \"main_responsibility\": \"Gestionar la carga, revisión y mantenimiento de modelos, con persistencia de archivos, metadatos y estado de revisión.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Responsabilidad declarada: Gestionar la subida, metadatos, flujos de revisión, modificación, eliminación y venta de modelos de aprendizaje automático.\",\n        \"CMPMODELCATALOGSERVICE --> CMPOBJECTSTORAGE : storage-access\",\n        \"CMPMODELCATALOGSERVICE --> CMPRELATIONALDATASTORE : repository\"\n      ],\n      \"reason\": \"El servicio de catálogo y revisión gestiona el ciclo de vida de los modelos y accede a los almacenes de objetos y datos relacionales.\"\n    },\n    {\n      \"req_id\": \"ModelSharePlatform-R004-B\",\n      \"main_responsibility\": \"Gestionar la compra y el pago de modelos, registrar las adquisiciones y habilitar su descarga.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Responsabilidad declarada: Gestionar el flujo de compras, cobros, registro de adquisiciones y autorización para descarga de modelos comprados.\",\n        \"Responsabilidad declarada: Almacenar y entregar archivos binarios correspondientes a datasets y modelos ejecutables.\"\n      ],\n      \"reason\": \"El servicio de pedidos y pagos gestiona las adquisiciones y autoriza las descargas, mientras el almacenamiento de objetos entrega los archivos.\"\n    },\n    {\n      \"req_id\": \"ModelSharePlatform-R004-C\",\n      \"main_responsibility\": \"Ejecutar modelos en línea con conjuntos de datos de la plataforma o del usuario y devolver sus resultados.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Responsabilidad declarada: Orquestar la ejecución en línea de modelos utilizando datasets internos o subidos por el usuario y retornar los resultados.\"\n      ],\n      \"reason\": \"El servicio de ejecución en línea tiene asignados ambos orígenes de datos y la devolución de resultados.\"\n    },\n    {\n      \"req_id\": \"ModelSharePlatform-R004-D\",\n      \"main_responsibility\": \"Personalizar las recomendaciones de modelos con información del perfil y el historial de navegación.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Responsabilidad declarada: Generar recomendaciones personalizadas de modelos basadas en perfiles e historial de navegación.\"\n      ],\n      \"reason\": \"El motor de recomendaciones tiene asignada la personalización con ambos tipos de información.\"\n    },\n    {\n      \"req_id\": \"ModelSharePlatform-R005\",\n      \"main_responsibility\": \"Gestionar la carga, descarga y mantenimiento autorizado de conjuntos de datos, con validación de existencia y persistencia.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Responsabilidad declarada: Gestionar la carga, almacenamiento, descarga de datasets gratuitos, validación de existencia y ciclo de vida de datasets.\",\n        \"CMPDATASETSERVICE --> CMPOBJECTSTORAGE : storage-access\",\n        \"CMPDATASETSERVICE --> CMPRELATIONALDATASTORE : repository\"\n      ],\n      \"reason\": \"El servicio de conjuntos de datos gestiona su ciclo de vida y validación, con acceso a ambos almacenes.\"\n    },\n    {\n      \"req_id\": \"ModelSharePlatform-R006\",\n      \"main_responsibility\": \"Gestionar y persistir las relaciones de seguimiento entre usuarios.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Responsabilidad declarada: Gestionar el registro, autenticación, recuperación de contraseñas, perfiles de usuario, relaciones de seguimiento y baja administrativa de cuentas.\",\n        \"Responsabilidad declarada: Persistir datos transaccionales, perfiles de usuario, metadatos, artículos, comentarios, relaciones sociales y compras.\"\n      ],\n      \"reason\": \"El servicio de usuarios gestiona las relaciones de seguimiento y el almacén relacional persiste las relaciones sociales.\"\n    },\n    {\n      \"req_id\": \"ModelSharePlatform-R007-A\",\n      \"main_responsibility\": \"Permitir la baja de cuentas por administradores autenticados.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Responsabilidad declarada: Gestionar el registro, autenticación, recuperación de contraseñas, perfiles de usuario, relaciones de seguimiento y baja administrativa de cuentas.\"\n      ],\n      \"reason\": \"El servicio de usuarios tiene asignadas explícitamente la autenticación y la baja administrativa de cuentas.\"\n    },\n    {\n      \"req_id\": \"ModelSharePlatform-R007-B\",\n      \"main_responsibility\": \"Permitir que administradores autenticados eliminen contenido ilegal de la plataforma.\",\n      \"covered\": 0,\n      \"evidence\": [\n        \"Responsabilidad declarada: Administrar la publicación, edición, eliminación y persistencia de preguntas y respuestas, así como su moderación.\",\n        \"Responsabilidad declarada: Administrar artículos de blog, control de comentarios (publicación, edición, borrado autorizado) y soporte para actualización de área de comentarios.\"\n      ],\n      \"reason\": \"La vista muestra moderación y borrado autorizado, pero deja sin asignar la facultad administrativa de retirar contenido ilegal.\"\n    },\n    {\n      \"req_id\": \"ModelSharePlatform-R008\",\n      \"main_responsibility\": \"Proteger las funciones y los datos de la plataforma frente a operaciones maliciosas e inyecciones.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"API Gateway & Security Layer\\\" as CMPAPIGATEWAY\",\n        \"Responsabilidad declarada: Enrutar peticiones, gestionar autenticación perimetral, prevenir inyecciones y mitigar ataques maliciosos.\"\n      ],\n      \"reason\": \"La capa de seguridad perimetral tiene asignadas la autenticación, la prevención de inyecciones y la mitigación de ataques.\"\n    },\n    {\n      \"req_id\": \"ModelSharePlatform-R009-A\",\n      \"main_responsibility\": \"Ofrecer una interfaz coherente y minimalista que facilite localizar y acceder a las operaciones frecuentes.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"Single Page Web Application\\\" as CMPFRONTEND\",\n        \"Proveer una interfaz de usuario minimalista, accesible\"\n      ],\n      \"reason\": \"La aplicación web concentra la presentación y tiene asignado un diseño de interfaz minimalista y accesible.\"\n    },\n    {\n      \"req_id\": \"ModelSharePlatform-R009-B\",\n      \"main_responsibility\": \"Permitir cambiar el idioma de la interfaz entre chino e inglés.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Proveer una interfaz de usuario minimalista, accesible y multilingüe (Chino/Inglés)\"\n      ],\n      \"reason\": \"La aplicación web tiene asignada la presentación de la interfaz en los dos idiomas requeridos.\"\n    },\n    {\n      \"req_id\": \"ModelSharePlatform-R010\",\n      \"main_responsibility\": \"Mantener sincronizados los datos del servidor y de la interfaz dentro de tres segundos.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Responsabilidad declarada: Garantizar la consistencia de datos entre el servidor y la interfaz dentro del umbral de tres segundos mediante mecanismos en tiempo real.\",\n        \"CMPBLOGSERVICE --> CMPREALTIMESYNCSERVICE : event-publish\",\n        \"CMPFRONTEND --> CMPREALTIMESYNCSERVICE : WebSocket\"\n      ],\n      \"reason\": \"Un servicio de sincronización recibe eventos y se conecta con la interfaz mediante WebSocket.\"\n    },\n    {\n      \"req_id\": \"ModelSharePlatform-R011\",\n      \"main_responsibility\": \"Restaurar la operación dentro de una hora tras una caída por sobrecarga.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"Fault Monitor & Auto-Recovery System\\\" as CMPFAULTMONITORSERVICE\",\n        \"Responsabilidad declarada: Identificar fallos de forma automática, ejecutar mecanismos de recuperación autónomos y garantizar la restauración operativa tras caídas.\"\n      ],\n      \"reason\": \"Un componente dedicado tiene asignada la recuperación autónoma del servicio tras caídas.\"\n    },\n    {\n      \"req_id\": \"ModelSharePlatform-R012-A\",\n      \"main_responsibility\": \"Facilitar la incorporación de capacidades de negocio mediante componentes modulares e interfaces extensibles.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"package \\\"business\\\" as CAPA_1 {\",\n        \"CMPAPIGATEWAY --> CMPMODELCATALOGSERVICE : gRPC\",\n        \"CMPAPIGATEWAY --> CMPORDERPAYMENTSERVICE : gRPC\",\n        \"CMPAPIGATEWAY --> CMPRECOMMENDERSERVICE : gRPC\"\n      ],\n      \"reason\": \"La separación en servicios de negocio con interfaces gRPC diferenciadas detrás de la pasarela proporciona puntos para incorporar nuevas capacidades.\"\n    },\n    {\n      \"req_id\": \"ModelSharePlatform-R012-B\",\n      \"main_responsibility\": \"Identificar o gestionar fallos automáticamente, sin intervención manual.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"CMPFAULTMONITORSERVICE --> CMPAPIGATEWAY : health-check\",\n        \"CMPFAULTMONITORSERVICE --> CMPINFERENCESERVICE : health-check\",\n        \"Responsabilidad declarada: Identificar fallos de forma automática, ejecutar mecanismos de recuperación autónomos y garantizar la restauración operativa tras caídas.\"\n      ],\n      \"reason\": \"El monitor tiene asignadas la detección automática y la recuperación autónoma, con comprobaciones de estado de dos servicios.\"\n    },\n    {\n      \"req_id\": \"ModelSharePlatform-R013\",\n      \"main_responsibility\": \"Dar soporte a navegadores web modernos y excluir Internet Explorer del conjunto soportado.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"Single Page Web Application\\\" as CMPFRONTEND\",\n        \"multilingüe (Chino/Inglés) compatible con navegadores modernos\"\n      ],\n      \"reason\": \"La anotación de la aplicación web declara explícitamente la compatibilidad con navegadores modernos.\"\n    }\n  ]\n}",
      "l2_input_signature": "93bac26770c6da85aa53c8985deb3de5918ec35b7fccb2b78444ed5379cf4328",
      "judge_metadata": {
        "transport": "codex-cli",
        "auth": "chatgpt",
        "model": "gpt-6.2-sol",
        "reasoning_effort": "medium"
      }
    }
  },
  "hashes": {
    "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/fase5/resultados/piloto_m2t/v1/entradas/JAVA/ModelSharePlatform/req_final.jsonl": "c0bb58a6545f5e24887ae0ac2bae2171e090bb80ad1e98a55af6ebd86720ba30",
    "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/fase5/resultados/piloto_m2t/v1/entradas/JAVA/ModelSharePlatform/AD/ad.puml": "db329440b3ea30f3983dbb1cf2b323dfb5cfc38dfa36a86022c3aba47d049516",
    "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/fase5/resultados/piloto_m2t/v1/enriquecido/salidas/JAVA/ModelSharePlatform/3_modelo_validado.json": "e9c862deca36bd54b8bb9daddc1cdb91ed25b37308b9b8a5e031e99fb3bfb5f4",
    "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/fase5/resultados/piloto_m2t/v1/enriquecido/salidas/JAVA/ModelSharePlatform/4_codigo_final.puml": "f3f994eabdabda30230dcb66baec8a4fa11d8ba85005c0cb38d91947d705f405",
    "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/fase5/resultados/piloto_m2t/v1/entradas/JAVA/ModelSharePlatform/checked_srs.md": "0c6a6e2dbcff30f79d16e044e93ae4538868d814d56a992c72144a80d2c78333"
  }
}
```


## Tabla comparativa

| # | Lenguaje | Proyecto | Estado operativo | \|R\| entrada | \|R_A\| | \|C\| | \|K\| | Cobertura(R_A) | Revisión estructural | Render SVG | Nodos GT | Relaciones GT | \|C\|/Nodos GT | \|K\|/Rel. GT |
|---:|---|---|---|---:|---:|---:|---:|---:|:---:|:---:|---:|---:|---:|---:|
| 1 | JAVA | ModelSharePlatform | F3 aceptado | 20 | 20 | 14 | 25 | 100.0 % | Conforme | Satisfactorio | 18 | 2 | 0.78 | 12.50 |
| | | **Promedio** | | 20 | 20 | 14 | 25 | 100.0 % | | | 18 | 2 | 0.78 | 12.50 |

## Evaluación R2ABench

L1 jerárquico usa proporciones de 0 a 1. Las cinco dimensiones de L2 usan escala de 1 a 5. ReqCov se informa en porcentaje.

| Proyecto | L1 | Precisión | Recall | F1 | L2 | Completitud | Fidelidad al SRS | Racionalidad | Trazabilidad | Legibilidad | ReqCov % |
|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|
| JAVA/ModelSharePlatform | passed | 0.250 | 0.500 | 0.333 | passed | 2 | 2 | 2 | 3 | 3 | 95.0 |

## Estadísticas descriptivas

| Métrica | n | Media | Mediana | Mín. | Máx. |
|---|---:|---:|---:|---:|---:|
| \|R_A\| (requisitos del modelo) | 1 | 20.0 | 20.0 | 20.0 | 20.0 |
| \|C\| (componentes generados) | 1 | 14.0 | 14.0 | 14.0 | 14.0 |
| \|K\| (conectores generados) | 1 | 25.0 | 25.0 | 25.0 | 25.0 |
| Cobertura(R_A) % | 1 | 100.0 | 100.0 | 100.0 | 100.0 |
| Nodos GT | 1 | 18.0 | 18.0 | 18.0 | 18.0 |
| Relaciones GT | 1 | 2.0 | 2.0 | 2.0 | 2.0 |
| \|C\| / Nodos GT | 1 | 0.78 | 0.78 | 0.78 | 0.78 |
| \|K\| / Relaciones GT | 1 | 12.50 | 12.50 | 12.50 | 12.50 |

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
