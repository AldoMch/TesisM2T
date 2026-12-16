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
| JAVA/AI-DrivenTextAdventureGame | passed | passed | passed | passed | passed | passed | passed | passed | passed |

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

#### JAVA/AI-DrivenTextAdventureGame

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
      "CMP_ACCOUNTS": "CMPACCOUNTS",
      "CMP_ADVENTURE": "CMPADVENTURE",
      "CMP_CLIENT": "CMPCLIENT",
      "CMP_CLOUD_SAVES": "CMPCLOUDSAVES",
      "CMP_COMMUNITY_DATA": "CMPCOMMUNITYDATA",
      "CMP_HISTORY": "CMPHISTORY",
      "CMP_IDENTITY": "CMPIDENTITY",
      "CMP_INTERACTIONS": "CMPINTERACTIONS",
      "CMP_LOCAL_SAVES": "CMPLOCALSAVES",
      "CMP_MODERATION": "CMPMODERATION",
      "CMP_NARRATIVE": "CMPNARRATIVE",
      "CMP_NOTIFICATIONS": "CMPNOTIFICATIONS",
      "CMP_POSTS": "CMPPOSTS",
      "CMP_PROFILES": "CMPPROFILES",
      "CMP_RUNTIME": "CMPRUNTIME",
      "CMP_SAVES": "CMPSAVES",
      "CMP_SECURITY": "CMPSECURITY",
      "CMP_TESTS": "CMPTESTS"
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
    "input_count": 16,
    "candidate_count": 16,
    "declared_coverage": {
      "universe": "R_A = IDs del candidato (contrato actual F3)",
      "numerator": 16,
      "denominator": 16,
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
        "/tmp/tesis_m2t_hufhtheu/candidate.puml"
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
      "duration_seconds": 1.6959135440001774
    },
    "render": {
      "command": [
        "/usr/bin/plantuml",
        "-charset",
        "UTF-8",
        "-tsvg",
        "/tmp/tesis_m2t_hufhtheu/candidate.puml"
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
      "duration_seconds": 4.0027848649997395,
      "artifact_sha256": "b3602c3bce81178b4a9ecf2a1a58ca329c529f6aa5a4488c47e8ca40774536ee",
      "artifact": "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/fase5/resultados/contexto_jsonl_codex_e_r2a/proyectos/JAVA/AI-DrivenTextAdventureGame/evidencias_fase5/JAVA_AI-DrivenTextAdventureGame_2026-12-01_19-43-51_019086.svg"
    }
  },
  "l1": {
    "status": "passed",
    "metric_variant": "l1-hierarchy-offline-v1",
    "metrics": {
      "l1_metric_version": "l1-hierarchy-offline-v1",
      "l1_status": "completed",
      "l1_reference_node_count": 20,
      "l1_predicted_node_count": 18,
      "l1_reference_edge_count": 5,
      "l1_predicted_edge_count": 45,
      "l1_node_coverage": 0.4,
      "l1_gen_precision": 0.888889,
      "l1_edge_precision": 0.236842,
      "l1_edge_recall": 0.2,
      "l1_edge_f1": 0.216867,
      "l1_boundary_accuracy": 1.0,
      "l1_matched_group_count": 8,
      "l1_structural_similarity": 48.314607,
      "l1_structural_discrepancy": 46,
      "l1_structural_denominator": 89,
      "l1_unmatched_reference_node_count": 11,
      "l1_unmatched_predicted_node_count": 2,
      "l1_matched_node_count": 16,
      "l1_layer_disagreement_count": 0,
      "l1_unmatched_reference_edge_count": 4,
      "l1_unmatched_predicted_edge_count": 29,
      "l1_comparable_reference_edge_count": 5,
      "l1_comparable_predicted_edge_count": 38,
      "l1_covered_reference_edge_count": 1,
      "l1_supported_predicted_edge_count": 9,
      "l1_excluded_internal_reference_edge_count": 0,
      "l1_excluded_internal_predicted_edge_count": 7,
      "l1_reference_grouping_node_count": 5,
      "l1_reference_container_edge_count": 5,
      "l1_reference_undirected_edge_count": 5,
      "l1_reference_duplicate_edge_count": 0,
      "l1_reference_layout_edge_count": 0,
      "l1_predicted_grouping_node_count": 7,
      "l1_predicted_container_edge_count": 0,
      "l1_predicted_undirected_edge_count": 0,
      "l1_predicted_duplicate_edge_count": 0,
      "l1_predicted_layout_edge_count": 0,
      "l1_alignment_metric_version": "l1-correspondence-v2",
      "l1_reference_graph_node_count": 25,
      "l1_reference_unanchored_edge_count": 4,
      "l1_reference_included_container_edge_count": 5,
      "l1_predicted_graph_node_count": 25,
      "l1_predicted_unanchored_edge_count": 9,
      "l1_predicted_included_container_edge_count": 0,
      "l1_god_ratio": 0.055556
    },
    "edge_audit": {
      "precision": 0.23684210526315788,
      "recall": 0.2,
      "f1": 0.21686746987951808,
      "reference_edges": [
        [
          "Global::Business Layer",
          "Global::Data Layer"
        ],
        [
          "Global::Business Layer",
          "Presentation Layer::Template Rendering"
        ],
        [
          "Global::Data Layer",
          "Database Layer::MySQL"
        ],
        [
          "Global::Frontend UI Layer",
          "Global::Presentation Layer"
        ],
        [
          "Presentation Layer::Ajax Interaction",
          "Global::Business Layer"
        ]
      ],
      "predicted_edges": [
        [
          "application::Administración de cuentas",
          "security::Protección y auditoría"
        ],
        [
          "application::Gestión de partidas guardadas",
          "data::Repositorio de partidas en la nube"
        ],
        [
          "application::Gestión de partidas guardadas",
          "data::Repositorio temporal local de partidas"
        ],
        [
          "application::Historial de navegación",
          "data::Repositorios de identidad y comunidad"
        ],
        [
          "application::Identidad y sesiones",
          "data::Repositorios de identidad y comunidad"
        ],
        [
          "application::Identidad y sesiones",
          "security::Protección y auditoría"
        ],
        [
          "application::Interacciones con publicaciones",
          "application::Identidad y sesiones"
        ],
        [
          "application::Interacciones con publicaciones",
          "application::Notificaciones y preferencias"
        ],
        [
          "application::Interacciones con publicaciones",
          "data::Repositorios de identidad y comunidad"
        ],
        [
          "application::Moderación de contenido",
          "application::Identidad y sesiones"
        ],
        [
          "application::Moderación de contenido",
          "application::Notificaciones y preferencias"
        ],
        [
          "application::Moderación de contenido",
          "data::Repositorios de identidad y comunidad"
        ],
        [
          "application::Moderación de contenido",
          "security::Protección y auditoría"
        ],
        [
          "application::Notificaciones y preferencias",
          "data::Repositorios de identidad y comunidad"
        ],
        [
          "application::Perfiles de usuario",
          "data::Repositorios de identidad y comunidad"
        ],
        [
          "application::Publicaciones de la comunidad",
          "application::Historial de navegación"
        ],
        [
          "application::Publicaciones de la comunidad",
          "data::Repositorios de identidad y comunidad"
        ],
        [
          "data::Repositorios de identidad y comunidad",
          "security::Protección y auditoría"
        ],
        [
          "operations::Control de ejecución y recuperación",
          "application::Gestión de partidas guardadas"
        ],
        [
          "operations::Control de ejecución y recuperación",
          "application::Identidad y sesiones"
        ],
        [
          "operations::Control de ejecución y recuperación",
          "domain::Motor de aventura"
        ],
        [
          "operations::Control de ejecución y recuperación",
          "security::Protección y auditoría"
        ],
        [
          "presentation::Cliente de comunidad y juego",
          "application::Administración de cuentas"
        ],
        [
          "presentation::Cliente de comunidad y juego",
          "application::Gestión de partidas guardadas"
        ],
        [
          "presentation::Cliente de comunidad y juego",
          "application::Historial de navegación"
        ],
        [
          "presentation::Cliente de comunidad y juego",
          "application::Identidad y sesiones"
        ],
        [
          "presentation::Cliente de comunidad y juego",
          "application::Interacciones con publicaciones"
        ],
        [
          "presentation::Cliente de comunidad y juego",
          "application::Moderación de contenido"
        ],
        [
          "presentation::Cliente de comunidad y juego",
          "application::Notificaciones y preferencias"
        ],
        [
          "presentation::Cliente de comunidad y juego",
          "application::Perfiles de usuario"
        ],
        [
          "presentation::Cliente de comunidad y juego",
          "application::Publicaciones de la comunidad"
        ],
        [
          "presentation::Cliente de comunidad y juego",
          "domain::Motor de aventura"
        ],
        [
          "presentation::Cliente de comunidad y juego",
          "security::Protección y auditoría"
        ],
        [
          "verification::Pruebas automatizadas",
          "application::Gestión de partidas guardadas"
        ],
        [
          "verification::Pruebas automatizadas",
          "application::Identidad y sesiones"
        ],
        [
          "verification::Pruebas automatizadas",
          "application::Publicaciones de la comunidad"
        ],
        [
          "verification::Pruebas automatizadas",
          "domain::Motor de aventura"
        ],
        [
          "verification::Pruebas automatizadas",
          "presentation::Cliente de comunidad y juego"
        ]
      ],
      "covered_reference_edges": [
        [
          "Global::Business Layer",
          "Global::Data Layer"
        ]
      ],
      "supported_predicted_edges": [
        [
          "application::Gestión de partidas guardadas",
          "data::Repositorio de partidas en la nube"
        ],
        [
          "application::Gestión de partidas guardadas",
          "data::Repositorio temporal local de partidas"
        ],
        [
          "application::Historial de navegación",
          "data::Repositorios de identidad y comunidad"
        ],
        [
          "application::Identidad y sesiones",
          "data::Repositorios de identidad y comunidad"
        ],
        [
          "application::Interacciones con publicaciones",
          "data::Repositorios de identidad y comunidad"
        ],
        [
          "application::Moderación de contenido",
          "data::Repositorios de identidad y comunidad"
        ],
        [
          "application::Notificaciones y preferencias",
          "data::Repositorios de identidad y comunidad"
        ],
        [
          "application::Perfiles de usuario",
          "data::Repositorios de identidad y comunidad"
        ],
        [
          "application::Publicaciones de la comunidad",
          "data::Repositorios de identidad y comunidad"
        ]
      ],
      "unmatched_reference_edges": [
        [
          "Global::Business Layer",
          "Presentation Layer::Template Rendering"
        ],
        [
          "Global::Data Layer",
          "Database Layer::MySQL"
        ],
        [
          "Global::Frontend UI Layer",
          "Global::Presentation Layer"
        ],
        [
          "Presentation Layer::Ajax Interaction",
          "Global::Business Layer"
        ]
      ],
      "unmatched_predicted_edges": [
        [
          "application::Administración de cuentas",
          "security::Protección y auditoría"
        ],
        [
          "application::Identidad y sesiones",
          "security::Protección y auditoría"
        ],
        [
          "application::Interacciones con publicaciones",
          "application::Identidad y sesiones"
        ],
        [
          "application::Interacciones con publicaciones",
          "application::Notificaciones y preferencias"
        ],
        [
          "application::Moderación de contenido",
          "application::Identidad y sesiones"
        ],
        [
          "application::Moderación de contenido",
          "application::Notificaciones y preferencias"
        ],
        [
          "application::Moderación de contenido",
          "security::Protección y auditoría"
        ],
        [
          "application::Publicaciones de la comunidad",
          "application::Historial de navegación"
        ],
        [
          "data::Repositorios de identidad y comunidad",
          "security::Protección y auditoría"
        ],
        [
          "operations::Control de ejecución y recuperación",
          "application::Gestión de partidas guardadas"
        ],
        [
          "operations::Control de ejecución y recuperación",
          "application::Identidad y sesiones"
        ],
        [
          "operations::Control de ejecución y recuperación",
          "domain::Motor de aventura"
        ],
        [
          "operations::Control de ejecución y recuperación",
          "security::Protección y auditoría"
        ],
        [
          "presentation::Cliente de comunidad y juego",
          "application::Administración de cuentas"
        ],
        [
          "presentation::Cliente de comunidad y juego",
          "application::Gestión de partidas guardadas"
        ],
        [
          "presentation::Cliente de comunidad y juego",
          "application::Historial de navegación"
        ],
        [
          "presentation::Cliente de comunidad y juego",
          "application::Identidad y sesiones"
        ],
        [
          "presentation::Cliente de comunidad y juego",
          "application::Interacciones con publicaciones"
        ],
        [
          "presentation::Cliente de comunidad y juego",
          "application::Moderación de contenido"
        ],
        [
          "presentation::Cliente de comunidad y juego",
          "application::Notificaciones y preferencias"
        ],
        [
          "presentation::Cliente de comunidad y juego",
          "application::Perfiles de usuario"
        ],
        [
          "presentation::Cliente de comunidad y juego",
          "application::Publicaciones de la comunidad"
        ],
        [
          "presentation::Cliente de comunidad y juego",
          "domain::Motor de aventura"
        ],
        [
          "presentation::Cliente de comunidad y juego",
          "security::Protección y auditoría"
        ],
        [
          "verification::Pruebas automatizadas",
          "application::Gestión de partidas guardadas"
        ],
        [
          "verification::Pruebas automatizadas",
          "application::Identidad y sesiones"
        ],
        [
          "verification::Pruebas automatizadas",
          "application::Publicaciones de la comunidad"
        ],
        [
          "verification::Pruebas automatizadas",
          "domain::Motor de aventura"
        ],
        [
          "verification::Pruebas automatizadas",
          "presentation::Cliente de comunidad y juego"
        ]
      ],
      "internal_reference_edges": [],
      "internal_predicted_edges": [
        [
          "application::Administración de cuentas",
          "application::Identidad y sesiones"
        ],
        [
          "application::Historial de navegación",
          "application::Identidad y sesiones"
        ],
        [
          "application::Interacciones con publicaciones",
          "application::Publicaciones de la comunidad"
        ],
        [
          "application::Moderación de contenido",
          "application::Interacciones con publicaciones"
        ],
        [
          "application::Moderación de contenido",
          "application::Publicaciones de la comunidad"
        ],
        [
          "domain::Motor de aventura",
          "application::Gestión de partidas guardadas"
        ],
        [
          "domain::Motor de aventura",
          "domain::Generación narrativa con IA"
        ]
      ],
      "reference_witnesses": [
        {
          "edge_index": 0,
          "counterpart_index": 8,
          "source_group": 0,
          "target_group": 4
        }
      ],
      "predicted_witnesses": [
        {
          "edge_index": 1,
          "counterpart_index": 0,
          "source_group": 1,
          "target_group": 5
        },
        {
          "edge_index": 2,
          "counterpart_index": 0,
          "source_group": 1,
          "target_group": 5
        },
        {
          "edge_index": 3,
          "counterpart_index": 0,
          "source_group": 3,
          "target_group": 4
        },
        {
          "edge_index": 4,
          "counterpart_index": 0,
          "source_group": 3,
          "target_group": 4
        },
        {
          "edge_index": 8,
          "counterpart_index": 0,
          "source_group": 0,
          "target_group": 4
        },
        {
          "edge_index": 11,
          "counterpart_index": 0,
          "source_group": 0,
          "target_group": 4
        },
        {
          "edge_index": 13,
          "counterpart_index": 0,
          "source_group": 2,
          "target_group": 4
        },
        {
          "edge_index": 14,
          "counterpart_index": 0,
          "source_group": 3,
          "target_group": 4
        },
        {
          "edge_index": 16,
          "counterpart_index": 0,
          "source_group": 0,
          "target_group": 4
        }
      ],
      "reference_endpoint_anchors": {
        "Business Layer::Spring Boot": [
          0,
          1,
          2,
          3
        ],
        "Business Layer::Spring Boot::Community Management": [
          0
        ],
        "Business Layer::Spring Boot::Favorites Module": [],
        "Business Layer::Spring Boot::Game System": [
          1
        ],
        "Business Layer::Spring Boot::Notification Module": [
          2
        ],
        "Business Layer::Spring Boot::User Management": [
          3
        ],
        "Data Layer::Data Caching": [],
        "Data Layer::Read/Write Database": [
          4
        ],
        "Data Layer::Storage": [
          5
        ],
        "Database Layer::MySQL": [],
        "Frontend UI Layer::TypeScript": [],
        "Frontend UI Layer::Vite2": [],
        "Frontend UI Layer::Vue3": [
          6
        ],
        "Frontend UI Layer::element-plus": [],
        "Global::Business Layer": [
          0,
          1,
          2,
          3
        ],
        "Global::Data Layer": [
          4,
          5
        ],
        "Global::Database Layer": [],
        "Global::Frontend UI Layer": [
          6
        ],
        "Global::Log Recording": [
          7
        ],
        "Global::Permission Control": [
          7
        ],
        "Global::Presentation Layer": [],
        "Presentation Layer::Ajax Interaction": [],
        "Presentation Layer::Ajax Interaction::GET Request": [],
        "Presentation Layer::Ajax Interaction::POST Request": [],
        "Presentation Layer::Template Rendering": []
      },
      "predicted_endpoint_anchors": {
        "Global::application": [
          0,
          1,
          2,
          3
        ],
        "Global::data": [
          4,
          5
        ],
        "Global::domain": [
          1
        ],
        "Global::operations": [],
        "Global::presentation": [
          6
        ],
        "Global::security": [
          7
        ],
        "Global::verification": [],
        "application::Administración de cuentas": [
          3
        ],
        "application::Gestión de partidas guardadas": [
          1
        ],
        "application::Historial de navegación": [
          3
        ],
        "application::Identidad y sesiones": [
          3
        ],
        "application::Interacciones con publicaciones": [
          0
        ],
        "application::Moderación de contenido": [
          0
        ],
        "application::Notificaciones y preferencias": [
          2
        ],
        "application::Perfiles de usuario": [
          3
        ],
        "application::Publicaciones de la comunidad": [
          0
        ],
        "data::Repositorio de partidas en la nube": [
          5
        ],
        "data::Repositorio temporal local de partidas": [
          5
        ],
        "data::Repositorios de identidad y comunidad": [
          4
        ],
        "domain::Generación narrativa con IA": [
          1
        ],
        "domain::Motor de aventura": [
          1
        ],
        "operations::Control de ejecución y recuperación": [],
        "presentation::Cliente de comunidad y juego": [
          6
        ],
        "security::Protección y auditoría": [
          7
        ],
        "verification::Pruebas automatizadas": []
      },
      "reference_unanchored_edges": [
        [
          "Global::Business Layer",
          "Presentation Layer::Template Rendering"
        ],
        [
          "Global::Data Layer",
          "Database Layer::MySQL"
        ],
        [
          "Global::Frontend UI Layer",
          "Global::Presentation Layer"
        ],
        [
          "Presentation Layer::Ajax Interaction",
          "Global::Business Layer"
        ]
      ],
      "predicted_unanchored_edges": [
        [
          "operations::Control de ejecución y recuperación",
          "application::Gestión de partidas guardadas"
        ],
        [
          "operations::Control de ejecución y recuperación",
          "application::Identidad y sesiones"
        ],
        [
          "operations::Control de ejecución y recuperación",
          "domain::Motor de aventura"
        ],
        [
          "operations::Control de ejecución y recuperación",
          "security::Protección y auditoría"
        ],
        [
          "verification::Pruebas automatizadas",
          "application::Gestión de partidas guardadas"
        ],
        [
          "verification::Pruebas automatizadas",
          "application::Identidad y sesiones"
        ],
        [
          "verification::Pruebas automatizadas",
          "application::Publicaciones de la comunidad"
        ],
        [
          "verification::Pruebas automatizadas",
          "domain::Motor de aventura"
        ],
        [
          "verification::Pruebas automatizadas",
          "presentation::Cliente de comunidad y juego"
        ]
      ]
    },
    "alignment_source": "judge",
    "alignment_file": "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/fase5/resultados/contexto_jsonl_codex_e_r2a/proyectos/JAVA/AI-DrivenTextAdventureGame/evidencias_benchmark/l1-7c3efd25178b348a09d94f1d703e8a978a325f5428c99649edcb9aefcfb23fe8.json",
    "alignment_provenance": {
      "fingerprint": "fc83bf5d05a31f838af467eeaa10ddf501f9ded893b6512c10b12fc3fd6e2488",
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
    "alignment_data_sha256": "ebbea3e1164c202e3d2777d108d9fd3245d0bea502899806b556c40a74e25c8e"
  },
  "l2": {
    "status": "passed",
    "model": "gpt-6.2-sol",
    "source": "judge",
    "evidence_file": "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/fase5/resultados/contexto_jsonl_codex_e_r2a/proyectos/JAVA/AI-DrivenTextAdventureGame/evidencias_benchmark/l2-56302b815cb65f8b238f58f4ccf6d316dd718155d8852493a764c9b9867ce8af.json",
    "metrics": {
      "l2_status": "completed",
      "l2_completeness_score": 2,
      "l2_completeness_reasoning": "Identidad no muestra el envío ni la validación de códigos por correo (FR-001, FR-004). Gestión de partidas declara que comparte guardados, pero carece de un enlace con Publicaciones para crear el registro comunitario (FR-038, DR-004). Generación narrativa omite la composición de capítulos a partir de guiones humanos y expansión por el modelo, y el diagrama carece de responsabilidades para la generación audiovisual y las recompensas (NFR-029, NFR-031, NFR-032, NFR-035). Tampoco aparecen Vue.js, Nuxt.js, Iris, Gorm, MySQL, Docker ni Kubernetes, especificados en la sección 3, ni el entorno de despliegue de C-008 y C-009. El diagrama sí representa los principales módulos comunitarios, la progresión contextual y el respaldo local de partidas.",
      "l2_faithfulness_score": 3,
      "l2_faithfulness_reasoning": "Notificaciones aplica preferencias al generar avisos, aunque FR-041 solo establece que afecten su presentación posterior y FR-031 exige crear un aviso no leído al completarse cada evento. Gestión de partidas extiende la verificación de integridad al acto de compartir sin una regla específica que lo exija (NFR-007, FR-038). Control de ejecución atribuye supervisión de concurrencia a Identidad, aunque NFR-003 mide usuarios simultáneos del servicio de juego. Pruebas automatizadas añade contratos explícitos y sustitución de dependencias que NFR-014 y NFR-017 no especifican. El guardado prioritario en nube con respaldo temporal local y los avisos disparados por comentarios, respuestas y revisiones sí se apoyan directamente en FR-034 y FR-031.",
      "l2_architectural_rationality_score": 3,
      "l2_architectural_rationality_reasoning": "La capa de datos agrupa un repositorio descrito como local al dispositivo con repositorios cuya ubicación no se delimita. La dependencia desde Gestión de partidas deja sin aclarar cómo sigue disponible la ruta local ante una caída del servidor (FR-034, NFR-009). Protección y auditoría recibe enlaces para el cifrado desde Cliente y Repositorios, pero la vista no delimita los extremos de comunicación protegida ni muestra la auditoría de eventos de base de datos (NFR-010, NFR-013). Control de ejecución concentra la supervisión de tiempos, concurrencia y recursos sin mecanismos o asignaciones que permitan razonar sobre los límites medibles de NFR-001 a NFR-005 y NFR-019. La separación entre motor, generación narrativa y guardado sí permite localizar la comprobación de coherencia y el acceso al estado (NFR-007, NFR-030).",
      "l2_traceability_score": 3,
      "l2_traceability_reasoning": "Los identificadores declarados AI-DrivenTextAdventureGame-R008 y AI-DrivenTextAdventureGame-R011 no figuran en el SRS proporcionado. Sus notas incluyen IDs fuente verificables, pero repiten conjuntos completos en elementos que solo cubren una parte. Por ejemplo, Repositorio temporal local cita FR-038 sin mostrar la publicación del guardado, e Interacciones cita FR-032, FR-033 y FR-041 sin asumir la lectura, eliminación o configuración de avisos. La arista de concurrencia hacia Identidad carece de una traza específica que justifique esa asignación. Se pueden verificar vínculos como FR-034 con la persistencia temporal y FR-031 con los avisos de comentario, respuesta y revisión.",
      "l2_readability_score": 3,
      "l2_readability_reasoning": "Las notas extensas repiten las mismas listas de IDs en el motor, Gestión de partidas y ambos repositorios, lo que dificulta distinguir la responsabilidad concreta que cubre cada traza. La misma flecha representa persistencia, avisos, auditoría, supervisión y dependencias de pruebas, sin una convención que distinga estas relaciones. Los paquetes ayudan a ubicar responsabilidades lógicas, pero su agrupación deja sin identificar qué se ejecuta en el dispositivo, qué reside en el servidor y desde dónde se invoca la capacidad de modelo.",
      "l2_asr_coverage": 0.4074,
      "l2_unsupported_inference_rate": 0.0469,
      "l2_raw_json": "{\"scores\": {\"completeness\": {\"score\": 2, \"reasoning\": \"Identidad no muestra el envío ni la validación de códigos por correo (FR-001, FR-004). Gestión de partidas declara que comparte guardados, pero carece de un enlace con Publicaciones para crear el registro comunitario (FR-038, DR-004). Generación narrativa omite la composición de capítulos a partir de guiones humanos y expansión por el modelo, y el diagrama carece de responsabilidades para la generación audiovisual y las recompensas (NFR-029, NFR-031, NFR-032, NFR-035). Tampoco aparecen Vue.js, Nuxt.js, Iris, Gorm, MySQL, Docker ni Kubernetes, especificados en la sección 3, ni el entorno de despliegue de C-008 y C-009. El diagrama sí representa los principales módulos comunitarios, la progresión contextual y el respaldo local de partidas.\"}, \"faithfulness\": {\"score\": 3, \"reasoning\": \"Notificaciones aplica preferencias al generar avisos, aunque FR-041 solo establece que afecten su presentación posterior y FR-031 exige crear un aviso no leído al completarse cada evento. Gestión de partidas extiende la verificación de integridad al acto de compartir sin una regla específica que lo exija (NFR-007, FR-038). Control de ejecución atribuye supervisión de concurrencia a Identidad, aunque NFR-003 mide usuarios simultáneos del servicio de juego. Pruebas automatizadas añade contratos explícitos y sustitución de dependencias que NFR-014 y NFR-017 no especifican. El guardado prioritario en nube con respaldo temporal local y los avisos disparados por comentarios, respuestas y revisiones sí se apoyan directamente en FR-034 y FR-031.\"}, \"architectural_rationality\": {\"score\": 3, \"reasoning\": \"La capa de datos agrupa un repositorio descrito como local al dispositivo con repositorios cuya ubicación no se delimita. La dependencia desde Gestión de partidas deja sin aclarar cómo sigue disponible la ruta local ante una caída del servidor (FR-034, NFR-009). Protección y auditoría recibe enlaces para el cifrado desde Cliente y Repositorios, pero la vista no delimita los extremos de comunicación protegida ni muestra la auditoría de eventos de base de datos (NFR-010, NFR-013). Control de ejecución concentra la supervisión de tiempos, concurrencia y recursos sin mecanismos o asignaciones que permitan razonar sobre los límites medibles de NFR-001 a NFR-005 y NFR-019. La separación entre motor, generación narrativa y guardado sí permite localizar la comprobación de coherencia y el acceso al estado (NFR-007, NFR-030).\"}, \"traceability\": {\"score\": 3, \"reasoning\": \"Los identificadores declarados AI-DrivenTextAdventureGame-R008 y AI-DrivenTextAdventureGame-R011 no figuran en el SRS proporcionado. Sus notas incluyen IDs fuente verificables, pero repiten conjuntos completos en elementos que solo cubren una parte. Por ejemplo, Repositorio temporal local cita FR-038 sin mostrar la publicación del guardado, e Interacciones cita FR-032, FR-033 y FR-041 sin asumir la lectura, eliminación o configuración de avisos. La arista de concurrencia hacia Identidad carece de una traza específica que justifique esa asignación. Se pueden verificar vínculos como FR-034 con la persistencia temporal y FR-031 con los avisos de comentario, respuesta y revisión.\"}, \"readability\": {\"score\": 3, \"reasoning\": \"Las notas extensas repiten las mismas listas de IDs en el motor, Gestión de partidas y ambos repositorios, lo que dificulta distinguir la responsabilidad concreta que cubre cada traza. La misma flecha representa persistencia, avisos, auditoría, supervisión y dependencias de pruebas, sin una convención que distinga estas relaciones. Los paquetes ayudan a ubicar responsabilidades lógicas, pero su agrupación deja sin identificar qué se ejecuta en el dispositivo, qué reside en el servidor y desde dónde se invoca la capacidad de modelo.\"}}, \"metrics\": {\"asr_coverage\": 0.4074, \"unsupported_inference_rate\": 0.0469}}",
      "l2_raw_response": "{\n  \"scores\": {\n    \"completeness\": {\n      \"score\": 2,\n      \"reasoning\": \"Identidad no muestra el envío ni la validación de códigos por correo (FR-001, FR-004). Gestión de partidas declara que comparte guardados, pero carece de un enlace con Publicaciones para crear el registro comunitario (FR-038, DR-004). Generación narrativa omite la composición de capítulos a partir de guiones humanos y expansión por el modelo, y el diagrama carece de responsabilidades para la generación audiovisual y las recompensas (NFR-029, NFR-031, NFR-032, NFR-035). Tampoco aparecen Vue.js, Nuxt.js, Iris, Gorm, MySQL, Docker ni Kubernetes, especificados en la sección 3, ni el entorno de despliegue de C-008 y C-009. El diagrama sí representa los principales módulos comunitarios, la progresión contextual y el respaldo local de partidas.\"\n    },\n    \"faithfulness\": {\n      \"score\": 3,\n      \"reasoning\": \"Notificaciones aplica preferencias al generar avisos, aunque FR-041 solo establece que afecten su presentación posterior y FR-031 exige crear un aviso no leído al completarse cada evento. Gestión de partidas extiende la verificación de integridad al acto de compartir sin una regla específica que lo exija (NFR-007, FR-038). Control de ejecución atribuye supervisión de concurrencia a Identidad, aunque NFR-003 mide usuarios simultáneos del servicio de juego. Pruebas automatizadas añade contratos explícitos y sustitución de dependencias que NFR-014 y NFR-017 no especifican. El guardado prioritario en nube con respaldo temporal local y los avisos disparados por comentarios, respuestas y revisiones sí se apoyan directamente en FR-034 y FR-031.\"\n    },\n    \"architectural_rationality\": {\n      \"score\": 3,\n      \"reasoning\": \"La capa de datos agrupa un repositorio descrito como local al dispositivo con repositorios cuya ubicación no se delimita. La dependencia desde Gestión de partidas deja sin aclarar cómo sigue disponible la ruta local ante una caída del servidor (FR-034, NFR-009). Protección y auditoría recibe enlaces para el cifrado desde Cliente y Repositorios, pero la vista no delimita los extremos de comunicación protegida ni muestra la auditoría de eventos de base de datos (NFR-010, NFR-013). Control de ejecución concentra la supervisión de tiempos, concurrencia y recursos sin mecanismos o asignaciones que permitan razonar sobre los límites medibles de NFR-001 a NFR-005 y NFR-019. La separación entre motor, generación narrativa y guardado sí permite localizar la comprobación de coherencia y el acceso al estado (NFR-007, NFR-030).\"\n    },\n    \"traceability\": {\n      \"score\": 3,\n      \"reasoning\": \"Los identificadores declarados AI-DrivenTextAdventureGame-R008 y AI-DrivenTextAdventureGame-R011 no figuran en el SRS proporcionado. Sus notas incluyen IDs fuente verificables, pero repiten conjuntos completos en elementos que solo cubren una parte. Por ejemplo, Repositorio temporal local cita FR-038 sin mostrar la publicación del guardado, e Interacciones cita FR-032, FR-033 y FR-041 sin asumir la lectura, eliminación o configuración de avisos. La arista de concurrencia hacia Identidad carece de una traza específica que justifique esa asignación. Se pueden verificar vínculos como FR-034 con la persistencia temporal y FR-031 con los avisos de comentario, respuesta y revisión.\"\n    },\n    \"readability\": {\n      \"score\": 3,\n      \"reasoning\": \"Las notas extensas repiten las mismas listas de IDs en el motor, Gestión de partidas y ambos repositorios, lo que dificulta distinguir la responsabilidad concreta que cubre cada traza. La misma flecha representa persistencia, avisos, auditoría, supervisión y dependencias de pruebas, sin una convención que distinga estas relaciones. Los paquetes ayudan a ubicar responsabilidades lógicas, pero su agrupación deja sin identificar qué se ejecuta en el dispositivo, qué reside en el servidor y desde dónde se invoca la capacidad de modelo.\"\n    }\n  },\n  \"metrics\": {\n    \"asr_coverage\": 0.4074,\n    \"unsupported_inference_rate\": 0.0469\n  }\n}",
      "l2_normalized_json": "{\"scores\": {\"completeness\": {\"score\": 2, \"reasoning\": \"Identidad no muestra el envío ni la validación de códigos por correo (FR-001, FR-004). Gestión de partidas declara que comparte guardados, pero carece de un enlace con Publicaciones para crear el registro comunitario (FR-038, DR-004). Generación narrativa omite la composición de capítulos a partir de guiones humanos y expansión por el modelo, y el diagrama carece de responsabilidades para la generación audiovisual y las recompensas (NFR-029, NFR-031, NFR-032, NFR-035). Tampoco aparecen Vue.js, Nuxt.js, Iris, Gorm, MySQL, Docker ni Kubernetes, especificados en la sección 3, ni el entorno de despliegue de C-008 y C-009. El diagrama sí representa los principales módulos comunitarios, la progresión contextual y el respaldo local de partidas.\"}, \"faithfulness\": {\"score\": 3, \"reasoning\": \"Notificaciones aplica preferencias al generar avisos, aunque FR-041 solo establece que afecten su presentación posterior y FR-031 exige crear un aviso no leído al completarse cada evento. Gestión de partidas extiende la verificación de integridad al acto de compartir sin una regla específica que lo exija (NFR-007, FR-038). Control de ejecución atribuye supervisión de concurrencia a Identidad, aunque NFR-003 mide usuarios simultáneos del servicio de juego. Pruebas automatizadas añade contratos explícitos y sustitución de dependencias que NFR-014 y NFR-017 no especifican. El guardado prioritario en nube con respaldo temporal local y los avisos disparados por comentarios, respuestas y revisiones sí se apoyan directamente en FR-034 y FR-031.\"}, \"architectural_rationality\": {\"score\": 3, \"reasoning\": \"La capa de datos agrupa un repositorio descrito como local al dispositivo con repositorios cuya ubicación no se delimita. La dependencia desde Gestión de partidas deja sin aclarar cómo sigue disponible la ruta local ante una caída del servidor (FR-034, NFR-009). Protección y auditoría recibe enlaces para el cifrado desde Cliente y Repositorios, pero la vista no delimita los extremos de comunicación protegida ni muestra la auditoría de eventos de base de datos (NFR-010, NFR-013). Control de ejecución concentra la supervisión de tiempos, concurrencia y recursos sin mecanismos o asignaciones que permitan razonar sobre los límites medibles de NFR-001 a NFR-005 y NFR-019. La separación entre motor, generación narrativa y guardado sí permite localizar la comprobación de coherencia y el acceso al estado (NFR-007, NFR-030).\"}, \"traceability\": {\"score\": 3, \"reasoning\": \"Los identificadores declarados AI-DrivenTextAdventureGame-R008 y AI-DrivenTextAdventureGame-R011 no figuran en el SRS proporcionado. Sus notas incluyen IDs fuente verificables, pero repiten conjuntos completos en elementos que solo cubren una parte. Por ejemplo, Repositorio temporal local cita FR-038 sin mostrar la publicación del guardado, e Interacciones cita FR-032, FR-033 y FR-041 sin asumir la lectura, eliminación o configuración de avisos. La arista de concurrencia hacia Identidad carece de una traza específica que justifique esa asignación. Se pueden verificar vínculos como FR-034 con la persistencia temporal y FR-031 con los avisos de comentario, respuesta y revisión.\"}, \"readability\": {\"score\": 3, \"reasoning\": \"Las notas extensas repiten las mismas listas de IDs en el motor, Gestión de partidas y ambos repositorios, lo que dificulta distinguir la responsabilidad concreta que cubre cada traza. La misma flecha representa persistencia, avisos, auditoría, supervisión y dependencias de pruebas, sin una convención que distinga estas relaciones. Los paquetes ayudan a ubicar responsabilidades lógicas, pero su agrupación deja sin identificar qué se ejecuta en el dispositivo, qué reside en el servidor y desde dónde se invoca la capacidad de modelo.\"}}, \"metrics\": {\"asr_coverage\": 0.4074, \"unsupported_inference_rate\": 0.0469}}",
      "l2_format_repaired": false,
      "l2_error": null,
      "l2_requirement_coverage": 1.0,
      "l2_requirement_coverage_percent": 100.0,
      "l2_requirement_coverage_status": "completed",
      "l2_requirement_coverage_error": null,
      "l2_requirement_coverage_version": "reqcov-main-responsibility-v1",
      "l2_requirement_count": 16,
      "l2_covered_requirement_count": 16,
      "l2_requirement_assessments_json": "[{\"req_id\": \"AI-DrivenTextAdventureGame-R001\", \"main_responsibility\": \"Manage community account registration, passwords, and sessions, including administrator sessions and login-state persistence.\", \"covered\": 1, \"evidence\": [\"Responsabilidad declarada: Registrar cuentas comunitarias, gestionar cambios y recuperación de contraseña, iniciar y cerrar sesiones de usuarios y administradores, verificar la identidad administrativa durante el inicio de sesión y comprobar la vigencia de la sesión, el rol y el estado de la cuenta al autorizar operaciones.\", \"CMPIDENTITY --> CMPCOMMUNITYDATA : persistencia de cuentas, roles y sesiones\"], \"reason\": \"The identity component owns registration, password management, and session operations for both roles and delegates persistence to the repository.\"}, {\"req_id\": \"AI-DrivenTextAdventureGame-R002-A\", \"main_responsibility\": \"Store user profiles and support viewing personal homepages and editing avatars and usernames.\", \"covered\": 1, \"evidence\": [\"Responsabilidad declarada: Gestionar la persistencia de perfiles, mostrar la página personal del usuario y las de otros usuarios, y permitir al titular cambiar su avatar y nombre de usuario.\"], \"reason\": \"The profile component owns profile persistence, homepage viewing, and edits by the profile owner.\"}, {\"req_id\": \"AI-DrivenTextAdventureGame-R002-B\", \"main_responsibility\": \"Record personal browsing history and let users retrieve their own history.\", \"covered\": 1, \"evidence\": [\"Responsabilidad declarada: Registrar las visitas a contenido comunitario en el historial personal y permitir que cada usuario consulte y vea su propio historial.\", \"CMPHISTORY --> CMPCOMMUNITYDATA : persistencia de historial personal\"], \"reason\": \"The browsing history component records visits, stores them through the repository, and supports access to one's own history.\"}, {\"req_id\": \"AI-DrivenTextAdventureGame-R003\", \"main_responsibility\": \"Distinguish ordinary users from administrators and verify administrator identity at login.\", \"covered\": 1, \"evidence\": [\"iniciar y cerrar sesiones de usuarios y administradores, verificar la identidad administrativa durante el inicio de sesión y comprobar la vigencia de la sesión, el rol y el estado de la cuenta al autorizar operaciones.\", \"CMPIDENTITY --> CMPCOMMUNITYDATA : persistencia de cuentas, roles y sesiones\"], \"reason\": \"The identity component explicitly verifies administrator identity at login and uses persisted roles to distinguish privileges.\"}, {\"req_id\": \"AI-DrivenTextAdventureGame-R004-A\", \"main_responsibility\": \"Enable authorized administrators to list, suspend, and restore user accounts.\", \"covered\": 1, \"evidence\": [\"Responsabilidad declarada: Permitir a administradores autorizados consultar la lista de usuarios, suspender cuentas por infracciones y restablecer cuentas suspendidas. Aplicar los cambios de estado a través del módulo de identidad.\"], \"reason\": \"The account administration component assigns these operations to authorized administrators and applies account status changes through the identity component.\"}, {\"req_id\": \"AI-DrivenTextAdventureGame-R004-B\", \"main_responsibility\": \"Enable administrators to review posts, moderate comments and replies, and handle reports and feedback.\", \"covered\": 1, \"evidence\": [\"Responsabilidad declarada: Permitir a administradores autorizados consultar y revisar publicaciones, moderar comentarios y respuestas, y tramitar reportes y comentarios de los usuarios sobre el servicio.\"], \"reason\": \"The moderation component owns post review, comment and reply moderation, and report and feedback handling.\"}, {\"req_id\": \"AI-DrivenTextAdventureGame-R005\", \"main_responsibility\": \"Support community search, post lifecycle management, review-status lookup, and homepage recommendations.\", \"covered\": 1, \"evidence\": [\"Responsabilidad declarada: Publicar, editar y eliminar entradas, mostrar sus detalles y el estado de revisión, buscar por tema, usuario o contenido y generar recomendaciones para la página de inicio.\"], \"reason\": \"The community posts component explicitly owns post lifecycle operations, search, review-status display, and recommendations.\"}, {\"req_id\": \"AI-DrivenTextAdventureGame-R006\", \"main_responsibility\": \"Manage post favorites, comments, and replies, including deletion by their authors.\", \"covered\": 1, \"evidence\": [\"CMPCLIENT --> CMPINTERACTIONS : gestión de favoritos, comentarios y respuestas\", \"Responsabilidad declarada: Agregar, consultar y quitar favoritos, crear comentarios y respuestas, verificar su autoría al permitir que los usuarios los eliminen y aplicar las acciones de moderación autorizadas sobre comentarios y respuestas.\"], \"reason\": \"The post interactions component manages favorites and discussions and checks authorship when users delete their comments or replies.\"}, {\"req_id\": \"AI-DrivenTextAdventureGame-R007\", \"main_responsibility\": \"Generate and manage notifications for community events using stored user preferences.\", \"covered\": 1, \"evidence\": [\"Responsabilidad declarada: Generar notificaciones inicialmente no leídas por comentarios, respuestas y revisiones de publicaciones según las preferencias guardadas de cada usuario. Permitir consultarlas, marcarlas como leídas y eliminarlas.\", \"CMPNOTIFICATIONS --> CMPCOMMUNITYDATA : persistencia de notificaciones y preferencias\"], \"reason\": \"The notification component owns event-driven creation, read-state changes, and deletion, with repository support for notification and preference storage.\"}, {\"req_id\": \"AI-DrivenTextAdventureGame-R008\", \"main_responsibility\": \"Manage the game-save lifecycle with cloud priority, temporary local fallback, and integrity checks.\", \"covered\": 1, \"evidence\": [\"Responsabilidad declarada: Crear, consultar, eliminar y compartir partidas guardadas, y recuperar el estado para continuar una partida. Verificar la integridad de los datos al recuperarlos y antes de reanudar o compartir una partida. Dar prioridad a la nube y usar el almacenamiento temporal local cuando la nube no esté disponible.\"], \"reason\": \"The save manager owns save operations and explicitly defines integrity verification and local fallback when cloud storage is unavailable.\"}, {\"req_id\": \"AI-DrivenTextAdventureGame-R009\", \"main_responsibility\": \"Advance an AI-driven adventure through player choices while keeping the narrative and game state consistent with the player's background.\", \"covered\": 1, \"evidence\": [\"CMPADVENTURE --> CMPNARRATIVE : generación narrativa contextual\", \"establecer el trasfondo del jugador, procesar sus decisiones y aplicar cambios al estado de la partida tras comprobar su coherencia con el trasfondo y la narración.\", \"Responsabilidad declarada: Generar la continuación de la aventura y proponer opciones y cambios de estado a partir del trasfondo, el estado vigente y la decisión del jugador para que el motor evalúe su coherencia.\"], \"reason\": \"The AI narrative component proposes story and state updates using the background, current state, and player choice. The adventure engine checks consistency before applying state changes.\"}, {\"req_id\": \"AI-DrivenTextAdventureGame-R010\", \"main_responsibility\": \"Monitor exceptions, detect and recover from faults, and support continuity during network or server failures.\", \"covered\": 1, \"evidence\": [\"Controlar y medir la frecuencia de excepciones inesperadas, detectar fallos de red o de servidor y aplicar recuperaciones básicas o modos degradados cuando corresponda.\", \"CMPSAVES --> CMPLOCALSAVES : persistencia temporal por indisponibilidad de la nube\"], \"reason\": \"Runtime control owns exception monitoring, fault detection, and recovery or degraded operation. Temporary local storage provides a concrete fallback for save continuity.\"}, {\"req_id\": \"AI-DrivenTextAdventureGame-R011\", \"main_responsibility\": \"Protect sensitive data and privileged operations through encryption, authorization, vulnerability management, and auditing.\", \"covered\": 1, \"evidence\": [\"Responsabilidad declarada: Proveer controles de cifrado para datos sensibles en tránsito y en reposo, registrar y supervisar operaciones sensibles y eventos del sistema, y coordinar la revisión periódica y el seguimiento de vulnerabilidades.\", \"CMPMODERATION --> CMPIDENTITY : autorización administrativa\", \"CMPACCOUNTS --> CMPIDENTITY : autorización administrativa, consulta y cambio de estado de cuentas\"], \"reason\": \"The security component owns encryption, logging, monitoring, and vulnerability review. Privileged account and moderation operations use the identity component for authorization.\"}, {\"req_id\": \"AI-DrivenTextAdventureGame-R012\", \"main_responsibility\": \"Keep core interactions responsive under concurrent load through resource control and timely client feedback.\", \"covered\": 1, \"evidence\": [\"Regular la concurrencia y el consumo de recursos y supervisar los tiempos de respuesta de las operaciones principales.\", \"CMPRUNTIME --> CMPIDENTITY : supervisión de latencia, concurrencia y fallos de acceso\", \"CMPRUNTIME --> CMPADVENTURE : supervisión de tiempos y fallos de las sesiones de juego\", \"informar oportunamente del progreso, resultado o fallo de cada operación.\"], \"reason\": \"Runtime control regulates concurrency and resource use and monitors identity and game-session latency. The client owns timely operation feedback.\"}, {\"req_id\": \"AI-DrivenTextAdventureGame-R013\", \"main_responsibility\": \"Support client operation across device types and OS versions with an interface that adapts to screen size and resolution.\", \"covered\": 1, \"evidence\": [\"note right of CMPCLIENT\\nResponsabilidad declarada: Presentar las funciones comunitarias, administrativas y de juego en los dispositivos y versiones de sistema operativo compatibles. Adaptar la interfaz al tamaño y a la resolución de pantalla\"], \"reason\": \"The presentation client is explicitly assigned device and OS support and interface adaptation to screen size and resolution.\"}, {\"req_id\": \"AI-DrivenTextAdventureGame-R014\", \"main_responsibility\": \"Support maintainable, extensible modules with loose coupling and automated testing.\", \"covered\": 1, \"evidence\": [\"component \\\"Pruebas automatizadas\\\" as CMPTESTS\", \"Responsabilidad declarada: Verificar los módulos en aislamiento y sus interacciones mediante contratos explícitos entre el cliente, los servicios de aplicación, el dominio y la persistencia. Sustituir dependencias en pruebas para comprobar cambios de módulo sin acoplar las pruebas a su implementación interna.\"], \"reason\": \"Explicit contracts define boundaries between modules, and a dedicated automated testing component verifies modules in isolation and through their interactions.\"}]",
      "l2_requirement_coverage_raw_response": "{\n  \"requirement_assessments\": [\n    {\n      \"req_id\": \"AI-DrivenTextAdventureGame-R001\",\n      \"main_responsibility\": \"Manage community account registration, passwords, and sessions, including administrator sessions and login-state persistence.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Responsabilidad declarada: Registrar cuentas comunitarias, gestionar cambios y recuperación de contraseña, iniciar y cerrar sesiones de usuarios y administradores, verificar la identidad administrativa durante el inicio de sesión y comprobar la vigencia de la sesión, el rol y el estado de la cuenta al autorizar operaciones.\",\n        \"CMPIDENTITY --> CMPCOMMUNITYDATA : persistencia de cuentas, roles y sesiones\"\n      ],\n      \"reason\": \"The identity component owns registration, password management, and session operations for both roles and delegates persistence to the repository.\"\n    },\n    {\n      \"req_id\": \"AI-DrivenTextAdventureGame-R002-A\",\n      \"main_responsibility\": \"Store user profiles and support viewing personal homepages and editing avatars and usernames.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Responsabilidad declarada: Gestionar la persistencia de perfiles, mostrar la página personal del usuario y las de otros usuarios, y permitir al titular cambiar su avatar y nombre de usuario.\"\n      ],\n      \"reason\": \"The profile component owns profile persistence, homepage viewing, and edits by the profile owner.\"\n    },\n    {\n      \"req_id\": \"AI-DrivenTextAdventureGame-R002-B\",\n      \"main_responsibility\": \"Record personal browsing history and let users retrieve their own history.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Responsabilidad declarada: Registrar las visitas a contenido comunitario en el historial personal y permitir que cada usuario consulte y vea su propio historial.\",\n        \"CMPHISTORY --> CMPCOMMUNITYDATA : persistencia de historial personal\"\n      ],\n      \"reason\": \"The browsing history component records visits, stores them through the repository, and supports access to one's own history.\"\n    },\n    {\n      \"req_id\": \"AI-DrivenTextAdventureGame-R003\",\n      \"main_responsibility\": \"Distinguish ordinary users from administrators and verify administrator identity at login.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"iniciar y cerrar sesiones de usuarios y administradores, verificar la identidad administrativa durante el inicio de sesión y comprobar la vigencia de la sesión, el rol y el estado de la cuenta al autorizar operaciones.\",\n        \"CMPIDENTITY --> CMPCOMMUNITYDATA : persistencia de cuentas, roles y sesiones\"\n      ],\n      \"reason\": \"The identity component explicitly verifies administrator identity at login and uses persisted roles to distinguish privileges.\"\n    },\n    {\n      \"req_id\": \"AI-DrivenTextAdventureGame-R004-A\",\n      \"main_responsibility\": \"Enable authorized administrators to list, suspend, and restore user accounts.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Responsabilidad declarada: Permitir a administradores autorizados consultar la lista de usuarios, suspender cuentas por infracciones y restablecer cuentas suspendidas. Aplicar los cambios de estado a través del módulo de identidad.\"\n      ],\n      \"reason\": \"The account administration component assigns these operations to authorized administrators and applies account status changes through the identity component.\"\n    },\n    {\n      \"req_id\": \"AI-DrivenTextAdventureGame-R004-B\",\n      \"main_responsibility\": \"Enable administrators to review posts, moderate comments and replies, and handle reports and feedback.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Responsabilidad declarada: Permitir a administradores autorizados consultar y revisar publicaciones, moderar comentarios y respuestas, y tramitar reportes y comentarios de los usuarios sobre el servicio.\"\n      ],\n      \"reason\": \"The moderation component owns post review, comment and reply moderation, and report and feedback handling.\"\n    },\n    {\n      \"req_id\": \"AI-DrivenTextAdventureGame-R005\",\n      \"main_responsibility\": \"Support community search, post lifecycle management, review-status lookup, and homepage recommendations.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Responsabilidad declarada: Publicar, editar y eliminar entradas, mostrar sus detalles y el estado de revisión, buscar por tema, usuario o contenido y generar recomendaciones para la página de inicio.\"\n      ],\n      \"reason\": \"The community posts component explicitly owns post lifecycle operations, search, review-status display, and recommendations.\"\n    },\n    {\n      \"req_id\": \"AI-DrivenTextAdventureGame-R006\",\n      \"main_responsibility\": \"Manage post favorites, comments, and replies, including deletion by their authors.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"CMPCLIENT --> CMPINTERACTIONS : gestión de favoritos, comentarios y respuestas\",\n        \"Responsabilidad declarada: Agregar, consultar y quitar favoritos, crear comentarios y respuestas, verificar su autoría al permitir que los usuarios los eliminen y aplicar las acciones de moderación autorizadas sobre comentarios y respuestas.\"\n      ],\n      \"reason\": \"The post interactions component manages favorites and discussions and checks authorship when users delete their comments or replies.\"\n    },\n    {\n      \"req_id\": \"AI-DrivenTextAdventureGame-R007\",\n      \"main_responsibility\": \"Generate and manage notifications for community events using stored user preferences.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Responsabilidad declarada: Generar notificaciones inicialmente no leídas por comentarios, respuestas y revisiones de publicaciones según las preferencias guardadas de cada usuario. Permitir consultarlas, marcarlas como leídas y eliminarlas.\",\n        \"CMPNOTIFICATIONS --> CMPCOMMUNITYDATA : persistencia de notificaciones y preferencias\"\n      ],\n      \"reason\": \"The notification component owns event-driven creation, read-state changes, and deletion, with repository support for notification and preference storage.\"\n    },\n    {\n      \"req_id\": \"AI-DrivenTextAdventureGame-R008\",\n      \"main_responsibility\": \"Manage the game-save lifecycle with cloud priority, temporary local fallback, and integrity checks.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Responsabilidad declarada: Crear, consultar, eliminar y compartir partidas guardadas, y recuperar el estado para continuar una partida. Verificar la integridad de los datos al recuperarlos y antes de reanudar o compartir una partida. Dar prioridad a la nube y usar el almacenamiento temporal local cuando la nube no esté disponible.\"\n      ],\n      \"reason\": \"The save manager owns save operations and explicitly defines integrity verification and local fallback when cloud storage is unavailable.\"\n    },\n    {\n      \"req_id\": \"AI-DrivenTextAdventureGame-R009\",\n      \"main_responsibility\": \"Advance an AI-driven adventure through player choices while keeping the narrative and game state consistent with the player's background.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"CMPADVENTURE --> CMPNARRATIVE : generación narrativa contextual\",\n        \"establecer el trasfondo del jugador, procesar sus decisiones y aplicar cambios al estado de la partida tras comprobar su coherencia con el trasfondo y la narración.\",\n        \"Responsabilidad declarada: Generar la continuación de la aventura y proponer opciones y cambios de estado a partir del trasfondo, el estado vigente y la decisión del jugador para que el motor evalúe su coherencia.\"\n      ],\n      \"reason\": \"The AI narrative component proposes story and state updates using the background, current state, and player choice. The adventure engine checks consistency before applying state changes.\"\n    },\n    {\n      \"req_id\": \"AI-DrivenTextAdventureGame-R010\",\n      \"main_responsibility\": \"Monitor exceptions, detect and recover from faults, and support continuity during network or server failures.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Controlar y medir la frecuencia de excepciones inesperadas, detectar fallos de red o de servidor y aplicar recuperaciones básicas o modos degradados cuando corresponda.\",\n        \"CMPSAVES --> CMPLOCALSAVES : persistencia temporal por indisponibilidad de la nube\"\n      ],\n      \"reason\": \"Runtime control owns exception monitoring, fault detection, and recovery or degraded operation. Temporary local storage provides a concrete fallback for save continuity.\"\n    },\n    {\n      \"req_id\": \"AI-DrivenTextAdventureGame-R011\",\n      \"main_responsibility\": \"Protect sensitive data and privileged operations through encryption, authorization, vulnerability management, and auditing.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Responsabilidad declarada: Proveer controles de cifrado para datos sensibles en tránsito y en reposo, registrar y supervisar operaciones sensibles y eventos del sistema, y coordinar la revisión periódica y el seguimiento de vulnerabilidades.\",\n        \"CMPMODERATION --> CMPIDENTITY : autorización administrativa\",\n        \"CMPACCOUNTS --> CMPIDENTITY : autorización administrativa, consulta y cambio de estado de cuentas\"\n      ],\n      \"reason\": \"The security component owns encryption, logging, monitoring, and vulnerability review. Privileged account and moderation operations use the identity component for authorization.\"\n    },\n    {\n      \"req_id\": \"AI-DrivenTextAdventureGame-R012\",\n      \"main_responsibility\": \"Keep core interactions responsive under concurrent load through resource control and timely client feedback.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Regular la concurrencia y el consumo de recursos y supervisar los tiempos de respuesta de las operaciones principales.\",\n        \"CMPRUNTIME --> CMPIDENTITY : supervisión de latencia, concurrencia y fallos de acceso\",\n        \"CMPRUNTIME --> CMPADVENTURE : supervisión de tiempos y fallos de las sesiones de juego\",\n        \"informar oportunamente del progreso, resultado o fallo de cada operación.\"\n      ],\n      \"reason\": \"Runtime control regulates concurrency and resource use and monitors identity and game-session latency. The client owns timely operation feedback.\"\n    },\n    {\n      \"req_id\": \"AI-DrivenTextAdventureGame-R013\",\n      \"main_responsibility\": \"Support client operation across device types and OS versions with an interface that adapts to screen size and resolution.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"note right of CMPCLIENT\\nResponsabilidad declarada: Presentar las funciones comunitarias, administrativas y de juego en los dispositivos y versiones de sistema operativo compatibles. Adaptar la interfaz al tamaño y a la resolución de pantalla\"\n      ],\n      \"reason\": \"The presentation client is explicitly assigned device and OS support and interface adaptation to screen size and resolution.\"\n    },\n    {\n      \"req_id\": \"AI-DrivenTextAdventureGame-R014\",\n      \"main_responsibility\": \"Support maintainable, extensible modules with loose coupling and automated testing.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"Pruebas automatizadas\\\" as CMPTESTS\",\n        \"Responsabilidad declarada: Verificar los módulos en aislamiento y sus interacciones mediante contratos explícitos entre el cliente, los servicios de aplicación, el dominio y la persistencia. Sustituir dependencias en pruebas para comprobar cambios de módulo sin acoplar las pruebas a su implementación interna.\"\n      ],\n      \"reason\": \"Explicit contracts define boundaries between modules, and a dedicated automated testing component verifies modules in isolation and through their interactions.\"\n    }\n  ]\n}",
      "l2_input_signature": "177098a82f9ae3ce5ceef899f8483af53db4d429520778511608f164bda669ef",
      "judge_metadata": {
        "transport": "codex-cli",
        "auth": "chatgpt",
        "model": "gpt-6.2-sol",
        "reasoning_effort": "medium"
      }
    }
  },
  "hashes": {
    "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/R2ABench/Dataset/E-R2A/JAVA/AI-DrivenTextAdventureGame/req_final.jsonl": "783f97c3609600933c9dbfc25559d377bf2326ffe9cb423d200b205e45cd1cd4",
    "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/R2ABench/Dataset/E-R2A/JAVA/AI-DrivenTextAdventureGame/AD/ad.puml": "10a5ef4ece9bb8b25e94b8850a10b92866b31ddf565cdc29a2aa1c1e4fc429e5",
    "experimentos/contexto_jsonl_codex_v1/salidas/JAVA/AI-DrivenTextAdventureGame/3_modelo_validado.json": "66810f95a114a9b4080071472e1430bd615a97852ef98813df86b92aa3023abf",
    "experimentos/contexto_jsonl_codex_v1/salidas/JAVA/AI-DrivenTextAdventureGame/4_codigo_final.puml": "e2544467fb17e421e1cdb9d8ca44bf7ae759f809909fced3e53c4a26d69bceb5",
    "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/R2ABench/Dataset/E-R2A/JAVA/AI-DrivenTextAdventureGame/checked_srs.md": "3b6ee635da91b17f9450bc2d41fda492471f7844ae7ce895101dc578cbded743"
  }
}
```


## Tabla comparativa

| # | Lenguaje | Proyecto | Estado operativo | \|R\| entrada | \|R_A\| | \|C\| | \|K\| | Cobertura(R_A) | Revisión estructural | Render SVG | Nodos GT | Relaciones GT | \|C\|/Nodos GT | \|K\|/Rel. GT |
|---:|---|---|---|---:|---:|---:|---:|---:|:---:|:---:|---:|---:|---:|---:|
| 1 | JAVA | AI-DrivenTextAdventureGame | F3 aceptado | 16 | 16 | 18 | 45 | 100.0 % | Conforme | Satisfactorio | 25 | 10 | 0.72 | 4.50 |
| | | **Promedio** | | 16 | 16 | 18 | 45 | 100.0 % | | | 25 | 10 | 0.72 | 4.50 |

## Evaluación R2ABench

L1 jerárquico usa proporciones de 0 a 1. Las cinco dimensiones de L2 usan escala de 1 a 5. ReqCov se informa en porcentaje.

| Proyecto | L1 | Precisión | Recall | F1 | L2 | Completitud | Fidelidad al SRS | Racionalidad | Trazabilidad | Legibilidad | ReqCov % |
|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|
| JAVA/AI-DrivenTextAdventureGame | passed | 0.237 | 0.200 | 0.217 | passed | 2 | 3 | 3 | 3 | 3 | 100.0 |

## Estadísticas descriptivas

| Métrica | n | Media | Mediana | Mín. | Máx. |
|---|---:|---:|---:|---:|---:|
| \|R_A\| (requisitos del modelo) | 1 | 16.0 | 16.0 | 16.0 | 16.0 |
| \|C\| (componentes generados) | 1 | 18.0 | 18.0 | 18.0 | 18.0 |
| \|K\| (conectores generados) | 1 | 45.0 | 45.0 | 45.0 | 45.0 |
| Cobertura(R_A) % | 1 | 100.0 | 100.0 | 100.0 | 100.0 |
| Nodos GT | 1 | 25.0 | 25.0 | 25.0 | 25.0 |
| Relaciones GT | 1 | 10.0 | 10.0 | 10.0 | 10.0 |
| \|C\| / Nodos GT | 1 | 0.72 | 0.72 | 0.72 | 0.72 |
| \|K\| / Relaciones GT | 1 | 4.50 | 4.50 | 4.50 | 4.50 |

## Desglose del Ground Truth (`AD/ad.puml`)

| Proyecto | `rectangle` | `component` | `database` | `package` | `node` | `interface` | **Nodos** | `-->` | `..>` | `--` | `..` | **Relaciones** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| AI-DrivenTextAdventureGame | 19 | 0 | 1 | 5 | 0 | 0 | **25** | 5 | 0 | 0 | 5 | **10** |
| **Promedio** | 19.0 | 0.0 | 1.0 | 5.0 | 0.0 | 0.0 | 25.0 | 5.0 | 0.0 | 0.0 | 5.0 | 10.0 |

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
