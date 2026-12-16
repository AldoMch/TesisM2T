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
| Python/mytorch | passed | passed | passed | passed | passed | passed | passed | passed | passed |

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

#### Python/mytorch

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
    "input_count": 11,
    "candidate_count": 11,
    "declared_coverage": {
      "universe": "R_A = IDs del candidato (contrato actual F3)",
      "numerator": 11,
      "denominator": 11,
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
        "/tmp/tesis_m2t_pubchw4n/candidate.puml"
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
      "duration_seconds": 1.2292107510002097
    },
    "render": {
      "command": [
        "/usr/bin/plantuml",
        "-charset",
        "UTF-8",
        "-tsvg",
        "/tmp/tesis_m2t_pubchw4n/candidate.puml"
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
      "duration_seconds": 3.257623864999914,
      "artifact_sha256": "71f07067b5af4b16acc0e96ea4cccfb1893014b8e13a7d54c87b3c004f1523c1",
      "artifact": "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/fase5/resultados/contexto_jsonl_codex_e_r2a/proyectos/Python/mytorch/evidencias_fase5/Python_mytorch_2026-12-01_19-44-05_329882.svg"
    }
  },
  "l1": {
    "status": "passed",
    "metric_variant": "l1-hierarchy-offline-v1",
    "metrics": {
      "l1_metric_version": "l1-hierarchy-offline-v1",
      "l1_status": "completed",
      "l1_reference_node_count": 37,
      "l1_predicted_node_count": 12,
      "l1_reference_edge_count": 4,
      "l1_predicted_edge_count": 29,
      "l1_node_coverage": 0.459459,
      "l1_gen_precision": 0.75,
      "l1_edge_precision": 0.137931,
      "l1_edge_recall": 0.5,
      "l1_edge_f1": 0.216216,
      "l1_boundary_accuracy": 0.888889,
      "l1_matched_group_count": 9,
      "l1_structural_similarity": 39.56044,
      "l1_structural_discrepancy": 55,
      "l1_structural_denominator": 91,
      "l1_unmatched_reference_node_count": 24,
      "l1_unmatched_predicted_node_count": 3,
      "l1_matched_node_count": 9,
      "l1_layer_disagreement_count": 1,
      "l1_unmatched_reference_edge_count": 2,
      "l1_unmatched_predicted_edge_count": 25,
      "l1_comparable_reference_edge_count": 4,
      "l1_comparable_predicted_edge_count": 29,
      "l1_covered_reference_edge_count": 2,
      "l1_supported_predicted_edge_count": 4,
      "l1_excluded_internal_reference_edge_count": 0,
      "l1_excluded_internal_predicted_edge_count": 0,
      "l1_reference_grouping_node_count": 16,
      "l1_reference_container_edge_count": 4,
      "l1_reference_undirected_edge_count": 0,
      "l1_reference_duplicate_edge_count": 0,
      "l1_reference_layout_edge_count": 0,
      "l1_predicted_grouping_node_count": 7,
      "l1_predicted_container_edge_count": 0,
      "l1_predicted_undirected_edge_count": 0,
      "l1_predicted_duplicate_edge_count": 0,
      "l1_predicted_layout_edge_count": 0,
      "l1_alignment_metric_version": "l1-correspondence-v2",
      "l1_reference_graph_node_count": 53,
      "l1_reference_unanchored_edge_count": 0,
      "l1_reference_included_container_edge_count": 4,
      "l1_predicted_graph_node_count": 19,
      "l1_predicted_unanchored_edge_count": 11,
      "l1_predicted_included_container_edge_count": 0,
      "l1_god_ratio": 0.083333
    },
    "edge_audit": {
      "precision": 0.13793103448275862,
      "recall": 0.5,
      "f1": 0.2162162162162162,
      "reference_edges": [
        [
          "Global::Application Layer",
          "Global::Service Layer"
        ],
        [
          "Global::MyTorch Framework Layer",
          "Global::Storage / Data Layer"
        ],
        [
          "Global::Presentation Layer",
          "Global::Application Layer"
        ],
        [
          "Global::Service Layer",
          "Global::MyTorch Framework Layer"
        ]
      ],
      "predicted_edges": [
        [
          "application::Servicios NNE para la interfaz visual",
          "data::Repositorio local SQLite"
        ],
        [
          "application::Servicios NNE para la interfaz visual",
          "domain::Configuración e inicialización de modelos"
        ],
        [
          "application::Servicios NNE para la interfaz visual",
          "domain::Flujo de entrenamiento y evaluación"
        ],
        [
          "application::Servicios NNE para la interfaz visual",
          "domain::Flujo de inferencia"
        ],
        [
          "application::Servicios NNE para la interfaz visual",
          "presentation::Interfaz visual"
        ],
        [
          "application::Servicios NNE para la interfaz visual",
          "security::Protección de datos de usuarios y modelos"
        ],
        [
          "data::Repositorio local SQLite",
          "security::Protección de datos de usuarios y modelos"
        ],
        [
          "data::Respaldo y recuperación",
          "data::Repositorio local SQLite"
        ],
        [
          "data::Respaldo y recuperación",
          "security::Protección de datos de usuarios y modelos"
        ],
        [
          "domain::Configuración e inicialización de modelos",
          "application::Servicios NNE para la interfaz visual"
        ],
        [
          "domain::Configuración e inicialización de modelos",
          "data::Repositorio local SQLite"
        ],
        [
          "domain::Configuración e inicialización de modelos",
          "execution::Integración con MyTorch"
        ],
        [
          "domain::Flujo de entrenamiento y evaluación",
          "application::Servicios NNE para la interfaz visual"
        ],
        [
          "domain::Flujo de entrenamiento y evaluación",
          "data::Repositorio local SQLite"
        ],
        [
          "domain::Flujo de entrenamiento y evaluación",
          "domain::Configuración e inicialización de modelos"
        ],
        [
          "domain::Flujo de entrenamiento y evaluación",
          "domain::Preparación de conjuntos de datos"
        ],
        [
          "domain::Flujo de entrenamiento y evaluación",
          "execution::Integración con MyTorch"
        ],
        [
          "domain::Flujo de entrenamiento y evaluación",
          "operations::Monitoreo y manejo de fallos"
        ],
        [
          "domain::Flujo de inferencia",
          "application::Servicios NNE para la interfaz visual"
        ],
        [
          "domain::Flujo de inferencia",
          "data::Repositorio local SQLite"
        ],
        [
          "domain::Flujo de inferencia",
          "domain::Preparación de conjuntos de datos"
        ],
        [
          "domain::Flujo de inferencia",
          "execution::Integración con MyTorch"
        ],
        [
          "domain::Flujo de inferencia",
          "operations::Monitoreo y manejo de fallos"
        ],
        [
          "domain::Preparación de conjuntos de datos",
          "data::Repositorio local SQLite"
        ],
        [
          "execution::Cómputo matricial en GPU",
          "operations::Monitoreo y manejo de fallos"
        ],
        [
          "execution::Integración con MyTorch",
          "execution::Cómputo matricial en GPU"
        ],
        [
          "operations::Monitoreo y manejo de fallos",
          "application::Servicios NNE para la interfaz visual"
        ],
        [
          "operations::Monitoreo y manejo de fallos",
          "data::Repositorio local SQLite"
        ],
        [
          "presentation::Interfaz visual",
          "application::Servicios NNE para la interfaz visual"
        ]
      ],
      "covered_reference_edges": [
        [
          "Global::Application Layer",
          "Global::Service Layer"
        ],
        [
          "Global::MyTorch Framework Layer",
          "Global::Storage / Data Layer"
        ]
      ],
      "supported_predicted_edges": [
        [
          "domain::Configuración e inicialización de modelos",
          "application::Servicios NNE para la interfaz visual"
        ],
        [
          "domain::Flujo de entrenamiento y evaluación",
          "application::Servicios NNE para la interfaz visual"
        ],
        [
          "domain::Flujo de inferencia",
          "application::Servicios NNE para la interfaz visual"
        ],
        [
          "domain::Preparación de conjuntos de datos",
          "data::Repositorio local SQLite"
        ]
      ],
      "unmatched_reference_edges": [
        [
          "Global::Presentation Layer",
          "Global::Application Layer"
        ],
        [
          "Global::Service Layer",
          "Global::MyTorch Framework Layer"
        ]
      ],
      "unmatched_predicted_edges": [
        [
          "application::Servicios NNE para la interfaz visual",
          "data::Repositorio local SQLite"
        ],
        [
          "application::Servicios NNE para la interfaz visual",
          "domain::Configuración e inicialización de modelos"
        ],
        [
          "application::Servicios NNE para la interfaz visual",
          "domain::Flujo de entrenamiento y evaluación"
        ],
        [
          "application::Servicios NNE para la interfaz visual",
          "domain::Flujo de inferencia"
        ],
        [
          "application::Servicios NNE para la interfaz visual",
          "presentation::Interfaz visual"
        ],
        [
          "application::Servicios NNE para la interfaz visual",
          "security::Protección de datos de usuarios y modelos"
        ],
        [
          "data::Repositorio local SQLite",
          "security::Protección de datos de usuarios y modelos"
        ],
        [
          "data::Respaldo y recuperación",
          "data::Repositorio local SQLite"
        ],
        [
          "data::Respaldo y recuperación",
          "security::Protección de datos de usuarios y modelos"
        ],
        [
          "domain::Configuración e inicialización de modelos",
          "data::Repositorio local SQLite"
        ],
        [
          "domain::Configuración e inicialización de modelos",
          "execution::Integración con MyTorch"
        ],
        [
          "domain::Flujo de entrenamiento y evaluación",
          "data::Repositorio local SQLite"
        ],
        [
          "domain::Flujo de entrenamiento y evaluación",
          "domain::Configuración e inicialización de modelos"
        ],
        [
          "domain::Flujo de entrenamiento y evaluación",
          "domain::Preparación de conjuntos de datos"
        ],
        [
          "domain::Flujo de entrenamiento y evaluación",
          "execution::Integración con MyTorch"
        ],
        [
          "domain::Flujo de entrenamiento y evaluación",
          "operations::Monitoreo y manejo de fallos"
        ],
        [
          "domain::Flujo de inferencia",
          "data::Repositorio local SQLite"
        ],
        [
          "domain::Flujo de inferencia",
          "domain::Preparación de conjuntos de datos"
        ],
        [
          "domain::Flujo de inferencia",
          "execution::Integración con MyTorch"
        ],
        [
          "domain::Flujo de inferencia",
          "operations::Monitoreo y manejo de fallos"
        ],
        [
          "execution::Cómputo matricial en GPU",
          "operations::Monitoreo y manejo de fallos"
        ],
        [
          "execution::Integración con MyTorch",
          "execution::Cómputo matricial en GPU"
        ],
        [
          "operations::Monitoreo y manejo de fallos",
          "application::Servicios NNE para la interfaz visual"
        ],
        [
          "operations::Monitoreo y manejo de fallos",
          "data::Repositorio local SQLite"
        ],
        [
          "presentation::Interfaz visual",
          "application::Servicios NNE para la interfaz visual"
        ]
      ],
      "internal_reference_edges": [],
      "internal_predicted_edges": [],
      "reference_witnesses": [
        {
          "edge_index": 0,
          "counterpart_index": 9,
          "source_group": 0,
          "target_group": 6
        },
        {
          "edge_index": 1,
          "counterpart_index": 23,
          "source_group": 3,
          "target_group": 8
        }
      ],
      "predicted_witnesses": [
        {
          "edge_index": 9,
          "counterpart_index": 0,
          "source_group": 0,
          "target_group": 6
        },
        {
          "edge_index": 12,
          "counterpart_index": 0,
          "source_group": 1,
          "target_group": 6
        },
        {
          "edge_index": 18,
          "counterpart_index": 0,
          "source_group": 2,
          "target_group": 6
        },
        {
          "edge_index": 23,
          "counterpart_index": 1,
          "source_group": 3,
          "target_group": 8
        }
      ],
      "reference_endpoint_anchors": {
        "Application Layer::Model Initialization": [
          0
        ],
        "Application Layer::Model Management": [],
        "Application Layer::Model Training": [
          1
        ],
        "Application Layer::Task Inference": [
          2
        ],
        "Global::Application Layer": [
          0,
          1,
          2
        ],
        "Global::MyTorch Framework Layer": [
          3,
          4
        ],
        "Global::Presentation Layer": [
          5
        ],
        "Global::Service Layer": [
          6,
          7
        ],
        "Global::Storage / Data Layer": [
          8
        ],
        "MyTorch Framework Layer::High-Level Components": [
          3
        ],
        "MyTorch Framework Layer::High-Level Components::Data Related": [
          3
        ],
        "MyTorch Framework Layer::High-Level Components::Data Related::Data Loader": [
          3
        ],
        "MyTorch Framework Layer::High-Level Components::Data Related::Datasets": [],
        "MyTorch Framework Layer::High-Level Components::Neural Network": [],
        "MyTorch Framework Layer::High-Level Components::Neural Network::Activation Functions": [],
        "MyTorch Framework Layer::High-Level Components::Neural Network::Loss Functions": [],
        "MyTorch Framework Layer::High-Level Components::Neural Network::Neural Network Tools": [],
        "MyTorch Framework Layer::High-Level Components::Optimization": [],
        "MyTorch Framework Layer::High-Level Components::Optimization::LR Scheduler": [],
        "MyTorch Framework Layer::High-Level Components::Optimization::Optimizers": [],
        "MyTorch Framework Layer::Low-Level Operations": [
          4
        ],
        "MyTorch Framework Layer::Low-Level Operations::Gradient Computation": [],
        "MyTorch Framework Layer::Low-Level Operations::Mathematical Interfaces": [],
        "MyTorch Framework Layer::Low-Level Operations::Tensor Operations": [
          4
        ],
        "Presentation Layer::Configuration Interface": [
          5
        ],
        "Presentation Layer::Inference Interface": [
          5
        ],
        "Presentation Layer::Main Interface": [
          5
        ],
        "Presentation Layer::Training Interface": [
          5
        ],
        "Service Layer::Core Functional Modules": [],
        "Service Layer::Core Functional Modules::Inference": [],
        "Service Layer::Core Functional Modules::Inference::Inference Visualization": [],
        "Service Layer::Core Functional Modules::Inference::Model Selection": [],
        "Service Layer::Core Functional Modules::Inference::Task Settings": [],
        "Service Layer::Core Functional Modules::Initialization": [],
        "Service Layer::Core Functional Modules::Initialization::Backbone Selection": [],
        "Service Layer::Core Functional Modules::Initialization::Initialization Visualization": [],
        "Service Layer::Core Functional Modules::Initialization::Parameter Settings": [],
        "Service Layer::Core Functional Modules::Training": [],
        "Service Layer::Core Functional Modules::Training::Model Selection": [],
        "Service Layer::Core Functional Modules::Training::Training Hyperparams": [],
        "Service Layer::Core Functional Modules::Training::Training Visualization": [],
        "Service Layer::Infrastructure & Interfaces": [
          6
        ],
        "Service Layer::Infrastructure & Interfaces::Business System": [],
        "Service Layer::Infrastructure & Interfaces::Public Interface": [],
        "Service Layer::Infrastructure & Interfaces::Service Interface": [
          6
        ],
        "Service Layer::Neural Network Model Management": [],
        "Service Layer::Software Construction & Middleware": [],
        "Service Layer::System Management": [
          7
        ],
        "Service Layer::System Management::Logging System": [],
        "Service Layer::System Management::Permission Management": [
          7
        ],
        "Service Layer::System Management::Security Audit": [],
        "Storage / Data Layer::NN Model Data": [
          8
        ],
        "Storage / Data Layer::Train/Inference History": [
          8
        ]
      },
      "predicted_endpoint_anchors": {
        "Global::application": [
          6
        ],
        "Global::data": [
          8
        ],
        "Global::domain": [
          0,
          1,
          2,
          3
        ],
        "Global::execution": [
          4
        ],
        "Global::operations": [],
        "Global::presentation": [
          5
        ],
        "Global::security": [
          7
        ],
        "application::Servicios NNE para la interfaz visual": [
          6
        ],
        "data::Repositorio local SQLite": [
          8
        ],
        "data::Respaldo y recuperación": [],
        "domain::Configuración e inicialización de modelos": [
          0
        ],
        "domain::Flujo de entrenamiento y evaluación": [
          1
        ],
        "domain::Flujo de inferencia": [
          2
        ],
        "domain::Preparación de conjuntos de datos": [
          3
        ],
        "execution::Cómputo matricial en GPU": [
          4
        ],
        "execution::Integración con MyTorch": [],
        "operations::Monitoreo y manejo de fallos": [],
        "presentation::Interfaz visual": [
          5
        ],
        "security::Protección de datos de usuarios y modelos": [
          7
        ]
      },
      "reference_unanchored_edges": [],
      "predicted_unanchored_edges": [
        [
          "data::Respaldo y recuperación",
          "data::Repositorio local SQLite"
        ],
        [
          "data::Respaldo y recuperación",
          "security::Protección de datos de usuarios y modelos"
        ],
        [
          "domain::Configuración e inicialización de modelos",
          "execution::Integración con MyTorch"
        ],
        [
          "domain::Flujo de entrenamiento y evaluación",
          "execution::Integración con MyTorch"
        ],
        [
          "domain::Flujo de entrenamiento y evaluación",
          "operations::Monitoreo y manejo de fallos"
        ],
        [
          "domain::Flujo de inferencia",
          "execution::Integración con MyTorch"
        ],
        [
          "domain::Flujo de inferencia",
          "operations::Monitoreo y manejo de fallos"
        ],
        [
          "execution::Cómputo matricial en GPU",
          "operations::Monitoreo y manejo de fallos"
        ],
        [
          "execution::Integración con MyTorch",
          "execution::Cómputo matricial en GPU"
        ],
        [
          "operations::Monitoreo y manejo de fallos",
          "application::Servicios NNE para la interfaz visual"
        ],
        [
          "operations::Monitoreo y manejo de fallos",
          "data::Repositorio local SQLite"
        ]
      ]
    },
    "alignment_source": "judge",
    "alignment_file": "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/fase5/resultados/contexto_jsonl_codex_e_r2a/proyectos/Python/mytorch/evidencias_benchmark/l1-7d388c3cdb202d1155ce6c8f0d6185623bc282cb59970ae3268aaec2f7dd3768.json",
    "alignment_provenance": {
      "fingerprint": "fd6fa92920c69bd2e9824c9499e1d6e5604fd5c53358c14095370626ca4f7025",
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
    "alignment_data_sha256": "b971d1943012092634e935c928e6c249e73e5fd732f8560e049593379101773f"
  },
  "l2": {
    "status": "passed",
    "model": "gpt-6.2-sol",
    "source": "judge",
    "evidence_file": "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/fase5/resultados/contexto_jsonl_codex_e_r2a/proyectos/Python/mytorch/evidencias_benchmark/l2-e7e2a874ec0787bdc32e56571720d3e51f282009f44e08d28650e3d84ce405cc.json",
    "metrics": {
      "l2_status": "completed",
      "l2_completeness_score": 3,
      "l2_completeness_reasoning": "Faltan las restricciones de precisión numérica y temporal (NFR-001 y NFR-002), los presupuestos de latencia (NFR-003 y NFR-004) y el entorno Python con GPU de desarrollo y pruebas (C-002 y C-006). CMP08 no muestra las transferencias entre memoria del host y de la GPU ni la ejecución asíncrona de FR-010. CMP10 cubre la restauración de SQLite, pero no muestra cómo se mantiene la disponibilidad del modelo ante un fallo de hardware (NFR-014). CMP04 carga datasets predefinidos, aunque omite sus enlaces de descarga (FR-018). El diagrama sí representa los flujos principales de configuración, entrenamiento, inferencia y persistencia local. Para la cobertura ASR se agruparon 16 escenarios arquitectónicos y se acreditaron 8 con un flujo o una responsabilidad explícita: integración back end–framework, configuración e inicialización, preparación de datos, ciclo de entrenamiento, ejecución de inferencia, persistencia local, monitoreo y retroalimentación de progreso. Los otros 8 quedaron parciales o ausentes: ejecución CPU/GPU, recuperación, protección de datos, latencia, precisión numérica, precisión temporal, entorno de ejecución y respuesta automática a fallos.",
      "l2_faithfulness_score": 3,
      "l2_faithfulness_reasoning": "CMP02 asume la extensión de NNE y CMP03 registra los modelos clásicos a través de CMP02. FR-017 ubica ese registro en la API NNE, mientras que FR-019 asigna al back end la función de llamar al framework. CMP06 → CMP09 supone que SQLite resuelve la dirección ingresada, aunque FR-008 exige cargar por dirección y no define ese mecanismo. NFR-016 a NFR-018 justifican controles de protección, pero no sustentan las dependencias concretas de CMP02, CMP09 y CMP10 hacia CMP12. La tasa cuenta 6 elementos con al menos una inferencia sustantiva sin respaldo directo entre 41 elementos evaluados, correspondientes a 12 componentes y 29 relaciones. Los seis son la responsabilidad asignada a CMP02 y las cinco relaciones señaladas.",
      "l2_architectural_rationality_score": 3,
      "l2_architectural_rationality_reasoning": "CMP05 reporta fallos a CMP11, pero falta un camino de control para que CMP11 active la terminación automática exigida por NFR-013. CMP10 opera sobre SQLite, aunque ninguna relación muestra cómo se invoca la restauración manual de FR-021 ni cómo se inicia la recuperación automática ante una excepción. Las relaciones de progreso de CMP05 a CMP02 y de CMP02 a CMP01 muestran el flujo de información, pero dejan indeterminado cómo se mantiene la capacidad de respuesta durante el entrenamiento según NFR-003 y NFR-004. La separación de interfaz, orquestación, ejecución y persistencia es razonable y permite seguir los flujos principales.",
      "l2_traceability_score": 3,
      "l2_traceability_reasoning": "Los identificadores mytorch-R001 a mytorch-R011 no están definidos en el SRS suministrado. Los identificadores fuente de las notas sí existen, pero varias asociaciones son demasiado amplias. Por ejemplo, CMP11 cita FR-021 sin una responsabilidad o relación de recuperación, y CMP09 cita NFR-004 sin indicar cómo el repositorio contribuye al tiempo de respuesta del motor. Las flechas carecen de trazas propias, lo que dificulta auditar decisiones como resolver la dirección del modelo mediante SQLite. Hay vínculos aprovechables, como CMP08 con FR-012 y FR-013 para la detección de recursos y la API de GPU.",
      "l2_readability_score": 3,
      "l2_readability_reasoning": "Las 12 notas extensas repiten bloques de trazas y compiten con 29 relaciones, lo que dificulta seguir recorridos como el progreso del entrenamiento desde CMP05 hasta CMP01. Las flechas usan la misma notación para solicitudes, notificaciones y aplicación de controles, y la etiqueta «Servicios NNE para la interfaz visual» dificulta distinguir el back end de la API NNE. Los paquetes y los nombres funcionales de componentes como el repositorio local SQLite y el flujo de inferencia ofrecen una estructura reconocible.",
      "l2_asr_coverage": 0.5,
      "l2_unsupported_inference_rate": 0.122,
      "l2_raw_json": "{\"scores\": {\"completeness\": {\"score\": 3, \"reasoning\": \"Faltan las restricciones de precisión numérica y temporal (NFR-001 y NFR-002), los presupuestos de latencia (NFR-003 y NFR-004) y el entorno Python con GPU de desarrollo y pruebas (C-002 y C-006). CMP08 no muestra las transferencias entre memoria del host y de la GPU ni la ejecución asíncrona de FR-010. CMP10 cubre la restauración de SQLite, pero no muestra cómo se mantiene la disponibilidad del modelo ante un fallo de hardware (NFR-014). CMP04 carga datasets predefinidos, aunque omite sus enlaces de descarga (FR-018). El diagrama sí representa los flujos principales de configuración, entrenamiento, inferencia y persistencia local. Para la cobertura ASR se agruparon 16 escenarios arquitectónicos y se acreditaron 8 con un flujo o una responsabilidad explícita: integración back end–framework, configuración e inicialización, preparación de datos, ciclo de entrenamiento, ejecución de inferencia, persistencia local, monitoreo y retroalimentación de progreso. Los otros 8 quedaron parciales o ausentes: ejecución CPU/GPU, recuperación, protección de datos, latencia, precisión numérica, precisión temporal, entorno de ejecución y respuesta automática a fallos.\"}, \"faithfulness\": {\"score\": 3, \"reasoning\": \"CMP02 asume la extensión de NNE y CMP03 registra los modelos clásicos a través de CMP02. FR-017 ubica ese registro en la API NNE, mientras que FR-019 asigna al back end la función de llamar al framework. CMP06 → CMP09 supone que SQLite resuelve la dirección ingresada, aunque FR-008 exige cargar por dirección y no define ese mecanismo. NFR-016 a NFR-018 justifican controles de protección, pero no sustentan las dependencias concretas de CMP02, CMP09 y CMP10 hacia CMP12. La tasa cuenta 6 elementos con al menos una inferencia sustantiva sin respaldo directo entre 41 elementos evaluados, correspondientes a 12 componentes y 29 relaciones. Los seis son la responsabilidad asignada a CMP02 y las cinco relaciones señaladas.\"}, \"architectural_rationality\": {\"score\": 3, \"reasoning\": \"CMP05 reporta fallos a CMP11, pero falta un camino de control para que CMP11 active la terminación automática exigida por NFR-013. CMP10 opera sobre SQLite, aunque ninguna relación muestra cómo se invoca la restauración manual de FR-021 ni cómo se inicia la recuperación automática ante una excepción. Las relaciones de progreso de CMP05 a CMP02 y de CMP02 a CMP01 muestran el flujo de información, pero dejan indeterminado cómo se mantiene la capacidad de respuesta durante el entrenamiento según NFR-003 y NFR-004. La separación de interfaz, orquestación, ejecución y persistencia es razonable y permite seguir los flujos principales.\"}, \"traceability\": {\"score\": 3, \"reasoning\": \"Los identificadores mytorch-R001 a mytorch-R011 no están definidos en el SRS suministrado. Los identificadores fuente de las notas sí existen, pero varias asociaciones son demasiado amplias. Por ejemplo, CMP11 cita FR-021 sin una responsabilidad o relación de recuperación, y CMP09 cita NFR-004 sin indicar cómo el repositorio contribuye al tiempo de respuesta del motor. Las flechas carecen de trazas propias, lo que dificulta auditar decisiones como resolver la dirección del modelo mediante SQLite. Hay vínculos aprovechables, como CMP08 con FR-012 y FR-013 para la detección de recursos y la API de GPU.\"}, \"readability\": {\"score\": 3, \"reasoning\": \"Las 12 notas extensas repiten bloques de trazas y compiten con 29 relaciones, lo que dificulta seguir recorridos como el progreso del entrenamiento desde CMP05 hasta CMP01. Las flechas usan la misma notación para solicitudes, notificaciones y aplicación de controles, y la etiqueta «Servicios NNE para la interfaz visual» dificulta distinguir el back end de la API NNE. Los paquetes y los nombres funcionales de componentes como el repositorio local SQLite y el flujo de inferencia ofrecen una estructura reconocible.\"}}, \"metrics\": {\"asr_coverage\": 0.5, \"unsupported_inference_rate\": 0.122}}",
      "l2_raw_response": "{\n  \"scores\": {\n    \"completeness\": {\n      \"score\": 3,\n      \"reasoning\": \"Faltan las restricciones de precisión numérica y temporal (NFR-001 y NFR-002), los presupuestos de latencia (NFR-003 y NFR-004) y el entorno Python con GPU de desarrollo y pruebas (C-002 y C-006). CMP08 no muestra las transferencias entre memoria del host y de la GPU ni la ejecución asíncrona de FR-010. CMP10 cubre la restauración de SQLite, pero no muestra cómo se mantiene la disponibilidad del modelo ante un fallo de hardware (NFR-014). CMP04 carga datasets predefinidos, aunque omite sus enlaces de descarga (FR-018). El diagrama sí representa los flujos principales de configuración, entrenamiento, inferencia y persistencia local. Para la cobertura ASR se agruparon 16 escenarios arquitectónicos y se acreditaron 8 con un flujo o una responsabilidad explícita: integración back end–framework, configuración e inicialización, preparación de datos, ciclo de entrenamiento, ejecución de inferencia, persistencia local, monitoreo y retroalimentación de progreso. Los otros 8 quedaron parciales o ausentes: ejecución CPU/GPU, recuperación, protección de datos, latencia, precisión numérica, precisión temporal, entorno de ejecución y respuesta automática a fallos.\"\n    },\n    \"faithfulness\": {\n      \"score\": 3,\n      \"reasoning\": \"CMP02 asume la extensión de NNE y CMP03 registra los modelos clásicos a través de CMP02. FR-017 ubica ese registro en la API NNE, mientras que FR-019 asigna al back end la función de llamar al framework. CMP06 → CMP09 supone que SQLite resuelve la dirección ingresada, aunque FR-008 exige cargar por dirección y no define ese mecanismo. NFR-016 a NFR-018 justifican controles de protección, pero no sustentan las dependencias concretas de CMP02, CMP09 y CMP10 hacia CMP12. La tasa cuenta 6 elementos con al menos una inferencia sustantiva sin respaldo directo entre 41 elementos evaluados, correspondientes a 12 componentes y 29 relaciones. Los seis son la responsabilidad asignada a CMP02 y las cinco relaciones señaladas.\"\n    },\n    \"architectural_rationality\": {\n      \"score\": 3,\n      \"reasoning\": \"CMP05 reporta fallos a CMP11, pero falta un camino de control para que CMP11 active la terminación automática exigida por NFR-013. CMP10 opera sobre SQLite, aunque ninguna relación muestra cómo se invoca la restauración manual de FR-021 ni cómo se inicia la recuperación automática ante una excepción. Las relaciones de progreso de CMP05 a CMP02 y de CMP02 a CMP01 muestran el flujo de información, pero dejan indeterminado cómo se mantiene la capacidad de respuesta durante el entrenamiento según NFR-003 y NFR-004. La separación de interfaz, orquestación, ejecución y persistencia es razonable y permite seguir los flujos principales.\"\n    },\n    \"traceability\": {\n      \"score\": 3,\n      \"reasoning\": \"Los identificadores mytorch-R001 a mytorch-R011 no están definidos en el SRS suministrado. Los identificadores fuente de las notas sí existen, pero varias asociaciones son demasiado amplias. Por ejemplo, CMP11 cita FR-021 sin una responsabilidad o relación de recuperación, y CMP09 cita NFR-004 sin indicar cómo el repositorio contribuye al tiempo de respuesta del motor. Las flechas carecen de trazas propias, lo que dificulta auditar decisiones como resolver la dirección del modelo mediante SQLite. Hay vínculos aprovechables, como CMP08 con FR-012 y FR-013 para la detección de recursos y la API de GPU.\"\n    },\n    \"readability\": {\n      \"score\": 3,\n      \"reasoning\": \"Las 12 notas extensas repiten bloques de trazas y compiten con 29 relaciones, lo que dificulta seguir recorridos como el progreso del entrenamiento desde CMP05 hasta CMP01. Las flechas usan la misma notación para solicitudes, notificaciones y aplicación de controles, y la etiqueta «Servicios NNE para la interfaz visual» dificulta distinguir el back end de la API NNE. Los paquetes y los nombres funcionales de componentes como el repositorio local SQLite y el flujo de inferencia ofrecen una estructura reconocible.\"\n    }\n  },\n  \"metrics\": {\n    \"asr_coverage\": 0.5,\n    \"unsupported_inference_rate\": 0.122\n  }\n}",
      "l2_normalized_json": "{\"scores\": {\"completeness\": {\"score\": 3, \"reasoning\": \"Faltan las restricciones de precisión numérica y temporal (NFR-001 y NFR-002), los presupuestos de latencia (NFR-003 y NFR-004) y el entorno Python con GPU de desarrollo y pruebas (C-002 y C-006). CMP08 no muestra las transferencias entre memoria del host y de la GPU ni la ejecución asíncrona de FR-010. CMP10 cubre la restauración de SQLite, pero no muestra cómo se mantiene la disponibilidad del modelo ante un fallo de hardware (NFR-014). CMP04 carga datasets predefinidos, aunque omite sus enlaces de descarga (FR-018). El diagrama sí representa los flujos principales de configuración, entrenamiento, inferencia y persistencia local. Para la cobertura ASR se agruparon 16 escenarios arquitectónicos y se acreditaron 8 con un flujo o una responsabilidad explícita: integración back end–framework, configuración e inicialización, preparación de datos, ciclo de entrenamiento, ejecución de inferencia, persistencia local, monitoreo y retroalimentación de progreso. Los otros 8 quedaron parciales o ausentes: ejecución CPU/GPU, recuperación, protección de datos, latencia, precisión numérica, precisión temporal, entorno de ejecución y respuesta automática a fallos.\"}, \"faithfulness\": {\"score\": 3, \"reasoning\": \"CMP02 asume la extensión de NNE y CMP03 registra los modelos clásicos a través de CMP02. FR-017 ubica ese registro en la API NNE, mientras que FR-019 asigna al back end la función de llamar al framework. CMP06 → CMP09 supone que SQLite resuelve la dirección ingresada, aunque FR-008 exige cargar por dirección y no define ese mecanismo. NFR-016 a NFR-018 justifican controles de protección, pero no sustentan las dependencias concretas de CMP02, CMP09 y CMP10 hacia CMP12. La tasa cuenta 6 elementos con al menos una inferencia sustantiva sin respaldo directo entre 41 elementos evaluados, correspondientes a 12 componentes y 29 relaciones. Los seis son la responsabilidad asignada a CMP02 y las cinco relaciones señaladas.\"}, \"architectural_rationality\": {\"score\": 3, \"reasoning\": \"CMP05 reporta fallos a CMP11, pero falta un camino de control para que CMP11 active la terminación automática exigida por NFR-013. CMP10 opera sobre SQLite, aunque ninguna relación muestra cómo se invoca la restauración manual de FR-021 ni cómo se inicia la recuperación automática ante una excepción. Las relaciones de progreso de CMP05 a CMP02 y de CMP02 a CMP01 muestran el flujo de información, pero dejan indeterminado cómo se mantiene la capacidad de respuesta durante el entrenamiento según NFR-003 y NFR-004. La separación de interfaz, orquestación, ejecución y persistencia es razonable y permite seguir los flujos principales.\"}, \"traceability\": {\"score\": 3, \"reasoning\": \"Los identificadores mytorch-R001 a mytorch-R011 no están definidos en el SRS suministrado. Los identificadores fuente de las notas sí existen, pero varias asociaciones son demasiado amplias. Por ejemplo, CMP11 cita FR-021 sin una responsabilidad o relación de recuperación, y CMP09 cita NFR-004 sin indicar cómo el repositorio contribuye al tiempo de respuesta del motor. Las flechas carecen de trazas propias, lo que dificulta auditar decisiones como resolver la dirección del modelo mediante SQLite. Hay vínculos aprovechables, como CMP08 con FR-012 y FR-013 para la detección de recursos y la API de GPU.\"}, \"readability\": {\"score\": 3, \"reasoning\": \"Las 12 notas extensas repiten bloques de trazas y compiten con 29 relaciones, lo que dificulta seguir recorridos como el progreso del entrenamiento desde CMP05 hasta CMP01. Las flechas usan la misma notación para solicitudes, notificaciones y aplicación de controles, y la etiqueta «Servicios NNE para la interfaz visual» dificulta distinguir el back end de la API NNE. Los paquetes y los nombres funcionales de componentes como el repositorio local SQLite y el flujo de inferencia ofrecen una estructura reconocible.\"}}, \"metrics\": {\"asr_coverage\": 0.5, \"unsupported_inference_rate\": 0.122}}",
      "l2_format_repaired": false,
      "l2_error": null,
      "l2_requirement_coverage": 1.0,
      "l2_requirement_coverage_percent": 100.0,
      "l2_requirement_coverage_status": "completed",
      "l2_requirement_coverage_error": null,
      "l2_requirement_coverage_version": "reqcov-main-responsibility-v1",
      "l2_requirement_count": 11,
      "l2_covered_requirement_count": 11,
      "l2_requirement_assessments_json": "[{\"req_id\": \"mytorch-R001\", \"main_responsibility\": \"Configurar visualmente la estructura y los parámetros del modelo y guardar la configuración.\", \"covered\": 1, \"evidence\": [\"Permitir configurar la estructura y los parámetros del modelo\", \"CMP02 --> CMP03 : configuración e inicialización de modelos\", \"CMP03 --> CMP09 : lectura y escritura de configuraciones\"], \"reason\": \"La interfaz permite configurar el modelo, el servicio NNE deriva esa operación al componente de configuración y este escribe los datos en el repositorio.\"}, {\"req_id\": \"mytorch-R002\", \"main_responsibility\": \"Cargar conjuntos de datos predefinidos y preparar los cargadores según las opciones de preprocesamiento, aumento y división.\", \"covered\": 1, \"evidence\": [\"component \\\"Preparación de conjuntos de datos\\\" as CMP04\", \"Cargar conjuntos de datos predefinidos e inicializar los cargadores para entrenamiento e inferencia. Aplicar las opciones de preprocesamiento, aumento de datos y división según la configuración.\"], \"reason\": \"El componente de preparación tiene asignadas la carga de conjuntos predefinidos y la aplicación de las opciones configuradas.\"}, {\"req_id\": \"mytorch-R003\", \"main_responsibility\": \"Entrenar el modelo según la configuración del usuario, permitir su detención manual y evaluar y guardar el modelo y los resultados al completar el entrenamiento.\", \"covered\": 1, \"evidence\": [\"CMP02 --> CMP05 : inicio y detención del entrenamiento\", \"Entrenar el modelo en MyTorch con la configuración del usuario y comprobar las solicitudes de detención durante la ejecución.\", \"CMP05 --> CMP09 : persistencia del modelo entrenado, la evaluación y los registros\"], \"reason\": \"El flujo de entrenamiento usa la configuración del usuario, recibe solicitudes de detención y guarda el modelo entrenado y su evaluación.\"}, {\"req_id\": \"mytorch-R004\", \"main_responsibility\": \"Preparar y ejecutar el flujo de inferencia sobre el conjunto objetivo, con carga del modelo por dirección y devolución de resultados o errores de carga.\", \"covered\": 1, \"evidence\": [\"Crear el flujo de inferencia, inicializar los cargadores, cargar el modelo por su dirección y ejecutar en MyTorch la propagación hacia adelante sobre el conjunto objetivo.\", \"CMP06 --> CMP02 : entrega de progreso, resultados o errores de carga\"], \"reason\": \"El flujo de inferencia prepara los cargadores, obtiene el modelo por dirección, ejecuta la propagación hacia adelante y comunica el resultado o el error de carga.\"}, {\"req_id\": \"mytorch-R005\", \"main_responsibility\": \"Acelerar el cálculo matricial y mejorar la eficiencia del entrenamiento mediante una API compatible con el framework y con gestión automática de recursos GPU.\", \"covered\": 1, \"evidence\": [\"CMP07 --> CMP08 : ejecución de operaciones matriciales aceleradas\", \"Detectar y configurar automáticamente los recursos GPU y exponer una API sencilla y compatible para ejecutar operaciones matriciales aceleradas.\"], \"reason\": \"La integración con MyTorch delega el cómputo matricial acelerado al componente GPU, que tiene asignadas la gestión automática de recursos y la exposición de la API.\"}, {\"req_id\": \"mytorch-R006\", \"main_responsibility\": \"Ofrecer métodos seleccionables de inicialización de pesos y definiciones integradas de modelos clásicos que puedan configurarse, entrenarse y registrarse en la API NNE.\", \"covered\": 1, \"evidence\": [\"Crear e inicializar modelos con el método de inicialización de pesos seleccionado y gestionar las definiciones clásicas integradas para que puedan registrarse en la API NNE, configurarse y entrenarse.\", \"CMP03 --> CMP02 : registro de definiciones clásicas en la API NNE\"], \"reason\": \"El componente de modelos aplica el método de inicialización seleccionado y gestiona las definiciones clásicas para su uso y registro en NNE.\"}, {\"req_id\": \"mytorch-R007\", \"main_responsibility\": \"Extender NNE para exponer servicios de inicialización, entrenamiento, inferencia y gestión de modelos a la interfaz visual, e integrar las llamadas del back end a MyTorch.\", \"covered\": 1, \"evidence\": [\"CMP01 --> CMP02 : solicitud de operaciones NNE\", \"Extender el código NNE existente para exponer operaciones de inicialización, configuración y gestión de modelos, entrenamiento e inferencia.\", \"Invocar el framework MyTorch desde el back end para construir e inicializar modelos y ejecutar entrenamiento, evaluación e inferencia.\"], \"reason\": \"La interfaz visual consume los servicios de la extensión NNE y el componente de integración ejecuta las llamadas a MyTorch desde el back end.\"}, {\"req_id\": \"mytorch-R008\", \"main_responsibility\": \"Persistir modelos, conjuntos de datos, registros e historial en SQLite local y permitir respaldo automático y recuperación automática o manual.\", \"covered\": 1, \"evidence\": [\"Conservar en SQLite local las configuraciones, los modelos, los conjuntos de datos, los resultados de evaluación, los registros de entrenamiento e inferencia y el historial.\", \"CMP10 --> CMP09 : respaldo y restauración de la base de datos\", \"Generar respaldos automáticos de la base local y coordinar su restauración automática o a solicitud manual.\"], \"reason\": \"El repositorio local cubre los datos requeridos y el componente de respaldo y recuperación admite tanto la restauración automática como la solicitada por el usuario.\"}, {\"req_id\": \"mytorch-R009\", \"main_responsibility\": \"Facilitar una interacción intuitiva mediante visualización de entrenamiento e inferencia, retroalimentación en tiempo real y ayuda al usuario.\", \"covered\": 1, \"evidence\": [\"CMP05 --> CMP02 : notificación de progreso y resultados de entrenamiento\", \"CMP06 --> CMP02 : entrega de progreso, resultados o errores de carga\", \"CMP02 --> CMP01 : entrega de progreso, resultados y orientación\", \"Mostrar el progreso y los resultados con retroalimentación en tiempo real, ayuda contextual y orientación para resolver fallos.\"], \"reason\": \"La interfaz tiene asignadas la visualización y la ayuda contextual, y recibe el progreso y los resultados de ambos flujos a través de NNE.\"}, {\"req_id\": \"mytorch-R010\", \"main_responsibility\": \"Supervisar fallos y rendimiento de entrenamiento, inferencia y GPU, registrar la información, aplicar estrategias de manejo y orientar al usuario.\", \"covered\": 1, \"evidence\": [\"Supervisar las excepciones de entrenamiento, inferencia y GPU, registrar errores y métricas de rendimiento, aplicar las estrategias de manejo de fallos definidas y proporcionar orientación de resolución a la interfaz visual.\", \"CMP11 --> CMP09 : persistencia de errores y métricas de rendimiento\", \"CMP11 --> CMP02 : entrega de diagnóstico y orientación de resolución\"], \"reason\": \"El componente de monitoreo reúne la supervisión y el manejo de fallos, persiste errores y métricas y envía el diagnóstico y la orientación por medio de NNE.\"}, {\"req_id\": \"mytorch-R011\", \"main_responsibility\": \"Proteger la confidencialidad e integridad de los datos de usuarios y modelos y aplicar las obligaciones de privacidad pertinentes.\", \"covered\": 1, \"evidence\": [\"CMP02 --> CMP12 : aplicación de controles sobre el acceso y el intercambio de datos\", \"CMP09 --> CMP12 : aplicación de controles sobre datos persistidos\", \"CMP10 --> CMP12 : aplicación de controles sobre respaldos y restauraciones\", \"Proporcionar controles de confidencialidad e integridad para el acceso, el intercambio, la persistencia y el respaldo de los datos de usuarios y modelos. Aplicar las obligaciones pertinentes de privacidad y los estándares aplicables al tratamiento de esos datos.\"], \"reason\": \"El componente de protección tiene asignados los controles y las obligaciones de privacidad, con conexiones a los servicios, el repositorio y los respaldos.\"}]",
      "l2_requirement_coverage_raw_response": "{\n  \"requirement_assessments\": [\n    {\n      \"req_id\": \"mytorch-R001\",\n      \"main_responsibility\": \"Configurar visualmente la estructura y los parámetros del modelo y guardar la configuración.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Permitir configurar la estructura y los parámetros del modelo\",\n        \"CMP02 --> CMP03 : configuración e inicialización de modelos\",\n        \"CMP03 --> CMP09 : lectura y escritura de configuraciones\"\n      ],\n      \"reason\": \"La interfaz permite configurar el modelo, el servicio NNE deriva esa operación al componente de configuración y este escribe los datos en el repositorio.\"\n    },\n    {\n      \"req_id\": \"mytorch-R002\",\n      \"main_responsibility\": \"Cargar conjuntos de datos predefinidos y preparar los cargadores según las opciones de preprocesamiento, aumento y división.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"Preparación de conjuntos de datos\\\" as CMP04\",\n        \"Cargar conjuntos de datos predefinidos e inicializar los cargadores para entrenamiento e inferencia. Aplicar las opciones de preprocesamiento, aumento de datos y división según la configuración.\"\n      ],\n      \"reason\": \"El componente de preparación tiene asignadas la carga de conjuntos predefinidos y la aplicación de las opciones configuradas.\"\n    },\n    {\n      \"req_id\": \"mytorch-R003\",\n      \"main_responsibility\": \"Entrenar el modelo según la configuración del usuario, permitir su detención manual y evaluar y guardar el modelo y los resultados al completar el entrenamiento.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"CMP02 --> CMP05 : inicio y detención del entrenamiento\",\n        \"Entrenar el modelo en MyTorch con la configuración del usuario y comprobar las solicitudes de detención durante la ejecución.\",\n        \"CMP05 --> CMP09 : persistencia del modelo entrenado, la evaluación y los registros\"\n      ],\n      \"reason\": \"El flujo de entrenamiento usa la configuración del usuario, recibe solicitudes de detención y guarda el modelo entrenado y su evaluación.\"\n    },\n    {\n      \"req_id\": \"mytorch-R004\",\n      \"main_responsibility\": \"Preparar y ejecutar el flujo de inferencia sobre el conjunto objetivo, con carga del modelo por dirección y devolución de resultados o errores de carga.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Crear el flujo de inferencia, inicializar los cargadores, cargar el modelo por su dirección y ejecutar en MyTorch la propagación hacia adelante sobre el conjunto objetivo.\",\n        \"CMP06 --> CMP02 : entrega de progreso, resultados o errores de carga\"\n      ],\n      \"reason\": \"El flujo de inferencia prepara los cargadores, obtiene el modelo por dirección, ejecuta la propagación hacia adelante y comunica el resultado o el error de carga.\"\n    },\n    {\n      \"req_id\": \"mytorch-R005\",\n      \"main_responsibility\": \"Acelerar el cálculo matricial y mejorar la eficiencia del entrenamiento mediante una API compatible con el framework y con gestión automática de recursos GPU.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"CMP07 --> CMP08 : ejecución de operaciones matriciales aceleradas\",\n        \"Detectar y configurar automáticamente los recursos GPU y exponer una API sencilla y compatible para ejecutar operaciones matriciales aceleradas.\"\n      ],\n      \"reason\": \"La integración con MyTorch delega el cómputo matricial acelerado al componente GPU, que tiene asignadas la gestión automática de recursos y la exposición de la API.\"\n    },\n    {\n      \"req_id\": \"mytorch-R006\",\n      \"main_responsibility\": \"Ofrecer métodos seleccionables de inicialización de pesos y definiciones integradas de modelos clásicos que puedan configurarse, entrenarse y registrarse en la API NNE.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Crear e inicializar modelos con el método de inicialización de pesos seleccionado y gestionar las definiciones clásicas integradas para que puedan registrarse en la API NNE, configurarse y entrenarse.\",\n        \"CMP03 --> CMP02 : registro de definiciones clásicas en la API NNE\"\n      ],\n      \"reason\": \"El componente de modelos aplica el método de inicialización seleccionado y gestiona las definiciones clásicas para su uso y registro en NNE.\"\n    },\n    {\n      \"req_id\": \"mytorch-R007\",\n      \"main_responsibility\": \"Extender NNE para exponer servicios de inicialización, entrenamiento, inferencia y gestión de modelos a la interfaz visual, e integrar las llamadas del back end a MyTorch.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"CMP01 --> CMP02 : solicitud de operaciones NNE\",\n        \"Extender el código NNE existente para exponer operaciones de inicialización, configuración y gestión de modelos, entrenamiento e inferencia.\",\n        \"Invocar el framework MyTorch desde el back end para construir e inicializar modelos y ejecutar entrenamiento, evaluación e inferencia.\"\n      ],\n      \"reason\": \"La interfaz visual consume los servicios de la extensión NNE y el componente de integración ejecuta las llamadas a MyTorch desde el back end.\"\n    },\n    {\n      \"req_id\": \"mytorch-R008\",\n      \"main_responsibility\": \"Persistir modelos, conjuntos de datos, registros e historial en SQLite local y permitir respaldo automático y recuperación automática o manual.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Conservar en SQLite local las configuraciones, los modelos, los conjuntos de datos, los resultados de evaluación, los registros de entrenamiento e inferencia y el historial.\",\n        \"CMP10 --> CMP09 : respaldo y restauración de la base de datos\",\n        \"Generar respaldos automáticos de la base local y coordinar su restauración automática o a solicitud manual.\"\n      ],\n      \"reason\": \"El repositorio local cubre los datos requeridos y el componente de respaldo y recuperación admite tanto la restauración automática como la solicitada por el usuario.\"\n    },\n    {\n      \"req_id\": \"mytorch-R009\",\n      \"main_responsibility\": \"Facilitar una interacción intuitiva mediante visualización de entrenamiento e inferencia, retroalimentación en tiempo real y ayuda al usuario.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"CMP05 --> CMP02 : notificación de progreso y resultados de entrenamiento\",\n        \"CMP06 --> CMP02 : entrega de progreso, resultados o errores de carga\",\n        \"CMP02 --> CMP01 : entrega de progreso, resultados y orientación\",\n        \"Mostrar el progreso y los resultados con retroalimentación en tiempo real, ayuda contextual y orientación para resolver fallos.\"\n      ],\n      \"reason\": \"La interfaz tiene asignadas la visualización y la ayuda contextual, y recibe el progreso y los resultados de ambos flujos a través de NNE.\"\n    },\n    {\n      \"req_id\": \"mytorch-R010\",\n      \"main_responsibility\": \"Supervisar fallos y rendimiento de entrenamiento, inferencia y GPU, registrar la información, aplicar estrategias de manejo y orientar al usuario.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Supervisar las excepciones de entrenamiento, inferencia y GPU, registrar errores y métricas de rendimiento, aplicar las estrategias de manejo de fallos definidas y proporcionar orientación de resolución a la interfaz visual.\",\n        \"CMP11 --> CMP09 : persistencia de errores y métricas de rendimiento\",\n        \"CMP11 --> CMP02 : entrega de diagnóstico y orientación de resolución\"\n      ],\n      \"reason\": \"El componente de monitoreo reúne la supervisión y el manejo de fallos, persiste errores y métricas y envía el diagnóstico y la orientación por medio de NNE.\"\n    },\n    {\n      \"req_id\": \"mytorch-R011\",\n      \"main_responsibility\": \"Proteger la confidencialidad e integridad de los datos de usuarios y modelos y aplicar las obligaciones de privacidad pertinentes.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"CMP02 --> CMP12 : aplicación de controles sobre el acceso y el intercambio de datos\",\n        \"CMP09 --> CMP12 : aplicación de controles sobre datos persistidos\",\n        \"CMP10 --> CMP12 : aplicación de controles sobre respaldos y restauraciones\",\n        \"Proporcionar controles de confidencialidad e integridad para el acceso, el intercambio, la persistencia y el respaldo de los datos de usuarios y modelos. Aplicar las obligaciones pertinentes de privacidad y los estándares aplicables al tratamiento de esos datos.\"\n      ],\n      \"reason\": \"El componente de protección tiene asignados los controles y las obligaciones de privacidad, con conexiones a los servicios, el repositorio y los respaldos.\"\n    }\n  ]\n}",
      "l2_input_signature": "7b9c1386915d4ab4253010c0e9f5c012ea0d763042e757e013927ccc3570f5e7",
      "judge_metadata": {
        "transport": "codex-cli",
        "auth": "chatgpt",
        "model": "gpt-6.2-sol",
        "reasoning_effort": "medium"
      }
    }
  },
  "hashes": {
    "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/R2ABench/Dataset/E-R2A/Python/mytorch/req_final.jsonl": "d46eecb74198f164b3bc1bc55aba402dc6ca78e8516ad7c1936b51cef6682cd6",
    "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/R2ABench/Dataset/E-R2A/Python/mytorch/AD/ad.puml": "7286c6bf6d404a7a8906a92d8bb5413eee38d774ba0a6e2d466d9810d4e9b513",
    "experimentos/contexto_jsonl_codex_v1/salidas/Python/mytorch/3_modelo_validado.json": "b22aab26abf0d555228a46de6ba66117d581decf0dfba05f5261e40064e5fd34",
    "experimentos/contexto_jsonl_codex_v1/salidas/Python/mytorch/4_codigo_final.puml": "f86a41391f908c2bd1673b6c82dab1692b3ec727b670a2b3ea887cfb30e08017",
    "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/R2ABench/Dataset/E-R2A/Python/mytorch/checked_srs.md": "b482d7893db2a787c576ec928480ef6a2a4158d9c7f5c3550b9b733d496fc2a6"
  }
}
```


## Tabla comparativa

| # | Lenguaje | Proyecto | Estado operativo | \|R\| entrada | \|R_A\| | \|C\| | \|K\| | Cobertura(R_A) | Revisión estructural | Render SVG | Nodos GT | Relaciones GT | \|C\|/Nodos GT | \|K\|/Rel. GT |
|---:|---|---|---|---:|---:|---:|---:|---:|:---:|:---:|---:|---:|---:|---:|
| 1 | Python | mytorch | F3 aceptado | 11 | 11 | 12 | 29 | 100.0 % | Conforme | Satisfactorio | 53 | 4 | 0.23 | 7.25 |
| | | **Promedio** | | 11 | 11 | 12 | 29 | 100.0 % | | | 53 | 4 | 0.23 | 7.25 |

## Evaluación R2ABench

L1 jerárquico usa proporciones de 0 a 1. Las cinco dimensiones de L2 usan escala de 1 a 5. ReqCov se informa en porcentaje.

| Proyecto | L1 | Precisión | Recall | F1 | L2 | Completitud | Fidelidad al SRS | Racionalidad | Trazabilidad | Legibilidad | ReqCov % |
|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|
| Python/mytorch | passed | 0.138 | 0.500 | 0.216 | passed | 3 | 3 | 3 | 3 | 3 | 100.0 |

## Estadísticas descriptivas

| Métrica | n | Media | Mediana | Mín. | Máx. |
|---|---:|---:|---:|---:|---:|
| \|R_A\| (requisitos del modelo) | 1 | 11.0 | 11.0 | 11.0 | 11.0 |
| \|C\| (componentes generados) | 1 | 12.0 | 12.0 | 12.0 | 12.0 |
| \|K\| (conectores generados) | 1 | 29.0 | 29.0 | 29.0 | 29.0 |
| Cobertura(R_A) % | 1 | 100.0 | 100.0 | 100.0 | 100.0 |
| Nodos GT | 1 | 53.0 | 53.0 | 53.0 | 53.0 |
| Relaciones GT | 1 | 4.0 | 4.0 | 4.0 | 4.0 |
| \|C\| / Nodos GT | 1 | 0.23 | 0.23 | 0.23 | 0.23 |
| \|K\| / Relaciones GT | 1 | 7.25 | 7.25 | 7.25 | 7.25 |

## Desglose del Ground Truth (`AD/ad.puml`)

| Proyecto | `rectangle` | `component` | `database` | `package` | `node` | `interface` | **Nodos** | `-->` | `..>` | `--` | `..` | **Relaciones** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| mytorch | 35 | 0 | 2 | 16 | 0 | 0 | **53** | 4 | 0 | 0 | 0 | **4** |
| **Promedio** | 35.0 | 0.0 | 2.0 | 16.0 | 0.0 | 0.0 | 53.0 | 4.0 | 0.0 | 0.0 | 0.0 | 4.0 |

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
