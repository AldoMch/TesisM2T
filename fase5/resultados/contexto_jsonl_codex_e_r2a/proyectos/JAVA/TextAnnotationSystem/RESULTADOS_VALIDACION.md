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
| JAVA/TextAnnotationSystem | passed | passed | passed | passed | passed | passed | passed | passed | passed |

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

#### JAVA/TextAnnotationSystem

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
      "CMP_ANNOTATIONS": "CMPANNOTATIONS",
      "CMP_CACHE": "CMPCACHE",
      "CMP_CONVERSION": "CMPCONVERSION",
      "CMP_DEPLOYMENT": "CMPDEPLOYMENT",
      "CMP_DOCUMENTS": "CMPDOCUMENTS",
      "CMP_FILES": "CMPFILES",
      "CMP_IDENTITY": "CMPIDENTITY",
      "CMP_MINING": "CMPMINING",
      "CMP_MODELS": "CMPMODELS",
      "CMP_PRESETS": "CMPPRESETS",
      "CMP_PROJECTS": "CMPPROJECTS",
      "CMP_RECORDS": "CMPRECORDS",
      "CMP_TAGS": "CMPTAGS",
      "CMP_TASKS": "CMPTASKS",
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
    "input_count": 15,
    "candidate_count": 15,
    "declared_coverage": {
      "universe": "R_A = IDs del candidato (contrato actual F3)",
      "numerator": 15,
      "denominator": 15,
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
        "/tmp/tesis_m2t_ufmblidp/candidate.puml"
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
      "duration_seconds": 1.3125325979999616
    },
    "render": {
      "command": [
        "/usr/bin/plantuml",
        "-charset",
        "UTF-8",
        "-tsvg",
        "/tmp/tesis_m2t_ufmblidp/candidate.puml"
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
      "duration_seconds": 3.7071130790000097,
      "artifact_sha256": "a034b912cdda5c5ff3be33e4c42f78afa54bda0dbbcff8e7a973ad830c3d79dc",
      "artifact": "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/fase5/resultados/contexto_jsonl_codex_e_r2a/proyectos/JAVA/TextAnnotationSystem/evidencias_fase5/JAVA_TextAnnotationSystem_2026-12-01_19-43-56_252837.svg"
    }
  },
  "l1": {
    "status": "passed",
    "metric_variant": "l1-hierarchy-offline-v1",
    "metrics": {
      "l1_metric_version": "l1-hierarchy-offline-v1",
      "l1_status": "completed",
      "l1_reference_node_count": 15,
      "l1_predicted_node_count": 15,
      "l1_reference_edge_count": 10,
      "l1_predicted_edge_count": 35,
      "l1_node_coverage": 0.666667,
      "l1_gen_precision": 1.0,
      "l1_edge_precision": 0.266667,
      "l1_edge_recall": 0.2,
      "l1_edge_f1": 0.228571,
      "l1_boundary_accuracy": 0.9,
      "l1_matched_group_count": 10,
      "l1_structural_similarity": 57.5,
      "l1_structural_discrepancy": 34,
      "l1_structural_denominator": 80,
      "l1_unmatched_reference_node_count": 2,
      "l1_unmatched_predicted_node_count": 1,
      "l1_matched_node_count": 14,
      "l1_layer_disagreement_count": 1,
      "l1_unmatched_reference_edge_count": 8,
      "l1_unmatched_predicted_edge_count": 22,
      "l1_comparable_reference_edge_count": 10,
      "l1_comparable_predicted_edge_count": 30,
      "l1_covered_reference_edge_count": 2,
      "l1_supported_predicted_edge_count": 8,
      "l1_excluded_internal_reference_edge_count": 0,
      "l1_excluded_internal_predicted_edge_count": 5,
      "l1_reference_grouping_node_count": 6,
      "l1_reference_container_edge_count": 10,
      "l1_reference_undirected_edge_count": 0,
      "l1_reference_duplicate_edge_count": 0,
      "l1_reference_layout_edge_count": 0,
      "l1_predicted_grouping_node_count": 5,
      "l1_predicted_container_edge_count": 0,
      "l1_predicted_undirected_edge_count": 0,
      "l1_predicted_duplicate_edge_count": 0,
      "l1_predicted_layout_edge_count": 0,
      "l1_alignment_metric_version": "l1-correspondence-v2",
      "l1_reference_graph_node_count": 21,
      "l1_reference_unanchored_edge_count": 4,
      "l1_reference_included_container_edge_count": 10,
      "l1_predicted_graph_node_count": 20,
      "l1_predicted_unanchored_edge_count": 4,
      "l1_predicted_included_container_edge_count": 0,
      "l1_god_ratio": 0.0
    },
    "edge_audit": {
      "precision": 0.26666666666666666,
      "recall": 0.2,
      "f1": 0.2285714285714286,
      "reference_edges": [
        [
          "Global::Annotation Models",
          "Global::Application Layer-Ant\\nDesign / Vue.js"
        ],
        [
          "Global::Annotation Models",
          "Global::Business Service Layer-\\nSpring Boot"
        ],
        [
          "Global::Annotation Models",
          "Global::Gateway Layer"
        ],
        [
          "Global::Application Layer-Ant\\nDesign / Vue.js",
          "Global::Gateway Layer"
        ],
        [
          "Global::Business Service Layer-\\nSpring Boot",
          "Global::Data Storage Layer"
        ],
        [
          "Global::Gateway Layer",
          "Global::Business Service Layer-\\nSpring Boot"
        ],
        [
          "Global::Infrastructure Layer",
          "Global::Application Layer-Ant\\nDesign / Vue.js"
        ],
        [
          "Global::Infrastructure Layer",
          "Global::Business Service Layer-\\nSpring Boot"
        ],
        [
          "Global::Infrastructure Layer",
          "Global::Data Storage Layer"
        ],
        [
          "Global::Infrastructure Layer",
          "Global::Gateway Layer"
        ]
      ],
      "predicted_edges": [
        [
          "business::Servicio de anotaciones",
          "business::Servicio de configuración de anotación y extracción"
        ],
        [
          "business::Servicio de anotaciones",
          "business::Servicio de identidad y contexto"
        ],
        [
          "business::Servicio de anotaciones",
          "data::Repositorio de registros e índices"
        ],
        [
          "business::Servicio de configuración de anotación y extracción",
          "business::Servicio de identidad y contexto"
        ],
        [
          "business::Servicio de configuración de anotación y extracción",
          "data::Repositorio de registros e índices"
        ],
        [
          "business::Servicio de documentos de anotación",
          "data::Almacén de archivos"
        ],
        [
          "business::Servicio de documentos de anotación",
          "data::Repositorio de registros e índices"
        ],
        [
          "business::Servicio de etiquetas",
          "data::Repositorio de registros e índices"
        ],
        [
          "business::Servicio de identidad y contexto",
          "data::Repositorio de registros e índices"
        ],
        [
          "business::Servicio de minería de texto",
          "business::Servicio de anotaciones"
        ],
        [
          "business::Servicio de minería de texto",
          "business::Servicio de configuración de anotación y extracción"
        ],
        [
          "business::Servicio de minería de texto",
          "business::Servicio de identidad y contexto"
        ],
        [
          "business::Servicio de minería de texto",
          "processing::Integración y ejecución de modelos"
        ],
        [
          "business::Servicio de minería de texto",
          "processing::Servicio de conversión de documentos"
        ],
        [
          "business::Servicio de proyectos",
          "data::Repositorio de registros e índices"
        ],
        [
          "business::Servicio de tareas",
          "data::Repositorio de registros e índices"
        ],
        [
          "data::Repositorio de registros e índices",
          "data::Caché de consultas"
        ],
        [
          "operations::Configuración de ejecución y despliegue",
          "business::Servicio de minería de texto"
        ],
        [
          "operations::Configuración de ejecución y despliegue",
          "processing::Servicio de conversión de documentos"
        ],
        [
          "presentation::Cliente web",
          "business::Servicio de anotaciones"
        ],
        [
          "presentation::Cliente web",
          "business::Servicio de configuración de anotación y extracción"
        ],
        [
          "presentation::Cliente web",
          "business::Servicio de documentos de anotación"
        ],
        [
          "presentation::Cliente web",
          "business::Servicio de etiquetas"
        ],
        [
          "presentation::Cliente web",
          "business::Servicio de identidad y contexto"
        ],
        [
          "presentation::Cliente web",
          "business::Servicio de minería de texto"
        ],
        [
          "presentation::Cliente web",
          "business::Servicio de proyectos"
        ],
        [
          "presentation::Cliente web",
          "business::Servicio de tareas"
        ],
        [
          "processing::Integración y ejecución de modelos",
          "data::Almacén de archivos"
        ],
        [
          "processing::Servicio de conversión de documentos",
          "data::Almacén de archivos"
        ],
        [
          "processing::Servicio de conversión de documentos",
          "data::Repositorio de registros e índices"
        ]
      ],
      "covered_reference_edges": [
        [
          "Global::Business Service Layer-\\nSpring Boot",
          "Global::Data Storage Layer"
        ],
        [
          "Global::Infrastructure Layer",
          "Global::Business Service Layer-\\nSpring Boot"
        ]
      ],
      "supported_predicted_edges": [
        [
          "business::Servicio de anotaciones",
          "data::Repositorio de registros e índices"
        ],
        [
          "business::Servicio de documentos de anotación",
          "data::Almacén de archivos"
        ],
        [
          "business::Servicio de documentos de anotación",
          "data::Repositorio de registros e índices"
        ],
        [
          "business::Servicio de etiquetas",
          "data::Repositorio de registros e índices"
        ],
        [
          "business::Servicio de identidad y contexto",
          "data::Repositorio de registros e índices"
        ],
        [
          "business::Servicio de proyectos",
          "data::Repositorio de registros e índices"
        ],
        [
          "business::Servicio de tareas",
          "data::Repositorio de registros e índices"
        ],
        [
          "operations::Configuración de ejecución y despliegue",
          "business::Servicio de minería de texto"
        ]
      ],
      "unmatched_reference_edges": [
        [
          "Global::Annotation Models",
          "Global::Application Layer-Ant\\nDesign / Vue.js"
        ],
        [
          "Global::Annotation Models",
          "Global::Business Service Layer-\\nSpring Boot"
        ],
        [
          "Global::Annotation Models",
          "Global::Gateway Layer"
        ],
        [
          "Global::Application Layer-Ant\\nDesign / Vue.js",
          "Global::Gateway Layer"
        ],
        [
          "Global::Gateway Layer",
          "Global::Business Service Layer-\\nSpring Boot"
        ],
        [
          "Global::Infrastructure Layer",
          "Global::Application Layer-Ant\\nDesign / Vue.js"
        ],
        [
          "Global::Infrastructure Layer",
          "Global::Data Storage Layer"
        ],
        [
          "Global::Infrastructure Layer",
          "Global::Gateway Layer"
        ]
      ],
      "unmatched_predicted_edges": [
        [
          "business::Servicio de anotaciones",
          "business::Servicio de configuración de anotación y extracción"
        ],
        [
          "business::Servicio de anotaciones",
          "business::Servicio de identidad y contexto"
        ],
        [
          "business::Servicio de configuración de anotación y extracción",
          "business::Servicio de identidad y contexto"
        ],
        [
          "business::Servicio de configuración de anotación y extracción",
          "data::Repositorio de registros e índices"
        ],
        [
          "business::Servicio de minería de texto",
          "business::Servicio de anotaciones"
        ],
        [
          "business::Servicio de minería de texto",
          "business::Servicio de configuración de anotación y extracción"
        ],
        [
          "business::Servicio de minería de texto",
          "business::Servicio de identidad y contexto"
        ],
        [
          "business::Servicio de minería de texto",
          "processing::Integración y ejecución de modelos"
        ],
        [
          "business::Servicio de minería de texto",
          "processing::Servicio de conversión de documentos"
        ],
        [
          "data::Repositorio de registros e índices",
          "data::Caché de consultas"
        ],
        [
          "operations::Configuración de ejecución y despliegue",
          "processing::Servicio de conversión de documentos"
        ],
        [
          "presentation::Cliente web",
          "business::Servicio de anotaciones"
        ],
        [
          "presentation::Cliente web",
          "business::Servicio de configuración de anotación y extracción"
        ],
        [
          "presentation::Cliente web",
          "business::Servicio de documentos de anotación"
        ],
        [
          "presentation::Cliente web",
          "business::Servicio de etiquetas"
        ],
        [
          "presentation::Cliente web",
          "business::Servicio de identidad y contexto"
        ],
        [
          "presentation::Cliente web",
          "business::Servicio de minería de texto"
        ],
        [
          "presentation::Cliente web",
          "business::Servicio de proyectos"
        ],
        [
          "presentation::Cliente web",
          "business::Servicio de tareas"
        ],
        [
          "processing::Integración y ejecución de modelos",
          "data::Almacén de archivos"
        ],
        [
          "processing::Servicio de conversión de documentos",
          "data::Almacén de archivos"
        ],
        [
          "processing::Servicio de conversión de documentos",
          "data::Repositorio de registros e índices"
        ]
      ],
      "internal_reference_edges": [],
      "internal_predicted_edges": [
        [
          "business::Servicio de anotaciones",
          "business::Servicio de etiquetas"
        ],
        [
          "business::Servicio de documentos de anotación",
          "business::Servicio de proyectos"
        ],
        [
          "business::Servicio de proyectos",
          "business::Servicio de identidad y contexto"
        ],
        [
          "business::Servicio de tareas",
          "business::Servicio de identidad y contexto"
        ],
        [
          "business::Servicio de tareas",
          "business::Servicio de proyectos"
        ]
      ],
      "reference_witnesses": [
        {
          "edge_index": 4,
          "counterpart_index": 2,
          "source_group": 3,
          "target_group": 7
        },
        {
          "edge_index": 7,
          "counterpart_index": 17,
          "source_group": 9,
          "target_group": 5
        }
      ],
      "predicted_witnesses": [
        {
          "edge_index": 2,
          "counterpart_index": 4,
          "source_group": 3,
          "target_group": 7
        },
        {
          "edge_index": 5,
          "counterpart_index": 4,
          "source_group": 4,
          "target_group": 6
        },
        {
          "edge_index": 6,
          "counterpart_index": 4,
          "source_group": 4,
          "target_group": 7
        },
        {
          "edge_index": 7,
          "counterpart_index": 4,
          "source_group": 3,
          "target_group": 7
        },
        {
          "edge_index": 8,
          "counterpart_index": 4,
          "source_group": 4,
          "target_group": 7
        },
        {
          "edge_index": 14,
          "counterpart_index": 4,
          "source_group": 4,
          "target_group": 7
        },
        {
          "edge_index": 15,
          "counterpart_index": 4,
          "source_group": 4,
          "target_group": 7
        },
        {
          "edge_index": 17,
          "counterpart_index": 7,
          "source_group": 9,
          "target_group": 5
        }
      ],
      "reference_endpoint_anchors": {
        "Annotation Models::Entity Model - ChatGPT/\\nLLM": [
          0
        ],
        "Annotation Models::Paragraph Model - Google\\nBERT": [
          0
        ],
        "Application Layer-Ant\\nDesign / Vue.js::Intelligent Mining": [
          1
        ],
        "Application Layer-Ant\\nDesign / Vue.js::Preset Sharing": [
          2
        ],
        "Application Layer-Ant\\nDesign / Vue.js::Text Annotation": [
          1
        ],
        "Business Service Layer-\\nSpring Boot::Annotation Service": [
          3
        ],
        "Business Service Layer-\\nSpring Boot::Management Service": [
          4
        ],
        "Business Service Layer-\\nSpring Boot::Mining Service": [
          5
        ],
        "Data Storage Layer::MinIO Object Storage": [
          6
        ],
        "Data Storage Layer::MySQL Structured\\nDatabase": [
          7
        ],
        "Data Storage Layer::Redis Cache": [
          8
        ],
        "Gateway Layer::Nginx Gateway": [],
        "Global::Annotation Models": [
          0
        ],
        "Global::Application Layer-Ant\\nDesign / Vue.js": [
          1,
          2
        ],
        "Global::Business Service Layer-\\nSpring Boot": [
          3,
          4,
          5
        ],
        "Global::Data Storage Layer": [
          6,
          7,
          8
        ],
        "Global::Gateway Layer": [],
        "Global::Infrastructure Layer": [
          9
        ],
        "Infrastructure Layer::Docker Containerization": [
          9
        ],
        "Infrastructure Layer::RabbitMQ Message Queue": [],
        "Infrastructure Layer::Tencent Cloud Server": [
          9
        ]
      },
      "predicted_endpoint_anchors": {
        "Global::business": [
          2,
          3,
          4,
          5
        ],
        "Global::data": [
          6,
          7,
          8
        ],
        "Global::operations": [
          9
        ],
        "Global::presentation": [
          1
        ],
        "Global::processing": [
          0
        ],
        "business::Servicio de anotaciones": [
          3
        ],
        "business::Servicio de configuración de anotación y extracción": [
          2
        ],
        "business::Servicio de documentos de anotación": [
          4
        ],
        "business::Servicio de etiquetas": [
          3
        ],
        "business::Servicio de identidad y contexto": [
          4
        ],
        "business::Servicio de minería de texto": [
          5
        ],
        "business::Servicio de proyectos": [
          4
        ],
        "business::Servicio de tareas": [
          4
        ],
        "data::Almacén de archivos": [
          6
        ],
        "data::Caché de consultas": [
          8
        ],
        "data::Repositorio de registros e índices": [
          7
        ],
        "operations::Configuración de ejecución y despliegue": [
          9
        ],
        "presentation::Cliente web": [
          1
        ],
        "processing::Integración y ejecución de modelos": [
          0
        ],
        "processing::Servicio de conversión de documentos": []
      },
      "reference_unanchored_edges": [
        [
          "Global::Annotation Models",
          "Global::Gateway Layer"
        ],
        [
          "Global::Application Layer-Ant\\nDesign / Vue.js",
          "Global::Gateway Layer"
        ],
        [
          "Global::Gateway Layer",
          "Global::Business Service Layer-\\nSpring Boot"
        ],
        [
          "Global::Infrastructure Layer",
          "Global::Gateway Layer"
        ]
      ],
      "predicted_unanchored_edges": [
        [
          "business::Servicio de minería de texto",
          "processing::Servicio de conversión de documentos"
        ],
        [
          "operations::Configuración de ejecución y despliegue",
          "processing::Servicio de conversión de documentos"
        ],
        [
          "processing::Servicio de conversión de documentos",
          "data::Almacén de archivos"
        ],
        [
          "processing::Servicio de conversión de documentos",
          "data::Repositorio de registros e índices"
        ]
      ]
    },
    "alignment_source": "judge",
    "alignment_file": "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/fase5/resultados/contexto_jsonl_codex_e_r2a/proyectos/JAVA/TextAnnotationSystem/evidencias_benchmark/l1-bd6dd545c6dc1c76451ec05bf38510a775eb7f0cc2700c1fc6f6029a2136831e.json",
    "alignment_provenance": {
      "fingerprint": "62e008b085e0e615e6354931f9652e24ada333f44c74a871932fad846561ab6c",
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
    "alignment_data_sha256": "b67ad0c53a15d23bcb97c2a2af5000826ab3e86edaca3d97eb1ffe22cbc3bd98"
  },
  "l2": {
    "status": "passed",
    "model": "gpt-6.2-sol",
    "source": "judge",
    "evidence_file": "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/fase5/resultados/contexto_jsonl_codex_e_r2a/proyectos/JAVA/TextAnnotationSystem/evidencias_benchmark/l2-fa6304ec49302e552a8488880d8dd034bad7ba3255c702bccf73b75dc2aa9232.json",
    "metrics": {
      "l2_status": "completed",
      "l2_completeness_score": 2,
      "l2_completeness_reasoning": "La conversión está conectada a minería, pero falta el flujo desde los documentos de anotación que exige FR-018. El diagrama omite Nginx, Spring Gateway y Spring Security, los mecanismos de Spring Cloud, RabbitMQ, Docker, Tencent Cloud y Mybatis. Tampoco identifica Axios, Vue y Ant Design, MySQL, Minio y Redis, ni la asignación de BERT a párrafos y GPT a entidades. NFR-002 queda sin un mecanismo explícito para grandes volúmenes de texto. Las responsabilidades de las notas sí cubren los flujos principales de anotación y minería, incluida la reutilización de resultados y la extracción con pocos ejemplos. Para asr_coverage se ponderaron 18 aspectos con 1 para cobertura explícita, 0,5 para parcial y 0 para ausente. Hay cuatro explícitos, preajustes, transferencia de resultados, pocos ejemplos y separación por capas. Hay siete parciales, comunicación web asíncrona, seguridad, almacenamiento relacional, almacenamiento de objetos, caché, conversión asíncrona e integración de modelos. Los siete ausentes son la pila de interfaz, Nginx, los mecanismos de Spring Cloud, Mybatis, Docker, Tencent Cloud y el procesamiento de grandes volúmenes.",
      "l2_faithfulness_score": 2,
      "l2_faithfulness_reasoning": "Las ocho flechas del cliente llegan directamente a servicios y dejan sin representar la intermediación exigida por COM-002 y C-003. El repositorio decide la lectura e invalidación de caché, aunque DSR-003 solo exige el uso de Redis como caché. FR-002 exige conservar el contexto relevante, pero no respalda su persistencia relacional ni la restauración de estado en el cliente como mecanismos concretos. NFR-004 y NFR-006 tampoco justifican las dos dependencias de configuración y escalado independiente reservadas a minería y conversión. FR-020 y FR-021 respaldan procesar texto, pero no la lectura directa del almacén por el componente de modelos. La tasa cuenta estas 13 relaciones sin respaldo suficiente sobre 50 elementos estructurales declarados, 15 componentes y 35 relaciones. Las afirmaciones adicionales de las notas se valoran cualitativamente.",
      "l2_architectural_rationality_score": 3,
      "l2_architectural_rationality_reasoning": "Las dependencias del cliente dejan indeterminado dónde se aplican la autorización y el balanceo requeridos por C-003 y COM-002. Una sola relación entre minería y conversión combina el envío asíncrono con la consulta de referencias, sin distinguir la cola exigida por COM-004 del acceso al resultado. El componente de registros mezcla persistencia con política de caché, y el de despliegue no muestra límites de ejecución ni explica por qué el escalado se aplica solo a dos servicios. La separación entre presentación, funciones de negocio, procesamiento y almacenamiento sigue siendo coherente con la perspectiva del producto y con la división entre registros y objetos de AD-003.",
      "l2_traceability_score": 2,
      "l2_traceability_reasoning": "Los identificadores primarios TextAnnotationSystem-R001-A y TextAnnotationSystem-R007-C no existen en la SRS proporcionada. Sus listas de fuentes sí incluyen IDs verificables, pero varias asociaciones son imprecisas. Por ejemplo, COM-001 describe llamadas Axios y no respalda el comportamiento de la caché, mientras que DIF-003 y DSR-002 se citan para identidad pese a referirse al almacenamiento de archivos. Ninguna de las 35 relaciones tiene una traza propia que permita auditar decisiones como la invalidación de caché o la configuración selectiva del escalado. En cambio, FR-014 a FR-016 sí sustentan de forma directa la nota del servicio de anotaciones.",
      "l2_readability_score": 3,
      "l2_readability_reasoning": "Las 35 flechas y las notas repetidas de almacenamiento dificultan seguir los recorridos principales. Los paquetes agrupan por capa, pero no delimitan los dos subsistemas descritos en la SRS, y la misma notación se usa para llamadas web, solicitudes asíncronas, persistencia y configuración de despliegue. Las etiquetas de los componentes y la agrupación de datos y procesamiento permiten identificar las responsabilidades principales.",
      "l2_asr_coverage": 0.4167,
      "l2_unsupported_inference_rate": 0.26,
      "l2_raw_json": "{\"scores\": {\"completeness\": {\"score\": 2, \"reasoning\": \"La conversión está conectada a minería, pero falta el flujo desde los documentos de anotación que exige FR-018. El diagrama omite Nginx, Spring Gateway y Spring Security, los mecanismos de Spring Cloud, RabbitMQ, Docker, Tencent Cloud y Mybatis. Tampoco identifica Axios, Vue y Ant Design, MySQL, Minio y Redis, ni la asignación de BERT a párrafos y GPT a entidades. NFR-002 queda sin un mecanismo explícito para grandes volúmenes de texto. Las responsabilidades de las notas sí cubren los flujos principales de anotación y minería, incluida la reutilización de resultados y la extracción con pocos ejemplos. Para asr_coverage se ponderaron 18 aspectos con 1 para cobertura explícita, 0,5 para parcial y 0 para ausente. Hay cuatro explícitos, preajustes, transferencia de resultados, pocos ejemplos y separación por capas. Hay siete parciales, comunicación web asíncrona, seguridad, almacenamiento relacional, almacenamiento de objetos, caché, conversión asíncrona e integración de modelos. Los siete ausentes son la pila de interfaz, Nginx, los mecanismos de Spring Cloud, Mybatis, Docker, Tencent Cloud y el procesamiento de grandes volúmenes.\"}, \"faithfulness\": {\"score\": 2, \"reasoning\": \"Las ocho flechas del cliente llegan directamente a servicios y dejan sin representar la intermediación exigida por COM-002 y C-003. El repositorio decide la lectura e invalidación de caché, aunque DSR-003 solo exige el uso de Redis como caché. FR-002 exige conservar el contexto relevante, pero no respalda su persistencia relacional ni la restauración de estado en el cliente como mecanismos concretos. NFR-004 y NFR-006 tampoco justifican las dos dependencias de configuración y escalado independiente reservadas a minería y conversión. FR-020 y FR-021 respaldan procesar texto, pero no la lectura directa del almacén por el componente de modelos. La tasa cuenta estas 13 relaciones sin respaldo suficiente sobre 50 elementos estructurales declarados, 15 componentes y 35 relaciones. Las afirmaciones adicionales de las notas se valoran cualitativamente.\"}, \"architectural_rationality\": {\"score\": 3, \"reasoning\": \"Las dependencias del cliente dejan indeterminado dónde se aplican la autorización y el balanceo requeridos por C-003 y COM-002. Una sola relación entre minería y conversión combina el envío asíncrono con la consulta de referencias, sin distinguir la cola exigida por COM-004 del acceso al resultado. El componente de registros mezcla persistencia con política de caché, y el de despliegue no muestra límites de ejecución ni explica por qué el escalado se aplica solo a dos servicios. La separación entre presentación, funciones de negocio, procesamiento y almacenamiento sigue siendo coherente con la perspectiva del producto y con la división entre registros y objetos de AD-003.\"}, \"traceability\": {\"score\": 2, \"reasoning\": \"Los identificadores primarios TextAnnotationSystem-R001-A y TextAnnotationSystem-R007-C no existen en la SRS proporcionada. Sus listas de fuentes sí incluyen IDs verificables, pero varias asociaciones son imprecisas. Por ejemplo, COM-001 describe llamadas Axios y no respalda el comportamiento de la caché, mientras que DIF-003 y DSR-002 se citan para identidad pese a referirse al almacenamiento de archivos. Ninguna de las 35 relaciones tiene una traza propia que permita auditar decisiones como la invalidación de caché o la configuración selectiva del escalado. En cambio, FR-014 a FR-016 sí sustentan de forma directa la nota del servicio de anotaciones.\"}, \"readability\": {\"score\": 3, \"reasoning\": \"Las 35 flechas y las notas repetidas de almacenamiento dificultan seguir los recorridos principales. Los paquetes agrupan por capa, pero no delimitan los dos subsistemas descritos en la SRS, y la misma notación se usa para llamadas web, solicitudes asíncronas, persistencia y configuración de despliegue. Las etiquetas de los componentes y la agrupación de datos y procesamiento permiten identificar las responsabilidades principales.\"}}, \"metrics\": {\"asr_coverage\": 0.4167, \"unsupported_inference_rate\": 0.26}}",
      "l2_raw_response": "{\n  \"scores\": {\n    \"completeness\": {\n      \"score\": 2,\n      \"reasoning\": \"La conversión está conectada a minería, pero falta el flujo desde los documentos de anotación que exige FR-018. El diagrama omite Nginx, Spring Gateway y Spring Security, los mecanismos de Spring Cloud, RabbitMQ, Docker, Tencent Cloud y Mybatis. Tampoco identifica Axios, Vue y Ant Design, MySQL, Minio y Redis, ni la asignación de BERT a párrafos y GPT a entidades. NFR-002 queda sin un mecanismo explícito para grandes volúmenes de texto. Las responsabilidades de las notas sí cubren los flujos principales de anotación y minería, incluida la reutilización de resultados y la extracción con pocos ejemplos. Para asr_coverage se ponderaron 18 aspectos con 1 para cobertura explícita, 0,5 para parcial y 0 para ausente. Hay cuatro explícitos, preajustes, transferencia de resultados, pocos ejemplos y separación por capas. Hay siete parciales, comunicación web asíncrona, seguridad, almacenamiento relacional, almacenamiento de objetos, caché, conversión asíncrona e integración de modelos. Los siete ausentes son la pila de interfaz, Nginx, los mecanismos de Spring Cloud, Mybatis, Docker, Tencent Cloud y el procesamiento de grandes volúmenes.\"\n    },\n    \"faithfulness\": {\n      \"score\": 2,\n      \"reasoning\": \"Las ocho flechas del cliente llegan directamente a servicios y dejan sin representar la intermediación exigida por COM-002 y C-003. El repositorio decide la lectura e invalidación de caché, aunque DSR-003 solo exige el uso de Redis como caché. FR-002 exige conservar el contexto relevante, pero no respalda su persistencia relacional ni la restauración de estado en el cliente como mecanismos concretos. NFR-004 y NFR-006 tampoco justifican las dos dependencias de configuración y escalado independiente reservadas a minería y conversión. FR-020 y FR-021 respaldan procesar texto, pero no la lectura directa del almacén por el componente de modelos. La tasa cuenta estas 13 relaciones sin respaldo suficiente sobre 50 elementos estructurales declarados, 15 componentes y 35 relaciones. Las afirmaciones adicionales de las notas se valoran cualitativamente.\"\n    },\n    \"architectural_rationality\": {\n      \"score\": 3,\n      \"reasoning\": \"Las dependencias del cliente dejan indeterminado dónde se aplican la autorización y el balanceo requeridos por C-003 y COM-002. Una sola relación entre minería y conversión combina el envío asíncrono con la consulta de referencias, sin distinguir la cola exigida por COM-004 del acceso al resultado. El componente de registros mezcla persistencia con política de caché, y el de despliegue no muestra límites de ejecución ni explica por qué el escalado se aplica solo a dos servicios. La separación entre presentación, funciones de negocio, procesamiento y almacenamiento sigue siendo coherente con la perspectiva del producto y con la división entre registros y objetos de AD-003.\"\n    },\n    \"traceability\": {\n      \"score\": 2,\n      \"reasoning\": \"Los identificadores primarios TextAnnotationSystem-R001-A y TextAnnotationSystem-R007-C no existen en la SRS proporcionada. Sus listas de fuentes sí incluyen IDs verificables, pero varias asociaciones son imprecisas. Por ejemplo, COM-001 describe llamadas Axios y no respalda el comportamiento de la caché, mientras que DIF-003 y DSR-002 se citan para identidad pese a referirse al almacenamiento de archivos. Ninguna de las 35 relaciones tiene una traza propia que permita auditar decisiones como la invalidación de caché o la configuración selectiva del escalado. En cambio, FR-014 a FR-016 sí sustentan de forma directa la nota del servicio de anotaciones.\"\n    },\n    \"readability\": {\n      \"score\": 3,\n      \"reasoning\": \"Las 35 flechas y las notas repetidas de almacenamiento dificultan seguir los recorridos principales. Los paquetes agrupan por capa, pero no delimitan los dos subsistemas descritos en la SRS, y la misma notación se usa para llamadas web, solicitudes asíncronas, persistencia y configuración de despliegue. Las etiquetas de los componentes y la agrupación de datos y procesamiento permiten identificar las responsabilidades principales.\"\n    }\n  },\n  \"metrics\": {\n    \"asr_coverage\": 0.4167,\n    \"unsupported_inference_rate\": 0.26\n  }\n}",
      "l2_normalized_json": "{\"scores\": {\"completeness\": {\"score\": 2, \"reasoning\": \"La conversión está conectada a minería, pero falta el flujo desde los documentos de anotación que exige FR-018. El diagrama omite Nginx, Spring Gateway y Spring Security, los mecanismos de Spring Cloud, RabbitMQ, Docker, Tencent Cloud y Mybatis. Tampoco identifica Axios, Vue y Ant Design, MySQL, Minio y Redis, ni la asignación de BERT a párrafos y GPT a entidades. NFR-002 queda sin un mecanismo explícito para grandes volúmenes de texto. Las responsabilidades de las notas sí cubren los flujos principales de anotación y minería, incluida la reutilización de resultados y la extracción con pocos ejemplos. Para asr_coverage se ponderaron 18 aspectos con 1 para cobertura explícita, 0,5 para parcial y 0 para ausente. Hay cuatro explícitos, preajustes, transferencia de resultados, pocos ejemplos y separación por capas. Hay siete parciales, comunicación web asíncrona, seguridad, almacenamiento relacional, almacenamiento de objetos, caché, conversión asíncrona e integración de modelos. Los siete ausentes son la pila de interfaz, Nginx, los mecanismos de Spring Cloud, Mybatis, Docker, Tencent Cloud y el procesamiento de grandes volúmenes.\"}, \"faithfulness\": {\"score\": 2, \"reasoning\": \"Las ocho flechas del cliente llegan directamente a servicios y dejan sin representar la intermediación exigida por COM-002 y C-003. El repositorio decide la lectura e invalidación de caché, aunque DSR-003 solo exige el uso de Redis como caché. FR-002 exige conservar el contexto relevante, pero no respalda su persistencia relacional ni la restauración de estado en el cliente como mecanismos concretos. NFR-004 y NFR-006 tampoco justifican las dos dependencias de configuración y escalado independiente reservadas a minería y conversión. FR-020 y FR-021 respaldan procesar texto, pero no la lectura directa del almacén por el componente de modelos. La tasa cuenta estas 13 relaciones sin respaldo suficiente sobre 50 elementos estructurales declarados, 15 componentes y 35 relaciones. Las afirmaciones adicionales de las notas se valoran cualitativamente.\"}, \"architectural_rationality\": {\"score\": 3, \"reasoning\": \"Las dependencias del cliente dejan indeterminado dónde se aplican la autorización y el balanceo requeridos por C-003 y COM-002. Una sola relación entre minería y conversión combina el envío asíncrono con la consulta de referencias, sin distinguir la cola exigida por COM-004 del acceso al resultado. El componente de registros mezcla persistencia con política de caché, y el de despliegue no muestra límites de ejecución ni explica por qué el escalado se aplica solo a dos servicios. La separación entre presentación, funciones de negocio, procesamiento y almacenamiento sigue siendo coherente con la perspectiva del producto y con la división entre registros y objetos de AD-003.\"}, \"traceability\": {\"score\": 2, \"reasoning\": \"Los identificadores primarios TextAnnotationSystem-R001-A y TextAnnotationSystem-R007-C no existen en la SRS proporcionada. Sus listas de fuentes sí incluyen IDs verificables, pero varias asociaciones son imprecisas. Por ejemplo, COM-001 describe llamadas Axios y no respalda el comportamiento de la caché, mientras que DIF-003 y DSR-002 se citan para identidad pese a referirse al almacenamiento de archivos. Ninguna de las 35 relaciones tiene una traza propia que permita auditar decisiones como la invalidación de caché o la configuración selectiva del escalado. En cambio, FR-014 a FR-016 sí sustentan de forma directa la nota del servicio de anotaciones.\"}, \"readability\": {\"score\": 3, \"reasoning\": \"Las 35 flechas y las notas repetidas de almacenamiento dificultan seguir los recorridos principales. Los paquetes agrupan por capa, pero no delimitan los dos subsistemas descritos en la SRS, y la misma notación se usa para llamadas web, solicitudes asíncronas, persistencia y configuración de despliegue. Las etiquetas de los componentes y la agrupación de datos y procesamiento permiten identificar las responsabilidades principales.\"}}, \"metrics\": {\"asr_coverage\": 0.4167, \"unsupported_inference_rate\": 0.26}}",
      "l2_format_repaired": false,
      "l2_error": null,
      "l2_requirement_coverage": 1.0,
      "l2_requirement_coverage_percent": 100.0,
      "l2_requirement_coverage_status": "completed",
      "l2_requirement_coverage_error": null,
      "l2_requirement_coverage_version": "reqcov-main-responsibility-v1",
      "l2_requirement_count": 15,
      "l2_covered_requirement_count": 15,
      "l2_requirement_assessments_json": "[{\"req_id\": \"TextAnnotationSystem-R001-A\", \"main_responsibility\": \"Account registration, authentication, session management, and access to personal information\", \"covered\": 1, \"evidence\": [\"note right of CMPIDENTITY\\nResponsabilidad declarada: Registrar cuentas, autenticar usuarios, iniciar y cerrar sesiones y permitir la consulta de información personal.\"], \"reason\": \"The identity service is explicitly responsible for registration, authentication, login, logout, and personal information viewing.\"}, {\"req_id\": \"TextAnnotationSystem-R001-B\", \"main_responsibility\": \"Access for administrators, annotators, and researchers, with workflow state preserved across authorized role and task switches\", \"covered\": 1, \"evidence\": [\"Validar el acceso como administrador de anotación, anotador o investigador, y guardar y recuperar el estado pertinente al cambiar entre contextos autorizados de rol y tarea.\", \"CMPIDENTITY --> CMPRECORDS : persistencia_de_cuentas_y_contextos\", \"Enviar solicitudes asíncronas a los servicios y restaurar el estado de la interfaz al retomar un contexto autorizado.\"], \"reason\": \"The identity service validates the three roles and persists context, while the web client restores interface state when a context is resumed.\"}, {\"req_id\": \"TextAnnotationSystem-R002-A\", \"main_responsibility\": \"Administrator management of configurable presets, rules, and templates for paragraph and entity annotation and extraction\", \"covered\": 1, \"evidence\": [\"note right of CMPPRESETS\\nResponsabilidad declarada: Permitir que los administradores definan y mantengan preajustes, reglas y plantillas para anotar y extraer párrafos y entidades, y entregar la configuración aplicable a cada flujo.\"], \"reason\": \"The configuration service owns administrator-defined presets, rules, and templates and supplies them to the applicable workflows.\"}, {\"req_id\": \"TextAnnotationSystem-R002-B\", \"main_responsibility\": \"Administration of annotation projects and their assigned annotators\", \"covered\": 1, \"evidence\": [\"note right of CMPPROJECTS\\nResponsabilidad declarada: Permitir que los administradores creen, actualicen, listen y consulten proyectos de anotación, y que incorporen, retiren y consulten a los anotadores asignados a cada proyecto.\"], \"reason\": \"The project service owns project management and membership management for each project.\"}, {\"req_id\": \"TextAnnotationSystem-R003-A\", \"main_responsibility\": \"Project-based annotation document management, including metadata, file references, and downloads\", \"covered\": 1, \"evidence\": [\"note right of CMPDOCUMENTS\\nResponsabilidad declarada: Cargar, eliminar, visualizar y consultar documentos de anotación por proyecto, mantener sus metadatos y referencias de archivo y servir la descarga de los archivos referenciados.\"], \"reason\": \"The annotation document service manages documents by project, retains metadata and references, and serves downloads.\"}, {\"req_id\": \"TextAnnotationSystem-R003-B\", \"main_responsibility\": \"Annotation tag management and lookup by task or document\", \"covered\": 1, \"evidence\": [\"note right of CMPTAGS\\nResponsabilidad declarada: Crear, editar, eliminar y consultar etiquetas de anotación, y resolver las consultas de etiquetas asociadas con tareas o documentos.\"], \"reason\": \"The tag service manages tag records and resolves tag associations for tasks and documents.\"}, {\"req_id\": \"TextAnnotationSystem-R003-C\", \"main_responsibility\": \"Annotation task assignment, lookup, completion, and task-level statistics\", \"covered\": 1, \"evidence\": [\"note right of CMPTASKS\\nResponsabilidad declarada: Permitir que los administradores asignen tareas, mostrar listas y detalles de tareas incluidas las propias, permitir que los anotadores marquen sus tareas asignadas como completadas y proporcionar estadísticas por tarea.\"], \"reason\": \"The task service owns assignment, task lists and details, completion tracking, and per-task statistics.\"}, {\"req_id\": \"TextAnnotationSystem-R004\", \"main_responsibility\": \"Annotation mark management, result persistence, and result delivery to downstream mining workflows\", \"covered\": 1, \"evidence\": [\"note right of CMPANNOTATIONS\\nResponsabilidad declarada: Permitir que los anotadores creen, visualicen, modifiquen y eliminen marcas. Conservar contenido, observaciones, etiquetas, ubicaciones, desplazamientos, autores y marcas temporales, y devolver o exportar los resultados para flujos de minería.\", \"CMPMINING --> CMPANNOTATIONS : recuperacion_de_resultados_anotados_y_ejemplos\"], \"reason\": \"The annotation service manages marks, retains their result data, and supplies results to the mining service.\"}, {\"req_id\": \"TextAnnotationSystem-R005-A\", \"main_responsibility\": \"Mining document intake and asynchronous conversion with retained format references\", \"covered\": 1, \"evidence\": [\"note right of CMPCONVERSION\\nResponsabilidad declarada: Aceptar documentos cargados para minería, programar y ejecutar de forma asíncrona las conversiones necesarias a representaciones compatibles y conservar las referencias PDF, HTML y TXT cuando se realice la conversión.\", \"CMPMINING --> CMPCONVERSION : solicitud_asincrona_de_conversion_y_consulta_de_referencias\"], \"reason\": \"The conversion service accepts mining uploads, schedules and runs conversions asynchronously, and retains the resulting format references.\"}, {\"req_id\": \"TextAnnotationSystem-R005-B\", \"main_responsibility\": \"Researcher selection and invocation of preset, community, or third-party models for document information extraction\", \"covered\": 1, \"evidence\": [\"note right of CMPMINING\\nResponsabilidad declarada: Permitir que los investigadores seleccionen modelos preestablecidos, modelos compartidos por la comunidad o interfaces de terceros. Coordinar la preparación del documento, invocar el flujo seleccionado y devolver párrafos localizados, entidades reconocidas y la demás información clave solicitada.\", \"CMPMINING --> CMPMODELS : seleccion_e_invocacion_de_modelo\"], \"reason\": \"The mining service coordinates model selection and returns extracted information through a dedicated model integration and execution component.\"}, {\"req_id\": \"TextAnnotationSystem-R006\", \"main_responsibility\": \"Web pages for account, mining, document upload, results, project management, and task execution workflows\", \"covered\": 1, \"evidence\": [\"note right of CMPWEB\\nResponsabilidad declarada: Presentar páginas de registro, inicio de sesión, gestión del perfil, minería, carga de documentos, visualización de resultados, creación y gestión de proyectos y ejecución de tareas.\"], \"reason\": \"The web client is explicitly assigned the pages for the required workflows.\"}, {\"req_id\": \"TextAnnotationSystem-R007-A\", \"main_responsibility\": \"Persistence of structured records and unstructured documents, with indexes and references linking records to files\", \"covered\": 1, \"evidence\": [\"note right of CMPRECORDS\\nResponsabilidad declarada: Persistir registros estructurados de usuarios, proyectos, tareas y anotaciones, junto con configuraciones, etiquetas, metadatos de documentos y referencias de conversión. Mantener los índices que relacionan los registros con sus archivos.\", \"note right of CMPFILES\\nResponsabilidad declarada: Guardar y recuperar el contenido no estructurado de los documentos y sus representaciones convertidas mediante referencias que los vinculen con los registros indexados.\"], \"reason\": \"The records repository owns structured data and file indexes, and the file store uses the corresponding references to store and retrieve document content.\"}, {\"req_id\": \"TextAnnotationSystem-R007-B\", \"main_responsibility\": \"Responsive access through asynchronous web-to-backend communication and data caching\", \"covered\": 1, \"evidence\": [\"CMPWEB --> CMPDOCUMENTS : solicitud_asincrona_de_documentos\", \"CMPWEB --> CMPMINING : solicitud_asincrona_de_carga_extraccion_y_resultados\", \"CMPRECORDS --> CMPCACHE : lectura_en_cache_e_invalidacion_por_actualizacion\"], \"reason\": \"The web client makes asynchronous service requests, and the records repository uses a query cache with update-based invalidation.\"}, {\"req_id\": \"TextAnnotationSystem-R007-C\", \"main_responsibility\": \"Service extensibility and deployment scaling with reproducible runtime environments and portable deployment configuration\", \"covered\": 1, \"evidence\": [\"note right of CMPDEPLOYMENT\\nResponsabilidad declarada: Definir dependencias, parámetros y condiciones de ejecución reproducibles para los servicios. Mantener configuraciones portables entre entornos y permitir el despliegue y escalado independiente de los servicios de minería y conversión.\", \"Resolver e invocar modelos preestablecidos, modelos compartidos por la comunidad e interfaces de terceros mediante un contrato extensible.\"], \"reason\": \"The deployment component owns reproducible, portable runtime configuration and independent service scaling. The model integration contract provides an explicit extension point.\"}, {\"req_id\": \"TextAnnotationSystem-R010\", \"main_responsibility\": \"Few-shot information extraction when annotated examples are scarce\", \"covered\": 1, \"evidence\": [\"Ejecutar la extracción con aprendizaje de pocos ejemplos cuando escaseen las anotaciones y devolver los resultados al servicio de minería.\", \"CMPMINING --> CMPANNOTATIONS : recuperacion_de_resultados_anotados_y_ejemplos\"], \"reason\": \"The model execution component explicitly supports few-shot extraction, and the mining service can retrieve annotated examples.\"}]",
      "l2_requirement_coverage_raw_response": "{\n  \"requirement_assessments\": [\n    {\n      \"req_id\": \"TextAnnotationSystem-R001-A\",\n      \"main_responsibility\": \"Account registration, authentication, session management, and access to personal information\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"note right of CMPIDENTITY\\nResponsabilidad declarada: Registrar cuentas, autenticar usuarios, iniciar y cerrar sesiones y permitir la consulta de información personal.\"\n      ],\n      \"reason\": \"The identity service is explicitly responsible for registration, authentication, login, logout, and personal information viewing.\"\n    },\n    {\n      \"req_id\": \"TextAnnotationSystem-R001-B\",\n      \"main_responsibility\": \"Access for administrators, annotators, and researchers, with workflow state preserved across authorized role and task switches\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Validar el acceso como administrador de anotación, anotador o investigador, y guardar y recuperar el estado pertinente al cambiar entre contextos autorizados de rol y tarea.\",\n        \"CMPIDENTITY --> CMPRECORDS : persistencia_de_cuentas_y_contextos\",\n        \"Enviar solicitudes asíncronas a los servicios y restaurar el estado de la interfaz al retomar un contexto autorizado.\"\n      ],\n      \"reason\": \"The identity service validates the three roles and persists context, while the web client restores interface state when a context is resumed.\"\n    },\n    {\n      \"req_id\": \"TextAnnotationSystem-R002-A\",\n      \"main_responsibility\": \"Administrator management of configurable presets, rules, and templates for paragraph and entity annotation and extraction\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"note right of CMPPRESETS\\nResponsabilidad declarada: Permitir que los administradores definan y mantengan preajustes, reglas y plantillas para anotar y extraer párrafos y entidades, y entregar la configuración aplicable a cada flujo.\"\n      ],\n      \"reason\": \"The configuration service owns administrator-defined presets, rules, and templates and supplies them to the applicable workflows.\"\n    },\n    {\n      \"req_id\": \"TextAnnotationSystem-R002-B\",\n      \"main_responsibility\": \"Administration of annotation projects and their assigned annotators\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"note right of CMPPROJECTS\\nResponsabilidad declarada: Permitir que los administradores creen, actualicen, listen y consulten proyectos de anotación, y que incorporen, retiren y consulten a los anotadores asignados a cada proyecto.\"\n      ],\n      \"reason\": \"The project service owns project management and membership management for each project.\"\n    },\n    {\n      \"req_id\": \"TextAnnotationSystem-R003-A\",\n      \"main_responsibility\": \"Project-based annotation document management, including metadata, file references, and downloads\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"note right of CMPDOCUMENTS\\nResponsabilidad declarada: Cargar, eliminar, visualizar y consultar documentos de anotación por proyecto, mantener sus metadatos y referencias de archivo y servir la descarga de los archivos referenciados.\"\n      ],\n      \"reason\": \"The annotation document service manages documents by project, retains metadata and references, and serves downloads.\"\n    },\n    {\n      \"req_id\": \"TextAnnotationSystem-R003-B\",\n      \"main_responsibility\": \"Annotation tag management and lookup by task or document\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"note right of CMPTAGS\\nResponsabilidad declarada: Crear, editar, eliminar y consultar etiquetas de anotación, y resolver las consultas de etiquetas asociadas con tareas o documentos.\"\n      ],\n      \"reason\": \"The tag service manages tag records and resolves tag associations for tasks and documents.\"\n    },\n    {\n      \"req_id\": \"TextAnnotationSystem-R003-C\",\n      \"main_responsibility\": \"Annotation task assignment, lookup, completion, and task-level statistics\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"note right of CMPTASKS\\nResponsabilidad declarada: Permitir que los administradores asignen tareas, mostrar listas y detalles de tareas incluidas las propias, permitir que los anotadores marquen sus tareas asignadas como completadas y proporcionar estadísticas por tarea.\"\n      ],\n      \"reason\": \"The task service owns assignment, task lists and details, completion tracking, and per-task statistics.\"\n    },\n    {\n      \"req_id\": \"TextAnnotationSystem-R004\",\n      \"main_responsibility\": \"Annotation mark management, result persistence, and result delivery to downstream mining workflows\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"note right of CMPANNOTATIONS\\nResponsabilidad declarada: Permitir que los anotadores creen, visualicen, modifiquen y eliminen marcas. Conservar contenido, observaciones, etiquetas, ubicaciones, desplazamientos, autores y marcas temporales, y devolver o exportar los resultados para flujos de minería.\",\n        \"CMPMINING --> CMPANNOTATIONS : recuperacion_de_resultados_anotados_y_ejemplos\"\n      ],\n      \"reason\": \"The annotation service manages marks, retains their result data, and supplies results to the mining service.\"\n    },\n    {\n      \"req_id\": \"TextAnnotationSystem-R005-A\",\n      \"main_responsibility\": \"Mining document intake and asynchronous conversion with retained format references\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"note right of CMPCONVERSION\\nResponsabilidad declarada: Aceptar documentos cargados para minería, programar y ejecutar de forma asíncrona las conversiones necesarias a representaciones compatibles y conservar las referencias PDF, HTML y TXT cuando se realice la conversión.\",\n        \"CMPMINING --> CMPCONVERSION : solicitud_asincrona_de_conversion_y_consulta_de_referencias\"\n      ],\n      \"reason\": \"The conversion service accepts mining uploads, schedules and runs conversions asynchronously, and retains the resulting format references.\"\n    },\n    {\n      \"req_id\": \"TextAnnotationSystem-R005-B\",\n      \"main_responsibility\": \"Researcher selection and invocation of preset, community, or third-party models for document information extraction\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"note right of CMPMINING\\nResponsabilidad declarada: Permitir que los investigadores seleccionen modelos preestablecidos, modelos compartidos por la comunidad o interfaces de terceros. Coordinar la preparación del documento, invocar el flujo seleccionado y devolver párrafos localizados, entidades reconocidas y la demás información clave solicitada.\",\n        \"CMPMINING --> CMPMODELS : seleccion_e_invocacion_de_modelo\"\n      ],\n      \"reason\": \"The mining service coordinates model selection and returns extracted information through a dedicated model integration and execution component.\"\n    },\n    {\n      \"req_id\": \"TextAnnotationSystem-R006\",\n      \"main_responsibility\": \"Web pages for account, mining, document upload, results, project management, and task execution workflows\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"note right of CMPWEB\\nResponsabilidad declarada: Presentar páginas de registro, inicio de sesión, gestión del perfil, minería, carga de documentos, visualización de resultados, creación y gestión de proyectos y ejecución de tareas.\"\n      ],\n      \"reason\": \"The web client is explicitly assigned the pages for the required workflows.\"\n    },\n    {\n      \"req_id\": \"TextAnnotationSystem-R007-A\",\n      \"main_responsibility\": \"Persistence of structured records and unstructured documents, with indexes and references linking records to files\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"note right of CMPRECORDS\\nResponsabilidad declarada: Persistir registros estructurados de usuarios, proyectos, tareas y anotaciones, junto con configuraciones, etiquetas, metadatos de documentos y referencias de conversión. Mantener los índices que relacionan los registros con sus archivos.\",\n        \"note right of CMPFILES\\nResponsabilidad declarada: Guardar y recuperar el contenido no estructurado de los documentos y sus representaciones convertidas mediante referencias que los vinculen con los registros indexados.\"\n      ],\n      \"reason\": \"The records repository owns structured data and file indexes, and the file store uses the corresponding references to store and retrieve document content.\"\n    },\n    {\n      \"req_id\": \"TextAnnotationSystem-R007-B\",\n      \"main_responsibility\": \"Responsive access through asynchronous web-to-backend communication and data caching\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"CMPWEB --> CMPDOCUMENTS : solicitud_asincrona_de_documentos\",\n        \"CMPWEB --> CMPMINING : solicitud_asincrona_de_carga_extraccion_y_resultados\",\n        \"CMPRECORDS --> CMPCACHE : lectura_en_cache_e_invalidacion_por_actualizacion\"\n      ],\n      \"reason\": \"The web client makes asynchronous service requests, and the records repository uses a query cache with update-based invalidation.\"\n    },\n    {\n      \"req_id\": \"TextAnnotationSystem-R007-C\",\n      \"main_responsibility\": \"Service extensibility and deployment scaling with reproducible runtime environments and portable deployment configuration\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"note right of CMPDEPLOYMENT\\nResponsabilidad declarada: Definir dependencias, parámetros y condiciones de ejecución reproducibles para los servicios. Mantener configuraciones portables entre entornos y permitir el despliegue y escalado independiente de los servicios de minería y conversión.\",\n        \"Resolver e invocar modelos preestablecidos, modelos compartidos por la comunidad e interfaces de terceros mediante un contrato extensible.\"\n      ],\n      \"reason\": \"The deployment component owns reproducible, portable runtime configuration and independent service scaling. The model integration contract provides an explicit extension point.\"\n    },\n    {\n      \"req_id\": \"TextAnnotationSystem-R010\",\n      \"main_responsibility\": \"Few-shot information extraction when annotated examples are scarce\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Ejecutar la extracción con aprendizaje de pocos ejemplos cuando escaseen las anotaciones y devolver los resultados al servicio de minería.\",\n        \"CMPMINING --> CMPANNOTATIONS : recuperacion_de_resultados_anotados_y_ejemplos\"\n      ],\n      \"reason\": \"The model execution component explicitly supports few-shot extraction, and the mining service can retrieve annotated examples.\"\n    }\n  ]\n}",
      "l2_input_signature": "7a0883f66707903e792561116918c3d18cfed31ebbcec44e122379c362df9ccd",
      "judge_metadata": {
        "transport": "codex-cli",
        "auth": "chatgpt",
        "model": "gpt-6.2-sol",
        "reasoning_effort": "medium"
      }
    }
  },
  "hashes": {
    "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/R2ABench/Dataset/E-R2A/JAVA/TextAnnotationSystem/req_final.jsonl": "2b99fd30f389f1fe3771e74b3c9f82c0fb7e819a50c230c64239bd46ff7e4408",
    "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/R2ABench/Dataset/E-R2A/JAVA/TextAnnotationSystem/AD/ad.puml": "9c8a935f5ba6948dc954034cdad8baf193541584a7ef5a61ab0e7c6be9362e83",
    "experimentos/contexto_jsonl_codex_v1/salidas/JAVA/TextAnnotationSystem/3_modelo_validado.json": "2deca25fb31bac17bda743f836e3ed1eda8de2c71d8db591316e51d5b29f3785",
    "experimentos/contexto_jsonl_codex_v1/salidas/JAVA/TextAnnotationSystem/4_codigo_final.puml": "192b7091e4030fc5e7448fede48aee5a7151093e47c4cde94fab19b9dfa6c673",
    "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/R2ABench/Dataset/E-R2A/JAVA/TextAnnotationSystem/checked_srs.md": "fca0ee66a1648ea556a9452aecb399ab81c5b0ee821cabbb6c9f9fc896592437"
  }
}
```


## Tabla comparativa

| # | Lenguaje | Proyecto | Estado operativo | \|R\| entrada | \|R_A\| | \|C\| | \|K\| | Cobertura(R_A) | Revisión estructural | Render SVG | Nodos GT | Relaciones GT | \|C\|/Nodos GT | \|K\|/Rel. GT |
|---:|---|---|---|---:|---:|---:|---:|---:|:---:|:---:|---:|---:|---:|---:|
| 1 | JAVA | TextAnnotationSystem | F3 aceptado | 15 | 15 | 15 | 35 | 100.0 % | Conforme | Satisfactorio | 21 | 10 | 0.71 | 3.50 |
| | | **Promedio** | | 15 | 15 | 15 | 35 | 100.0 % | | | 21 | 10 | 0.71 | 3.50 |

## Evaluación R2ABench

L1 jerárquico usa proporciones de 0 a 1. Las cinco dimensiones de L2 usan escala de 1 a 5. ReqCov se informa en porcentaje.

| Proyecto | L1 | Precisión | Recall | F1 | L2 | Completitud | Fidelidad al SRS | Racionalidad | Trazabilidad | Legibilidad | ReqCov % |
|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|
| JAVA/TextAnnotationSystem | passed | 0.267 | 0.200 | 0.229 | passed | 2 | 2 | 3 | 2 | 3 | 100.0 |

## Estadísticas descriptivas

| Métrica | n | Media | Mediana | Mín. | Máx. |
|---|---:|---:|---:|---:|---:|
| \|R_A\| (requisitos del modelo) | 1 | 15.0 | 15.0 | 15.0 | 15.0 |
| \|C\| (componentes generados) | 1 | 15.0 | 15.0 | 15.0 | 15.0 |
| \|K\| (conectores generados) | 1 | 35.0 | 35.0 | 35.0 | 35.0 |
| Cobertura(R_A) % | 1 | 100.0 | 100.0 | 100.0 | 100.0 |
| Nodos GT | 1 | 21.0 | 21.0 | 21.0 | 21.0 |
| Relaciones GT | 1 | 10.0 | 10.0 | 10.0 | 10.0 |
| \|C\| / Nodos GT | 1 | 0.71 | 0.71 | 0.71 | 0.71 |
| \|K\| / Relaciones GT | 1 | 3.50 | 3.50 | 3.50 | 3.50 |

## Desglose del Ground Truth (`AD/ad.puml`)

| Proyecto | `rectangle` | `component` | `database` | `package` | `node` | `interface` | **Nodos** | `-->` | `..>` | `--` | `..` | **Relaciones** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| TextAnnotationSystem | 15 | 0 | 0 | 6 | 0 | 0 | **21** | 3 | 7 | 0 | 0 | **10** |
| **Promedio** | 15.0 | 0.0 | 0.0 | 6.0 | 0.0 | 0.0 | 21.0 | 3.0 | 7.0 | 0.0 | 0.0 | 10.0 |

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
