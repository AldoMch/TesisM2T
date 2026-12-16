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
| Python/prompthub | passed | passed | passed | passed | passed | passed | passed | passed | passed |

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

#### Python/prompthub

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
      "CMP_12": "CMP12"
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
        "/tmp/tesis_m2t_y7xmdtrd/candidate.puml"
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
      "duration_seconds": 1.2552510859995891
    },
    "render": {
      "command": [
        "/usr/bin/plantuml",
        "-charset",
        "UTF-8",
        "-tsvg",
        "/tmp/tesis_m2t_y7xmdtrd/candidate.puml"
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
      "duration_seconds": 3.3388358599995627,
      "artifact_sha256": "b31d8ad1ba54c21d7319a7fe1893b29950e5ee83d0d0b7c7395a76a35383ed56",
      "artifact": "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/fase5/resultados/contexto_jsonl_codex_e_r2a/proyectos/Python/prompthub/evidencias_fase5/Python_prompthub_2026-12-01_19-44-05_549009.svg"
    }
  },
  "l1": {
    "status": "passed",
    "metric_variant": "l1-hierarchy-offline-v1",
    "metrics": {
      "l1_metric_version": "l1-hierarchy-offline-v1",
      "l1_status": "completed",
      "l1_reference_node_count": 51,
      "l1_predicted_node_count": 12,
      "l1_reference_edge_count": 5,
      "l1_predicted_edge_count": 15,
      "l1_node_coverage": 0.156863,
      "l1_gen_precision": 0.833333,
      "l1_edge_precision": 0.333333,
      "l1_edge_recall": 0.2,
      "l1_edge_f1": 0.25,
      "l1_boundary_accuracy": 0.444444,
      "l1_matched_group_count": 9,
      "l1_structural_similarity": 35.869565,
      "l1_structural_discrepancy": 59,
      "l1_structural_denominator": 92,
      "l1_unmatched_reference_node_count": 37,
      "l1_unmatched_predicted_node_count": 3,
      "l1_matched_node_count": 9,
      "l1_layer_disagreement_count": 5,
      "l1_unmatched_reference_edge_count": 4,
      "l1_unmatched_predicted_edge_count": 10,
      "l1_comparable_reference_edge_count": 5,
      "l1_comparable_predicted_edge_count": 15,
      "l1_covered_reference_edge_count": 1,
      "l1_supported_predicted_edge_count": 5,
      "l1_excluded_internal_reference_edge_count": 0,
      "l1_excluded_internal_predicted_edge_count": 0,
      "l1_reference_grouping_node_count": 0,
      "l1_reference_container_edge_count": 0,
      "l1_reference_undirected_edge_count": 0,
      "l1_reference_duplicate_edge_count": 0,
      "l1_reference_layout_edge_count": 0,
      "l1_predicted_grouping_node_count": 3,
      "l1_predicted_container_edge_count": 0,
      "l1_predicted_undirected_edge_count": 0,
      "l1_predicted_duplicate_edge_count": 0,
      "l1_predicted_layout_edge_count": 0,
      "l1_alignment_metric_version": "l1-correspondence-v2",
      "l1_reference_graph_node_count": 51,
      "l1_reference_unanchored_edge_count": 3,
      "l1_reference_included_container_edge_count": 0,
      "l1_predicted_graph_node_count": 15,
      "l1_predicted_unanchored_edge_count": 4,
      "l1_predicted_included_container_edge_count": 0,
      "l1_god_ratio": 0.0
    },
    "edge_audit": {
      "precision": 0.3333333333333333,
      "recall": 0.2,
      "f1": 0.25,
      "reference_edges": [
        [
          "Global::Frontend / Client Layer",
          "Service / Backend Layer::Business Services"
        ],
        [
          "Global::Service / Backend Layer",
          "Infrastructure::Docker Deployment"
        ],
        [
          "Service / Backend Layer::Business Services",
          "Service / Backend Layer::Recommendation Algorithms"
        ],
        [
          "Service / Backend Layer::Recommendation Algorithms",
          "Service / Backend Layer::Backend Framework: Django"
        ],
        [
          "Service / Backend Layer::Recommendation Algorithms",
          "Service / Backend Layer::SQLite Database"
        ]
      ],
      "predicted_edges": [
        [
          "application::Administración",
          "business::Comentarios y respuestas"
        ],
        [
          "application::Administración",
          "business::Cuentas y sesiones"
        ],
        [
          "application::Administración",
          "business::Obras y revisión"
        ],
        [
          "business::Catálogo de obras",
          "business::Obras y revisión"
        ],
        [
          "business::Catálogo de obras",
          "business::Perfiles y actividad"
        ],
        [
          "business::Comentarios y respuestas",
          "business::Notificaciones"
        ],
        [
          "business::Cuentas y sesiones",
          "security::Protección de datos sensibles"
        ],
        [
          "business::Favoritos y categorías",
          "business::Catálogo de obras"
        ],
        [
          "business::Obras y revisión",
          "business::Notificaciones"
        ],
        [
          "business::Perfiles y actividad",
          "business::Obras y revisión"
        ],
        [
          "business::Recomendaciones",
          "business::Catálogo de obras"
        ],
        [
          "business::Recomendaciones",
          "business::Perfiles y actividad"
        ],
        [
          "security::Control de acceso web",
          "application::Administración"
        ],
        [
          "security::Control de acceso web",
          "business::Catálogo de obras"
        ],
        [
          "security::Control de acceso web",
          "business::Cuentas y sesiones"
        ]
      ],
      "covered_reference_edges": [
        [
          "Global::Frontend / Client Layer",
          "Service / Backend Layer::Business Services"
        ]
      ],
      "supported_predicted_edges": [
        [
          "application::Administración",
          "business::Cuentas y sesiones"
        ],
        [
          "application::Administración",
          "business::Obras y revisión"
        ],
        [
          "business::Catálogo de obras",
          "business::Obras y revisión"
        ],
        [
          "business::Comentarios y respuestas",
          "business::Notificaciones"
        ],
        [
          "business::Perfiles y actividad",
          "business::Obras y revisión"
        ]
      ],
      "unmatched_reference_edges": [
        [
          "Global::Service / Backend Layer",
          "Infrastructure::Docker Deployment"
        ],
        [
          "Service / Backend Layer::Business Services",
          "Service / Backend Layer::Recommendation Algorithms"
        ],
        [
          "Service / Backend Layer::Recommendation Algorithms",
          "Service / Backend Layer::Backend Framework: Django"
        ],
        [
          "Service / Backend Layer::Recommendation Algorithms",
          "Service / Backend Layer::SQLite Database"
        ]
      ],
      "unmatched_predicted_edges": [
        [
          "application::Administración",
          "business::Comentarios y respuestas"
        ],
        [
          "business::Catálogo de obras",
          "business::Perfiles y actividad"
        ],
        [
          "business::Cuentas y sesiones",
          "security::Protección de datos sensibles"
        ],
        [
          "business::Favoritos y categorías",
          "business::Catálogo de obras"
        ],
        [
          "business::Obras y revisión",
          "business::Notificaciones"
        ],
        [
          "business::Recomendaciones",
          "business::Catálogo de obras"
        ],
        [
          "business::Recomendaciones",
          "business::Perfiles y actividad"
        ],
        [
          "security::Control de acceso web",
          "application::Administración"
        ],
        [
          "security::Control de acceso web",
          "business::Catálogo de obras"
        ],
        [
          "security::Control de acceso web",
          "business::Cuentas y sesiones"
        ]
      ],
      "internal_reference_edges": [],
      "internal_predicted_edges": [],
      "reference_witnesses": [
        {
          "edge_index": 0,
          "counterpart_index": 1,
          "source_group": 0,
          "target_group": 3
        }
      ],
      "predicted_witnesses": [
        {
          "edge_index": 1,
          "counterpart_index": 0,
          "source_group": 0,
          "target_group": 3
        },
        {
          "edge_index": 2,
          "counterpart_index": 0,
          "source_group": 0,
          "target_group": 6
        },
        {
          "edge_index": 3,
          "counterpart_index": 0,
          "source_group": 1,
          "target_group": 6
        },
        {
          "edge_index": 5,
          "counterpart_index": 0,
          "source_group": 2,
          "target_group": 5
        },
        {
          "edge_index": 9,
          "counterpart_index": 0,
          "source_group": 7,
          "target_group": 6
        }
      ],
      "reference_endpoint_anchors": {
        "Frontend / Client Layer::Admin System": [
          0
        ],
        "Frontend / Client Layer::Admin System::Admin Login": [],
        "Frontend / Client Layer::Admin System::Audit / Review Works": [],
        "Frontend / Client Layer::Admin System::View User List": [],
        "Frontend / Client Layer::Admin System::View Works List": [],
        "Frontend / Client Layer::Collection System": [
          4
        ],
        "Frontend / Client Layer::Collection System::Add Collection": [],
        "Frontend / Client Layer::Collection System::Collection Category": [],
        "Frontend / Client Layer::Collection System::Edit Collection": [],
        "Frontend / Client Layer::Collection System::Query Collection": [],
        "Frontend / Client Layer::Comment System": [
          2
        ],
        "Frontend / Client Layer::Comment System::Comment on Works": [],
        "Frontend / Client Layer::Comment System::Delete Comment": [],
        "Frontend / Client Layer::Comment System::Delete Reply": [],
        "Frontend / Client Layer::Comment System::Reply to Comment": [],
        "Frontend / Client Layer::Display System": [
          1
        ],
        "Frontend / Client Layer::Display System::Query Upload Progress": [],
        "Frontend / Client Layer::Display System::Query Works": [
          1
        ],
        "Frontend / Client Layer::Display System::Upload Works": [],
        "Frontend / Client Layer::Display System::View Works": [
          1
        ],
        "Frontend / Client Layer::Notification System": [],
        "Frontend / Client Layer::Notification System::Audit Notification": [],
        "Frontend / Client Layer::Notification System::Comment Notification": [],
        "Frontend / Client Layer::Notification System::Private Message - TBD": [],
        "Frontend / Client Layer::Notification System::Reply Notification": [],
        "Frontend / Client Layer::Recommendation System": [],
        "Frontend / Client Layer::Recommendation System::Close Recommendations": [],
        "Frontend / Client Layer::Recommendation System::Hot Recommendations": [],
        "Frontend / Client Layer::Recommendation System::Personalized Recommendations": [],
        "Frontend / Client Layer::User System": [
          7
        ],
        "Frontend / Client Layer::User System::Browse History": [
          7
        ],
        "Frontend / Client Layer::User System::Follow Others": [
          7
        ],
        "Frontend / Client Layer::User System::User Login": [],
        "Frontend / Client Layer::User System::View Home Page": [
          7
        ],
        "Global::Frontend / Client Layer": [
          0,
          1,
          2,
          4,
          7
        ],
        "Global::Infrastructure": [],
        "Global::Service / Backend Layer": [
          3,
          5,
          6,
          8
        ],
        "Infrastructure::Docker Deployment": [],
        "Service / Backend Layer::Backend Framework: Django": [],
        "Service / Backend Layer::Business Services": [
          3,
          5,
          6
        ],
        "Service / Backend Layer::Business Services::Account Service": [
          3
        ],
        "Service / Backend Layer::Business Services::Audit Service": [
          6
        ],
        "Service / Backend Layer::Business Services::Authentication Service": [
          3
        ],
        "Service / Backend Layer::Business Services::Notification Service": [
          5
        ],
        "Service / Backend Layer::Business Services::Resource Service": [],
        "Service / Backend Layer::Business Services::Works Service": [
          6
        ],
        "Service / Backend Layer::Recommendation Algorithms": [
          8
        ],
        "Service / Backend Layer::Recommendation Algorithms::Content Heat / Popularity Based": [],
        "Service / Backend Layer::Recommendation Algorithms::Social Relation Based": [],
        "Service / Backend Layer::Recommendation Algorithms::User Collection / History Based": [],
        "Service / Backend Layer::SQLite Database": []
      },
      "predicted_endpoint_anchors": {
        "Global::application": [
          0
        ],
        "Global::business": [
          1,
          2,
          3,
          4,
          5,
          6,
          7,
          8
        ],
        "Global::security": [],
        "application::Administración": [
          0
        ],
        "business::Catálogo de obras": [
          1
        ],
        "business::Comentarios y respuestas": [
          2
        ],
        "business::Cuentas y sesiones": [
          3
        ],
        "business::Favoritos y categorías": [
          4
        ],
        "business::Notificaciones": [
          5
        ],
        "business::Obras y revisión": [
          6
        ],
        "business::Perfiles y actividad": [
          7
        ],
        "business::Recomendaciones": [
          8
        ],
        "security::Control de acceso web": [],
        "security::Protección de datos sensibles": [],
        "security::Verificación de dependencias": []
      },
      "reference_unanchored_edges": [
        [
          "Global::Service / Backend Layer",
          "Infrastructure::Docker Deployment"
        ],
        [
          "Service / Backend Layer::Recommendation Algorithms",
          "Service / Backend Layer::Backend Framework: Django"
        ],
        [
          "Service / Backend Layer::Recommendation Algorithms",
          "Service / Backend Layer::SQLite Database"
        ]
      ],
      "predicted_unanchored_edges": [
        [
          "business::Cuentas y sesiones",
          "security::Protección de datos sensibles"
        ],
        [
          "security::Control de acceso web",
          "application::Administración"
        ],
        [
          "security::Control de acceso web",
          "business::Catálogo de obras"
        ],
        [
          "security::Control de acceso web",
          "business::Cuentas y sesiones"
        ]
      ]
    },
    "alignment_source": "judge",
    "alignment_file": "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/fase5/resultados/contexto_jsonl_codex_e_r2a/proyectos/Python/prompthub/evidencias_benchmark/l1-b0d644c6612210138d6f19ec72295f16f0c4236d0a6ec0bea770feaddb6eda9a.json",
    "alignment_provenance": {
      "fingerprint": "37dc77cf627a13af00a8a36d9377eb6d8aa0783aa81cbef12af8c9c9857cc676",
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
    "alignment_data_sha256": "493635971b76999b0736fd264fd7b2fc17290ecee58541a701e1f928927a8b03"
  },
  "l2": {
    "status": "passed",
    "model": "gpt-6.2-sol",
    "source": "judge",
    "evidence_file": "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/fase5/resultados/contexto_jsonl_codex_e_r2a/proyectos/Python/prompthub/evidencias_benchmark/l2-198de6692c639159d86106b1b32798f7eb8e08fb11609c767423bae10eceeba2.json",
    "metrics": {
      "l2_status": "completed",
      "l2_completeness_score": 2,
      "l2_completeness_reasoning": "Faltan el front end Vue/JQuery (C-004), el back end con Django (C-005), el módulo de soporte algorítmico con su pila (C-006), la persistencia SQLite (C-007) y el entorno Ubuntu/Docker (C-013). Tampoco se representan el límite de concurrencia (C-003), los objetivos de latencia (NFR-001 y NFR-002), la recuperación y las copias externas (NFR-004 a NFR-008), ni el respaldo de logs (NFR-016 y DR-014). Cuentas y sesiones menciona el registro y la recuperación, pero omite el envío de códigos por correo de FR-001 y FR-005. La vista sí cubre las principales funciones de negocio. La cobertura ASR cuenta los drivers con un mecanismo arquitectónico explícito: 2 de los 28 drivers de calidad y restricciones técnicas considerados (NFR-001 a NFR-013, NFR-016 a NFR-019 y C-003 a C-013), correspondientes a NFR-009 y NFR-011, más 4 de 6 escenarios funcionales transversales: administración autenticada, revisión de obras, visibilidad de favoritos y notificaciones por eventos. La verificación por correo y la personalización condicionada quedan parciales.",
      "l2_faithfulness_score": 3,
      "l2_faithfulness_reasoning": "DR-011 exige guardar el historial, pero no asigna al catálogo la responsabilidad directa de registrar la navegación. DR-008, DR-009 y FR-038 respaldan la consulta de favoritos, pero no identifican al catálogo como su proveedor. FR-047, FR-048 y DR-012 tampoco establecen que Recomendaciones deba consultar al catálogo para obtener obras candidatas. Son tres dependencias plausibles cuya asignación concreta queda sin sustento explícito. Los eventos de Obras y revisión y de Comentarios y respuestas hacia Notificaciones sí se desprenden de FR-050. La tasa usa como denominador los 12 componentes y las 15 relaciones del diagrama, con 3 relaciones sin respaldo suficiente.",
      "l2_architectural_rationality_score": 2,
      "l2_architectural_rationality_reasoning": "La división entre application, business y security deja sin representar la separación requerida entre front end, back end y soporte algorítmico, y coloca Recomendaciones dentro de business sin delimitar dónde se ejecuta el algoritmo de FR-048 y C-006. Control de acceso web solo muestra rutas hacia sesiones, administración y catálogo. Queda sin explicar cómo protege las operaciones de escritura de obras, favoritos y comentarios exigidas por NFR-009. Protección de datos sensibles solo recibe una dependencia desde Cuentas y sesiones, por lo que tampoco queda claro dónde se aplica la revalidación de todos los datos requerida por NFR-013. Los flujos de revisión y comentarios hacia Notificaciones sí separan la producción del evento de su consumo, conforme a FR-050.",
      "l2_traceability_score": 2,
      "l2_traceability_reasoning": "Los diez identificadores prompthub-R001 a prompthub-R010 carecen de definición en el SRS entregado. Las fuentes FR, DR y NFR citadas existen, pero varias se adjuntan a componentes cuyas responsabilidades no respaldan. Por ejemplo, Obras y revisión cita FR-012 a FR-015 sobre seguimientos, y Verificación de dependencias cita NFR-012 sobre cifrado. Las flechas carecen de trazas propias, incluso cuando existe una fuente directa como FR-050 para los eventos hacia Notificaciones. Algunas asociaciones individuales sí se pueden verificar, como FR-047 a FR-049 y DR-012 en Recomendaciones.",
      "l2_readability_score": 3,
      "l2_readability_reasoning": "Las notas extensas repiten bloques de identificadores en varios componentes, lo que dificulta distinguir la evidencia de cada responsabilidad. La mezcla de paquetes en inglés con componentes en español y etiquetas de flecha con guiones bajos añade ruido. El paquete application contiene únicamente Administración, mientras business reúne capacidades de usuario, revisión y recomendación, por lo que la agrupación puede confundirse con la estructura modular del SRS. Los nombres de los componentes y la dirección de las flechas permiten seguir flujos concretos como el de los eventos de revisión hacia Notificaciones.",
      "l2_asr_coverage": 0.1765,
      "l2_unsupported_inference_rate": 0.1111,
      "l2_raw_json": "{\"scores\": {\"completeness\": {\"score\": 2, \"reasoning\": \"Faltan el front end Vue/JQuery (C-004), el back end con Django (C-005), el módulo de soporte algorítmico con su pila (C-006), la persistencia SQLite (C-007) y el entorno Ubuntu/Docker (C-013). Tampoco se representan el límite de concurrencia (C-003), los objetivos de latencia (NFR-001 y NFR-002), la recuperación y las copias externas (NFR-004 a NFR-008), ni el respaldo de logs (NFR-016 y DR-014). Cuentas y sesiones menciona el registro y la recuperación, pero omite el envío de códigos por correo de FR-001 y FR-005. La vista sí cubre las principales funciones de negocio. La cobertura ASR cuenta los drivers con un mecanismo arquitectónico explícito: 2 de los 28 drivers de calidad y restricciones técnicas considerados (NFR-001 a NFR-013, NFR-016 a NFR-019 y C-003 a C-013), correspondientes a NFR-009 y NFR-011, más 4 de 6 escenarios funcionales transversales: administración autenticada, revisión de obras, visibilidad de favoritos y notificaciones por eventos. La verificación por correo y la personalización condicionada quedan parciales.\"}, \"faithfulness\": {\"score\": 3, \"reasoning\": \"DR-011 exige guardar el historial, pero no asigna al catálogo la responsabilidad directa de registrar la navegación. DR-008, DR-009 y FR-038 respaldan la consulta de favoritos, pero no identifican al catálogo como su proveedor. FR-047, FR-048 y DR-012 tampoco establecen que Recomendaciones deba consultar al catálogo para obtener obras candidatas. Son tres dependencias plausibles cuya asignación concreta queda sin sustento explícito. Los eventos de Obras y revisión y de Comentarios y respuestas hacia Notificaciones sí se desprenden de FR-050. La tasa usa como denominador los 12 componentes y las 15 relaciones del diagrama, con 3 relaciones sin respaldo suficiente.\"}, \"architectural_rationality\": {\"score\": 2, \"reasoning\": \"La división entre application, business y security deja sin representar la separación requerida entre front end, back end y soporte algorítmico, y coloca Recomendaciones dentro de business sin delimitar dónde se ejecuta el algoritmo de FR-048 y C-006. Control de acceso web solo muestra rutas hacia sesiones, administración y catálogo. Queda sin explicar cómo protege las operaciones de escritura de obras, favoritos y comentarios exigidas por NFR-009. Protección de datos sensibles solo recibe una dependencia desde Cuentas y sesiones, por lo que tampoco queda claro dónde se aplica la revalidación de todos los datos requerida por NFR-013. Los flujos de revisión y comentarios hacia Notificaciones sí separan la producción del evento de su consumo, conforme a FR-050.\"}, \"traceability\": {\"score\": 2, \"reasoning\": \"Los diez identificadores prompthub-R001 a prompthub-R010 carecen de definición en el SRS entregado. Las fuentes FR, DR y NFR citadas existen, pero varias se adjuntan a componentes cuyas responsabilidades no respaldan. Por ejemplo, Obras y revisión cita FR-012 a FR-015 sobre seguimientos, y Verificación de dependencias cita NFR-012 sobre cifrado. Las flechas carecen de trazas propias, incluso cuando existe una fuente directa como FR-050 para los eventos hacia Notificaciones. Algunas asociaciones individuales sí se pueden verificar, como FR-047 a FR-049 y DR-012 en Recomendaciones.\"}, \"readability\": {\"score\": 3, \"reasoning\": \"Las notas extensas repiten bloques de identificadores en varios componentes, lo que dificulta distinguir la evidencia de cada responsabilidad. La mezcla de paquetes en inglés con componentes en español y etiquetas de flecha con guiones bajos añade ruido. El paquete application contiene únicamente Administración, mientras business reúne capacidades de usuario, revisión y recomendación, por lo que la agrupación puede confundirse con la estructura modular del SRS. Los nombres de los componentes y la dirección de las flechas permiten seguir flujos concretos como el de los eventos de revisión hacia Notificaciones.\"}}, \"metrics\": {\"asr_coverage\": 0.1765, \"unsupported_inference_rate\": 0.1111}}",
      "l2_raw_response": "{\n  \"scores\": {\n    \"completeness\": {\n      \"score\": 2,\n      \"reasoning\": \"Faltan el front end Vue/JQuery (C-004), el back end con Django (C-005), el módulo de soporte algorítmico con su pila (C-006), la persistencia SQLite (C-007) y el entorno Ubuntu/Docker (C-013). Tampoco se representan el límite de concurrencia (C-003), los objetivos de latencia (NFR-001 y NFR-002), la recuperación y las copias externas (NFR-004 a NFR-008), ni el respaldo de logs (NFR-016 y DR-014). Cuentas y sesiones menciona el registro y la recuperación, pero omite el envío de códigos por correo de FR-001 y FR-005. La vista sí cubre las principales funciones de negocio. La cobertura ASR cuenta los drivers con un mecanismo arquitectónico explícito: 2 de los 28 drivers de calidad y restricciones técnicas considerados (NFR-001 a NFR-013, NFR-016 a NFR-019 y C-003 a C-013), correspondientes a NFR-009 y NFR-011, más 4 de 6 escenarios funcionales transversales: administración autenticada, revisión de obras, visibilidad de favoritos y notificaciones por eventos. La verificación por correo y la personalización condicionada quedan parciales.\"\n    },\n    \"faithfulness\": {\n      \"score\": 3,\n      \"reasoning\": \"DR-011 exige guardar el historial, pero no asigna al catálogo la responsabilidad directa de registrar la navegación. DR-008, DR-009 y FR-038 respaldan la consulta de favoritos, pero no identifican al catálogo como su proveedor. FR-047, FR-048 y DR-012 tampoco establecen que Recomendaciones deba consultar al catálogo para obtener obras candidatas. Son tres dependencias plausibles cuya asignación concreta queda sin sustento explícito. Los eventos de Obras y revisión y de Comentarios y respuestas hacia Notificaciones sí se desprenden de FR-050. La tasa usa como denominador los 12 componentes y las 15 relaciones del diagrama, con 3 relaciones sin respaldo suficiente.\"\n    },\n    \"architectural_rationality\": {\n      \"score\": 2,\n      \"reasoning\": \"La división entre application, business y security deja sin representar la separación requerida entre front end, back end y soporte algorítmico, y coloca Recomendaciones dentro de business sin delimitar dónde se ejecuta el algoritmo de FR-048 y C-006. Control de acceso web solo muestra rutas hacia sesiones, administración y catálogo. Queda sin explicar cómo protege las operaciones de escritura de obras, favoritos y comentarios exigidas por NFR-009. Protección de datos sensibles solo recibe una dependencia desde Cuentas y sesiones, por lo que tampoco queda claro dónde se aplica la revalidación de todos los datos requerida por NFR-013. Los flujos de revisión y comentarios hacia Notificaciones sí separan la producción del evento de su consumo, conforme a FR-050.\"\n    },\n    \"traceability\": {\n      \"score\": 2,\n      \"reasoning\": \"Los diez identificadores prompthub-R001 a prompthub-R010 carecen de definición en el SRS entregado. Las fuentes FR, DR y NFR citadas existen, pero varias se adjuntan a componentes cuyas responsabilidades no respaldan. Por ejemplo, Obras y revisión cita FR-012 a FR-015 sobre seguimientos, y Verificación de dependencias cita NFR-012 sobre cifrado. Las flechas carecen de trazas propias, incluso cuando existe una fuente directa como FR-050 para los eventos hacia Notificaciones. Algunas asociaciones individuales sí se pueden verificar, como FR-047 a FR-049 y DR-012 en Recomendaciones.\"\n    },\n    \"readability\": {\n      \"score\": 3,\n      \"reasoning\": \"Las notas extensas repiten bloques de identificadores en varios componentes, lo que dificulta distinguir la evidencia de cada responsabilidad. La mezcla de paquetes en inglés con componentes en español y etiquetas de flecha con guiones bajos añade ruido. El paquete application contiene únicamente Administración, mientras business reúne capacidades de usuario, revisión y recomendación, por lo que la agrupación puede confundirse con la estructura modular del SRS. Los nombres de los componentes y la dirección de las flechas permiten seguir flujos concretos como el de los eventos de revisión hacia Notificaciones.\"\n    }\n  },\n  \"metrics\": {\n    \"asr_coverage\": 0.1765,\n    \"unsupported_inference_rate\": 0.1111\n  }\n}",
      "l2_normalized_json": "{\"scores\": {\"completeness\": {\"score\": 2, \"reasoning\": \"Faltan el front end Vue/JQuery (C-004), el back end con Django (C-005), el módulo de soporte algorítmico con su pila (C-006), la persistencia SQLite (C-007) y el entorno Ubuntu/Docker (C-013). Tampoco se representan el límite de concurrencia (C-003), los objetivos de latencia (NFR-001 y NFR-002), la recuperación y las copias externas (NFR-004 a NFR-008), ni el respaldo de logs (NFR-016 y DR-014). Cuentas y sesiones menciona el registro y la recuperación, pero omite el envío de códigos por correo de FR-001 y FR-005. La vista sí cubre las principales funciones de negocio. La cobertura ASR cuenta los drivers con un mecanismo arquitectónico explícito: 2 de los 28 drivers de calidad y restricciones técnicas considerados (NFR-001 a NFR-013, NFR-016 a NFR-019 y C-003 a C-013), correspondientes a NFR-009 y NFR-011, más 4 de 6 escenarios funcionales transversales: administración autenticada, revisión de obras, visibilidad de favoritos y notificaciones por eventos. La verificación por correo y la personalización condicionada quedan parciales.\"}, \"faithfulness\": {\"score\": 3, \"reasoning\": \"DR-011 exige guardar el historial, pero no asigna al catálogo la responsabilidad directa de registrar la navegación. DR-008, DR-009 y FR-038 respaldan la consulta de favoritos, pero no identifican al catálogo como su proveedor. FR-047, FR-048 y DR-012 tampoco establecen que Recomendaciones deba consultar al catálogo para obtener obras candidatas. Son tres dependencias plausibles cuya asignación concreta queda sin sustento explícito. Los eventos de Obras y revisión y de Comentarios y respuestas hacia Notificaciones sí se desprenden de FR-050. La tasa usa como denominador los 12 componentes y las 15 relaciones del diagrama, con 3 relaciones sin respaldo suficiente.\"}, \"architectural_rationality\": {\"score\": 2, \"reasoning\": \"La división entre application, business y security deja sin representar la separación requerida entre front end, back end y soporte algorítmico, y coloca Recomendaciones dentro de business sin delimitar dónde se ejecuta el algoritmo de FR-048 y C-006. Control de acceso web solo muestra rutas hacia sesiones, administración y catálogo. Queda sin explicar cómo protege las operaciones de escritura de obras, favoritos y comentarios exigidas por NFR-009. Protección de datos sensibles solo recibe una dependencia desde Cuentas y sesiones, por lo que tampoco queda claro dónde se aplica la revalidación de todos los datos requerida por NFR-013. Los flujos de revisión y comentarios hacia Notificaciones sí separan la producción del evento de su consumo, conforme a FR-050.\"}, \"traceability\": {\"score\": 2, \"reasoning\": \"Los diez identificadores prompthub-R001 a prompthub-R010 carecen de definición en el SRS entregado. Las fuentes FR, DR y NFR citadas existen, pero varias se adjuntan a componentes cuyas responsabilidades no respaldan. Por ejemplo, Obras y revisión cita FR-012 a FR-015 sobre seguimientos, y Verificación de dependencias cita NFR-012 sobre cifrado. Las flechas carecen de trazas propias, incluso cuando existe una fuente directa como FR-050 para los eventos hacia Notificaciones. Algunas asociaciones individuales sí se pueden verificar, como FR-047 a FR-049 y DR-012 en Recomendaciones.\"}, \"readability\": {\"score\": 3, \"reasoning\": \"Las notas extensas repiten bloques de identificadores en varios componentes, lo que dificulta distinguir la evidencia de cada responsabilidad. La mezcla de paquetes en inglés con componentes en español y etiquetas de flecha con guiones bajos añade ruido. El paquete application contiene únicamente Administración, mientras business reúne capacidades de usuario, revisión y recomendación, por lo que la agrupación puede confundirse con la estructura modular del SRS. Los nombres de los componentes y la dirección de las flechas permiten seguir flujos concretos como el de los eventos de revisión hacia Notificaciones.\"}}, \"metrics\": {\"asr_coverage\": 0.1765, \"unsupported_inference_rate\": 0.1111}}",
      "l2_format_repaired": false,
      "l2_error": null,
      "l2_requirement_coverage": 1.0,
      "l2_requirement_coverage_percent": 100.0,
      "l2_requirement_coverage_status": "completed",
      "l2_requirement_coverage_error": null,
      "l2_requirement_coverage_version": "reqcov-main-responsibility-v1",
      "l2_requirement_count": 10,
      "l2_covered_requirement_count": 10,
      "l2_requirement_assessments_json": "[{\"req_id\": \"prompthub-R001\", \"main_responsibility\": \"Gestión y validación del ciclo de credenciales de usuario.\", \"covered\": 1, \"evidence\": [\"Gestionar el registro, el inicio y cierre de sesión y el cambio y la recuperación de contraseña.\", \"Validar las transiciones del ciclo de credenciales\"], \"reason\": \"Cuentas y sesiones reúne las operaciones del ciclo de credenciales y valida sus transiciones.\"}, {\"req_id\": \"prompthub-R002\", \"main_responsibility\": \"Gestión de sesiones administrativas y consulta autenticada de las listas de usuarios y obras.\", \"covered\": 1, \"evidence\": [\"gestionar las sesiones de administradores\", \"Presentar las listas de usuarios y obras a administradores autenticados\", \"CMP01 --> CMP03 : acceso_administrativo_autorizado\"], \"reason\": \"Cuentas y sesiones gestiona las sesiones administrativas y Administración presenta ambas listas bajo control de acceso.\"}, {\"req_id\": \"prompthub-R003\", \"main_responsibility\": \"Gestión de perfiles, obras subidas, historial de navegación y relaciones de seguimiento.\", \"covered\": 1, \"evidence\": [\"Gestionar las páginas de perfil, el avatar, el nombre de usuario, las relaciones de seguimiento y el historial de navegación.\", \"CMP04 --> CMP05 : consulta_de_obras_subidas_por_usuario\"], \"reason\": \"Perfiles y actividad gestiona el perfil y la actividad del usuario y consulta sus obras subidas en Obras y revisión.\"}, {\"req_id\": \"prompthub-R004\", \"main_responsibility\": \"Gestión de obras subidas y del flujo de revisión administrativa, incluido su progreso.\", \"covered\": 1, \"evidence\": [\"Gestionar el envío, la edición y la eliminación de obras, mantener su estado de revisión, registrar la aprobación o el rechazo por un administrador y emitir eventos de cambio de progreso.\"], \"reason\": \"Obras y revisión gestiona las obras subidas, mantiene el estado de revisión y registra la decisión administrativa.\"}, {\"req_id\": \"prompthub-R005\", \"main_responsibility\": \"Exploración, búsqueda, ordenación, filtrado y consulta de detalles de obras para visitantes y usuarios.\", \"covered\": 1, \"evidence\": [\"Permitir a visitantes y usuarios explorar las obras disponibles, buscar por palabras clave o etiquetas, ordenar y filtrar los resultados y consultar el detalle de cada obra.\"], \"reason\": \"Catálogo de obras reúne las operaciones de descubrimiento y consulta para ambos públicos.\"}, {\"req_id\": \"prompthub-R006\", \"main_responsibility\": \"Recomendaciones populares y personalizadas con opción de desactivar la personalización.\", \"covered\": 1, \"evidence\": [\"Generar recomendaciones populares y personalizadas, gestionar la preferencia de personalización de cada usuario y respetarla al generar recomendaciones.\", \"CMP07 --> CMP04 : consulta_de_historial_con_personalizacion_habilitada\"], \"reason\": \"Recomendaciones genera ambas modalidades y condiciona la consulta del historial a que la personalización esté habilitada.\"}, {\"req_id\": \"prompthub-R007\", \"main_responsibility\": \"Gestión de favoritos y sus categorías, con control de visibilidad al consultar favoritos ajenos.\", \"covered\": 1, \"evidence\": [\"Agregar, listar, consultar y quitar favoritos. Crear, eliminar y renombrar categorías, modificar su visibilidad y aplicar esa visibilidad a las consultas de favoritos de otros usuarios.\"], \"reason\": \"Favoritos y categorías gestiona ambas entidades y aplica la visibilidad de las categorías a las consultas de otros usuarios.\"}, {\"req_id\": \"prompthub-R008\", \"main_responsibility\": \"Gestión y moderación de comentarios y respuestas, con notificaciones ante publicaciones y cambios en el progreso de revisión.\", \"covered\": 1, \"evidence\": [\"Gestionar comentarios y respuestas de usuarios, permitir que los administradores los consulten y eliminen y emitir eventos cuando se publiquen.\", \"CMP09 --> CMP10 : evento_de_publicacion_de_comentario_o_respuesta\", \"CMP05 --> CMP10 : evento_de_cambio_de_progreso_de_revision\", \"Crear notificaciones a partir de eventos de comentarios, respuestas y cambios en el progreso de revisión.\"], \"reason\": \"Comentarios y respuestas asume la interacción y la moderación, mientras Notificaciones recibe eventos de publicaciones y de revisión para crear avisos.\"}, {\"req_id\": \"prompthub-R009\", \"main_responsibility\": \"Consulta de notificaciones no leídas, marcado como leídas y eliminación desde la interfaz.\", \"covered\": 1, \"evidence\": [\"Proporcionar a la interfaz operaciones para consultar las notificaciones no leídas, marcarlas como leídas y eliminarlas.\"], \"reason\": \"Notificaciones proporciona a la interfaz las tres operaciones sobre los avisos.\"}, {\"req_id\": \"prompthub-R010\", \"main_responsibility\": \"Protección de solicitudes y operaciones web, controles contra abusos en el servidor, verificación de dependencias y protección de datos sensibles.\", \"covered\": 1, \"evidence\": [\"Exigir solicitudes web seguras, aplicar controles contra abusos en el servidor y verificar la identidad y el rol exigidos por cada operación protegida.\", \"Aplicar el cifrado y la revalidación requeridos al gestionar datos sensibles de usuarios.\", \"Comprobar si las dependencias utilizadas por el sistema presentan vulnerabilidades conocidas.\"], \"reason\": \"Control de acceso web aplica controles a las solicitudes y operaciones. Protección de datos sensibles y Verificación de dependencias asumen el cifrado, la revalidación y la comprobación de vulnerabilidades.\"}]",
      "l2_requirement_coverage_raw_response": "{\n  \"requirement_assessments\": [\n    {\n      \"req_id\": \"prompthub-R001\",\n      \"main_responsibility\": \"Gestión y validación del ciclo de credenciales de usuario.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Gestionar el registro, el inicio y cierre de sesión y el cambio y la recuperación de contraseña.\",\n        \"Validar las transiciones del ciclo de credenciales\"\n      ],\n      \"reason\": \"Cuentas y sesiones reúne las operaciones del ciclo de credenciales y valida sus transiciones.\"\n    },\n    {\n      \"req_id\": \"prompthub-R002\",\n      \"main_responsibility\": \"Gestión de sesiones administrativas y consulta autenticada de las listas de usuarios y obras.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"gestionar las sesiones de administradores\",\n        \"Presentar las listas de usuarios y obras a administradores autenticados\",\n        \"CMP01 --> CMP03 : acceso_administrativo_autorizado\"\n      ],\n      \"reason\": \"Cuentas y sesiones gestiona las sesiones administrativas y Administración presenta ambas listas bajo control de acceso.\"\n    },\n    {\n      \"req_id\": \"prompthub-R003\",\n      \"main_responsibility\": \"Gestión de perfiles, obras subidas, historial de navegación y relaciones de seguimiento.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Gestionar las páginas de perfil, el avatar, el nombre de usuario, las relaciones de seguimiento y el historial de navegación.\",\n        \"CMP04 --> CMP05 : consulta_de_obras_subidas_por_usuario\"\n      ],\n      \"reason\": \"Perfiles y actividad gestiona el perfil y la actividad del usuario y consulta sus obras subidas en Obras y revisión.\"\n    },\n    {\n      \"req_id\": \"prompthub-R004\",\n      \"main_responsibility\": \"Gestión de obras subidas y del flujo de revisión administrativa, incluido su progreso.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Gestionar el envío, la edición y la eliminación de obras, mantener su estado de revisión, registrar la aprobación o el rechazo por un administrador y emitir eventos de cambio de progreso.\"\n      ],\n      \"reason\": \"Obras y revisión gestiona las obras subidas, mantiene el estado de revisión y registra la decisión administrativa.\"\n    },\n    {\n      \"req_id\": \"prompthub-R005\",\n      \"main_responsibility\": \"Exploración, búsqueda, ordenación, filtrado y consulta de detalles de obras para visitantes y usuarios.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Permitir a visitantes y usuarios explorar las obras disponibles, buscar por palabras clave o etiquetas, ordenar y filtrar los resultados y consultar el detalle de cada obra.\"\n      ],\n      \"reason\": \"Catálogo de obras reúne las operaciones de descubrimiento y consulta para ambos públicos.\"\n    },\n    {\n      \"req_id\": \"prompthub-R006\",\n      \"main_responsibility\": \"Recomendaciones populares y personalizadas con opción de desactivar la personalización.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Generar recomendaciones populares y personalizadas, gestionar la preferencia de personalización de cada usuario y respetarla al generar recomendaciones.\",\n        \"CMP07 --> CMP04 : consulta_de_historial_con_personalizacion_habilitada\"\n      ],\n      \"reason\": \"Recomendaciones genera ambas modalidades y condiciona la consulta del historial a que la personalización esté habilitada.\"\n    },\n    {\n      \"req_id\": \"prompthub-R007\",\n      \"main_responsibility\": \"Gestión de favoritos y sus categorías, con control de visibilidad al consultar favoritos ajenos.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Agregar, listar, consultar y quitar favoritos. Crear, eliminar y renombrar categorías, modificar su visibilidad y aplicar esa visibilidad a las consultas de favoritos de otros usuarios.\"\n      ],\n      \"reason\": \"Favoritos y categorías gestiona ambas entidades y aplica la visibilidad de las categorías a las consultas de otros usuarios.\"\n    },\n    {\n      \"req_id\": \"prompthub-R008\",\n      \"main_responsibility\": \"Gestión y moderación de comentarios y respuestas, con notificaciones ante publicaciones y cambios en el progreso de revisión.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Gestionar comentarios y respuestas de usuarios, permitir que los administradores los consulten y eliminen y emitir eventos cuando se publiquen.\",\n        \"CMP09 --> CMP10 : evento_de_publicacion_de_comentario_o_respuesta\",\n        \"CMP05 --> CMP10 : evento_de_cambio_de_progreso_de_revision\",\n        \"Crear notificaciones a partir de eventos de comentarios, respuestas y cambios en el progreso de revisión.\"\n      ],\n      \"reason\": \"Comentarios y respuestas asume la interacción y la moderación, mientras Notificaciones recibe eventos de publicaciones y de revisión para crear avisos.\"\n    },\n    {\n      \"req_id\": \"prompthub-R009\",\n      \"main_responsibility\": \"Consulta de notificaciones no leídas, marcado como leídas y eliminación desde la interfaz.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Proporcionar a la interfaz operaciones para consultar las notificaciones no leídas, marcarlas como leídas y eliminarlas.\"\n      ],\n      \"reason\": \"Notificaciones proporciona a la interfaz las tres operaciones sobre los avisos.\"\n    },\n    {\n      \"req_id\": \"prompthub-R010\",\n      \"main_responsibility\": \"Protección de solicitudes y operaciones web, controles contra abusos en el servidor, verificación de dependencias y protección de datos sensibles.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Exigir solicitudes web seguras, aplicar controles contra abusos en el servidor y verificar la identidad y el rol exigidos por cada operación protegida.\",\n        \"Aplicar el cifrado y la revalidación requeridos al gestionar datos sensibles de usuarios.\",\n        \"Comprobar si las dependencias utilizadas por el sistema presentan vulnerabilidades conocidas.\"\n      ],\n      \"reason\": \"Control de acceso web aplica controles a las solicitudes y operaciones. Protección de datos sensibles y Verificación de dependencias asumen el cifrado, la revalidación y la comprobación de vulnerabilidades.\"\n    }\n  ]\n}",
      "l2_input_signature": "89e81b0fed2a2096c35b83ecf3364a1b91f5767b330ce1dc07f36b6b7c757e9c",
      "judge_metadata": {
        "transport": "codex-cli",
        "auth": "chatgpt",
        "model": "gpt-6.2-sol",
        "reasoning_effort": "medium"
      }
    }
  },
  "hashes": {
    "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/R2ABench/Dataset/E-R2A/Python/prompthub/req_final.jsonl": "eb38cd53e7c957f16de84ed3c3225242a6ca57ea3c84b5dcb345ed609e25638e",
    "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/R2ABench/Dataset/E-R2A/Python/prompthub/AD/ad.puml": "3c6c50970fc0df13e4df1403c01fb55896af20519b146de31ec62a95c620fc17",
    "experimentos/contexto_jsonl_codex_v1/salidas/Python/prompthub/3_modelo_validado.json": "6837f0630341ce8bb19a7f6c0b3c5cb31dc1f4debdd01ac669db7b85c0597b09",
    "experimentos/contexto_jsonl_codex_v1/salidas/Python/prompthub/4_codigo_final.puml": "a5c18f6c3bf448fb8ad419a90e2b8736c55f1908532fb7a8f5daa6e207fdd9d9",
    "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/R2ABench/Dataset/E-R2A/Python/prompthub/checked_srs.md": "1cd003dee0fa1708c6c873ca0447a41196b46960fc49d1f4151e5a3ff9be81e9"
  }
}
```


## Tabla comparativa

| # | Lenguaje | Proyecto | Estado operativo | \|R\| entrada | \|R_A\| | \|C\| | \|K\| | Cobertura(R_A) | Revisión estructural | Render SVG | Nodos GT | Relaciones GT | \|C\|/Nodos GT | \|K\|/Rel. GT |
|---:|---|---|---|---:|---:|---:|---:|---:|:---:|:---:|---:|---:|---:|---:|
| 1 | Python | prompthub | F3 aceptado | 10 | 10 | 12 | 15 | 100.0 % | Conforme | Satisfactorio | 51 | 5 | 0.24 | 3.00 |
| | | **Promedio** | | 10 | 10 | 12 | 15 | 100.0 % | | | 51 | 5 | 0.24 | 3.00 |

## Evaluación R2ABench

L1 jerárquico usa proporciones de 0 a 1. Las cinco dimensiones de L2 usan escala de 1 a 5. ReqCov se informa en porcentaje.

| Proyecto | L1 | Precisión | Recall | F1 | L2 | Completitud | Fidelidad al SRS | Racionalidad | Trazabilidad | Legibilidad | ReqCov % |
|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|
| Python/prompthub | passed | 0.333 | 0.200 | 0.250 | passed | 2 | 3 | 2 | 2 | 3 | 100.0 |

## Estadísticas descriptivas

| Métrica | n | Media | Mediana | Mín. | Máx. |
|---|---:|---:|---:|---:|---:|
| \|R_A\| (requisitos del modelo) | 1 | 10.0 | 10.0 | 10.0 | 10.0 |
| \|C\| (componentes generados) | 1 | 12.0 | 12.0 | 12.0 | 12.0 |
| \|K\| (conectores generados) | 1 | 15.0 | 15.0 | 15.0 | 15.0 |
| Cobertura(R_A) % | 1 | 100.0 | 100.0 | 100.0 | 100.0 |
| Nodos GT | 1 | 51.0 | 51.0 | 51.0 | 51.0 |
| Relaciones GT | 1 | 5.0 | 5.0 | 5.0 | 5.0 |
| \|C\| / Nodos GT | 1 | 0.24 | 0.24 | 0.24 | 0.24 |
| \|K\| / Relaciones GT | 1 | 3.00 | 3.00 | 3.00 | 3.00 |

## Desglose del Ground Truth (`AD/ad.puml`)

| Proyecto | `rectangle` | `component` | `database` | `package` | `node` | `interface` | **Nodos** | `-->` | `..>` | `--` | `..` | **Relaciones** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| prompthub | 13 | 0 | 1 | 0 | 37 | 0 | **51** | 4 | 1 | 0 | 0 | **5** |
| **Promedio** | 13.0 | 0.0 | 1.0 | 0.0 | 37.0 | 0.0 | 51.0 | 4.0 | 1.0 | 0.0 | 0.0 | 5.0 |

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
