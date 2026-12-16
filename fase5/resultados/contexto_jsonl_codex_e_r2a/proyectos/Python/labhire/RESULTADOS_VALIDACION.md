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
| Python/labhire | passed | passed | passed | passed | passed | passed | passed | passed | passed |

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

#### Python/labhire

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
      "CMP_10": "CMP10"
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
        "/tmp/tesis_m2t_b2b3jpgd/candidate.puml"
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
      "duration_seconds": 1.2801205870000558
    },
    "render": {
      "command": [
        "/usr/bin/plantuml",
        "-charset",
        "UTF-8",
        "-tsvg",
        "/tmp/tesis_m2t_b2b3jpgd/candidate.puml"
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
      "duration_seconds": 3.051235203000033,
      "artifact_sha256": "3b817212edaf88f6e1d2e5ec0ca9115deceefe989cf030e0479e56fa12b31598",
      "artifact": "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/fase5/resultados/contexto_jsonl_codex_e_r2a/proyectos/Python/labhire/evidencias_fase5/Python_labhire_2026-12-01_19-44-04_720181.svg"
    }
  },
  "l1": {
    "status": "passed",
    "metric_variant": "l1-hierarchy-offline-v1",
    "metrics": {
      "l1_metric_version": "l1-hierarchy-offline-v1",
      "l1_status": "completed",
      "l1_reference_node_count": 32,
      "l1_predicted_node_count": 10,
      "l1_reference_edge_count": 3,
      "l1_predicted_edge_count": 17,
      "l1_node_coverage": 0.5,
      "l1_gen_precision": 0.8,
      "l1_edge_precision": 0.0,
      "l1_edge_recall": 0.0,
      "l1_edge_f1": 0.0,
      "l1_boundary_accuracy": 0.875,
      "l1_matched_group_count": 8,
      "l1_structural_similarity": 45.714286,
      "l1_structural_discrepancy": 38,
      "l1_structural_denominator": 70,
      "l1_unmatched_reference_node_count": 15,
      "l1_unmatched_predicted_node_count": 2,
      "l1_matched_node_count": 8,
      "l1_layer_disagreement_count": 1,
      "l1_unmatched_reference_edge_count": 3,
      "l1_unmatched_predicted_edge_count": 17,
      "l1_comparable_reference_edge_count": 3,
      "l1_comparable_predicted_edge_count": 17,
      "l1_covered_reference_edge_count": 0,
      "l1_supported_predicted_edge_count": 0,
      "l1_excluded_internal_reference_edge_count": 0,
      "l1_excluded_internal_predicted_edge_count": 0,
      "l1_reference_grouping_node_count": 8,
      "l1_reference_container_edge_count": 3,
      "l1_reference_undirected_edge_count": 0,
      "l1_reference_duplicate_edge_count": 0,
      "l1_reference_layout_edge_count": 0,
      "l1_predicted_grouping_node_count": 2,
      "l1_predicted_container_edge_count": 0,
      "l1_predicted_undirected_edge_count": 0,
      "l1_predicted_duplicate_edge_count": 0,
      "l1_predicted_layout_edge_count": 0,
      "l1_alignment_metric_version": "l1-correspondence-v2",
      "l1_reference_graph_node_count": 40,
      "l1_reference_unanchored_edge_count": 3,
      "l1_reference_included_container_edge_count": 3,
      "l1_predicted_graph_node_count": 12,
      "l1_predicted_unanchored_edge_count": 11,
      "l1_predicted_included_container_edge_count": 0,
      "l1_god_ratio": 0.1
    },
    "edge_audit": {
      "precision": 0.0,
      "recall": 0.0,
      "f1": 0.0,
      "reference_edges": [
        [
          "Global::Business Logic Layer - Django",
          "Global::Data Access Layer - PyMySQL"
        ],
        [
          "Global::Data Access Layer - PyMySQL",
          "Global::Storage Layer - MySQL"
        ],
        [
          "Global::User Interface Layer - WeChat Mini Program / Vue.js",
          "Global::Business Logic Layer - Django"
        ]
      ],
      "predicted_edges": [
        [
          "business::Chat de Mentores y Postulantes",
          "business::Notificaciones"
        ],
        [
          "business::Chat de Mentores y Postulantes",
          "security::Control de Acceso"
        ],
        [
          "business::Comunidad y Moderación",
          "business::Notificaciones"
        ],
        [
          "business::Comunidad y Moderación",
          "security::Control de Acceso"
        ],
        [
          "business::Descubrimiento de Proyectos",
          "business::Gestión de Proyectos y Postulaciones"
        ],
        [
          "business::Descubrimiento de Proyectos",
          "security::Control de Acceso"
        ],
        [
          "business::Gestión de Proyectos y Postulaciones",
          "business::Chat de Mentores y Postulantes"
        ],
        [
          "business::Gestión de Proyectos y Postulaciones",
          "business::Notificaciones"
        ],
        [
          "business::Gestión de Proyectos y Postulaciones",
          "security::Control de Acceso"
        ],
        [
          "business::Notificaciones",
          "security::Control de Acceso"
        ],
        [
          "business::Perfiles y Currículos",
          "business::Gestión de Proyectos y Postulaciones"
        ],
        [
          "business::Perfiles y Currículos",
          "security::Control de Acceso"
        ],
        [
          "business::Verificación y Certificación",
          "security::Control de Acceso"
        ],
        [
          "security::Control de Acceso",
          "business::Verificación y Certificación"
        ],
        [
          "security::Control de Acceso",
          "security::Control de Riesgos y Auditoría"
        ],
        [
          "security::Control de Acceso",
          "security::Identidad y Autenticación"
        ],
        [
          "security::Identidad y Autenticación",
          "security::Control de Riesgos y Auditoría"
        ]
      ],
      "covered_reference_edges": [],
      "supported_predicted_edges": [],
      "unmatched_reference_edges": [
        [
          "Global::Business Logic Layer - Django",
          "Global::Data Access Layer - PyMySQL"
        ],
        [
          "Global::Data Access Layer - PyMySQL",
          "Global::Storage Layer - MySQL"
        ],
        [
          "Global::User Interface Layer - WeChat Mini Program / Vue.js",
          "Global::Business Logic Layer - Django"
        ]
      ],
      "unmatched_predicted_edges": [
        [
          "business::Chat de Mentores y Postulantes",
          "business::Notificaciones"
        ],
        [
          "business::Chat de Mentores y Postulantes",
          "security::Control de Acceso"
        ],
        [
          "business::Comunidad y Moderación",
          "business::Notificaciones"
        ],
        [
          "business::Comunidad y Moderación",
          "security::Control de Acceso"
        ],
        [
          "business::Descubrimiento de Proyectos",
          "business::Gestión de Proyectos y Postulaciones"
        ],
        [
          "business::Descubrimiento de Proyectos",
          "security::Control de Acceso"
        ],
        [
          "business::Gestión de Proyectos y Postulaciones",
          "business::Chat de Mentores y Postulantes"
        ],
        [
          "business::Gestión de Proyectos y Postulaciones",
          "business::Notificaciones"
        ],
        [
          "business::Gestión de Proyectos y Postulaciones",
          "security::Control de Acceso"
        ],
        [
          "business::Notificaciones",
          "security::Control de Acceso"
        ],
        [
          "business::Perfiles y Currículos",
          "business::Gestión de Proyectos y Postulaciones"
        ],
        [
          "business::Perfiles y Currículos",
          "security::Control de Acceso"
        ],
        [
          "business::Verificación y Certificación",
          "security::Control de Acceso"
        ],
        [
          "security::Control de Acceso",
          "business::Verificación y Certificación"
        ],
        [
          "security::Control de Acceso",
          "security::Control de Riesgos y Auditoría"
        ],
        [
          "security::Control de Acceso",
          "security::Identidad y Autenticación"
        ],
        [
          "security::Identidad y Autenticación",
          "security::Control de Riesgos y Auditoría"
        ]
      ],
      "internal_reference_edges": [],
      "internal_predicted_edges": [],
      "reference_witnesses": [],
      "predicted_witnesses": [],
      "reference_endpoint_anchors": {
        "Business Logic Layer - Django::Community Module": [
          1
        ],
        "Business Logic Layer - Django::Community Module::Like/Favorite": [
          1
        ],
        "Business Logic Layer - Django::Community Module::Post/Comment Display": [
          1
        ],
        "Business Logic Layer - Django::Community Module::Publish Post/Comment": [
          1
        ],
        "Business Logic Layer - Django::Management Module": [
          1,
          6
        ],
        "Business Logic Layer - Django::Management Module::Admin Info Maintenance": [],
        "Business Logic Layer - Django::Management Module::Post/Comment Audit": [
          1
        ],
        "Business Logic Layer - Django::Management Module::User Qualification Audit": [
          6
        ],
        "Business Logic Layer - Django::Project Module": [
          0,
          2,
          3,
          4
        ],
        "Business Logic Layer - Django::Project Module::Favorite Project": [],
        "Business Logic Layer - Django::Project Module::Project Enrollment": [
          3
        ],
        "Business Logic Layer - Django::Project Module::Project Info View": [
          2
        ],
        "Business Logic Layer - Django::Project Module::Project Management": [
          3
        ],
        "Business Logic Layer - Django::Project Module::Project Message Reminder": [
          4
        ],
        "Business Logic Layer - Django::Project Module::Project Recommendation": [
          2
        ],
        "Business Logic Layer - Django::Project Module::Project Search": [
          2
        ],
        "Business Logic Layer - Django::Project Module::Publish Project": [
          3
        ],
        "Business Logic Layer - Django::Project Module::Teacher-Student Interaction": [
          0
        ],
        "Business Logic Layer - Django::User Module": [
          5,
          6,
          7
        ],
        "Business Logic Layer - Django::User Module::Login/Registration": [
          7
        ],
        "Business Logic Layer - Django::User Module::Personal Info Maintenance": [
          5
        ],
        "Business Logic Layer - Django::User Module::Resume Maintenance": [
          5
        ],
        "Business Logic Layer - Django::User Module::Student/Enterprise Verification": [
          6
        ],
        "Business Logic Layer - Django::User Module::User Search & Favorite": [],
        "Data Access Layer - PyMySQL::Database Connection": [],
        "Data Access Layer - PyMySQL::File Data Parsing": [],
        "Global::Business Logic Layer - Django": [
          0,
          1,
          2,
          3,
          4,
          5,
          6,
          7
        ],
        "Global::Data Access Layer - PyMySQL": [],
        "Global::Storage Layer - MySQL": [],
        "Global::User Interface Layer - WeChat Mini Program / Vue.js": [],
        "Storage Layer - MySQL::Community Data DB": [],
        "Storage Layer - MySQL::Other Data DB": [],
        "Storage Layer - MySQL::Project Data DB": [],
        "Storage Layer - MySQL::User Info DB": [],
        "User Interface Layer - WeChat Mini Program / Vue.js::File Transfer": [],
        "User Interface Layer - WeChat Mini Program / Vue.js::Message Notification": [],
        "User Interface Layer - WeChat Mini Program / Vue.js::Personal Info": [],
        "User Interface Layer - WeChat Mini Program / Vue.js::Post Information": [],
        "User Interface Layer - WeChat Mini Program / Vue.js::Project Info": [],
        "User Interface Layer - WeChat Mini Program / Vue.js::Project Registration": []
      },
      "predicted_endpoint_anchors": {
        "Global::business": [
          0,
          1,
          2,
          3,
          4,
          5,
          6
        ],
        "Global::security": [
          7
        ],
        "business::Chat de Mentores y Postulantes": [
          0
        ],
        "business::Comunidad y Moderación": [
          1
        ],
        "business::Descubrimiento de Proyectos": [
          2
        ],
        "business::Gestión de Proyectos y Postulaciones": [
          3
        ],
        "business::Notificaciones": [
          4
        ],
        "business::Perfiles y Currículos": [
          5
        ],
        "business::Verificación y Certificación": [
          6
        ],
        "security::Control de Acceso": [],
        "security::Control de Riesgos y Auditoría": [],
        "security::Identidad y Autenticación": [
          7
        ]
      },
      "reference_unanchored_edges": [
        [
          "Global::Business Logic Layer - Django",
          "Global::Data Access Layer - PyMySQL"
        ],
        [
          "Global::Data Access Layer - PyMySQL",
          "Global::Storage Layer - MySQL"
        ],
        [
          "Global::User Interface Layer - WeChat Mini Program / Vue.js",
          "Global::Business Logic Layer - Django"
        ]
      ],
      "predicted_unanchored_edges": [
        [
          "business::Chat de Mentores y Postulantes",
          "security::Control de Acceso"
        ],
        [
          "business::Comunidad y Moderación",
          "security::Control de Acceso"
        ],
        [
          "business::Descubrimiento de Proyectos",
          "security::Control de Acceso"
        ],
        [
          "business::Gestión de Proyectos y Postulaciones",
          "security::Control de Acceso"
        ],
        [
          "business::Notificaciones",
          "security::Control de Acceso"
        ],
        [
          "business::Perfiles y Currículos",
          "security::Control de Acceso"
        ],
        [
          "business::Verificación y Certificación",
          "security::Control de Acceso"
        ],
        [
          "security::Control de Acceso",
          "business::Verificación y Certificación"
        ],
        [
          "security::Control de Acceso",
          "security::Control de Riesgos y Auditoría"
        ],
        [
          "security::Control de Acceso",
          "security::Identidad y Autenticación"
        ],
        [
          "security::Identidad y Autenticación",
          "security::Control de Riesgos y Auditoría"
        ]
      ]
    },
    "alignment_source": "judge",
    "alignment_file": "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/fase5/resultados/contexto_jsonl_codex_e_r2a/proyectos/Python/labhire/evidencias_benchmark/l1-a1de020b2136f44c7e8afa13820cd67e67011794c2f6180e421f6ad73aacf0e7.json",
    "alignment_provenance": {
      "fingerprint": "8f8cb584f5ff116f808aff330eec0ceb479818c0d436d9a9358c62f56b291d7c",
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
    "alignment_data_sha256": "39db67502771c81d3977a7ad841ccba96c0e7ae9aec2091716f55e43d6c82d36"
  },
  "l2": {
    "status": "passed",
    "model": "gpt-6.2-sol",
    "source": "judge",
    "evidence_file": "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/fase5/resultados/contexto_jsonl_codex_e_r2a/proyectos/Python/labhire/evidencias_benchmark/l2-2a40069c41e914d559e3e00f56440c3f0007d703dd542f2a0fd4e2334147ef08.json",
    "metrics": {
      "l2_status": "completed",
      "l2_completeness_score": 3,
      "l2_completeness_reasoning": "Faltan mecanismos para responder en un segundo (NFR-001) y manejar entradas anómalas sin caídas (NFR-002). No se representan los clientes ni los entornos móvil y de escritorio (NFR-012, NFR-013, C-008, C-009), la base de datos que provisiona las cuentas administrativas (FR-021, C-004) ni la interfaz de correo para los códigos de verificación (AD-001). Certificación cita el plazo de 72 horas sin incorporarlo al flujo (FR-022, C-005), y Auditoría conserva registros sin mostrar análisis manual ni alertas (NFR-006). Aun con estos vacíos, los diez componentes cubren las funciones principales de proyectos, postulaciones, perfiles, comunidad y administración. La cobertura ASR da un punto a cada escenario explícito, medio a cada escenario parcial y cero a cada ausente. De 15 escenarios evaluados, tres son explícitos (cifrado, permiso para publicar referidos y eliminación de contenido infractor), nueve son parciales (recomendación, identidad y provisión de cuentas administrativas, revisión de certificaciones, acceso a currículos, prevención de abuso, auditoría, notificaciones, extensibilidad y persistencia) y tres están ausentes (latencia, robustez ante entradas anómalas y compatibilidad y portabilidad de clientes).",
      "l2_faithfulness_score": 4,
      "l2_faithfulness_reasoning": "La nota de CMP04 agrupa la revisión universitaria y la empresarial bajo un mismo flujo de validación automática y reenvío. FR-022 y DR-014 sustentan esos pasos para la revisión de identidad, mientras que FR-023 establece la aprobación o el rechazo manual de la solicitud empresarial. La extensión de esos pasos a la revisión empresarial carece de respaldo concreto. Para la tasa se contaron los diez componentes con sus responsabilidades declaradas y las diecisiete relaciones, con una unidad que contiene una inferencia sin respaldo. El resto de la estructura tiene base funcional en el SRS y evita fijar productos, protocolos o algoritmos que AD-005 deja abiertos.",
      "l2_architectural_rationality_score": 3,
      "l2_architectural_rationality_reasoning": "CMP04 depende de CMP09 para autorizar revisiones y CMP09 depende de CMP04 para consultar la certificación empresarial. El diagrama deja un ciclo sin distinguir la consulta de estado de la autorización de una revisión, lo que debilita el desacoplamiento pedido por NFR-011. CMP05 consulta el vínculo de postulación en CMP02, pero la decisión de acceso al currículo no distingue a un postulante de un estudiante seleccionado ni expresa las restricciones para estudiantes y miembros de grupo de NFR-003. Falta además la relación de CMP04 con Notificaciones para el feedback de FR-022. La separación de proyectos, comunidad, chat y control de acceso ofrece una base coherente para los flujos principales.",
      "l2_traceability_score": 2,
      "l2_traceability_reasoning": "Los identificadores labhire-R001 a labhire-R008 no figuran en el SRS suministrado y no son verificables como requisitos. Las notas sí citan fuentes reales, pero repiten grupos completos con referencias que no sustentan la responsabilidad concreta. Por ejemplo, CMP07 cita FR-008 y DR-013, que describen evaluaciones mutuas, y CMP04 cita FR-024 y FR-025, que corresponden a moderación de publicaciones y comentarios. Ninguna de las diecisiete relaciones lleva referencias propias. Algunos vínculos sí se pueden reconstruir, como CMP07 con FR-005, DR-009 y NFR-004 para el chat cifrado.",
      "l2_readability_score": 3,
      "l2_readability_reasoning": "Las notas repiten bloques extensos de referencias, especialmente en CMP06 y CMP09, y siete flechas entrantes convergen en CMP09. Esto dificulta seguir un flujo y comprobar su evidencia. La agrupación bajo las etiquetas genéricas «business» y «security» distingue dos áreas, pero deja mezcladas en la primera las funciones de negocio con servicios compartidos como Notificaciones. Los nombres en español y las etiquetas de las flechas sí permiten identificar las responsabilidades principales.",
      "l2_asr_coverage": 0.5,
      "l2_unsupported_inference_rate": 0.037,
      "l2_raw_json": "{\"scores\": {\"completeness\": {\"score\": 3, \"reasoning\": \"Faltan mecanismos para responder en un segundo (NFR-001) y manejar entradas anómalas sin caídas (NFR-002). No se representan los clientes ni los entornos móvil y de escritorio (NFR-012, NFR-013, C-008, C-009), la base de datos que provisiona las cuentas administrativas (FR-021, C-004) ni la interfaz de correo para los códigos de verificación (AD-001). Certificación cita el plazo de 72 horas sin incorporarlo al flujo (FR-022, C-005), y Auditoría conserva registros sin mostrar análisis manual ni alertas (NFR-006). Aun con estos vacíos, los diez componentes cubren las funciones principales de proyectos, postulaciones, perfiles, comunidad y administración. La cobertura ASR da un punto a cada escenario explícito, medio a cada escenario parcial y cero a cada ausente. De 15 escenarios evaluados, tres son explícitos (cifrado, permiso para publicar referidos y eliminación de contenido infractor), nueve son parciales (recomendación, identidad y provisión de cuentas administrativas, revisión de certificaciones, acceso a currículos, prevención de abuso, auditoría, notificaciones, extensibilidad y persistencia) y tres están ausentes (latencia, robustez ante entradas anómalas y compatibilidad y portabilidad de clientes).\"}, \"faithfulness\": {\"score\": 4, \"reasoning\": \"La nota de CMP04 agrupa la revisión universitaria y la empresarial bajo un mismo flujo de validación automática y reenvío. FR-022 y DR-014 sustentan esos pasos para la revisión de identidad, mientras que FR-023 establece la aprobación o el rechazo manual de la solicitud empresarial. La extensión de esos pasos a la revisión empresarial carece de respaldo concreto. Para la tasa se contaron los diez componentes con sus responsabilidades declaradas y las diecisiete relaciones, con una unidad que contiene una inferencia sin respaldo. El resto de la estructura tiene base funcional en el SRS y evita fijar productos, protocolos o algoritmos que AD-005 deja abiertos.\"}, \"architectural_rationality\": {\"score\": 3, \"reasoning\": \"CMP04 depende de CMP09 para autorizar revisiones y CMP09 depende de CMP04 para consultar la certificación empresarial. El diagrama deja un ciclo sin distinguir la consulta de estado de la autorización de una revisión, lo que debilita el desacoplamiento pedido por NFR-011. CMP05 consulta el vínculo de postulación en CMP02, pero la decisión de acceso al currículo no distingue a un postulante de un estudiante seleccionado ni expresa las restricciones para estudiantes y miembros de grupo de NFR-003. Falta además la relación de CMP04 con Notificaciones para el feedback de FR-022. La separación de proyectos, comunidad, chat y control de acceso ofrece una base coherente para los flujos principales.\"}, \"traceability\": {\"score\": 2, \"reasoning\": \"Los identificadores labhire-R001 a labhire-R008 no figuran en el SRS suministrado y no son verificables como requisitos. Las notas sí citan fuentes reales, pero repiten grupos completos con referencias que no sustentan la responsabilidad concreta. Por ejemplo, CMP07 cita FR-008 y DR-013, que describen evaluaciones mutuas, y CMP04 cita FR-024 y FR-025, que corresponden a moderación de publicaciones y comentarios. Ninguna de las diecisiete relaciones lleva referencias propias. Algunos vínculos sí se pueden reconstruir, como CMP07 con FR-005, DR-009 y NFR-004 para el chat cifrado.\"}, \"readability\": {\"score\": 3, \"reasoning\": \"Las notas repiten bloques extensos de referencias, especialmente en CMP06 y CMP09, y siete flechas entrantes convergen en CMP09. Esto dificulta seguir un flujo y comprobar su evidencia. La agrupación bajo las etiquetas genéricas «business» y «security» distingue dos áreas, pero deja mezcladas en la primera las funciones de negocio con servicios compartidos como Notificaciones. Los nombres en español y las etiquetas de las flechas sí permiten identificar las responsabilidades principales.\"}}, \"metrics\": {\"asr_coverage\": 0.5, \"unsupported_inference_rate\": 0.037}}",
      "l2_raw_response": "{\n  \"scores\": {\n    \"completeness\": {\n      \"score\": 3,\n      \"reasoning\": \"Faltan mecanismos para responder en un segundo (NFR-001) y manejar entradas anómalas sin caídas (NFR-002). No se representan los clientes ni los entornos móvil y de escritorio (NFR-012, NFR-013, C-008, C-009), la base de datos que provisiona las cuentas administrativas (FR-021, C-004) ni la interfaz de correo para los códigos de verificación (AD-001). Certificación cita el plazo de 72 horas sin incorporarlo al flujo (FR-022, C-005), y Auditoría conserva registros sin mostrar análisis manual ni alertas (NFR-006). Aun con estos vacíos, los diez componentes cubren las funciones principales de proyectos, postulaciones, perfiles, comunidad y administración. La cobertura ASR da un punto a cada escenario explícito, medio a cada escenario parcial y cero a cada ausente. De 15 escenarios evaluados, tres son explícitos (cifrado, permiso para publicar referidos y eliminación de contenido infractor), nueve son parciales (recomendación, identidad y provisión de cuentas administrativas, revisión de certificaciones, acceso a currículos, prevención de abuso, auditoría, notificaciones, extensibilidad y persistencia) y tres están ausentes (latencia, robustez ante entradas anómalas y compatibilidad y portabilidad de clientes).\"\n    },\n    \"faithfulness\": {\n      \"score\": 4,\n      \"reasoning\": \"La nota de CMP04 agrupa la revisión universitaria y la empresarial bajo un mismo flujo de validación automática y reenvío. FR-022 y DR-014 sustentan esos pasos para la revisión de identidad, mientras que FR-023 establece la aprobación o el rechazo manual de la solicitud empresarial. La extensión de esos pasos a la revisión empresarial carece de respaldo concreto. Para la tasa se contaron los diez componentes con sus responsabilidades declaradas y las diecisiete relaciones, con una unidad que contiene una inferencia sin respaldo. El resto de la estructura tiene base funcional en el SRS y evita fijar productos, protocolos o algoritmos que AD-005 deja abiertos.\"\n    },\n    \"architectural_rationality\": {\n      \"score\": 3,\n      \"reasoning\": \"CMP04 depende de CMP09 para autorizar revisiones y CMP09 depende de CMP04 para consultar la certificación empresarial. El diagrama deja un ciclo sin distinguir la consulta de estado de la autorización de una revisión, lo que debilita el desacoplamiento pedido por NFR-011. CMP05 consulta el vínculo de postulación en CMP02, pero la decisión de acceso al currículo no distingue a un postulante de un estudiante seleccionado ni expresa las restricciones para estudiantes y miembros de grupo de NFR-003. Falta además la relación de CMP04 con Notificaciones para el feedback de FR-022. La separación de proyectos, comunidad, chat y control de acceso ofrece una base coherente para los flujos principales.\"\n    },\n    \"traceability\": {\n      \"score\": 2,\n      \"reasoning\": \"Los identificadores labhire-R001 a labhire-R008 no figuran en el SRS suministrado y no son verificables como requisitos. Las notas sí citan fuentes reales, pero repiten grupos completos con referencias que no sustentan la responsabilidad concreta. Por ejemplo, CMP07 cita FR-008 y DR-013, que describen evaluaciones mutuas, y CMP04 cita FR-024 y FR-025, que corresponden a moderación de publicaciones y comentarios. Ninguna de las diecisiete relaciones lleva referencias propias. Algunos vínculos sí se pueden reconstruir, como CMP07 con FR-005, DR-009 y NFR-004 para el chat cifrado.\"\n    },\n    \"readability\": {\n      \"score\": 3,\n      \"reasoning\": \"Las notas repiten bloques extensos de referencias, especialmente en CMP06 y CMP09, y siete flechas entrantes convergen en CMP09. Esto dificulta seguir un flujo y comprobar su evidencia. La agrupación bajo las etiquetas genéricas «business» y «security» distingue dos áreas, pero deja mezcladas en la primera las funciones de negocio con servicios compartidos como Notificaciones. Los nombres en español y las etiquetas de las flechas sí permiten identificar las responsabilidades principales.\"\n    }\n  },\n  \"metrics\": {\n    \"asr_coverage\": 0.5,\n    \"unsupported_inference_rate\": 0.037\n  }\n}",
      "l2_normalized_json": "{\"scores\": {\"completeness\": {\"score\": 3, \"reasoning\": \"Faltan mecanismos para responder en un segundo (NFR-001) y manejar entradas anómalas sin caídas (NFR-002). No se representan los clientes ni los entornos móvil y de escritorio (NFR-012, NFR-013, C-008, C-009), la base de datos que provisiona las cuentas administrativas (FR-021, C-004) ni la interfaz de correo para los códigos de verificación (AD-001). Certificación cita el plazo de 72 horas sin incorporarlo al flujo (FR-022, C-005), y Auditoría conserva registros sin mostrar análisis manual ni alertas (NFR-006). Aun con estos vacíos, los diez componentes cubren las funciones principales de proyectos, postulaciones, perfiles, comunidad y administración. La cobertura ASR da un punto a cada escenario explícito, medio a cada escenario parcial y cero a cada ausente. De 15 escenarios evaluados, tres son explícitos (cifrado, permiso para publicar referidos y eliminación de contenido infractor), nueve son parciales (recomendación, identidad y provisión de cuentas administrativas, revisión de certificaciones, acceso a currículos, prevención de abuso, auditoría, notificaciones, extensibilidad y persistencia) y tres están ausentes (latencia, robustez ante entradas anómalas y compatibilidad y portabilidad de clientes).\"}, \"faithfulness\": {\"score\": 4, \"reasoning\": \"La nota de CMP04 agrupa la revisión universitaria y la empresarial bajo un mismo flujo de validación automática y reenvío. FR-022 y DR-014 sustentan esos pasos para la revisión de identidad, mientras que FR-023 establece la aprobación o el rechazo manual de la solicitud empresarial. La extensión de esos pasos a la revisión empresarial carece de respaldo concreto. Para la tasa se contaron los diez componentes con sus responsabilidades declaradas y las diecisiete relaciones, con una unidad que contiene una inferencia sin respaldo. El resto de la estructura tiene base funcional en el SRS y evita fijar productos, protocolos o algoritmos que AD-005 deja abiertos.\"}, \"architectural_rationality\": {\"score\": 3, \"reasoning\": \"CMP04 depende de CMP09 para autorizar revisiones y CMP09 depende de CMP04 para consultar la certificación empresarial. El diagrama deja un ciclo sin distinguir la consulta de estado de la autorización de una revisión, lo que debilita el desacoplamiento pedido por NFR-011. CMP05 consulta el vínculo de postulación en CMP02, pero la decisión de acceso al currículo no distingue a un postulante de un estudiante seleccionado ni expresa las restricciones para estudiantes y miembros de grupo de NFR-003. Falta además la relación de CMP04 con Notificaciones para el feedback de FR-022. La separación de proyectos, comunidad, chat y control de acceso ofrece una base coherente para los flujos principales.\"}, \"traceability\": {\"score\": 2, \"reasoning\": \"Los identificadores labhire-R001 a labhire-R008 no figuran en el SRS suministrado y no son verificables como requisitos. Las notas sí citan fuentes reales, pero repiten grupos completos con referencias que no sustentan la responsabilidad concreta. Por ejemplo, CMP07 cita FR-008 y DR-013, que describen evaluaciones mutuas, y CMP04 cita FR-024 y FR-025, que corresponden a moderación de publicaciones y comentarios. Ninguna de las diecisiete relaciones lleva referencias propias. Algunos vínculos sí se pueden reconstruir, como CMP07 con FR-005, DR-009 y NFR-004 para el chat cifrado.\"}, \"readability\": {\"score\": 3, \"reasoning\": \"Las notas repiten bloques extensos de referencias, especialmente en CMP06 y CMP09, y siete flechas entrantes convergen en CMP09. Esto dificulta seguir un flujo y comprobar su evidencia. La agrupación bajo las etiquetas genéricas «business» y «security» distingue dos áreas, pero deja mezcladas en la primera las funciones de negocio con servicios compartidos como Notificaciones. Los nombres en español y las etiquetas de las flechas sí permiten identificar las responsabilidades principales.\"}}, \"metrics\": {\"asr_coverage\": 0.5, \"unsupported_inference_rate\": 0.037}}",
      "l2_format_repaired": false,
      "l2_error": null,
      "l2_requirement_coverage": 1.0,
      "l2_requirement_coverage_percent": 100.0,
      "l2_requirement_coverage_status": "completed",
      "l2_requirement_coverage_error": null,
      "l2_requirement_coverage_version": "reqcov-main-responsibility-v1",
      "l2_requirement_count": 8,
      "l2_covered_requirement_count": 8,
      "l2_requirement_assessments_json": "[{\"req_id\": \"labhire-R001\", \"main_responsibility\": \"Descubrimiento personalizado de proyectos de prácticas de investigación\", \"covered\": 1, \"evidence\": [\"Responsabilidad declarada: Ofrecer recomendaciones personalizadas, búsqueda basada en reglas, consulta de detalles y gestión de proyectos favoritos a partir del catálogo de proyectos publicados.\"], \"reason\": \"El componente de descubrimiento reúne las recomendaciones, la búsqueda, la consulta de detalles y la gestión de favoritos.\"}, {\"req_id\": \"labhire-R002\", \"main_responsibility\": \"Gestión del ciclo de vida de proyectos y postulaciones, con evaluación mutua y chat entre mentores y postulantes\", \"covered\": 1, \"evidence\": [\"Gestionar la publicación y el mantenimiento del catálogo de proyectos, las postulaciones y las evaluaciones mutuas.\", \"CMP02 --> CMP07 : apertura del chat con el contexto de la postulación\"], \"reason\": \"La gestión de proyectos reúne la publicación, el mantenimiento, las postulaciones y la evaluación mutua, y enlaza con el chat asociado a cada postulación.\"}, {\"req_id\": \"labhire-R003\", \"main_responsibility\": \"Registro e inicio de sesión con verificación universitaria, autenticación de administradores con cuentas prehabilitadas y certificación empresarial como condición para publicar referidos\", \"covered\": 1, \"evidence\": [\"Gestionar el registro y el inicio de sesión de usuarios con verificación del correo universitario, autenticar cuentas administrativas previamente habilitadas\", \"Verificar el correo empresarial\", \"CMP09 --> CMP04 : consulta del estado de certificación empresarial\", \"el rol de estudiante y una certificación empresarial aprobada para publicar referidos a prácticas.\"], \"reason\": \"La vista asigna la verificación universitaria al componente de identidad, reserva el acceso administrativo a cuentas prehabilitadas y vincula el permiso de publicación con la certificación empresarial aprobada.\"}, {\"req_id\": \"labhire-R004\", \"main_responsibility\": \"Gestión de perfiles y currículos, búsqueda y favoritos de mentores, y acceso autorizado a información durante la selección bilateral\", \"covered\": 1, \"evidence\": [\"Responsabilidad declarada: Gestionar la cumplimentación de datos personales, la carga de currículos de estudiantes, la búsqueda de mentores y los mentores favoritos. Aplicar permisos a la consulta de currículos y mostrar solo la información autorizada según la postulación en la selección bilateral.\", \"CMP05 --> CMP09 : autorización de acceso a perfiles y currículos\"], \"reason\": \"El componente de perfiles y currículos reúne la gestión de datos y la búsqueda de mentores, y aplica permisos de consulta según la postulación.\"}, {\"req_id\": \"labhire-R005\", \"main_responsibility\": \"Gestión de publicaciones e interacciones comunitarias con permiso de publicación de referidos reservado a estudiantes certificados\", \"covered\": 1, \"evidence\": [\"Mostrar, publicar, modificar y eliminar publicaciones, y gestionar comentarios, favoritos y ordenación por popularidad.\", \"Distinguir publicaciones ordinarias de publicaciones de referidos a prácticas y exigir autorización de estudiante con certificación empresarial para publicar estas últimas.\"], \"reason\": \"Comunidad y Moderación gestiona publicaciones e interacciones, distingue ambos tipos de publicaciones y condiciona la publicación de referidos a la certificación empresarial del estudiante.\"}, {\"req_id\": \"labhire-R006\", \"main_responsibility\": \"Generación de recordatorios por eventos de proyectos e interacciones y conservación de registros de chat y notificaciones\", \"covered\": 1, \"evidence\": [\"Responsabilidad declarada: Generar recordatorios ante eventos de proyectos e interacciones de usuarios, entregarlos mediante notificaciones internas o correo electrónico y conservar los registros de notificaciones.\", \"Gestionar el chat entre mentores y postulantes vinculados por una postulación y conservar el historial cifrado con acceso limitado a los participantes autorizados.\"], \"reason\": \"Notificaciones genera y entrega los recordatorios y conserva sus registros, mientras que el componente de chat conserva el historial de las conversaciones.\"}, {\"req_id\": \"labhire-R007\", \"main_responsibility\": \"Revisión administrativa de identidad y certificación empresarial, con seguimiento de solicitudes y moderación de contenido infractor\", \"covered\": 1, \"evidence\": [\"gestionar las solicitudes de revisión de identidad y certificación empresarial, con validación automática de campos, aprobación o rechazo manual por administradores autorizados, seguimiento del estado, retroalimentación y reenvío de solicitudes.\", \"Permitir a administradores autorizados eliminar publicaciones y comentarios infractores.\"], \"reason\": \"Verificación y Certificación tiene asignado el flujo de revisión administrativa, y Comunidad y Moderación permite eliminar publicaciones y comentarios infractores.\"}, {\"req_id\": \"labhire-R008\", \"main_responsibility\": \"Control de acceso, cifrado de datos de registro, inicio de sesión y chat, y restricción y auditoría de actividad anómala\", \"covered\": 1, \"evidence\": [\"Evaluar permisos según la identidad y el rol autenticados, el recurso solicitado y el contexto de la operación.\", \"cifrar los datos de registro e inicio de sesión.\", \"conservar el historial cifrado con acceso limitado a los participantes autorizados.\", \"CMP03 --> CMP10 : evaluación y registro de intentos de inicio de sesión\", \"CMP09 --> CMP10 : evaluación de restricciones y registro de operaciones para auditoría\", \"Detectar comportamientos anómalos en intentos de inicio de sesión y operaciones, determinar las restricciones aplicables y conservar registros de control de riesgos y de actividad para auditoría.\"], \"reason\": \"Control de Acceso evalúa los permisos, Identidad y Chat tienen responsabilidades explícitas de cifrado, y Control de Riesgos y Auditoría detecta anomalías, determina restricciones y conserva registros.\"}]",
      "l2_requirement_coverage_raw_response": "{\n  \"requirement_assessments\": [\n    {\n      \"req_id\": \"labhire-R001\",\n      \"main_responsibility\": \"Descubrimiento personalizado de proyectos de prácticas de investigación\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Responsabilidad declarada: Ofrecer recomendaciones personalizadas, búsqueda basada en reglas, consulta de detalles y gestión de proyectos favoritos a partir del catálogo de proyectos publicados.\"\n      ],\n      \"reason\": \"El componente de descubrimiento reúne las recomendaciones, la búsqueda, la consulta de detalles y la gestión de favoritos.\"\n    },\n    {\n      \"req_id\": \"labhire-R002\",\n      \"main_responsibility\": \"Gestión del ciclo de vida de proyectos y postulaciones, con evaluación mutua y chat entre mentores y postulantes\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Gestionar la publicación y el mantenimiento del catálogo de proyectos, las postulaciones y las evaluaciones mutuas.\",\n        \"CMP02 --> CMP07 : apertura del chat con el contexto de la postulación\"\n      ],\n      \"reason\": \"La gestión de proyectos reúne la publicación, el mantenimiento, las postulaciones y la evaluación mutua, y enlaza con el chat asociado a cada postulación.\"\n    },\n    {\n      \"req_id\": \"labhire-R003\",\n      \"main_responsibility\": \"Registro e inicio de sesión con verificación universitaria, autenticación de administradores con cuentas prehabilitadas y certificación empresarial como condición para publicar referidos\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Gestionar el registro y el inicio de sesión de usuarios con verificación del correo universitario, autenticar cuentas administrativas previamente habilitadas\",\n        \"Verificar el correo empresarial\",\n        \"CMP09 --> CMP04 : consulta del estado de certificación empresarial\",\n        \"el rol de estudiante y una certificación empresarial aprobada para publicar referidos a prácticas.\"\n      ],\n      \"reason\": \"La vista asigna la verificación universitaria al componente de identidad, reserva el acceso administrativo a cuentas prehabilitadas y vincula el permiso de publicación con la certificación empresarial aprobada.\"\n    },\n    {\n      \"req_id\": \"labhire-R004\",\n      \"main_responsibility\": \"Gestión de perfiles y currículos, búsqueda y favoritos de mentores, y acceso autorizado a información durante la selección bilateral\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Responsabilidad declarada: Gestionar la cumplimentación de datos personales, la carga de currículos de estudiantes, la búsqueda de mentores y los mentores favoritos. Aplicar permisos a la consulta de currículos y mostrar solo la información autorizada según la postulación en la selección bilateral.\",\n        \"CMP05 --> CMP09 : autorización de acceso a perfiles y currículos\"\n      ],\n      \"reason\": \"El componente de perfiles y currículos reúne la gestión de datos y la búsqueda de mentores, y aplica permisos de consulta según la postulación.\"\n    },\n    {\n      \"req_id\": \"labhire-R005\",\n      \"main_responsibility\": \"Gestión de publicaciones e interacciones comunitarias con permiso de publicación de referidos reservado a estudiantes certificados\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Mostrar, publicar, modificar y eliminar publicaciones, y gestionar comentarios, favoritos y ordenación por popularidad.\",\n        \"Distinguir publicaciones ordinarias de publicaciones de referidos a prácticas y exigir autorización de estudiante con certificación empresarial para publicar estas últimas.\"\n      ],\n      \"reason\": \"Comunidad y Moderación gestiona publicaciones e interacciones, distingue ambos tipos de publicaciones y condiciona la publicación de referidos a la certificación empresarial del estudiante.\"\n    },\n    {\n      \"req_id\": \"labhire-R006\",\n      \"main_responsibility\": \"Generación de recordatorios por eventos de proyectos e interacciones y conservación de registros de chat y notificaciones\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Responsabilidad declarada: Generar recordatorios ante eventos de proyectos e interacciones de usuarios, entregarlos mediante notificaciones internas o correo electrónico y conservar los registros de notificaciones.\",\n        \"Gestionar el chat entre mentores y postulantes vinculados por una postulación y conservar el historial cifrado con acceso limitado a los participantes autorizados.\"\n      ],\n      \"reason\": \"Notificaciones genera y entrega los recordatorios y conserva sus registros, mientras que el componente de chat conserva el historial de las conversaciones.\"\n    },\n    {\n      \"req_id\": \"labhire-R007\",\n      \"main_responsibility\": \"Revisión administrativa de identidad y certificación empresarial, con seguimiento de solicitudes y moderación de contenido infractor\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"gestionar las solicitudes de revisión de identidad y certificación empresarial, con validación automática de campos, aprobación o rechazo manual por administradores autorizados, seguimiento del estado, retroalimentación y reenvío de solicitudes.\",\n        \"Permitir a administradores autorizados eliminar publicaciones y comentarios infractores.\"\n      ],\n      \"reason\": \"Verificación y Certificación tiene asignado el flujo de revisión administrativa, y Comunidad y Moderación permite eliminar publicaciones y comentarios infractores.\"\n    },\n    {\n      \"req_id\": \"labhire-R008\",\n      \"main_responsibility\": \"Control de acceso, cifrado de datos de registro, inicio de sesión y chat, y restricción y auditoría de actividad anómala\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Evaluar permisos según la identidad y el rol autenticados, el recurso solicitado y el contexto de la operación.\",\n        \"cifrar los datos de registro e inicio de sesión.\",\n        \"conservar el historial cifrado con acceso limitado a los participantes autorizados.\",\n        \"CMP03 --> CMP10 : evaluación y registro de intentos de inicio de sesión\",\n        \"CMP09 --> CMP10 : evaluación de restricciones y registro de operaciones para auditoría\",\n        \"Detectar comportamientos anómalos en intentos de inicio de sesión y operaciones, determinar las restricciones aplicables y conservar registros de control de riesgos y de actividad para auditoría.\"\n      ],\n      \"reason\": \"Control de Acceso evalúa los permisos, Identidad y Chat tienen responsabilidades explícitas de cifrado, y Control de Riesgos y Auditoría detecta anomalías, determina restricciones y conserva registros.\"\n    }\n  ]\n}",
      "l2_input_signature": "c87225fee010225f9a43b261a9fb99a9debdc9b1429248d125c658a35ce36a51",
      "judge_metadata": {
        "transport": "codex-cli",
        "auth": "chatgpt",
        "model": "gpt-6.2-sol",
        "reasoning_effort": "medium"
      }
    }
  },
  "hashes": {
    "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/R2ABench/Dataset/E-R2A/Python/labhire/req_final.jsonl": "cc6316bf0be004a81f42ddf9a869f3d6f706244b93c29a57da535868e83789a4",
    "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/R2ABench/Dataset/E-R2A/Python/labhire/AD/ad.puml": "f4248fcd2744f63ae348731c706d3e0afafeb30d25b484a29e3978396f6bf4f6",
    "experimentos/contexto_jsonl_codex_v1/salidas/Python/labhire/3_modelo_validado.json": "2d5ff80e2a37fe0803ded040c2aafab95a89ea2ed91519833b1727451aa0c95c",
    "experimentos/contexto_jsonl_codex_v1/salidas/Python/labhire/4_codigo_final.puml": "f250a6aecc9fd291b413dcf42ba25f86b9d93edf8d2fb1972609f063a682af1f",
    "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/R2ABench/Dataset/E-R2A/Python/labhire/checked_srs.md": "d51f8c253b38d60786dc05d390334f26e1562e98fa4016c8f81158116f4bcc45"
  }
}
```


## Tabla comparativa

| # | Lenguaje | Proyecto | Estado operativo | \|R\| entrada | \|R_A\| | \|C\| | \|K\| | Cobertura(R_A) | Revisión estructural | Render SVG | Nodos GT | Relaciones GT | \|C\|/Nodos GT | \|K\|/Rel. GT |
|---:|---|---|---|---:|---:|---:|---:|---:|:---:|:---:|---:|---:|---:|---:|
| 1 | Python | labhire | F3 aceptado | 8 | 8 | 10 | 17 | 100.0 % | Conforme | Satisfactorio | 40 | 3 | 0.25 | 5.67 |
| | | **Promedio** | | 8 | 8 | 10 | 17 | 100.0 % | | | 40 | 3 | 0.25 | 5.67 |

## Evaluación R2ABench

L1 jerárquico usa proporciones de 0 a 1. Las cinco dimensiones de L2 usan escala de 1 a 5. ReqCov se informa en porcentaje.

| Proyecto | L1 | Precisión | Recall | F1 | L2 | Completitud | Fidelidad al SRS | Racionalidad | Trazabilidad | Legibilidad | ReqCov % |
|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|
| Python/labhire | passed | 0.000 | 0.000 | 0.000 | passed | 3 | 4 | 3 | 2 | 3 | 100.0 |

## Estadísticas descriptivas

| Métrica | n | Media | Mediana | Mín. | Máx. |
|---|---:|---:|---:|---:|---:|
| \|R_A\| (requisitos del modelo) | 1 | 8.0 | 8.0 | 8.0 | 8.0 |
| \|C\| (componentes generados) | 1 | 10.0 | 10.0 | 10.0 | 10.0 |
| \|K\| (conectores generados) | 1 | 17.0 | 17.0 | 17.0 | 17.0 |
| Cobertura(R_A) % | 1 | 100.0 | 100.0 | 100.0 | 100.0 |
| Nodos GT | 1 | 40.0 | 40.0 | 40.0 | 40.0 |
| Relaciones GT | 1 | 3.0 | 3.0 | 3.0 | 3.0 |
| \|C\| / Nodos GT | 1 | 0.25 | 0.25 | 0.25 | 0.25 |
| \|K\| / Relaciones GT | 1 | 5.67 | 5.67 | 5.67 | 5.67 |

## Desglose del Ground Truth (`AD/ad.puml`)

| Proyecto | `rectangle` | `component` | `database` | `package` | `node` | `interface` | **Nodos** | `-->` | `..>` | `--` | `..` | **Relaciones** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| labhire | 28 | 0 | 4 | 8 | 0 | 0 | **40** | 3 | 0 | 0 | 0 | **3** |
| **Promedio** | 28.0 | 0.0 | 4.0 | 8.0 | 0.0 | 0.0 | 40.0 | 3.0 | 0.0 | 0.0 | 0.0 | 3.0 |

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
