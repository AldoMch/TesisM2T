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
| Python/easylatex | passed | passed | passed | passed | passed | passed | passed | passed | passed |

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

#### Python/easylatex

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
    "input_count": 9,
    "candidate_count": 9,
    "declared_coverage": {
      "universe": "R_A = IDs del candidato (contrato actual F3)",
      "numerator": 9,
      "denominator": 9,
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
        "/tmp/tesis_m2t_98dteqgo/candidate.puml"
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
      "duration_seconds": 1.278442403000554
    },
    "render": {
      "command": [
        "/usr/bin/plantuml",
        "-charset",
        "UTF-8",
        "-tsvg",
        "/tmp/tesis_m2t_98dteqgo/candidate.puml"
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
      "duration_seconds": 3.2457587849994525,
      "artifact_sha256": "c3b519a908a3ef2571e45674ca0c53d76086bfc322174426eac86cd60b54b68d",
      "artifact": "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/fase5/resultados/contexto_jsonl_codex_e_r2a/proyectos/Python/easylatex/evidencias_fase5/Python_easylatex_2026-12-01_19-44-00_386549.svg"
    }
  },
  "l1": {
    "status": "passed",
    "metric_variant": "l1-hierarchy-offline-v1",
    "metrics": {
      "l1_metric_version": "l1-hierarchy-offline-v1",
      "l1_status": "completed",
      "l1_reference_node_count": 22,
      "l1_predicted_node_count": 11,
      "l1_reference_edge_count": 3,
      "l1_predicted_edge_count": 18,
      "l1_node_coverage": 0.772727,
      "l1_gen_precision": 0.818182,
      "l1_edge_precision": 0.222222,
      "l1_edge_recall": 0.333333,
      "l1_edge_f1": 0.266667,
      "l1_boundary_accuracy": 0.857143,
      "l1_matched_group_count": 7,
      "l1_structural_similarity": 57.377049,
      "l1_structural_discrepancy": 26,
      "l1_structural_denominator": 61,
      "l1_unmatched_reference_node_count": 5,
      "l1_unmatched_predicted_node_count": 4,
      "l1_matched_node_count": 7,
      "l1_layer_disagreement_count": 1,
      "l1_unmatched_reference_edge_count": 2,
      "l1_unmatched_predicted_edge_count": 14,
      "l1_comparable_reference_edge_count": 3,
      "l1_comparable_predicted_edge_count": 18,
      "l1_covered_reference_edge_count": 1,
      "l1_supported_predicted_edge_count": 4,
      "l1_excluded_internal_reference_edge_count": 0,
      "l1_excluded_internal_predicted_edge_count": 0,
      "l1_reference_grouping_node_count": 0,
      "l1_reference_container_edge_count": 0,
      "l1_reference_undirected_edge_count": 0,
      "l1_reference_duplicate_edge_count": 0,
      "l1_reference_layout_edge_count": 0,
      "l1_predicted_grouping_node_count": 4,
      "l1_predicted_container_edge_count": 0,
      "l1_predicted_undirected_edge_count": 0,
      "l1_predicted_duplicate_edge_count": 0,
      "l1_predicted_layout_edge_count": 0,
      "l1_alignment_metric_version": "l1-correspondence-v2",
      "l1_reference_graph_node_count": 22,
      "l1_reference_unanchored_edge_count": 1,
      "l1_reference_included_container_edge_count": 0,
      "l1_predicted_graph_node_count": 15,
      "l1_predicted_unanchored_edge_count": 12,
      "l1_predicted_included_container_edge_count": 0,
      "l1_god_ratio": 0.0
    },
    "edge_audit": {
      "precision": 0.2222222222222222,
      "recall": 0.3333333333333333,
      "f1": 0.26666666666666666,
      "reference_edges": [
        [
          "Global::Application Layer / Backend Services",
          "Global::Data Layer / Storage"
        ],
        [
          "Global::Presentation Layer / Frontend",
          "Global::Application Layer / Backend Services"
        ],
        [
          "Global::User Layer / Client Layer",
          "Global::Presentation Layer / Frontend"
        ]
      ],
      "predicted_edges": [
        [
          "business::Control de versiones",
          "business::Proyectos y colaboración"
        ],
        [
          "business::Control de versiones",
          "data::Persistencia"
        ],
        [
          "business::Edición y salida de documentos",
          "business::Proyectos y colaboración"
        ],
        [
          "business::Edición y salida de documentos",
          "business::Renderizado de LaTeX"
        ],
        [
          "business::Edición y salida de documentos",
          "data::Persistencia"
        ],
        [
          "business::Identidad y cuentas",
          "data::Persistencia"
        ],
        [
          "business::Importación y reconocimiento",
          "business::Generación de LaTeX"
        ],
        [
          "business::Importación y reconocimiento",
          "data::Persistencia"
        ],
        [
          "business::Proyectos y colaboración",
          "data::Persistencia"
        ],
        [
          "interface::API HTTP/REST",
          "business::Control de versiones"
        ],
        [
          "interface::API HTTP/REST",
          "business::Edición y salida de documentos"
        ],
        [
          "interface::API HTTP/REST",
          "business::Identidad y cuentas"
        ],
        [
          "interface::API HTTP/REST",
          "business::Importación y reconocimiento"
        ],
        [
          "interface::API HTTP/REST",
          "business::Proyectos y colaboración"
        ],
        [
          "interface::Canal web en tiempo real",
          "business::Edición y salida de documentos"
        ],
        [
          "interface::Canal web en tiempo real",
          "business::Identidad y cuentas"
        ],
        [
          "presentation::Interfaz web",
          "interface::API HTTP/REST"
        ],
        [
          "presentation::Interfaz web",
          "interface::Canal web en tiempo real"
        ]
      ],
      "covered_reference_edges": [
        [
          "Global::Application Layer / Backend Services",
          "Global::Data Layer / Storage"
        ]
      ],
      "supported_predicted_edges": [
        [
          "business::Edición y salida de documentos",
          "data::Persistencia"
        ],
        [
          "business::Identidad y cuentas",
          "data::Persistencia"
        ],
        [
          "business::Importación y reconocimiento",
          "data::Persistencia"
        ],
        [
          "business::Proyectos y colaboración",
          "data::Persistencia"
        ]
      ],
      "unmatched_reference_edges": [
        [
          "Global::Presentation Layer / Frontend",
          "Global::Application Layer / Backend Services"
        ],
        [
          "Global::User Layer / Client Layer",
          "Global::Presentation Layer / Frontend"
        ]
      ],
      "unmatched_predicted_edges": [
        [
          "business::Control de versiones",
          "business::Proyectos y colaboración"
        ],
        [
          "business::Control de versiones",
          "data::Persistencia"
        ],
        [
          "business::Edición y salida de documentos",
          "business::Proyectos y colaboración"
        ],
        [
          "business::Edición y salida de documentos",
          "business::Renderizado de LaTeX"
        ],
        [
          "business::Importación y reconocimiento",
          "business::Generación de LaTeX"
        ],
        [
          "interface::API HTTP/REST",
          "business::Control de versiones"
        ],
        [
          "interface::API HTTP/REST",
          "business::Edición y salida de documentos"
        ],
        [
          "interface::API HTTP/REST",
          "business::Identidad y cuentas"
        ],
        [
          "interface::API HTTP/REST",
          "business::Importación y reconocimiento"
        ],
        [
          "interface::API HTTP/REST",
          "business::Proyectos y colaboración"
        ],
        [
          "interface::Canal web en tiempo real",
          "business::Edición y salida de documentos"
        ],
        [
          "interface::Canal web en tiempo real",
          "business::Identidad y cuentas"
        ],
        [
          "presentation::Interfaz web",
          "interface::API HTTP/REST"
        ],
        [
          "presentation::Interfaz web",
          "interface::Canal web en tiempo real"
        ]
      ],
      "internal_reference_edges": [],
      "internal_predicted_edges": [],
      "reference_witnesses": [
        {
          "edge_index": 0,
          "counterpart_index": 7,
          "source_group": 0,
          "target_group": 5
        }
      ],
      "predicted_witnesses": [
        {
          "edge_index": 4,
          "counterpart_index": 0,
          "source_group": 2,
          "target_group": 5
        },
        {
          "edge_index": 5,
          "counterpart_index": 0,
          "source_group": 4,
          "target_group": 5
        },
        {
          "edge_index": 7,
          "counterpart_index": 0,
          "source_group": 0,
          "target_group": 5
        },
        {
          "edge_index": 8,
          "counterpart_index": 0,
          "source_group": 3,
          "target_group": 5
        }
      ],
      "reference_endpoint_anchors": {
        "Application Layer / Backend Services::AI Module": [
          0,
          1,
          2
        ],
        "Application Layer / Backend Services::AI Module::Image Pre-processing Module": [],
        "Application Layer / Backend Services::AI Module::LaTeX Generation Module": [
          1
        ],
        "Application Layer / Backend Services::AI Module::Result Processing Module": [
          2
        ],
        "Application Layer / Backend Services::File Processing Service": [
          0
        ],
        "Application Layer / Backend Services::Project Management Service": [
          3
        ],
        "Application Layer / Backend Services::Project Management Service::Collaboration & Permissions Service": [
          3
        ],
        "Application Layer / Backend Services::Project Management Service::Project Basic Services": [
          3
        ],
        "Application Layer / Backend Services::User Management Service": [
          4
        ],
        "Data Layer / Storage::Project & Article Info": [
          5
        ],
        "Data Layer / Storage::Team Learning Data": [
          5
        ],
        "Data Layer / Storage::User Information": [
          5
        ],
        "Global::Application Layer / Backend Services": [
          0,
          1,
          2,
          3,
          4
        ],
        "Global::Data Layer / Storage": [
          5
        ],
        "Global::Presentation Layer / Frontend": [
          6
        ],
        "Global::User Layer / Client Layer": [],
        "Presentation Layer / Frontend::File Upload Interface": [
          6
        ],
        "Presentation Layer / Frontend::LaTeX Rendering Interface": [
          6
        ],
        "Presentation Layer / Frontend::Registration & Login Interface": [
          6
        ],
        "Presentation Layer / Frontend::Workspace Interface": [
          6
        ],
        "User Layer / Client Layer::Mobile Browser": [],
        "User Layer / Client Layer::PC Browser": []
      },
      "predicted_endpoint_anchors": {
        "Global::business": [
          0,
          1,
          2,
          3,
          4
        ],
        "Global::data": [
          5
        ],
        "Global::interface": [],
        "Global::presentation": [
          6
        ],
        "business::Control de versiones": [],
        "business::Edición y salida de documentos": [
          2
        ],
        "business::Generación de LaTeX": [
          1
        ],
        "business::Identidad y cuentas": [
          4
        ],
        "business::Importación y reconocimiento": [
          0
        ],
        "business::Proyectos y colaboración": [
          3
        ],
        "business::Renderizado de LaTeX": [],
        "data::Persistencia": [
          5
        ],
        "interface::API HTTP/REST": [],
        "interface::Canal web en tiempo real": [],
        "presentation::Interfaz web": [
          6
        ]
      },
      "reference_unanchored_edges": [
        [
          "Global::User Layer / Client Layer",
          "Global::Presentation Layer / Frontend"
        ]
      ],
      "predicted_unanchored_edges": [
        [
          "business::Control de versiones",
          "business::Proyectos y colaboración"
        ],
        [
          "business::Control de versiones",
          "data::Persistencia"
        ],
        [
          "business::Edición y salida de documentos",
          "business::Renderizado de LaTeX"
        ],
        [
          "interface::API HTTP/REST",
          "business::Control de versiones"
        ],
        [
          "interface::API HTTP/REST",
          "business::Edición y salida de documentos"
        ],
        [
          "interface::API HTTP/REST",
          "business::Identidad y cuentas"
        ],
        [
          "interface::API HTTP/REST",
          "business::Importación y reconocimiento"
        ],
        [
          "interface::API HTTP/REST",
          "business::Proyectos y colaboración"
        ],
        [
          "interface::Canal web en tiempo real",
          "business::Edición y salida de documentos"
        ],
        [
          "interface::Canal web en tiempo real",
          "business::Identidad y cuentas"
        ],
        [
          "presentation::Interfaz web",
          "interface::API HTTP/REST"
        ],
        [
          "presentation::Interfaz web",
          "interface::Canal web en tiempo real"
        ]
      ]
    },
    "alignment_source": "judge",
    "alignment_file": "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/fase5/resultados/contexto_jsonl_codex_e_r2a/proyectos/Python/easylatex/evidencias_benchmark/l1-ca0c5652c123258998e9f0f4098c4d86a426951e87b3807fa9f5801df2157c56.json",
    "alignment_provenance": {
      "fingerprint": "e2071d3fa1fda7b8881eaf3ebb3d66b8c263dacab70634ed5b6da01121857a3b",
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
    "alignment_data_sha256": "7151090ccc682d34cf62943024ec780bfbc7315f80118313f4772bfe45cad5c8"
  },
  "l2": {
    "status": "passed",
    "model": "gpt-6.2-sol",
    "source": "judge",
    "evidence_file": "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/fase5/resultados/contexto_jsonl_codex_e_r2a/proyectos/Python/easylatex/evidencias_benchmark/l2-1931dcb2369ef3cdd8ee4a4e2c1d21cdc22b6b463d2496c81e0952f12148e031.json",
    "metrics": {
      "l2_status": "completed",
      "l2_completeness_score": 3,
      "l2_completeness_reasoning": "El diagrama omite el uso explícito de OCR y modelos de aprendizaje profundo en CMP07, el objetivo de conversión del 88 % de NFR-001 y el supuesto de reconocimiento de imágenes del 90 % de C-002. Tampoco representa los límites de latencia de NFR-002 y NFR-003, la concurrencia de NFR-004, ni las restricciones de base de datos relacional, servidor web y entorno de ejecución de C-008 a C-010. CMP11 representa la persistencia de FR-015, pero deja sin asignación clara la gestión de resultados y artefactos de DR-005. Para estimar la cobertura de ASR se evaluaron seis capacidades funcionales de impacto arquitectónico (FR-001–004 junto con FR-011, FR-005–007, FR-008–009, FR-010, FR-012–014 y FR-015) y 22 escenarios o restricciones de calidad (NFR-001–010, NFR-012, DR-006, C-001–004 y C-007–012). Se asignó 1 punto a nueve escenarios con una responsabilidad o un mecanismo explícito, 0.5 a siete con respuesta parcial y 0 a doce sin respuesta arquitectónica concreta.",
      "l2_faithfulness_score": 3,
      "l2_faithfulness_reasoning": "CMP03 convierte la compatibilidad con WebSocket de C-001 y la necesidad de vista previa en tiempo real de FR-013 en una decisión específica de protocolo y canal. Las flechas CMP01→CMP03, CMP03→CMP04 y CMP03→CMP09 agregan el intercambio de vista previa, la autenticación del canal y su encaminamiento sin evidencia directa para esa topología. CMP04 introduce hashes como tratamiento de contraseñas sin explicar cómo satisface el cifrado explícito de NFR-008 y DR-001. CMP02, CMP05 y CMP06 sí tienen respaldo directo en C-011, FR-008–009 y FR-010. La tasa cuenta cinco elementos con una afirmación material sin respaldo suficiente, sobre 29 elementos evaluados: 11 componentes y 18 relaciones.",
      "l2_architectural_rationality_score": 3,
      "l2_architectural_rationality_reasoning": "La separación entre presentación, interfaces, lógica de negocio y persistencia sigue la perspectiva separada de front-end y back-end. CMP06 y CMP09 delegan a CMP05 el control de permisos de NFR-009. Sin embargo, el flujo CMP07→CMP08 termina en la generación y deja sin mostrar cómo el LaTeX generado llega a CMP09 para la edición de FR-012 o se asocia al proyecto. HTTP/REST y WebSocket llegan al mismo coordinador de vista previa sin delimitar sus responsabilidades, y el diagrama no muestra cómo se aísla o controla el trabajo de reconocimiento y renderizado para atender simultáneamente la latencia de NFR-002–003 y la concurrencia de NFR-004.",
      "l2_traceability_score": 2,
      "l2_traceability_reasoning": "Los nueve identificadores easylatex-R001 a easylatex-R009 carecen de una definición verificable en el SRS. Sus fuentes FR, NFR, DR y C sí existen, y enlaces como CMP06 con FR-010 y CMP02 con C-011 son verificables. Sin embargo, C-011 se cita repetidamente para justificar interfaces internas aunque regula las externas. Las trazas de CMP03 citan FR-014 y NFR-007, que no justifican su función en la vista previa por WebSocket. Las 18 relaciones carecen de trazas propias, incluida CMP03→CMP04, y no hay enlaces a los objetivos de rendimiento y concurrencia de NFR-002–004.",
      "l2_readability_score": 4,
      "l2_readability_reasoning": "Los cuatro paquetes y las flechas rotuladas permiten distinguir la interfaz web, las entradas al back-end y la persistencia. Las once notas repiten listas extensas de fuentes y dificultan distinguir la evidencia directa de las referencias generales. Los nombres de capas en inglés y las responsabilidades en español introducen una inconsistencia menor. Las dos rutas hacia CMP09 también dificultan seguir el flujo de vista previa porque sus rótulos no explican cuándo se usa cada una.",
      "l2_asr_coverage": 0.4464,
      "l2_unsupported_inference_rate": 0.1724,
      "l2_raw_json": "{\"scores\": {\"completeness\": {\"score\": 3, \"reasoning\": \"El diagrama omite el uso explícito de OCR y modelos de aprendizaje profundo en CMP07, el objetivo de conversión del 88 % de NFR-001 y el supuesto de reconocimiento de imágenes del 90 % de C-002. Tampoco representa los límites de latencia de NFR-002 y NFR-003, la concurrencia de NFR-004, ni las restricciones de base de datos relacional, servidor web y entorno de ejecución de C-008 a C-010. CMP11 representa la persistencia de FR-015, pero deja sin asignación clara la gestión de resultados y artefactos de DR-005. Para estimar la cobertura de ASR se evaluaron seis capacidades funcionales de impacto arquitectónico (FR-001–004 junto con FR-011, FR-005–007, FR-008–009, FR-010, FR-012–014 y FR-015) y 22 escenarios o restricciones de calidad (NFR-001–010, NFR-012, DR-006, C-001–004 y C-007–012). Se asignó 1 punto a nueve escenarios con una responsabilidad o un mecanismo explícito, 0.5 a siete con respuesta parcial y 0 a doce sin respuesta arquitectónica concreta.\"}, \"faithfulness\": {\"score\": 3, \"reasoning\": \"CMP03 convierte la compatibilidad con WebSocket de C-001 y la necesidad de vista previa en tiempo real de FR-013 en una decisión específica de protocolo y canal. Las flechas CMP01→CMP03, CMP03→CMP04 y CMP03→CMP09 agregan el intercambio de vista previa, la autenticación del canal y su encaminamiento sin evidencia directa para esa topología. CMP04 introduce hashes como tratamiento de contraseñas sin explicar cómo satisface el cifrado explícito de NFR-008 y DR-001. CMP02, CMP05 y CMP06 sí tienen respaldo directo en C-011, FR-008–009 y FR-010. La tasa cuenta cinco elementos con una afirmación material sin respaldo suficiente, sobre 29 elementos evaluados: 11 componentes y 18 relaciones.\"}, \"architectural_rationality\": {\"score\": 3, \"reasoning\": \"La separación entre presentación, interfaces, lógica de negocio y persistencia sigue la perspectiva separada de front-end y back-end. CMP06 y CMP09 delegan a CMP05 el control de permisos de NFR-009. Sin embargo, el flujo CMP07→CMP08 termina en la generación y deja sin mostrar cómo el LaTeX generado llega a CMP09 para la edición de FR-012 o se asocia al proyecto. HTTP/REST y WebSocket llegan al mismo coordinador de vista previa sin delimitar sus responsabilidades, y el diagrama no muestra cómo se aísla o controla el trabajo de reconocimiento y renderizado para atender simultáneamente la latencia de NFR-002–003 y la concurrencia de NFR-004.\"}, \"traceability\": {\"score\": 2, \"reasoning\": \"Los nueve identificadores easylatex-R001 a easylatex-R009 carecen de una definición verificable en el SRS. Sus fuentes FR, NFR, DR y C sí existen, y enlaces como CMP06 con FR-010 y CMP02 con C-011 son verificables. Sin embargo, C-011 se cita repetidamente para justificar interfaces internas aunque regula las externas. Las trazas de CMP03 citan FR-014 y NFR-007, que no justifican su función en la vista previa por WebSocket. Las 18 relaciones carecen de trazas propias, incluida CMP03→CMP04, y no hay enlaces a los objetivos de rendimiento y concurrencia de NFR-002–004.\"}, \"readability\": {\"score\": 4, \"reasoning\": \"Los cuatro paquetes y las flechas rotuladas permiten distinguir la interfaz web, las entradas al back-end y la persistencia. Las once notas repiten listas extensas de fuentes y dificultan distinguir la evidencia directa de las referencias generales. Los nombres de capas en inglés y las responsabilidades en español introducen una inconsistencia menor. Las dos rutas hacia CMP09 también dificultan seguir el flujo de vista previa porque sus rótulos no explican cuándo se usa cada una.\"}}, \"metrics\": {\"asr_coverage\": 0.4464, \"unsupported_inference_rate\": 0.1724}}",
      "l2_raw_response": "{\n  \"scores\": {\n    \"completeness\": {\n      \"score\": 3,\n      \"reasoning\": \"El diagrama omite el uso explícito de OCR y modelos de aprendizaje profundo en CMP07, el objetivo de conversión del 88 % de NFR-001 y el supuesto de reconocimiento de imágenes del 90 % de C-002. Tampoco representa los límites de latencia de NFR-002 y NFR-003, la concurrencia de NFR-004, ni las restricciones de base de datos relacional, servidor web y entorno de ejecución de C-008 a C-010. CMP11 representa la persistencia de FR-015, pero deja sin asignación clara la gestión de resultados y artefactos de DR-005. Para estimar la cobertura de ASR se evaluaron seis capacidades funcionales de impacto arquitectónico (FR-001–004 junto con FR-011, FR-005–007, FR-008–009, FR-010, FR-012–014 y FR-015) y 22 escenarios o restricciones de calidad (NFR-001–010, NFR-012, DR-006, C-001–004 y C-007–012). Se asignó 1 punto a nueve escenarios con una responsabilidad o un mecanismo explícito, 0.5 a siete con respuesta parcial y 0 a doce sin respuesta arquitectónica concreta.\"\n    },\n    \"faithfulness\": {\n      \"score\": 3,\n      \"reasoning\": \"CMP03 convierte la compatibilidad con WebSocket de C-001 y la necesidad de vista previa en tiempo real de FR-013 en una decisión específica de protocolo y canal. Las flechas CMP01→CMP03, CMP03→CMP04 y CMP03→CMP09 agregan el intercambio de vista previa, la autenticación del canal y su encaminamiento sin evidencia directa para esa topología. CMP04 introduce hashes como tratamiento de contraseñas sin explicar cómo satisface el cifrado explícito de NFR-008 y DR-001. CMP02, CMP05 y CMP06 sí tienen respaldo directo en C-011, FR-008–009 y FR-010. La tasa cuenta cinco elementos con una afirmación material sin respaldo suficiente, sobre 29 elementos evaluados: 11 componentes y 18 relaciones.\"\n    },\n    \"architectural_rationality\": {\n      \"score\": 3,\n      \"reasoning\": \"La separación entre presentación, interfaces, lógica de negocio y persistencia sigue la perspectiva separada de front-end y back-end. CMP06 y CMP09 delegan a CMP05 el control de permisos de NFR-009. Sin embargo, el flujo CMP07→CMP08 termina en la generación y deja sin mostrar cómo el LaTeX generado llega a CMP09 para la edición de FR-012 o se asocia al proyecto. HTTP/REST y WebSocket llegan al mismo coordinador de vista previa sin delimitar sus responsabilidades, y el diagrama no muestra cómo se aísla o controla el trabajo de reconocimiento y renderizado para atender simultáneamente la latencia de NFR-002–003 y la concurrencia de NFR-004.\"\n    },\n    \"traceability\": {\n      \"score\": 2,\n      \"reasoning\": \"Los nueve identificadores easylatex-R001 a easylatex-R009 carecen de una definición verificable en el SRS. Sus fuentes FR, NFR, DR y C sí existen, y enlaces como CMP06 con FR-010 y CMP02 con C-011 son verificables. Sin embargo, C-011 se cita repetidamente para justificar interfaces internas aunque regula las externas. Las trazas de CMP03 citan FR-014 y NFR-007, que no justifican su función en la vista previa por WebSocket. Las 18 relaciones carecen de trazas propias, incluida CMP03→CMP04, y no hay enlaces a los objetivos de rendimiento y concurrencia de NFR-002–004.\"\n    },\n    \"readability\": {\n      \"score\": 4,\n      \"reasoning\": \"Los cuatro paquetes y las flechas rotuladas permiten distinguir la interfaz web, las entradas al back-end y la persistencia. Las once notas repiten listas extensas de fuentes y dificultan distinguir la evidencia directa de las referencias generales. Los nombres de capas en inglés y las responsabilidades en español introducen una inconsistencia menor. Las dos rutas hacia CMP09 también dificultan seguir el flujo de vista previa porque sus rótulos no explican cuándo se usa cada una.\"\n    }\n  },\n  \"metrics\": {\n    \"asr_coverage\": 0.4464,\n    \"unsupported_inference_rate\": 0.1724\n  }\n}",
      "l2_normalized_json": "{\"scores\": {\"completeness\": {\"score\": 3, \"reasoning\": \"El diagrama omite el uso explícito de OCR y modelos de aprendizaje profundo en CMP07, el objetivo de conversión del 88 % de NFR-001 y el supuesto de reconocimiento de imágenes del 90 % de C-002. Tampoco representa los límites de latencia de NFR-002 y NFR-003, la concurrencia de NFR-004, ni las restricciones de base de datos relacional, servidor web y entorno de ejecución de C-008 a C-010. CMP11 representa la persistencia de FR-015, pero deja sin asignación clara la gestión de resultados y artefactos de DR-005. Para estimar la cobertura de ASR se evaluaron seis capacidades funcionales de impacto arquitectónico (FR-001–004 junto con FR-011, FR-005–007, FR-008–009, FR-010, FR-012–014 y FR-015) y 22 escenarios o restricciones de calidad (NFR-001–010, NFR-012, DR-006, C-001–004 y C-007–012). Se asignó 1 punto a nueve escenarios con una responsabilidad o un mecanismo explícito, 0.5 a siete con respuesta parcial y 0 a doce sin respuesta arquitectónica concreta.\"}, \"faithfulness\": {\"score\": 3, \"reasoning\": \"CMP03 convierte la compatibilidad con WebSocket de C-001 y la necesidad de vista previa en tiempo real de FR-013 en una decisión específica de protocolo y canal. Las flechas CMP01→CMP03, CMP03→CMP04 y CMP03→CMP09 agregan el intercambio de vista previa, la autenticación del canal y su encaminamiento sin evidencia directa para esa topología. CMP04 introduce hashes como tratamiento de contraseñas sin explicar cómo satisface el cifrado explícito de NFR-008 y DR-001. CMP02, CMP05 y CMP06 sí tienen respaldo directo en C-011, FR-008–009 y FR-010. La tasa cuenta cinco elementos con una afirmación material sin respaldo suficiente, sobre 29 elementos evaluados: 11 componentes y 18 relaciones.\"}, \"architectural_rationality\": {\"score\": 3, \"reasoning\": \"La separación entre presentación, interfaces, lógica de negocio y persistencia sigue la perspectiva separada de front-end y back-end. CMP06 y CMP09 delegan a CMP05 el control de permisos de NFR-009. Sin embargo, el flujo CMP07→CMP08 termina en la generación y deja sin mostrar cómo el LaTeX generado llega a CMP09 para la edición de FR-012 o se asocia al proyecto. HTTP/REST y WebSocket llegan al mismo coordinador de vista previa sin delimitar sus responsabilidades, y el diagrama no muestra cómo se aísla o controla el trabajo de reconocimiento y renderizado para atender simultáneamente la latencia de NFR-002–003 y la concurrencia de NFR-004.\"}, \"traceability\": {\"score\": 2, \"reasoning\": \"Los nueve identificadores easylatex-R001 a easylatex-R009 carecen de una definición verificable en el SRS. Sus fuentes FR, NFR, DR y C sí existen, y enlaces como CMP06 con FR-010 y CMP02 con C-011 son verificables. Sin embargo, C-011 se cita repetidamente para justificar interfaces internas aunque regula las externas. Las trazas de CMP03 citan FR-014 y NFR-007, que no justifican su función en la vista previa por WebSocket. Las 18 relaciones carecen de trazas propias, incluida CMP03→CMP04, y no hay enlaces a los objetivos de rendimiento y concurrencia de NFR-002–004.\"}, \"readability\": {\"score\": 4, \"reasoning\": \"Los cuatro paquetes y las flechas rotuladas permiten distinguir la interfaz web, las entradas al back-end y la persistencia. Las once notas repiten listas extensas de fuentes y dificultan distinguir la evidencia directa de las referencias generales. Los nombres de capas en inglés y las responsabilidades en español introducen una inconsistencia menor. Las dos rutas hacia CMP09 también dificultan seguir el flujo de vista previa porque sus rótulos no explican cuándo se usa cada una.\"}}, \"metrics\": {\"asr_coverage\": 0.4464, \"unsupported_inference_rate\": 0.1724}}",
      "l2_format_repaired": false,
      "l2_error": null,
      "l2_requirement_coverage": 1.0,
      "l2_requirement_coverage_percent": 100.0,
      "l2_requirement_coverage_status": "completed",
      "l2_requirement_coverage_error": null,
      "l2_requirement_coverage_version": "reqcov-main-responsibility-v1",
      "l2_requirement_count": 9,
      "l2_covered_requirement_count": 9,
      "l2_requirement_assessments_json": "[{\"req_id\": \"easylatex-R001\", \"main_responsibility\": \"Ingest handwritten inputs, images, spreadsheets, and PDFs, automatically parse supported files, and convert recognized formulas and tables to normalized LaTeX.\", \"covered\": 1, \"evidence\": [\"Ingerir entradas manuscritas, imágenes, hojas de cálculo y archivos PDF.\", \"Analizar automáticamente los formatos admitidos\", \"CMP07 --> CMP08 : conversión de fórmulas y tablas reconocidas a LaTeX normalizado\"], \"reason\": \"The import and recognition component accepts and parses the specified inputs, then passes recognized formulas and tables to the LaTeX generation component.\"}, {\"req_id\": \"easylatex-R002\", \"main_responsibility\": \"Manage user registration, authentication, password recovery, and account information, including credential validation and invalid-login feedback.\", \"covered\": 1, \"evidence\": [\"Gestionar el registro, la autenticación, la recuperación de contraseñas y la información de cuenta.\", \"Validar credenciales, informar de intentos de inicio de sesión inválidos\"], \"reason\": \"The identity and accounts component explicitly handles the account lifecycle, credential checks, and failed-login feedback.\"}, {\"req_id\": \"easylatex-R003\", \"main_responsibility\": \"Manage projects, collaboration groups, membership, and shared resources with role-based access for owners and collaborators.\", \"covered\": 1, \"evidence\": [\"Gestionar la creación y exploración de proyectos y grupos, la incorporación de usuarios, los miembros y los recursos compartidos.\", \"Verificar los permisos de propietarios y colaboradores mediante la interfaz interna de colaboración.\"], \"reason\": \"The projects and collaboration component manages projects, groups, and shared resources and checks permissions by role.\"}, {\"req_id\": \"easylatex-R004\", \"main_responsibility\": \"Manage a project version tree and support history lookup, branching, file editing, restoration, downloads, and version comments.\", \"covered\": 1, \"evidence\": [\"gestionar el árbol de versiones de cada proyecto, la consulta del historial, la creación de versiones hijas, la edición de archivos, la restauración, la descarga y los comentarios.\", \"CMP06 --> CMP11 : persistencia y consulta del árbol de versiones, rutas de archivos y comentarios\"], \"reason\": \"The version control component owns the project version tree and its operations and uses the persistence component to store and retrieve version history.\"}, {\"req_id\": \"easylatex-R005\", \"main_responsibility\": \"Support LaTeX editing, real-time rendered previews, and export to PDF, LaTeX source, PNG, or JPEG, with compatibility for mainstream LaTeX workflows.\", \"covered\": 1, \"evidence\": [\"Aplicar cambios al código LaTeX en el espacio de trabajo, coordinar la vista previa en tiempo real y gestionar la exportación como código fuente LaTeX, PDF, PNG o JPEG.\", \"CMP09 --> CMP10 : renderizado de vista previa y artefactos de exportación\", \"código LaTeX normalizado y compatible con los flujos habituales de LaTeX.\"], \"reason\": \"The editing and output component coordinates preview rendering and export, and the generation component produces LaTeX for standard workflows.\"}, {\"req_id\": \"easylatex-R006\", \"main_responsibility\": \"Persist and retrieve account, group, project, version, file, workspace, edit-time, and comment data under database schema constraints.\", \"covered\": 1, \"evidence\": [\"persistir y recuperar usuarios, grupos, proyectos, versiones, rutas de archivos, contenido analizado, espacios de trabajo, tiempos de edición y comentarios conforme a las restricciones del esquema.\"], \"reason\": \"The persistence component explicitly owns storage and retrieval for the required data under schema constraints.\"}, {\"req_id\": \"easylatex-R007\", \"main_responsibility\": \"Provide the main workflows in modern browsers and support real-time interaction through WebSocket.\", \"covered\": 1, \"evidence\": [\"Ofrecer en navegadores modernos los flujos de cuentas, proyectos, colaboración, importación, edición, vista previa, exportación e historial.\", \"CMP01 --> CMP03 : intercambio de solicitudes y actualizaciones de vista previa por WebSocket\"], \"reason\": \"The web interface is assigned the main browser workflows and uses a WebSocket channel for real-time preview updates.\"}, {\"req_id\": \"easylatex-R008\", \"main_responsibility\": \"Expose external HTTP/REST operations and define internal interfaces for verification, storage, recognition, LaTeX generation, rendering, collaboration, and version control.\", \"covered\": 1, \"evidence\": [\"component \\\"API HTTP/REST\\\" as CMP02\", \"Exponer operaciones de usuarios, proyectos, archivos, colaboración, vista previa, versiones y comentarios.\", \"interfaz interna de verificación de identidad\", \"interfaz interna de almacenamiento\", \"interfaz interna de reconocimiento de fórmulas y tablas\", \"interfaz interna de generación\", \"interfaz interna de renderizado\", \"interfaz interna de colaboración\", \"interfaz interna de control de versiones\"], \"reason\": \"The HTTP/REST component exposes the external operations, and the corresponding service components declare the internal interfaces.\"}, {\"req_id\": \"easylatex-R009\", \"main_responsibility\": \"Protect sensitive data and defend relevant web inputs against SQL injection, XSS, and CSRF.\", \"covered\": 1, \"evidence\": [\"Usar consultas parametrizadas y proteger mediante cifrado los datos sensibles que lo requieran.\", \"Mostrar contenido de usuario con codificación segura\", \"Validar las entradas web, aplicar protección contra CSRF donde corresponda\", \"proteger las contraseñas mediante hashes\"], \"reason\": \"The view assigns encryption and parameterized queries to persistence, safe output encoding to the web interface, input validation and CSRF protection to the API, and password hashing to identity management.\"}]",
      "l2_requirement_coverage_raw_response": "{\n  \"requirement_assessments\": [\n    {\n      \"req_id\": \"easylatex-R001\",\n      \"main_responsibility\": \"Ingest handwritten inputs, images, spreadsheets, and PDFs, automatically parse supported files, and convert recognized formulas and tables to normalized LaTeX.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Ingerir entradas manuscritas, imágenes, hojas de cálculo y archivos PDF.\",\n        \"Analizar automáticamente los formatos admitidos\",\n        \"CMP07 --> CMP08 : conversión de fórmulas y tablas reconocidas a LaTeX normalizado\"\n      ],\n      \"reason\": \"The import and recognition component accepts and parses the specified inputs, then passes recognized formulas and tables to the LaTeX generation component.\"\n    },\n    {\n      \"req_id\": \"easylatex-R002\",\n      \"main_responsibility\": \"Manage user registration, authentication, password recovery, and account information, including credential validation and invalid-login feedback.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Gestionar el registro, la autenticación, la recuperación de contraseñas y la información de cuenta.\",\n        \"Validar credenciales, informar de intentos de inicio de sesión inválidos\"\n      ],\n      \"reason\": \"The identity and accounts component explicitly handles the account lifecycle, credential checks, and failed-login feedback.\"\n    },\n    {\n      \"req_id\": \"easylatex-R003\",\n      \"main_responsibility\": \"Manage projects, collaboration groups, membership, and shared resources with role-based access for owners and collaborators.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Gestionar la creación y exploración de proyectos y grupos, la incorporación de usuarios, los miembros y los recursos compartidos.\",\n        \"Verificar los permisos de propietarios y colaboradores mediante la interfaz interna de colaboración.\"\n      ],\n      \"reason\": \"The projects and collaboration component manages projects, groups, and shared resources and checks permissions by role.\"\n    },\n    {\n      \"req_id\": \"easylatex-R004\",\n      \"main_responsibility\": \"Manage a project version tree and support history lookup, branching, file editing, restoration, downloads, and version comments.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"gestionar el árbol de versiones de cada proyecto, la consulta del historial, la creación de versiones hijas, la edición de archivos, la restauración, la descarga y los comentarios.\",\n        \"CMP06 --> CMP11 : persistencia y consulta del árbol de versiones, rutas de archivos y comentarios\"\n      ],\n      \"reason\": \"The version control component owns the project version tree and its operations and uses the persistence component to store and retrieve version history.\"\n    },\n    {\n      \"req_id\": \"easylatex-R005\",\n      \"main_responsibility\": \"Support LaTeX editing, real-time rendered previews, and export to PDF, LaTeX source, PNG, or JPEG, with compatibility for mainstream LaTeX workflows.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Aplicar cambios al código LaTeX en el espacio de trabajo, coordinar la vista previa en tiempo real y gestionar la exportación como código fuente LaTeX, PDF, PNG o JPEG.\",\n        \"CMP09 --> CMP10 : renderizado de vista previa y artefactos de exportación\",\n        \"código LaTeX normalizado y compatible con los flujos habituales de LaTeX.\"\n      ],\n      \"reason\": \"The editing and output component coordinates preview rendering and export, and the generation component produces LaTeX for standard workflows.\"\n    },\n    {\n      \"req_id\": \"easylatex-R006\",\n      \"main_responsibility\": \"Persist and retrieve account, group, project, version, file, workspace, edit-time, and comment data under database schema constraints.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"persistir y recuperar usuarios, grupos, proyectos, versiones, rutas de archivos, contenido analizado, espacios de trabajo, tiempos de edición y comentarios conforme a las restricciones del esquema.\"\n      ],\n      \"reason\": \"The persistence component explicitly owns storage and retrieval for the required data under schema constraints.\"\n    },\n    {\n      \"req_id\": \"easylatex-R007\",\n      \"main_responsibility\": \"Provide the main workflows in modern browsers and support real-time interaction through WebSocket.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Ofrecer en navegadores modernos los flujos de cuentas, proyectos, colaboración, importación, edición, vista previa, exportación e historial.\",\n        \"CMP01 --> CMP03 : intercambio de solicitudes y actualizaciones de vista previa por WebSocket\"\n      ],\n      \"reason\": \"The web interface is assigned the main browser workflows and uses a WebSocket channel for real-time preview updates.\"\n    },\n    {\n      \"req_id\": \"easylatex-R008\",\n      \"main_responsibility\": \"Expose external HTTP/REST operations and define internal interfaces for verification, storage, recognition, LaTeX generation, rendering, collaboration, and version control.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"API HTTP/REST\\\" as CMP02\",\n        \"Exponer operaciones de usuarios, proyectos, archivos, colaboración, vista previa, versiones y comentarios.\",\n        \"interfaz interna de verificación de identidad\",\n        \"interfaz interna de almacenamiento\",\n        \"interfaz interna de reconocimiento de fórmulas y tablas\",\n        \"interfaz interna de generación\",\n        \"interfaz interna de renderizado\",\n        \"interfaz interna de colaboración\",\n        \"interfaz interna de control de versiones\"\n      ],\n      \"reason\": \"The HTTP/REST component exposes the external operations, and the corresponding service components declare the internal interfaces.\"\n    },\n    {\n      \"req_id\": \"easylatex-R009\",\n      \"main_responsibility\": \"Protect sensitive data and defend relevant web inputs against SQL injection, XSS, and CSRF.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Usar consultas parametrizadas y proteger mediante cifrado los datos sensibles que lo requieran.\",\n        \"Mostrar contenido de usuario con codificación segura\",\n        \"Validar las entradas web, aplicar protección contra CSRF donde corresponda\",\n        \"proteger las contraseñas mediante hashes\"\n      ],\n      \"reason\": \"The view assigns encryption and parameterized queries to persistence, safe output encoding to the web interface, input validation and CSRF protection to the API, and password hashing to identity management.\"\n    }\n  ]\n}",
      "l2_input_signature": "ed28d3a10c72b8330817a76c625da862270580d807d31a2839a3efb34e288a08",
      "judge_metadata": {
        "transport": "codex-cli",
        "auth": "chatgpt",
        "model": "gpt-6.2-sol",
        "reasoning_effort": "medium"
      }
    }
  },
  "hashes": {
    "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/R2ABench/Dataset/E-R2A/Python/easylatex/req_final.jsonl": "f4abd7c05270cde540dc25b0953475acb93c990573914ddd5b7a4092fc54b050",
    "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/R2ABench/Dataset/E-R2A/Python/easylatex/AD/ad.puml": "215df2ed3b4eef7a0a44390113c6e52c1309972e98bb35250d289ec549dd6901",
    "experimentos/contexto_jsonl_codex_v1/salidas/Python/easylatex/3_modelo_validado.json": "6b8ad96fa7e2548e4f5b721b36e4a8ccf01700185c385af7097548825d1c06a7",
    "experimentos/contexto_jsonl_codex_v1/salidas/Python/easylatex/4_codigo_final.puml": "cc0413fb6265a80a8ec37409dcc17701780e91943ef62d34fc5b3473409a79a3",
    "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/R2ABench/Dataset/E-R2A/Python/easylatex/checked_srs.md": "df2ca16ee6fa87977bb27f988f2c7ed537c987f09879f18b527376e7efeaf9fa"
  }
}
```


## Tabla comparativa

| # | Lenguaje | Proyecto | Estado operativo | \|R\| entrada | \|R_A\| | \|C\| | \|K\| | Cobertura(R_A) | Revisión estructural | Render SVG | Nodos GT | Relaciones GT | \|C\|/Nodos GT | \|K\|/Rel. GT |
|---:|---|---|---|---:|---:|---:|---:|---:|:---:|:---:|---:|---:|---:|---:|
| 1 | Python | easylatex | F3 aceptado | 9 | 9 | 11 | 18 | 100.0 % | Conforme | Satisfactorio | 22 | 3 | 0.50 | 6.00 |
| | | **Promedio** | | 9 | 9 | 11 | 18 | 100.0 % | | | 22 | 3 | 0.50 | 6.00 |

## Evaluación R2ABench

L1 jerárquico usa proporciones de 0 a 1. Las cinco dimensiones de L2 usan escala de 1 a 5. ReqCov se informa en porcentaje.

| Proyecto | L1 | Precisión | Recall | F1 | L2 | Completitud | Fidelidad al SRS | Racionalidad | Trazabilidad | Legibilidad | ReqCov % |
|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|
| Python/easylatex | passed | 0.222 | 0.333 | 0.267 | passed | 3 | 3 | 3 | 2 | 4 | 100.0 |

## Estadísticas descriptivas

| Métrica | n | Media | Mediana | Mín. | Máx. |
|---|---:|---:|---:|---:|---:|
| \|R_A\| (requisitos del modelo) | 1 | 9.0 | 9.0 | 9.0 | 9.0 |
| \|C\| (componentes generados) | 1 | 11.0 | 11.0 | 11.0 | 11.0 |
| \|K\| (conectores generados) | 1 | 18.0 | 18.0 | 18.0 | 18.0 |
| Cobertura(R_A) % | 1 | 100.0 | 100.0 | 100.0 | 100.0 |
| Nodos GT | 1 | 22.0 | 22.0 | 22.0 | 22.0 |
| Relaciones GT | 1 | 3.0 | 3.0 | 3.0 | 3.0 |
| \|C\| / Nodos GT | 1 | 0.50 | 0.50 | 0.50 | 0.50 |
| \|K\| / Relaciones GT | 1 | 6.00 | 6.00 | 6.00 | 6.00 |

## Desglose del Ground Truth (`AD/ad.puml`)

| Proyecto | `rectangle` | `component` | `database` | `package` | `node` | `interface` | **Nodos** | `-->` | `..>` | `--` | `..` | **Relaciones** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| easylatex | 6 | 13 | 3 | 0 | 0 | 0 | **22** | 3 | 0 | 0 | 0 | **3** |
| **Promedio** | 6.0 | 13.0 | 3.0 | 0.0 | 0.0 | 0.0 | 22.0 | 3.0 | 0.0 | 0.0 | 0.0 | 3.0 |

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
