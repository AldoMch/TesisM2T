# Resultados de validación: 2 proyectos E-R2A

Generado por `fase5_reporte_validacion.py` el 2026-11-24 05:27 (America/Lima).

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
| JAVA/SmartRecipe | passed | passed | passed | passed | passed | passed | passed | passed | passed |
| JAVA/ModelSharePlatform | passed | passed | passed | passed | passed | passed | passed | passed | passed |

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
        "/tmp/tesis_m2t_vn92uz0t/candidate.puml"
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
      "duration_seconds": 0.6227745569995022
    },
    "render": {
      "command": [
        "/usr/bin/plantuml",
        "-charset",
        "UTF-8",
        "-tsvg",
        "/tmp/tesis_m2t_vn92uz0t/candidate.puml"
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
      "duration_seconds": 1.8009975959994335,
      "artifact_sha256": "6f67d5c10ab538b8b4eb7926e9470159f8af2736930cd676d75a6292b7887c8a",
      "artifact": "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/fase5/resultados/piloto_m2t/v1/enriquecido/resultados/proyectos/JAVA/SmartRecipe/evidencias_fase5/JAVA_SmartRecipe_2026-11-24_05-27-32_757665.svg"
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
      "l1_boundary_accuracy": 0.888889,
      "l1_matched_group_count": 9,
      "l1_structural_similarity": 47.272727,
      "l1_structural_discrepancy": 29,
      "l1_structural_denominator": 55,
      "l1_unmatched_reference_node_count": 5,
      "l1_unmatched_predicted_node_count": 2,
      "l1_matched_node_count": 9,
      "l1_layer_disagreement_count": 1,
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
      "l1_predicted_grouping_node_count": 5,
      "l1_predicted_container_edge_count": 0,
      "l1_predicted_undirected_edge_count": 0,
      "l1_predicted_duplicate_edge_count": 0,
      "l1_predicted_layout_edge_count": 0,
      "l1_alignment_metric_version": "l1-correspondence-v2",
      "l1_reference_graph_node_count": 20,
      "l1_reference_unanchored_edge_count": 2,
      "l1_reference_included_container_edge_count": 4,
      "l1_predicted_graph_node_count": 16,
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
          "business::Community and Merchant Service",
          "data::Relational/Persistent Database"
        ],
        [
          "business::Nutrition and Diet Management Service",
          "data::Relational/Persistent Database"
        ],
        [
          "business::Personalized Recommendation Service",
          "business::Recipe Management & Search Service"
        ],
        [
          "business::Personalized Recommendation Service",
          "data::Relational/Persistent Database"
        ],
        [
          "business::Recipe Management & Search Service",
          "business::Food Image Recognition Service"
        ],
        [
          "business::Recipe Management & Search Service",
          "business::Nutrition and Diet Management Service"
        ],
        [
          "business::Recipe Management & Search Service",
          "data::Relational/Persistent Database"
        ],
        [
          "business::Recipe Management & Search Service",
          "data::Secure Media Storage"
        ],
        [
          "business::Recipe Management & Search Service",
          "infrastructure::Distributed Cache Manager"
        ],
        [
          "business::User and Authentication Service",
          "data::Relational/Persistent Database"
        ],
        [
          "business::User and Authentication Service",
          "infrastructure::Distributed Cache Manager"
        ],
        [
          "entrypoint::API Gateway & Security Filter",
          "business::Community and Merchant Service"
        ],
        [
          "entrypoint::API Gateway & Security Filter",
          "business::Nutrition and Diet Management Service"
        ],
        [
          "entrypoint::API Gateway & Security Filter",
          "business::Personalized Recommendation Service"
        ],
        [
          "entrypoint::API Gateway & Security Filter",
          "business::Recipe Management & Search Service"
        ],
        [
          "entrypoint::API Gateway & Security Filter",
          "business::User and Authentication Service"
        ],
        [
          "presentation::Mobile Client Application",
          "entrypoint::API Gateway & Security Filter"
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
          "business::Community and Merchant Service",
          "data::Relational/Persistent Database"
        ],
        [
          "business::Nutrition and Diet Management Service",
          "data::Relational/Persistent Database"
        ],
        [
          "business::Personalized Recommendation Service",
          "business::Recipe Management & Search Service"
        ],
        [
          "business::Personalized Recommendation Service",
          "data::Relational/Persistent Database"
        ],
        [
          "business::Recipe Management & Search Service",
          "business::Food Image Recognition Service"
        ],
        [
          "business::Recipe Management & Search Service",
          "business::Nutrition and Diet Management Service"
        ],
        [
          "business::Recipe Management & Search Service",
          "data::Relational/Persistent Database"
        ],
        [
          "business::Recipe Management & Search Service",
          "data::Secure Media Storage"
        ],
        [
          "business::Recipe Management & Search Service",
          "infrastructure::Distributed Cache Manager"
        ],
        [
          "business::User and Authentication Service",
          "data::Relational/Persistent Database"
        ],
        [
          "business::User and Authentication Service",
          "infrastructure::Distributed Cache Manager"
        ],
        [
          "entrypoint::API Gateway & Security Filter",
          "business::Community and Merchant Service"
        ],
        [
          "entrypoint::API Gateway & Security Filter",
          "business::Nutrition and Diet Management Service"
        ],
        [
          "entrypoint::API Gateway & Security Filter",
          "business::Personalized Recommendation Service"
        ],
        [
          "entrypoint::API Gateway & Security Filter",
          "business::Recipe Management & Search Service"
        ],
        [
          "entrypoint::API Gateway & Security Filter",
          "business::User and Authentication Service"
        ],
        [
          "presentation::Mobile Client Application",
          "entrypoint::API Gateway & Security Filter"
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
        "Global::business": [
          0,
          1,
          2,
          3,
          4,
          8
        ],
        "Global::data": [
          5
        ],
        "Global::entrypoint": [],
        "Global::infrastructure": [
          6
        ],
        "Global::presentation": [
          7
        ],
        "business::Community and Merchant Service": [
          0
        ],
        "business::Food Image Recognition Service": [
          8
        ],
        "business::Nutrition and Diet Management Service": [
          1
        ],
        "business::Personalized Recommendation Service": [
          3
        ],
        "business::Recipe Management & Search Service": [
          2
        ],
        "business::User and Authentication Service": [
          4
        ],
        "data::Relational/Persistent Database": [
          5
        ],
        "data::Secure Media Storage": [],
        "entrypoint::API Gateway & Security Filter": [],
        "infrastructure::Distributed Cache Manager": [
          6
        ],
        "presentation::Mobile Client Application": [
          7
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
          "business::Recipe Management & Search Service",
          "data::Secure Media Storage"
        ],
        [
          "entrypoint::API Gateway & Security Filter",
          "business::Community and Merchant Service"
        ],
        [
          "entrypoint::API Gateway & Security Filter",
          "business::Nutrition and Diet Management Service"
        ],
        [
          "entrypoint::API Gateway & Security Filter",
          "business::Personalized Recommendation Service"
        ],
        [
          "entrypoint::API Gateway & Security Filter",
          "business::Recipe Management & Search Service"
        ],
        [
          "entrypoint::API Gateway & Security Filter",
          "business::User and Authentication Service"
        ],
        [
          "presentation::Mobile Client Application",
          "entrypoint::API Gateway & Security Filter"
        ]
      ]
    },
    "alignment_source": "cache",
    "alignment_file": "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/fase5/resultados/piloto_m2t/v1/enriquecido/resultados/proyectos/JAVA/SmartRecipe/evidencias_benchmark/l1-128023ef0bf6d1fbfb5cea8dd1315f3846c172f0c6d702c099a947868c0c430e.json",
    "alignment_provenance": {
      "fingerprint": "29b9992f9585b1a996ccba1141e5272bd0ae1727953428e767f724279fb6f8a7",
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
    "alignment_data_sha256": "2a2c157aa8e883c5d8ba2a6aed38a59638af66f53f4f67daff74e5d30c43e8d8"
  },
  "l2": {
    "status": "passed",
    "model": "gpt-6.2-sol",
    "source": "cache",
    "evidence_file": "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/fase5/resultados/piloto_m2t/v1/enriquecido/resultados/proyectos/JAVA/SmartRecipe/evidencias_benchmark/l2-0856ac69b51a262e5293d752659f0f7fd24278d6dc694192af477e376ba3a51d.json",
    "metrics": {
      "l2_status": "completed",
      "l2_completeness_score": 2,
      "l2_completeness_reasoning": "Falta el servicio de datos para empresas de catering (FR-016). La comunidad y la moderación aparecen, pero el flujo de aprobación, publicación y envío a otros usuarios no está representado (FR-009 y FR-013). El servicio comunitario maneja coordenadas sin mostrar cómo llegan a la vista de mapa (FR-015). Faltan Ajax e interacción directa, la estructura de capas prescrita y las tecnologías Spring Boot, Flask, MySQL y Redis (C-004 a C-009). Tampoco se modelan el reinicio inmediato ni el despliegue en distintos sistemas operativos (NFR-009 y NFR-011). Sí se distinguen autenticación, reconocimiento, búsqueda, nutrición y recomendación.",
      "l2_faithfulness_score": 2,
      "l2_faithfulness_reasoning": "La especificación respalda la autenticación, la protección de fotos y la caché, pero no establece un gateway separado, un almacén de medios independiente ni una caché distribuida con sesiones. DR-003 exige guardar URLs de imágenes y NFR-006 exige proteger las fotos. Ninguno justifica esa topología de almacenamiento. C-004 establece Ajax e interacción directa, mientras que el diagrama fija HTTPS/REST y rotula cinco enlaces internos como RPC/HTTP. FR-005 y FR-011 respaldan el uso de datos de recetas, pero no sustentan por sí solos las llamadas directas entre los servicios dibujados para nutrición y recomendación.",
      "l2_architectural_rationality_score": 2,
      "l2_architectural_rationality_reasoning": "Los servicios de negocio acceden directamente a los almacenes y el diagrama no distingue las capas de control, servicio y acceso a datos requeridas por C-005. Recetas escribe en dos almacenes sin mostrar cómo se evita una entrada incompleta si una escritura falla (NFR-010). La moderación figura en Recetas mientras Comunidad gestiona las publicaciones, pero falta el enlace que aplica la aprobación antes de publicar (AD-005, FR-009 y FR-013). El ingreso compartido tampoco aclara cómo se aplica la restricción de acceso administrativo de NFR-007 junto con el flujo de verificación de FR-001. La separación entre preprocesamiento local e inferencia de servidor sí responde a FR-003.",
      "l2_traceability_score": 3,
      "l2_traceability_reasoning": "Las etiquetas SmartRecipe-R no aparecen en el SRS y los enlaces carecen de referencias propias. Algunas fuentes existen pero no sustentan lo vinculado. NFR-011 se asigna al gateway sin una decisión de ejecución portable, NFR-010 se asigna al gateway y a los almacenes sin un mecanismo de atomicidad, y FR-012 se cita en Comunidad aunque su responsabilidad declarada no incluye el alta administrativa. Hay trazas verificables, como FR-003 al preprocesamiento móvil y la inferencia, FR-004 a la búsqueda por relevancia y AD-004, DR-014 y FR-011 al recomendador.",
      "l2_readability_score": 3,
      "l2_readability_reasoning": "Las notas extensas y las referencias repetidas dificultan seguir los recorridos de reconocimiento, publicación y acceso a datos. Etiquetas como «rpc/http» e «internal-call» no identifican con claridad qué cruza cada enlace. Los paquetes dan estructura visual, pero sus nombres no permiten distinguir las capas exigidas por C-005 ni los límites de ejecución de Spring Boot y Flask. Los nombres de los componentes de negocio y la dirección de las flechas facilitan una primera lectura.",
      "l2_asr_coverage": 0.413,
      "l2_unsupported_inference_rate": 0.464,
      "l2_raw_json": "{\"scores\": {\"completeness\": {\"score\": 2, \"reasoning\": \"Falta el servicio de datos para empresas de catering (FR-016). La comunidad y la moderación aparecen, pero el flujo de aprobación, publicación y envío a otros usuarios no está representado (FR-009 y FR-013). El servicio comunitario maneja coordenadas sin mostrar cómo llegan a la vista de mapa (FR-015). Faltan Ajax e interacción directa, la estructura de capas prescrita y las tecnologías Spring Boot, Flask, MySQL y Redis (C-004 a C-009). Tampoco se modelan el reinicio inmediato ni el despliegue en distintos sistemas operativos (NFR-009 y NFR-011). Sí se distinguen autenticación, reconocimiento, búsqueda, nutrición y recomendación.\"}, \"faithfulness\": {\"score\": 2, \"reasoning\": \"La especificación respalda la autenticación, la protección de fotos y la caché, pero no establece un gateway separado, un almacén de medios independiente ni una caché distribuida con sesiones. DR-003 exige guardar URLs de imágenes y NFR-006 exige proteger las fotos. Ninguno justifica esa topología de almacenamiento. C-004 establece Ajax e interacción directa, mientras que el diagrama fija HTTPS/REST y rotula cinco enlaces internos como RPC/HTTP. FR-005 y FR-011 respaldan el uso de datos de recetas, pero no sustentan por sí solos las llamadas directas entre los servicios dibujados para nutrición y recomendación.\"}, \"architectural_rationality\": {\"score\": 2, \"reasoning\": \"Los servicios de negocio acceden directamente a los almacenes y el diagrama no distingue las capas de control, servicio y acceso a datos requeridas por C-005. Recetas escribe en dos almacenes sin mostrar cómo se evita una entrada incompleta si una escritura falla (NFR-010). La moderación figura en Recetas mientras Comunidad gestiona las publicaciones, pero falta el enlace que aplica la aprobación antes de publicar (AD-005, FR-009 y FR-013). El ingreso compartido tampoco aclara cómo se aplica la restricción de acceso administrativo de NFR-007 junto con el flujo de verificación de FR-001. La separación entre preprocesamiento local e inferencia de servidor sí responde a FR-003.\"}, \"traceability\": {\"score\": 3, \"reasoning\": \"Las etiquetas SmartRecipe-R no aparecen en el SRS y los enlaces carecen de referencias propias. Algunas fuentes existen pero no sustentan lo vinculado. NFR-011 se asigna al gateway sin una decisión de ejecución portable, NFR-010 se asigna al gateway y a los almacenes sin un mecanismo de atomicidad, y FR-012 se cita en Comunidad aunque su responsabilidad declarada no incluye el alta administrativa. Hay trazas verificables, como FR-003 al preprocesamiento móvil y la inferencia, FR-004 a la búsqueda por relevancia y AD-004, DR-014 y FR-011 al recomendador.\"}, \"readability\": {\"score\": 3, \"reasoning\": \"Las notas extensas y las referencias repetidas dificultan seguir los recorridos de reconocimiento, publicación y acceso a datos. Etiquetas como «rpc/http» e «internal-call» no identifican con claridad qué cruza cada enlace. Los paquetes dan estructura visual, pero sus nombres no permiten distinguir las capas exigidas por C-005 ni los límites de ejecución de Spring Boot y Flask. Los nombres de los componentes de negocio y la dirección de las flechas facilitan una primera lectura.\"}}, \"metrics\": {\"asr_coverage\": 0.413, \"unsupported_inference_rate\": 0.464}}",
      "l2_raw_response": "{\n  \"scores\": {\n    \"completeness\": {\n      \"score\": 2,\n      \"reasoning\": \"Falta el servicio de datos para empresas de catering (FR-016). La comunidad y la moderación aparecen, pero el flujo de aprobación, publicación y envío a otros usuarios no está representado (FR-009 y FR-013). El servicio comunitario maneja coordenadas sin mostrar cómo llegan a la vista de mapa (FR-015). Faltan Ajax e interacción directa, la estructura de capas prescrita y las tecnologías Spring Boot, Flask, MySQL y Redis (C-004 a C-009). Tampoco se modelan el reinicio inmediato ni el despliegue en distintos sistemas operativos (NFR-009 y NFR-011). Sí se distinguen autenticación, reconocimiento, búsqueda, nutrición y recomendación.\"\n    },\n    \"faithfulness\": {\n      \"score\": 2,\n      \"reasoning\": \"La especificación respalda la autenticación, la protección de fotos y la caché, pero no establece un gateway separado, un almacén de medios independiente ni una caché distribuida con sesiones. DR-003 exige guardar URLs de imágenes y NFR-006 exige proteger las fotos. Ninguno justifica esa topología de almacenamiento. C-004 establece Ajax e interacción directa, mientras que el diagrama fija HTTPS/REST y rotula cinco enlaces internos como RPC/HTTP. FR-005 y FR-011 respaldan el uso de datos de recetas, pero no sustentan por sí solos las llamadas directas entre los servicios dibujados para nutrición y recomendación.\"\n    },\n    \"architectural_rationality\": {\n      \"score\": 2,\n      \"reasoning\": \"Los servicios de negocio acceden directamente a los almacenes y el diagrama no distingue las capas de control, servicio y acceso a datos requeridas por C-005. Recetas escribe en dos almacenes sin mostrar cómo se evita una entrada incompleta si una escritura falla (NFR-010). La moderación figura en Recetas mientras Comunidad gestiona las publicaciones, pero falta el enlace que aplica la aprobación antes de publicar (AD-005, FR-009 y FR-013). El ingreso compartido tampoco aclara cómo se aplica la restricción de acceso administrativo de NFR-007 junto con el flujo de verificación de FR-001. La separación entre preprocesamiento local e inferencia de servidor sí responde a FR-003.\"\n    },\n    \"traceability\": {\n      \"score\": 3,\n      \"reasoning\": \"Las etiquetas SmartRecipe-R no aparecen en el SRS y los enlaces carecen de referencias propias. Algunas fuentes existen pero no sustentan lo vinculado. NFR-011 se asigna al gateway sin una decisión de ejecución portable, NFR-010 se asigna al gateway y a los almacenes sin un mecanismo de atomicidad, y FR-012 se cita en Comunidad aunque su responsabilidad declarada no incluye el alta administrativa. Hay trazas verificables, como FR-003 al preprocesamiento móvil y la inferencia, FR-004 a la búsqueda por relevancia y AD-004, DR-014 y FR-011 al recomendador.\"\n    },\n    \"readability\": {\n      \"score\": 3,\n      \"reasoning\": \"Las notas extensas y las referencias repetidas dificultan seguir los recorridos de reconocimiento, publicación y acceso a datos. Etiquetas como «rpc/http» e «internal-call» no identifican con claridad qué cruza cada enlace. Los paquetes dan estructura visual, pero sus nombres no permiten distinguir las capas exigidas por C-005 ni los límites de ejecución de Spring Boot y Flask. Los nombres de los componentes de negocio y la dirección de las flechas facilitan una primera lectura.\"\n    }\n  },\n  \"metrics\": {\n    \"asr_coverage\": 0.413,\n    \"unsupported_inference_rate\": 0.464\n  }\n}",
      "l2_normalized_json": "{\"scores\": {\"completeness\": {\"score\": 2, \"reasoning\": \"Falta el servicio de datos para empresas de catering (FR-016). La comunidad y la moderación aparecen, pero el flujo de aprobación, publicación y envío a otros usuarios no está representado (FR-009 y FR-013). El servicio comunitario maneja coordenadas sin mostrar cómo llegan a la vista de mapa (FR-015). Faltan Ajax e interacción directa, la estructura de capas prescrita y las tecnologías Spring Boot, Flask, MySQL y Redis (C-004 a C-009). Tampoco se modelan el reinicio inmediato ni el despliegue en distintos sistemas operativos (NFR-009 y NFR-011). Sí se distinguen autenticación, reconocimiento, búsqueda, nutrición y recomendación.\"}, \"faithfulness\": {\"score\": 2, \"reasoning\": \"La especificación respalda la autenticación, la protección de fotos y la caché, pero no establece un gateway separado, un almacén de medios independiente ni una caché distribuida con sesiones. DR-003 exige guardar URLs de imágenes y NFR-006 exige proteger las fotos. Ninguno justifica esa topología de almacenamiento. C-004 establece Ajax e interacción directa, mientras que el diagrama fija HTTPS/REST y rotula cinco enlaces internos como RPC/HTTP. FR-005 y FR-011 respaldan el uso de datos de recetas, pero no sustentan por sí solos las llamadas directas entre los servicios dibujados para nutrición y recomendación.\"}, \"architectural_rationality\": {\"score\": 2, \"reasoning\": \"Los servicios de negocio acceden directamente a los almacenes y el diagrama no distingue las capas de control, servicio y acceso a datos requeridas por C-005. Recetas escribe en dos almacenes sin mostrar cómo se evita una entrada incompleta si una escritura falla (NFR-010). La moderación figura en Recetas mientras Comunidad gestiona las publicaciones, pero falta el enlace que aplica la aprobación antes de publicar (AD-005, FR-009 y FR-013). El ingreso compartido tampoco aclara cómo se aplica la restricción de acceso administrativo de NFR-007 junto con el flujo de verificación de FR-001. La separación entre preprocesamiento local e inferencia de servidor sí responde a FR-003.\"}, \"traceability\": {\"score\": 3, \"reasoning\": \"Las etiquetas SmartRecipe-R no aparecen en el SRS y los enlaces carecen de referencias propias. Algunas fuentes existen pero no sustentan lo vinculado. NFR-011 se asigna al gateway sin una decisión de ejecución portable, NFR-010 se asigna al gateway y a los almacenes sin un mecanismo de atomicidad, y FR-012 se cita en Comunidad aunque su responsabilidad declarada no incluye el alta administrativa. Hay trazas verificables, como FR-003 al preprocesamiento móvil y la inferencia, FR-004 a la búsqueda por relevancia y AD-004, DR-014 y FR-011 al recomendador.\"}, \"readability\": {\"score\": 3, \"reasoning\": \"Las notas extensas y las referencias repetidas dificultan seguir los recorridos de reconocimiento, publicación y acceso a datos. Etiquetas como «rpc/http» e «internal-call» no identifican con claridad qué cruza cada enlace. Los paquetes dan estructura visual, pero sus nombres no permiten distinguir las capas exigidas por C-005 ni los límites de ejecución de Spring Boot y Flask. Los nombres de los componentes de negocio y la dirección de las flechas facilitan una primera lectura.\"}}, \"metrics\": {\"asr_coverage\": 0.413, \"unsupported_inference_rate\": 0.464}}",
      "l2_format_repaired": false,
      "l2_error": null,
      "l2_requirement_coverage": 0.8571428571428571,
      "l2_requirement_coverage_percent": 85.71428571428571,
      "l2_requirement_coverage_status": "completed",
      "l2_requirement_coverage_error": null,
      "l2_requirement_coverage_version": "reqcov-main-responsibility-v1",
      "l2_requirement_count": 21,
      "l2_covered_requirement_count": 18,
      "l2_requirement_assessments_json": "[{\"req_id\": \"SmartRecipe-R001-A\", \"main_responsibility\": \"Account registration and login, role and permission validation, and retention of profiles and login state.\", \"covered\": 1, \"evidence\": [\"Manages user registration, credential verification, captcha/verification codes, profile/role management, and batch account administration.\", \"validates authentication tokens and RBAC permissions\", \"CMPAUTHSERVICE --> CMPPRIMARYDATABASE : database-access\", \"Caches session states, frequent queries, and recipe data to enhance backend performance.\"], \"reason\": \"The authentication service handles registration, credentials, and profiles, while the gateway validates permissions and the data layer supports account and session storage.\"}, {\"req_id\": \"SmartRecipe-R001-B\", \"main_responsibility\": \"Batch account administration restricted to authorized administrators.\", \"covered\": 1, \"evidence\": [\"profile/role management, and batch account administration\", \"validates authentication tokens and RBAC permissions, enforces access control\", \"CMPAPIGATEWAY --> CMPAUTHSERVICE : rpc/http\"], \"reason\": \"The authentication service owns batch administration and is reached through a gateway that enforces role-based access.\"}, {\"req_id\": \"SmartRecipe-R002\", \"main_responsibility\": \"Recognize food from uploaded photos, use recognition results to retrieve recipe information, and return feedback for non-food images.\", \"covered\": 1, \"evidence\": [\"handles local image preprocessing/validation, user workflows for uploading food photos\", \"Runs AI model inference on submitted food photos, classifies dish categories, detects non-food images, and returns recognition results with feedback.\", \"CMPRECIPESERVICE --> CMPAIRECOGNITIONSERVICE : internal-call\", \"CMPRECIPESERVICE --> CMPPRIMARYDATABASE : database-access\"], \"reason\": \"The client prepares and submits photos, and the recipe service connects model inference and its feedback with access to recipe data.\"}, {\"req_id\": \"SmartRecipe-R003\", \"main_responsibility\": \"Search recipes by keyword and rank matches by relevance.\", \"covered\": 1, \"evidence\": [\"performs keyword-based search with relevance ranking\"], \"reason\": \"The recipe service explicitly owns keyword matching and relevance ranking.\"}, {\"req_id\": \"SmartRecipe-R004-A\", \"main_responsibility\": \"Analyze recognized recipes for nutritional content and calories using stored nutrition data.\", \"covered\": 1, \"evidence\": [\"Computes nutritional content\", \"CMPRECIPESERVICE --> CMPNUTRITIONDIETSERVICE : internal-call\", \"CMPNUTRITIONDIETSERVICE --> CMPPRIMARYDATABASE : database-access\", \"Persists transactional data including accounts, recipes, reviews, nutrition rules\"], \"reason\": \"The nutrition service computes nutritional content and has links to recipe processing and persistent nutrition data.\"}, {\"req_id\": \"SmartRecipe-R004-B\", \"main_responsibility\": \"Store and apply ingredient compatibility rules to warn about restricted food combinations.\", \"covered\": 1, \"evidence\": [\"checks ingredient compatibility rules\", \"CMPNUTRITIONDIETSERVICE --> CMPPRIMARYDATABASE : database-access\", \"Persists transactional data including accounts, recipes, reviews, nutrition rules\"], \"reason\": \"The nutrition service checks compatibility rules and has access to persistent nutrition rules, supporting recipe warnings.\"}, {\"req_id\": \"SmartRecipe-R004-C\", \"main_responsibility\": \"Use recipe, nutrition, and personal health data to provide personalized nutrition advice and diet plans.\", \"covered\": 1, \"evidence\": [\"Computes nutritional content, checks ingredient compatibility rules, manages user health profiles, creates diet plans\", \"CMPRECIPESERVICE --> CMPNUTRITIONDIETSERVICE : internal-call\", \"CMPNUTRITIONDIETSERVICE --> CMPPRIMARYDATABASE : database-access\", \"nutrition rules, health profiles, check-ins, and geo-data\"], \"reason\": \"Nutrition analysis, health profiles, and diet planning are assigned to one service that integrates with recipe processing and accesses persistent health data.\"}, {\"req_id\": \"SmartRecipe-R004-D\", \"main_responsibility\": \"Record diet-plan check-ins and evaluate diet progress from those records.\", \"covered\": 1, \"evidence\": [\"creates diet plans, and analyzes check-in evaluations\", \"nutrition rules, health profiles, check-ins, and geo-data across restarts\", \"CMPNUTRITIONDIETSERVICE --> CMPPRIMARYDATABASE : database-access\"], \"reason\": \"Persistent check-ins and a nutrition service responsible for their evaluation represent the diet follow-up workflow.\"}, {\"req_id\": \"SmartRecipe-R005\", \"main_responsibility\": \"Manage recipe sharing from user submission and administrator review through community publication.\", \"covered\": 1, \"evidence\": [\"handles atomic recipe submission and moderation workflows\", \"Manages community posts, likes, comments, user follows\", \"Stores food photos, recipe media, and uploaded datasets securely with access control policies.\", \"Persists transactional data including accounts, recipes, reviews\"], \"reason\": \"The recipe service owns submission and moderation, the community service manages posts, and the storage components retain recipe media and reviews.\"}, {\"req_id\": \"SmartRecipe-R006\", \"main_responsibility\": \"Support browsing shared recipes and recording likes and comments.\", \"covered\": 1, \"evidence\": [\"Manages community posts, likes, comments, user follows\", \"user workflows for uploading food photos, browsing, and interaction\", \"CMPCOMMUNITYMERCHANTSERVICE --> CMPPRIMARYDATABASE : database-access\"], \"reason\": \"The mobile client handles browsing and interaction, and the community service manages likes and comments with access to persistent storage.\"}, {\"req_id\": \"SmartRecipe-R007\", \"main_responsibility\": \"Generate and retain personalized recipe or user recommendations based on user activity and follows.\", \"covered\": 1, \"evidence\": [\"Analyzes user query, search, recipe analysis, and social history to generate and maintain personalized recipe and user recommendations.\", \"Manages community posts, likes, comments, user follows\", \"CMPRECOMMENDATIONSERVICE --> CMPPRIMARYDATABASE : database-access\"], \"reason\": \"The recommendation service explicitly uses activity history to generate and maintain both types of recommendations and has access to persistent storage.\"}, {\"req_id\": \"SmartRecipe-R008\", \"main_responsibility\": \"Provide authenticated administrative functions for recipe maintenance, dataset uploads, and feedback handling.\", \"covered\": 1, \"evidence\": [\"Manages recipe data\", \"CMPRECIPESERVICE --> CMPPRIMARYDATABASE : database-access\", \"Stores food photos, recipe media, and uploaded datasets securely with access control policies.\", \"merchant directory with geolocation coordinates, and feedback handling\", \"validates authentication tokens and RBAC permissions, enforces access control\"], \"reason\": \"Recipe maintenance, uploaded dataset storage, and feedback handling have identified components, with role-based authorization at the gateway.\"}, {\"req_id\": \"SmartRecipe-R009\", \"main_responsibility\": \"Retain merchant locations and display them on a map within community or merchant content.\", \"covered\": 0, \"evidence\": [\"merchant directory with geolocation coordinates\", \"health profiles, check-ins, and geo-data across restarts\"], \"reason\": \"The view represents merchant coordinates and their persistence. The map display responsibility is missing.\"}, {\"req_id\": \"SmartRecipe-R011\", \"main_responsibility\": \"Provide an Android and iOS client that communicates with backend services.\", \"covered\": 1, \"evidence\": [\"Provides Android/iOS user interface\", \"CMPMOBILEAPP --> CMPAPIGATEWAY : https/rest\"], \"reason\": \"The mobile client explicitly supports both platforms and connects to the backend gateway over HTTPS.\"}, {\"req_id\": \"SmartRecipe-R012-A\", \"main_responsibility\": \"Support a clear, smooth mobile workflow from photo upload to recipe information.\", \"covered\": 1, \"evidence\": [\"handles local image preprocessing/validation, user workflows for uploading food photos, browsing, and interaction\", \"detects non-food images, and returns recognition results with feedback\", \"CMPRECIPESERVICE --> CMPAIRECOGNITIONSERVICE : internal-call\"], \"reason\": \"The client explicitly owns the upload workflow and validates photos locally, while recipe processing invokes recognition that returns feedback.\"}, {\"req_id\": \"SmartRecipe-R012-B\", \"main_responsibility\": \"Enable prompt restart after non-hardware faults while preserving persistent data.\", \"covered\": 0, \"evidence\": [\"Persists transactional data including accounts, recipes, reviews, nutrition rules, health profiles, check-ins, and geo-data across restarts.\"], \"reason\": \"The database addresses data preservation across restart. The view assigns no mechanism or responsibility for promptly restarting services after a fault.\"}, {\"req_id\": \"SmartRecipe-R013-A\", \"main_responsibility\": \"Protect personal information and uploaded photos from unauthorized disclosure.\", \"covered\": 1, \"evidence\": [\"validates authentication tokens and RBAC permissions, enforces access control\", \"Stores food photos, recipe media, and uploaded datasets securely with access control policies.\", \"CMPMOBILEAPP --> CMPAPIGATEWAY : https/rest\"], \"reason\": \"The gateway enforces authorized access, the client uses encrypted transport to the gateway, and media storage applies access policies to photos.\"}, {\"req_id\": \"SmartRecipe-R013-B\", \"main_responsibility\": \"Reject invalid operations and writes, and preserve recipe integrity through atomic image and recipe submission.\", \"covered\": 1, \"evidence\": [\"enforces access control, and sanitizes incoming payloads\", \"handles atomic recipe submission and moderation workflows\", \"CMPRECIPESERVICE --> CMPOBJECTSTORAGE : file-storage\", \"CMPRECIPESERVICE --> CMPPRIMARYDATABASE : database-access\"], \"reason\": \"The gateway handles access and input checks, and the recipe service explicitly owns atomic submission and connects to both media and recipe storage.\"}, {\"req_id\": \"SmartRecipe-R014-A\", \"main_responsibility\": \"Cache backend data to improve processing performance.\", \"covered\": 1, \"evidence\": [\"Caches session states, frequent queries, and recipe data to enhance backend performance.\", \"CMPAUTHSERVICE --> CMPCACHEMANAGER : cache-access\", \"CMPRECIPESERVICE --> CMPCACHEMANAGER : cache-access\"], \"reason\": \"The cache manager identifies the cached data and is connected to the backend services that use it.\"}, {\"req_id\": \"SmartRecipe-R014-B\", \"main_responsibility\": \"Support backend deployment on mainstream operating systems.\", \"covered\": 0, \"evidence\": [], \"reason\": \"The view provides no backend runtime or deployment arrangement that represents operating-system portability.\"}, {\"req_id\": \"SmartRecipe-R014-C\", \"main_responsibility\": \"Support changes and extensions to data representations, backend interfaces, and frontend layout.\", \"covered\": 1, \"evidence\": [\"package \\\"business\\\" as CAPA_1 {\", \"package \\\"data\\\" as CAPA_2 {\", \"package \\\"presentation\\\" as CAPA_5 {\", \"CMPMOBILEAPP --> CMPAPIGATEWAY : https/rest\", \"CMPAPIGATEWAY --> CMPRECIPESERVICE : rpc/http\", \"CMPRECIPESERVICE --> CMPPRIMARYDATABASE : database-access\"], \"reason\": \"Separate presentation, business, and data layers provide boundaries for change, and the gateway exposes backend services through explicit interfaces.\"}]",
      "l2_requirement_coverage_raw_response": "{\n  \"requirement_assessments\": [\n    {\n      \"req_id\": \"SmartRecipe-R001-A\",\n      \"main_responsibility\": \"Account registration and login, role and permission validation, and retention of profiles and login state.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Manages user registration, credential verification, captcha/verification codes, profile/role management, and batch account administration.\",\n        \"validates authentication tokens and RBAC permissions\",\n        \"CMPAUTHSERVICE --> CMPPRIMARYDATABASE : database-access\",\n        \"Caches session states, frequent queries, and recipe data to enhance backend performance.\"\n      ],\n      \"reason\": \"The authentication service handles registration, credentials, and profiles, while the gateway validates permissions and the data layer supports account and session storage.\"\n    },\n    {\n      \"req_id\": \"SmartRecipe-R001-B\",\n      \"main_responsibility\": \"Batch account administration restricted to authorized administrators.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"profile/role management, and batch account administration\",\n        \"validates authentication tokens and RBAC permissions, enforces access control\",\n        \"CMPAPIGATEWAY --> CMPAUTHSERVICE : rpc/http\"\n      ],\n      \"reason\": \"The authentication service owns batch administration and is reached through a gateway that enforces role-based access.\"\n    },\n    {\n      \"req_id\": \"SmartRecipe-R002\",\n      \"main_responsibility\": \"Recognize food from uploaded photos, use recognition results to retrieve recipe information, and return feedback for non-food images.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"handles local image preprocessing/validation, user workflows for uploading food photos\",\n        \"Runs AI model inference on submitted food photos, classifies dish categories, detects non-food images, and returns recognition results with feedback.\",\n        \"CMPRECIPESERVICE --> CMPAIRECOGNITIONSERVICE : internal-call\",\n        \"CMPRECIPESERVICE --> CMPPRIMARYDATABASE : database-access\"\n      ],\n      \"reason\": \"The client prepares and submits photos, and the recipe service connects model inference and its feedback with access to recipe data.\"\n    },\n    {\n      \"req_id\": \"SmartRecipe-R003\",\n      \"main_responsibility\": \"Search recipes by keyword and rank matches by relevance.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"performs keyword-based search with relevance ranking\"\n      ],\n      \"reason\": \"The recipe service explicitly owns keyword matching and relevance ranking.\"\n    },\n    {\n      \"req_id\": \"SmartRecipe-R004-A\",\n      \"main_responsibility\": \"Analyze recognized recipes for nutritional content and calories using stored nutrition data.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Computes nutritional content\",\n        \"CMPRECIPESERVICE --> CMPNUTRITIONDIETSERVICE : internal-call\",\n        \"CMPNUTRITIONDIETSERVICE --> CMPPRIMARYDATABASE : database-access\",\n        \"Persists transactional data including accounts, recipes, reviews, nutrition rules\"\n      ],\n      \"reason\": \"The nutrition service computes nutritional content and has links to recipe processing and persistent nutrition data.\"\n    },\n    {\n      \"req_id\": \"SmartRecipe-R004-B\",\n      \"main_responsibility\": \"Store and apply ingredient compatibility rules to warn about restricted food combinations.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"checks ingredient compatibility rules\",\n        \"CMPNUTRITIONDIETSERVICE --> CMPPRIMARYDATABASE : database-access\",\n        \"Persists transactional data including accounts, recipes, reviews, nutrition rules\"\n      ],\n      \"reason\": \"The nutrition service checks compatibility rules and has access to persistent nutrition rules, supporting recipe warnings.\"\n    },\n    {\n      \"req_id\": \"SmartRecipe-R004-C\",\n      \"main_responsibility\": \"Use recipe, nutrition, and personal health data to provide personalized nutrition advice and diet plans.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Computes nutritional content, checks ingredient compatibility rules, manages user health profiles, creates diet plans\",\n        \"CMPRECIPESERVICE --> CMPNUTRITIONDIETSERVICE : internal-call\",\n        \"CMPNUTRITIONDIETSERVICE --> CMPPRIMARYDATABASE : database-access\",\n        \"nutrition rules, health profiles, check-ins, and geo-data\"\n      ],\n      \"reason\": \"Nutrition analysis, health profiles, and diet planning are assigned to one service that integrates with recipe processing and accesses persistent health data.\"\n    },\n    {\n      \"req_id\": \"SmartRecipe-R004-D\",\n      \"main_responsibility\": \"Record diet-plan check-ins and evaluate diet progress from those records.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"creates diet plans, and analyzes check-in evaluations\",\n        \"nutrition rules, health profiles, check-ins, and geo-data across restarts\",\n        \"CMPNUTRITIONDIETSERVICE --> CMPPRIMARYDATABASE : database-access\"\n      ],\n      \"reason\": \"Persistent check-ins and a nutrition service responsible for their evaluation represent the diet follow-up workflow.\"\n    },\n    {\n      \"req_id\": \"SmartRecipe-R005\",\n      \"main_responsibility\": \"Manage recipe sharing from user submission and administrator review through community publication.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"handles atomic recipe submission and moderation workflows\",\n        \"Manages community posts, likes, comments, user follows\",\n        \"Stores food photos, recipe media, and uploaded datasets securely with access control policies.\",\n        \"Persists transactional data including accounts, recipes, reviews\"\n      ],\n      \"reason\": \"The recipe service owns submission and moderation, the community service manages posts, and the storage components retain recipe media and reviews.\"\n    },\n    {\n      \"req_id\": \"SmartRecipe-R006\",\n      \"main_responsibility\": \"Support browsing shared recipes and recording likes and comments.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Manages community posts, likes, comments, user follows\",\n        \"user workflows for uploading food photos, browsing, and interaction\",\n        \"CMPCOMMUNITYMERCHANTSERVICE --> CMPPRIMARYDATABASE : database-access\"\n      ],\n      \"reason\": \"The mobile client handles browsing and interaction, and the community service manages likes and comments with access to persistent storage.\"\n    },\n    {\n      \"req_id\": \"SmartRecipe-R007\",\n      \"main_responsibility\": \"Generate and retain personalized recipe or user recommendations based on user activity and follows.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Analyzes user query, search, recipe analysis, and social history to generate and maintain personalized recipe and user recommendations.\",\n        \"Manages community posts, likes, comments, user follows\",\n        \"CMPRECOMMENDATIONSERVICE --> CMPPRIMARYDATABASE : database-access\"\n      ],\n      \"reason\": \"The recommendation service explicitly uses activity history to generate and maintain both types of recommendations and has access to persistent storage.\"\n    },\n    {\n      \"req_id\": \"SmartRecipe-R008\",\n      \"main_responsibility\": \"Provide authenticated administrative functions for recipe maintenance, dataset uploads, and feedback handling.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Manages recipe data\",\n        \"CMPRECIPESERVICE --> CMPPRIMARYDATABASE : database-access\",\n        \"Stores food photos, recipe media, and uploaded datasets securely with access control policies.\",\n        \"merchant directory with geolocation coordinates, and feedback handling\",\n        \"validates authentication tokens and RBAC permissions, enforces access control\"\n      ],\n      \"reason\": \"Recipe maintenance, uploaded dataset storage, and feedback handling have identified components, with role-based authorization at the gateway.\"\n    },\n    {\n      \"req_id\": \"SmartRecipe-R009\",\n      \"main_responsibility\": \"Retain merchant locations and display them on a map within community or merchant content.\",\n      \"covered\": 0,\n      \"evidence\": [\n        \"merchant directory with geolocation coordinates\",\n        \"health profiles, check-ins, and geo-data across restarts\"\n      ],\n      \"reason\": \"The view represents merchant coordinates and their persistence. The map display responsibility is missing.\"\n    },\n    {\n      \"req_id\": \"SmartRecipe-R011\",\n      \"main_responsibility\": \"Provide an Android and iOS client that communicates with backend services.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Provides Android/iOS user interface\",\n        \"CMPMOBILEAPP --> CMPAPIGATEWAY : https/rest\"\n      ],\n      \"reason\": \"The mobile client explicitly supports both platforms and connects to the backend gateway over HTTPS.\"\n    },\n    {\n      \"req_id\": \"SmartRecipe-R012-A\",\n      \"main_responsibility\": \"Support a clear, smooth mobile workflow from photo upload to recipe information.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"handles local image preprocessing/validation, user workflows for uploading food photos, browsing, and interaction\",\n        \"detects non-food images, and returns recognition results with feedback\",\n        \"CMPRECIPESERVICE --> CMPAIRECOGNITIONSERVICE : internal-call\"\n      ],\n      \"reason\": \"The client explicitly owns the upload workflow and validates photos locally, while recipe processing invokes recognition that returns feedback.\"\n    },\n    {\n      \"req_id\": \"SmartRecipe-R012-B\",\n      \"main_responsibility\": \"Enable prompt restart after non-hardware faults while preserving persistent data.\",\n      \"covered\": 0,\n      \"evidence\": [\n        \"Persists transactional data including accounts, recipes, reviews, nutrition rules, health profiles, check-ins, and geo-data across restarts.\"\n      ],\n      \"reason\": \"The database addresses data preservation across restart. The view assigns no mechanism or responsibility for promptly restarting services after a fault.\"\n    },\n    {\n      \"req_id\": \"SmartRecipe-R013-A\",\n      \"main_responsibility\": \"Protect personal information and uploaded photos from unauthorized disclosure.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"validates authentication tokens and RBAC permissions, enforces access control\",\n        \"Stores food photos, recipe media, and uploaded datasets securely with access control policies.\",\n        \"CMPMOBILEAPP --> CMPAPIGATEWAY : https/rest\"\n      ],\n      \"reason\": \"The gateway enforces authorized access, the client uses encrypted transport to the gateway, and media storage applies access policies to photos.\"\n    },\n    {\n      \"req_id\": \"SmartRecipe-R013-B\",\n      \"main_responsibility\": \"Reject invalid operations and writes, and preserve recipe integrity through atomic image and recipe submission.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"enforces access control, and sanitizes incoming payloads\",\n        \"handles atomic recipe submission and moderation workflows\",\n        \"CMPRECIPESERVICE --> CMPOBJECTSTORAGE : file-storage\",\n        \"CMPRECIPESERVICE --> CMPPRIMARYDATABASE : database-access\"\n      ],\n      \"reason\": \"The gateway handles access and input checks, and the recipe service explicitly owns atomic submission and connects to both media and recipe storage.\"\n    },\n    {\n      \"req_id\": \"SmartRecipe-R014-A\",\n      \"main_responsibility\": \"Cache backend data to improve processing performance.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Caches session states, frequent queries, and recipe data to enhance backend performance.\",\n        \"CMPAUTHSERVICE --> CMPCACHEMANAGER : cache-access\",\n        \"CMPRECIPESERVICE --> CMPCACHEMANAGER : cache-access\"\n      ],\n      \"reason\": \"The cache manager identifies the cached data and is connected to the backend services that use it.\"\n    },\n    {\n      \"req_id\": \"SmartRecipe-R014-B\",\n      \"main_responsibility\": \"Support backend deployment on mainstream operating systems.\",\n      \"covered\": 0,\n      \"evidence\": [],\n      \"reason\": \"The view provides no backend runtime or deployment arrangement that represents operating-system portability.\"\n    },\n    {\n      \"req_id\": \"SmartRecipe-R014-C\",\n      \"main_responsibility\": \"Support changes and extensions to data representations, backend interfaces, and frontend layout.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"package \\\"business\\\" as CAPA_1 {\",\n        \"package \\\"data\\\" as CAPA_2 {\",\n        \"package \\\"presentation\\\" as CAPA_5 {\",\n        \"CMPMOBILEAPP --> CMPAPIGATEWAY : https/rest\",\n        \"CMPAPIGATEWAY --> CMPRECIPESERVICE : rpc/http\",\n        \"CMPRECIPESERVICE --> CMPPRIMARYDATABASE : database-access\"\n      ],\n      \"reason\": \"Separate presentation, business, and data layers provide boundaries for change, and the gateway exposes backend services through explicit interfaces.\"\n    }\n  ]\n}",
      "l2_input_signature": "2805bb3b6bb5a5bb4e7c4af93e36d6c60633060dfede81a592cae24c4a79cc2d",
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
    "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/fase5/resultados/piloto_m2t/v1/enriquecido/salidas/JAVA/SmartRecipe/3_modelo_validado.json": "80ea79e32e1cb867884057eecb6c0081f09e285ffa15cae2508381b47f009fa4",
    "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/fase5/resultados/piloto_m2t/v1/enriquecido/salidas/JAVA/SmartRecipe/4_codigo_final.puml": "924f6a5fda52ad5043e889f95806f7142e5378fa039e2d5c85e8d86e59cb2ba8",
    "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/fase5/resultados/piloto_m2t/v1/entradas/JAVA/SmartRecipe/checked_srs.md": "08865ef07fc09fdcd93691d95b0bb8c9f413377d6175b2808cf28eb59b8df9ed"
  }
}
```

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
| 1 | JAVA | SmartRecipe | F3 aceptado | 21 | 21 | 11 | 17 | 100.0 % | Conforme | Satisfactorio | 20 | 4 | 0.55 | 4.25 |
| 2 | JAVA | ModelSharePlatform | F3 aceptado | 20 | 20 | 14 | 25 | 100.0 % | Conforme | Satisfactorio | 18 | 2 | 0.78 | 12.50 |
| | | **Promedio** | | 20.5 | 20.5 | 12.5 | 21 | 100.0 % | | | 19 | 3 | 0.66 | 8.38 |

## Evaluación R2ABench

L1 jerárquico usa proporciones de 0 a 1. Las cinco dimensiones de L2 usan escala de 1 a 5. ReqCov se informa en porcentaje.

| Proyecto | L1 | Precisión | Recall | F1 | L2 | Completitud | Fidelidad al SRS | Racionalidad | Trazabilidad | Legibilidad | ReqCov % |
|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|
| JAVA/SmartRecipe | passed | 0.000 | 0.000 | 0.000 | passed | 2 | 2 | 2 | 3 | 3 | 85.7 |
| JAVA/ModelSharePlatform | passed | 0.250 | 0.500 | 0.333 | passed | 2 | 2 | 2 | 3 | 3 | 95.0 |

## Estadísticas descriptivas

| Métrica | n | Media | Mediana | Mín. | Máx. |
|---|---:|---:|---:|---:|---:|
| \|R_A\| (requisitos del modelo) | 2 | 20.5 | 20.5 | 20.0 | 21.0 |
| \|C\| (componentes generados) | 2 | 12.5 | 12.5 | 11.0 | 14.0 |
| \|K\| (conectores generados) | 2 | 21.0 | 21.0 | 17.0 | 25.0 |
| Cobertura(R_A) % | 2 | 100.0 | 100.0 | 100.0 | 100.0 |
| Nodos GT | 2 | 19.0 | 19.0 | 18.0 | 20.0 |
| Relaciones GT | 2 | 3.0 | 3.0 | 2.0 | 4.0 |
| \|C\| / Nodos GT | 2 | 0.66 | 0.66 | 0.55 | 0.78 |
| \|K\| / Relaciones GT | 2 | 8.38 | 8.38 | 4.25 | 12.50 |

## Desglose del Ground Truth (`AD/ad.puml`)

| Proyecto | `rectangle` | `component` | `database` | `package` | `node` | `interface` | **Nodos** | `-->` | `..>` | `--` | `..` | **Relaciones** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| SmartRecipe | 12 | 0 | 2 | 6 | 0 | 0 | **20** | 4 | 0 | 0 | 0 | **4** |
| ModelSharePlatform | 8 | 0 | 6 | 4 | 0 | 0 | **18** | 2 | 0 | 0 | 0 | **2** |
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
