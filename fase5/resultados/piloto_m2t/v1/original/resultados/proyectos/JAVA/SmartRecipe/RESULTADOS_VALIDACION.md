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
| JAVA/SmartRecipe | passed | passed | passed | passed | passed | passed | passed | passed | passed |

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

#### JAVA/SmartRecipe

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
        "/tmp/tesis_m2t_frxk2nfb/candidate.puml"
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
      "duration_seconds": 0.5768879649995142
    },
    "render": {
      "command": [
        "/usr/bin/plantuml",
        "-charset",
        "UTF-8",
        "-tsvg",
        "/tmp/tesis_m2t_frxk2nfb/candidate.puml"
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
      "duration_seconds": 1.5346015690001877,
      "artifact_sha256": "0d6fbbb925b471a0dcacf0952ddbdee13b7c1e72ea7432f57d60f0832b083e0a",
      "artifact": "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/fase5/resultados/piloto_m2t/v1/original/resultados/proyectos/JAVA/SmartRecipe/evidencias_fase5/JAVA_SmartRecipe_2026-11-24_05-27-29_842761.svg"
    }
  },
  "l1": {
    "status": "passed",
    "metric_variant": "l1-hierarchy-offline-v1",
    "metrics": {
      "l1_metric_version": "l1-hierarchy-offline-v1",
      "l1_status": "completed",
      "l1_reference_node_count": 14,
      "l1_predicted_node_count": 11,
      "l1_reference_edge_count": 4,
      "l1_predicted_edge_count": 17,
      "l1_node_coverage": 0.642857,
      "l1_gen_precision": 0.818182,
      "l1_edge_precision": 0.0,
      "l1_edge_recall": 0.0,
      "l1_edge_f1": 0.0,
      "l1_boundary_accuracy": 1.0,
      "l1_matched_group_count": 9,
      "l1_structural_similarity": 49.090909,
      "l1_structural_discrepancy": 28,
      "l1_structural_denominator": 55,
      "l1_unmatched_reference_node_count": 5,
      "l1_unmatched_predicted_node_count": 2,
      "l1_matched_node_count": 9,
      "l1_layer_disagreement_count": 0,
      "l1_unmatched_reference_edge_count": 4,
      "l1_unmatched_predicted_edge_count": 17,
      "l1_comparable_reference_edge_count": 4,
      "l1_comparable_predicted_edge_count": 17,
      "l1_covered_reference_edge_count": 0,
      "l1_supported_predicted_edge_count": 0,
      "l1_excluded_internal_reference_edge_count": 0,
      "l1_excluded_internal_predicted_edge_count": 0,
      "l1_reference_grouping_node_count": 6,
      "l1_reference_container_edge_count": 4,
      "l1_reference_undirected_edge_count": 0,
      "l1_reference_duplicate_edge_count": 0,
      "l1_reference_layout_edge_count": 0,
      "l1_predicted_grouping_node_count": 0,
      "l1_predicted_container_edge_count": 0,
      "l1_predicted_undirected_edge_count": 0,
      "l1_predicted_duplicate_edge_count": 0,
      "l1_predicted_layout_edge_count": 0,
      "l1_alignment_metric_version": "l1-correspondence-v2",
      "l1_reference_graph_node_count": 20,
      "l1_reference_unanchored_edge_count": 2,
      "l1_reference_included_container_edge_count": 4,
      "l1_predicted_graph_node_count": 11,
      "l1_predicted_unanchored_edge_count": 7,
      "l1_predicted_included_container_edge_count": 0,
      "l1_god_ratio": 0.0
    },
    "edge_audit": {
      "precision": 0.0,
      "recall": 0.0,
      "f1": 0.0,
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
          "Global::API Gateway & Security Filter",
          "Global::Community and Merchant Service"
        ],
        [
          "Global::API Gateway & Security Filter",
          "Global::Nutrition and Diet Management Service"
        ],
        [
          "Global::API Gateway & Security Filter",
          "Global::Personalized Recommendation Service"
        ],
        [
          "Global::API Gateway & Security Filter",
          "Global::Recipe Management & Search Service"
        ],
        [
          "Global::API Gateway & Security Filter",
          "Global::User and Authentication Service"
        ],
        [
          "Global::Community and Merchant Service",
          "Global::Relational/Persistent Database"
        ],
        [
          "Global::Mobile Client Application",
          "Global::API Gateway & Security Filter"
        ],
        [
          "Global::Nutrition and Diet Management Service",
          "Global::Relational/Persistent Database"
        ],
        [
          "Global::Personalized Recommendation Service",
          "Global::Recipe Management & Search Service"
        ],
        [
          "Global::Personalized Recommendation Service",
          "Global::Relational/Persistent Database"
        ],
        [
          "Global::Recipe Management & Search Service",
          "Global::Distributed Cache Manager"
        ],
        [
          "Global::Recipe Management & Search Service",
          "Global::Food Image Recognition Service"
        ],
        [
          "Global::Recipe Management & Search Service",
          "Global::Nutrition and Diet Management Service"
        ],
        [
          "Global::Recipe Management & Search Service",
          "Global::Relational/Persistent Database"
        ],
        [
          "Global::Recipe Management & Search Service",
          "Global::Secure Media Storage"
        ],
        [
          "Global::User and Authentication Service",
          "Global::Distributed Cache Manager"
        ],
        [
          "Global::User and Authentication Service",
          "Global::Relational/Persistent Database"
        ]
      ],
      "covered_reference_edges": [],
      "supported_predicted_edges": [],
      "unmatched_reference_edges": [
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
      "unmatched_predicted_edges": [
        [
          "Global::API Gateway & Security Filter",
          "Global::Community and Merchant Service"
        ],
        [
          "Global::API Gateway & Security Filter",
          "Global::Nutrition and Diet Management Service"
        ],
        [
          "Global::API Gateway & Security Filter",
          "Global::Personalized Recommendation Service"
        ],
        [
          "Global::API Gateway & Security Filter",
          "Global::Recipe Management & Search Service"
        ],
        [
          "Global::API Gateway & Security Filter",
          "Global::User and Authentication Service"
        ],
        [
          "Global::Community and Merchant Service",
          "Global::Relational/Persistent Database"
        ],
        [
          "Global::Mobile Client Application",
          "Global::API Gateway & Security Filter"
        ],
        [
          "Global::Nutrition and Diet Management Service",
          "Global::Relational/Persistent Database"
        ],
        [
          "Global::Personalized Recommendation Service",
          "Global::Recipe Management & Search Service"
        ],
        [
          "Global::Personalized Recommendation Service",
          "Global::Relational/Persistent Database"
        ],
        [
          "Global::Recipe Management & Search Service",
          "Global::Distributed Cache Manager"
        ],
        [
          "Global::Recipe Management & Search Service",
          "Global::Food Image Recognition Service"
        ],
        [
          "Global::Recipe Management & Search Service",
          "Global::Nutrition and Diet Management Service"
        ],
        [
          "Global::Recipe Management & Search Service",
          "Global::Relational/Persistent Database"
        ],
        [
          "Global::Recipe Management & Search Service",
          "Global::Secure Media Storage"
        ],
        [
          "Global::User and Authentication Service",
          "Global::Distributed Cache Manager"
        ],
        [
          "Global::User and Authentication Service",
          "Global::Relational/Persistent Database"
        ]
      ],
      "internal_reference_edges": [],
      "internal_predicted_edges": [],
      "reference_witnesses": [],
      "predicted_witnesses": [],
      "reference_endpoint_anchors": {
        "Business Layer (Spring Boot Framework)::Modules": [
          0,
          1,
          2,
          3,
          4
        ],
        "Business Layer (Spring Boot Framework)::Modules::Admin Audit": [],
        "Business Layer (Spring Boot Framework)::Modules::Community Sharing": [
          0
        ],
        "Business Layer (Spring Boot Framework)::Modules::Health Management": [
          1
        ],
        "Business Layer (Spring Boot Framework)::Modules::Recipe Search": [
          2
        ],
        "Business Layer (Spring Boot Framework)::Modules::Smart Recommendation": [
          3
        ],
        "Business Layer (Spring Boot Framework)::Modules::User Information": [
          4
        ],
        "Data Layer::Data Cleaning": [],
        "Data Layer::Dataset": [],
        "Data Layer::Read/Write Database": [],
        "Database::MySQL": [
          5
        ],
        "Database::Redis": [
          6
        ],
        "Frontend UI::Recipe App": [
          7
        ],
        "Global::Business Layer (Spring Boot Framework)": [
          0,
          1,
          2,
          3,
          4
        ],
        "Global::Data Layer": [],
        "Global::Database": [
          5,
          6
        ],
        "Global::Frontend UI": [
          7
        ],
        "Global::Runtime Environment": [
          8
        ],
        "Runtime Environment::Flask Service": [
          8
        ],
        "Runtime Environment::Springboot Service": []
      },
      "predicted_endpoint_anchors": {
        "Global::API Gateway & Security Filter": [],
        "Global::Community and Merchant Service": [
          0
        ],
        "Global::Distributed Cache Manager": [
          6
        ],
        "Global::Food Image Recognition Service": [
          8
        ],
        "Global::Mobile Client Application": [
          7
        ],
        "Global::Nutrition and Diet Management Service": [
          1
        ],
        "Global::Personalized Recommendation Service": [
          3
        ],
        "Global::Recipe Management & Search Service": [
          2
        ],
        "Global::Relational/Persistent Database": [
          5
        ],
        "Global::Secure Media Storage": [],
        "Global::User and Authentication Service": [
          4
        ]
      },
      "reference_unanchored_edges": [
        [
          "Global::Business Layer (Spring Boot Framework)",
          "Global::Data Layer"
        ],
        [
          "Global::Data Layer",
          "Global::Database"
        ]
      ],
      "predicted_unanchored_edges": [
        [
          "Global::API Gateway & Security Filter",
          "Global::Community and Merchant Service"
        ],
        [
          "Global::API Gateway & Security Filter",
          "Global::Nutrition and Diet Management Service"
        ],
        [
          "Global::API Gateway & Security Filter",
          "Global::Personalized Recommendation Service"
        ],
        [
          "Global::API Gateway & Security Filter",
          "Global::Recipe Management & Search Service"
        ],
        [
          "Global::API Gateway & Security Filter",
          "Global::User and Authentication Service"
        ],
        [
          "Global::Mobile Client Application",
          "Global::API Gateway & Security Filter"
        ],
        [
          "Global::Recipe Management & Search Service",
          "Global::Secure Media Storage"
        ]
      ]
    },
    "alignment_source": "cache",
    "alignment_file": "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/fase5/resultados/piloto_m2t/v1/original/resultados/proyectos/JAVA/SmartRecipe/evidencias_benchmark/l1-77eb962f1168c08823f99b11c7fc47feeebb8914a36b520ae69e1549f5ab1c3a.json",
    "alignment_provenance": {
      "fingerprint": "26a53352a242c4f5e7e2578639f8d46206f17af0ca4943f78ab83a7749fd87bf",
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
    "alignment_data_sha256": "4e2bfbc96232ae59144468625094c940177dae6e9b0fbbee666ba7c1a80ad5c4"
  },
  "l2": {
    "status": "passed",
    "model": "gpt-6.2-sol",
    "source": "cache",
    "evidence_file": "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/fase5/resultados/piloto_m2t/v1/original/resultados/proyectos/JAVA/SmartRecipe/evidencias_benchmark/l2-3a47e4683ce8ff94d3a36811058443edc563eca516b3ff57ed44ec65d18ad13b.json",
    "metrics": {
      "l2_status": "completed",
      "l2_completeness_score": 2,
      "l2_completeness_reasoning": "The diagram omits client-side image preprocessing and the food check required by FR-003, the approval gate and post-approval push required by FR-009 and FR-013, feedback handling (FR-014), merchant map display (FR-015), and catering data support (FR-016). It also omits the four backend layers (C-005), named frameworks and stores (C-006–C-009), platform targets (C-001, C-002, NFR-011, NFR-012), and architectural provisions for fault restart and atomic uploads (NFR-009, NFR-010). The mobile, backend, inference, and persistence components establish a recognizable system outline. The ASR metric uses the 23 explicit quality requirements and architecture constraints (NFR-001–NFR-014 and C-001–C-009). It gives full credit to C-003 and half credit to NFR-003, NFR-004, NFR-005, NFR-013, NFR-014, and C-006–C-009 for visible but incomplete architectural responses.",
      "l2_faithfulness_score": 2,
      "l2_faithfulness_reasoning": "The API gateway and security filter, distributed cache manager, and separate media store have no concrete SRS basis as architectural components. The mobile HTTPS/REST edge and five RPC/HTTP edges add protocol decisions beyond the stated Ajax and direct interaction (C-004). DR-003 requires persisting image URLs and provides no evidence for a separate file store. C-009 supports backend caching and provides no service-specific allocation to authentication or recipe management. The inference dependency and structured database access have evidence in FR-003, AD-002, C-008, and the data requirements. The unsupported inference rate counts 3 of 11 components and 11 of 17 relations, counting each relation once even when its endpoint and protocol both lack support.",
      "l2_architectural_rationality_score": 2,
      "l2_architectural_rationality_reasoning": "The flat set of services and direct store dependencies obscures the business, control, service, and data-access separation required by C-005, as well as the Spring Boot and Flask responsibility split in C-006 and C-007. Recipe management calls nutrition without showing how nutrition obtains recognized recipe data for FR-005 and FR-006. Community and merchant functionality has no visible coordination with administrator review, leaving no modeled publication gate for FR-009 and FR-013. Recipe management writes to separate media and database components without a visible consistency boundary for NFR-010. The recipe-to-inference dependency is coherent with FR-003 and AD-002.",
      "l2_traceability_score": 2,
      "l2_traceability_reasoning": "The diagram supplies no requirement IDs or evidence annotations on any component or relation. Labels such as `internal-call` and `query` leave the purpose of several dependencies unclear, and the gateway, media storage, and service-specific cache links have no concrete requirement anchors. The recipe-to-inference edge can be reconstructed from FR-003 and AD-002, and database persistence from C-008 and the data requirements, but those mappings depend on reviewer interpretation.",
      "l2_readability_score": 3,
      "l2_readability_reasoning": "All 11 components appear at one level. The diagram provides no grouping for the mobile client, the backend layers required by C-005, Flask inference, or persistence. Generic labels such as `internal-call` and `query` obscure what crosses component boundaries, and `rpc/http` leaves the interaction notation ambiguous. Consistent component declarations and arrow directions make individual links easy to follow.",
      "l2_asr_coverage": 0.2391,
      "l2_unsupported_inference_rate": 0.5,
      "l2_raw_json": "{\"scores\": {\"completeness\": {\"score\": 2, \"reasoning\": \"The diagram omits client-side image preprocessing and the food check required by FR-003, the approval gate and post-approval push required by FR-009 and FR-013, feedback handling (FR-014), merchant map display (FR-015), and catering data support (FR-016). It also omits the four backend layers (C-005), named frameworks and stores (C-006–C-009), platform targets (C-001, C-002, NFR-011, NFR-012), and architectural provisions for fault restart and atomic uploads (NFR-009, NFR-010). The mobile, backend, inference, and persistence components establish a recognizable system outline. The ASR metric uses the 23 explicit quality requirements and architecture constraints (NFR-001–NFR-014 and C-001–C-009). It gives full credit to C-003 and half credit to NFR-003, NFR-004, NFR-005, NFR-013, NFR-014, and C-006–C-009 for visible but incomplete architectural responses.\"}, \"faithfulness\": {\"score\": 2, \"reasoning\": \"The API gateway and security filter, distributed cache manager, and separate media store have no concrete SRS basis as architectural components. The mobile HTTPS/REST edge and five RPC/HTTP edges add protocol decisions beyond the stated Ajax and direct interaction (C-004). DR-003 requires persisting image URLs and provides no evidence for a separate file store. C-009 supports backend caching and provides no service-specific allocation to authentication or recipe management. The inference dependency and structured database access have evidence in FR-003, AD-002, C-008, and the data requirements. The unsupported inference rate counts 3 of 11 components and 11 of 17 relations, counting each relation once even when its endpoint and protocol both lack support.\"}, \"architectural_rationality\": {\"score\": 2, \"reasoning\": \"The flat set of services and direct store dependencies obscures the business, control, service, and data-access separation required by C-005, as well as the Spring Boot and Flask responsibility split in C-006 and C-007. Recipe management calls nutrition without showing how nutrition obtains recognized recipe data for FR-005 and FR-006. Community and merchant functionality has no visible coordination with administrator review, leaving no modeled publication gate for FR-009 and FR-013. Recipe management writes to separate media and database components without a visible consistency boundary for NFR-010. The recipe-to-inference dependency is coherent with FR-003 and AD-002.\"}, \"traceability\": {\"score\": 2, \"reasoning\": \"The diagram supplies no requirement IDs or evidence annotations on any component or relation. Labels such as `internal-call` and `query` leave the purpose of several dependencies unclear, and the gateway, media storage, and service-specific cache links have no concrete requirement anchors. The recipe-to-inference edge can be reconstructed from FR-003 and AD-002, and database persistence from C-008 and the data requirements, but those mappings depend on reviewer interpretation.\"}, \"readability\": {\"score\": 3, \"reasoning\": \"All 11 components appear at one level. The diagram provides no grouping for the mobile client, the backend layers required by C-005, Flask inference, or persistence. Generic labels such as `internal-call` and `query` obscure what crosses component boundaries, and `rpc/http` leaves the interaction notation ambiguous. Consistent component declarations and arrow directions make individual links easy to follow.\"}}, \"metrics\": {\"asr_coverage\": 0.2391, \"unsupported_inference_rate\": 0.5}}",
      "l2_raw_response": "{\n  \"scores\": {\n    \"completeness\": {\n      \"score\": 2,\n      \"reasoning\": \"The diagram omits client-side image preprocessing and the food check required by FR-003, the approval gate and post-approval push required by FR-009 and FR-013, feedback handling (FR-014), merchant map display (FR-015), and catering data support (FR-016). It also omits the four backend layers (C-005), named frameworks and stores (C-006–C-009), platform targets (C-001, C-002, NFR-011, NFR-012), and architectural provisions for fault restart and atomic uploads (NFR-009, NFR-010). The mobile, backend, inference, and persistence components establish a recognizable system outline. The ASR metric uses the 23 explicit quality requirements and architecture constraints (NFR-001–NFR-014 and C-001–C-009). It gives full credit to C-003 and half credit to NFR-003, NFR-004, NFR-005, NFR-013, NFR-014, and C-006–C-009 for visible but incomplete architectural responses.\"\n    },\n    \"faithfulness\": {\n      \"score\": 2,\n      \"reasoning\": \"The API gateway and security filter, distributed cache manager, and separate media store have no concrete SRS basis as architectural components. The mobile HTTPS/REST edge and five RPC/HTTP edges add protocol decisions beyond the stated Ajax and direct interaction (C-004). DR-003 requires persisting image URLs and provides no evidence for a separate file store. C-009 supports backend caching and provides no service-specific allocation to authentication or recipe management. The inference dependency and structured database access have evidence in FR-003, AD-002, C-008, and the data requirements. The unsupported inference rate counts 3 of 11 components and 11 of 17 relations, counting each relation once even when its endpoint and protocol both lack support.\"\n    },\n    \"architectural_rationality\": {\n      \"score\": 2,\n      \"reasoning\": \"The flat set of services and direct store dependencies obscures the business, control, service, and data-access separation required by C-005, as well as the Spring Boot and Flask responsibility split in C-006 and C-007. Recipe management calls nutrition without showing how nutrition obtains recognized recipe data for FR-005 and FR-006. Community and merchant functionality has no visible coordination with administrator review, leaving no modeled publication gate for FR-009 and FR-013. Recipe management writes to separate media and database components without a visible consistency boundary for NFR-010. The recipe-to-inference dependency is coherent with FR-003 and AD-002.\"\n    },\n    \"traceability\": {\n      \"score\": 2,\n      \"reasoning\": \"The diagram supplies no requirement IDs or evidence annotations on any component or relation. Labels such as `internal-call` and `query` leave the purpose of several dependencies unclear, and the gateway, media storage, and service-specific cache links have no concrete requirement anchors. The recipe-to-inference edge can be reconstructed from FR-003 and AD-002, and database persistence from C-008 and the data requirements, but those mappings depend on reviewer interpretation.\"\n    },\n    \"readability\": {\n      \"score\": 3,\n      \"reasoning\": \"All 11 components appear at one level. The diagram provides no grouping for the mobile client, the backend layers required by C-005, Flask inference, or persistence. Generic labels such as `internal-call` and `query` obscure what crosses component boundaries, and `rpc/http` leaves the interaction notation ambiguous. Consistent component declarations and arrow directions make individual links easy to follow.\"\n    }\n  },\n  \"metrics\": {\n    \"asr_coverage\": 0.2391,\n    \"unsupported_inference_rate\": 0.5\n  }\n}",
      "l2_normalized_json": "{\"scores\": {\"completeness\": {\"score\": 2, \"reasoning\": \"The diagram omits client-side image preprocessing and the food check required by FR-003, the approval gate and post-approval push required by FR-009 and FR-013, feedback handling (FR-014), merchant map display (FR-015), and catering data support (FR-016). It also omits the four backend layers (C-005), named frameworks and stores (C-006–C-009), platform targets (C-001, C-002, NFR-011, NFR-012), and architectural provisions for fault restart and atomic uploads (NFR-009, NFR-010). The mobile, backend, inference, and persistence components establish a recognizable system outline. The ASR metric uses the 23 explicit quality requirements and architecture constraints (NFR-001–NFR-014 and C-001–C-009). It gives full credit to C-003 and half credit to NFR-003, NFR-004, NFR-005, NFR-013, NFR-014, and C-006–C-009 for visible but incomplete architectural responses.\"}, \"faithfulness\": {\"score\": 2, \"reasoning\": \"The API gateway and security filter, distributed cache manager, and separate media store have no concrete SRS basis as architectural components. The mobile HTTPS/REST edge and five RPC/HTTP edges add protocol decisions beyond the stated Ajax and direct interaction (C-004). DR-003 requires persisting image URLs and provides no evidence for a separate file store. C-009 supports backend caching and provides no service-specific allocation to authentication or recipe management. The inference dependency and structured database access have evidence in FR-003, AD-002, C-008, and the data requirements. The unsupported inference rate counts 3 of 11 components and 11 of 17 relations, counting each relation once even when its endpoint and protocol both lack support.\"}, \"architectural_rationality\": {\"score\": 2, \"reasoning\": \"The flat set of services and direct store dependencies obscures the business, control, service, and data-access separation required by C-005, as well as the Spring Boot and Flask responsibility split in C-006 and C-007. Recipe management calls nutrition without showing how nutrition obtains recognized recipe data for FR-005 and FR-006. Community and merchant functionality has no visible coordination with administrator review, leaving no modeled publication gate for FR-009 and FR-013. Recipe management writes to separate media and database components without a visible consistency boundary for NFR-010. The recipe-to-inference dependency is coherent with FR-003 and AD-002.\"}, \"traceability\": {\"score\": 2, \"reasoning\": \"The diagram supplies no requirement IDs or evidence annotations on any component or relation. Labels such as `internal-call` and `query` leave the purpose of several dependencies unclear, and the gateway, media storage, and service-specific cache links have no concrete requirement anchors. The recipe-to-inference edge can be reconstructed from FR-003 and AD-002, and database persistence from C-008 and the data requirements, but those mappings depend on reviewer interpretation.\"}, \"readability\": {\"score\": 3, \"reasoning\": \"All 11 components appear at one level. The diagram provides no grouping for the mobile client, the backend layers required by C-005, Flask inference, or persistence. Generic labels such as `internal-call` and `query` obscure what crosses component boundaries, and `rpc/http` leaves the interaction notation ambiguous. Consistent component declarations and arrow directions make individual links easy to follow.\"}}, \"metrics\": {\"asr_coverage\": 0.2391, \"unsupported_inference_rate\": 0.5}}",
      "l2_format_repaired": false,
      "l2_error": null,
      "l2_requirement_coverage": 0.5238095238095238,
      "l2_requirement_coverage_percent": 52.38095238095238,
      "l2_requirement_coverage_status": "completed",
      "l2_requirement_coverage_error": null,
      "l2_requirement_coverage_version": "reqcov-main-responsibility-v1",
      "l2_requirement_count": 21,
      "l2_covered_requirement_count": 11,
      "l2_requirement_assessments_json": "[{\"req_id\": \"SmartRecipe-R001-A\", \"main_responsibility\": \"Account registration, user and administrator authentication, and persistence of identity and login state\", \"covered\": 1, \"evidence\": [\"component \\\"User and Authentication Service\\\" as CMPAUTHSERVICE\", \"CMPAPIGATEWAY --> CMPAUTHSERVICE : rpc/http\", \"CMPAUTHSERVICE --> CMPPRIMARYDATABASE : database-access\"], \"reason\": \"The authentication service owns user identity and authentication and has a dedicated path to persistent storage.\"}, {\"req_id\": \"SmartRecipe-R001-B\", \"main_responsibility\": \"Restrict batch user account administration to authorized administrators\", \"covered\": 0, \"evidence\": [\"component \\\"User and Authentication Service\\\" as CMPAUTHSERVICE\", \"component \\\"API Gateway & Security Filter\\\" as CMPAPIGATEWAY\"], \"reason\": \"The view shows authentication and request filtering. It lacks an identifiable administrator account-management responsibility.\"}, {\"req_id\": \"SmartRecipe-R002\", \"main_responsibility\": \"Recognize food from submitted photos and return corresponding recipe information\", \"covered\": 1, \"evidence\": [\"component \\\"Food Image Recognition Service\\\" as CMPAIRECOGNITIONSERVICE\", \"component \\\"Recipe Management & Search Service\\\" as CMPRECIPESERVICE\", \"CMPRECIPESERVICE --> CMPAIRECOGNITIONSERVICE : internal-call\", \"CMPRECIPESERVICE --> CMPPRIMARYDATABASE : database-access\"], \"reason\": \"The recipe service connects image recognition with access to persistent recipe data.\"}, {\"req_id\": \"SmartRecipe-R003\", \"main_responsibility\": \"Search recipes by keyword and return relevant matches\", \"covered\": 1, \"evidence\": [\"component \\\"Recipe Management & Search Service\\\" as CMPRECIPESERVICE\", \"CMPRECIPESERVICE --> CMPPRIMARYDATABASE : database-access\"], \"reason\": \"The service explicitly owns recipe search and has access to stored data.\"}, {\"req_id\": \"SmartRecipe-R004-A\", \"main_responsibility\": \"Analyze recognized recipes for nutrition and calories using stored ingredient data\", \"covered\": 1, \"evidence\": [\"component \\\"Nutrition and Diet Management Service\\\" as CMPNUTRITIONDIETSERVICE\", \"CMPRECIPESERVICE --> CMPNUTRITIONDIETSERVICE : internal-call\", \"CMPNUTRITIONDIETSERVICE --> CMPPRIMARYDATABASE : database-access\"], \"reason\": \"The recipe service invokes a dedicated nutrition service that can access persistent data for analysis.\"}, {\"req_id\": \"SmartRecipe-R004-B\", \"main_responsibility\": \"Store ingredient-pair restriction rules and apply them to warn about incompatible ingredients\", \"covered\": 0, \"evidence\": [], \"reason\": \"The view identifies neither ingredient-pair rules nor a responsibility for evaluating them and issuing warnings.\"}, {\"req_id\": \"SmartRecipe-R004-C\", \"main_responsibility\": \"Use personal health and recipe nutrition data to generate individualized advice and calorie-targeted diet plans\", \"covered\": 1, \"evidence\": [\"component \\\"Nutrition and Diet Management Service\\\" as CMPNUTRITIONDIETSERVICE\", \"CMPAPIGATEWAY --> CMPNUTRITIONDIETSERVICE : rpc/http\", \"CMPRECIPESERVICE --> CMPNUTRITIONDIETSERVICE : internal-call\", \"CMPNUTRITIONDIETSERVICE --> CMPPRIMARYDATABASE : database-access\"], \"reason\": \"The nutrition and diet service gives advice and planning an architectural home, with entry points for user requests and recipe operations and access to persistent data.\"}, {\"req_id\": \"SmartRecipe-R004-D\", \"main_responsibility\": \"Record diet-plan check-ins and use them for end-of-cycle evaluation and follow-up advice\", \"covered\": 0, \"evidence\": [\"component \\\"Nutrition and Diet Management Service\\\" as CMPNUTRITIONDIETSERVICE\"], \"reason\": \"The service name establishes general diet management. The view provides no identifiable responsibility for check-in tracking or evaluation based on those records.\"}, {\"req_id\": \"SmartRecipe-R005\", \"main_responsibility\": \"Manage recipe submissions through administrator review and publish approved content to the community\", \"covered\": 0, \"evidence\": [\"component \\\"Community and Merchant Service\\\" as CMPCOMMUNITYMERCHANTSERVICE\", \"component \\\"Recipe Management & Search Service\\\" as CMPRECIPESERVICE\", \"CMPRECIPESERVICE --> CMPOBJECTSTORAGE : file-storage\"], \"reason\": \"The view provides community and recipe capabilities and media storage. It does not identify an approval workflow or a link from review to publication.\"}, {\"req_id\": \"SmartRecipe-R006\", \"main_responsibility\": \"Support browsing and interaction with shared recipes and retain interaction records\", \"covered\": 1, \"evidence\": [\"component \\\"Community and Merchant Service\\\" as CMPCOMMUNITYMERCHANTSERVICE\", \"CMPAPIGATEWAY --> CMPCOMMUNITYMERCHANTSERVICE : rpc/http\", \"CMPCOMMUNITYMERCHANTSERVICE --> CMPPRIMARYDATABASE : database-access\"], \"reason\": \"The community service represents user-facing community interactions and has a path to retain community records.\"}, {\"req_id\": \"SmartRecipe-R007\", \"main_responsibility\": \"Generate and retain personalized recipe or user recommendations using behavioral and follow data\", \"covered\": 1, \"evidence\": [\"component \\\"Personalized Recommendation Service\\\" as CMPRECOMMENDATIONSERVICE\", \"CMPRECOMMENDATIONSERVICE --> CMPPRIMARYDATABASE : database-access\", \"CMPRECOMMENDATIONSERVICE --> CMPRECIPESERVICE : query\"], \"reason\": \"The dedicated service explicitly owns personalized recommendations and has access to persistent data and recipe queries.\"}, {\"req_id\": \"SmartRecipe-R008\", \"main_responsibility\": \"Provide authenticated administrator operations for recipe maintenance, dataset uploads, and user feedback\", \"covered\": 0, \"evidence\": [\"component \\\"Recipe Management & Search Service\\\" as CMPRECIPESERVICE\", \"component \\\"User and Authentication Service\\\" as CMPAUTHSERVICE\"], \"reason\": \"The view identifies recipe management and authentication. It lacks an identifiable administrator operations responsibility for maintaining recipes and datasets and handling feedback.\"}, {\"req_id\": \"SmartRecipe-R009\", \"main_responsibility\": \"Store merchant coordinates and show merchant locations on a map in relevant content\", \"covered\": 0, \"evidence\": [\"component \\\"Community and Merchant Service\\\" as CMPCOMMUNITYMERCHANTSERVICE\", \"CMPCOMMUNITYMERCHANTSERVICE --> CMPPRIMARYDATABASE : database-access\"], \"reason\": \"The merchant service has database access. The view provides no identifiable geolocation data or map-display capability.\"}, {\"req_id\": \"SmartRecipe-R011\", \"main_responsibility\": \"Provide a mobile client that communicates with backend services and supports common mobile platforms\", \"covered\": 1, \"evidence\": [\"component \\\"Mobile Client Application\\\" as CMPMOBILEAPP\", \"CMPMOBILEAPP --> CMPAPIGATEWAY : https/rest\"], \"reason\": \"The view represents the mobile client and its backend interface. Supported mobile platforms are unspecified.\"}, {\"req_id\": \"SmartRecipe-R012-A\", \"main_responsibility\": \"Make the mobile photo-to-recipe workflow clear, simple, and smooth\", \"covered\": 0, \"evidence\": [\"component \\\"Mobile Client Application\\\" as CMPMOBILEAPP\"], \"reason\": \"The view identifies the client but provides no workflow design or assigned responsibility addressing ease of use for photo submission and recipe retrieval.\"}, {\"req_id\": \"SmartRecipe-R012-B\", \"main_responsibility\": \"Restart promptly after a non-hardware fault while preserving persistent data\", \"covered\": 0, \"evidence\": [\"component \\\"Relational/Persistent Database\\\" as CMPPRIMARYDATABASE\"], \"reason\": \"The database represents durable storage. The view identifies no restart or service recovery mechanism.\"}, {\"req_id\": \"SmartRecipe-R013-A\", \"main_responsibility\": \"Prevent unauthorized disclosure of personal information and uploaded photos\", \"covered\": 1, \"evidence\": [\"component \\\"API Gateway & Security Filter\\\" as CMPAPIGATEWAY\", \"CMPMOBILEAPP --> CMPAPIGATEWAY : https/rest\", \"CMPAPIGATEWAY --> CMPAUTHSERVICE : rpc/http\", \"CMPRECIPESERVICE --> CMPOBJECTSTORAGE : file-storage\"], \"reason\": \"HTTPS and a security-filtering entry point connected to authentication support confidentiality, and the recipe service accesses a separate media store.\"}, {\"req_id\": \"SmartRecipe-R013-B\", \"main_responsibility\": \"Reject improper operations and invalid writes and keep image and recipe uploads atomic\", \"covered\": 0, \"evidence\": [\"CMPRECIPESERVICE --> CMPOBJECTSTORAGE : file-storage\", \"CMPRECIPESERVICE --> CMPPRIMARYDATABASE : database-access\"], \"reason\": \"The view depicts both storage paths without a validation responsibility or a mechanism that coordinates them to prevent incomplete recipe entries.\"}, {\"req_id\": \"SmartRecipe-R014-A\", \"main_responsibility\": \"Improve backend processing performance through data caching\", \"covered\": 1, \"evidence\": [\"component \\\"Distributed Cache Manager\\\" as CMPCACHEMANAGER\", \"CMPAUTHSERVICE --> CMPCACHEMANAGER : cache-access\", \"CMPRECIPESERVICE --> CMPCACHEMANAGER : cache-access\"], \"reason\": \"Authentication and recipe services explicitly access a shared backend cache.\"}, {\"req_id\": \"SmartRecipe-R014-B\", \"main_responsibility\": \"Support backend deployment across mainstream operating systems\", \"covered\": 0, \"evidence\": [], \"reason\": \"The view identifies no supported host platforms, portable runtime, or deployment arrangement that addresses operating-system portability.\"}, {\"req_id\": \"SmartRecipe-R014-C\", \"main_responsibility\": \"Enable independent evolution of data representations, backend interfaces, and frontend layout\", \"covered\": 1, \"evidence\": [\"CMPMOBILEAPP --> CMPAPIGATEWAY : https/rest\", \"CMPAPIGATEWAY --> CMPRECIPESERVICE : rpc/http\", \"CMPAPIGATEWAY --> CMPNUTRITIONDIETSERVICE : rpc/http\", \"CMPRECIPESERVICE --> CMPPRIMARYDATABASE : database-access\", \"CMPRECIPESERVICE --> CMPOBJECTSTORAGE : file-storage\"], \"reason\": \"The gateway separates the mobile client from domain service interfaces, and explicit storage boundaries provide places for data representations to evolve.\"}]",
      "l2_requirement_coverage_raw_response": "{\n  \"requirement_assessments\": [\n    {\n      \"req_id\": \"SmartRecipe-R001-A\",\n      \"main_responsibility\": \"Account registration, user and administrator authentication, and persistence of identity and login state\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"User and Authentication Service\\\" as CMPAUTHSERVICE\",\n        \"CMPAPIGATEWAY --> CMPAUTHSERVICE : rpc/http\",\n        \"CMPAUTHSERVICE --> CMPPRIMARYDATABASE : database-access\"\n      ],\n      \"reason\": \"The authentication service owns user identity and authentication and has a dedicated path to persistent storage.\"\n    },\n    {\n      \"req_id\": \"SmartRecipe-R001-B\",\n      \"main_responsibility\": \"Restrict batch user account administration to authorized administrators\",\n      \"covered\": 0,\n      \"evidence\": [\n        \"component \\\"User and Authentication Service\\\" as CMPAUTHSERVICE\",\n        \"component \\\"API Gateway & Security Filter\\\" as CMPAPIGATEWAY\"\n      ],\n      \"reason\": \"The view shows authentication and request filtering. It lacks an identifiable administrator account-management responsibility.\"\n    },\n    {\n      \"req_id\": \"SmartRecipe-R002\",\n      \"main_responsibility\": \"Recognize food from submitted photos and return corresponding recipe information\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"Food Image Recognition Service\\\" as CMPAIRECOGNITIONSERVICE\",\n        \"component \\\"Recipe Management & Search Service\\\" as CMPRECIPESERVICE\",\n        \"CMPRECIPESERVICE --> CMPAIRECOGNITIONSERVICE : internal-call\",\n        \"CMPRECIPESERVICE --> CMPPRIMARYDATABASE : database-access\"\n      ],\n      \"reason\": \"The recipe service connects image recognition with access to persistent recipe data.\"\n    },\n    {\n      \"req_id\": \"SmartRecipe-R003\",\n      \"main_responsibility\": \"Search recipes by keyword and return relevant matches\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"Recipe Management & Search Service\\\" as CMPRECIPESERVICE\",\n        \"CMPRECIPESERVICE --> CMPPRIMARYDATABASE : database-access\"\n      ],\n      \"reason\": \"The service explicitly owns recipe search and has access to stored data.\"\n    },\n    {\n      \"req_id\": \"SmartRecipe-R004-A\",\n      \"main_responsibility\": \"Analyze recognized recipes for nutrition and calories using stored ingredient data\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"Nutrition and Diet Management Service\\\" as CMPNUTRITIONDIETSERVICE\",\n        \"CMPRECIPESERVICE --> CMPNUTRITIONDIETSERVICE : internal-call\",\n        \"CMPNUTRITIONDIETSERVICE --> CMPPRIMARYDATABASE : database-access\"\n      ],\n      \"reason\": \"The recipe service invokes a dedicated nutrition service that can access persistent data for analysis.\"\n    },\n    {\n      \"req_id\": \"SmartRecipe-R004-B\",\n      \"main_responsibility\": \"Store ingredient-pair restriction rules and apply them to warn about incompatible ingredients\",\n      \"covered\": 0,\n      \"evidence\": [],\n      \"reason\": \"The view identifies neither ingredient-pair rules nor a responsibility for evaluating them and issuing warnings.\"\n    },\n    {\n      \"req_id\": \"SmartRecipe-R004-C\",\n      \"main_responsibility\": \"Use personal health and recipe nutrition data to generate individualized advice and calorie-targeted diet plans\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"Nutrition and Diet Management Service\\\" as CMPNUTRITIONDIETSERVICE\",\n        \"CMPAPIGATEWAY --> CMPNUTRITIONDIETSERVICE : rpc/http\",\n        \"CMPRECIPESERVICE --> CMPNUTRITIONDIETSERVICE : internal-call\",\n        \"CMPNUTRITIONDIETSERVICE --> CMPPRIMARYDATABASE : database-access\"\n      ],\n      \"reason\": \"The nutrition and diet service gives advice and planning an architectural home, with entry points for user requests and recipe operations and access to persistent data.\"\n    },\n    {\n      \"req_id\": \"SmartRecipe-R004-D\",\n      \"main_responsibility\": \"Record diet-plan check-ins and use them for end-of-cycle evaluation and follow-up advice\",\n      \"covered\": 0,\n      \"evidence\": [\n        \"component \\\"Nutrition and Diet Management Service\\\" as CMPNUTRITIONDIETSERVICE\"\n      ],\n      \"reason\": \"The service name establishes general diet management. The view provides no identifiable responsibility for check-in tracking or evaluation based on those records.\"\n    },\n    {\n      \"req_id\": \"SmartRecipe-R005\",\n      \"main_responsibility\": \"Manage recipe submissions through administrator review and publish approved content to the community\",\n      \"covered\": 0,\n      \"evidence\": [\n        \"component \\\"Community and Merchant Service\\\" as CMPCOMMUNITYMERCHANTSERVICE\",\n        \"component \\\"Recipe Management & Search Service\\\" as CMPRECIPESERVICE\",\n        \"CMPRECIPESERVICE --> CMPOBJECTSTORAGE : file-storage\"\n      ],\n      \"reason\": \"The view provides community and recipe capabilities and media storage. It does not identify an approval workflow or a link from review to publication.\"\n    },\n    {\n      \"req_id\": \"SmartRecipe-R006\",\n      \"main_responsibility\": \"Support browsing and interaction with shared recipes and retain interaction records\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"Community and Merchant Service\\\" as CMPCOMMUNITYMERCHANTSERVICE\",\n        \"CMPAPIGATEWAY --> CMPCOMMUNITYMERCHANTSERVICE : rpc/http\",\n        \"CMPCOMMUNITYMERCHANTSERVICE --> CMPPRIMARYDATABASE : database-access\"\n      ],\n      \"reason\": \"The community service represents user-facing community interactions and has a path to retain community records.\"\n    },\n    {\n      \"req_id\": \"SmartRecipe-R007\",\n      \"main_responsibility\": \"Generate and retain personalized recipe or user recommendations using behavioral and follow data\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"Personalized Recommendation Service\\\" as CMPRECOMMENDATIONSERVICE\",\n        \"CMPRECOMMENDATIONSERVICE --> CMPPRIMARYDATABASE : database-access\",\n        \"CMPRECOMMENDATIONSERVICE --> CMPRECIPESERVICE : query\"\n      ],\n      \"reason\": \"The dedicated service explicitly owns personalized recommendations and has access to persistent data and recipe queries.\"\n    },\n    {\n      \"req_id\": \"SmartRecipe-R008\",\n      \"main_responsibility\": \"Provide authenticated administrator operations for recipe maintenance, dataset uploads, and user feedback\",\n      \"covered\": 0,\n      \"evidence\": [\n        \"component \\\"Recipe Management & Search Service\\\" as CMPRECIPESERVICE\",\n        \"component \\\"User and Authentication Service\\\" as CMPAUTHSERVICE\"\n      ],\n      \"reason\": \"The view identifies recipe management and authentication. It lacks an identifiable administrator operations responsibility for maintaining recipes and datasets and handling feedback.\"\n    },\n    {\n      \"req_id\": \"SmartRecipe-R009\",\n      \"main_responsibility\": \"Store merchant coordinates and show merchant locations on a map in relevant content\",\n      \"covered\": 0,\n      \"evidence\": [\n        \"component \\\"Community and Merchant Service\\\" as CMPCOMMUNITYMERCHANTSERVICE\",\n        \"CMPCOMMUNITYMERCHANTSERVICE --> CMPPRIMARYDATABASE : database-access\"\n      ],\n      \"reason\": \"The merchant service has database access. The view provides no identifiable geolocation data or map-display capability.\"\n    },\n    {\n      \"req_id\": \"SmartRecipe-R011\",\n      \"main_responsibility\": \"Provide a mobile client that communicates with backend services and supports common mobile platforms\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"Mobile Client Application\\\" as CMPMOBILEAPP\",\n        \"CMPMOBILEAPP --> CMPAPIGATEWAY : https/rest\"\n      ],\n      \"reason\": \"The view represents the mobile client and its backend interface. Supported mobile platforms are unspecified.\"\n    },\n    {\n      \"req_id\": \"SmartRecipe-R012-A\",\n      \"main_responsibility\": \"Make the mobile photo-to-recipe workflow clear, simple, and smooth\",\n      \"covered\": 0,\n      \"evidence\": [\n        \"component \\\"Mobile Client Application\\\" as CMPMOBILEAPP\"\n      ],\n      \"reason\": \"The view identifies the client but provides no workflow design or assigned responsibility addressing ease of use for photo submission and recipe retrieval.\"\n    },\n    {\n      \"req_id\": \"SmartRecipe-R012-B\",\n      \"main_responsibility\": \"Restart promptly after a non-hardware fault while preserving persistent data\",\n      \"covered\": 0,\n      \"evidence\": [\n        \"component \\\"Relational/Persistent Database\\\" as CMPPRIMARYDATABASE\"\n      ],\n      \"reason\": \"The database represents durable storage. The view identifies no restart or service recovery mechanism.\"\n    },\n    {\n      \"req_id\": \"SmartRecipe-R013-A\",\n      \"main_responsibility\": \"Prevent unauthorized disclosure of personal information and uploaded photos\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"API Gateway & Security Filter\\\" as CMPAPIGATEWAY\",\n        \"CMPMOBILEAPP --> CMPAPIGATEWAY : https/rest\",\n        \"CMPAPIGATEWAY --> CMPAUTHSERVICE : rpc/http\",\n        \"CMPRECIPESERVICE --> CMPOBJECTSTORAGE : file-storage\"\n      ],\n      \"reason\": \"HTTPS and a security-filtering entry point connected to authentication support confidentiality, and the recipe service accesses a separate media store.\"\n    },\n    {\n      \"req_id\": \"SmartRecipe-R013-B\",\n      \"main_responsibility\": \"Reject improper operations and invalid writes and keep image and recipe uploads atomic\",\n      \"covered\": 0,\n      \"evidence\": [\n        \"CMPRECIPESERVICE --> CMPOBJECTSTORAGE : file-storage\",\n        \"CMPRECIPESERVICE --> CMPPRIMARYDATABASE : database-access\"\n      ],\n      \"reason\": \"The view depicts both storage paths without a validation responsibility or a mechanism that coordinates them to prevent incomplete recipe entries.\"\n    },\n    {\n      \"req_id\": \"SmartRecipe-R014-A\",\n      \"main_responsibility\": \"Improve backend processing performance through data caching\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"Distributed Cache Manager\\\" as CMPCACHEMANAGER\",\n        \"CMPAUTHSERVICE --> CMPCACHEMANAGER : cache-access\",\n        \"CMPRECIPESERVICE --> CMPCACHEMANAGER : cache-access\"\n      ],\n      \"reason\": \"Authentication and recipe services explicitly access a shared backend cache.\"\n    },\n    {\n      \"req_id\": \"SmartRecipe-R014-B\",\n      \"main_responsibility\": \"Support backend deployment across mainstream operating systems\",\n      \"covered\": 0,\n      \"evidence\": [],\n      \"reason\": \"The view identifies no supported host platforms, portable runtime, or deployment arrangement that addresses operating-system portability.\"\n    },\n    {\n      \"req_id\": \"SmartRecipe-R014-C\",\n      \"main_responsibility\": \"Enable independent evolution of data representations, backend interfaces, and frontend layout\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"CMPMOBILEAPP --> CMPAPIGATEWAY : https/rest\",\n        \"CMPAPIGATEWAY --> CMPRECIPESERVICE : rpc/http\",\n        \"CMPAPIGATEWAY --> CMPNUTRITIONDIETSERVICE : rpc/http\",\n        \"CMPRECIPESERVICE --> CMPPRIMARYDATABASE : database-access\",\n        \"CMPRECIPESERVICE --> CMPOBJECTSTORAGE : file-storage\"\n      ],\n      \"reason\": \"The gateway separates the mobile client from domain service interfaces, and explicit storage boundaries provide places for data representations to evolve.\"\n    }\n  ]\n}",
      "l2_input_signature": "f9e9adb0be90ca8de51529932df76aa56bba66970ed5a260656baa794fdc6327",
      "judge_metadata": {
        "transport": "codex-cli",
        "auth": "chatgpt",
        "model": "gpt-6.2-sol",
        "reasoning_effort": "medium"
      }
    }
  },
  "hashes": {
    "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/fase5/resultados/piloto_m2t/v1/entradas/JAVA/SmartRecipe/req_final.jsonl": "2331c1a50df7fcff5bb0ce5ef91a90176e94cc194efd72e65b81df45e2e917a7",
    "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/fase5/resultados/piloto_m2t/v1/entradas/JAVA/SmartRecipe/AD/ad.puml": "3737f70c5575977b2b5f16fd78d123b66ab2ad4cce932edffd9a140f90a0519d",
    "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/fase5/resultados/piloto_m2t/v1/original/salidas/JAVA/SmartRecipe/3_modelo_validado.json": "80ea79e32e1cb867884057eecb6c0081f09e285ffa15cae2508381b47f009fa4",
    "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/fase5/resultados/piloto_m2t/v1/original/salidas/JAVA/SmartRecipe/4_codigo_final.puml": "482d3c2f212a05a1ec80e52feb6aa9b7ddb2cc637795bdd647ce583ff311efc2",
    "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/fase5/resultados/piloto_m2t/v1/entradas/JAVA/SmartRecipe/checked_srs.md": "08865ef07fc09fdcd93691d95b0bb8c9f413377d6175b2808cf28eb59b8df9ed"
  }
}
```


## Tabla comparativa

| # | Lenguaje | Proyecto | Estado operativo | \|R\| entrada | \|R_A\| | \|C\| | \|K\| | Cobertura(R_A) | Revisión estructural | Render SVG | Nodos GT | Relaciones GT | \|C\|/Nodos GT | \|K\|/Rel. GT |
|---:|---|---|---|---:|---:|---:|---:|---:|:---:|:---:|---:|---:|---:|---:|
| 1 | JAVA | SmartRecipe | F3 aceptado | 21 | 21 | 11 | 17 | 100.0 % | Conforme | Satisfactorio | 20 | 4 | 0.55 | 4.25 |
| | | **Promedio** | | 21 | 21 | 11 | 17 | 100.0 % | | | 20 | 4 | 0.55 | 4.25 |

## Evaluación R2ABench

L1 jerárquico usa proporciones de 0 a 1. Las cinco dimensiones de L2 usan escala de 1 a 5. ReqCov se informa en porcentaje.

| Proyecto | L1 | Precisión | Recall | F1 | L2 | Completitud | Fidelidad al SRS | Racionalidad | Trazabilidad | Legibilidad | ReqCov % |
|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|
| JAVA/SmartRecipe | passed | 0.000 | 0.000 | 0.000 | passed | 2 | 2 | 2 | 2 | 3 | 52.4 |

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
