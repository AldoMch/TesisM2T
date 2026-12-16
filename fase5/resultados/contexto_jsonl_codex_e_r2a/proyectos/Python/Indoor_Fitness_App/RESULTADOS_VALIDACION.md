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
| Python/Indoor_Fitness_App | passed | passed | passed | passed | passed | passed | passed | passed | passed |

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

#### Python/Indoor_Fitness_App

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
      "CMP_11": "CMP11"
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
    "input_count": 8,
    "candidate_count": 8,
    "declared_coverage": {
      "universe": "R_A = IDs del candidato (contrato actual F3)",
      "numerator": 8,
      "denominator": 8,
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
        "/tmp/tesis_m2t_tjzzrk24/candidate.puml"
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
      "duration_seconds": 1.370463901000221
    },
    "render": {
      "command": [
        "/usr/bin/plantuml",
        "-charset",
        "UTF-8",
        "-tsvg",
        "/tmp/tesis_m2t_tjzzrk24/candidate.puml"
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
      "duration_seconds": 3.3287756449999506,
      "artifact_sha256": "399a7dae4274077154fdc7f0ddaafd1fa9e74815868b0411d486e4ca4d91fe1f",
      "artifact": "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/fase5/resultados/contexto_jsonl_codex_e_r2a/proyectos/Python/Indoor_Fitness_App/evidencias_fase5/Python_Indoor_Fitness_App_2026-12-01_19-44-00_953658.svg"
    }
  },
  "l1": {
    "status": "passed",
    "metric_variant": "l1-hierarchy-offline-v1",
    "metrics": {
      "l1_metric_version": "l1-hierarchy-offline-v1",
      "l1_status": "completed",
      "l1_reference_node_count": 25,
      "l1_predicted_node_count": 11,
      "l1_reference_edge_count": 5,
      "l1_predicted_edge_count": 17,
      "l1_node_coverage": 0.16,
      "l1_gen_precision": 0.454545,
      "l1_edge_precision": 0.0,
      "l1_edge_recall": 0.0,
      "l1_edge_f1": 0.0,
      "l1_boundary_accuracy": 0.333333,
      "l1_matched_group_count": 3,
      "l1_structural_similarity": 15.0,
      "l1_structural_discrepancy": 51,
      "l1_structural_denominator": 60,
      "l1_unmatched_reference_node_count": 21,
      "l1_unmatched_predicted_node_count": 7,
      "l1_matched_node_count": 4,
      "l1_layer_disagreement_count": 2,
      "l1_unmatched_reference_edge_count": 5,
      "l1_unmatched_predicted_edge_count": 16,
      "l1_comparable_reference_edge_count": 5,
      "l1_comparable_predicted_edge_count": 16,
      "l1_covered_reference_edge_count": 0,
      "l1_supported_predicted_edge_count": 0,
      "l1_excluded_internal_reference_edge_count": 0,
      "l1_excluded_internal_predicted_edge_count": 1,
      "l1_reference_grouping_node_count": 4,
      "l1_reference_container_edge_count": 5,
      "l1_reference_undirected_edge_count": 6,
      "l1_reference_duplicate_edge_count": 0,
      "l1_reference_layout_edge_count": 0,
      "l1_predicted_grouping_node_count": 7,
      "l1_predicted_container_edge_count": 0,
      "l1_predicted_undirected_edge_count": 0,
      "l1_predicted_duplicate_edge_count": 0,
      "l1_predicted_layout_edge_count": 0,
      "l1_alignment_metric_version": "l1-correspondence-v2",
      "l1_reference_graph_node_count": 29,
      "l1_reference_unanchored_edge_count": 5,
      "l1_reference_included_container_edge_count": 5,
      "l1_predicted_graph_node_count": 18,
      "l1_predicted_unanchored_edge_count": 15,
      "l1_predicted_included_container_edge_count": 0,
      "l1_god_ratio": 0.090909
    },
    "edge_audit": {
      "precision": 0.0,
      "recall": 0.0,
      "f1": 0.0,
      "reference_edges": [
        [
          "Global::Client / Platforms",
          "Global::Native Modules"
        ],
        [
          "Global::Native Modules",
          "Global::Infrastructure & Support"
        ],
        [
          "Global::Native Modules",
          "React Native Framework::Native Module Bridge"
        ],
        [
          "Global::React Native Framework",
          "Global::Infrastructure & Support"
        ],
        [
          "React Native Framework::Native Module Bridge",
          "Global::Native Modules"
        ]
      ],
      "predicted_edges": [
        [
          "business::Evaluación de postura",
          "data::Catálogo de ejercicios estándar"
        ],
        [
          "business::Gestión de planes de ejercicio",
          "data::Catálogo de ejercicios estándar"
        ],
        [
          "business::Historial y gestión personal",
          "data::Acceso seguro a datos de usuario"
        ],
        [
          "business::Historial y gestión personal",
          "security::Identidad y autorización"
        ],
        [
          "business::Seguimiento de la sesión",
          "business::Gestión de planes de ejercicio"
        ],
        [
          "business::Seguimiento de la sesión",
          "business::Historial y gestión personal"
        ],
        [
          "business::Seguimiento de la sesión",
          "presentation::Interfaz móvil"
        ],
        [
          "business::Seguimiento de la sesión",
          "server::Generación de resultados de entrenamiento"
        ],
        [
          "device::Captura de video móvil",
          "business::Evaluación de postura"
        ],
        [
          "presentation::Interfaz móvil",
          "business::Gestión de planes de ejercicio"
        ],
        [
          "presentation::Interfaz móvil",
          "business::Historial y gestión personal"
        ],
        [
          "presentation::Interfaz móvil",
          "device::Captura de video móvil"
        ],
        [
          "presentation::Interfaz móvil",
          "integration::Transmisión a dispositivos Android"
        ],
        [
          "presentation::Interfaz móvil",
          "security::Identidad y autorización"
        ],
        [
          "presentation::Interfaz móvil",
          "server::Generación de resultados de entrenamiento"
        ],
        [
          "server::Generación de resultados de entrenamiento",
          "security::Identidad y autorización"
        ]
      ],
      "covered_reference_edges": [],
      "supported_predicted_edges": [],
      "unmatched_reference_edges": [
        [
          "Global::Client / Platforms",
          "Global::Native Modules"
        ],
        [
          "Global::Native Modules",
          "Global::Infrastructure & Support"
        ],
        [
          "Global::Native Modules",
          "React Native Framework::Native Module Bridge"
        ],
        [
          "Global::React Native Framework",
          "Global::Infrastructure & Support"
        ],
        [
          "React Native Framework::Native Module Bridge",
          "Global::Native Modules"
        ]
      ],
      "unmatched_predicted_edges": [
        [
          "business::Evaluación de postura",
          "data::Catálogo de ejercicios estándar"
        ],
        [
          "business::Gestión de planes de ejercicio",
          "data::Catálogo de ejercicios estándar"
        ],
        [
          "business::Historial y gestión personal",
          "data::Acceso seguro a datos de usuario"
        ],
        [
          "business::Historial y gestión personal",
          "security::Identidad y autorización"
        ],
        [
          "business::Seguimiento de la sesión",
          "business::Gestión de planes de ejercicio"
        ],
        [
          "business::Seguimiento de la sesión",
          "business::Historial y gestión personal"
        ],
        [
          "business::Seguimiento de la sesión",
          "presentation::Interfaz móvil"
        ],
        [
          "business::Seguimiento de la sesión",
          "server::Generación de resultados de entrenamiento"
        ],
        [
          "device::Captura de video móvil",
          "business::Evaluación de postura"
        ],
        [
          "presentation::Interfaz móvil",
          "business::Gestión de planes de ejercicio"
        ],
        [
          "presentation::Interfaz móvil",
          "business::Historial y gestión personal"
        ],
        [
          "presentation::Interfaz móvil",
          "device::Captura de video móvil"
        ],
        [
          "presentation::Interfaz móvil",
          "integration::Transmisión a dispositivos Android"
        ],
        [
          "presentation::Interfaz móvil",
          "security::Identidad y autorización"
        ],
        [
          "presentation::Interfaz móvil",
          "server::Generación de resultados de entrenamiento"
        ],
        [
          "server::Generación de resultados de entrenamiento",
          "security::Identidad y autorización"
        ]
      ],
      "internal_reference_edges": [],
      "internal_predicted_edges": [
        [
          "business::Evaluación de postura",
          "business::Seguimiento de la sesión"
        ]
      ],
      "reference_witnesses": [],
      "predicted_witnesses": [],
      "reference_endpoint_anchors": {
        "Client / Platforms::Android OS": [],
        "Client / Platforms::Desktop PC": [],
        "Client / Platforms::Mobile Device": [],
        "Client / Platforms::Smart Watch / Wearables": [],
        "Client / Platforms::Web Browser": [],
        "Client / Platforms::iOS / Apple": [],
        "Global::Client / Platforms": [],
        "Global::Infrastructure & Support": [],
        "Global::Native Modules": [
          0,
          1,
          2
        ],
        "Global::React Native Framework": [],
        "Infrastructure & Support::Data Exchange": [],
        "Infrastructure & Support::Performance Optimization": [],
        "Infrastructure & Support::Stability Construction": [],
        "Native Modules::Camera Call": [
          0
        ],
        "Native Modules::Data Processing": [
          1
        ],
        "Native Modules::GPU Computing": [],
        "Native Modules::Linear Algebra Library": [],
        "Native Modules::Model Loading / TensorFlow": [],
        "Native Modules::Permission Requests": [],
        "Native Modules::Screen Recording": [
          2
        ],
        "Native Modules::Socket Communication": [
          2
        ],
        "Native Modules::Voice Library Call": [],
        "React Native Framework::Data Caching": [],
        "React Native Framework::Data Interception": [],
        "React Native Framework::End-to-End Communication": [],
        "React Native Framework::Interface Packaging": [],
        "React Native Framework::Native Module Bridge": [],
        "React Native Framework::Redux State Management": [],
        "React Native Framework::Server Access": []
      },
      "predicted_endpoint_anchors": {
        "Global::business": [
          1
        ],
        "Global::data": [],
        "Global::device": [
          0
        ],
        "Global::integration": [
          2
        ],
        "Global::presentation": [],
        "Global::security": [],
        "Global::server": [],
        "business::Evaluación de postura": [
          1
        ],
        "business::Gestión de planes de ejercicio": [],
        "business::Historial y gestión personal": [],
        "business::Seguimiento de la sesión": [
          1
        ],
        "data::Acceso seguro a datos de usuario": [],
        "data::Catálogo de ejercicios estándar": [],
        "device::Captura de video móvil": [
          0
        ],
        "integration::Transmisión a dispositivos Android": [
          2
        ],
        "presentation::Interfaz móvil": [],
        "security::Identidad y autorización": [],
        "server::Generación de resultados de entrenamiento": []
      },
      "reference_unanchored_edges": [
        [
          "Global::Client / Platforms",
          "Global::Native Modules"
        ],
        [
          "Global::Native Modules",
          "Global::Infrastructure & Support"
        ],
        [
          "Global::Native Modules",
          "React Native Framework::Native Module Bridge"
        ],
        [
          "Global::React Native Framework",
          "Global::Infrastructure & Support"
        ],
        [
          "React Native Framework::Native Module Bridge",
          "Global::Native Modules"
        ]
      ],
      "predicted_unanchored_edges": [
        [
          "business::Evaluación de postura",
          "data::Catálogo de ejercicios estándar"
        ],
        [
          "business::Gestión de planes de ejercicio",
          "data::Catálogo de ejercicios estándar"
        ],
        [
          "business::Historial y gestión personal",
          "data::Acceso seguro a datos de usuario"
        ],
        [
          "business::Historial y gestión personal",
          "security::Identidad y autorización"
        ],
        [
          "business::Seguimiento de la sesión",
          "business::Gestión de planes de ejercicio"
        ],
        [
          "business::Seguimiento de la sesión",
          "business::Historial y gestión personal"
        ],
        [
          "business::Seguimiento de la sesión",
          "presentation::Interfaz móvil"
        ],
        [
          "business::Seguimiento de la sesión",
          "server::Generación de resultados de entrenamiento"
        ],
        [
          "presentation::Interfaz móvil",
          "business::Gestión de planes de ejercicio"
        ],
        [
          "presentation::Interfaz móvil",
          "business::Historial y gestión personal"
        ],
        [
          "presentation::Interfaz móvil",
          "device::Captura de video móvil"
        ],
        [
          "presentation::Interfaz móvil",
          "integration::Transmisión a dispositivos Android"
        ],
        [
          "presentation::Interfaz móvil",
          "security::Identidad y autorización"
        ],
        [
          "presentation::Interfaz móvil",
          "server::Generación de resultados de entrenamiento"
        ],
        [
          "server::Generación de resultados de entrenamiento",
          "security::Identidad y autorización"
        ]
      ]
    },
    "alignment_source": "judge",
    "alignment_file": "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/fase5/resultados/contexto_jsonl_codex_e_r2a/proyectos/Python/Indoor_Fitness_App/evidencias_benchmark/l1-6534b642b854f4506402434f03de5764f29e1ca4f5543da0e936bcb3be6ce268.json",
    "alignment_provenance": {
      "fingerprint": "d94ea9f1813bd97a43ecbca791b7400ffc2fad700d8277f970dc8bf80321b05e",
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
    "alignment_data_sha256": "51626f541dc1c03637019044f531513f61f0f4f73e43f50380448e10867b9165"
  },
  "l2": {
    "status": "passed",
    "model": "gpt-6.2-sol",
    "source": "judge",
    "evidence_file": "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/fase5/resultados/contexto_jsonl_codex_e_r2a/proyectos/Python/Indoor_Fitness_App/evidencias_benchmark/l2-0ce67c8957edf35386c29ea42d52e4ea49583e8242e9bc54f1eaa88d9c46c544.json",
    "metrics": {
      "l2_status": "completed",
      "l2_completeness_score": 3,
      "l2_completeness_reasoning": "CMP02 genera y ajusta planes, pero solo CMP07 aparece en el paquete server, por lo que la participación del servidor en la recomendación queda sin representar (AD-003). CMP01 no explicita el diagrama de postura ni el tiempo restante (FR-005), y CMP02 omite las indicaciones de voz que FR-008 incluye en el ajuste. CMP11 describe el descubrimiento y la conexión en la LAN, pero no muestra el dispositivo Android receptor como nodo ni distingue los límites de 100 ms para vídeo y 50 ms para comandos (NFR-010 y NFR-011). También faltan los entornos de despliegue de C-003 a C-007 y la representación del modelo de datos de DR-009. El diagrama sí cubre las principales capacidades de captura, evaluación, planificación, informes, historial e identidad.",
      "l2_faithfulness_score": 4,
      "l2_faithfulness_reasoning": "La flecha CMP07 → CMP09 afirma que el generador consulta directamente al componente de identidad para verificar permisos sobre los resultados. FR-013 exige verificar identidad y distinguir roles, y DR-006 exige proteger los materiales, pero ninguno establece esa dependencia directa. Las principales responsabilidades sí se apoyan en evidencia concreta. FR-004 y DR-001 sustentan la consulta de referencias de movimiento desde el evaluador, y AD-005 y NFR-013 sustentan el acceso SQL parametrizado sin especificar un producto de base de datos.",
      "l2_architectural_rationality_score": 3,
      "l2_architectural_rationality_reasoning": "El diagrama mezcla agrupaciones lógicas como business y data con server, dejando ambiguo dónde se ejecuta la recomendación y dónde se cruza el límite móvil-servidor exigido por AD-003. CMP11 reúne descubrimiento, comandos y vídeo sin mostrar los extremos ni los caminos separados necesarios para analizar NFR-010 y NFR-011. CMP10 declara protección contra divulgación en la capa de datos, pero no se asignan los controles de portapapeles, arrastre, captura de pantalla y memoria de NFR-012 a los puntos donde actuarían. La separación entre captura, evaluación y seguimiento sí permite seguir el flujo principal de FR-003 a FR-006.",
      "l2_traceability_score": 3,
      "l2_traceability_reasoning": "Los identificadores Indoor_Fitness_App-R001 a R008 no figuran en el extracto y se pueden auditar solo a través de las listas de fuentes adjuntas. Esas fuentes existen, pero se asignan en bloque. Por ejemplo, CMP03 cita C-001 y NFR-004, aunque su responsabilidad se limita a suministrar vídeos y referencias, sin intervenir en la tasa de captura ni en la velocidad del modelo. Las flechas carecen de trazas propias, incluida CMP07 → CMP09. Hay vínculos precisos a nivel de componente, como CMP09 con FR-013 y CMP07 con FR-009 y FR-010.",
      "l2_readability_score": 3,
      "l2_readability_reasoning": "Los nombres de los componentes y las etiquetas de las flechas permiten seguir el flujo de captura, evaluación y seguimiento. Las notas extensas y repetidas dificultan localizar qué requisito sustenta cada responsabilidad. Los paquetes security, business y server usan la misma notación para agrupaciones de distinta naturaleza, lo que vuelve ambigua la lectura del despliegue. La etiqueta entre CMP01 y CMP11 también combina comandos y vídeo, cuyos recorridos deben distinguirse para auditar sus latencias.",
      "l2_asr_coverage": 0.1739,
      "l2_unsupported_inference_rate": 0.0357,
      "l2_raw_json": "{\"scores\": {\"completeness\": {\"score\": 3, \"reasoning\": \"CMP02 genera y ajusta planes, pero solo CMP07 aparece en el paquete server, por lo que la participación del servidor en la recomendación queda sin representar (AD-003). CMP01 no explicita el diagrama de postura ni el tiempo restante (FR-005), y CMP02 omite las indicaciones de voz que FR-008 incluye en el ajuste. CMP11 describe el descubrimiento y la conexión en la LAN, pero no muestra el dispositivo Android receptor como nodo ni distingue los límites de 100 ms para vídeo y 50 ms para comandos (NFR-010 y NFR-011). También faltan los entornos de despliegue de C-003 a C-007 y la representación del modelo de datos de DR-009. El diagrama sí cubre las principales capacidades de captura, evaluación, planificación, informes, historial e identidad.\"}, \"faithfulness\": {\"score\": 4, \"reasoning\": \"La flecha CMP07 → CMP09 afirma que el generador consulta directamente al componente de identidad para verificar permisos sobre los resultados. FR-013 exige verificar identidad y distinguir roles, y DR-006 exige proteger los materiales, pero ninguno establece esa dependencia directa. Las principales responsabilidades sí se apoyan en evidencia concreta. FR-004 y DR-001 sustentan la consulta de referencias de movimiento desde el evaluador, y AD-005 y NFR-013 sustentan el acceso SQL parametrizado sin especificar un producto de base de datos.\"}, \"architectural_rationality\": {\"score\": 3, \"reasoning\": \"El diagrama mezcla agrupaciones lógicas como business y data con server, dejando ambiguo dónde se ejecuta la recomendación y dónde se cruza el límite móvil-servidor exigido por AD-003. CMP11 reúne descubrimiento, comandos y vídeo sin mostrar los extremos ni los caminos separados necesarios para analizar NFR-010 y NFR-011. CMP10 declara protección contra divulgación en la capa de datos, pero no se asignan los controles de portapapeles, arrastre, captura de pantalla y memoria de NFR-012 a los puntos donde actuarían. La separación entre captura, evaluación y seguimiento sí permite seguir el flujo principal de FR-003 a FR-006.\"}, \"traceability\": {\"score\": 3, \"reasoning\": \"Los identificadores Indoor_Fitness_App-R001 a R008 no figuran en el extracto y se pueden auditar solo a través de las listas de fuentes adjuntas. Esas fuentes existen, pero se asignan en bloque. Por ejemplo, CMP03 cita C-001 y NFR-004, aunque su responsabilidad se limita a suministrar vídeos y referencias, sin intervenir en la tasa de captura ni en la velocidad del modelo. Las flechas carecen de trazas propias, incluida CMP07 → CMP09. Hay vínculos precisos a nivel de componente, como CMP09 con FR-013 y CMP07 con FR-009 y FR-010.\"}, \"readability\": {\"score\": 3, \"reasoning\": \"Los nombres de los componentes y las etiquetas de las flechas permiten seguir el flujo de captura, evaluación y seguimiento. Las notas extensas y repetidas dificultan localizar qué requisito sustenta cada responsabilidad. Los paquetes security, business y server usan la misma notación para agrupaciones de distinta naturaleza, lo que vuelve ambigua la lectura del despliegue. La etiqueta entre CMP01 y CMP11 también combina comandos y vídeo, cuyos recorridos deben distinguirse para auditar sus latencias.\"}}, \"metrics\": {\"asr_coverage\": 0.1739, \"unsupported_inference_rate\": 0.0357}}",
      "l2_raw_response": "{\n  \"scores\": {\n    \"completeness\": {\n      \"score\": 3,\n      \"reasoning\": \"CMP02 genera y ajusta planes, pero solo CMP07 aparece en el paquete server, por lo que la participación del servidor en la recomendación queda sin representar (AD-003). CMP01 no explicita el diagrama de postura ni el tiempo restante (FR-005), y CMP02 omite las indicaciones de voz que FR-008 incluye en el ajuste. CMP11 describe el descubrimiento y la conexión en la LAN, pero no muestra el dispositivo Android receptor como nodo ni distingue los límites de 100 ms para vídeo y 50 ms para comandos (NFR-010 y NFR-011). También faltan los entornos de despliegue de C-003 a C-007 y la representación del modelo de datos de DR-009. El diagrama sí cubre las principales capacidades de captura, evaluación, planificación, informes, historial e identidad.\"\n    },\n    \"faithfulness\": {\n      \"score\": 4,\n      \"reasoning\": \"La flecha CMP07 → CMP09 afirma que el generador consulta directamente al componente de identidad para verificar permisos sobre los resultados. FR-013 exige verificar identidad y distinguir roles, y DR-006 exige proteger los materiales, pero ninguno establece esa dependencia directa. Las principales responsabilidades sí se apoyan en evidencia concreta. FR-004 y DR-001 sustentan la consulta de referencias de movimiento desde el evaluador, y AD-005 y NFR-013 sustentan el acceso SQL parametrizado sin especificar un producto de base de datos.\"\n    },\n    \"architectural_rationality\": {\n      \"score\": 3,\n      \"reasoning\": \"El diagrama mezcla agrupaciones lógicas como business y data con server, dejando ambiguo dónde se ejecuta la recomendación y dónde se cruza el límite móvil-servidor exigido por AD-003. CMP11 reúne descubrimiento, comandos y vídeo sin mostrar los extremos ni los caminos separados necesarios para analizar NFR-010 y NFR-011. CMP10 declara protección contra divulgación en la capa de datos, pero no se asignan los controles de portapapeles, arrastre, captura de pantalla y memoria de NFR-012 a los puntos donde actuarían. La separación entre captura, evaluación y seguimiento sí permite seguir el flujo principal de FR-003 a FR-006.\"\n    },\n    \"traceability\": {\n      \"score\": 3,\n      \"reasoning\": \"Los identificadores Indoor_Fitness_App-R001 a R008 no figuran en el extracto y se pueden auditar solo a través de las listas de fuentes adjuntas. Esas fuentes existen, pero se asignan en bloque. Por ejemplo, CMP03 cita C-001 y NFR-004, aunque su responsabilidad se limita a suministrar vídeos y referencias, sin intervenir en la tasa de captura ni en la velocidad del modelo. Las flechas carecen de trazas propias, incluida CMP07 → CMP09. Hay vínculos precisos a nivel de componente, como CMP09 con FR-013 y CMP07 con FR-009 y FR-010.\"\n    },\n    \"readability\": {\n      \"score\": 3,\n      \"reasoning\": \"Los nombres de los componentes y las etiquetas de las flechas permiten seguir el flujo de captura, evaluación y seguimiento. Las notas extensas y repetidas dificultan localizar qué requisito sustenta cada responsabilidad. Los paquetes security, business y server usan la misma notación para agrupaciones de distinta naturaleza, lo que vuelve ambigua la lectura del despliegue. La etiqueta entre CMP01 y CMP11 también combina comandos y vídeo, cuyos recorridos deben distinguirse para auditar sus latencias.\"\n    }\n  },\n  \"metrics\": {\n    \"asr_coverage\": 0.1739,\n    \"unsupported_inference_rate\": 0.0357\n  }\n}",
      "l2_normalized_json": "{\"scores\": {\"completeness\": {\"score\": 3, \"reasoning\": \"CMP02 genera y ajusta planes, pero solo CMP07 aparece en el paquete server, por lo que la participación del servidor en la recomendación queda sin representar (AD-003). CMP01 no explicita el diagrama de postura ni el tiempo restante (FR-005), y CMP02 omite las indicaciones de voz que FR-008 incluye en el ajuste. CMP11 describe el descubrimiento y la conexión en la LAN, pero no muestra el dispositivo Android receptor como nodo ni distingue los límites de 100 ms para vídeo y 50 ms para comandos (NFR-010 y NFR-011). También faltan los entornos de despliegue de C-003 a C-007 y la representación del modelo de datos de DR-009. El diagrama sí cubre las principales capacidades de captura, evaluación, planificación, informes, historial e identidad.\"}, \"faithfulness\": {\"score\": 4, \"reasoning\": \"La flecha CMP07 → CMP09 afirma que el generador consulta directamente al componente de identidad para verificar permisos sobre los resultados. FR-013 exige verificar identidad y distinguir roles, y DR-006 exige proteger los materiales, pero ninguno establece esa dependencia directa. Las principales responsabilidades sí se apoyan en evidencia concreta. FR-004 y DR-001 sustentan la consulta de referencias de movimiento desde el evaluador, y AD-005 y NFR-013 sustentan el acceso SQL parametrizado sin especificar un producto de base de datos.\"}, \"architectural_rationality\": {\"score\": 3, \"reasoning\": \"El diagrama mezcla agrupaciones lógicas como business y data con server, dejando ambiguo dónde se ejecuta la recomendación y dónde se cruza el límite móvil-servidor exigido por AD-003. CMP11 reúne descubrimiento, comandos y vídeo sin mostrar los extremos ni los caminos separados necesarios para analizar NFR-010 y NFR-011. CMP10 declara protección contra divulgación en la capa de datos, pero no se asignan los controles de portapapeles, arrastre, captura de pantalla y memoria de NFR-012 a los puntos donde actuarían. La separación entre captura, evaluación y seguimiento sí permite seguir el flujo principal de FR-003 a FR-006.\"}, \"traceability\": {\"score\": 3, \"reasoning\": \"Los identificadores Indoor_Fitness_App-R001 a R008 no figuran en el extracto y se pueden auditar solo a través de las listas de fuentes adjuntas. Esas fuentes existen, pero se asignan en bloque. Por ejemplo, CMP03 cita C-001 y NFR-004, aunque su responsabilidad se limita a suministrar vídeos y referencias, sin intervenir en la tasa de captura ni en la velocidad del modelo. Las flechas carecen de trazas propias, incluida CMP07 → CMP09. Hay vínculos precisos a nivel de componente, como CMP09 con FR-013 y CMP07 con FR-009 y FR-010.\"}, \"readability\": {\"score\": 3, \"reasoning\": \"Los nombres de los componentes y las etiquetas de las flechas permiten seguir el flujo de captura, evaluación y seguimiento. Las notas extensas y repetidas dificultan localizar qué requisito sustenta cada responsabilidad. Los paquetes security, business y server usan la misma notación para agrupaciones de distinta naturaleza, lo que vuelve ambigua la lectura del despliegue. La etiqueta entre CMP01 y CMP11 también combina comandos y vídeo, cuyos recorridos deben distinguirse para auditar sus latencias.\"}}, \"metrics\": {\"asr_coverage\": 0.1739, \"unsupported_inference_rate\": 0.0357}}",
      "l2_format_repaired": false,
      "l2_error": null,
      "l2_requirement_coverage": 1.0,
      "l2_requirement_coverage_percent": 100.0,
      "l2_requirement_coverage_status": "completed",
      "l2_requirement_coverage_error": null,
      "l2_requirement_coverage_version": "reqcov-main-responsibility-v1",
      "l2_requirement_count": 8,
      "l2_covered_requirement_count": 8,
      "l2_requirement_assessments_json": "[{\"req_id\": \"Indoor_Fitness_App-R001\", \"main_responsibility\": \"Mostrar la vista previa del plan de hoy y el plan completo, y componer planes personalizados con videos estándar seleccionados.\", \"covered\": 1, \"evidence\": [\"Presentar la vista previa del plan de hoy y el plan completo, permitir la selección de videos estándar\", \"componer planes personalizados a partir de videos estándar seleccionados\"], \"reason\": \"La interfaz móvil presenta los planes y permite seleccionar videos, y el componente de gestión de planes compone el plan personalizado.\"}, {\"req_id\": \"Indoor_Fitness_App-R002\", \"main_responsibility\": \"Capturar video con la cámara móvil, evaluar y mostrar la postura en tiempo real y determinar el inicio, el fin y el grado de cumplimiento de la sesión.\", \"covered\": 1, \"evidence\": [\"Capturar el video del ejercicio con la cámara del móvil y entregar los fotogramas al evaluador durante la sesión.\", \"Extraer el esqueleto corporal de los fotogramas en tiempo real, comparar el movimiento observado con la referencia estándar del ejercicio y emitir puntuaciones de postura.\", \"Determinar el inicio, el fin y el grado de cumplimiento del entrenamiento a partir de la evaluación del movimiento.\", \"CMP06 --> CMP01 : actualización de puntuación y estado en tiempo real\"], \"reason\": \"La captura alimenta al evaluador de postura y el seguimiento de la sesión envía la puntuación y el estado a la interfaz móvil en tiempo real.\"}, {\"req_id\": \"Indoor_Fitness_App-R003\", \"main_responsibility\": \"Generar un plan según los objetivos, la condición física y las restricciones del usuario, y recomendar o ajustar el ejercicio, la siguiente serie y el descanso según la evaluación y el estado de la sesión.\", \"covered\": 1, \"evidence\": [\"generar el plan inicial según los objetivos, la condición física y las restricciones del usuario.\", \"Usar las puntuaciones y el estado de la sesión en tiempo real para recomendar o ajustar el plan de ejercicio, la siguiente serie y el descanso.\", \"CMP06 --> CMP02 : evaluación y estado en tiempo real para ajustar el plan\"], \"reason\": \"Gestión de planes genera el plan inicial y recibe la evaluación y el estado de la sesión para recomendar o ajustar el entrenamiento.\"}, {\"req_id\": \"Indoor_Fitness_App-R004\", \"main_responsibility\": \"Procesar materiales de entrenamiento en el servidor para generar un póster que se pueda guardar o compartir y un informe con gráficos y explicaciones.\", \"covered\": 1, \"evidence\": [\"CMP06 --> CMP07 : entrega de materiales de entrenamiento\", \"Recopilar y procesar en el servidor los materiales de entrenamiento para generar un póster que se pueda guardar o compartir y un informe profesional con gráficos y explicaciones textuales.\", \"CMP01 --> CMP07 : obtención del póster y del informe\"], \"reason\": \"El componente servidor recibe los materiales de la sesión y genera el póster y el informe, que se obtienen desde la interfaz móvil.\"}, {\"req_id\": \"Indoor_Fitness_App-R005\", \"main_responsibility\": \"Consultar el historial, el resumen mensual y los registros de entrenamiento, y mantener la información personal y las preferencias de ejercicio.\", \"covered\": 1, \"evidence\": [\"CMP01 --> CMP08 : consulta del historial y gestión de datos personales\", \"Registrar los resultados de las sesiones, consultar los registros históricos, calcular el resumen mensual y gestionar la información personal y las preferencias de ejercicio.\"], \"reason\": \"Historial y gestión personal reúne las funciones de consulta y mantenimiento y las ofrece a través de la interfaz móvil.\"}, {\"req_id\": \"Indoor_Fitness_App-R006\", \"main_responsibility\": \"Verificar la identidad del usuario y aplicar permisos diferenciados para administradores y usuarios ordinarios en las funciones protegidas.\", \"covered\": 1, \"evidence\": [\"Verificar la identidad del usuario y decidir el acceso a cada función protegida según los permisos del rol de administrador o de usuario ordinario.\", \"CMP08 --> CMP09 : verificación de permisos para operaciones protegidas\"], \"reason\": \"Identidad y autorización verifica al usuario y decide el acceso a funciones protegidas según su rol.\"}, {\"req_id\": \"Indoor_Fitness_App-R007\", \"main_responsibility\": \"Proteger los datos de usuario frente a divulgaciones no autorizadas y prevenir la inyección SQL en el límite de acceso a datos.\", \"covered\": 1, \"evidence\": [\"Persistir y consultar datos personales, preferencias y registros de entrenamiento con acceso delimitado a los registros autorizados.\", \"Proteger los datos de usuario contra divulgación y usar consultas SQL parametrizadas en el límite de acceso a datos.\"], \"reason\": \"El componente de acceso a datos restringe el acceso a los registros autorizados y asigna el uso de consultas parametrizadas al límite de acceso a datos.\"}, {\"req_id\": \"Indoor_Fitness_App-R008\", \"main_responsibility\": \"Descubrir y conectar dispositivos Android en la misma red local y transmitir la interfaz de ejercicio en tiempo real mediante comandos y un flujo de video.\", \"covered\": 1, \"evidence\": [\"CMP01 --> CMP11 : comandos de transmisión y flujo de la interfaz de ejercicio\", \"Descubrir dispositivos Android de transmisión en la misma red local, establecer la conexión con el dispositivo seleccionado y gestionar los comandos y el flujo de la interfaz de ejercicio en tiempo real con la capacidad de respuesta requerida.\"], \"reason\": \"El componente de transmisión se encarga del descubrimiento y la conexión en la red local y gestiona los comandos y el flujo en tiempo real.\"}]",
      "l2_requirement_coverage_raw_response": "{\n  \"requirement_assessments\": [\n    {\n      \"req_id\": \"Indoor_Fitness_App-R001\",\n      \"main_responsibility\": \"Mostrar la vista previa del plan de hoy y el plan completo, y componer planes personalizados con videos estándar seleccionados.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Presentar la vista previa del plan de hoy y el plan completo, permitir la selección de videos estándar\",\n        \"componer planes personalizados a partir de videos estándar seleccionados\"\n      ],\n      \"reason\": \"La interfaz móvil presenta los planes y permite seleccionar videos, y el componente de gestión de planes compone el plan personalizado.\"\n    },\n    {\n      \"req_id\": \"Indoor_Fitness_App-R002\",\n      \"main_responsibility\": \"Capturar video con la cámara móvil, evaluar y mostrar la postura en tiempo real y determinar el inicio, el fin y el grado de cumplimiento de la sesión.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Capturar el video del ejercicio con la cámara del móvil y entregar los fotogramas al evaluador durante la sesión.\",\n        \"Extraer el esqueleto corporal de los fotogramas en tiempo real, comparar el movimiento observado con la referencia estándar del ejercicio y emitir puntuaciones de postura.\",\n        \"Determinar el inicio, el fin y el grado de cumplimiento del entrenamiento a partir de la evaluación del movimiento.\",\n        \"CMP06 --> CMP01 : actualización de puntuación y estado en tiempo real\"\n      ],\n      \"reason\": \"La captura alimenta al evaluador de postura y el seguimiento de la sesión envía la puntuación y el estado a la interfaz móvil en tiempo real.\"\n    },\n    {\n      \"req_id\": \"Indoor_Fitness_App-R003\",\n      \"main_responsibility\": \"Generar un plan según los objetivos, la condición física y las restricciones del usuario, y recomendar o ajustar el ejercicio, la siguiente serie y el descanso según la evaluación y el estado de la sesión.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"generar el plan inicial según los objetivos, la condición física y las restricciones del usuario.\",\n        \"Usar las puntuaciones y el estado de la sesión en tiempo real para recomendar o ajustar el plan de ejercicio, la siguiente serie y el descanso.\",\n        \"CMP06 --> CMP02 : evaluación y estado en tiempo real para ajustar el plan\"\n      ],\n      \"reason\": \"Gestión de planes genera el plan inicial y recibe la evaluación y el estado de la sesión para recomendar o ajustar el entrenamiento.\"\n    },\n    {\n      \"req_id\": \"Indoor_Fitness_App-R004\",\n      \"main_responsibility\": \"Procesar materiales de entrenamiento en el servidor para generar un póster que se pueda guardar o compartir y un informe con gráficos y explicaciones.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"CMP06 --> CMP07 : entrega de materiales de entrenamiento\",\n        \"Recopilar y procesar en el servidor los materiales de entrenamiento para generar un póster que se pueda guardar o compartir y un informe profesional con gráficos y explicaciones textuales.\",\n        \"CMP01 --> CMP07 : obtención del póster y del informe\"\n      ],\n      \"reason\": \"El componente servidor recibe los materiales de la sesión y genera el póster y el informe, que se obtienen desde la interfaz móvil.\"\n    },\n    {\n      \"req_id\": \"Indoor_Fitness_App-R005\",\n      \"main_responsibility\": \"Consultar el historial, el resumen mensual y los registros de entrenamiento, y mantener la información personal y las preferencias de ejercicio.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"CMP01 --> CMP08 : consulta del historial y gestión de datos personales\",\n        \"Registrar los resultados de las sesiones, consultar los registros históricos, calcular el resumen mensual y gestionar la información personal y las preferencias de ejercicio.\"\n      ],\n      \"reason\": \"Historial y gestión personal reúne las funciones de consulta y mantenimiento y las ofrece a través de la interfaz móvil.\"\n    },\n    {\n      \"req_id\": \"Indoor_Fitness_App-R006\",\n      \"main_responsibility\": \"Verificar la identidad del usuario y aplicar permisos diferenciados para administradores y usuarios ordinarios en las funciones protegidas.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Verificar la identidad del usuario y decidir el acceso a cada función protegida según los permisos del rol de administrador o de usuario ordinario.\",\n        \"CMP08 --> CMP09 : verificación de permisos para operaciones protegidas\"\n      ],\n      \"reason\": \"Identidad y autorización verifica al usuario y decide el acceso a funciones protegidas según su rol.\"\n    },\n    {\n      \"req_id\": \"Indoor_Fitness_App-R007\",\n      \"main_responsibility\": \"Proteger los datos de usuario frente a divulgaciones no autorizadas y prevenir la inyección SQL en el límite de acceso a datos.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Persistir y consultar datos personales, preferencias y registros de entrenamiento con acceso delimitado a los registros autorizados.\",\n        \"Proteger los datos de usuario contra divulgación y usar consultas SQL parametrizadas en el límite de acceso a datos.\"\n      ],\n      \"reason\": \"El componente de acceso a datos restringe el acceso a los registros autorizados y asigna el uso de consultas parametrizadas al límite de acceso a datos.\"\n    },\n    {\n      \"req_id\": \"Indoor_Fitness_App-R008\",\n      \"main_responsibility\": \"Descubrir y conectar dispositivos Android en la misma red local y transmitir la interfaz de ejercicio en tiempo real mediante comandos y un flujo de video.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"CMP01 --> CMP11 : comandos de transmisión y flujo de la interfaz de ejercicio\",\n        \"Descubrir dispositivos Android de transmisión en la misma red local, establecer la conexión con el dispositivo seleccionado y gestionar los comandos y el flujo de la interfaz de ejercicio en tiempo real con la capacidad de respuesta requerida.\"\n      ],\n      \"reason\": \"El componente de transmisión se encarga del descubrimiento y la conexión en la red local y gestiona los comandos y el flujo en tiempo real.\"\n    }\n  ]\n}",
      "l2_input_signature": "f1c5a814cc98dd94392779bd341721b921dad94e8780dfc6079633b1cac04e64",
      "judge_metadata": {
        "transport": "codex-cli",
        "auth": "chatgpt",
        "model": "gpt-6.2-sol",
        "reasoning_effort": "medium"
      }
    }
  },
  "hashes": {
    "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/R2ABench/Dataset/E-R2A/Python/Indoor_Fitness_App/req_final.jsonl": "ac99e68c8f77c134781009060e9b2a9b3c8baa173ce7cff8bce29da584589761",
    "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/R2ABench/Dataset/E-R2A/Python/Indoor_Fitness_App/AD/ad.puml": "526c2f74ce0ffa7759757f425290931450530cd1dce1e33647fd77d02371f717",
    "experimentos/contexto_jsonl_codex_v1/salidas/Python/Indoor_Fitness_App/3_modelo_validado.json": "8a4a73c672ab5a4d026be877a9037577b78f05a1eca1e6072f999fa88c829d67",
    "experimentos/contexto_jsonl_codex_v1/salidas/Python/Indoor_Fitness_App/4_codigo_final.puml": "00b2bb9e2c201bb4e258f927f5c80f009398fd8a1b8521765e227df58eba3d84",
    "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/R2ABench/Dataset/E-R2A/Python/Indoor_Fitness_App/checked_srs.md": "c4ab1bba5e0064c12c1151f3030953fb5f669e79ed37056f074690e5d48a584f"
  }
}
```


## Tabla comparativa

| # | Lenguaje | Proyecto | Estado operativo | \|R\| entrada | \|R_A\| | \|C\| | \|K\| | Cobertura(R_A) | Revisión estructural | Render SVG | Nodos GT | Relaciones GT | \|C\|/Nodos GT | \|K\|/Rel. GT |
|---:|---|---|---|---:|---:|---:|---:|---:|:---:|:---:|---:|---:|---:|---:|
| 1 | Python | Indoor_Fitness_App | F3 aceptado | 8 | 8 | 11 | 17 | 100.0 % | Conforme | Satisfactorio | 29 | 10 | 0.38 | 1.70 |
| | | **Promedio** | | 8 | 8 | 11 | 17 | 100.0 % | | | 29 | 10 | 0.38 | 1.70 |

## Evaluación R2ABench

L1 jerárquico usa proporciones de 0 a 1. Las cinco dimensiones de L2 usan escala de 1 a 5. ReqCov se informa en porcentaje.

| Proyecto | L1 | Precisión | Recall | F1 | L2 | Completitud | Fidelidad al SRS | Racionalidad | Trazabilidad | Legibilidad | ReqCov % |
|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|
| Python/Indoor_Fitness_App | passed | 0.000 | 0.000 | 0.000 | passed | 3 | 4 | 3 | 3 | 3 | 100.0 |

## Estadísticas descriptivas

| Métrica | n | Media | Mediana | Mín. | Máx. |
|---|---:|---:|---:|---:|---:|
| \|R_A\| (requisitos del modelo) | 1 | 8.0 | 8.0 | 8.0 | 8.0 |
| \|C\| (componentes generados) | 1 | 11.0 | 11.0 | 11.0 | 11.0 |
| \|K\| (conectores generados) | 1 | 17.0 | 17.0 | 17.0 | 17.0 |
| Cobertura(R_A) % | 1 | 100.0 | 100.0 | 100.0 | 100.0 |
| Nodos GT | 1 | 29.0 | 29.0 | 29.0 | 29.0 |
| Relaciones GT | 1 | 10.0 | 10.0 | 10.0 | 10.0 |
| \|C\| / Nodos GT | 1 | 0.38 | 0.38 | 0.38 | 0.38 |
| \|K\| / Relaciones GT | 1 | 1.70 | 1.70 | 1.70 | 1.70 |

## Desglose del Ground Truth (`AD/ad.puml`)

| Proyecto | `rectangle` | `component` | `database` | `package` | `node` | `interface` | **Nodos** | `-->` | `..>` | `--` | `..` | **Relaciones** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Indoor_Fitness_App | 25 | 0 | 0 | 4 | 0 | 0 | **29** | 2 | 2 | 6 | 0 | **10** |
| **Promedio** | 25.0 | 0.0 | 0.0 | 4.0 | 0.0 | 0.0 | 29.0 | 2.0 | 2.0 | 6.0 | 0.0 | 10.0 |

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
