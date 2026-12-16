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
| Python/retool | passed | passed | passed | passed | passed | passed | passed | passed | passed |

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

#### Python/retool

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
      "CMP_07": "CMP07"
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
    "input_count": 10,
    "candidate_count": 10,
    "declared_coverage": {
      "universe": "R_A = IDs del candidato (contrato actual F3)",
      "numerator": 10,
      "denominator": 10,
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
        "/tmp/tesis_m2t_va0txgax/candidate.puml"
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
      "duration_seconds": 0.9762292320001507
    },
    "render": {
      "command": [
        "/usr/bin/plantuml",
        "-charset",
        "UTF-8",
        "-tsvg",
        "/tmp/tesis_m2t_va0txgax/candidate.puml"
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
      "duration_seconds": 1.1497316889999638,
      "artifact_sha256": "e38efa9e64ccbeeff12ad52af9d0cfd94d72c0ceeacb48e2aec2be41fdf3eea1",
      "artifact": "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/fase5/resultados/contexto_jsonl_codex_e_r2a/proyectos/Python/retool/evidencias_fase5/Python_retool_2026-12-01_19-44-06_849083.svg"
    }
  },
  "l1": {
    "status": "passed",
    "metric_variant": "l1-hierarchy-offline-v1",
    "metrics": {
      "l1_metric_version": "l1-hierarchy-offline-v1",
      "l1_status": "completed",
      "l1_reference_node_count": 19,
      "l1_predicted_node_count": 7,
      "l1_reference_edge_count": 5,
      "l1_predicted_edge_count": 10,
      "l1_node_coverage": 0.684211,
      "l1_gen_precision": 1.0,
      "l1_edge_precision": 0.6,
      "l1_edge_recall": 0.4,
      "l1_edge_f1": 0.48,
      "l1_boundary_accuracy": 1.0,
      "l1_matched_group_count": 7,
      "l1_structural_similarity": 68.75,
      "l1_structural_discrepancy": 15,
      "l1_structural_denominator": 48,
      "l1_unmatched_reference_node_count": 8,
      "l1_unmatched_predicted_node_count": 0,
      "l1_matched_node_count": 7,
      "l1_layer_disagreement_count": 0,
      "l1_unmatched_reference_edge_count": 3,
      "l1_unmatched_predicted_edge_count": 4,
      "l1_comparable_reference_edge_count": 5,
      "l1_comparable_predicted_edge_count": 10,
      "l1_covered_reference_edge_count": 2,
      "l1_supported_predicted_edge_count": 6,
      "l1_excluded_internal_reference_edge_count": 0,
      "l1_excluded_internal_predicted_edge_count": 0,
      "l1_reference_grouping_node_count": 0,
      "l1_reference_container_edge_count": 0,
      "l1_reference_undirected_edge_count": 0,
      "l1_reference_duplicate_edge_count": 0,
      "l1_reference_layout_edge_count": 0,
      "l1_predicted_grouping_node_count": 5,
      "l1_predicted_container_edge_count": 0,
      "l1_predicted_undirected_edge_count": 0,
      "l1_predicted_duplicate_edge_count": 0,
      "l1_predicted_layout_edge_count": 0,
      "l1_alignment_metric_version": "l1-correspondence-v2",
      "l1_reference_graph_node_count": 19,
      "l1_reference_unanchored_edge_count": 3,
      "l1_reference_included_container_edge_count": 0,
      "l1_predicted_graph_node_count": 12,
      "l1_predicted_unanchored_edge_count": 0,
      "l1_predicted_included_container_edge_count": 0,
      "l1_god_ratio": 0.0
    },
    "edge_audit": {
      "precision": 0.6,
      "recall": 0.4,
      "f1": 0.48,
      "reference_edges": [
        [
          "Backend (Flask Microservices)::Microservices",
          "Backend (Flask Microservices)::Internal HTTP"
        ],
        [
          "Frontend (Vue.js 2.0)::Browser / Client",
          "Network & Gateway Layer::HTTP Protocol"
        ],
        [
          "Global::Backend (Flask Microservices)",
          "Global::Storage Layer (MongoDB)"
        ],
        [
          "Network & Gateway Layer::API Gateway",
          "Backend (Flask Microservices)::Microservices"
        ],
        [
          "Network & Gateway Layer::HTTP Protocol",
          "Network & Gateway Layer::API Gateway"
        ]
      ],
      "predicted_edges": [
        [
          "business::Servicio local de proyectos",
          "business::Servicio local de usuarios"
        ],
        [
          "business::Servicio local de proyectos",
          "data::Base de datos MongoDB"
        ],
        [
          "business::Servicio local de requisitos",
          "business::Servicio local de proyectos"
        ],
        [
          "business::Servicio local de requisitos",
          "data::Base de datos MongoDB"
        ],
        [
          "business::Servicio local de requisitos",
          "processing::Servicio de algoritmos"
        ],
        [
          "business::Servicio local de usuarios",
          "data::Base de datos MongoDB"
        ],
        [
          "gateway::Pasarela web",
          "business::Servicio local de proyectos"
        ],
        [
          "gateway::Pasarela web",
          "business::Servicio local de requisitos"
        ],
        [
          "gateway::Pasarela web",
          "business::Servicio local de usuarios"
        ],
        [
          "presentation::Interfaz web",
          "gateway::Pasarela web"
        ]
      ],
      "covered_reference_edges": [
        [
          "Global::Backend (Flask Microservices)",
          "Global::Storage Layer (MongoDB)"
        ],
        [
          "Network & Gateway Layer::API Gateway",
          "Backend (Flask Microservices)::Microservices"
        ]
      ],
      "supported_predicted_edges": [
        [
          "business::Servicio local de proyectos",
          "data::Base de datos MongoDB"
        ],
        [
          "business::Servicio local de requisitos",
          "data::Base de datos MongoDB"
        ],
        [
          "business::Servicio local de usuarios",
          "data::Base de datos MongoDB"
        ],
        [
          "gateway::Pasarela web",
          "business::Servicio local de proyectos"
        ],
        [
          "gateway::Pasarela web",
          "business::Servicio local de requisitos"
        ],
        [
          "gateway::Pasarela web",
          "business::Servicio local de usuarios"
        ]
      ],
      "unmatched_reference_edges": [
        [
          "Backend (Flask Microservices)::Microservices",
          "Backend (Flask Microservices)::Internal HTTP"
        ],
        [
          "Frontend (Vue.js 2.0)::Browser / Client",
          "Network & Gateway Layer::HTTP Protocol"
        ],
        [
          "Network & Gateway Layer::HTTP Protocol",
          "Network & Gateway Layer::API Gateway"
        ]
      ],
      "unmatched_predicted_edges": [
        [
          "business::Servicio local de proyectos",
          "business::Servicio local de usuarios"
        ],
        [
          "business::Servicio local de requisitos",
          "business::Servicio local de proyectos"
        ],
        [
          "business::Servicio local de requisitos",
          "processing::Servicio de algoritmos"
        ],
        [
          "presentation::Interfaz web",
          "gateway::Pasarela web"
        ]
      ],
      "internal_reference_edges": [],
      "internal_predicted_edges": [],
      "reference_witnesses": [
        {
          "edge_index": 2,
          "counterpart_index": 1,
          "source_group": 0,
          "target_group": 3
        },
        {
          "edge_index": 3,
          "counterpart_index": 6,
          "source_group": 4,
          "target_group": 0
        }
      ],
      "predicted_witnesses": [
        {
          "edge_index": 1,
          "counterpart_index": 2,
          "source_group": 0,
          "target_group": 3
        },
        {
          "edge_index": 3,
          "counterpart_index": 2,
          "source_group": 1,
          "target_group": 3
        },
        {
          "edge_index": 5,
          "counterpart_index": 2,
          "source_group": 2,
          "target_group": 3
        },
        {
          "edge_index": 6,
          "counterpart_index": 3,
          "source_group": 4,
          "target_group": 0
        },
        {
          "edge_index": 7,
          "counterpart_index": 3,
          "source_group": 4,
          "target_group": 1
        },
        {
          "edge_index": 8,
          "counterpart_index": 3,
          "source_group": 4,
          "target_group": 2
        }
      ],
      "reference_endpoint_anchors": {
        "Backend (Flask Microservices)::Internal HTTP": [],
        "Backend (Flask Microservices)::Microservices": [
          0,
          1,
          2,
          6
        ],
        "Backend (Flask Microservices)::Microservices::Algorithm Service": [
          6
        ],
        "Backend (Flask Microservices)::Microservices::Project Management Service": [
          0
        ],
        "Backend (Flask Microservices)::Microservices::Requirement Management Service": [
          1
        ],
        "Backend (Flask Microservices)::Microservices::User Management Service": [
          2
        ],
        "Frontend (Vue.js 2.0)::Browser / Client": [
          5
        ],
        "Global::Backend (Flask Microservices)": [
          0,
          1,
          2,
          6
        ],
        "Global::Frontend (Vue.js 2.0)": [
          5
        ],
        "Global::Network & Gateway Layer": [
          4
        ],
        "Global::Storage Layer (MongoDB)": [
          3
        ],
        "Network & Gateway Layer::API Gateway": [
          4
        ],
        "Network & Gateway Layer::API Gateway::Identity Verification": [],
        "Network & Gateway Layer::API Gateway::Request Forwarding": [
          4
        ],
        "Network & Gateway Layer::API Gateway::Return Response": [
          4
        ],
        "Network & Gateway Layer::HTTP Protocol": [],
        "Storage Layer (MongoDB)::Project Collection": [],
        "Storage Layer (MongoDB)::Requirement Collection": [],
        "Storage Layer (MongoDB)::User Collection": []
      },
      "predicted_endpoint_anchors": {
        "Global::business": [
          0,
          1,
          2
        ],
        "Global::data": [
          3
        ],
        "Global::gateway": [
          4
        ],
        "Global::presentation": [
          5
        ],
        "Global::processing": [
          6
        ],
        "business::Servicio local de proyectos": [
          0
        ],
        "business::Servicio local de requisitos": [
          1
        ],
        "business::Servicio local de usuarios": [
          2
        ],
        "data::Base de datos MongoDB": [
          3
        ],
        "gateway::Pasarela web": [
          4
        ],
        "presentation::Interfaz web": [
          5
        ],
        "processing::Servicio de algoritmos": [
          6
        ]
      },
      "reference_unanchored_edges": [
        [
          "Backend (Flask Microservices)::Microservices",
          "Backend (Flask Microservices)::Internal HTTP"
        ],
        [
          "Frontend (Vue.js 2.0)::Browser / Client",
          "Network & Gateway Layer::HTTP Protocol"
        ],
        [
          "Network & Gateway Layer::HTTP Protocol",
          "Network & Gateway Layer::API Gateway"
        ]
      ],
      "predicted_unanchored_edges": []
    },
    "alignment_source": "judge",
    "alignment_file": "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/fase5/resultados/contexto_jsonl_codex_e_r2a/proyectos/Python/retool/evidencias_benchmark/l1-3e239f6e4e284d103d583394fba6f61b4b27eac793f9f54dc6e5e4fd98813970.json",
    "alignment_provenance": {
      "fingerprint": "31b1eb04275dabea943f943c5b18daefa67b6561366193c5d471c9fb22e2f403",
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
    "alignment_data_sha256": "57d0097b4c06be69e2e03aa84c567d70735e9929c211c0a139c6f8be2f2ba157"
  },
  "l2": {
    "status": "passed",
    "model": "gpt-6.2-sol",
    "source": "judge",
    "evidence_file": "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/fase5/resultados/contexto_jsonl_codex_e_r2a/proyectos/Python/retool/evidencias_benchmark/l2-16b3c2536093cc508a09310b9d0be4da3c4adb81927eac4865d5f32968ce15f5.json",
    "metrics": {
      "l2_status": "completed",
      "l2_completeness_score": 3,
      "l2_completeness_reasoning": "La interfaz web omite Vue.js (C-003) y el servicio de algoritmos no identifica NLP, reglas heurísticas, Word2vec ni PyTorch, pese a FR-035–FR-038 y la sección 3. Faltan respuestas arquitectónicas para el primer renderizado en un segundo (NFR-001), el bloqueo al superar el límite de concurrencia (C-005), la recuperación automática (NFR-005), la escritura de cargas en disco en menos de un segundo (NFR-006), las tres copias de respaldo fuera del sitio (NFR-009) y los registros persistentes (NFR-019 y DR-015). Se representan los servicios principales, MongoDB, la importación de Word, las líneas base inmutables y las trazas hacia adelante.",
      "l2_faithfulness_score": 3,
      "l2_faithfulness_reasoning": "FR-011, FR-022 y AD-005 respaldan las membresías y los roles por proyecto, pero no especifican las consultas directas de Proyectos a Usuarios ni de Requisitos a Proyectos. FR-002, FR-003 y NFR-010 respaldan el estado de acceso y la seguridad del inicio de sesión, pero no asignan la validación de sesiones a la pasarela. NFR-016 tampoco asigna a Proyectos los permisos de desarrolladores y comandos sensibles. FR-016 y FR-017 sitúan las líneas base en la gestión de proyectos y dejan abierta su asignación interna exclusiva a Requisitos. Los siete componentes principales tienen respaldo en la perspectiva del producto y el diagrama evita imponer protocolos concretos.",
      "l2_architectural_rationality_score": 3,
      "l2_architectural_rationality_reasoning": "La validación de sesiones se atribuye a la pasarela y a Usuarios sin aclarar qué decisión toma cada uno. El circuito de consultas entre Requisitos, Proyectos y Usuarios añade dependencias de ejecución sin mostrar cómo se comportan ante fallos o demoras. La pasarela protege la entrada web, pero el dibujo no ubica el control de concurrencia de C-005 ni la persistencia rápida de las cargas de NFR-006. El procesamiento remoto separado responde a C-007 y Requisitos conserva la responsabilidad sobre los ítems y los resultados persistidos, en consonancia con FR-028 y DR-010.",
      "l2_traceability_score": 3,
      "l2_traceability_reasoning": "Los identificadores retool-R001–retool-R010 no están definidos en el extracto y las flechas carecen de citas propias. Los bloques repetidos dificultan comprobar qué requisito respalda cada decisión. Por ejemplo, AD-003 y C-007 aparecen bajo la interfaz web aunque se refieren al despliegue del servicio de algoritmos. NFR-016 figura en cinco componentes sin justificar la responsabilidad concreta atribuida a Proyectos. Las referencias del SRS sí permiten verificar varias asignaciones, como FR-027 y FR-028 para la importación e itemización y FR-033, FR-041 y DR-014 para las trazas.",
      "l2_readability_score": 3,
      "l2_readability_reasoning": "Las notas extensas repiten listas de IDs y dificultan seguir las diez relaciones. Los nombres de paquetes en inglés se mezclan con etiquetas en español y la agrupación por capas obliga a leer las notas para reconstruir la separación de despliegue exigida por C-006 y C-007. Los nombres de los siete componentes y los rótulos de las flechas permiten seguir el flujo principal desde la interfaz hasta los servicios y MongoDB.",
      "l2_asr_coverage": 0.2,
      "l2_unsupported_inference_rate": 0.25,
      "l2_raw_json": "{\"scores\": {\"completeness\": {\"score\": 3, \"reasoning\": \"La interfaz web omite Vue.js (C-003) y el servicio de algoritmos no identifica NLP, reglas heurísticas, Word2vec ni PyTorch, pese a FR-035–FR-038 y la sección 3. Faltan respuestas arquitectónicas para el primer renderizado en un segundo (NFR-001), el bloqueo al superar el límite de concurrencia (C-005), la recuperación automática (NFR-005), la escritura de cargas en disco en menos de un segundo (NFR-006), las tres copias de respaldo fuera del sitio (NFR-009) y los registros persistentes (NFR-019 y DR-015). Se representan los servicios principales, MongoDB, la importación de Word, las líneas base inmutables y las trazas hacia adelante.\"}, \"faithfulness\": {\"score\": 3, \"reasoning\": \"FR-011, FR-022 y AD-005 respaldan las membresías y los roles por proyecto, pero no especifican las consultas directas de Proyectos a Usuarios ni de Requisitos a Proyectos. FR-002, FR-003 y NFR-010 respaldan el estado de acceso y la seguridad del inicio de sesión, pero no asignan la validación de sesiones a la pasarela. NFR-016 tampoco asigna a Proyectos los permisos de desarrolladores y comandos sensibles. FR-016 y FR-017 sitúan las líneas base en la gestión de proyectos y dejan abierta su asignación interna exclusiva a Requisitos. Los siete componentes principales tienen respaldo en la perspectiva del producto y el diagrama evita imponer protocolos concretos.\"}, \"architectural_rationality\": {\"score\": 3, \"reasoning\": \"La validación de sesiones se atribuye a la pasarela y a Usuarios sin aclarar qué decisión toma cada uno. El circuito de consultas entre Requisitos, Proyectos y Usuarios añade dependencias de ejecución sin mostrar cómo se comportan ante fallos o demoras. La pasarela protege la entrada web, pero el dibujo no ubica el control de concurrencia de C-005 ni la persistencia rápida de las cargas de NFR-006. El procesamiento remoto separado responde a C-007 y Requisitos conserva la responsabilidad sobre los ítems y los resultados persistidos, en consonancia con FR-028 y DR-010.\"}, \"traceability\": {\"score\": 3, \"reasoning\": \"Los identificadores retool-R001–retool-R010 no están definidos en el extracto y las flechas carecen de citas propias. Los bloques repetidos dificultan comprobar qué requisito respalda cada decisión. Por ejemplo, AD-003 y C-007 aparecen bajo la interfaz web aunque se refieren al despliegue del servicio de algoritmos. NFR-016 figura en cinco componentes sin justificar la responsabilidad concreta atribuida a Proyectos. Las referencias del SRS sí permiten verificar varias asignaciones, como FR-027 y FR-028 para la importación e itemización y FR-033, FR-041 y DR-014 para las trazas.\"}, \"readability\": {\"score\": 3, \"reasoning\": \"Las notas extensas repiten listas de IDs y dificultan seguir las diez relaciones. Los nombres de paquetes en inglés se mezclan con etiquetas en español y la agrupación por capas obliga a leer las notas para reconstruir la separación de despliegue exigida por C-006 y C-007. Los nombres de los siete componentes y los rótulos de las flechas permiten seguir el flujo principal desde la interfaz hasta los servicios y MongoDB.\"}}, \"metrics\": {\"asr_coverage\": 0.2, \"unsupported_inference_rate\": 0.25}}",
      "l2_raw_response": "{\n  \"scores\": {\n    \"completeness\": {\n      \"score\": 3,\n      \"reasoning\": \"La interfaz web omite Vue.js (C-003) y el servicio de algoritmos no identifica NLP, reglas heurísticas, Word2vec ni PyTorch, pese a FR-035–FR-038 y la sección 3. Faltan respuestas arquitectónicas para el primer renderizado en un segundo (NFR-001), el bloqueo al superar el límite de concurrencia (C-005), la recuperación automática (NFR-005), la escritura de cargas en disco en menos de un segundo (NFR-006), las tres copias de respaldo fuera del sitio (NFR-009) y los registros persistentes (NFR-019 y DR-015). Se representan los servicios principales, MongoDB, la importación de Word, las líneas base inmutables y las trazas hacia adelante.\"\n    },\n    \"faithfulness\": {\n      \"score\": 3,\n      \"reasoning\": \"FR-011, FR-022 y AD-005 respaldan las membresías y los roles por proyecto, pero no especifican las consultas directas de Proyectos a Usuarios ni de Requisitos a Proyectos. FR-002, FR-003 y NFR-010 respaldan el estado de acceso y la seguridad del inicio de sesión, pero no asignan la validación de sesiones a la pasarela. NFR-016 tampoco asigna a Proyectos los permisos de desarrolladores y comandos sensibles. FR-016 y FR-017 sitúan las líneas base en la gestión de proyectos y dejan abierta su asignación interna exclusiva a Requisitos. Los siete componentes principales tienen respaldo en la perspectiva del producto y el diagrama evita imponer protocolos concretos.\"\n    },\n    \"architectural_rationality\": {\n      \"score\": 3,\n      \"reasoning\": \"La validación de sesiones se atribuye a la pasarela y a Usuarios sin aclarar qué decisión toma cada uno. El circuito de consultas entre Requisitos, Proyectos y Usuarios añade dependencias de ejecución sin mostrar cómo se comportan ante fallos o demoras. La pasarela protege la entrada web, pero el dibujo no ubica el control de concurrencia de C-005 ni la persistencia rápida de las cargas de NFR-006. El procesamiento remoto separado responde a C-007 y Requisitos conserva la responsabilidad sobre los ítems y los resultados persistidos, en consonancia con FR-028 y DR-010.\"\n    },\n    \"traceability\": {\n      \"score\": 3,\n      \"reasoning\": \"Los identificadores retool-R001–retool-R010 no están definidos en el extracto y las flechas carecen de citas propias. Los bloques repetidos dificultan comprobar qué requisito respalda cada decisión. Por ejemplo, AD-003 y C-007 aparecen bajo la interfaz web aunque se refieren al despliegue del servicio de algoritmos. NFR-016 figura en cinco componentes sin justificar la responsabilidad concreta atribuida a Proyectos. Las referencias del SRS sí permiten verificar varias asignaciones, como FR-027 y FR-028 para la importación e itemización y FR-033, FR-041 y DR-014 para las trazas.\"\n    },\n    \"readability\": {\n      \"score\": 3,\n      \"reasoning\": \"Las notas extensas repiten listas de IDs y dificultan seguir las diez relaciones. Los nombres de paquetes en inglés se mezclan con etiquetas en español y la agrupación por capas obliga a leer las notas para reconstruir la separación de despliegue exigida por C-006 y C-007. Los nombres de los siete componentes y los rótulos de las flechas permiten seguir el flujo principal desde la interfaz hasta los servicios y MongoDB.\"\n    }\n  },\n  \"metrics\": {\n    \"asr_coverage\": 0.2,\n    \"unsupported_inference_rate\": 0.25\n  }\n}",
      "l2_normalized_json": "{\"scores\": {\"completeness\": {\"score\": 3, \"reasoning\": \"La interfaz web omite Vue.js (C-003) y el servicio de algoritmos no identifica NLP, reglas heurísticas, Word2vec ni PyTorch, pese a FR-035–FR-038 y la sección 3. Faltan respuestas arquitectónicas para el primer renderizado en un segundo (NFR-001), el bloqueo al superar el límite de concurrencia (C-005), la recuperación automática (NFR-005), la escritura de cargas en disco en menos de un segundo (NFR-006), las tres copias de respaldo fuera del sitio (NFR-009) y los registros persistentes (NFR-019 y DR-015). Se representan los servicios principales, MongoDB, la importación de Word, las líneas base inmutables y las trazas hacia adelante.\"}, \"faithfulness\": {\"score\": 3, \"reasoning\": \"FR-011, FR-022 y AD-005 respaldan las membresías y los roles por proyecto, pero no especifican las consultas directas de Proyectos a Usuarios ni de Requisitos a Proyectos. FR-002, FR-003 y NFR-010 respaldan el estado de acceso y la seguridad del inicio de sesión, pero no asignan la validación de sesiones a la pasarela. NFR-016 tampoco asigna a Proyectos los permisos de desarrolladores y comandos sensibles. FR-016 y FR-017 sitúan las líneas base en la gestión de proyectos y dejan abierta su asignación interna exclusiva a Requisitos. Los siete componentes principales tienen respaldo en la perspectiva del producto y el diagrama evita imponer protocolos concretos.\"}, \"architectural_rationality\": {\"score\": 3, \"reasoning\": \"La validación de sesiones se atribuye a la pasarela y a Usuarios sin aclarar qué decisión toma cada uno. El circuito de consultas entre Requisitos, Proyectos y Usuarios añade dependencias de ejecución sin mostrar cómo se comportan ante fallos o demoras. La pasarela protege la entrada web, pero el dibujo no ubica el control de concurrencia de C-005 ni la persistencia rápida de las cargas de NFR-006. El procesamiento remoto separado responde a C-007 y Requisitos conserva la responsabilidad sobre los ítems y los resultados persistidos, en consonancia con FR-028 y DR-010.\"}, \"traceability\": {\"score\": 3, \"reasoning\": \"Los identificadores retool-R001–retool-R010 no están definidos en el extracto y las flechas carecen de citas propias. Los bloques repetidos dificultan comprobar qué requisito respalda cada decisión. Por ejemplo, AD-003 y C-007 aparecen bajo la interfaz web aunque se refieren al despliegue del servicio de algoritmos. NFR-016 figura en cinco componentes sin justificar la responsabilidad concreta atribuida a Proyectos. Las referencias del SRS sí permiten verificar varias asignaciones, como FR-027 y FR-028 para la importación e itemización y FR-033, FR-041 y DR-014 para las trazas.\"}, \"readability\": {\"score\": 3, \"reasoning\": \"Las notas extensas repiten listas de IDs y dificultan seguir las diez relaciones. Los nombres de paquetes en inglés se mezclan con etiquetas en español y la agrupación por capas obliga a leer las notas para reconstruir la separación de despliegue exigida por C-006 y C-007. Los nombres de los siete componentes y los rótulos de las flechas permiten seguir el flujo principal desde la interfaz hasta los servicios y MongoDB.\"}}, \"metrics\": {\"asr_coverage\": 0.2, \"unsupported_inference_rate\": 0.25}}",
      "l2_format_repaired": false,
      "l2_error": null,
      "l2_requirement_coverage": 1.0,
      "l2_requirement_coverage_percent": 100.0,
      "l2_requirement_coverage_status": "completed",
      "l2_requirement_coverage_error": null,
      "l2_requirement_coverage_version": "reqcov-main-responsibility-v1",
      "l2_requirement_count": 10,
      "l2_covered_requirement_count": 10,
      "l2_requirement_assessments_json": "[{\"req_id\": \"retool-R001\", \"main_responsibility\": \"Gestionar el ciclo de vida de las cuentas de usuario y persistir sus datos.\", \"covered\": 1, \"evidence\": [\"Gestionar el registro, el inicio y cierre de sesión, el cambio de contraseña y la consulta del perfil.\", \"CMP03 --> CMP07 : persistencia CRUD de cuentas, roles y permisos del sistema\"], \"reason\": \"El servicio de usuarios gestiona las operaciones de cuenta y utiliza MongoDB para persistir sus datos.\"}, {\"req_id\": \"retool-R002\", \"main_responsibility\": \"Administrar usuarios, restablecer contraseñas y gestionar roles y permisos del sistema.\", \"covered\": 1, \"evidence\": [\"Autorizar las operaciones administrativas de listado, alta y eliminación de usuarios, restablecimiento de contraseñas y cambio de roles y permisos del sistema.\", \"Presentar las operaciones de cuenta, administración de usuarios, proyectos y membresías.\", \"CMP03 --> CMP07 : persistencia CRUD de cuentas, roles y permisos del sistema\"], \"reason\": \"La interfaz presenta las operaciones administrativas y el servicio de usuarios las autoriza y persiste los datos correspondientes.\"}, {\"req_id\": \"retool-R003\", \"main_responsibility\": \"Gestionar proyectos y membresías con roles y permisos propios de cada proyecto.\", \"covered\": 1, \"evidence\": [\"Crear, consultar, listar, modificar y eliminar proyectos.\", \"Gestionar las relaciones de membresía y los roles y permisos de cada proyecto.\", \"CMP04 --> CMP07 : persistencia CRUD de proyectos, membresías y permisos por proyecto\"], \"reason\": \"El servicio de proyectos tiene asignada la gestión de proyectos, membresías y permisos por proyecto, con persistencia en MongoDB.\"}, {\"req_id\": \"retool-R004\", \"main_responsibility\": \"Crear y consultar líneas base versionadas que archiven y congelen los ítems vigentes de un proyecto.\", \"covered\": 1, \"evidence\": [\"Crear y mostrar líneas base versionadas por proyecto, archivando los ítems vigentes y conservando copias inmutables.\"], \"reason\": \"El servicio de requisitos tiene asignadas la creación y visualización de líneas base, así como el archivado inmutable de sus ítems.\"}, {\"req_id\": \"retool-R005\", \"main_responsibility\": \"Gestionar y consultar el árbol de requisitos y sus ítems, con protección del ítem raíz.\", \"covered\": 1, \"evidence\": [\"Crear, editar individualmente, mover, consultar y eliminar ítems del árbol de requisitos, con protección de la raíz y validación de entradas contra inyección.\", \"Mostrar líneas base, árboles y detalles de requisitos, resultados de análisis y trazas hacia adelante.\"], \"reason\": \"El servicio de requisitos gestiona los ítems y protege la raíz, mientras que la interfaz muestra el árbol y sus detalles.\"}, {\"req_id\": \"retool-R006\", \"main_responsibility\": \"Importar ítems de requisitos desde documentos Word mediante carga y descomposición, con aviso de fallos.\", \"covered\": 1, \"evidence\": [\"Enviar documentos Word para importación y mostrar fallos de carga o de descomposición en ítems.\", \"Gestionar la recepción segura de documentos Word, solicitar su descomposición en ítems, incorporar los ítems resultantes y comunicar fallos de carga o análisis.\", \"CMP05 --> CMP06 : invocación por red para descomposición de documentos y análisis de requisitos\"], \"reason\": \"La interfaz y los servicios de requisitos y algoritmos representan el flujo de carga, descomposición, incorporación de ítems y comunicación de fallos.\"}, {\"req_id\": \"retool-R007\", \"main_responsibility\": \"Estructurar requisitos, identificar requisitos comunes, detectar conflictos y analizar asociaciones, con persistencia o visualización de los resultados según corresponda.\", \"covered\": 1, \"evidence\": [\"la estructuración de requisitos, la identificación de requisitos comunes, la detección de conflictos y el análisis de asociaciones.\", \"Solicitar los análisis de requisitos, persistir los resultados estructurados y almacenar o presentar los demás resultados según corresponda.\"], \"reason\": \"El servicio de algoritmos ejecuta los cuatro análisis y el servicio de requisitos gestiona sus resultados.\"}, {\"req_id\": \"retool-R008\", \"main_responsibility\": \"Guardar y mostrar la trazabilidad hacia adelante de los requisitos a código, casos de prueba y personal.\", \"covered\": 1, \"evidence\": [\"Guardar y mostrar las trazas de código, casos de prueba y personal.\", \"CMP05 --> CMP07 : persistencia de ítems, líneas base, resultados de análisis y trazas\"], \"reason\": \"El servicio de requisitos tiene asignada la gestión de los tres tipos de trazas y su persistencia en MongoDB.\"}, {\"req_id\": \"retool-R009\", \"main_responsibility\": \"Separar el frontal web de un servidor de microservicios comunicados por red, con pasarela, servicios locales de dominio, despliegue separado del servicio de algoritmos y persistencia CRUD en MongoDB.\", \"covered\": 1, \"evidence\": [\"CMP01 --> CMP02 : solicitud web y carga de documentos\", \"Recibir las solicitudes del frontal y encaminarlas por red a los microservicios locales.\", \"component \\\"Servicio local de usuarios\\\" as CMP03\", \"component \\\"Servicio local de proyectos\\\" as CMP04\", \"component \\\"Servicio local de requisitos\\\" as CMP05\", \"CMP05 --> CMP06 : invocación por red para descomposición de documentos y análisis de requisitos\", \"Ejecutar en un despliegue separado por motivos de rendimiento\", \"component \\\"Base de datos MongoDB\\\" as CMP07\", \"Proporcionar persistencia CRUD para cuentas, roles y permisos del sistema\"], \"reason\": \"La vista distingue el frontal, la pasarela y los microservicios locales conectados por red, y asigna al servicio de algoritmos un despliegue separado y a MongoDB la persistencia CRUD.\"}, {\"req_id\": \"retool-R010\", \"main_responsibility\": \"Aplicar controles de seguridad al acceso web, los datos personales, las entradas, las comunicaciones y archivos, y las operaciones sujetas a permisos.\", \"covered\": 1, \"evidence\": [\"Controlar el acceso web mediante la validación de sesiones, proteger las interfaces expuestas y las transferencias de archivos, y detectar entradas inválidas y comportamientos maliciosos.\", \"proteger la información personal y validar las sesiones y los permisos del sistema consultados por otros componentes.\", \"Validar los permisos de proyecto para operaciones de desarrolladores y comandos sensibles\", \"validación de entradas contra inyección.\", \"mediante una interfaz de red protegida.\"], \"reason\": \"La pasarela valida sesiones y controla las entradas, mientras que los servicios tienen asignadas la protección de datos personales, la validación contra inyección y la comprobación de permisos para operaciones sensibles.\"}]",
      "l2_requirement_coverage_raw_response": "{\n  \"requirement_assessments\": [\n    {\n      \"req_id\": \"retool-R001\",\n      \"main_responsibility\": \"Gestionar el ciclo de vida de las cuentas de usuario y persistir sus datos.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Gestionar el registro, el inicio y cierre de sesión, el cambio de contraseña y la consulta del perfil.\",\n        \"CMP03 --> CMP07 : persistencia CRUD de cuentas, roles y permisos del sistema\"\n      ],\n      \"reason\": \"El servicio de usuarios gestiona las operaciones de cuenta y utiliza MongoDB para persistir sus datos.\"\n    },\n    {\n      \"req_id\": \"retool-R002\",\n      \"main_responsibility\": \"Administrar usuarios, restablecer contraseñas y gestionar roles y permisos del sistema.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Autorizar las operaciones administrativas de listado, alta y eliminación de usuarios, restablecimiento de contraseñas y cambio de roles y permisos del sistema.\",\n        \"Presentar las operaciones de cuenta, administración de usuarios, proyectos y membresías.\",\n        \"CMP03 --> CMP07 : persistencia CRUD de cuentas, roles y permisos del sistema\"\n      ],\n      \"reason\": \"La interfaz presenta las operaciones administrativas y el servicio de usuarios las autoriza y persiste los datos correspondientes.\"\n    },\n    {\n      \"req_id\": \"retool-R003\",\n      \"main_responsibility\": \"Gestionar proyectos y membresías con roles y permisos propios de cada proyecto.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Crear, consultar, listar, modificar y eliminar proyectos.\",\n        \"Gestionar las relaciones de membresía y los roles y permisos de cada proyecto.\",\n        \"CMP04 --> CMP07 : persistencia CRUD de proyectos, membresías y permisos por proyecto\"\n      ],\n      \"reason\": \"El servicio de proyectos tiene asignada la gestión de proyectos, membresías y permisos por proyecto, con persistencia en MongoDB.\"\n    },\n    {\n      \"req_id\": \"retool-R004\",\n      \"main_responsibility\": \"Crear y consultar líneas base versionadas que archiven y congelen los ítems vigentes de un proyecto.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Crear y mostrar líneas base versionadas por proyecto, archivando los ítems vigentes y conservando copias inmutables.\"\n      ],\n      \"reason\": \"El servicio de requisitos tiene asignadas la creación y visualización de líneas base, así como el archivado inmutable de sus ítems.\"\n    },\n    {\n      \"req_id\": \"retool-R005\",\n      \"main_responsibility\": \"Gestionar y consultar el árbol de requisitos y sus ítems, con protección del ítem raíz.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Crear, editar individualmente, mover, consultar y eliminar ítems del árbol de requisitos, con protección de la raíz y validación de entradas contra inyección.\",\n        \"Mostrar líneas base, árboles y detalles de requisitos, resultados de análisis y trazas hacia adelante.\"\n      ],\n      \"reason\": \"El servicio de requisitos gestiona los ítems y protege la raíz, mientras que la interfaz muestra el árbol y sus detalles.\"\n    },\n    {\n      \"req_id\": \"retool-R006\",\n      \"main_responsibility\": \"Importar ítems de requisitos desde documentos Word mediante carga y descomposición, con aviso de fallos.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Enviar documentos Word para importación y mostrar fallos de carga o de descomposición en ítems.\",\n        \"Gestionar la recepción segura de documentos Word, solicitar su descomposición en ítems, incorporar los ítems resultantes y comunicar fallos de carga o análisis.\",\n        \"CMP05 --> CMP06 : invocación por red para descomposición de documentos y análisis de requisitos\"\n      ],\n      \"reason\": \"La interfaz y los servicios de requisitos y algoritmos representan el flujo de carga, descomposición, incorporación de ítems y comunicación de fallos.\"\n    },\n    {\n      \"req_id\": \"retool-R007\",\n      \"main_responsibility\": \"Estructurar requisitos, identificar requisitos comunes, detectar conflictos y analizar asociaciones, con persistencia o visualización de los resultados según corresponda.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"la estructuración de requisitos, la identificación de requisitos comunes, la detección de conflictos y el análisis de asociaciones.\",\n        \"Solicitar los análisis de requisitos, persistir los resultados estructurados y almacenar o presentar los demás resultados según corresponda.\"\n      ],\n      \"reason\": \"El servicio de algoritmos ejecuta los cuatro análisis y el servicio de requisitos gestiona sus resultados.\"\n    },\n    {\n      \"req_id\": \"retool-R008\",\n      \"main_responsibility\": \"Guardar y mostrar la trazabilidad hacia adelante de los requisitos a código, casos de prueba y personal.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Guardar y mostrar las trazas de código, casos de prueba y personal.\",\n        \"CMP05 --> CMP07 : persistencia de ítems, líneas base, resultados de análisis y trazas\"\n      ],\n      \"reason\": \"El servicio de requisitos tiene asignada la gestión de los tres tipos de trazas y su persistencia en MongoDB.\"\n    },\n    {\n      \"req_id\": \"retool-R009\",\n      \"main_responsibility\": \"Separar el frontal web de un servidor de microservicios comunicados por red, con pasarela, servicios locales de dominio, despliegue separado del servicio de algoritmos y persistencia CRUD en MongoDB.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"CMP01 --> CMP02 : solicitud web y carga de documentos\",\n        \"Recibir las solicitudes del frontal y encaminarlas por red a los microservicios locales.\",\n        \"component \\\"Servicio local de usuarios\\\" as CMP03\",\n        \"component \\\"Servicio local de proyectos\\\" as CMP04\",\n        \"component \\\"Servicio local de requisitos\\\" as CMP05\",\n        \"CMP05 --> CMP06 : invocación por red para descomposición de documentos y análisis de requisitos\",\n        \"Ejecutar en un despliegue separado por motivos de rendimiento\",\n        \"component \\\"Base de datos MongoDB\\\" as CMP07\",\n        \"Proporcionar persistencia CRUD para cuentas, roles y permisos del sistema\"\n      ],\n      \"reason\": \"La vista distingue el frontal, la pasarela y los microservicios locales conectados por red, y asigna al servicio de algoritmos un despliegue separado y a MongoDB la persistencia CRUD.\"\n    },\n    {\n      \"req_id\": \"retool-R010\",\n      \"main_responsibility\": \"Aplicar controles de seguridad al acceso web, los datos personales, las entradas, las comunicaciones y archivos, y las operaciones sujetas a permisos.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Controlar el acceso web mediante la validación de sesiones, proteger las interfaces expuestas y las transferencias de archivos, y detectar entradas inválidas y comportamientos maliciosos.\",\n        \"proteger la información personal y validar las sesiones y los permisos del sistema consultados por otros componentes.\",\n        \"Validar los permisos de proyecto para operaciones de desarrolladores y comandos sensibles\",\n        \"validación de entradas contra inyección.\",\n        \"mediante una interfaz de red protegida.\"\n      ],\n      \"reason\": \"La pasarela valida sesiones y controla las entradas, mientras que los servicios tienen asignadas la protección de datos personales, la validación contra inyección y la comprobación de permisos para operaciones sensibles.\"\n    }\n  ]\n}",
      "l2_input_signature": "4c5c5b61745b76ca80090292f2b8b84f0c2af30105c6a3d2435cdbeb065bb1c6",
      "judge_metadata": {
        "transport": "codex-cli",
        "auth": "chatgpt",
        "model": "gpt-6.2-sol",
        "reasoning_effort": "medium"
      }
    }
  },
  "hashes": {
    "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/R2ABench/Dataset/E-R2A/Python/retool/req_final.jsonl": "d06a440e3776812c70c35e4a78ced50d2a17d9973d8fc4292db4b818599239a4",
    "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/R2ABench/Dataset/E-R2A/Python/retool/AD/ad.puml": "981e5c96d80b49f77c4ea66fcdd0a856db637d1145ca2e2b90dd533b1c390af9",
    "experimentos/contexto_jsonl_codex_v1/salidas/Python/retool/3_modelo_validado.json": "650018fbc68cd00e342cff4716a3f057b57addab5ae2b8196d48f2713cc4e1b1",
    "experimentos/contexto_jsonl_codex_v1/salidas/Python/retool/4_codigo_final.puml": "c81b66c21ba107391e227cb5c9ced2f3b048cb9a7a8e699938302288e66c9e41",
    "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/R2ABench/Dataset/E-R2A/Python/retool/checked_srs.md": "ed06a5e517ac7f5b37a5bb3fa8ccdaeb362ebc1c21573c477ec3346fce77115f"
  }
}
```


## Tabla comparativa

| # | Lenguaje | Proyecto | Estado operativo | \|R\| entrada | \|R_A\| | \|C\| | \|K\| | Cobertura(R_A) | Revisión estructural | Render SVG | Nodos GT | Relaciones GT | \|C\|/Nodos GT | \|K\|/Rel. GT |
|---:|---|---|---|---:|---:|---:|---:|---:|:---:|:---:|---:|---:|---:|---:|
| 1 | Python | retool | F3 aceptado | 10 | 10 | 7 | 10 | 100.0 % | Conforme | Satisfactorio | 19 | 5 | 0.37 | 2.00 |
| | | **Promedio** | | 10 | 10 | 7 | 10 | 100.0 % | | | 19 | 5 | 0.37 | 2.00 |

## Evaluación R2ABench

L1 jerárquico usa proporciones de 0 a 1. Las cinco dimensiones de L2 usan escala de 1 a 5. ReqCov se informa en porcentaje.

| Proyecto | L1 | Precisión | Recall | F1 | L2 | Completitud | Fidelidad al SRS | Racionalidad | Trazabilidad | Legibilidad | ReqCov % |
|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|
| Python/retool | passed | 0.600 | 0.400 | 0.480 | passed | 3 | 3 | 3 | 3 | 3 | 100.0 |

## Estadísticas descriptivas

| Métrica | n | Media | Mediana | Mín. | Máx. |
|---|---:|---:|---:|---:|---:|
| \|R_A\| (requisitos del modelo) | 1 | 10.0 | 10.0 | 10.0 | 10.0 |
| \|C\| (componentes generados) | 1 | 7.0 | 7.0 | 7.0 | 7.0 |
| \|K\| (conectores generados) | 1 | 10.0 | 10.0 | 10.0 | 10.0 |
| Cobertura(R_A) % | 1 | 100.0 | 100.0 | 100.0 | 100.0 |
| Nodos GT | 1 | 19.0 | 19.0 | 19.0 | 19.0 |
| Relaciones GT | 1 | 5.0 | 5.0 | 5.0 | 5.0 |
| \|C\| / Nodos GT | 1 | 0.37 | 0.37 | 0.37 | 0.37 |
| \|K\| / Relaciones GT | 1 | 2.00 | 2.00 | 2.00 | 2.00 |

## Desglose del Ground Truth (`AD/ad.puml`)

| Proyecto | `rectangle` | `component` | `database` | `package` | `node` | `interface` | **Nodos** | `-->` | `..>` | `--` | `..` | **Relaciones** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| retool | 14 | 0 | 3 | 0 | 0 | 2 | **19** | 5 | 0 | 0 | 0 | **5** |
| **Promedio** | 14.0 | 0.0 | 3.0 | 0.0 | 0.0 | 2.0 | 19.0 | 5.0 | 0.0 | 0.0 | 0.0 | 5.0 |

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
