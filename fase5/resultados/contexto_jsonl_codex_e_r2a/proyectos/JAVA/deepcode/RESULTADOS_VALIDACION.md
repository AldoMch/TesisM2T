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
| JAVA/deepcode | passed | passed | passed | passed | passed | passed | passed | passed | passed |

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

#### JAVA/deepcode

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
      "CMP_12": "CMP12",
      "CMP_13": "CMP13",
      "CMP_14": "CMP14",
      "CMP_15": "CMP15",
      "CMP_16": "CMP16",
      "CMP_17": "CMP17",
      "CMP_18": "CMP18",
      "CMP_19": "CMP19",
      "CMP_20": "CMP20",
      "CMP_21": "CMP21"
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
    "input_count": 22,
    "candidate_count": 22,
    "declared_coverage": {
      "universe": "R_A = IDs del candidato (contrato actual F3)",
      "numerator": 22,
      "denominator": 22,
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
        "/tmp/tesis_m2t_gxycc9jq/candidate.puml"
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
      "duration_seconds": 1.7677709239997057
    },
    "render": {
      "command": [
        "/usr/bin/plantuml",
        "-charset",
        "UTF-8",
        "-tsvg",
        "/tmp/tesis_m2t_gxycc9jq/candidate.puml"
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
      "duration_seconds": 4.140016335999462,
      "artifact_sha256": "4bef75fec13de102f84cfa4f33c31dc4f02caa433116dac9443e782dc3697b50",
      "artifact": "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/fase5/resultados/contexto_jsonl_codex_e_r2a/proyectos/JAVA/deepcode/evidencias_fase5/JAVA_deepcode_2026-12-01_19-43-51_231259.svg"
    }
  },
  "l1": {
    "status": "passed",
    "metric_variant": "l1-hierarchy-offline-v1",
    "metrics": {
      "l1_metric_version": "l1-hierarchy-offline-v1",
      "l1_status": "completed",
      "l1_reference_node_count": 33,
      "l1_predicted_node_count": 21,
      "l1_reference_edge_count": 7,
      "l1_predicted_edge_count": 44,
      "l1_node_coverage": 0.333333,
      "l1_gen_precision": 0.47619,
      "l1_edge_precision": 0.0,
      "l1_edge_recall": 0.0,
      "l1_edge_f1": 0.0,
      "l1_boundary_accuracy": 0.7,
      "l1_matched_group_count": 10,
      "l1_structural_similarity": 26.086957,
      "l1_structural_discrepancy": 85,
      "l1_structural_denominator": 115,
      "l1_unmatched_reference_node_count": 20,
      "l1_unmatched_predicted_node_count": 11,
      "l1_matched_node_count": 10,
      "l1_layer_disagreement_count": 3,
      "l1_unmatched_reference_edge_count": 7,
      "l1_unmatched_predicted_edge_count": 44,
      "l1_comparable_reference_edge_count": 7,
      "l1_comparable_predicted_edge_count": 44,
      "l1_covered_reference_edge_count": 0,
      "l1_supported_predicted_edge_count": 0,
      "l1_excluded_internal_reference_edge_count": 0,
      "l1_excluded_internal_predicted_edge_count": 0,
      "l1_reference_grouping_node_count": 13,
      "l1_reference_container_edge_count": 7,
      "l1_reference_undirected_edge_count": 14,
      "l1_reference_duplicate_edge_count": 0,
      "l1_reference_layout_edge_count": 0,
      "l1_predicted_grouping_node_count": 7,
      "l1_predicted_container_edge_count": 0,
      "l1_predicted_undirected_edge_count": 0,
      "l1_predicted_duplicate_edge_count": 0,
      "l1_predicted_layout_edge_count": 0,
      "l1_alignment_metric_version": "l1-correspondence-v2",
      "l1_reference_graph_node_count": 46,
      "l1_reference_unanchored_edge_count": 2,
      "l1_reference_included_container_edge_count": 7,
      "l1_predicted_graph_node_count": 28,
      "l1_predicted_unanchored_edge_count": 38,
      "l1_predicted_included_container_edge_count": 0,
      "l1_god_ratio": 0.095238
    },
    "edge_audit": {
      "precision": 0.0,
      "recall": 0.0,
      "f1": 0.0,
      "reference_edges": [
        [
          "Global::Access Layer",
          "Global::Security Sandbox"
        ],
        [
          "Global::Business Layer",
          "Global::Access Layer"
        ],
        [
          "Global::Frontend Layer",
          "Global::Presentation Layer"
        ],
        [
          "Global::Persistence Layer",
          "Global::Data Layer"
        ],
        [
          "Global::Presentation Layer",
          "Network / Proxy Layer::Nginx Reverse Proxy"
        ],
        [
          "Global::Security Sandbox",
          "Global::Persistence Layer"
        ],
        [
          "Network / Proxy Layer::Nginx Reverse Proxy",
          "Global::Business Layer"
        ]
      ],
      "predicted_edges": [
        [
          "application::Cola acotada de evaluación",
          "business::Servicio de evaluación"
        ],
        [
          "application::Interfaz de aplicación",
          "business::Análisis y explicación de código"
        ],
        [
          "application::Interfaz de aplicación",
          "business::Asistencia para revisión administrativa"
        ],
        [
          "application::Interfaz de aplicación",
          "business::Catálogo y revisión de problemas"
        ],
        [
          "application::Interfaz de aplicación",
          "business::Cuentas y permisos"
        ],
        [
          "application::Interfaz de aplicación",
          "business::Gestión de envíos"
        ],
        [
          "application::Interfaz de aplicación",
          "business::Recomendación de problemas"
        ],
        [
          "application::Interfaz de aplicación",
          "business::Servicio del foro"
        ],
        [
          "business::Análisis y explicación de código",
          "business::Catálogo y revisión de problemas"
        ],
        [
          "business::Análisis y explicación de código",
          "business::Gestión de envíos"
        ],
        [
          "business::Análisis y explicación de código",
          "data::Persistencia transaccional"
        ],
        [
          "business::Análisis y explicación de código",
          "integration::Integración con el servicio LLM"
        ],
        [
          "business::Asistencia para revisión administrativa",
          "business::Catálogo y revisión de problemas"
        ],
        [
          "business::Asistencia para revisión administrativa",
          "business::Cuentas y permisos"
        ],
        [
          "business::Asistencia para revisión administrativa",
          "integration::Integración con el servicio LLM"
        ],
        [
          "business::Catálogo y revisión de problemas",
          "business::Cuentas y permisos"
        ],
        [
          "business::Catálogo y revisión de problemas",
          "data::Almacenamiento de archivos"
        ],
        [
          "business::Catálogo y revisión de problemas",
          "data::Caché de aplicación"
        ],
        [
          "business::Catálogo y revisión de problemas",
          "data::Persistencia transaccional"
        ],
        [
          "business::Catálogo y revisión de problemas",
          "integration::Entrega de correo"
        ],
        [
          "business::Cuentas y permisos",
          "data::Persistencia transaccional"
        ],
        [
          "business::Gestión de envíos",
          "application::Cola acotada de evaluación"
        ],
        [
          "business::Gestión de envíos",
          "business::Catálogo y revisión de problemas"
        ],
        [
          "business::Gestión de envíos",
          "data::Persistencia transaccional"
        ],
        [
          "business::Recomendación de problemas",
          "business::Catálogo y revisión de problemas"
        ],
        [
          "business::Recomendación de problemas",
          "business::Gestión de envíos"
        ],
        [
          "business::Recomendación de problemas",
          "integration::Integración con el servicio LLM"
        ],
        [
          "business::Respuestas de IA en el foro",
          "business::Servicio del foro"
        ],
        [
          "business::Respuestas de IA en el foro",
          "data::Persistencia transaccional"
        ],
        [
          "business::Respuestas de IA en el foro",
          "integration::Integración con el servicio LLM"
        ],
        [
          "business::Servicio de evaluación",
          "business::Gestión de envíos"
        ],
        [
          "business::Servicio de evaluación",
          "data::Almacenamiento de archivos"
        ],
        [
          "business::Servicio de evaluación",
          "infrastructure::Entorno aislado de ejecución"
        ],
        [
          "business::Servicio del foro",
          "business::Cuentas y permisos"
        ],
        [
          "business::Servicio del foro",
          "business::Respuestas de IA en el foro"
        ],
        [
          "business::Servicio del foro",
          "data::Persistencia transaccional"
        ],
        [
          "operations::Construcción y despliegue",
          "application::Interfaz de aplicación"
        ],
        [
          "operations::Construcción y despliegue",
          "business::Servicio de evaluación"
        ],
        [
          "operations::Construcción y despliegue",
          "presentation::Cliente web"
        ],
        [
          "operations::Monitoreo y alertas",
          "application::Interfaz de aplicación"
        ],
        [
          "operations::Monitoreo y alertas",
          "data::Persistencia transaccional"
        ],
        [
          "operations::Monitoreo y alertas",
          "operations::Construcción y despliegue"
        ],
        [
          "operations::Respaldo de base de datos",
          "data::Persistencia transaccional"
        ],
        [
          "presentation::Cliente web",
          "application::Interfaz de aplicación"
        ]
      ],
      "covered_reference_edges": [],
      "supported_predicted_edges": [],
      "unmatched_reference_edges": [
        [
          "Global::Access Layer",
          "Global::Security Sandbox"
        ],
        [
          "Global::Business Layer",
          "Global::Access Layer"
        ],
        [
          "Global::Frontend Layer",
          "Global::Presentation Layer"
        ],
        [
          "Global::Persistence Layer",
          "Global::Data Layer"
        ],
        [
          "Global::Presentation Layer",
          "Network / Proxy Layer::Nginx Reverse Proxy"
        ],
        [
          "Global::Security Sandbox",
          "Global::Persistence Layer"
        ],
        [
          "Network / Proxy Layer::Nginx Reverse Proxy",
          "Global::Business Layer"
        ]
      ],
      "unmatched_predicted_edges": [
        [
          "application::Cola acotada de evaluación",
          "business::Servicio de evaluación"
        ],
        [
          "application::Interfaz de aplicación",
          "business::Análisis y explicación de código"
        ],
        [
          "application::Interfaz de aplicación",
          "business::Asistencia para revisión administrativa"
        ],
        [
          "application::Interfaz de aplicación",
          "business::Catálogo y revisión de problemas"
        ],
        [
          "application::Interfaz de aplicación",
          "business::Cuentas y permisos"
        ],
        [
          "application::Interfaz de aplicación",
          "business::Gestión de envíos"
        ],
        [
          "application::Interfaz de aplicación",
          "business::Recomendación de problemas"
        ],
        [
          "application::Interfaz de aplicación",
          "business::Servicio del foro"
        ],
        [
          "business::Análisis y explicación de código",
          "business::Catálogo y revisión de problemas"
        ],
        [
          "business::Análisis y explicación de código",
          "business::Gestión de envíos"
        ],
        [
          "business::Análisis y explicación de código",
          "data::Persistencia transaccional"
        ],
        [
          "business::Análisis y explicación de código",
          "integration::Integración con el servicio LLM"
        ],
        [
          "business::Asistencia para revisión administrativa",
          "business::Catálogo y revisión de problemas"
        ],
        [
          "business::Asistencia para revisión administrativa",
          "business::Cuentas y permisos"
        ],
        [
          "business::Asistencia para revisión administrativa",
          "integration::Integración con el servicio LLM"
        ],
        [
          "business::Catálogo y revisión de problemas",
          "business::Cuentas y permisos"
        ],
        [
          "business::Catálogo y revisión de problemas",
          "data::Almacenamiento de archivos"
        ],
        [
          "business::Catálogo y revisión de problemas",
          "data::Caché de aplicación"
        ],
        [
          "business::Catálogo y revisión de problemas",
          "data::Persistencia transaccional"
        ],
        [
          "business::Catálogo y revisión de problemas",
          "integration::Entrega de correo"
        ],
        [
          "business::Cuentas y permisos",
          "data::Persistencia transaccional"
        ],
        [
          "business::Gestión de envíos",
          "application::Cola acotada de evaluación"
        ],
        [
          "business::Gestión de envíos",
          "business::Catálogo y revisión de problemas"
        ],
        [
          "business::Gestión de envíos",
          "data::Persistencia transaccional"
        ],
        [
          "business::Recomendación de problemas",
          "business::Catálogo y revisión de problemas"
        ],
        [
          "business::Recomendación de problemas",
          "business::Gestión de envíos"
        ],
        [
          "business::Recomendación de problemas",
          "integration::Integración con el servicio LLM"
        ],
        [
          "business::Respuestas de IA en el foro",
          "business::Servicio del foro"
        ],
        [
          "business::Respuestas de IA en el foro",
          "data::Persistencia transaccional"
        ],
        [
          "business::Respuestas de IA en el foro",
          "integration::Integración con el servicio LLM"
        ],
        [
          "business::Servicio de evaluación",
          "business::Gestión de envíos"
        ],
        [
          "business::Servicio de evaluación",
          "data::Almacenamiento de archivos"
        ],
        [
          "business::Servicio de evaluación",
          "infrastructure::Entorno aislado de ejecución"
        ],
        [
          "business::Servicio del foro",
          "business::Cuentas y permisos"
        ],
        [
          "business::Servicio del foro",
          "business::Respuestas de IA en el foro"
        ],
        [
          "business::Servicio del foro",
          "data::Persistencia transaccional"
        ],
        [
          "operations::Construcción y despliegue",
          "application::Interfaz de aplicación"
        ],
        [
          "operations::Construcción y despliegue",
          "business::Servicio de evaluación"
        ],
        [
          "operations::Construcción y despliegue",
          "presentation::Cliente web"
        ],
        [
          "operations::Monitoreo y alertas",
          "application::Interfaz de aplicación"
        ],
        [
          "operations::Monitoreo y alertas",
          "data::Persistencia transaccional"
        ],
        [
          "operations::Monitoreo y alertas",
          "operations::Construcción y despliegue"
        ],
        [
          "operations::Respaldo de base de datos",
          "data::Persistencia transaccional"
        ],
        [
          "presentation::Cliente web",
          "application::Interfaz de aplicación"
        ]
      ],
      "internal_reference_edges": [],
      "internal_predicted_edges": [],
      "reference_witnesses": [],
      "predicted_witnesses": [],
      "reference_endpoint_anchors": {
        "Access Layer::Thread Pool": [
          0
        ],
        "Access Layer::WebFlux": [
          1
        ],
        "Business Layer::Interceptor": [],
        "Business Layer::JWT Authentication": [],
        "Business Layer::LomBok": [],
        "Business Layer::Mybatis Plus": [],
        "Business Layer::SMTP Service": [
          2
        ],
        "Business Layer::Sandbox Management": [
          3
        ],
        "Business Layer::Spring Boot": [],
        "Business Layer::Swagger API": [],
        "Data Layer::Database": [
          4,
          5
        ],
        "Data Layer::Database::MySQL": [
          4
        ],
        "Data Layer::Database::Redis": [
          5
        ],
        "Data Layer::Distributed Storage": [
          6
        ],
        "Data Layer::Distributed Storage::Object Storage Service OSS": [
          6
        ],
        "Data Layer::Distributed Storage::Qiniu Cloud Storage": [],
        "Frontend Layer::ESLint": [],
        "Frontend Layer::TypeScript": [],
        "Frontend Layer::Vue3": [
          7
        ],
        "Frontend Layer::Vuex": [],
        "Frontend Layer::Webpack": [],
        "Frontend Layer::antd-vue": [],
        "Frontend Layer::axios": [],
        "Frontend Layer::vue-router": [],
        "Global::Access Layer": [
          0,
          1
        ],
        "Global::Business Layer": [
          2,
          3
        ],
        "Global::Data Layer": [
          4,
          5,
          6
        ],
        "Global::Frontend Layer": [
          7
        ],
        "Global::Logging / Log Record": [],
        "Global::Network / Proxy Layer": [],
        "Global::Permission / Access Control": [
          8
        ],
        "Global::Persistence Layer": [
          4,
          5
        ],
        "Global::Presentation Layer": [
          7
        ],
        "Global::Security Sandbox": [
          9
        ],
        "Network / Proxy Layer::Nginx Reverse Proxy": [],
        "Persistence Layer::Concurrency Control": [],
        "Persistence Layer::Data Caching": [
          5
        ],
        "Persistence Layer::Optimistic Locking": [],
        "Persistence Layer::Transaction Control": [
          4
        ],
        "Presentation Layer::Ajax Interaction: GET POST PUT DELETE": [
          7
        ],
        "Presentation Layer::Routing Control": [],
        "Presentation Layer::Vue Template Rendering Engine": [],
        "Security Sandbox::Docker Singleton Mode": [
          9
        ],
        "Security Sandbox::Docker Singleton Mode::Seccomp: Restrict System Calls": [
          9
        ],
        "Security Sandbox::Docker Singleton Mode::Seccomp: Restrict System Calls::uLimit: Restrict Process Resources": [
          9
        ],
        "Security Sandbox::Docker Singleton Mode::Seccomp: Restrict System Calls::uLimit: Restrict Process Resources::Execute User Code": [
          9
        ]
      },
      "predicted_endpoint_anchors": {
        "Global::application": [
          0,
          1
        ],
        "Global::business": [
          3,
          8
        ],
        "Global::data": [
          4,
          5,
          6
        ],
        "Global::infrastructure": [
          9
        ],
        "Global::integration": [
          2
        ],
        "Global::operations": [],
        "Global::presentation": [
          7
        ],
        "application::Cola acotada de evaluación": [
          0
        ],
        "application::Interfaz de aplicación": [
          1
        ],
        "business::Análisis y explicación de código": [],
        "business::Asistencia para revisión administrativa": [],
        "business::Catálogo y revisión de problemas": [],
        "business::Cuentas y permisos": [
          8
        ],
        "business::Gestión de envíos": [],
        "business::Recomendación de problemas": [],
        "business::Respuestas de IA en el foro": [],
        "business::Servicio de evaluación": [
          3
        ],
        "business::Servicio del foro": [],
        "data::Almacenamiento de archivos": [
          6
        ],
        "data::Caché de aplicación": [
          5
        ],
        "data::Persistencia transaccional": [
          4
        ],
        "infrastructure::Entorno aislado de ejecución": [
          9
        ],
        "integration::Entrega de correo": [
          2
        ],
        "integration::Integración con el servicio LLM": [],
        "operations::Construcción y despliegue": [],
        "operations::Monitoreo y alertas": [],
        "operations::Respaldo de base de datos": [],
        "presentation::Cliente web": [
          7
        ]
      },
      "reference_unanchored_edges": [
        [
          "Global::Presentation Layer",
          "Network / Proxy Layer::Nginx Reverse Proxy"
        ],
        [
          "Network / Proxy Layer::Nginx Reverse Proxy",
          "Global::Business Layer"
        ]
      ],
      "predicted_unanchored_edges": [
        [
          "application::Interfaz de aplicación",
          "business::Análisis y explicación de código"
        ],
        [
          "application::Interfaz de aplicación",
          "business::Asistencia para revisión administrativa"
        ],
        [
          "application::Interfaz de aplicación",
          "business::Catálogo y revisión de problemas"
        ],
        [
          "application::Interfaz de aplicación",
          "business::Gestión de envíos"
        ],
        [
          "application::Interfaz de aplicación",
          "business::Recomendación de problemas"
        ],
        [
          "application::Interfaz de aplicación",
          "business::Servicio del foro"
        ],
        [
          "business::Análisis y explicación de código",
          "business::Catálogo y revisión de problemas"
        ],
        [
          "business::Análisis y explicación de código",
          "business::Gestión de envíos"
        ],
        [
          "business::Análisis y explicación de código",
          "data::Persistencia transaccional"
        ],
        [
          "business::Análisis y explicación de código",
          "integration::Integración con el servicio LLM"
        ],
        [
          "business::Asistencia para revisión administrativa",
          "business::Catálogo y revisión de problemas"
        ],
        [
          "business::Asistencia para revisión administrativa",
          "business::Cuentas y permisos"
        ],
        [
          "business::Asistencia para revisión administrativa",
          "integration::Integración con el servicio LLM"
        ],
        [
          "business::Catálogo y revisión de problemas",
          "business::Cuentas y permisos"
        ],
        [
          "business::Catálogo y revisión de problemas",
          "data::Almacenamiento de archivos"
        ],
        [
          "business::Catálogo y revisión de problemas",
          "data::Caché de aplicación"
        ],
        [
          "business::Catálogo y revisión de problemas",
          "data::Persistencia transaccional"
        ],
        [
          "business::Catálogo y revisión de problemas",
          "integration::Entrega de correo"
        ],
        [
          "business::Gestión de envíos",
          "application::Cola acotada de evaluación"
        ],
        [
          "business::Gestión de envíos",
          "business::Catálogo y revisión de problemas"
        ],
        [
          "business::Gestión de envíos",
          "data::Persistencia transaccional"
        ],
        [
          "business::Recomendación de problemas",
          "business::Catálogo y revisión de problemas"
        ],
        [
          "business::Recomendación de problemas",
          "business::Gestión de envíos"
        ],
        [
          "business::Recomendación de problemas",
          "integration::Integración con el servicio LLM"
        ],
        [
          "business::Respuestas de IA en el foro",
          "business::Servicio del foro"
        ],
        [
          "business::Respuestas de IA en el foro",
          "data::Persistencia transaccional"
        ],
        [
          "business::Respuestas de IA en el foro",
          "integration::Integración con el servicio LLM"
        ],
        [
          "business::Servicio de evaluación",
          "business::Gestión de envíos"
        ],
        [
          "business::Servicio del foro",
          "business::Cuentas y permisos"
        ],
        [
          "business::Servicio del foro",
          "business::Respuestas de IA en el foro"
        ],
        [
          "business::Servicio del foro",
          "data::Persistencia transaccional"
        ],
        [
          "operations::Construcción y despliegue",
          "application::Interfaz de aplicación"
        ],
        [
          "operations::Construcción y despliegue",
          "business::Servicio de evaluación"
        ],
        [
          "operations::Construcción y despliegue",
          "presentation::Cliente web"
        ],
        [
          "operations::Monitoreo y alertas",
          "application::Interfaz de aplicación"
        ],
        [
          "operations::Monitoreo y alertas",
          "data::Persistencia transaccional"
        ],
        [
          "operations::Monitoreo y alertas",
          "operations::Construcción y despliegue"
        ],
        [
          "operations::Respaldo de base de datos",
          "data::Persistencia transaccional"
        ]
      ]
    },
    "alignment_source": "judge",
    "alignment_file": "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/fase5/resultados/contexto_jsonl_codex_e_r2a/proyectos/JAVA/deepcode/evidencias_benchmark/l1-807479dc8c42321accde661d00f74319b737b5bd4a36e8407f2ff93c6e8bdf2c.json",
    "alignment_provenance": {
      "fingerprint": "913094659c531b339ba137a5fe61f26ddc0e2f742417b732a3e07b7b9839b5ec",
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
    "alignment_data_sha256": "21bbf780bb4d7ea1c77dc801372dafb6dd732e08fc123045d63c166febae4859"
  },
  "l2": {
    "status": "passed",
    "model": "gpt-6.2-sol",
    "source": "judge",
    "evidence_file": "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/fase5/resultados/contexto_jsonl_codex_e_r2a/proyectos/JAVA/deepcode/evidencias_benchmark/l2-0b82b3e1021c660ede80a4580825d5b51547cb0e5c1db42c226f5bca03b65d09.json",
    "metrics": {
      "l2_status": "completed",
      "l2_completeness_score": 2,
      "l2_completeness_reasoning": "Faltan la entrada HTTPS con Nginx, el CDN y DNS, los filtros de autorización previos a negocio, la topología de producción y las tecnologías de datos MySQL, Redis y MinIO. El flujo de evaluación omite la llamada HTTP y la identificación de JudgeHost y JudgeCore. El entorno aislado indica límites de recursos y restricciones de llamadas al sistema, pero omite Docker y seccomp. La integración LLM omite LangChain4j y el manejo de fallos de NFR-010. En el foro falta el flujo de revisión de reportes de FR-016. El diagrama sí representa los principales módulos funcionales, la recuperación de análisis históricos, las copias diarias externas y los umbrales de alerta.",
      "l2_faithfulness_score": 3,
      "l2_faithfulness_reasoning": "CMP06 ubica la cola en la capa de aplicación y recibe tareas directamente de CMP05, aunque FR-008 asigna la admisión y la espera a JudgeHost. CMP03 y CMP15 especifican hashes de contraseñas, mientras que NFR-008 prescribe almacenamiento cifrado y fija como criterio de aceptación la ausencia de texto plano. FR-011 exige notificar un rechazo y el SRS contempla SMTP, pero no vincula esa notificación con el correo. FR-020 sustenta el intervalo de diez minutos sin prescribir un control atómico en la base de datos. Tampoco hay evidencia para la invalidación de caché del catálogo, el almacenamiento local de borradores o el uso del componente de despliegue como fuente de métricas de infraestructura. Los módulos de negocio y el carácter acotado de la cola sí tienen respaldo.",
      "l2_architectural_rationality_score": 2,
      "l2_architectural_rationality_reasoning": "La admisión de tareas queda fuera del límite de JudgeHost y se coordina con la persistencia del envío sin mostrar qué ocurre si una operación tiene éxito y la otra falla. La autorización se distribuye entre la interfaz y los servicios de dominio sin un filtro identificable antes de la capa de negocio, como exige NFR-003. Los paquetes mezclan capas lógicas, subsistemas de ejecución y operaciones sin mostrar la topología de producción. La flecha de monitoreo hacia construcción y despliegue deja sin identificar los recursos que producen las métricas de CPU y memoria. La integración LLM compartida y el almacenamiento separado de archivos son decisiones coherentes con el SRS.",
      "l2_traceability_score": 3,
      "l2_traceability_reasoning": "Los identificadores deepcode-R no aparecen en el SRS entregado y carecen de un catálogo que permita verificar su correspondencia. CMP17 cita DR-013, que exige almacenamiento de objetos y no sustenta la caché. CMP02 cita NFR-007 para una responsabilidad sin control de puertos. CMP18 etiqueta SMTP como carente de identificador de origen pese a que C-002 lo menciona, y FR-011 solo respalda la notificación de rechazo. Las flechas carecen de trazas propias. Aun así, las fuentes declaradas permiten verificar vínculos concretos como CMP11 con FR-019 y DR-014, y CMP20 con NFR-011.",
      "l2_readability_score": 3,
      "l2_readability_reasoning": "Las notas extensas y repetitivas dificultan seguir las dependencias y distinguir las trazas pertinentes. Los nombres genéricos «Servicio de evaluación» y «Entorno aislado de ejecución» dificultan reconocer los límites entre JudgeHost y JudgeCore. La misma notación de flecha representa solicitudes de negocio, entrega de resultados, recolección de métricas y despliegue sin distinguir sus semánticas. Los paquetes y las etiquetas de las relaciones permiten seguir los flujos principales.",
      "l2_asr_coverage": 0.15625,
      "l2_unsupported_inference_rate": 0.16923,
      "l2_raw_json": "{\"scores\": {\"completeness\": {\"score\": 2, \"reasoning\": \"Faltan la entrada HTTPS con Nginx, el CDN y DNS, los filtros de autorización previos a negocio, la topología de producción y las tecnologías de datos MySQL, Redis y MinIO. El flujo de evaluación omite la llamada HTTP y la identificación de JudgeHost y JudgeCore. El entorno aislado indica límites de recursos y restricciones de llamadas al sistema, pero omite Docker y seccomp. La integración LLM omite LangChain4j y el manejo de fallos de NFR-010. En el foro falta el flujo de revisión de reportes de FR-016. El diagrama sí representa los principales módulos funcionales, la recuperación de análisis históricos, las copias diarias externas y los umbrales de alerta.\"}, \"faithfulness\": {\"score\": 3, \"reasoning\": \"CMP06 ubica la cola en la capa de aplicación y recibe tareas directamente de CMP05, aunque FR-008 asigna la admisión y la espera a JudgeHost. CMP03 y CMP15 especifican hashes de contraseñas, mientras que NFR-008 prescribe almacenamiento cifrado y fija como criterio de aceptación la ausencia de texto plano. FR-011 exige notificar un rechazo y el SRS contempla SMTP, pero no vincula esa notificación con el correo. FR-020 sustenta el intervalo de diez minutos sin prescribir un control atómico en la base de datos. Tampoco hay evidencia para la invalidación de caché del catálogo, el almacenamiento local de borradores o el uso del componente de despliegue como fuente de métricas de infraestructura. Los módulos de negocio y el carácter acotado de la cola sí tienen respaldo.\"}, \"architectural_rationality\": {\"score\": 2, \"reasoning\": \"La admisión de tareas queda fuera del límite de JudgeHost y se coordina con la persistencia del envío sin mostrar qué ocurre si una operación tiene éxito y la otra falla. La autorización se distribuye entre la interfaz y los servicios de dominio sin un filtro identificable antes de la capa de negocio, como exige NFR-003. Los paquetes mezclan capas lógicas, subsistemas de ejecución y operaciones sin mostrar la topología de producción. La flecha de monitoreo hacia construcción y despliegue deja sin identificar los recursos que producen las métricas de CPU y memoria. La integración LLM compartida y el almacenamiento separado de archivos son decisiones coherentes con el SRS.\"}, \"traceability\": {\"score\": 3, \"reasoning\": \"Los identificadores deepcode-R no aparecen en el SRS entregado y carecen de un catálogo que permita verificar su correspondencia. CMP17 cita DR-013, que exige almacenamiento de objetos y no sustenta la caché. CMP02 cita NFR-007 para una responsabilidad sin control de puertos. CMP18 etiqueta SMTP como carente de identificador de origen pese a que C-002 lo menciona, y FR-011 solo respalda la notificación de rechazo. Las flechas carecen de trazas propias. Aun así, las fuentes declaradas permiten verificar vínculos concretos como CMP11 con FR-019 y DR-014, y CMP20 con NFR-011.\"}, \"readability\": {\"score\": 3, \"reasoning\": \"Las notas extensas y repetitivas dificultan seguir las dependencias y distinguir las trazas pertinentes. Los nombres genéricos «Servicio de evaluación» y «Entorno aislado de ejecución» dificultan reconocer los límites entre JudgeHost y JudgeCore. La misma notación de flecha representa solicitudes de negocio, entrega de resultados, recolección de métricas y despliegue sin distinguir sus semánticas. Los paquetes y las etiquetas de las relaciones permiten seguir los flujos principales.\"}}, \"metrics\": {\"asr_coverage\": 0.15625, \"unsupported_inference_rate\": 0.16923}}",
      "l2_raw_response": "{\n  \"scores\": {\n    \"completeness\": {\n      \"score\": 2,\n      \"reasoning\": \"Faltan la entrada HTTPS con Nginx, el CDN y DNS, los filtros de autorización previos a negocio, la topología de producción y las tecnologías de datos MySQL, Redis y MinIO. El flujo de evaluación omite la llamada HTTP y la identificación de JudgeHost y JudgeCore. El entorno aislado indica límites de recursos y restricciones de llamadas al sistema, pero omite Docker y seccomp. La integración LLM omite LangChain4j y el manejo de fallos de NFR-010. En el foro falta el flujo de revisión de reportes de FR-016. El diagrama sí representa los principales módulos funcionales, la recuperación de análisis históricos, las copias diarias externas y los umbrales de alerta.\"\n    },\n    \"faithfulness\": {\n      \"score\": 3,\n      \"reasoning\": \"CMP06 ubica la cola en la capa de aplicación y recibe tareas directamente de CMP05, aunque FR-008 asigna la admisión y la espera a JudgeHost. CMP03 y CMP15 especifican hashes de contraseñas, mientras que NFR-008 prescribe almacenamiento cifrado y fija como criterio de aceptación la ausencia de texto plano. FR-011 exige notificar un rechazo y el SRS contempla SMTP, pero no vincula esa notificación con el correo. FR-020 sustenta el intervalo de diez minutos sin prescribir un control atómico en la base de datos. Tampoco hay evidencia para la invalidación de caché del catálogo, el almacenamiento local de borradores o el uso del componente de despliegue como fuente de métricas de infraestructura. Los módulos de negocio y el carácter acotado de la cola sí tienen respaldo.\"\n    },\n    \"architectural_rationality\": {\n      \"score\": 2,\n      \"reasoning\": \"La admisión de tareas queda fuera del límite de JudgeHost y se coordina con la persistencia del envío sin mostrar qué ocurre si una operación tiene éxito y la otra falla. La autorización se distribuye entre la interfaz y los servicios de dominio sin un filtro identificable antes de la capa de negocio, como exige NFR-003. Los paquetes mezclan capas lógicas, subsistemas de ejecución y operaciones sin mostrar la topología de producción. La flecha de monitoreo hacia construcción y despliegue deja sin identificar los recursos que producen las métricas de CPU y memoria. La integración LLM compartida y el almacenamiento separado de archivos son decisiones coherentes con el SRS.\"\n    },\n    \"traceability\": {\n      \"score\": 3,\n      \"reasoning\": \"Los identificadores deepcode-R no aparecen en el SRS entregado y carecen de un catálogo que permita verificar su correspondencia. CMP17 cita DR-013, que exige almacenamiento de objetos y no sustenta la caché. CMP02 cita NFR-007 para una responsabilidad sin control de puertos. CMP18 etiqueta SMTP como carente de identificador de origen pese a que C-002 lo menciona, y FR-011 solo respalda la notificación de rechazo. Las flechas carecen de trazas propias. Aun así, las fuentes declaradas permiten verificar vínculos concretos como CMP11 con FR-019 y DR-014, y CMP20 con NFR-011.\"\n    },\n    \"readability\": {\n      \"score\": 3,\n      \"reasoning\": \"Las notas extensas y repetitivas dificultan seguir las dependencias y distinguir las trazas pertinentes. Los nombres genéricos «Servicio de evaluación» y «Entorno aislado de ejecución» dificultan reconocer los límites entre JudgeHost y JudgeCore. La misma notación de flecha representa solicitudes de negocio, entrega de resultados, recolección de métricas y despliegue sin distinguir sus semánticas. Los paquetes y las etiquetas de las relaciones permiten seguir los flujos principales.\"\n    }\n  },\n  \"metrics\": {\n    \"asr_coverage\": 0.15625,\n    \"unsupported_inference_rate\": 0.16923\n  }\n}",
      "l2_normalized_json": "{\"scores\": {\"completeness\": {\"score\": 2, \"reasoning\": \"Faltan la entrada HTTPS con Nginx, el CDN y DNS, los filtros de autorización previos a negocio, la topología de producción y las tecnologías de datos MySQL, Redis y MinIO. El flujo de evaluación omite la llamada HTTP y la identificación de JudgeHost y JudgeCore. El entorno aislado indica límites de recursos y restricciones de llamadas al sistema, pero omite Docker y seccomp. La integración LLM omite LangChain4j y el manejo de fallos de NFR-010. En el foro falta el flujo de revisión de reportes de FR-016. El diagrama sí representa los principales módulos funcionales, la recuperación de análisis históricos, las copias diarias externas y los umbrales de alerta.\"}, \"faithfulness\": {\"score\": 3, \"reasoning\": \"CMP06 ubica la cola en la capa de aplicación y recibe tareas directamente de CMP05, aunque FR-008 asigna la admisión y la espera a JudgeHost. CMP03 y CMP15 especifican hashes de contraseñas, mientras que NFR-008 prescribe almacenamiento cifrado y fija como criterio de aceptación la ausencia de texto plano. FR-011 exige notificar un rechazo y el SRS contempla SMTP, pero no vincula esa notificación con el correo. FR-020 sustenta el intervalo de diez minutos sin prescribir un control atómico en la base de datos. Tampoco hay evidencia para la invalidación de caché del catálogo, el almacenamiento local de borradores o el uso del componente de despliegue como fuente de métricas de infraestructura. Los módulos de negocio y el carácter acotado de la cola sí tienen respaldo.\"}, \"architectural_rationality\": {\"score\": 2, \"reasoning\": \"La admisión de tareas queda fuera del límite de JudgeHost y se coordina con la persistencia del envío sin mostrar qué ocurre si una operación tiene éxito y la otra falla. La autorización se distribuye entre la interfaz y los servicios de dominio sin un filtro identificable antes de la capa de negocio, como exige NFR-003. Los paquetes mezclan capas lógicas, subsistemas de ejecución y operaciones sin mostrar la topología de producción. La flecha de monitoreo hacia construcción y despliegue deja sin identificar los recursos que producen las métricas de CPU y memoria. La integración LLM compartida y el almacenamiento separado de archivos son decisiones coherentes con el SRS.\"}, \"traceability\": {\"score\": 3, \"reasoning\": \"Los identificadores deepcode-R no aparecen en el SRS entregado y carecen de un catálogo que permita verificar su correspondencia. CMP17 cita DR-013, que exige almacenamiento de objetos y no sustenta la caché. CMP02 cita NFR-007 para una responsabilidad sin control de puertos. CMP18 etiqueta SMTP como carente de identificador de origen pese a que C-002 lo menciona, y FR-011 solo respalda la notificación de rechazo. Las flechas carecen de trazas propias. Aun así, las fuentes declaradas permiten verificar vínculos concretos como CMP11 con FR-019 y DR-014, y CMP20 con NFR-011.\"}, \"readability\": {\"score\": 3, \"reasoning\": \"Las notas extensas y repetitivas dificultan seguir las dependencias y distinguir las trazas pertinentes. Los nombres genéricos «Servicio de evaluación» y «Entorno aislado de ejecución» dificultan reconocer los límites entre JudgeHost y JudgeCore. La misma notación de flecha representa solicitudes de negocio, entrega de resultados, recolección de métricas y despliegue sin distinguir sus semánticas. Los paquetes y las etiquetas de las relaciones permiten seguir los flujos principales.\"}}, \"metrics\": {\"asr_coverage\": 0.15625, \"unsupported_inference_rate\": 0.16923}}",
      "l2_format_repaired": false,
      "l2_error": null,
      "l2_requirement_coverage": 1.0,
      "l2_requirement_coverage_percent": 100.0,
      "l2_requirement_coverage_status": "completed",
      "l2_requirement_coverage_error": null,
      "l2_requirement_coverage_version": "reqcov-main-responsibility-v1",
      "l2_requirement_count": 22,
      "l2_covered_requirement_count": 22,
      "l2_requirement_assessments_json": "[{\"req_id\": \"deepcode-R001\", \"main_responsibility\": \"Authenticated account access, registration, and profile management\", \"covered\": 1, \"evidence\": [\"Registrar visitantes, autenticar usuarios, consultar datos personales y estado de actividad, y editar perfiles.\"], \"reason\": \"The accounts component handles registration, authentication, personal and activity data retrieval, and profile edits.\"}, {\"req_id\": \"deepcode-R002\", \"main_responsibility\": \"Administrative management of user bans and permissions\", \"covered\": 1, \"evidence\": [\"Permitir a administradores bloquear y desbloquear cuentas y conceder permisos.\"], \"reason\": \"The accounts component assigns account blocking, unblocking, and permission grants to administrators.\"}, {\"req_id\": \"deepcode-R003\", \"main_responsibility\": \"Problem and solution browsing with authenticated access to solution content and submission records\", \"covered\": 1, \"evidence\": [\"Permitir consultar detalles de problemas y entradas de soluciones, con acceso autenticado al contenido de las soluciones.\", \"Registrar los resultados de evaluación y mostrar registros visibles a usuarios autenticados.\"], \"reason\": \"The catalog supports problem and solution browsing and gates solution content. Submission management provides records to authenticated users.\"}, {\"req_id\": \"deepcode-R004-A\", \"main_responsibility\": \"Problem submission and administrative review through approval, rejection, or withdrawal\", \"covered\": 1, \"evidence\": [\"Recibir problemas de usuarios registrados para revisión administrativa.\", \"Publicar los aprobados, registrar el motivo y notificar al remitente en los rechazos y finalizar la revisión al retirar el problema.\", \"CMP04 --> CMP18 : notificación de rechazo\"], \"reason\": \"The catalog owns the review workflow and delegates rejection notifications to email delivery.\"}, {\"req_id\": \"deepcode-R004-B\", \"main_responsibility\": \"Authorized problem and solution editing and conditional problem soft deletion\", \"covered\": 1, \"evidence\": [\"Autorizar ediciones de problemas y soluciones y comprobar si las actividades asociadas impiden el borrado.\", \"Si procede, aplicar el borrado lógico y ocultar las soluciones y los registros de envíos relacionados en una misma transacción.\"], \"reason\": \"The catalog checks edit authorization and deletion eligibility, then coordinates soft deletion and visibility changes for related records.\"}, {\"req_id\": \"deepcode-R005-A\", \"main_responsibility\": \"Authenticated code submission and judging with persisted results and capacity-aware queueing\", \"covered\": 1, \"evidence\": [\"Aceptar código de usuarios autenticados, validar el problema de destino con el catálogo y coordinar la admisión a la cola con la persistencia del envío.\", \"CMP05 --> CMP15 : persistencia y consulta de envíos y resultados\", \"Reservar capacidad de cola durante la admisión, mantener pendientes las tareas cuando falte capacidad de ejecución y despacharlas al evaluador cuando haya capacidad. Rechazar nuevas tareas como ocupado cuando la cola esté llena.\", \"Obtener casos de prueba, coordinar la compilación y ejecución del código en el entorno aislado, comparar las salidas obtenidas con las esperadas y devolver el resultado al servicio de envíos.\"], \"reason\": \"Submission management validates and persists submissions and results, the bounded queue controls admission and dispatch, and the judge runs test cases and compares outputs.\"}, {\"req_id\": \"deepcode-R005-B\", \"main_responsibility\": \"Isolated execution of submitted code with resource limits and system-call restrictions\", \"covered\": 1, \"evidence\": [\"CMP07 --> CMP08 : compilación y ejecución aisladas\", \"Aplicar límites de tiempo de ejecución, memoria y salida, y restringir las llamadas al sistema prohibidas.\"], \"reason\": \"The judging service delegates execution to an isolated environment that enforces the stated limits and system-call restrictions.\"}, {\"req_id\": \"deepcode-R006\", \"main_responsibility\": \"Public forum browsing, authenticated participation, draft preservation, and authorized content removal\", \"covered\": 1, \"evidence\": [\"Permitir la lectura pública y exigir autenticación para publicar, comentar, dar me gusta, responder o reportar.\", \"Aplicar el borrado lógico autorizado por autoría o administración al contenido y sus comentarios, respuestas e interacciones asociados cuando corresponda.\", \"Guardar localmente borradores de comentarios durante interrupciones de red\"], \"reason\": \"The forum service manages access, participation, and soft deletion. The web client preserves comment drafts during network interruptions.\"}, {\"req_id\": \"deepcode-R007-A\", \"main_responsibility\": \"LLM-assisted problem recommendations based on user progress, with beginner recommendations\", \"covered\": 1, \"evidence\": [\"Consultar el historial del usuario y ofrecer recomendaciones para principiantes cuando haya completado menos de cinco problemas.\", \"A partir de cinco problemas completados, solicitar al servicio LLM recomendaciones por dificultad y etiquetas a partir del historial y los puntos de conocimiento.\"], \"reason\": \"The recommendation component uses completion history to choose between beginner recommendations and personalized LLM recommendations.\"}, {\"req_id\": \"deepcode-R007-B\", \"main_responsibility\": \"LLM problem analysis and code explanation with stored results available for display and reuse\", \"covered\": 1, \"evidence\": [\"Buscar y recuperar resultados históricos de análisis de problemas y explicaciones de código.\", \"Cuando no exista un resultado, solicitarlo al LLM, almacenarlo y devolverlo al cliente para su visualización.\"], \"reason\": \"The analysis component retrieves historical results and uses the LLM to generate, store, and return new results when needed.\"}, {\"req_id\": \"deepcode-R007-C\", \"main_responsibility\": \"Administrator-requested LLM suggestions for problem review\", \"covered\": 1, \"evidence\": [\"Verificar que el solicitante sea administrador y obtener del LLM sugerencias de revisión para el problema seleccionado.\"], \"reason\": \"The review assistance component checks administrator access and requests suggestions from the LLM for the selected problem.\"}, {\"req_id\": \"deepcode-R007-D\", \"main_responsibility\": \"Contextual LLM replies to forum @AI mentions with a cooldown and AI-account publication\", \"covered\": 1, \"evidence\": [\"CMP09 --> CMP13 : evento de mención con contexto de la publicación\", \"Procesar menciones a @AI y comprobar de forma atómica que se cumpla un intervalo mínimo de diez minutos.\", \"Enviar el contexto de la publicación al LLM cuando corresponda y entregar la respuesta al foro para su publicación mediante la cuenta de IA.\"], \"reason\": \"The forum forwards mention events to the AI reply component, which checks the cooldown, sends context to the LLM, and returns replies for publication through the AI account.\"}, {\"req_id\": \"deepcode-R009-A\", \"main_responsibility\": \"Persistence of business records and files, plus caching of temporary or frequently accessed data\", \"covered\": 1, \"evidence\": [\"Persistir registros de cuentas, problemas, envíos, evaluaciones, foro y resultados históricos.\", \"Persistir imágenes, casos de prueba y otros archivos de negocio, y recuperarlos a partir de sus referencias.\", \"Almacenar datos temporales o de acceso frecuente y permitir que los servicios invaliden las entradas afectadas por cambios.\"], \"reason\": \"The data layer assigns record persistence, file storage, and caching to dedicated components.\"}, {\"req_id\": \"deepcode-R009-B\", \"main_responsibility\": \"Non-plaintext storage of passwords and other sensitive data\", \"covered\": 1, \"evidence\": [\"Almacenar contraseñas como hashes y proteger otra información sensible en reposo mediante cifrado.\"], \"reason\": \"The persistence component specifies password hashing and encryption at rest for other sensitive information.\"}, {\"req_id\": \"deepcode-R009-C\", \"main_responsibility\": \"Consistency of related records through transactions and rollback on database failure\", \"covered\": 1, \"evidence\": [\"Mantener consistentes los registros relacionados y revertir las transacciones ante fallos de base de datos.\", \"CMP04 --> CMP15 : revisión y modificación transaccional del catálogo\"], \"reason\": \"The persistence component owns rollback on database failures, and the catalog uses it for transactional modifications.\"}, {\"req_id\": \"deepcode-R010-A\", \"main_responsibility\": \"Infrastructure, application, and database monitoring with threshold-based alerts\", \"covered\": 1, \"evidence\": [\"CMP19 --> CMP02 : recolección de métricas de errores de interfaz\", \"CMP19 --> CMP15 : recolección de métricas de latencia de consultas\", \"CMP19 --> CMP21 : recolección de métricas de CPU y memoria\", \"Emitir alertas cuando el uso de CPU o memoria supere el 80 %, la tasa de errores de interfaz supere el 1 % o la latencia de consultas supere los 15 segundos.\"], \"reason\": \"The monitoring component has explicit metric sources across all three areas and owns threshold-based alerting.\"}, {\"req_id\": \"deepcode-R010-B\", \"main_responsibility\": \"Daily database backups with offsite copies\", \"covered\": 1, \"evidence\": [\"CMP20 --> CMP15 : respaldo diario de base de datos\", \"Realizar un respaldo diario de la base de datos y guardar copias en una ubicación externa.\"], \"reason\": \"The backup component is connected to database persistence and is assigned daily backups and external copy storage.\"}, {\"req_id\": \"deepcode-R011\", \"main_responsibility\": \"Automated builds, containerized deployment, automatic scaling, and rapid rollback\", \"covered\": 1, \"evidence\": [\"Automatizar la construcción y el despliegue en contenedores, ajustar automáticamente la capacidad y permitir la reversión rápida a una versión desplegable anterior.\", \"CMP21 --> CMP02 : despliegue, escalado y reversión del backend\", \"CMP21 --> CMP07 : despliegue, escalado y reversión del evaluador\"], \"reason\": \"The build and deployment component owns automation and is linked to the backend and judge for deployment, scaling, and rollback.\"}, {\"req_id\": \"deepcode-R012\", \"main_responsibility\": \"Protection against untrusted input and unnecessary external network access\", \"covered\": 1, \"evidence\": [\"Recibir y validar entradas no confiables antes de delegar operaciones.\", \"Renderizar contenido no confiable como datos para prevenir XSS.\", \"Configurar la exposición de red para publicar solo los puertos necesarios.\"], \"reason\": \"The application interface validates untrusted input, the client renders untrusted content as data, and deployment limits port exposure.\"}, {\"req_id\": \"deepcode-R013\", \"main_responsibility\": \"Web client compatibility with the specified HTML5 browsers\", \"covered\": 1, \"evidence\": [\"Proporcionar las vistas y acciones de cuenta, problemas, envíos, foro y asistencia LLM en Microsoft Edge, Chrome, Opera, Safari y Firefox compatibles con HTML5.\"], \"reason\": \"The web client explicitly owns delivery of application views and actions across all five named HTML5 browsers.\"}, {\"req_id\": \"deepcode-R016\", \"main_responsibility\": \"Persistence of follower, followed user, and follow date\", \"covered\": 1, \"evidence\": [\"Registrar las relaciones de seguimiento con usuario seguidor, usuario seguido y fecha.\"], \"reason\": \"The persistence component explicitly records follow relationships with all three required fields.\"}, {\"req_id\": \"deepcode-R021\", \"main_responsibility\": \"Backend email delivery through SMTP\", \"covered\": 1, \"evidence\": [\"Enviar correos desde el backend mediante un servicio SMTP, incluidas las notificaciones de rechazo de problemas.\"], \"reason\": \"The email delivery component explicitly uses SMTP to send messages from the backend.\"}]",
      "l2_requirement_coverage_raw_response": "{\n  \"requirement_assessments\": [\n    {\n      \"req_id\": \"deepcode-R001\",\n      \"main_responsibility\": \"Authenticated account access, registration, and profile management\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Registrar visitantes, autenticar usuarios, consultar datos personales y estado de actividad, y editar perfiles.\"\n      ],\n      \"reason\": \"The accounts component handles registration, authentication, personal and activity data retrieval, and profile edits.\"\n    },\n    {\n      \"req_id\": \"deepcode-R002\",\n      \"main_responsibility\": \"Administrative management of user bans and permissions\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Permitir a administradores bloquear y desbloquear cuentas y conceder permisos.\"\n      ],\n      \"reason\": \"The accounts component assigns account blocking, unblocking, and permission grants to administrators.\"\n    },\n    {\n      \"req_id\": \"deepcode-R003\",\n      \"main_responsibility\": \"Problem and solution browsing with authenticated access to solution content and submission records\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Permitir consultar detalles de problemas y entradas de soluciones, con acceso autenticado al contenido de las soluciones.\",\n        \"Registrar los resultados de evaluación y mostrar registros visibles a usuarios autenticados.\"\n      ],\n      \"reason\": \"The catalog supports problem and solution browsing and gates solution content. Submission management provides records to authenticated users.\"\n    },\n    {\n      \"req_id\": \"deepcode-R004-A\",\n      \"main_responsibility\": \"Problem submission and administrative review through approval, rejection, or withdrawal\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Recibir problemas de usuarios registrados para revisión administrativa.\",\n        \"Publicar los aprobados, registrar el motivo y notificar al remitente en los rechazos y finalizar la revisión al retirar el problema.\",\n        \"CMP04 --> CMP18 : notificación de rechazo\"\n      ],\n      \"reason\": \"The catalog owns the review workflow and delegates rejection notifications to email delivery.\"\n    },\n    {\n      \"req_id\": \"deepcode-R004-B\",\n      \"main_responsibility\": \"Authorized problem and solution editing and conditional problem soft deletion\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Autorizar ediciones de problemas y soluciones y comprobar si las actividades asociadas impiden el borrado.\",\n        \"Si procede, aplicar el borrado lógico y ocultar las soluciones y los registros de envíos relacionados en una misma transacción.\"\n      ],\n      \"reason\": \"The catalog checks edit authorization and deletion eligibility, then coordinates soft deletion and visibility changes for related records.\"\n    },\n    {\n      \"req_id\": \"deepcode-R005-A\",\n      \"main_responsibility\": \"Authenticated code submission and judging with persisted results and capacity-aware queueing\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Aceptar código de usuarios autenticados, validar el problema de destino con el catálogo y coordinar la admisión a la cola con la persistencia del envío.\",\n        \"CMP05 --> CMP15 : persistencia y consulta de envíos y resultados\",\n        \"Reservar capacidad de cola durante la admisión, mantener pendientes las tareas cuando falte capacidad de ejecución y despacharlas al evaluador cuando haya capacidad. Rechazar nuevas tareas como ocupado cuando la cola esté llena.\",\n        \"Obtener casos de prueba, coordinar la compilación y ejecución del código en el entorno aislado, comparar las salidas obtenidas con las esperadas y devolver el resultado al servicio de envíos.\"\n      ],\n      \"reason\": \"Submission management validates and persists submissions and results, the bounded queue controls admission and dispatch, and the judge runs test cases and compares outputs.\"\n    },\n    {\n      \"req_id\": \"deepcode-R005-B\",\n      \"main_responsibility\": \"Isolated execution of submitted code with resource limits and system-call restrictions\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"CMP07 --> CMP08 : compilación y ejecución aisladas\",\n        \"Aplicar límites de tiempo de ejecución, memoria y salida, y restringir las llamadas al sistema prohibidas.\"\n      ],\n      \"reason\": \"The judging service delegates execution to an isolated environment that enforces the stated limits and system-call restrictions.\"\n    },\n    {\n      \"req_id\": \"deepcode-R006\",\n      \"main_responsibility\": \"Public forum browsing, authenticated participation, draft preservation, and authorized content removal\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Permitir la lectura pública y exigir autenticación para publicar, comentar, dar me gusta, responder o reportar.\",\n        \"Aplicar el borrado lógico autorizado por autoría o administración al contenido y sus comentarios, respuestas e interacciones asociados cuando corresponda.\",\n        \"Guardar localmente borradores de comentarios durante interrupciones de red\"\n      ],\n      \"reason\": \"The forum service manages access, participation, and soft deletion. The web client preserves comment drafts during network interruptions.\"\n    },\n    {\n      \"req_id\": \"deepcode-R007-A\",\n      \"main_responsibility\": \"LLM-assisted problem recommendations based on user progress, with beginner recommendations\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Consultar el historial del usuario y ofrecer recomendaciones para principiantes cuando haya completado menos de cinco problemas.\",\n        \"A partir de cinco problemas completados, solicitar al servicio LLM recomendaciones por dificultad y etiquetas a partir del historial y los puntos de conocimiento.\"\n      ],\n      \"reason\": \"The recommendation component uses completion history to choose between beginner recommendations and personalized LLM recommendations.\"\n    },\n    {\n      \"req_id\": \"deepcode-R007-B\",\n      \"main_responsibility\": \"LLM problem analysis and code explanation with stored results available for display and reuse\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Buscar y recuperar resultados históricos de análisis de problemas y explicaciones de código.\",\n        \"Cuando no exista un resultado, solicitarlo al LLM, almacenarlo y devolverlo al cliente para su visualización.\"\n      ],\n      \"reason\": \"The analysis component retrieves historical results and uses the LLM to generate, store, and return new results when needed.\"\n    },\n    {\n      \"req_id\": \"deepcode-R007-C\",\n      \"main_responsibility\": \"Administrator-requested LLM suggestions for problem review\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Verificar que el solicitante sea administrador y obtener del LLM sugerencias de revisión para el problema seleccionado.\"\n      ],\n      \"reason\": \"The review assistance component checks administrator access and requests suggestions from the LLM for the selected problem.\"\n    },\n    {\n      \"req_id\": \"deepcode-R007-D\",\n      \"main_responsibility\": \"Contextual LLM replies to forum @AI mentions with a cooldown and AI-account publication\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"CMP09 --> CMP13 : evento de mención con contexto de la publicación\",\n        \"Procesar menciones a @AI y comprobar de forma atómica que se cumpla un intervalo mínimo de diez minutos.\",\n        \"Enviar el contexto de la publicación al LLM cuando corresponda y entregar la respuesta al foro para su publicación mediante la cuenta de IA.\"\n      ],\n      \"reason\": \"The forum forwards mention events to the AI reply component, which checks the cooldown, sends context to the LLM, and returns replies for publication through the AI account.\"\n    },\n    {\n      \"req_id\": \"deepcode-R009-A\",\n      \"main_responsibility\": \"Persistence of business records and files, plus caching of temporary or frequently accessed data\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Persistir registros de cuentas, problemas, envíos, evaluaciones, foro y resultados históricos.\",\n        \"Persistir imágenes, casos de prueba y otros archivos de negocio, y recuperarlos a partir de sus referencias.\",\n        \"Almacenar datos temporales o de acceso frecuente y permitir que los servicios invaliden las entradas afectadas por cambios.\"\n      ],\n      \"reason\": \"The data layer assigns record persistence, file storage, and caching to dedicated components.\"\n    },\n    {\n      \"req_id\": \"deepcode-R009-B\",\n      \"main_responsibility\": \"Non-plaintext storage of passwords and other sensitive data\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Almacenar contraseñas como hashes y proteger otra información sensible en reposo mediante cifrado.\"\n      ],\n      \"reason\": \"The persistence component specifies password hashing and encryption at rest for other sensitive information.\"\n    },\n    {\n      \"req_id\": \"deepcode-R009-C\",\n      \"main_responsibility\": \"Consistency of related records through transactions and rollback on database failure\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Mantener consistentes los registros relacionados y revertir las transacciones ante fallos de base de datos.\",\n        \"CMP04 --> CMP15 : revisión y modificación transaccional del catálogo\"\n      ],\n      \"reason\": \"The persistence component owns rollback on database failures, and the catalog uses it for transactional modifications.\"\n    },\n    {\n      \"req_id\": \"deepcode-R010-A\",\n      \"main_responsibility\": \"Infrastructure, application, and database monitoring with threshold-based alerts\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"CMP19 --> CMP02 : recolección de métricas de errores de interfaz\",\n        \"CMP19 --> CMP15 : recolección de métricas de latencia de consultas\",\n        \"CMP19 --> CMP21 : recolección de métricas de CPU y memoria\",\n        \"Emitir alertas cuando el uso de CPU o memoria supere el 80 %, la tasa de errores de interfaz supere el 1 % o la latencia de consultas supere los 15 segundos.\"\n      ],\n      \"reason\": \"The monitoring component has explicit metric sources across all three areas and owns threshold-based alerting.\"\n    },\n    {\n      \"req_id\": \"deepcode-R010-B\",\n      \"main_responsibility\": \"Daily database backups with offsite copies\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"CMP20 --> CMP15 : respaldo diario de base de datos\",\n        \"Realizar un respaldo diario de la base de datos y guardar copias en una ubicación externa.\"\n      ],\n      \"reason\": \"The backup component is connected to database persistence and is assigned daily backups and external copy storage.\"\n    },\n    {\n      \"req_id\": \"deepcode-R011\",\n      \"main_responsibility\": \"Automated builds, containerized deployment, automatic scaling, and rapid rollback\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Automatizar la construcción y el despliegue en contenedores, ajustar automáticamente la capacidad y permitir la reversión rápida a una versión desplegable anterior.\",\n        \"CMP21 --> CMP02 : despliegue, escalado y reversión del backend\",\n        \"CMP21 --> CMP07 : despliegue, escalado y reversión del evaluador\"\n      ],\n      \"reason\": \"The build and deployment component owns automation and is linked to the backend and judge for deployment, scaling, and rollback.\"\n    },\n    {\n      \"req_id\": \"deepcode-R012\",\n      \"main_responsibility\": \"Protection against untrusted input and unnecessary external network access\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Recibir y validar entradas no confiables antes de delegar operaciones.\",\n        \"Renderizar contenido no confiable como datos para prevenir XSS.\",\n        \"Configurar la exposición de red para publicar solo los puertos necesarios.\"\n      ],\n      \"reason\": \"The application interface validates untrusted input, the client renders untrusted content as data, and deployment limits port exposure.\"\n    },\n    {\n      \"req_id\": \"deepcode-R013\",\n      \"main_responsibility\": \"Web client compatibility with the specified HTML5 browsers\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Proporcionar las vistas y acciones de cuenta, problemas, envíos, foro y asistencia LLM en Microsoft Edge, Chrome, Opera, Safari y Firefox compatibles con HTML5.\"\n      ],\n      \"reason\": \"The web client explicitly owns delivery of application views and actions across all five named HTML5 browsers.\"\n    },\n    {\n      \"req_id\": \"deepcode-R016\",\n      \"main_responsibility\": \"Persistence of follower, followed user, and follow date\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Registrar las relaciones de seguimiento con usuario seguidor, usuario seguido y fecha.\"\n      ],\n      \"reason\": \"The persistence component explicitly records follow relationships with all three required fields.\"\n    },\n    {\n      \"req_id\": \"deepcode-R021\",\n      \"main_responsibility\": \"Backend email delivery through SMTP\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Enviar correos desde el backend mediante un servicio SMTP, incluidas las notificaciones de rechazo de problemas.\"\n      ],\n      \"reason\": \"The email delivery component explicitly uses SMTP to send messages from the backend.\"\n    }\n  ]\n}",
      "l2_input_signature": "e1f3aa3fec3961fb088483d2524e2b99f8bde7a635a3e3af9ca55dfe76effe4a",
      "judge_metadata": {
        "transport": "codex-cli",
        "auth": "chatgpt",
        "model": "gpt-6.2-sol",
        "reasoning_effort": "medium"
      }
    }
  },
  "hashes": {
    "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/R2ABench/Dataset/E-R2A/JAVA/deepcode/req_final.jsonl": "5723257eb0c4f0c47ad3a801483be1a3f0924831c2ee89b250fd618d69bb981b",
    "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/R2ABench/Dataset/E-R2A/JAVA/deepcode/AD/ad.puml": "7eef80a61060cb9988c12a7ecc53186be6b459af9aa85452a0a0cd67e7e97db2",
    "experimentos/contexto_jsonl_codex_v1/salidas/JAVA/deepcode/3_modelo_validado.json": "c84a4a644f72e74b2d761934a20d7d76369ae84c2ee368b2ac4ac739caedebfc",
    "experimentos/contexto_jsonl_codex_v1/salidas/JAVA/deepcode/4_codigo_final.puml": "91dc0b236d030f87682245ae9dca25efcd3ec0cbd62389f318c21e0f7c741eb1",
    "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/R2ABench/Dataset/E-R2A/JAVA/deepcode/checked_srs.md": "8789484ac3a6af64c36aa7c7f7a0dbd90e41b5409031679ae9d027b1676d0870"
  }
}
```


## Tabla comparativa

| # | Lenguaje | Proyecto | Estado operativo | \|R\| entrada | \|R_A\| | \|C\| | \|K\| | Cobertura(R_A) | Revisión estructural | Render SVG | Nodos GT | Relaciones GT | \|C\|/Nodos GT | \|K\|/Rel. GT |
|---:|---|---|---|---:|---:|---:|---:|---:|:---:|:---:|---:|---:|---:|---:|
| 1 | JAVA | deepcode | F3 aceptado | 22 | 22 | 21 | 44 | 100.0 % | Conforme | Satisfactorio | 46 | 21 | 0.46 | 2.10 |
| | | **Promedio** | | 22 | 22 | 21 | 44 | 100.0 % | | | 46 | 21 | 0.46 | 2.10 |

## Evaluación R2ABench

L1 jerárquico usa proporciones de 0 a 1. Las cinco dimensiones de L2 usan escala de 1 a 5. ReqCov se informa en porcentaje.

| Proyecto | L1 | Precisión | Recall | F1 | L2 | Completitud | Fidelidad al SRS | Racionalidad | Trazabilidad | Legibilidad | ReqCov % |
|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|
| JAVA/deepcode | passed | 0.000 | 0.000 | 0.000 | passed | 2 | 3 | 2 | 3 | 3 | 100.0 |

## Estadísticas descriptivas

| Métrica | n | Media | Mediana | Mín. | Máx. |
|---|---:|---:|---:|---:|---:|
| \|R_A\| (requisitos del modelo) | 1 | 22.0 | 22.0 | 22.0 | 22.0 |
| \|C\| (componentes generados) | 1 | 21.0 | 21.0 | 21.0 | 21.0 |
| \|K\| (conectores generados) | 1 | 44.0 | 44.0 | 44.0 | 44.0 |
| Cobertura(R_A) % | 1 | 100.0 | 100.0 | 100.0 | 100.0 |
| Nodos GT | 1 | 46.0 | 46.0 | 46.0 | 46.0 |
| Relaciones GT | 1 | 21.0 | 21.0 | 21.0 | 21.0 |
| \|C\| / Nodos GT | 1 | 0.46 | 0.46 | 0.46 | 0.46 |
| \|K\| / Relaciones GT | 1 | 2.10 | 2.10 | 2.10 | 2.10 |

## Desglose del Ground Truth (`AD/ad.puml`)

| Proyecto | `rectangle` | `component` | `database` | `package` | `node` | `interface` | **Nodos** | `-->` | `..>` | `--` | `..` | **Relaciones** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| deepcode | 31 | 0 | 2 | 13 | 0 | 0 | **46** | 7 | 0 | 0 | 14 | **21** |
| **Promedio** | 31.0 | 0.0 | 2.0 | 13.0 | 0.0 | 0.0 | 46.0 | 7.0 | 0.0 | 0.0 | 14.0 | 21.0 |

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
