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

Procedencia: unverified: sin manifiesto de intento. ID de ejecución: desconocido. Formato: plano.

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
    "status": "passed"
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
      "duration_seconds": 0.2331085770001664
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
      "duration_seconds": 0.14030533200002537
    },
    "syntax": {
      "command": [
        "/usr/bin/plantuml",
        "-charset",
        "UTF-8",
        "-checkonly",
        "/tmp/tesis_m2t_4qkxi4me/candidate.puml"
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
      "duration_seconds": 0.5736864239997885
    },
    "render": {
      "command": [
        "/usr/bin/plantuml",
        "-charset",
        "UTF-8",
        "-tsvg",
        "/tmp/tesis_m2t_4qkxi4me/candidate.puml"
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
      "duration_seconds": 1.578871655000512,
      "artifact_sha256": "68865baede201baece784bcddb8d3a9f2ce436df13bfd66c2c864c27ac726515",
      "artifact": "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/fase5/resultados/piloto_m2t/v1/original/resultados/proyectos/JAVA/ModelSharePlatform/evidencias_fase5/JAVA_ModelSharePlatform_2026-11-24_05-27-29_883990.svg"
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
      "l1_predicted_grouping_node_count": 0,
      "l1_predicted_container_edge_count": 0,
      "l1_predicted_undirected_edge_count": 0,
      "l1_predicted_duplicate_edge_count": 0,
      "l1_predicted_layout_edge_count": 0,
      "l1_alignment_metric_version": "l1-correspondence-v2",
      "l1_reference_graph_node_count": 18,
      "l1_reference_unanchored_edge_count": 0,
      "l1_reference_included_container_edge_count": 2,
      "l1_predicted_graph_node_count": 14,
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
          "Global::API Gateway & Security Layer",
          "Global::Blog & Comments Service"
        ],
        [
          "Global::API Gateway & Security Layer",
          "Global::Community & Q&A Service"
        ],
        [
          "Global::API Gateway & Security Layer",
          "Global::Dataset Management Service"
        ],
        [
          "Global::API Gateway & Security Layer",
          "Global::Model Catalog & Review Service"
        ],
        [
          "Global::API Gateway & Security Layer",
          "Global::Online Model Execution Service"
        ],
        [
          "Global::API Gateway & Security Layer",
          "Global::Order & Payment Service"
        ],
        [
          "Global::API Gateway & Security Layer",
          "Global::Recommendation Engine"
        ],
        [
          "Global::API Gateway & Security Layer",
          "Global::User & Social Management Service"
        ],
        [
          "Global::Blog & Comments Service",
          "Global::Real-time Synchronization Service"
        ],
        [
          "Global::Blog & Comments Service",
          "Global::Relational Data Store"
        ],
        [
          "Global::Community & Q&A Service",
          "Global::Real-time Synchronization Service"
        ],
        [
          "Global::Community & Q&A Service",
          "Global::Relational Data Store"
        ],
        [
          "Global::Dataset Management Service",
          "Global::Distributed Object Storage"
        ],
        [
          "Global::Dataset Management Service",
          "Global::Relational Data Store"
        ],
        [
          "Global::Fault Monitor & Auto-Recovery System",
          "Global::API Gateway & Security Layer"
        ],
        [
          "Global::Fault Monitor & Auto-Recovery System",
          "Global::Online Model Execution Service"
        ],
        [
          "Global::Model Catalog & Review Service",
          "Global::Distributed Object Storage"
        ],
        [
          "Global::Model Catalog & Review Service",
          "Global::Relational Data Store"
        ],
        [
          "Global::Online Model Execution Service",
          "Global::Dataset Management Service"
        ],
        [
          "Global::Online Model Execution Service",
          "Global::Distributed Object Storage"
        ],
        [
          "Global::Order & Payment Service",
          "Global::Relational Data Store"
        ],
        [
          "Global::Single Page Web Application",
          "Global::API Gateway & Security Layer"
        ],
        [
          "Global::Single Page Web Application",
          "Global::Real-time Synchronization Service"
        ],
        [
          "Global::User & Social Management Service",
          "Global::Relational Data Store"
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
          "Global::Blog & Comments Service",
          "Global::Relational Data Store"
        ],
        [
          "Global::Community & Q&A Service",
          "Global::Relational Data Store"
        ],
        [
          "Global::Dataset Management Service",
          "Global::Relational Data Store"
        ],
        [
          "Global::Model Catalog & Review Service",
          "Global::Relational Data Store"
        ],
        [
          "Global::Order & Payment Service",
          "Global::Relational Data Store"
        ],
        [
          "Global::User & Social Management Service",
          "Global::Relational Data Store"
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
          "Global::API Gateway & Security Layer",
          "Global::Blog & Comments Service"
        ],
        [
          "Global::API Gateway & Security Layer",
          "Global::Community & Q&A Service"
        ],
        [
          "Global::API Gateway & Security Layer",
          "Global::Dataset Management Service"
        ],
        [
          "Global::API Gateway & Security Layer",
          "Global::Model Catalog & Review Service"
        ],
        [
          "Global::API Gateway & Security Layer",
          "Global::Online Model Execution Service"
        ],
        [
          "Global::API Gateway & Security Layer",
          "Global::Order & Payment Service"
        ],
        [
          "Global::API Gateway & Security Layer",
          "Global::Recommendation Engine"
        ],
        [
          "Global::API Gateway & Security Layer",
          "Global::User & Social Management Service"
        ],
        [
          "Global::Blog & Comments Service",
          "Global::Real-time Synchronization Service"
        ],
        [
          "Global::Community & Q&A Service",
          "Global::Real-time Synchronization Service"
        ],
        [
          "Global::Dataset Management Service",
          "Global::Distributed Object Storage"
        ],
        [
          "Global::Fault Monitor & Auto-Recovery System",
          "Global::API Gateway & Security Layer"
        ],
        [
          "Global::Fault Monitor & Auto-Recovery System",
          "Global::Online Model Execution Service"
        ],
        [
          "Global::Model Catalog & Review Service",
          "Global::Distributed Object Storage"
        ],
        [
          "Global::Online Model Execution Service",
          "Global::Dataset Management Service"
        ],
        [
          "Global::Online Model Execution Service",
          "Global::Distributed Object Storage"
        ],
        [
          "Global::Single Page Web Application",
          "Global::API Gateway & Security Layer"
        ],
        [
          "Global::Single Page Web Application",
          "Global::Real-time Synchronization Service"
        ]
      ],
      "internal_reference_edges": [],
      "internal_predicted_edges": [
        [
          "Global::Online Model Execution Service",
          "Global::Model Catalog & Review Service"
        ]
      ],
      "reference_witnesses": [
        {
          "edge_index": 1,
          "counterpart_index": 23,
          "source_group": 2,
          "target_group": 1
        }
      ],
      "predicted_witnesses": [
        {
          "edge_index": 9,
          "counterpart_index": 1,
          "source_group": 3,
          "target_group": 1
        },
        {
          "edge_index": 11,
          "counterpart_index": 1,
          "source_group": 6,
          "target_group": 1
        },
        {
          "edge_index": 13,
          "counterpart_index": 1,
          "source_group": 4,
          "target_group": 1
        },
        {
          "edge_index": 17,
          "counterpart_index": 1,
          "source_group": 5,
          "target_group": 1
        },
        {
          "edge_index": 20,
          "counterpart_index": 1,
          "source_group": 5,
          "target_group": 1
        },
        {
          "edge_index": 23,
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
        "Global::API Gateway & Security Layer": [],
        "Global::Blog & Comments Service": [
          3
        ],
        "Global::Community & Q&A Service": [
          6
        ],
        "Global::Dataset Management Service": [
          4
        ],
        "Global::Distributed Object Storage": [],
        "Global::Fault Monitor & Auto-Recovery System": [],
        "Global::Model Catalog & Review Service": [
          5
        ],
        "Global::Online Model Execution Service": [
          5
        ],
        "Global::Order & Payment Service": [
          5
        ],
        "Global::Real-time Synchronization Service": [],
        "Global::Recommendation Engine": [
          5
        ],
        "Global::Relational Data Store": [
          1
        ],
        "Global::Single Page Web Application": [
          0
        ],
        "Global::User & Social Management Service": [
          2
        ]
      },
      "reference_unanchored_edges": [],
      "predicted_unanchored_edges": [
        [
          "Global::API Gateway & Security Layer",
          "Global::Blog & Comments Service"
        ],
        [
          "Global::API Gateway & Security Layer",
          "Global::Community & Q&A Service"
        ],
        [
          "Global::API Gateway & Security Layer",
          "Global::Dataset Management Service"
        ],
        [
          "Global::API Gateway & Security Layer",
          "Global::Model Catalog & Review Service"
        ],
        [
          "Global::API Gateway & Security Layer",
          "Global::Online Model Execution Service"
        ],
        [
          "Global::API Gateway & Security Layer",
          "Global::Order & Payment Service"
        ],
        [
          "Global::API Gateway & Security Layer",
          "Global::Recommendation Engine"
        ],
        [
          "Global::API Gateway & Security Layer",
          "Global::User & Social Management Service"
        ],
        [
          "Global::Blog & Comments Service",
          "Global::Real-time Synchronization Service"
        ],
        [
          "Global::Community & Q&A Service",
          "Global::Real-time Synchronization Service"
        ],
        [
          "Global::Dataset Management Service",
          "Global::Distributed Object Storage"
        ],
        [
          "Global::Fault Monitor & Auto-Recovery System",
          "Global::API Gateway & Security Layer"
        ],
        [
          "Global::Fault Monitor & Auto-Recovery System",
          "Global::Online Model Execution Service"
        ],
        [
          "Global::Model Catalog & Review Service",
          "Global::Distributed Object Storage"
        ],
        [
          "Global::Online Model Execution Service",
          "Global::Distributed Object Storage"
        ],
        [
          "Global::Single Page Web Application",
          "Global::API Gateway & Security Layer"
        ],
        [
          "Global::Single Page Web Application",
          "Global::Real-time Synchronization Service"
        ]
      ]
    },
    "alignment_source": "cache",
    "alignment_file": "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/fase5/resultados/piloto_m2t/v1/original/resultados/proyectos/JAVA/ModelSharePlatform/evidencias_benchmark/l1-aa4eb9c0e5a5076abd401ed2cd87e26e858e7874a8ad64aeb862e97d2e3a9580.json",
    "alignment_provenance": {
      "fingerprint": "01e551182fe454a2ae50881a53c6edd11f0a1aa4ad8e1d7c01eadf2fa1b720f1",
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
    "alignment_data_sha256": "d56ff87605f862c9fe293f0647f6061427f10c14b21f6f524e0e59e693144d7f"
  },
  "l2": {
    "status": "passed",
    "model": "gpt-6.2-sol",
    "source": "cache",
    "evidence_file": "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/fase5/resultados/piloto_m2t/v1/original/resultados/proyectos/JAVA/ModelSharePlatform/evidencias_benchmark/l2-5d9efa7c8257b4a1ffb1945422b2dece73581b531c5d72d9ac1b6f3818b68934.json",
    "metrics": {
      "l2_status": "completed",
      "l2_completeness_score": 2,
      "l2_completeness_reasoning": "Faltan el flujo de recuperación por correo de FR-003, la comprobación de compra para la descarga de FR-019 y las operaciones administrativas de FR-031 y FR-032. El motor de recomendaciones queda sin acceso al historial de navegación ni a los datos de registro exigidos por FR-023, AD-003 y DR-009. La sincronización solo recibe eventos de blogs y Q&A y no representa el límite de tres segundos de NFR-004. Tampoco se representan las medidas contra inyección de NFR-002, el cambio de idioma de NFR-012, los objetivos de fiabilidad, capacidad y rendimiento de NFR-007, NFR-009 y NFR-010, la ventana de mantenimiento de NFR-008 ni los mínimos de hardware de C-002 a C-004. Sí aparecen los principales dominios funcionales y la ejecución en línea se enlaza con el catálogo, los datasets y los archivos.",
      "l2_faithfulness_score": 2,
      "l2_faithfulness_reasoning": "El diagrama introduce un gateway dedicado, una aplicación de página única y almacenamiento de objetos distribuido sin evidencia para esas decisiones específicas. También fija ocho enlaces gRPC, REST/HTTPS, WebSocket y dos llamadas síncronas. Las secciones 2 y 3 dejan sin definir la topología y los protocolos, y AD-005 deja abierto el esquema de API. Para la tasa de inferencias se contaron 20 de 39 elementos con decisiones específicas sin respaldo, formados por esos tres componentes y 17 relaciones. Estas últimas incluyen además dos enlaces de publicación de eventos, dos comprobaciones de salud dirigidas a componentes concretos y el acceso directo del ejecutor al almacén de objetos. DR-006 y DR-007 sí respaldan la necesidad de almacenar archivos, y NFR-013 respalda la detección automática de fallos.",
      "l2_architectural_rationality_score": 2,
      "l2_architectural_rationality_reasoning": "WebSocket conecta el cliente directamente con sincronización, fuera de la única capa de seguridad dibujada, sin un control de sesión visible que responda a NFR-003 y AD-001. El servicio de compras escribe en el almacén relacional, pero ningún enlace muestra cómo el catálogo o el ejecutor consultan el derecho de acceso que FR-019, FR-022 y FR-024 atribuyen a los modelos comprados. El monitor solo comprueba el gateway y el ejecutor, sin mostrar detección de sobrecarga ni acciones de recuperación para NFR-011. La separación entre catálogo, datasets y ejecución asigna responsabilidades reconocibles para FR-022, aunque varias dependencias críticas quedan sin resolver.",
      "l2_traceability_score": 2,
      "l2_traceability_reasoning": "Ningún componente ni relación incluye un ID de requisito o un vínculo de evidencia. Los nombres permiten reconstruir asociaciones como ejecución en línea con FR-022 y gestión de datasets con FR-025 a FR-028. En cambio, las etiquetas gRPC, WebSocket y health-check no permiten verificar por qué se eligió ese protocolo, mecanismo o alcance de supervisión. El nombre del catálogo sugiere el estado de revisión de FR-018, pero no delimita ese compromiso frente al proceso que AD-005 deja abierto.",
      "l2_readability_score": 3,
      "l2_readability_reasoning": "Los 14 componentes se presentan en un único nivel, sin límites visibles entre cliente, backend, persistencia y operación. Los ocho enlaces gRPC concentran la lectura en el gateway, mientras que la conexión directa del cliente a sincronización dificulta identificar la frontera de seguridad que importa para AD-001 y NFR-003. Las etiquetas mezclan protocolos, patrones de acceso y tipos de interacción con distintos niveles de detalle. Los nombres de los servicios permiten reconocer los dominios y seguir el flujo básico de FR-022.",
      "l2_asr_coverage": 0.2241,
      "l2_unsupported_inference_rate": 0.5128,
      "l2_raw_json": "{\"scores\": {\"completeness\": {\"score\": 2, \"reasoning\": \"Faltan el flujo de recuperación por correo de FR-003, la comprobación de compra para la descarga de FR-019 y las operaciones administrativas de FR-031 y FR-032. El motor de recomendaciones queda sin acceso al historial de navegación ni a los datos de registro exigidos por FR-023, AD-003 y DR-009. La sincronización solo recibe eventos de blogs y Q&A y no representa el límite de tres segundos de NFR-004. Tampoco se representan las medidas contra inyección de NFR-002, el cambio de idioma de NFR-012, los objetivos de fiabilidad, capacidad y rendimiento de NFR-007, NFR-009 y NFR-010, la ventana de mantenimiento de NFR-008 ni los mínimos de hardware de C-002 a C-004. Sí aparecen los principales dominios funcionales y la ejecución en línea se enlaza con el catálogo, los datasets y los archivos.\"}, \"faithfulness\": {\"score\": 2, \"reasoning\": \"El diagrama introduce un gateway dedicado, una aplicación de página única y almacenamiento de objetos distribuido sin evidencia para esas decisiones específicas. También fija ocho enlaces gRPC, REST/HTTPS, WebSocket y dos llamadas síncronas. Las secciones 2 y 3 dejan sin definir la topología y los protocolos, y AD-005 deja abierto el esquema de API. Para la tasa de inferencias se contaron 20 de 39 elementos con decisiones específicas sin respaldo, formados por esos tres componentes y 17 relaciones. Estas últimas incluyen además dos enlaces de publicación de eventos, dos comprobaciones de salud dirigidas a componentes concretos y el acceso directo del ejecutor al almacén de objetos. DR-006 y DR-007 sí respaldan la necesidad de almacenar archivos, y NFR-013 respalda la detección automática de fallos.\"}, \"architectural_rationality\": {\"score\": 2, \"reasoning\": \"WebSocket conecta el cliente directamente con sincronización, fuera de la única capa de seguridad dibujada, sin un control de sesión visible que responda a NFR-003 y AD-001. El servicio de compras escribe en el almacén relacional, pero ningún enlace muestra cómo el catálogo o el ejecutor consultan el derecho de acceso que FR-019, FR-022 y FR-024 atribuyen a los modelos comprados. El monitor solo comprueba el gateway y el ejecutor, sin mostrar detección de sobrecarga ni acciones de recuperación para NFR-011. La separación entre catálogo, datasets y ejecución asigna responsabilidades reconocibles para FR-022, aunque varias dependencias críticas quedan sin resolver.\"}, \"traceability\": {\"score\": 2, \"reasoning\": \"Ningún componente ni relación incluye un ID de requisito o un vínculo de evidencia. Los nombres permiten reconstruir asociaciones como ejecución en línea con FR-022 y gestión de datasets con FR-025 a FR-028. En cambio, las etiquetas gRPC, WebSocket y health-check no permiten verificar por qué se eligió ese protocolo, mecanismo o alcance de supervisión. El nombre del catálogo sugiere el estado de revisión de FR-018, pero no delimita ese compromiso frente al proceso que AD-005 deja abierto.\"}, \"readability\": {\"score\": 3, \"reasoning\": \"Los 14 componentes se presentan en un único nivel, sin límites visibles entre cliente, backend, persistencia y operación. Los ocho enlaces gRPC concentran la lectura en el gateway, mientras que la conexión directa del cliente a sincronización dificulta identificar la frontera de seguridad que importa para AD-001 y NFR-003. Las etiquetas mezclan protocolos, patrones de acceso y tipos de interacción con distintos niveles de detalle. Los nombres de los servicios permiten reconocer los dominios y seguir el flujo básico de FR-022.\"}}, \"metrics\": {\"asr_coverage\": 0.2241, \"unsupported_inference_rate\": 0.5128}}",
      "l2_raw_response": "{\n  \"scores\": {\n    \"completeness\": {\n      \"score\": 2,\n      \"reasoning\": \"Faltan el flujo de recuperación por correo de FR-003, la comprobación de compra para la descarga de FR-019 y las operaciones administrativas de FR-031 y FR-032. El motor de recomendaciones queda sin acceso al historial de navegación ni a los datos de registro exigidos por FR-023, AD-003 y DR-009. La sincronización solo recibe eventos de blogs y Q&A y no representa el límite de tres segundos de NFR-004. Tampoco se representan las medidas contra inyección de NFR-002, el cambio de idioma de NFR-012, los objetivos de fiabilidad, capacidad y rendimiento de NFR-007, NFR-009 y NFR-010, la ventana de mantenimiento de NFR-008 ni los mínimos de hardware de C-002 a C-004. Sí aparecen los principales dominios funcionales y la ejecución en línea se enlaza con el catálogo, los datasets y los archivos.\"\n    },\n    \"faithfulness\": {\n      \"score\": 2,\n      \"reasoning\": \"El diagrama introduce un gateway dedicado, una aplicación de página única y almacenamiento de objetos distribuido sin evidencia para esas decisiones específicas. También fija ocho enlaces gRPC, REST/HTTPS, WebSocket y dos llamadas síncronas. Las secciones 2 y 3 dejan sin definir la topología y los protocolos, y AD-005 deja abierto el esquema de API. Para la tasa de inferencias se contaron 20 de 39 elementos con decisiones específicas sin respaldo, formados por esos tres componentes y 17 relaciones. Estas últimas incluyen además dos enlaces de publicación de eventos, dos comprobaciones de salud dirigidas a componentes concretos y el acceso directo del ejecutor al almacén de objetos. DR-006 y DR-007 sí respaldan la necesidad de almacenar archivos, y NFR-013 respalda la detección automática de fallos.\"\n    },\n    \"architectural_rationality\": {\n      \"score\": 2,\n      \"reasoning\": \"WebSocket conecta el cliente directamente con sincronización, fuera de la única capa de seguridad dibujada, sin un control de sesión visible que responda a NFR-003 y AD-001. El servicio de compras escribe en el almacén relacional, pero ningún enlace muestra cómo el catálogo o el ejecutor consultan el derecho de acceso que FR-019, FR-022 y FR-024 atribuyen a los modelos comprados. El monitor solo comprueba el gateway y el ejecutor, sin mostrar detección de sobrecarga ni acciones de recuperación para NFR-011. La separación entre catálogo, datasets y ejecución asigna responsabilidades reconocibles para FR-022, aunque varias dependencias críticas quedan sin resolver.\"\n    },\n    \"traceability\": {\n      \"score\": 2,\n      \"reasoning\": \"Ningún componente ni relación incluye un ID de requisito o un vínculo de evidencia. Los nombres permiten reconstruir asociaciones como ejecución en línea con FR-022 y gestión de datasets con FR-025 a FR-028. En cambio, las etiquetas gRPC, WebSocket y health-check no permiten verificar por qué se eligió ese protocolo, mecanismo o alcance de supervisión. El nombre del catálogo sugiere el estado de revisión de FR-018, pero no delimita ese compromiso frente al proceso que AD-005 deja abierto.\"\n    },\n    \"readability\": {\n      \"score\": 3,\n      \"reasoning\": \"Los 14 componentes se presentan en un único nivel, sin límites visibles entre cliente, backend, persistencia y operación. Los ocho enlaces gRPC concentran la lectura en el gateway, mientras que la conexión directa del cliente a sincronización dificulta identificar la frontera de seguridad que importa para AD-001 y NFR-003. Las etiquetas mezclan protocolos, patrones de acceso y tipos de interacción con distintos niveles de detalle. Los nombres de los servicios permiten reconocer los dominios y seguir el flujo básico de FR-022.\"\n    }\n  },\n  \"metrics\": {\n    \"asr_coverage\": 0.2241,\n    \"unsupported_inference_rate\": 0.5128\n  }\n}",
      "l2_normalized_json": "{\"scores\": {\"completeness\": {\"score\": 2, \"reasoning\": \"Faltan el flujo de recuperación por correo de FR-003, la comprobación de compra para la descarga de FR-019 y las operaciones administrativas de FR-031 y FR-032. El motor de recomendaciones queda sin acceso al historial de navegación ni a los datos de registro exigidos por FR-023, AD-003 y DR-009. La sincronización solo recibe eventos de blogs y Q&A y no representa el límite de tres segundos de NFR-004. Tampoco se representan las medidas contra inyección de NFR-002, el cambio de idioma de NFR-012, los objetivos de fiabilidad, capacidad y rendimiento de NFR-007, NFR-009 y NFR-010, la ventana de mantenimiento de NFR-008 ni los mínimos de hardware de C-002 a C-004. Sí aparecen los principales dominios funcionales y la ejecución en línea se enlaza con el catálogo, los datasets y los archivos.\"}, \"faithfulness\": {\"score\": 2, \"reasoning\": \"El diagrama introduce un gateway dedicado, una aplicación de página única y almacenamiento de objetos distribuido sin evidencia para esas decisiones específicas. También fija ocho enlaces gRPC, REST/HTTPS, WebSocket y dos llamadas síncronas. Las secciones 2 y 3 dejan sin definir la topología y los protocolos, y AD-005 deja abierto el esquema de API. Para la tasa de inferencias se contaron 20 de 39 elementos con decisiones específicas sin respaldo, formados por esos tres componentes y 17 relaciones. Estas últimas incluyen además dos enlaces de publicación de eventos, dos comprobaciones de salud dirigidas a componentes concretos y el acceso directo del ejecutor al almacén de objetos. DR-006 y DR-007 sí respaldan la necesidad de almacenar archivos, y NFR-013 respalda la detección automática de fallos.\"}, \"architectural_rationality\": {\"score\": 2, \"reasoning\": \"WebSocket conecta el cliente directamente con sincronización, fuera de la única capa de seguridad dibujada, sin un control de sesión visible que responda a NFR-003 y AD-001. El servicio de compras escribe en el almacén relacional, pero ningún enlace muestra cómo el catálogo o el ejecutor consultan el derecho de acceso que FR-019, FR-022 y FR-024 atribuyen a los modelos comprados. El monitor solo comprueba el gateway y el ejecutor, sin mostrar detección de sobrecarga ni acciones de recuperación para NFR-011. La separación entre catálogo, datasets y ejecución asigna responsabilidades reconocibles para FR-022, aunque varias dependencias críticas quedan sin resolver.\"}, \"traceability\": {\"score\": 2, \"reasoning\": \"Ningún componente ni relación incluye un ID de requisito o un vínculo de evidencia. Los nombres permiten reconstruir asociaciones como ejecución en línea con FR-022 y gestión de datasets con FR-025 a FR-028. En cambio, las etiquetas gRPC, WebSocket y health-check no permiten verificar por qué se eligió ese protocolo, mecanismo o alcance de supervisión. El nombre del catálogo sugiere el estado de revisión de FR-018, pero no delimita ese compromiso frente al proceso que AD-005 deja abierto.\"}, \"readability\": {\"score\": 3, \"reasoning\": \"Los 14 componentes se presentan en un único nivel, sin límites visibles entre cliente, backend, persistencia y operación. Los ocho enlaces gRPC concentran la lectura en el gateway, mientras que la conexión directa del cliente a sincronización dificulta identificar la frontera de seguridad que importa para AD-001 y NFR-003. Las etiquetas mezclan protocolos, patrones de acceso y tipos de interacción con distintos niveles de detalle. Los nombres de los servicios permiten reconocer los dominios y seguir el flujo básico de FR-022.\"}}, \"metrics\": {\"asr_coverage\": 0.2241, \"unsupported_inference_rate\": 0.5128}}",
      "l2_format_repaired": false,
      "l2_error": null,
      "l2_requirement_coverage": 0.7,
      "l2_requirement_coverage_percent": 70.0,
      "l2_requirement_coverage_status": "completed",
      "l2_requirement_coverage_error": null,
      "l2_requirement_coverage_version": "reqcov-main-responsibility-v1",
      "l2_requirement_count": 20,
      "l2_covered_requirement_count": 14,
      "l2_requirement_assessments_json": "[{\"req_id\": \"ModelSharePlatform-R001\", \"main_responsibility\": \"User account lifecycle management, including authentication, recovery, profile updates, and persistence.\", \"covered\": 1, \"evidence\": [\"component \\\"User & Social Management Service\\\" as CMPUSERSERVICE\", \"CMPUSERSERVICE --> CMPRELATIONALDATASTORE : repository\"], \"reason\": \"The user management service represents the account lifecycle responsibility and has a persistence connection.\"}, {\"req_id\": \"ModelSharePlatform-R002\", \"main_responsibility\": \"Publishing and managing users' questions and answers with persistent storage.\", \"covered\": 1, \"evidence\": [\"component \\\"Community & Q&A Service\\\" as CMPCOMMUNITYSERVICE\", \"CMPCOMMUNITYSERVICE --> CMPRELATIONALDATASTORE : repository\"], \"reason\": \"The Q&A service represents management of questions and answers and has a repository connection for persistence.\"}, {\"req_id\": \"ModelSharePlatform-R003-A\", \"main_responsibility\": \"Publishing, managing, and persisting users' blog articles.\", \"covered\": 1, \"evidence\": [\"component \\\"Blog & Comments Service\\\" as CMPBLOGSERVICE\", \"CMPBLOGSERVICE --> CMPRELATIONALDATASTORE : repository\"], \"reason\": \"The blog service represents article management and has a repository connection for persistent content.\"}, {\"req_id\": \"ModelSharePlatform-R003-B\", \"main_responsibility\": \"Publishing, editing, deleting, and persisting blog comments, with updates to the comment area.\", \"covered\": 1, \"evidence\": [\"component \\\"Blog & Comments Service\\\" as CMPBLOGSERVICE\", \"CMPBLOGSERVICE --> CMPRELATIONALDATASTORE : repository\", \"CMPBLOGSERVICE --> CMPREALTIMESYNCSERVICE : event-publish\"], \"reason\": \"The service explicitly handles comments, connects to persistent storage, and publishes events that support refreshes.\"}, {\"req_id\": \"ModelSharePlatform-R004-A\", \"main_responsibility\": \"Managing uploaded models, including sale information, review state, and persistence of metadata and files.\", \"covered\": 1, \"evidence\": [\"component \\\"Model Catalog & Review Service\\\" as CMPMODELCATALOGSERVICE\", \"CMPMODELCATALOGSERVICE --> CMPOBJECTSTORAGE : storage-access\", \"CMPMODELCATALOGSERVICE --> CMPRELATIONALDATASTORE : repository\"], \"reason\": \"The model catalog and review service represents the upload lifecycle and connects to stores for model files and records.\"}, {\"req_id\": \"ModelSharePlatform-R004-B\", \"main_responsibility\": \"Processing model purchases and payments, recording purchases, and enabling purchased-model downloads.\", \"covered\": 1, \"evidence\": [\"component \\\"Order & Payment Service\\\" as CMPORDERPAYMENTSERVICE\", \"CMPORDERPAYMENTSERVICE --> CMPRELATIONALDATASTORE : repository\"], \"reason\": \"The order and payment service represents the core model purchase flow and has a repository connection for purchase records.\"}, {\"req_id\": \"ModelSharePlatform-R004-C\", \"main_responsibility\": \"Running models online with a selected or uploaded dataset and returning results to the user.\", \"covered\": 1, \"evidence\": [\"component \\\"Online Model Execution Service\\\" as CMPINFERENCESERVICE\", \"CMPINFERENCESERVICE --> CMPDATASETSERVICE : synchronous-call\", \"CMPINFERENCESERVICE --> CMPMODELCATALOGSERVICE : synchronous-call\", \"CMPAPIGATEWAY --> CMPINFERENCESERVICE : gRPC\"], \"reason\": \"The online execution service represents model runs and connects to the dataset and model services and the application gateway.\"}, {\"req_id\": \"ModelSharePlatform-R004-D\", \"main_responsibility\": \"Recommending models to logged-in users based on browsing history and registration information.\", \"covered\": 1, \"evidence\": [\"component \\\"Recommendation Engine\\\" as CMPRECOMMENDERSERVICE\"], \"reason\": \"The dedicated recommendation engine represents the model recommendation responsibility in the platform context.\"}, {\"req_id\": \"ModelSharePlatform-R005\", \"main_responsibility\": \"Managing dataset uploads, downloads, and authorized changes, with persistent dataset files and records.\", \"covered\": 1, \"evidence\": [\"component \\\"Dataset Management Service\\\" as CMPDATASETSERVICE\", \"CMPDATASETSERVICE --> CMPOBJECTSTORAGE : storage-access\", \"CMPDATASETSERVICE --> CMPRELATIONALDATASTORE : repository\"], \"reason\": \"The dataset management service represents the dataset lifecycle and connects to file and record storage.\"}, {\"req_id\": \"ModelSharePlatform-R006\", \"main_responsibility\": \"Managing and persisting follow relationships, including follow status and follow lists.\", \"covered\": 1, \"evidence\": [\"component \\\"User & Social Management Service\\\" as CMPUSERSERVICE\", \"CMPUSERSERVICE --> CMPRELATIONALDATASTORE : repository\"], \"reason\": \"The social management role represents user follow relationships in this context and has a persistence connection.\"}, {\"req_id\": \"ModelSharePlatform-R007-A\", \"main_responsibility\": \"Enabling authenticated administrators to cancel user accounts.\", \"covered\": 0, \"evidence\": [\"component \\\"User & Social Management Service\\\" as CMPUSERSERVICE\"], \"reason\": \"The user service has a general account management role. The view gives no architectural element responsibility for administrator-initiated account cancellation.\"}, {\"req_id\": \"ModelSharePlatform-R007-B\", \"main_responsibility\": \"Enabling authenticated administrators to remove illegal content across platform domains.\", \"covered\": 0, \"evidence\": [], \"reason\": \"The view assigns no moderation responsibility and identifies no administrator access path for removing illegal content.\"}, {\"req_id\": \"ModelSharePlatform-R008\", \"main_responsibility\": \"Protecting core functions and data from malicious operations and common injection attacks.\", \"covered\": 0, \"evidence\": [\"component \\\"API Gateway & Security Layer\\\" as CMPAPIGATEWAY\", \"CMPFRONTEND --> CMPAPIGATEWAY : REST/HTTPS\"], \"reason\": \"The gateway names a general security role and uses HTTPS for transport. The view identifies no controls for blocking malicious operations or injection.\"}, {\"req_id\": \"ModelSharePlatform-R009-A\", \"main_responsibility\": \"Providing a consistent minimalist interface with easy access to frequent actions and navigation aids.\", \"covered\": 0, \"evidence\": [\"component \\\"Single Page Web Application\\\" as CMPFRONTEND\"], \"reason\": \"The front-end label identifies the application type and leaves interface consistency, action accessibility, and navigation support unspecified.\"}, {\"req_id\": \"ModelSharePlatform-R009-B\", \"main_responsibility\": \"Allowing users to switch the interface between Chinese and English.\", \"covered\": 0, \"evidence\": [], \"reason\": \"The view identifies no localization responsibility or language-switching support.\"}, {\"req_id\": \"ModelSharePlatform-R010\", \"main_responsibility\": \"Keeping server and front-end data synchronized promptly.\", \"covered\": 1, \"evidence\": [\"component \\\"Real-time Synchronization Service\\\" as CMPREALTIMESYNCSERVICE\", \"CMPBLOGSERVICE --> CMPREALTIMESYNCSERVICE : event-publish\", \"CMPCOMMUNITYSERVICE --> CMPREALTIMESYNCSERVICE : event-publish\", \"CMPFRONTEND --> CMPREALTIMESYNCSERVICE : WebSocket\"], \"reason\": \"Server-side event publishers and the front-end WebSocket connect through a dedicated synchronization service.\"}, {\"req_id\": \"ModelSharePlatform-R011\", \"main_responsibility\": \"Restoring platform operation promptly after an overload-induced crash.\", \"covered\": 1, \"evidence\": [\"component \\\"Fault Monitor & Auto-Recovery System\\\" as CMPFAULTMONITORSERVICE\", \"CMPFAULTMONITORSERVICE --> CMPAPIGATEWAY : health-check\", \"CMPFAULTMONITORSERVICE --> CMPINFERENCESERVICE : health-check\"], \"reason\": \"The dedicated auto-recovery system and its health checks provide architectural support for restoring failed services.\"}, {\"req_id\": \"ModelSharePlatform-R012-A\", \"main_responsibility\": \"Supporting new business capabilities through modular components and extensible interfaces.\", \"covered\": 1, \"evidence\": [\"component \\\"Blog & Comments Service\\\" as CMPBLOGSERVICE\", \"component \\\"Dataset Management Service\\\" as CMPDATASETSERVICE\", \"CMPAPIGATEWAY --> CMPBLOGSERVICE : gRPC\", \"CMPAPIGATEWAY --> CMPDATASETSERVICE : gRPC\"], \"reason\": \"Separate business services with individual gateway interfaces provide architectural boundaries for adding capabilities.\"}, {\"req_id\": \"ModelSharePlatform-R012-B\", \"main_responsibility\": \"Automatically identifying or handling faults without manual intervention.\", \"covered\": 1, \"evidence\": [\"component \\\"Fault Monitor & Auto-Recovery System\\\" as CMPFAULTMONITORSERVICE\", \"CMPFAULTMONITORSERVICE --> CMPAPIGATEWAY : health-check\", \"CMPFAULTMONITORSERVICE --> CMPINFERENCESERVICE : health-check\"], \"reason\": \"The fault monitor performs service health checks and has an explicit automatic recovery responsibility.\"}, {\"req_id\": \"ModelSharePlatform-R013\", \"main_responsibility\": \"Supporting modern web browsers with Internet Explorer outside the supported set.\", \"covered\": 0, \"evidence\": [\"component \\\"Single Page Web Application\\\" as CMPFRONTEND\"], \"reason\": \"The single-page application identifies web delivery and leaves browser compatibility and the supported browser set unspecified.\"}]",
      "l2_requirement_coverage_raw_response": "{\n  \"requirement_assessments\": [\n    {\n      \"req_id\": \"ModelSharePlatform-R001\",\n      \"main_responsibility\": \"User account lifecycle management, including authentication, recovery, profile updates, and persistence.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"User & Social Management Service\\\" as CMPUSERSERVICE\",\n        \"CMPUSERSERVICE --> CMPRELATIONALDATASTORE : repository\"\n      ],\n      \"reason\": \"The user management service represents the account lifecycle responsibility and has a persistence connection.\"\n    },\n    {\n      \"req_id\": \"ModelSharePlatform-R002\",\n      \"main_responsibility\": \"Publishing and managing users' questions and answers with persistent storage.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"Community & Q&A Service\\\" as CMPCOMMUNITYSERVICE\",\n        \"CMPCOMMUNITYSERVICE --> CMPRELATIONALDATASTORE : repository\"\n      ],\n      \"reason\": \"The Q&A service represents management of questions and answers and has a repository connection for persistence.\"\n    },\n    {\n      \"req_id\": \"ModelSharePlatform-R003-A\",\n      \"main_responsibility\": \"Publishing, managing, and persisting users' blog articles.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"Blog & Comments Service\\\" as CMPBLOGSERVICE\",\n        \"CMPBLOGSERVICE --> CMPRELATIONALDATASTORE : repository\"\n      ],\n      \"reason\": \"The blog service represents article management and has a repository connection for persistent content.\"\n    },\n    {\n      \"req_id\": \"ModelSharePlatform-R003-B\",\n      \"main_responsibility\": \"Publishing, editing, deleting, and persisting blog comments, with updates to the comment area.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"Blog & Comments Service\\\" as CMPBLOGSERVICE\",\n        \"CMPBLOGSERVICE --> CMPRELATIONALDATASTORE : repository\",\n        \"CMPBLOGSERVICE --> CMPREALTIMESYNCSERVICE : event-publish\"\n      ],\n      \"reason\": \"The service explicitly handles comments, connects to persistent storage, and publishes events that support refreshes.\"\n    },\n    {\n      \"req_id\": \"ModelSharePlatform-R004-A\",\n      \"main_responsibility\": \"Managing uploaded models, including sale information, review state, and persistence of metadata and files.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"Model Catalog & Review Service\\\" as CMPMODELCATALOGSERVICE\",\n        \"CMPMODELCATALOGSERVICE --> CMPOBJECTSTORAGE : storage-access\",\n        \"CMPMODELCATALOGSERVICE --> CMPRELATIONALDATASTORE : repository\"\n      ],\n      \"reason\": \"The model catalog and review service represents the upload lifecycle and connects to stores for model files and records.\"\n    },\n    {\n      \"req_id\": \"ModelSharePlatform-R004-B\",\n      \"main_responsibility\": \"Processing model purchases and payments, recording purchases, and enabling purchased-model downloads.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"Order & Payment Service\\\" as CMPORDERPAYMENTSERVICE\",\n        \"CMPORDERPAYMENTSERVICE --> CMPRELATIONALDATASTORE : repository\"\n      ],\n      \"reason\": \"The order and payment service represents the core model purchase flow and has a repository connection for purchase records.\"\n    },\n    {\n      \"req_id\": \"ModelSharePlatform-R004-C\",\n      \"main_responsibility\": \"Running models online with a selected or uploaded dataset and returning results to the user.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"Online Model Execution Service\\\" as CMPINFERENCESERVICE\",\n        \"CMPINFERENCESERVICE --> CMPDATASETSERVICE : synchronous-call\",\n        \"CMPINFERENCESERVICE --> CMPMODELCATALOGSERVICE : synchronous-call\",\n        \"CMPAPIGATEWAY --> CMPINFERENCESERVICE : gRPC\"\n      ],\n      \"reason\": \"The online execution service represents model runs and connects to the dataset and model services and the application gateway.\"\n    },\n    {\n      \"req_id\": \"ModelSharePlatform-R004-D\",\n      \"main_responsibility\": \"Recommending models to logged-in users based on browsing history and registration information.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"Recommendation Engine\\\" as CMPRECOMMENDERSERVICE\"\n      ],\n      \"reason\": \"The dedicated recommendation engine represents the model recommendation responsibility in the platform context.\"\n    },\n    {\n      \"req_id\": \"ModelSharePlatform-R005\",\n      \"main_responsibility\": \"Managing dataset uploads, downloads, and authorized changes, with persistent dataset files and records.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"Dataset Management Service\\\" as CMPDATASETSERVICE\",\n        \"CMPDATASETSERVICE --> CMPOBJECTSTORAGE : storage-access\",\n        \"CMPDATASETSERVICE --> CMPRELATIONALDATASTORE : repository\"\n      ],\n      \"reason\": \"The dataset management service represents the dataset lifecycle and connects to file and record storage.\"\n    },\n    {\n      \"req_id\": \"ModelSharePlatform-R006\",\n      \"main_responsibility\": \"Managing and persisting follow relationships, including follow status and follow lists.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"User & Social Management Service\\\" as CMPUSERSERVICE\",\n        \"CMPUSERSERVICE --> CMPRELATIONALDATASTORE : repository\"\n      ],\n      \"reason\": \"The social management role represents user follow relationships in this context and has a persistence connection.\"\n    },\n    {\n      \"req_id\": \"ModelSharePlatform-R007-A\",\n      \"main_responsibility\": \"Enabling authenticated administrators to cancel user accounts.\",\n      \"covered\": 0,\n      \"evidence\": [\n        \"component \\\"User & Social Management Service\\\" as CMPUSERSERVICE\"\n      ],\n      \"reason\": \"The user service has a general account management role. The view gives no architectural element responsibility for administrator-initiated account cancellation.\"\n    },\n    {\n      \"req_id\": \"ModelSharePlatform-R007-B\",\n      \"main_responsibility\": \"Enabling authenticated administrators to remove illegal content across platform domains.\",\n      \"covered\": 0,\n      \"evidence\": [],\n      \"reason\": \"The view assigns no moderation responsibility and identifies no administrator access path for removing illegal content.\"\n    },\n    {\n      \"req_id\": \"ModelSharePlatform-R008\",\n      \"main_responsibility\": \"Protecting core functions and data from malicious operations and common injection attacks.\",\n      \"covered\": 0,\n      \"evidence\": [\n        \"component \\\"API Gateway & Security Layer\\\" as CMPAPIGATEWAY\",\n        \"CMPFRONTEND --> CMPAPIGATEWAY : REST/HTTPS\"\n      ],\n      \"reason\": \"The gateway names a general security role and uses HTTPS for transport. The view identifies no controls for blocking malicious operations or injection.\"\n    },\n    {\n      \"req_id\": \"ModelSharePlatform-R009-A\",\n      \"main_responsibility\": \"Providing a consistent minimalist interface with easy access to frequent actions and navigation aids.\",\n      \"covered\": 0,\n      \"evidence\": [\n        \"component \\\"Single Page Web Application\\\" as CMPFRONTEND\"\n      ],\n      \"reason\": \"The front-end label identifies the application type and leaves interface consistency, action accessibility, and navigation support unspecified.\"\n    },\n    {\n      \"req_id\": \"ModelSharePlatform-R009-B\",\n      \"main_responsibility\": \"Allowing users to switch the interface between Chinese and English.\",\n      \"covered\": 0,\n      \"evidence\": [],\n      \"reason\": \"The view identifies no localization responsibility or language-switching support.\"\n    },\n    {\n      \"req_id\": \"ModelSharePlatform-R010\",\n      \"main_responsibility\": \"Keeping server and front-end data synchronized promptly.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"Real-time Synchronization Service\\\" as CMPREALTIMESYNCSERVICE\",\n        \"CMPBLOGSERVICE --> CMPREALTIMESYNCSERVICE : event-publish\",\n        \"CMPCOMMUNITYSERVICE --> CMPREALTIMESYNCSERVICE : event-publish\",\n        \"CMPFRONTEND --> CMPREALTIMESYNCSERVICE : WebSocket\"\n      ],\n      \"reason\": \"Server-side event publishers and the front-end WebSocket connect through a dedicated synchronization service.\"\n    },\n    {\n      \"req_id\": \"ModelSharePlatform-R011\",\n      \"main_responsibility\": \"Restoring platform operation promptly after an overload-induced crash.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"Fault Monitor & Auto-Recovery System\\\" as CMPFAULTMONITORSERVICE\",\n        \"CMPFAULTMONITORSERVICE --> CMPAPIGATEWAY : health-check\",\n        \"CMPFAULTMONITORSERVICE --> CMPINFERENCESERVICE : health-check\"\n      ],\n      \"reason\": \"The dedicated auto-recovery system and its health checks provide architectural support for restoring failed services.\"\n    },\n    {\n      \"req_id\": \"ModelSharePlatform-R012-A\",\n      \"main_responsibility\": \"Supporting new business capabilities through modular components and extensible interfaces.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"Blog & Comments Service\\\" as CMPBLOGSERVICE\",\n        \"component \\\"Dataset Management Service\\\" as CMPDATASETSERVICE\",\n        \"CMPAPIGATEWAY --> CMPBLOGSERVICE : gRPC\",\n        \"CMPAPIGATEWAY --> CMPDATASETSERVICE : gRPC\"\n      ],\n      \"reason\": \"Separate business services with individual gateway interfaces provide architectural boundaries for adding capabilities.\"\n    },\n    {\n      \"req_id\": \"ModelSharePlatform-R012-B\",\n      \"main_responsibility\": \"Automatically identifying or handling faults without manual intervention.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"Fault Monitor & Auto-Recovery System\\\" as CMPFAULTMONITORSERVICE\",\n        \"CMPFAULTMONITORSERVICE --> CMPAPIGATEWAY : health-check\",\n        \"CMPFAULTMONITORSERVICE --> CMPINFERENCESERVICE : health-check\"\n      ],\n      \"reason\": \"The fault monitor performs service health checks and has an explicit automatic recovery responsibility.\"\n    },\n    {\n      \"req_id\": \"ModelSharePlatform-R013\",\n      \"main_responsibility\": \"Supporting modern web browsers with Internet Explorer outside the supported set.\",\n      \"covered\": 0,\n      \"evidence\": [\n        \"component \\\"Single Page Web Application\\\" as CMPFRONTEND\"\n      ],\n      \"reason\": \"The single-page application identifies web delivery and leaves browser compatibility and the supported browser set unspecified.\"\n    }\n  ]\n}",
      "l2_input_signature": "e32ffe35e36b7002c1fdf345c7cc9bc2632405f498331941ff119dda8fdf32c6",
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
    "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/fase5/resultados/piloto_m2t/v1/original/salidas/JAVA/ModelSharePlatform/3_modelo_validado.json": "e9c862deca36bd54b8bb9daddc1cdb91ed25b37308b9b8a5e031e99fb3bfb5f4",
    "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/fase5/resultados/piloto_m2t/v1/original/salidas/JAVA/ModelSharePlatform/4_codigo_final.puml": "1e3ea7eee9b49f12e95a419ff6e793f8b30fcbfc3dbe225c7dee827b0e459bcc",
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
| JAVA/ModelSharePlatform | passed | 0.250 | 0.500 | 0.333 | passed | 2 | 2 | 2 | 2 | 3 | 70.0 |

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
