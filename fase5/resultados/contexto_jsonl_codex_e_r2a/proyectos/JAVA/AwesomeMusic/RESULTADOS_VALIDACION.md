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
| JAVA/AwesomeMusic | passed | passed | passed | passed | passed | passed | passed | passed | passed |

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

#### JAVA/AwesomeMusic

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
      "CMP_CLASIFICACION": "CMPCLASIFICACION",
      "CMP_CUENTAS_DATOS": "CMPCUENTASDATOS",
      "CMP_ENTRENAMIENTO": "CMPENTRENAMIENTO",
      "CMP_GENERACION": "CMPGENERACION",
      "CMP_IDENTIDAD": "CMPIDENTIDAD",
      "CMP_MODELOS_DATOS": "CMPMODELOSDATOS",
      "CMP_PARTITURAS": "CMPPARTITURAS",
      "CMP_PARTITURAS_DATOS": "CMPPARTITURASDATOS",
      "CMP_PLANIFICADOR": "CMPPLANIFICADOR",
      "CMP_POPULARIDAD": "CMPPOPULARIDAD",
      "CMP_PREFERENCIAS": "CMPPREFERENCIAS",
      "CMP_RECOMENDACIONES": "CMPRECOMENDACIONES",
      "CMP_REPLICACION": "CMPREPLICACION",
      "CMP_RESULTADOS": "CMPRESULTADOS",
      "CMP_TAREAS_DATOS": "CMPTAREASDATOS",
      "CMP_WEB": "CMPWEB"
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
    "input_count": 12,
    "candidate_count": 12,
    "declared_coverage": {
      "universe": "R_A = IDs del candidato (contrato actual F3)",
      "numerator": 12,
      "denominator": 12,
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
        "/tmp/tesis_m2t_bvi7_t6u/candidate.puml"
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
      "duration_seconds": 1.66325826999946
    },
    "render": {
      "command": [
        "/usr/bin/plantuml",
        "-charset",
        "UTF-8",
        "-tsvg",
        "/tmp/tesis_m2t_bvi7_t6u/candidate.puml"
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
      "duration_seconds": 3.7381133819999377,
      "artifact_sha256": "b637ec07e58762789dbea738e363e881ee3fb3333cc7bf7fcb9eddc99bc5d5de",
      "artifact": "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/fase5/resultados/contexto_jsonl_codex_e_r2a/proyectos/JAVA/AwesomeMusic/evidencias_fase5/JAVA_AwesomeMusic_2026-12-01_19-43-50_723317.svg"
    }
  },
  "l1": {
    "status": "passed",
    "metric_variant": "l1-hierarchy-offline-v1",
    "metrics": {
      "l1_metric_version": "l1-hierarchy-offline-v1",
      "l1_status": "completed",
      "l1_reference_node_count": 35,
      "l1_predicted_node_count": 16,
      "l1_reference_edge_count": 2,
      "l1_predicted_edge_count": 32,
      "l1_node_coverage": 0.114286,
      "l1_gen_precision": 0.75,
      "l1_edge_precision": 0.37037,
      "l1_edge_recall": 0.5,
      "l1_edge_f1": 0.425532,
      "l1_boundary_accuracy": 1.0,
      "l1_matched_group_count": 4,
      "l1_structural_similarity": 36.904762,
      "l1_structural_discrepancy": 53,
      "l1_structural_denominator": 84,
      "l1_unmatched_reference_node_count": 31,
      "l1_unmatched_predicted_node_count": 4,
      "l1_matched_node_count": 12,
      "l1_layer_disagreement_count": 0,
      "l1_unmatched_reference_edge_count": 1,
      "l1_unmatched_predicted_edge_count": 17,
      "l1_comparable_reference_edge_count": 2,
      "l1_comparable_predicted_edge_count": 27,
      "l1_covered_reference_edge_count": 1,
      "l1_supported_predicted_edge_count": 10,
      "l1_excluded_internal_reference_edge_count": 0,
      "l1_excluded_internal_predicted_edge_count": 5,
      "l1_reference_grouping_node_count": 1,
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
      "l1_reference_graph_node_count": 36,
      "l1_reference_unanchored_edge_count": 1,
      "l1_reference_included_container_edge_count": 0,
      "l1_predicted_graph_node_count": 21,
      "l1_predicted_unanchored_edge_count": 16,
      "l1_predicted_included_container_edge_count": 0,
      "l1_god_ratio": 0.0
    },
    "edge_audit": {
      "precision": 0.37037037037037035,
      "recall": 0.5,
      "f1": 0.425531914893617,
      "reference_edges": [
        [
          "Awesome Music System::Micro Service Layer",
          "Awesome Music System::Infra Layer"
        ],
        [
          "Awesome Music System::Security Critical Zone::Spring Cloud Gateway",
          "Awesome Music System::Micro Service Layer"
        ]
      ],
      "predicted_edges": [
        [
          "algorithm::Módulo de generación de partituras",
          "business::Servicio de resultados y recuperación"
        ],
        [
          "algorithm::Módulo de generación de partituras",
          "data::Repositorio de parámetros de modelos"
        ],
        [
          "algorithm::Servicio de clasificación de partituras",
          "business::Servicio de resultados y recuperación"
        ],
        [
          "algorithm::Servicio de clasificación de partituras",
          "data::Repositorio de partituras y popularidad"
        ],
        [
          "algorithm::Servicio de entrenamiento de modelos",
          "application::Planificador de tareas"
        ],
        [
          "algorithm::Servicio de entrenamiento de modelos",
          "data::Repositorio de cuentas y preferencias"
        ],
        [
          "algorithm::Servicio de entrenamiento de modelos",
          "data::Repositorio de partituras y popularidad"
        ],
        [
          "algorithm::Servicio de entrenamiento de modelos",
          "data::Repositorio de parámetros de modelos"
        ],
        [
          "application::Planificador de tareas",
          "algorithm::Módulo de generación de partituras"
        ],
        [
          "application::Planificador de tareas",
          "algorithm::Servicio de clasificación de partituras"
        ],
        [
          "application::Planificador de tareas",
          "algorithm::Servicio de entrenamiento de modelos"
        ],
        [
          "application::Planificador de tareas",
          "business::Servicio de recomendaciones"
        ],
        [
          "application::Planificador de tareas",
          "data::Almacén de tareas"
        ],
        [
          "business::Servicio de cuentas e identidad",
          "data::Repositorio de cuentas y preferencias"
        ],
        [
          "business::Servicio de favoritos, seguimientos y listas",
          "data::Repositorio de cuentas y preferencias"
        ],
        [
          "business::Servicio de listas de popularidad",
          "data::Repositorio de cuentas y preferencias"
        ],
        [
          "business::Servicio de listas de popularidad",
          "data::Repositorio de partituras y popularidad"
        ],
        [
          "business::Servicio de partituras",
          "data::Repositorio de partituras y popularidad"
        ],
        [
          "business::Servicio de recomendaciones",
          "data::Repositorio de cuentas y preferencias"
        ],
        [
          "business::Servicio de recomendaciones",
          "data::Repositorio de partituras y popularidad"
        ],
        [
          "business::Servicio de resultados y recuperación",
          "data::Almacén de tareas"
        ],
        [
          "business::Servicio de resultados y recuperación",
          "data::Repositorio de parámetros de modelos"
        ],
        [
          "presentation::Interfaz web",
          "application::Planificador de tareas"
        ],
        [
          "presentation::Interfaz web",
          "business::Servicio de cuentas e identidad"
        ],
        [
          "presentation::Interfaz web",
          "business::Servicio de favoritos, seguimientos y listas"
        ],
        [
          "presentation::Interfaz web",
          "business::Servicio de partituras"
        ],
        [
          "presentation::Interfaz web",
          "business::Servicio de recomendaciones"
        ]
      ],
      "covered_reference_edges": [
        [
          "Awesome Music System::Micro Service Layer",
          "Awesome Music System::Infra Layer"
        ]
      ],
      "supported_predicted_edges": [
        [
          "application::Planificador de tareas",
          "data::Almacén de tareas"
        ],
        [
          "business::Servicio de cuentas e identidad",
          "data::Repositorio de cuentas y preferencias"
        ],
        [
          "business::Servicio de favoritos, seguimientos y listas",
          "data::Repositorio de cuentas y preferencias"
        ],
        [
          "business::Servicio de listas de popularidad",
          "data::Repositorio de cuentas y preferencias"
        ],
        [
          "business::Servicio de listas de popularidad",
          "data::Repositorio de partituras y popularidad"
        ],
        [
          "business::Servicio de partituras",
          "data::Repositorio de partituras y popularidad"
        ],
        [
          "business::Servicio de recomendaciones",
          "data::Repositorio de cuentas y preferencias"
        ],
        [
          "business::Servicio de recomendaciones",
          "data::Repositorio de partituras y popularidad"
        ],
        [
          "business::Servicio de resultados y recuperación",
          "data::Almacén de tareas"
        ],
        [
          "business::Servicio de resultados y recuperación",
          "data::Repositorio de parámetros de modelos"
        ]
      ],
      "unmatched_reference_edges": [
        [
          "Awesome Music System::Security Critical Zone::Spring Cloud Gateway",
          "Awesome Music System::Micro Service Layer"
        ]
      ],
      "unmatched_predicted_edges": [
        [
          "algorithm::Módulo de generación de partituras",
          "business::Servicio de resultados y recuperación"
        ],
        [
          "algorithm::Módulo de generación de partituras",
          "data::Repositorio de parámetros de modelos"
        ],
        [
          "algorithm::Servicio de clasificación de partituras",
          "business::Servicio de resultados y recuperación"
        ],
        [
          "algorithm::Servicio de clasificación de partituras",
          "data::Repositorio de partituras y popularidad"
        ],
        [
          "algorithm::Servicio de entrenamiento de modelos",
          "application::Planificador de tareas"
        ],
        [
          "algorithm::Servicio de entrenamiento de modelos",
          "data::Repositorio de cuentas y preferencias"
        ],
        [
          "algorithm::Servicio de entrenamiento de modelos",
          "data::Repositorio de partituras y popularidad"
        ],
        [
          "algorithm::Servicio de entrenamiento de modelos",
          "data::Repositorio de parámetros de modelos"
        ],
        [
          "application::Planificador de tareas",
          "algorithm::Módulo de generación de partituras"
        ],
        [
          "application::Planificador de tareas",
          "algorithm::Servicio de clasificación de partituras"
        ],
        [
          "application::Planificador de tareas",
          "algorithm::Servicio de entrenamiento de modelos"
        ],
        [
          "application::Planificador de tareas",
          "business::Servicio de recomendaciones"
        ],
        [
          "presentation::Interfaz web",
          "application::Planificador de tareas"
        ],
        [
          "presentation::Interfaz web",
          "business::Servicio de cuentas e identidad"
        ],
        [
          "presentation::Interfaz web",
          "business::Servicio de favoritos, seguimientos y listas"
        ],
        [
          "presentation::Interfaz web",
          "business::Servicio de partituras"
        ],
        [
          "presentation::Interfaz web",
          "business::Servicio de recomendaciones"
        ]
      ],
      "internal_reference_edges": [],
      "internal_predicted_edges": [
        [
          "business::Servicio de recomendaciones",
          "business::Servicio de favoritos, seguimientos y listas"
        ],
        [
          "data::Almacén de tareas",
          "data::Almacenamiento replicado"
        ],
        [
          "data::Repositorio de cuentas y preferencias",
          "data::Almacenamiento replicado"
        ],
        [
          "data::Repositorio de partituras y popularidad",
          "data::Almacenamiento replicado"
        ],
        [
          "data::Repositorio de parámetros de modelos",
          "data::Almacenamiento replicado"
        ]
      ],
      "reference_witnesses": [
        {
          "edge_index": 0,
          "counterpart_index": 13,
          "source_group": 1,
          "target_group": 0
        }
      ],
      "predicted_witnesses": [
        {
          "edge_index": 12,
          "counterpart_index": 0,
          "source_group": 2,
          "target_group": 0
        },
        {
          "edge_index": 13,
          "counterpart_index": 0,
          "source_group": 1,
          "target_group": 0
        },
        {
          "edge_index": 14,
          "counterpart_index": 0,
          "source_group": 3,
          "target_group": 0
        },
        {
          "edge_index": 15,
          "counterpart_index": 0,
          "source_group": 3,
          "target_group": 0
        },
        {
          "edge_index": 16,
          "counterpart_index": 0,
          "source_group": 3,
          "target_group": 0
        },
        {
          "edge_index": 17,
          "counterpart_index": 0,
          "source_group": 3,
          "target_group": 0
        },
        {
          "edge_index": 18,
          "counterpart_index": 0,
          "source_group": 3,
          "target_group": 0
        },
        {
          "edge_index": 19,
          "counterpart_index": 0,
          "source_group": 3,
          "target_group": 0
        },
        {
          "edge_index": 20,
          "counterpart_index": 0,
          "source_group": 3,
          "target_group": 0
        },
        {
          "edge_index": 21,
          "counterpart_index": 0,
          "source_group": 3,
          "target_group": 0
        }
      ],
      "reference_endpoint_anchors": {
        "Awesome Music System::Infra Layer": [
          0
        ],
        "Awesome Music System::Infra Layer::MySQL": [
          0
        ],
        "Awesome Music System::Infra Layer::Prometheus": [],
        "Awesome Music System::Infra Layer::RabbitMQ": [],
        "Awesome Music System::Infra Layer::Redis": [],
        "Awesome Music System::Micro Service Layer": [
          1,
          2,
          3
        ],
        "Awesome Music System::Micro Service Layer::service-auth": [
          1
        ],
        "Awesome Music System::Micro Service Layer::service-auth::auth1": [],
        "Awesome Music System::Micro Service Layer::service-auth::auth2": [],
        "Awesome Music System::Micro Service Layer::service-auth::auth3": [],
        "Awesome Music System::Micro Service Layer::service-discovery": [],
        "Awesome Music System::Micro Service Layer::service-discovery::discovery1": [],
        "Awesome Music System::Micro Service Layer::service-discovery::discovery2": [],
        "Awesome Music System::Micro Service Layer::service-discovery::discovery3": [],
        "Awesome Music System::Micro Service Layer::service-scheduler": [
          2
        ],
        "Awesome Music System::Micro Service Layer::service-scheduler::scheduler1": [],
        "Awesome Music System::Micro Service Layer::service-scheduler::scheduler2": [],
        "Awesome Music System::Micro Service Layer::service-scheduler::scheduler3": [],
        "Awesome Music System::Micro Service Layer::service-web": [
          3
        ],
        "Awesome Music System::Micro Service Layer::service-web::web1": [],
        "Awesome Music System::Micro Service Layer::service-web::web2": [],
        "Awesome Music System::Micro Service Layer::service-web::web3": [],
        "Awesome Music System::Security Critical Zone": [],
        "Awesome Music System::Security Critical Zone::Nginx Cluster": [],
        "Awesome Music System::Security Critical Zone::Nginx Cluster::Nginx1": [],
        "Awesome Music System::Security Critical Zone::Nginx Cluster::Nginx2": [],
        "Awesome Music System::Security Critical Zone::Nginx Cluster::Nginx3": [],
        "Awesome Music System::Security Critical Zone::Spring Cloud Gateway": [],
        "Awesome Music System::Security Critical Zone::Spring Cloud Gateway::gateway1": [],
        "Awesome Music System::Security Critical Zone::Spring Cloud Gateway::gateway2": [],
        "Awesome Music System::Security Critical Zone::Spring Cloud Gateway::gateway3": [],
        "Awesome Music System::Security Critical Zone::Static Resource Server": [],
        "Awesome Music System::Security Critical Zone::Static Resource Server::Static Server1": [],
        "Awesome Music System::Security Critical Zone::Static Resource Server::Static Server2": [],
        "Awesome Music System::Security Critical Zone::Static Resource Server::Static Server3": [],
        "Global::Awesome Music System": [
          0,
          1,
          2,
          3
        ]
      },
      "predicted_endpoint_anchors": {
        "Global::algorithm": [],
        "Global::application": [
          2
        ],
        "Global::business": [
          1,
          3
        ],
        "Global::data": [
          0
        ],
        "Global::presentation": [],
        "algorithm::Módulo de generación de partituras": [],
        "algorithm::Servicio de clasificación de partituras": [],
        "algorithm::Servicio de entrenamiento de modelos": [],
        "application::Planificador de tareas": [
          2
        ],
        "business::Servicio de cuentas e identidad": [
          1
        ],
        "business::Servicio de favoritos, seguimientos y listas": [
          3
        ],
        "business::Servicio de listas de popularidad": [
          3
        ],
        "business::Servicio de partituras": [
          3
        ],
        "business::Servicio de recomendaciones": [
          3
        ],
        "business::Servicio de resultados y recuperación": [
          3
        ],
        "data::Almacenamiento replicado": [
          0
        ],
        "data::Almacén de tareas": [
          0
        ],
        "data::Repositorio de cuentas y preferencias": [
          0
        ],
        "data::Repositorio de partituras y popularidad": [
          0
        ],
        "data::Repositorio de parámetros de modelos": [
          0
        ],
        "presentation::Interfaz web": []
      },
      "reference_unanchored_edges": [
        [
          "Awesome Music System::Security Critical Zone::Spring Cloud Gateway",
          "Awesome Music System::Micro Service Layer"
        ]
      ],
      "predicted_unanchored_edges": [
        [
          "algorithm::Módulo de generación de partituras",
          "business::Servicio de resultados y recuperación"
        ],
        [
          "algorithm::Módulo de generación de partituras",
          "data::Repositorio de parámetros de modelos"
        ],
        [
          "algorithm::Servicio de clasificación de partituras",
          "business::Servicio de resultados y recuperación"
        ],
        [
          "algorithm::Servicio de clasificación de partituras",
          "data::Repositorio de partituras y popularidad"
        ],
        [
          "algorithm::Servicio de entrenamiento de modelos",
          "application::Planificador de tareas"
        ],
        [
          "algorithm::Servicio de entrenamiento de modelos",
          "data::Repositorio de cuentas y preferencias"
        ],
        [
          "algorithm::Servicio de entrenamiento de modelos",
          "data::Repositorio de partituras y popularidad"
        ],
        [
          "algorithm::Servicio de entrenamiento de modelos",
          "data::Repositorio de parámetros de modelos"
        ],
        [
          "application::Planificador de tareas",
          "algorithm::Módulo de generación de partituras"
        ],
        [
          "application::Planificador de tareas",
          "algorithm::Servicio de clasificación de partituras"
        ],
        [
          "application::Planificador de tareas",
          "algorithm::Servicio de entrenamiento de modelos"
        ],
        [
          "presentation::Interfaz web",
          "application::Planificador de tareas"
        ],
        [
          "presentation::Interfaz web",
          "business::Servicio de cuentas e identidad"
        ],
        [
          "presentation::Interfaz web",
          "business::Servicio de favoritos, seguimientos y listas"
        ],
        [
          "presentation::Interfaz web",
          "business::Servicio de partituras"
        ],
        [
          "presentation::Interfaz web",
          "business::Servicio de recomendaciones"
        ]
      ]
    },
    "alignment_source": "judge",
    "alignment_file": "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/fase5/resultados/contexto_jsonl_codex_e_r2a/proyectos/JAVA/AwesomeMusic/evidencias_benchmark/l1-f71c1def0d373d536ba188824fc20d927e74d11b67c2db856cca3f419f65d916.json",
    "alignment_provenance": {
      "fingerprint": "1350520e20b12447cc304c4fad2efec04d320b3ab45184598e95453f63c6de51",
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
    "alignment_data_sha256": "00c85f8c5c870da7b507c0e59465d3724557c9bb41cdd68b1292a1d8f4f36e02"
  },
  "l2": {
    "status": "passed",
    "model": "gpt-6.2-sol",
    "source": "judge",
    "evidence_file": "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/fase5/resultados/contexto_jsonl_codex_e_r2a/proyectos/JAVA/AwesomeMusic/evidencias_benchmark/l2-c3d8e9776a1b52253eef3aad2e6f356a6ba3be195e324b127d675bd51c25fe66.json",
    "metrics": {
      "l2_status": "completed",
      "l2_completeness_score": 2,
      "l2_completeness_reasoning": "Faltan la puerta de enlace de NFR-020, el balanceo de NFR-025, la asignación a las cuatro máquinas virtuales de C-010 y los protocolos de C-012. El diagrama tampoco identifica RabbitMQ, Hadoop, etcd ni Nginx (C-011). Almacenamiento replicado omite el factor de tres réplicas de NFR-021. El Planificador omite las 02:00 de FR-016 y la condición de que el algoritmo esté libre en FR-017. La Interfaz web carece de un recorrido explícito para recuperar la partitura generada de FR-005, y el Servicio de listas de popularidad carece del disparador por acceso de FR-018. Para la métrica ASR se ponderaron por igual 16 grupos, con crédito de 0,5 por representación parcial. Obtuvieron crédito parcial la separación de módulos, la generación, el entrenamiento, la clasificación y recomendación, la planificación fiable, la replicación, la disponibilidad y el bajo acoplamiento. La usabilidad obtuvo crédito completo por los flujos sencillos, avisos y orientación de la Interfaz web. Quedaron sin crédito las pilas de desarrollo, el entorno y los protocolos, las metas de latencia web, el aislamiento de red, la capacidad web, el balanceo y la calidad y diversidad musical.",
      "l2_faithfulness_score": 3,
      "l2_faithfulness_reasoning": "La capa business asigna la generación de recomendaciones a un componente que también atiende consultas web, aunque FR-015 asigna el cálculo al módulo de algoritmo. FR-013 y FR-014 respaldan avisos al backend, pero no establecen un Servicio de resultados y recuperación independiente ni que este registre las incidencias de clasificación en el Almacén de tareas. FR-018 no especifica favoritos y seguimientos como insumos de los rankings, y FR-015 respalda calcular similitud, pero no consultarla como dato persistido. Para estimar la tasa se revisaron 16 componentes y 32 relaciones. Se contabilizaron 11 elementos sin respaldo suficiente para la decisión concreta que representan: la ubicación de Recomendaciones, el servicio independiente de Resultados, los cuatro enlaces directos de despacho del Planificador, el acceso directo desde la Interfaz web al Planificador, las consultas de insumos de Popularidad y de similitud, el registro de incidencias de clasificación en el Almacén de tareas y la replicación de ese almacén. El resto conserva decisiones reconocibles del SRS, como la persistencia de parámetros por usuario y el aviso de restauración tras dos fallos.",
      "l2_architectural_rationality_score": 2,
      "l2_architectural_rationality_reasoning": "El Planificador agrupa cola, estados y registros detrás de Almacén de tareas y muestra cuatro enlaces directos de despacho y sondeo. El diseño deja indeterminado cómo interviene RabbitMQ en la entrega fiable de FR-016 y FR-017. La Interfaz web solicita trabajos al Planificador sin mostrar la frontera de backend ni la puerta de enlace de NFR-020. El Servicio de recomendaciones mezcla el cálculo de FR-015 con la consulta de FR-008 y deja sin una ruta clara la actualización diaria de las listas que se sirven en la web. La generación encolada es una separación pertinente, pero falta distinguir el acuse de solicitud del resultado para evaluar los 200 ms web de NFR-007 y el minuto del algoritmo de NFR-013. El almacenamiento replicado solo representa una parte de NFR-022, ya que faltan la redundancia de servicios y el comportamiento ante particiones.",
      "l2_traceability_score": 3,
      "l2_traceability_reasoning": "Los identificadores AwesomeMusic-R001 a AwesomeMusic-R015 que aparecen en las notas no están definidos en el SRS suministrado. Los identificadores fuente FR, DR, NFR y C citados sí existen, y algunas correspondencias son precisas, como FR-014 y DR-013 para Clasificación. Otras se aplican en bloque a responsabilidades que no sustentan. FR-006 y DR-004 tratan la persistencia de partituras y no justifican el Repositorio de parámetros de modelos. DR-010 exige cinco semillas para generación y no sustenta su uso como fuente de entrenamiento. NFR-022 expresa disponibilidad del sistema y no demuestra que la Interfaz web o el Almacén de tareas implementen esa propiedad. Las flechas carecen de trazas propias, lo que dificulta verificar decisiones como el despacho directo y la consulta de similitud.",
      "l2_readability_score": 3,
      "l2_readability_reasoning": "Las notas repiten grupos extensos de IDs, especialmente las de Interfaz web, Planificador y los repositorios, y las etiquetas de flecha con guiones bajos dificultan el escaneo. Los paquetes distinguen presentación, aplicación, negocio, datos y algoritmo, pero dispersan la frontera del backend descrita en el SRS. El Almacén de tareas reúne cola, estado y registros bajo un único rótulo, y la ubicación de Recomendaciones en business vuelve ambiguo qué parte calcula recomendaciones y cuál las sirve. Los nombres de los componentes permiten seguir los recorridos principales de cuentas, partituras y entrenamiento.",
      "l2_asr_coverage": 0.3125,
      "l2_unsupported_inference_rate": 0.2292,
      "l2_raw_json": "{\"scores\": {\"completeness\": {\"score\": 2, \"reasoning\": \"Faltan la puerta de enlace de NFR-020, el balanceo de NFR-025, la asignación a las cuatro máquinas virtuales de C-010 y los protocolos de C-012. El diagrama tampoco identifica RabbitMQ, Hadoop, etcd ni Nginx (C-011). Almacenamiento replicado omite el factor de tres réplicas de NFR-021. El Planificador omite las 02:00 de FR-016 y la condición de que el algoritmo esté libre en FR-017. La Interfaz web carece de un recorrido explícito para recuperar la partitura generada de FR-005, y el Servicio de listas de popularidad carece del disparador por acceso de FR-018. Para la métrica ASR se ponderaron por igual 16 grupos, con crédito de 0,5 por representación parcial. Obtuvieron crédito parcial la separación de módulos, la generación, el entrenamiento, la clasificación y recomendación, la planificación fiable, la replicación, la disponibilidad y el bajo acoplamiento. La usabilidad obtuvo crédito completo por los flujos sencillos, avisos y orientación de la Interfaz web. Quedaron sin crédito las pilas de desarrollo, el entorno y los protocolos, las metas de latencia web, el aislamiento de red, la capacidad web, el balanceo y la calidad y diversidad musical.\"}, \"faithfulness\": {\"score\": 3, \"reasoning\": \"La capa business asigna la generación de recomendaciones a un componente que también atiende consultas web, aunque FR-015 asigna el cálculo al módulo de algoritmo. FR-013 y FR-014 respaldan avisos al backend, pero no establecen un Servicio de resultados y recuperación independiente ni que este registre las incidencias de clasificación en el Almacén de tareas. FR-018 no especifica favoritos y seguimientos como insumos de los rankings, y FR-015 respalda calcular similitud, pero no consultarla como dato persistido. Para estimar la tasa se revisaron 16 componentes y 32 relaciones. Se contabilizaron 11 elementos sin respaldo suficiente para la decisión concreta que representan: la ubicación de Recomendaciones, el servicio independiente de Resultados, los cuatro enlaces directos de despacho del Planificador, el acceso directo desde la Interfaz web al Planificador, las consultas de insumos de Popularidad y de similitud, el registro de incidencias de clasificación en el Almacén de tareas y la replicación de ese almacén. El resto conserva decisiones reconocibles del SRS, como la persistencia de parámetros por usuario y el aviso de restauración tras dos fallos.\"}, \"architectural_rationality\": {\"score\": 2, \"reasoning\": \"El Planificador agrupa cola, estados y registros detrás de Almacén de tareas y muestra cuatro enlaces directos de despacho y sondeo. El diseño deja indeterminado cómo interviene RabbitMQ en la entrega fiable de FR-016 y FR-017. La Interfaz web solicita trabajos al Planificador sin mostrar la frontera de backend ni la puerta de enlace de NFR-020. El Servicio de recomendaciones mezcla el cálculo de FR-015 con la consulta de FR-008 y deja sin una ruta clara la actualización diaria de las listas que se sirven en la web. La generación encolada es una separación pertinente, pero falta distinguir el acuse de solicitud del resultado para evaluar los 200 ms web de NFR-007 y el minuto del algoritmo de NFR-013. El almacenamiento replicado solo representa una parte de NFR-022, ya que faltan la redundancia de servicios y el comportamiento ante particiones.\"}, \"traceability\": {\"score\": 3, \"reasoning\": \"Los identificadores AwesomeMusic-R001 a AwesomeMusic-R015 que aparecen en las notas no están definidos en el SRS suministrado. Los identificadores fuente FR, DR, NFR y C citados sí existen, y algunas correspondencias son precisas, como FR-014 y DR-013 para Clasificación. Otras se aplican en bloque a responsabilidades que no sustentan. FR-006 y DR-004 tratan la persistencia de partituras y no justifican el Repositorio de parámetros de modelos. DR-010 exige cinco semillas para generación y no sustenta su uso como fuente de entrenamiento. NFR-022 expresa disponibilidad del sistema y no demuestra que la Interfaz web o el Almacén de tareas implementen esa propiedad. Las flechas carecen de trazas propias, lo que dificulta verificar decisiones como el despacho directo y la consulta de similitud.\"}, \"readability\": {\"score\": 3, \"reasoning\": \"Las notas repiten grupos extensos de IDs, especialmente las de Interfaz web, Planificador y los repositorios, y las etiquetas de flecha con guiones bajos dificultan el escaneo. Los paquetes distinguen presentación, aplicación, negocio, datos y algoritmo, pero dispersan la frontera del backend descrita en el SRS. El Almacén de tareas reúne cola, estado y registros bajo un único rótulo, y la ubicación de Recomendaciones en business vuelve ambiguo qué parte calcula recomendaciones y cuál las sirve. Los nombres de los componentes permiten seguir los recorridos principales de cuentas, partituras y entrenamiento.\"}}, \"metrics\": {\"asr_coverage\": 0.3125, \"unsupported_inference_rate\": 0.2292}}",
      "l2_raw_response": "{\n  \"scores\": {\n    \"completeness\": {\n      \"score\": 2,\n      \"reasoning\": \"Faltan la puerta de enlace de NFR-020, el balanceo de NFR-025, la asignación a las cuatro máquinas virtuales de C-010 y los protocolos de C-012. El diagrama tampoco identifica RabbitMQ, Hadoop, etcd ni Nginx (C-011). Almacenamiento replicado omite el factor de tres réplicas de NFR-021. El Planificador omite las 02:00 de FR-016 y la condición de que el algoritmo esté libre en FR-017. La Interfaz web carece de un recorrido explícito para recuperar la partitura generada de FR-005, y el Servicio de listas de popularidad carece del disparador por acceso de FR-018. Para la métrica ASR se ponderaron por igual 16 grupos, con crédito de 0,5 por representación parcial. Obtuvieron crédito parcial la separación de módulos, la generación, el entrenamiento, la clasificación y recomendación, la planificación fiable, la replicación, la disponibilidad y el bajo acoplamiento. La usabilidad obtuvo crédito completo por los flujos sencillos, avisos y orientación de la Interfaz web. Quedaron sin crédito las pilas de desarrollo, el entorno y los protocolos, las metas de latencia web, el aislamiento de red, la capacidad web, el balanceo y la calidad y diversidad musical.\"\n    },\n    \"faithfulness\": {\n      \"score\": 3,\n      \"reasoning\": \"La capa business asigna la generación de recomendaciones a un componente que también atiende consultas web, aunque FR-015 asigna el cálculo al módulo de algoritmo. FR-013 y FR-014 respaldan avisos al backend, pero no establecen un Servicio de resultados y recuperación independiente ni que este registre las incidencias de clasificación en el Almacén de tareas. FR-018 no especifica favoritos y seguimientos como insumos de los rankings, y FR-015 respalda calcular similitud, pero no consultarla como dato persistido. Para estimar la tasa se revisaron 16 componentes y 32 relaciones. Se contabilizaron 11 elementos sin respaldo suficiente para la decisión concreta que representan: la ubicación de Recomendaciones, el servicio independiente de Resultados, los cuatro enlaces directos de despacho del Planificador, el acceso directo desde la Interfaz web al Planificador, las consultas de insumos de Popularidad y de similitud, el registro de incidencias de clasificación en el Almacén de tareas y la replicación de ese almacén. El resto conserva decisiones reconocibles del SRS, como la persistencia de parámetros por usuario y el aviso de restauración tras dos fallos.\"\n    },\n    \"architectural_rationality\": {\n      \"score\": 2,\n      \"reasoning\": \"El Planificador agrupa cola, estados y registros detrás de Almacén de tareas y muestra cuatro enlaces directos de despacho y sondeo. El diseño deja indeterminado cómo interviene RabbitMQ en la entrega fiable de FR-016 y FR-017. La Interfaz web solicita trabajos al Planificador sin mostrar la frontera de backend ni la puerta de enlace de NFR-020. El Servicio de recomendaciones mezcla el cálculo de FR-015 con la consulta de FR-008 y deja sin una ruta clara la actualización diaria de las listas que se sirven en la web. La generación encolada es una separación pertinente, pero falta distinguir el acuse de solicitud del resultado para evaluar los 200 ms web de NFR-007 y el minuto del algoritmo de NFR-013. El almacenamiento replicado solo representa una parte de NFR-022, ya que faltan la redundancia de servicios y el comportamiento ante particiones.\"\n    },\n    \"traceability\": {\n      \"score\": 3,\n      \"reasoning\": \"Los identificadores AwesomeMusic-R001 a AwesomeMusic-R015 que aparecen en las notas no están definidos en el SRS suministrado. Los identificadores fuente FR, DR, NFR y C citados sí existen, y algunas correspondencias son precisas, como FR-014 y DR-013 para Clasificación. Otras se aplican en bloque a responsabilidades que no sustentan. FR-006 y DR-004 tratan la persistencia de partituras y no justifican el Repositorio de parámetros de modelos. DR-010 exige cinco semillas para generación y no sustenta su uso como fuente de entrenamiento. NFR-022 expresa disponibilidad del sistema y no demuestra que la Interfaz web o el Almacén de tareas implementen esa propiedad. Las flechas carecen de trazas propias, lo que dificulta verificar decisiones como el despacho directo y la consulta de similitud.\"\n    },\n    \"readability\": {\n      \"score\": 3,\n      \"reasoning\": \"Las notas repiten grupos extensos de IDs, especialmente las de Interfaz web, Planificador y los repositorios, y las etiquetas de flecha con guiones bajos dificultan el escaneo. Los paquetes distinguen presentación, aplicación, negocio, datos y algoritmo, pero dispersan la frontera del backend descrita en el SRS. El Almacén de tareas reúne cola, estado y registros bajo un único rótulo, y la ubicación de Recomendaciones en business vuelve ambiguo qué parte calcula recomendaciones y cuál las sirve. Los nombres de los componentes permiten seguir los recorridos principales de cuentas, partituras y entrenamiento.\"\n    }\n  },\n  \"metrics\": {\n    \"asr_coverage\": 0.3125,\n    \"unsupported_inference_rate\": 0.2292\n  }\n}",
      "l2_normalized_json": "{\"scores\": {\"completeness\": {\"score\": 2, \"reasoning\": \"Faltan la puerta de enlace de NFR-020, el balanceo de NFR-025, la asignación a las cuatro máquinas virtuales de C-010 y los protocolos de C-012. El diagrama tampoco identifica RabbitMQ, Hadoop, etcd ni Nginx (C-011). Almacenamiento replicado omite el factor de tres réplicas de NFR-021. El Planificador omite las 02:00 de FR-016 y la condición de que el algoritmo esté libre en FR-017. La Interfaz web carece de un recorrido explícito para recuperar la partitura generada de FR-005, y el Servicio de listas de popularidad carece del disparador por acceso de FR-018. Para la métrica ASR se ponderaron por igual 16 grupos, con crédito de 0,5 por representación parcial. Obtuvieron crédito parcial la separación de módulos, la generación, el entrenamiento, la clasificación y recomendación, la planificación fiable, la replicación, la disponibilidad y el bajo acoplamiento. La usabilidad obtuvo crédito completo por los flujos sencillos, avisos y orientación de la Interfaz web. Quedaron sin crédito las pilas de desarrollo, el entorno y los protocolos, las metas de latencia web, el aislamiento de red, la capacidad web, el balanceo y la calidad y diversidad musical.\"}, \"faithfulness\": {\"score\": 3, \"reasoning\": \"La capa business asigna la generación de recomendaciones a un componente que también atiende consultas web, aunque FR-015 asigna el cálculo al módulo de algoritmo. FR-013 y FR-014 respaldan avisos al backend, pero no establecen un Servicio de resultados y recuperación independiente ni que este registre las incidencias de clasificación en el Almacén de tareas. FR-018 no especifica favoritos y seguimientos como insumos de los rankings, y FR-015 respalda calcular similitud, pero no consultarla como dato persistido. Para estimar la tasa se revisaron 16 componentes y 32 relaciones. Se contabilizaron 11 elementos sin respaldo suficiente para la decisión concreta que representan: la ubicación de Recomendaciones, el servicio independiente de Resultados, los cuatro enlaces directos de despacho del Planificador, el acceso directo desde la Interfaz web al Planificador, las consultas de insumos de Popularidad y de similitud, el registro de incidencias de clasificación en el Almacén de tareas y la replicación de ese almacén. El resto conserva decisiones reconocibles del SRS, como la persistencia de parámetros por usuario y el aviso de restauración tras dos fallos.\"}, \"architectural_rationality\": {\"score\": 2, \"reasoning\": \"El Planificador agrupa cola, estados y registros detrás de Almacén de tareas y muestra cuatro enlaces directos de despacho y sondeo. El diseño deja indeterminado cómo interviene RabbitMQ en la entrega fiable de FR-016 y FR-017. La Interfaz web solicita trabajos al Planificador sin mostrar la frontera de backend ni la puerta de enlace de NFR-020. El Servicio de recomendaciones mezcla el cálculo de FR-015 con la consulta de FR-008 y deja sin una ruta clara la actualización diaria de las listas que se sirven en la web. La generación encolada es una separación pertinente, pero falta distinguir el acuse de solicitud del resultado para evaluar los 200 ms web de NFR-007 y el minuto del algoritmo de NFR-013. El almacenamiento replicado solo representa una parte de NFR-022, ya que faltan la redundancia de servicios y el comportamiento ante particiones.\"}, \"traceability\": {\"score\": 3, \"reasoning\": \"Los identificadores AwesomeMusic-R001 a AwesomeMusic-R015 que aparecen en las notas no están definidos en el SRS suministrado. Los identificadores fuente FR, DR, NFR y C citados sí existen, y algunas correspondencias son precisas, como FR-014 y DR-013 para Clasificación. Otras se aplican en bloque a responsabilidades que no sustentan. FR-006 y DR-004 tratan la persistencia de partituras y no justifican el Repositorio de parámetros de modelos. DR-010 exige cinco semillas para generación y no sustenta su uso como fuente de entrenamiento. NFR-022 expresa disponibilidad del sistema y no demuestra que la Interfaz web o el Almacén de tareas implementen esa propiedad. Las flechas carecen de trazas propias, lo que dificulta verificar decisiones como el despacho directo y la consulta de similitud.\"}, \"readability\": {\"score\": 3, \"reasoning\": \"Las notas repiten grupos extensos de IDs, especialmente las de Interfaz web, Planificador y los repositorios, y las etiquetas de flecha con guiones bajos dificultan el escaneo. Los paquetes distinguen presentación, aplicación, negocio, datos y algoritmo, pero dispersan la frontera del backend descrita en el SRS. El Almacén de tareas reúne cola, estado y registros bajo un único rótulo, y la ubicación de Recomendaciones en business vuelve ambiguo qué parte calcula recomendaciones y cuál las sirve. Los nombres de los componentes permiten seguir los recorridos principales de cuentas, partituras y entrenamiento.\"}}, \"metrics\": {\"asr_coverage\": 0.3125, \"unsupported_inference_rate\": 0.2292}}",
      "l2_format_repaired": false,
      "l2_error": null,
      "l2_requirement_coverage": 1.0,
      "l2_requirement_coverage_percent": 100.0,
      "l2_requirement_coverage_status": "completed",
      "l2_requirement_coverage_error": null,
      "l2_requirement_coverage_version": "reqcov-main-responsibility-v1",
      "l2_requirement_count": 12,
      "l2_covered_requirement_count": 12,
      "l2_requirement_assessments_json": "[{\"req_id\": \"AwesomeMusic-R001\", \"main_responsibility\": \"Account registration and login with identity validation, duplicate-account checks, and failure feedback.\", \"covered\": 1, \"evidence\": [\"CMPWEB --> CMPIDENTIDAD : registro_e_inicio_de_sesion\", \"Validar la identidad, comprobar si la cuenta ya existe y devolver información sobre los fallos de registro o inicio de sesión.\"], \"reason\": \"The web interface routes registration and login to the identity service, which is responsible for validation, duplicate checks, and failure feedback.\"}, {\"req_id\": \"AwesomeMusic-R002\", \"main_responsibility\": \"Manage and persist score favorites, user follows, model favorites, and personal model lists.\", \"covered\": 1, \"evidence\": [\"Añadir y quitar partituras de favoritos, seguir y dejar de seguir a usuarios, marcar modelos como favoritos y gestionar listas personales de modelos.\", \"CMPPREFERENCIAS --> CMPCUENTASDATOS : consulta_y_persistencia_de_preferencias\"], \"reason\": \"The preferences service manages favorites, follows, and model lists and uses the accounts and preferences repository to persist changes.\"}, {\"req_id\": \"AwesomeMusic-R003\", \"main_responsibility\": \"Generate scores through the web using a selected model and source music, then support upload and persistent storage.\", \"covered\": 1, \"evidence\": [\"Permitir elegir un modelo y música de origen, solicitar la generación y cargar la partitura resultante.\", \"CMPPLANIFICADOR --> CMPGENERACION : despacho_y_consulta_de_estado_de_generacion\", \"Recibir cargas de partituras generadas y guardarlas de forma persistente.\"], \"reason\": \"The web interface handles model and source selection, the scheduler dispatches generation, and the score service persists uploaded results.\"}, {\"req_id\": \"AwesomeMusic-R004\", \"main_responsibility\": \"Support score discovery and retrieval through song-name search, hot-chart browsing, and downloads.\", \"covered\": 1, \"evidence\": [\"CMPWEB --> CMPPARTITURAS : carga_busqueda_consulta_y_descarga\", \"Buscar por nombre de canción, proporcionar las listas de popularidad de partituras y entregar las partituras solicitadas para su descarga.\"], \"reason\": \"The score service explicitly provides song-name search, score popularity charts, and downloads through the web interface.\"}, {\"req_id\": \"AwesomeMusic-R005\", \"main_responsibility\": \"Provide personalized recommendation lists using favorites, follows, and similarity, with random selection when no playlist exists.\", \"covered\": 1, \"evidence\": [\"Generar y proporcionar listas personalizadas a partir de favoritos, seguimientos e información de similitud. Usar una selección aleatoria cuando el usuario carezca de lista de reproducción.\", \"CMPWEB --> CMPRECOMENDACIONES : consulta_de_recomendaciones\"], \"reason\": \"The recommendation service provides personalized lists through the web interface and explicitly handles the missing-playlist case with random selection.\"}, {\"req_id\": \"AwesomeMusic-R006\", \"main_responsibility\": \"Train and update per-user generation models daily from playlists, with MIDI-to-ABC preprocessing, parameter persistence, and scheduler notification on conversion failure.\", \"covered\": 1, \"evidence\": [\"Ejecutar el entrenamiento diario y actualizar los modelos de generación por usuario a partir de sus listas de reproducción. Convertir MIDI a ABC como preprocesamiento, guardar los parámetros del modelo y avisar al planificador si falla la conversión.\"], \"reason\": \"The training service explicitly owns daily playlist-based model updates, preprocessing, parameter storage, and conversion-failure reporting to the scheduler.\"}, {\"req_id\": \"AwesomeMusic-R007\", \"main_responsibility\": \"Generate MIDI from a seed score through conversion and track-seed extraction, with a conversion retry and backend parameter recovery after two failures.\", \"covered\": 1, \"evidence\": [\"Convertir la partitura semilla, extraer una semilla por pista y usar el modelo seleccionado para generar una partitura MIDI. Reintentar una conversión fallida y avisar al backend para restaurar los parámetros del modelo si fallan ambos intentos.\", \"CMPRESULTADOS --> CMPMODELOSDATOS : restauracion_de_parametros_anteriores\"], \"reason\": \"The generation module owns the seed-to-MIDI flow and retry, and the results and recovery service restores the previous model parameters.\"}, {\"req_id\": \"AwesomeMusic-R008\", \"main_responsibility\": \"Classify all scores using generated representations, persist their labels, and report MIDI conversion failures to the backend.\", \"covered\": 1, \"evidence\": [\"Generar representaciones para todas las partituras, clasificarlas mediante esas representaciones, guardar sus etiquetas y avisar al backend si falla una conversión MIDI.\", \"CMPCLASIFICACION --> CMPPARTITURASDATOS : lectura_de_partituras_y_persistencia_de_etiquetas\", \"CMPCLASIFICACION --> CMPRESULTADOS : aviso_de_fallo_de_conversion\"], \"reason\": \"The classification service generates and uses score representations, writes labels to the score repository, and reports conversion failures to the results service.\"}, {\"req_id\": \"AwesomeMusic-R009\", \"main_responsibility\": \"Update score and user hot charts using attention and popularity rules.\", \"covered\": 1, \"evidence\": [\"Calcular y actualizar las listas de popularidad de partituras y usuarios mediante las reglas de atención y popularidad.\"], \"reason\": \"The popularity service is explicitly responsible for calculating and updating both charts using the specified rules.\"}, {\"req_id\": \"AwesomeMusic-R010\", \"main_responsibility\": \"Orchestrate daily and user-triggered training, classification, recommendation, and generation jobs through queuing, status polling, logging, and retries.\", \"covered\": 1, \"evidence\": [\"Encolar tareas diarias y solicitadas por usuarios. Despachar trabajos de entrenamiento, clasificación, recomendación y generación, consultar periódicamente su estado, registrar su ejecución y gestionar reintentos.\", \"CMPPLANIFICADOR --> CMPTAREASDATOS : gestion_de_cola_estados_intentos_y_registros\"], \"reason\": \"The scheduler coordinates all four job types and uses the task store to track the queue, status, retry attempts, and execution logs.\"}, {\"req_id\": \"AwesomeMusic-R014\", \"main_responsibility\": \"Support continued use during partial failures through replicated storage.\", \"covered\": 1, \"evidence\": [\"Mantener réplicas de los datos persistentes y atender operaciones mediante las réplicas disponibles durante fallos parciales.\", \"Mostrar la respuesta de las operaciones y mantener accesibles las funciones disponibles durante fallos parciales.\"], \"reason\": \"The storage component serves operations from available replicas, and the web interface is assigned responsibility for keeping available functions accessible.\"}, {\"req_id\": \"AwesomeMusic-R015\", \"main_responsibility\": \"Provide simple, beginner-friendly interactions with instructions, prompts, and guidance.\", \"covered\": 1, \"evidence\": [\"note right of CMPWEB\\nResponsabilidad declarada: Presentar flujos sencillos con instrucciones, avisos y orientación para principiantes.\"], \"reason\": \"The web interface has an explicit responsibility to provide simple workflows and in-context guidance for beginners.\"}]",
      "l2_requirement_coverage_raw_response": "{\n  \"requirement_assessments\": [\n    {\n      \"req_id\": \"AwesomeMusic-R001\",\n      \"main_responsibility\": \"Account registration and login with identity validation, duplicate-account checks, and failure feedback.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"CMPWEB --> CMPIDENTIDAD : registro_e_inicio_de_sesion\",\n        \"Validar la identidad, comprobar si la cuenta ya existe y devolver información sobre los fallos de registro o inicio de sesión.\"\n      ],\n      \"reason\": \"The web interface routes registration and login to the identity service, which is responsible for validation, duplicate checks, and failure feedback.\"\n    },\n    {\n      \"req_id\": \"AwesomeMusic-R002\",\n      \"main_responsibility\": \"Manage and persist score favorites, user follows, model favorites, and personal model lists.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Añadir y quitar partituras de favoritos, seguir y dejar de seguir a usuarios, marcar modelos como favoritos y gestionar listas personales de modelos.\",\n        \"CMPPREFERENCIAS --> CMPCUENTASDATOS : consulta_y_persistencia_de_preferencias\"\n      ],\n      \"reason\": \"The preferences service manages favorites, follows, and model lists and uses the accounts and preferences repository to persist changes.\"\n    },\n    {\n      \"req_id\": \"AwesomeMusic-R003\",\n      \"main_responsibility\": \"Generate scores through the web using a selected model and source music, then support upload and persistent storage.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Permitir elegir un modelo y música de origen, solicitar la generación y cargar la partitura resultante.\",\n        \"CMPPLANIFICADOR --> CMPGENERACION : despacho_y_consulta_de_estado_de_generacion\",\n        \"Recibir cargas de partituras generadas y guardarlas de forma persistente.\"\n      ],\n      \"reason\": \"The web interface handles model and source selection, the scheduler dispatches generation, and the score service persists uploaded results.\"\n    },\n    {\n      \"req_id\": \"AwesomeMusic-R004\",\n      \"main_responsibility\": \"Support score discovery and retrieval through song-name search, hot-chart browsing, and downloads.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"CMPWEB --> CMPPARTITURAS : carga_busqueda_consulta_y_descarga\",\n        \"Buscar por nombre de canción, proporcionar las listas de popularidad de partituras y entregar las partituras solicitadas para su descarga.\"\n      ],\n      \"reason\": \"The score service explicitly provides song-name search, score popularity charts, and downloads through the web interface.\"\n    },\n    {\n      \"req_id\": \"AwesomeMusic-R005\",\n      \"main_responsibility\": \"Provide personalized recommendation lists using favorites, follows, and similarity, with random selection when no playlist exists.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Generar y proporcionar listas personalizadas a partir de favoritos, seguimientos e información de similitud. Usar una selección aleatoria cuando el usuario carezca de lista de reproducción.\",\n        \"CMPWEB --> CMPRECOMENDACIONES : consulta_de_recomendaciones\"\n      ],\n      \"reason\": \"The recommendation service provides personalized lists through the web interface and explicitly handles the missing-playlist case with random selection.\"\n    },\n    {\n      \"req_id\": \"AwesomeMusic-R006\",\n      \"main_responsibility\": \"Train and update per-user generation models daily from playlists, with MIDI-to-ABC preprocessing, parameter persistence, and scheduler notification on conversion failure.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Ejecutar el entrenamiento diario y actualizar los modelos de generación por usuario a partir de sus listas de reproducción. Convertir MIDI a ABC como preprocesamiento, guardar los parámetros del modelo y avisar al planificador si falla la conversión.\"\n      ],\n      \"reason\": \"The training service explicitly owns daily playlist-based model updates, preprocessing, parameter storage, and conversion-failure reporting to the scheduler.\"\n    },\n    {\n      \"req_id\": \"AwesomeMusic-R007\",\n      \"main_responsibility\": \"Generate MIDI from a seed score through conversion and track-seed extraction, with a conversion retry and backend parameter recovery after two failures.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Convertir la partitura semilla, extraer una semilla por pista y usar el modelo seleccionado para generar una partitura MIDI. Reintentar una conversión fallida y avisar al backend para restaurar los parámetros del modelo si fallan ambos intentos.\",\n        \"CMPRESULTADOS --> CMPMODELOSDATOS : restauracion_de_parametros_anteriores\"\n      ],\n      \"reason\": \"The generation module owns the seed-to-MIDI flow and retry, and the results and recovery service restores the previous model parameters.\"\n    },\n    {\n      \"req_id\": \"AwesomeMusic-R008\",\n      \"main_responsibility\": \"Classify all scores using generated representations, persist their labels, and report MIDI conversion failures to the backend.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Generar representaciones para todas las partituras, clasificarlas mediante esas representaciones, guardar sus etiquetas y avisar al backend si falla una conversión MIDI.\",\n        \"CMPCLASIFICACION --> CMPPARTITURASDATOS : lectura_de_partituras_y_persistencia_de_etiquetas\",\n        \"CMPCLASIFICACION --> CMPRESULTADOS : aviso_de_fallo_de_conversion\"\n      ],\n      \"reason\": \"The classification service generates and uses score representations, writes labels to the score repository, and reports conversion failures to the results service.\"\n    },\n    {\n      \"req_id\": \"AwesomeMusic-R009\",\n      \"main_responsibility\": \"Update score and user hot charts using attention and popularity rules.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Calcular y actualizar las listas de popularidad de partituras y usuarios mediante las reglas de atención y popularidad.\"\n      ],\n      \"reason\": \"The popularity service is explicitly responsible for calculating and updating both charts using the specified rules.\"\n    },\n    {\n      \"req_id\": \"AwesomeMusic-R010\",\n      \"main_responsibility\": \"Orchestrate daily and user-triggered training, classification, recommendation, and generation jobs through queuing, status polling, logging, and retries.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Encolar tareas diarias y solicitadas por usuarios. Despachar trabajos de entrenamiento, clasificación, recomendación y generación, consultar periódicamente su estado, registrar su ejecución y gestionar reintentos.\",\n        \"CMPPLANIFICADOR --> CMPTAREASDATOS : gestion_de_cola_estados_intentos_y_registros\"\n      ],\n      \"reason\": \"The scheduler coordinates all four job types and uses the task store to track the queue, status, retry attempts, and execution logs.\"\n    },\n    {\n      \"req_id\": \"AwesomeMusic-R014\",\n      \"main_responsibility\": \"Support continued use during partial failures through replicated storage.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Mantener réplicas de los datos persistentes y atender operaciones mediante las réplicas disponibles durante fallos parciales.\",\n        \"Mostrar la respuesta de las operaciones y mantener accesibles las funciones disponibles durante fallos parciales.\"\n      ],\n      \"reason\": \"The storage component serves operations from available replicas, and the web interface is assigned responsibility for keeping available functions accessible.\"\n    },\n    {\n      \"req_id\": \"AwesomeMusic-R015\",\n      \"main_responsibility\": \"Provide simple, beginner-friendly interactions with instructions, prompts, and guidance.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"note right of CMPWEB\\nResponsabilidad declarada: Presentar flujos sencillos con instrucciones, avisos y orientación para principiantes.\"\n      ],\n      \"reason\": \"The web interface has an explicit responsibility to provide simple workflows and in-context guidance for beginners.\"\n    }\n  ]\n}",
      "l2_input_signature": "6ad7d98870c308801acaf4c31f496286ff71e2a6cee708f8da4485db59bbbd82",
      "judge_metadata": {
        "transport": "codex-cli",
        "auth": "chatgpt",
        "model": "gpt-6.2-sol",
        "reasoning_effort": "medium"
      }
    }
  },
  "hashes": {
    "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/R2ABench/Dataset/E-R2A/JAVA/AwesomeMusic/req_final.jsonl": "edbe33b0d75ee8ec421681f6eca90db6d435236540161c1c15b98f2ccef3ea4c",
    "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/R2ABench/Dataset/E-R2A/JAVA/AwesomeMusic/AD/ad.puml": "803cd0b209a55e728f0c08204cde92795d081c3fc3c3405feced63b36bf4e998",
    "experimentos/contexto_jsonl_codex_v1/salidas/JAVA/AwesomeMusic/3_modelo_validado.json": "0d331225845e680cd910006c1ba354987a298fb03f87a33ab081f58934652f2d",
    "experimentos/contexto_jsonl_codex_v1/salidas/JAVA/AwesomeMusic/4_codigo_final.puml": "081fabedaaf945f0ef6c95caf564394a44fd47b7a0358668f5ee73272f93c4ac",
    "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/R2ABench/Dataset/E-R2A/JAVA/AwesomeMusic/checked_srs.md": "00537e4ea559b60273b5b9b2e237d331d0ad6c06e3d988a7f358461127ebb3e6"
  }
}
```


## Tabla comparativa

| # | Lenguaje | Proyecto | Estado operativo | \|R\| entrada | \|R_A\| | \|C\| | \|K\| | Cobertura(R_A) | Revisión estructural | Render SVG | Nodos GT | Relaciones GT | \|C\|/Nodos GT | \|K\|/Rel. GT |
|---:|---|---|---|---:|---:|---:|---:|---:|:---:|:---:|---:|---:|---:|---:|
| 1 | JAVA | AwesomeMusic | F3 aceptado | 12 | 12 | 16 | 32 | 100.0 % | Conforme | Satisfactorio | 36 | 2 | 0.44 | 16.00 |
| | | **Promedio** | | 12 | 12 | 16 | 32 | 100.0 % | | | 36 | 2 | 0.44 | 16.00 |

## Evaluación R2ABench

L1 jerárquico usa proporciones de 0 a 1. Las cinco dimensiones de L2 usan escala de 1 a 5. ReqCov se informa en porcentaje.

| Proyecto | L1 | Precisión | Recall | F1 | L2 | Completitud | Fidelidad al SRS | Racionalidad | Trazabilidad | Legibilidad | ReqCov % |
|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|
| JAVA/AwesomeMusic | passed | 0.370 | 0.500 | 0.426 | passed | 2 | 3 | 2 | 3 | 3 | 100.0 |

## Estadísticas descriptivas

| Métrica | n | Media | Mediana | Mín. | Máx. |
|---|---:|---:|---:|---:|---:|
| \|R_A\| (requisitos del modelo) | 1 | 12.0 | 12.0 | 12.0 | 12.0 |
| \|C\| (componentes generados) | 1 | 16.0 | 16.0 | 16.0 | 16.0 |
| \|K\| (conectores generados) | 1 | 32.0 | 32.0 | 32.0 | 32.0 |
| Cobertura(R_A) % | 1 | 100.0 | 100.0 | 100.0 | 100.0 |
| Nodos GT | 1 | 36.0 | 36.0 | 36.0 | 36.0 |
| Relaciones GT | 1 | 2.0 | 2.0 | 2.0 | 2.0 |
| \|C\| / Nodos GT | 1 | 0.44 | 0.44 | 0.44 | 0.44 |
| \|K\| / Relaciones GT | 1 | 16.00 | 16.00 | 16.00 | 16.00 |

## Desglose del Ground Truth (`AD/ad.puml`)

| Proyecto | `rectangle` | `component` | `database` | `package` | `node` | `interface` | **Nodos** | `-->` | `..>` | `--` | `..` | **Relaciones** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| AwesomeMusic | 33 | 0 | 2 | 1 | 0 | 0 | **36** | 2 | 0 | 0 | 0 | **2** |
| **Promedio** | 33.0 | 0.0 | 2.0 | 1.0 | 0.0 | 0.0 | 36.0 | 2.0 | 0.0 | 0.0 | 0.0 | 2.0 |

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
