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
| JAVA/POCD | passed | passed | passed | passed | passed | passed | passed | passed | passed |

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

#### JAVA/POCD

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
      "CMP_20": "CMP20"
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
    "input_count": 14,
    "candidate_count": 14,
    "declared_coverage": {
      "universe": "R_A = IDs del candidato (contrato actual F3)",
      "numerator": 14,
      "denominator": 14,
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
        "/tmp/tesis_m2t_1w7wn4p5/candidate.puml"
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
      "duration_seconds": 1.2486010060001718
    },
    "render": {
      "command": [
        "/usr/bin/plantuml",
        "-charset",
        "UTF-8",
        "-tsvg",
        "/tmp/tesis_m2t_1w7wn4p5/candidate.puml"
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
      "duration_seconds": 3.7256695329997456,
      "artifact_sha256": "9695410819d0e9df209ddcd4c0bdd3e82298a6b6cf4833617862165c318cf57e",
      "artifact": "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/fase5/resultados/contexto_jsonl_codex_e_r2a/proyectos/JAVA/POCD/evidencias_fase5/JAVA_POCD_2026-12-01_19-43-55_858949.svg"
    }
  },
  "l1": {
    "status": "passed",
    "metric_variant": "l1-hierarchy-offline-v1",
    "metrics": {
      "l1_metric_version": "l1-hierarchy-offline-v1",
      "l1_status": "completed",
      "l1_reference_node_count": 27,
      "l1_predicted_node_count": 20,
      "l1_reference_edge_count": 4,
      "l1_predicted_edge_count": 32,
      "l1_node_coverage": 0.666667,
      "l1_gen_precision": 0.6,
      "l1_edge_precision": 0.0625,
      "l1_edge_recall": 0.5,
      "l1_edge_f1": 0.111111,
      "l1_boundary_accuracy": 0.555556,
      "l1_matched_group_count": 9,
      "l1_structural_similarity": 39.130435,
      "l1_structural_discrepancy": 56,
      "l1_structural_denominator": 92,
      "l1_unmatched_reference_node_count": 9,
      "l1_unmatched_predicted_node_count": 11,
      "l1_matched_node_count": 9,
      "l1_layer_disagreement_count": 4,
      "l1_unmatched_reference_edge_count": 2,
      "l1_unmatched_predicted_edge_count": 30,
      "l1_comparable_reference_edge_count": 4,
      "l1_comparable_predicted_edge_count": 32,
      "l1_covered_reference_edge_count": 2,
      "l1_supported_predicted_edge_count": 2,
      "l1_excluded_internal_reference_edge_count": 0,
      "l1_excluded_internal_predicted_edge_count": 0,
      "l1_reference_grouping_node_count": 6,
      "l1_reference_container_edge_count": 4,
      "l1_reference_undirected_edge_count": 0,
      "l1_reference_duplicate_edge_count": 0,
      "l1_reference_layout_edge_count": 0,
      "l1_predicted_grouping_node_count": 6,
      "l1_predicted_container_edge_count": 0,
      "l1_predicted_undirected_edge_count": 0,
      "l1_predicted_duplicate_edge_count": 0,
      "l1_predicted_layout_edge_count": 0,
      "l1_alignment_metric_version": "l1-correspondence-v2",
      "l1_reference_graph_node_count": 33,
      "l1_reference_unanchored_edge_count": 2,
      "l1_reference_included_container_edge_count": 4,
      "l1_predicted_graph_node_count": 26,
      "l1_predicted_unanchored_edge_count": 25,
      "l1_predicted_included_container_edge_count": 0,
      "l1_god_ratio": 0.05
    },
    "edge_audit": {
      "precision": 0.0625,
      "recall": 0.5,
      "f1": 0.1111111111111111,
      "reference_edges": [
        [
          "Backend::Base Algorithm Layer",
          "Backend::Unified Abstraction Layer"
        ],
        [
          "Backend::Business Logic Layer",
          "Backend::Base Algorithm Layer"
        ],
        [
          "Backend::Unified Abstraction Layer",
          "Backend::Data Access Layer"
        ],
        [
          "Global::Frontend (User Interface Layer)",
          "Backend::Business Logic Layer"
        ]
      ],
      "predicted_edges": [
        [
          "application::Coordinador de detección asíncrona",
          "business::Motor de detección de inconsistencias"
        ],
        [
          "application::Coordinador de detección asíncrona",
          "business::Servicio de análisis de entradas"
        ],
        [
          "application::Coordinador de detección asíncrona",
          "business::Servicio de correspondencias"
        ],
        [
          "application::Coordinador de detección asíncrona",
          "business::Servicio de historial e informes"
        ],
        [
          "application::Coordinador de detección asíncrona",
          "security::Registro de auditoría"
        ],
        [
          "business::Motor de detección de inconsistencias",
          "business::Servicio de configuración de detección"
        ],
        [
          "business::Motor de detección de inconsistencias",
          "data::Repositorio de modelos y correspondencias"
        ],
        [
          "business::Servicio de análisis de entradas",
          "business::Servicio de archivos"
        ],
        [
          "business::Servicio de análisis de entradas",
          "data::Repositorio de modelos y correspondencias"
        ],
        [
          "business::Servicio de análisis de entradas",
          "integration::Acceso a esquemas MySQL"
        ],
        [
          "business::Servicio de archivos",
          "business::Servicio de historial e informes"
        ],
        [
          "business::Servicio de archivos",
          "data::Repositorio de archivos"
        ],
        [
          "business::Servicio de configuración de detección",
          "data::Repositorio de configuraciones"
        ],
        [
          "business::Servicio de correspondencias",
          "data::Repositorio de modelos y correspondencias"
        ],
        [
          "business::Servicio de ejecución de reparaciones",
          "business::Servicio de archivos"
        ],
        [
          "business::Servicio de ejecución de reparaciones",
          "business::Servicio de historial e informes"
        ],
        [
          "business::Servicio de ejecución de reparaciones",
          "business::Servicio de sugerencias de reparación"
        ],
        [
          "business::Servicio de ejecución de reparaciones",
          "integration::Acceso a esquemas MySQL"
        ],
        [
          "business::Servicio de ejecución de reparaciones",
          "security::Registro de auditoría"
        ],
        [
          "business::Servicio de historial e informes",
          "data::Repositorio de historial y reparaciones"
        ],
        [
          "business::Servicio de identidad y autorización",
          "data::Repositorio de cuentas"
        ],
        [
          "business::Servicio de sugerencias de reparación",
          "business::Servicio de historial e informes"
        ],
        [
          "integration::API de aplicación e integración",
          "application::Coordinador de detección asíncrona"
        ],
        [
          "integration::API de aplicación e integración",
          "business::Catálogo de ayuda y ejemplos"
        ],
        [
          "integration::API de aplicación e integración",
          "business::Servicio de archivos"
        ],
        [
          "integration::API de aplicación e integración",
          "business::Servicio de configuración de detección"
        ],
        [
          "integration::API de aplicación e integración",
          "business::Servicio de ejecución de reparaciones"
        ],
        [
          "integration::API de aplicación e integración",
          "business::Servicio de historial e informes"
        ],
        [
          "integration::API de aplicación e integración",
          "business::Servicio de identidad y autorización"
        ],
        [
          "integration::API de aplicación e integración",
          "business::Servicio de sugerencias de reparación"
        ],
        [
          "integration::API de aplicación e integración",
          "security::Registro de auditoría"
        ],
        [
          "presentation::Interfaz de usuario",
          "integration::API de aplicación e integración"
        ]
      ],
      "covered_reference_edges": [
        [
          "Backend::Unified Abstraction Layer",
          "Backend::Data Access Layer"
        ],
        [
          "Global::Frontend (User Interface Layer)",
          "Backend::Business Logic Layer"
        ]
      ],
      "supported_predicted_edges": [
        [
          "business::Servicio de análisis de entradas",
          "integration::Acceso a esquemas MySQL"
        ],
        [
          "presentation::Interfaz de usuario",
          "integration::API de aplicación e integración"
        ]
      ],
      "unmatched_reference_edges": [
        [
          "Backend::Base Algorithm Layer",
          "Backend::Unified Abstraction Layer"
        ],
        [
          "Backend::Business Logic Layer",
          "Backend::Base Algorithm Layer"
        ]
      ],
      "unmatched_predicted_edges": [
        [
          "application::Coordinador de detección asíncrona",
          "business::Motor de detección de inconsistencias"
        ],
        [
          "application::Coordinador de detección asíncrona",
          "business::Servicio de análisis de entradas"
        ],
        [
          "application::Coordinador de detección asíncrona",
          "business::Servicio de correspondencias"
        ],
        [
          "application::Coordinador de detección asíncrona",
          "business::Servicio de historial e informes"
        ],
        [
          "application::Coordinador de detección asíncrona",
          "security::Registro de auditoría"
        ],
        [
          "business::Motor de detección de inconsistencias",
          "business::Servicio de configuración de detección"
        ],
        [
          "business::Motor de detección de inconsistencias",
          "data::Repositorio de modelos y correspondencias"
        ],
        [
          "business::Servicio de análisis de entradas",
          "business::Servicio de archivos"
        ],
        [
          "business::Servicio de análisis de entradas",
          "data::Repositorio de modelos y correspondencias"
        ],
        [
          "business::Servicio de archivos",
          "business::Servicio de historial e informes"
        ],
        [
          "business::Servicio de archivos",
          "data::Repositorio de archivos"
        ],
        [
          "business::Servicio de configuración de detección",
          "data::Repositorio de configuraciones"
        ],
        [
          "business::Servicio de correspondencias",
          "data::Repositorio de modelos y correspondencias"
        ],
        [
          "business::Servicio de ejecución de reparaciones",
          "business::Servicio de archivos"
        ],
        [
          "business::Servicio de ejecución de reparaciones",
          "business::Servicio de historial e informes"
        ],
        [
          "business::Servicio de ejecución de reparaciones",
          "business::Servicio de sugerencias de reparación"
        ],
        [
          "business::Servicio de ejecución de reparaciones",
          "integration::Acceso a esquemas MySQL"
        ],
        [
          "business::Servicio de ejecución de reparaciones",
          "security::Registro de auditoría"
        ],
        [
          "business::Servicio de historial e informes",
          "data::Repositorio de historial y reparaciones"
        ],
        [
          "business::Servicio de identidad y autorización",
          "data::Repositorio de cuentas"
        ],
        [
          "business::Servicio de sugerencias de reparación",
          "business::Servicio de historial e informes"
        ],
        [
          "integration::API de aplicación e integración",
          "application::Coordinador de detección asíncrona"
        ],
        [
          "integration::API de aplicación e integración",
          "business::Catálogo de ayuda y ejemplos"
        ],
        [
          "integration::API de aplicación e integración",
          "business::Servicio de archivos"
        ],
        [
          "integration::API de aplicación e integración",
          "business::Servicio de configuración de detección"
        ],
        [
          "integration::API de aplicación e integración",
          "business::Servicio de ejecución de reparaciones"
        ],
        [
          "integration::API de aplicación e integración",
          "business::Servicio de historial e informes"
        ],
        [
          "integration::API de aplicación e integración",
          "business::Servicio de identidad y autorización"
        ],
        [
          "integration::API de aplicación e integración",
          "business::Servicio de sugerencias de reparación"
        ],
        [
          "integration::API de aplicación e integración",
          "security::Registro de auditoría"
        ]
      ],
      "internal_reference_edges": [],
      "internal_predicted_edges": [],
      "reference_witnesses": [
        {
          "edge_index": 2,
          "counterpart_index": 9,
          "source_group": 2,
          "target_group": 5
        },
        {
          "edge_index": 3,
          "counterpart_index": 31,
          "source_group": 6,
          "target_group": 4
        }
      ],
      "predicted_witnesses": [
        {
          "edge_index": 9,
          "counterpart_index": 2,
          "source_group": 2,
          "target_group": 5
        },
        {
          "edge_index": 31,
          "counterpart_index": 3,
          "source_group": 6,
          "target_group": 4
        }
      ],
      "reference_endpoint_anchors": {
        "Backend::Base Algorithm Layer": [],
        "Backend::Base Algorithm Layer::Bipartite Matching": [],
        "Backend::Base Algorithm Layer::Strict Matching": [],
        "Backend::Base Algorithm Layer::String Similarity": [],
        "Backend::Base Algorithm Layer::Type Similarity": [],
        "Backend::Base Algorithm Layer::Weighted Graph Construction": [],
        "Backend::Business Logic Layer": [
          0,
          1,
          2,
          3,
          4
        ],
        "Backend::Business Logic Layer::Build Topology": [],
        "Backend::Business Logic Layer::Class Attr vs DB Field Inconsistency Detection": [
          0
        ],
        "Backend::Business Logic Layer::Class Diagram Modification": [
          1
        ],
        "Backend::Business Logic Layer::Class vs DB Table Inconsistency Detection": [
          0
        ],
        "Backend::Business Logic Layer::DB & Class Diagram Format Conversion": [
          2
        ],
        "Backend::Business Logic Layer::DB & Class Diagram Matching": [
          3
        ],
        "Backend::Business Logic Layer::Generate Modification Command": [],
        "Backend::Business Logic Layer::Relationship Inconsistency Detection": [
          0
        ],
        "Backend::Business Logic Layer::User Input Acquisition": [
          4
        ],
        "Backend::Data Access Layer": [
          2,
          5
        ],
        "Backend::Data Access Layer::Class Diagram Parser": [
          2
        ],
        "Backend::Data Access Layer::Database Connection": [
          5
        ],
        "Backend::Data Access Layer::Database Parser": [
          2
        ],
        "Backend::Unified Abstraction Layer": [
          2
        ],
        "Backend::Unified Abstraction Layer::Comparable Entity Construction": [],
        "Backend::Unified Abstraction Layer::Data Type Mapping": [],
        "Backend::Unified Abstraction Layer::Database Relationship Identification": [
          2
        ],
        "Frontend (User Interface Layer)::Detection Settings": [
          6
        ],
        "Frontend (User Interface Layer)::Display Modification Results": [
          6
        ],
        "Frontend (User Interface Layer)::File Management": [
          6
        ],
        "Frontend (User Interface Layer)::Generate Modification Suggestions": [
          7
        ],
        "Frontend (User Interface Layer)::New User Tutorial": [
          8
        ],
        "Frontend (User Interface Layer)::User Login": [
          6
        ],
        "Frontend (User Interface Layer)::User Registration": [
          6
        ],
        "Global::Backend": [
          0,
          1,
          2,
          3,
          4,
          5
        ],
        "Global::Frontend (User Interface Layer)": [
          6,
          7,
          8
        ]
      },
      "predicted_endpoint_anchors": {
        "Global::application": [],
        "Global::business": [
          0,
          1,
          2,
          3,
          7,
          8
        ],
        "Global::data": [],
        "Global::integration": [
          4,
          5
        ],
        "Global::presentation": [
          6
        ],
        "Global::security": [],
        "application::Coordinador de detección asíncrona": [],
        "business::Catálogo de ayuda y ejemplos": [
          8
        ],
        "business::Motor de detección de inconsistencias": [
          0
        ],
        "business::Servicio de análisis de entradas": [
          2
        ],
        "business::Servicio de archivos": [],
        "business::Servicio de configuración de detección": [],
        "business::Servicio de correspondencias": [
          3
        ],
        "business::Servicio de ejecución de reparaciones": [
          1
        ],
        "business::Servicio de historial e informes": [],
        "business::Servicio de identidad y autorización": [],
        "business::Servicio de sugerencias de reparación": [
          7
        ],
        "data::Repositorio de archivos": [],
        "data::Repositorio de configuraciones": [],
        "data::Repositorio de cuentas": [],
        "data::Repositorio de historial y reparaciones": [],
        "data::Repositorio de modelos y correspondencias": [],
        "integration::API de aplicación e integración": [
          4
        ],
        "integration::Acceso a esquemas MySQL": [
          5
        ],
        "presentation::Interfaz de usuario": [
          6
        ],
        "security::Registro de auditoría": []
      },
      "reference_unanchored_edges": [
        [
          "Backend::Base Algorithm Layer",
          "Backend::Unified Abstraction Layer"
        ],
        [
          "Backend::Business Logic Layer",
          "Backend::Base Algorithm Layer"
        ]
      ],
      "predicted_unanchored_edges": [
        [
          "application::Coordinador de detección asíncrona",
          "business::Motor de detección de inconsistencias"
        ],
        [
          "application::Coordinador de detección asíncrona",
          "business::Servicio de análisis de entradas"
        ],
        [
          "application::Coordinador de detección asíncrona",
          "business::Servicio de correspondencias"
        ],
        [
          "application::Coordinador de detección asíncrona",
          "business::Servicio de historial e informes"
        ],
        [
          "application::Coordinador de detección asíncrona",
          "security::Registro de auditoría"
        ],
        [
          "business::Motor de detección de inconsistencias",
          "business::Servicio de configuración de detección"
        ],
        [
          "business::Motor de detección de inconsistencias",
          "data::Repositorio de modelos y correspondencias"
        ],
        [
          "business::Servicio de análisis de entradas",
          "business::Servicio de archivos"
        ],
        [
          "business::Servicio de análisis de entradas",
          "data::Repositorio de modelos y correspondencias"
        ],
        [
          "business::Servicio de archivos",
          "business::Servicio de historial e informes"
        ],
        [
          "business::Servicio de archivos",
          "data::Repositorio de archivos"
        ],
        [
          "business::Servicio de configuración de detección",
          "data::Repositorio de configuraciones"
        ],
        [
          "business::Servicio de correspondencias",
          "data::Repositorio de modelos y correspondencias"
        ],
        [
          "business::Servicio de ejecución de reparaciones",
          "business::Servicio de archivos"
        ],
        [
          "business::Servicio de ejecución de reparaciones",
          "business::Servicio de historial e informes"
        ],
        [
          "business::Servicio de ejecución de reparaciones",
          "security::Registro de auditoría"
        ],
        [
          "business::Servicio de historial e informes",
          "data::Repositorio de historial y reparaciones"
        ],
        [
          "business::Servicio de identidad y autorización",
          "data::Repositorio de cuentas"
        ],
        [
          "business::Servicio de sugerencias de reparación",
          "business::Servicio de historial e informes"
        ],
        [
          "integration::API de aplicación e integración",
          "application::Coordinador de detección asíncrona"
        ],
        [
          "integration::API de aplicación e integración",
          "business::Servicio de archivos"
        ],
        [
          "integration::API de aplicación e integración",
          "business::Servicio de configuración de detección"
        ],
        [
          "integration::API de aplicación e integración",
          "business::Servicio de historial e informes"
        ],
        [
          "integration::API de aplicación e integración",
          "business::Servicio de identidad y autorización"
        ],
        [
          "integration::API de aplicación e integración",
          "security::Registro de auditoría"
        ]
      ]
    },
    "alignment_source": "judge",
    "alignment_file": "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/fase5/resultados/contexto_jsonl_codex_e_r2a/proyectos/JAVA/POCD/evidencias_benchmark/l1-170aaa09b7ac8afab3b6b4b1934f35e9d36c584ed554ee98324b9e35bd6fd01b.json",
    "alignment_provenance": {
      "fingerprint": "3e402b42f475f5882190caa5533cc7d928c9fa7e8ed46a336dd13ba960a1d8a0",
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
    "alignment_data_sha256": "d5d28fb1d3d93ff665f8acefbc3c6fdf563edced63eea6fc0ec75da26c565af8"
  },
  "l2": {
    "status": "passed",
    "model": "gpt-6.2-sol",
    "source": "judge",
    "evidence_file": "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/fase5/resultados/contexto_jsonl_codex_e_r2a/proyectos/JAVA/POCD/evidencias_benchmark/l2-ddad482841682ef57b6591f7deaeb806db07815b1df131e92abf96039144eabb.json",
    "metrics": {
      "l2_status": "completed",
      "l2_completeness_score": 3,
      "l2_completeness_reasoning": "CMP07 y CMP18 omiten JDBC y la conversión explícita a JSON mediante Jackson (C-005 a C-007). CMP12 mide el tiempo de detección, pero el diagrama carece de mecanismos para cumplir el objetivo de 30 minutos y los límites de CPU del 30 % y memoria de 2 GB (NFR-001 a NFR-003). Tampoco muestra la detección para usuarios sin sesión, el cliente externo de la API ni la instancia MySQL externa. Sí representa el flujo principal desde el análisis y las correspondencias hasta la detección y la reparación, además de la gestión de archivos, la configuración, el historial y la ayuda.",
      "l2_faithfulness_score": 4,
      "l2_faithfulness_reasoning": "CMP13 fija el uso de índices para entidades, atributos y relaciones. NFR-001 respalda la necesidad de optimizar, pero el SRS no aporta evidencia para esa técnica concreta. CMP05 registra cambios de archivos en el historial funcional, aunque FR-004 y FR-005 exigen actualizar los registros y la lista, y DR-011 no identifica esos cambios como parte del historial de detección y reparación. CMP17 presenta la solicitud explícita como alternativa genérica a la selección de ítems. FR-027 respalda la activación de la reparación de base de datos mediante una acción explícita, mientras que FR-025 y AD-004 requieren selección de ítems para la reparación del diagrama. La descomposición principal sí conserva las responsabilidades especificadas.",
      "l2_architectural_rationality_score": 3,
      "l2_architectural_rationality_reasoning": "La agrupación en seis paquetes no hace explícita su correspondencia con las tres capas de C-001 ni delimita qué pertenece al frontend y al backend según C-002. CMP02 y CMP03 declaran responsabilidades de autorización, pero el flujo no distingue el acceso anónimo a detección y ayuda del acceso por roles a archivos, configuración e historial. CMP18 agrupa lectura de esquemas y escritura de reparaciones sin mostrar el límite con la base externa ni la autorización de las escrituras. CMP12 separa razonablemente el trabajo en segundo plano para NFR-004, pero medir la duración e introducir índices en CMP13 deja sin resolver cómo se cumplirán NFR-001 a NFR-003.",
      "l2_traceability_score": 3,
      "l2_traceability_reasoning": "Los identificadores POCD-R001 a POCD-R013 y sus variantes no están definidos en el SRS proporcionado. Las notas incluyen fuentes válidas, como FR-016 y DR-008 para CMP09, pero varias trazas agrupan requisitos sin sustentar la responsabilidad enlazada. Por ejemplo, NFR-013 se cita en CMP02 sin una decisión de extensibilidad de datos, y NFR-009 se cita en CMP12 y CMP17 aunque ambos solo registran operaciones. CMP18 carece de una traza a C-005 y ninguna relación tiene una referencia explícita al requisito que la justifica.",
      "l2_readability_score": 3,
      "l2_readability_reasoning": "Las veinte notas laterales repiten bloques de referencias y dificultan seguir la cadena CMP12 → CMP07/CMP09/CMP13 → CMP14 entre las demás dependencias. La flecha de CMP02 a CMP17 combina el envío de la solicitud y la recepción del resultado bajo una sola dirección. Los paquetes ayudan a localizar servicios y repositorios, pero los nombres genéricos application, business e integration dificultan reconocer las fronteras prescritas por C-001 y C-002.",
      "l2_asr_coverage": 0.57,
      "l2_unsupported_inference_rate": 0.06,
      "l2_raw_json": "{\"scores\": {\"completeness\": {\"score\": 3, \"reasoning\": \"CMP07 y CMP18 omiten JDBC y la conversión explícita a JSON mediante Jackson (C-005 a C-007). CMP12 mide el tiempo de detección, pero el diagrama carece de mecanismos para cumplir el objetivo de 30 minutos y los límites de CPU del 30 % y memoria de 2 GB (NFR-001 a NFR-003). Tampoco muestra la detección para usuarios sin sesión, el cliente externo de la API ni la instancia MySQL externa. Sí representa el flujo principal desde el análisis y las correspondencias hasta la detección y la reparación, además de la gestión de archivos, la configuración, el historial y la ayuda.\"}, \"faithfulness\": {\"score\": 4, \"reasoning\": \"CMP13 fija el uso de índices para entidades, atributos y relaciones. NFR-001 respalda la necesidad de optimizar, pero el SRS no aporta evidencia para esa técnica concreta. CMP05 registra cambios de archivos en el historial funcional, aunque FR-004 y FR-005 exigen actualizar los registros y la lista, y DR-011 no identifica esos cambios como parte del historial de detección y reparación. CMP17 presenta la solicitud explícita como alternativa genérica a la selección de ítems. FR-027 respalda la activación de la reparación de base de datos mediante una acción explícita, mientras que FR-025 y AD-004 requieren selección de ítems para la reparación del diagrama. La descomposición principal sí conserva las responsabilidades especificadas.\"}, \"architectural_rationality\": {\"score\": 3, \"reasoning\": \"La agrupación en seis paquetes no hace explícita su correspondencia con las tres capas de C-001 ni delimita qué pertenece al frontend y al backend según C-002. CMP02 y CMP03 declaran responsabilidades de autorización, pero el flujo no distingue el acceso anónimo a detección y ayuda del acceso por roles a archivos, configuración e historial. CMP18 agrupa lectura de esquemas y escritura de reparaciones sin mostrar el límite con la base externa ni la autorización de las escrituras. CMP12 separa razonablemente el trabajo en segundo plano para NFR-004, pero medir la duración e introducir índices en CMP13 deja sin resolver cómo se cumplirán NFR-001 a NFR-003.\"}, \"traceability\": {\"score\": 3, \"reasoning\": \"Los identificadores POCD-R001 a POCD-R013 y sus variantes no están definidos en el SRS proporcionado. Las notas incluyen fuentes válidas, como FR-016 y DR-008 para CMP09, pero varias trazas agrupan requisitos sin sustentar la responsabilidad enlazada. Por ejemplo, NFR-013 se cita en CMP02 sin una decisión de extensibilidad de datos, y NFR-009 se cita en CMP12 y CMP17 aunque ambos solo registran operaciones. CMP18 carece de una traza a C-005 y ninguna relación tiene una referencia explícita al requisito que la justifica.\"}, \"readability\": {\"score\": 3, \"reasoning\": \"Las veinte notas laterales repiten bloques de referencias y dificultan seguir la cadena CMP12 → CMP07/CMP09/CMP13 → CMP14 entre las demás dependencias. La flecha de CMP02 a CMP17 combina el envío de la solicitud y la recepción del resultado bajo una sola dirección. Los paquetes ayudan a localizar servicios y repositorios, pero los nombres genéricos application, business e integration dificultan reconocer las fronteras prescritas por C-001 y C-002.\"}}, \"metrics\": {\"asr_coverage\": 0.57, \"unsupported_inference_rate\": 0.06}}",
      "l2_raw_response": "{\n  \"scores\": {\n    \"completeness\": {\n      \"score\": 3,\n      \"reasoning\": \"CMP07 y CMP18 omiten JDBC y la conversión explícita a JSON mediante Jackson (C-005 a C-007). CMP12 mide el tiempo de detección, pero el diagrama carece de mecanismos para cumplir el objetivo de 30 minutos y los límites de CPU del 30 % y memoria de 2 GB (NFR-001 a NFR-003). Tampoco muestra la detección para usuarios sin sesión, el cliente externo de la API ni la instancia MySQL externa. Sí representa el flujo principal desde el análisis y las correspondencias hasta la detección y la reparación, además de la gestión de archivos, la configuración, el historial y la ayuda.\"\n    },\n    \"faithfulness\": {\n      \"score\": 4,\n      \"reasoning\": \"CMP13 fija el uso de índices para entidades, atributos y relaciones. NFR-001 respalda la necesidad de optimizar, pero el SRS no aporta evidencia para esa técnica concreta. CMP05 registra cambios de archivos en el historial funcional, aunque FR-004 y FR-005 exigen actualizar los registros y la lista, y DR-011 no identifica esos cambios como parte del historial de detección y reparación. CMP17 presenta la solicitud explícita como alternativa genérica a la selección de ítems. FR-027 respalda la activación de la reparación de base de datos mediante una acción explícita, mientras que FR-025 y AD-004 requieren selección de ítems para la reparación del diagrama. La descomposición principal sí conserva las responsabilidades especificadas.\"\n    },\n    \"architectural_rationality\": {\n      \"score\": 3,\n      \"reasoning\": \"La agrupación en seis paquetes no hace explícita su correspondencia con las tres capas de C-001 ni delimita qué pertenece al frontend y al backend según C-002. CMP02 y CMP03 declaran responsabilidades de autorización, pero el flujo no distingue el acceso anónimo a detección y ayuda del acceso por roles a archivos, configuración e historial. CMP18 agrupa lectura de esquemas y escritura de reparaciones sin mostrar el límite con la base externa ni la autorización de las escrituras. CMP12 separa razonablemente el trabajo en segundo plano para NFR-004, pero medir la duración e introducir índices en CMP13 deja sin resolver cómo se cumplirán NFR-001 a NFR-003.\"\n    },\n    \"traceability\": {\n      \"score\": 3,\n      \"reasoning\": \"Los identificadores POCD-R001 a POCD-R013 y sus variantes no están definidos en el SRS proporcionado. Las notas incluyen fuentes válidas, como FR-016 y DR-008 para CMP09, pero varias trazas agrupan requisitos sin sustentar la responsabilidad enlazada. Por ejemplo, NFR-013 se cita en CMP02 sin una decisión de extensibilidad de datos, y NFR-009 se cita en CMP12 y CMP17 aunque ambos solo registran operaciones. CMP18 carece de una traza a C-005 y ninguna relación tiene una referencia explícita al requisito que la justifica.\"\n    },\n    \"readability\": {\n      \"score\": 3,\n      \"reasoning\": \"Las veinte notas laterales repiten bloques de referencias y dificultan seguir la cadena CMP12 → CMP07/CMP09/CMP13 → CMP14 entre las demás dependencias. La flecha de CMP02 a CMP17 combina el envío de la solicitud y la recepción del resultado bajo una sola dirección. Los paquetes ayudan a localizar servicios y repositorios, pero los nombres genéricos application, business e integration dificultan reconocer las fronteras prescritas por C-001 y C-002.\"\n    }\n  },\n  \"metrics\": {\n    \"asr_coverage\": 0.57,\n    \"unsupported_inference_rate\": 0.06\n  }\n}",
      "l2_normalized_json": "{\"scores\": {\"completeness\": {\"score\": 3, \"reasoning\": \"CMP07 y CMP18 omiten JDBC y la conversión explícita a JSON mediante Jackson (C-005 a C-007). CMP12 mide el tiempo de detección, pero el diagrama carece de mecanismos para cumplir el objetivo de 30 minutos y los límites de CPU del 30 % y memoria de 2 GB (NFR-001 a NFR-003). Tampoco muestra la detección para usuarios sin sesión, el cliente externo de la API ni la instancia MySQL externa. Sí representa el flujo principal desde el análisis y las correspondencias hasta la detección y la reparación, además de la gestión de archivos, la configuración, el historial y la ayuda.\"}, \"faithfulness\": {\"score\": 4, \"reasoning\": \"CMP13 fija el uso de índices para entidades, atributos y relaciones. NFR-001 respalda la necesidad de optimizar, pero el SRS no aporta evidencia para esa técnica concreta. CMP05 registra cambios de archivos en el historial funcional, aunque FR-004 y FR-005 exigen actualizar los registros y la lista, y DR-011 no identifica esos cambios como parte del historial de detección y reparación. CMP17 presenta la solicitud explícita como alternativa genérica a la selección de ítems. FR-027 respalda la activación de la reparación de base de datos mediante una acción explícita, mientras que FR-025 y AD-004 requieren selección de ítems para la reparación del diagrama. La descomposición principal sí conserva las responsabilidades especificadas.\"}, \"architectural_rationality\": {\"score\": 3, \"reasoning\": \"La agrupación en seis paquetes no hace explícita su correspondencia con las tres capas de C-001 ni delimita qué pertenece al frontend y al backend según C-002. CMP02 y CMP03 declaran responsabilidades de autorización, pero el flujo no distingue el acceso anónimo a detección y ayuda del acceso por roles a archivos, configuración e historial. CMP18 agrupa lectura de esquemas y escritura de reparaciones sin mostrar el límite con la base externa ni la autorización de las escrituras. CMP12 separa razonablemente el trabajo en segundo plano para NFR-004, pero medir la duración e introducir índices en CMP13 deja sin resolver cómo se cumplirán NFR-001 a NFR-003.\"}, \"traceability\": {\"score\": 3, \"reasoning\": \"Los identificadores POCD-R001 a POCD-R013 y sus variantes no están definidos en el SRS proporcionado. Las notas incluyen fuentes válidas, como FR-016 y DR-008 para CMP09, pero varias trazas agrupan requisitos sin sustentar la responsabilidad enlazada. Por ejemplo, NFR-013 se cita en CMP02 sin una decisión de extensibilidad de datos, y NFR-009 se cita en CMP12 y CMP17 aunque ambos solo registran operaciones. CMP18 carece de una traza a C-005 y ninguna relación tiene una referencia explícita al requisito que la justifica.\"}, \"readability\": {\"score\": 3, \"reasoning\": \"Las veinte notas laterales repiten bloques de referencias y dificultan seguir la cadena CMP12 → CMP07/CMP09/CMP13 → CMP14 entre las demás dependencias. La flecha de CMP02 a CMP17 combina el envío de la solicitud y la recepción del resultado bajo una sola dirección. Los paquetes ayudan a localizar servicios y repositorios, pero los nombres genéricos application, business e integration dificultan reconocer las fronteras prescritas por C-001 y C-002.\"}}, \"metrics\": {\"asr_coverage\": 0.57, \"unsupported_inference_rate\": 0.06}}",
      "l2_format_repaired": false,
      "l2_error": null,
      "l2_requirement_coverage": 1.0,
      "l2_requirement_coverage_percent": 100.0,
      "l2_requirement_coverage_status": "completed",
      "l2_requirement_coverage_error": null,
      "l2_requirement_coverage_version": "reqcov-main-responsibility-v1",
      "l2_requirement_count": 14,
      "l2_covered_requirement_count": 14,
      "l2_requirement_assessments_json": "[{\"req_id\": \"POCD-R001\", \"main_responsibility\": \"Account registration, login, account persistence, and role-based access control.\", \"covered\": 1, \"evidence\": [\"Registrar cuentas, autenticar el inicio de sesión y resolver decisiones de acceso a recursos protegidos según los roles de la cuenta.\", \"CMP03 --> CMP04 : persistencia_de_cuentas\"], \"reason\": \"The identity service handles registration, authentication, and role-based access decisions and delegates account persistence to a repository.\"}, {\"req_id\": \"POCD-R002\", \"main_responsibility\": \"Manage stored class-diagram and database files and refresh the file list after changes.\", \"covered\": 1, \"evidence\": [\"Gestionar la carga, edición de metadatos, eliminación y descarga de archivos de diagramas de clases y bases de datos. Devolver el listado actualizado tras cada cambio y registrar las modificaciones en el historial.\", \"CMP05 --> CMP06 : persistencia_y_consulta_de_archivos\"], \"reason\": \"The file service handles file operations and list refresh, with a linked repository for storage and retrieval.\"}, {\"req_id\": \"POCD-R003\", \"main_responsibility\": \"Parse StarUML MDJ and MySQL inputs and store normalized models for downstream analysis.\", \"covered\": 1, \"evidence\": [\"Interpretar diagramas StarUML MDJ y diseños o scripts MySQL, y analizar esquemas MySQL a partir de datos de conexión.\", \"Extraer entidades, atributos, claves, disparadores y relaciones según corresponda, normalizar los resultados y almacenarlos para el análisis posterior.\", \"CMP07 --> CMP08 : persistencia_de_modelos_normalizados\"], \"reason\": \"The input analysis service handles parsing, extraction, and normalization across the specified inputs and stores the resulting models in the repository.\"}, {\"req_id\": \"POCD-R004\", \"main_responsibility\": \"Establish and retain entity, attribute, and relationship matches between class-diagram and database models for detection.\", \"covered\": 1, \"evidence\": [\"Establecer y conservar correspondencias de entidades, atributos y relaciones entre los modelos de diagramas de clases y de bases de datos para su uso en la detección.\", \"CMP09 --> CMP08 : lectura_de_modelos_y_persistencia_de_correspondencias\", \"CMP13 --> CMP08 : lectura_de_modelos_y_correspondencias\"], \"reason\": \"The matching service establishes the correspondences and stores them in the repository from which the detection engine reads.\"}, {\"req_id\": \"POCD-R005\", \"main_responsibility\": \"Detect and report structural and relationship inconsistencies between class diagrams and databases.\", \"covered\": 1, \"evidence\": [\"component \\\"Motor de detección de inconsistencias\\\" as CMP13\", \"Emitir hallazgos sobre nombres de campos, tipos de datos, correspondencias de atributo a columna y de clase a tabla, multiplicidades y tipos de relación, y relaciones faltantes o sobrantes.\"], \"reason\": \"The detection engine compares the models and emits findings across the specified inconsistency categories.\"}, {\"req_id\": \"POCD-R006\", \"main_responsibility\": \"Select, customize, and persist detection rules and class or table exclusions.\", \"covered\": 1, \"evidence\": [\"Gestionar la selección y personalización de reglas de detección y de exclusiones para clases y tablas, y suministrar la configuración guardada que se aplicará en cada ejecución.\", \"CMP10 --> CMP11 : persistencia_y_consulta_de_configuraciones\"], \"reason\": \"The configuration service manages rules and exclusions and uses a dedicated repository to save and retrieve them.\"}, {\"req_id\": \"POCD-R007\", \"main_responsibility\": \"Retain detection and modification history, provide record details, and enable detection report export.\", \"covered\": 1, \"evidence\": [\"Conservar los registros de detección y modificación, suministrar sus detalles para consulta y generar informes de detección exportables.\", \"CMP02 --> CMP14 : consulta_de_historial_y_exportacion_de_informes\", \"CMP14 --> CMP15 : persistencia_y_consulta_del_historial\"], \"reason\": \"The history and reporting service provides record details and report export through the API and persists history through its repository.\"}, {\"req_id\": \"POCD-R008-A\", \"main_responsibility\": \"Generate and display repair suggestions for class diagrams and databases using detection findings and selected targets.\", \"covered\": 1, \"evidence\": [\"Generar sugerencias para diagramas de clases y bases de datos a partir de los hallazgos de detección y de los objetivos elegidos por el usuario. Entregar las sugerencias para su visualización y selección.\", \"CMP02 --> CMP16 : seleccion_de_objetivos_y_consulta_de_sugerencias\"], \"reason\": \"The repair suggestion service uses findings and selected targets for both artifact types and returns suggestions for display.\"}, {\"req_id\": \"POCD-R008-B\", \"main_responsibility\": \"Execute requested repairs in dependency order, retain operations and results, and report execution exceptions.\", \"covered\": 1, \"evidence\": [\"Ejecutar reparaciones de diagramas de clases y bases de datos tras la selección del usuario o una solicitud explícita.\", \"Ordenar las operaciones según sus dependencias antes de aplicarlas, conservar las operaciones y sus resultados, y comunicar las excepciones de ejecución.\", \"CMP17 --> CMP14 : registro_de_operaciones_y_resultados_de_reparacion\"], \"reason\": \"The repair execution service handles user-triggered repairs, orders dependent operations, records outcomes through the history service, and communicates exceptions.\"}, {\"req_id\": \"POCD-R009\", \"main_responsibility\": \"Provide browsable and searchable help and detection examples with downloadable sample files.\", \"covered\": 1, \"evidence\": [\"Servir manuales y ejemplos de detección para navegación y búsqueda, y entregar archivos de ejemplo de diagramas de clases y bases de datos para descarga.\"], \"reason\": \"The help and examples catalog serves searchable manuals and detection examples and provides downloads for both sample file types.\"}, {\"req_id\": \"POCD-R010\", \"main_responsibility\": \"Support independent module development and deployment and accommodate new data types and structures.\", \"covered\": 1, \"evidence\": [\"enrutar solicitudes a módulos desarrollables y desplegables de forma independiente\", \"component \\\"Repositorio de modelos y correspondencias\\\" as CMP08\", \"Admitir la evolución del modelo de datos para incorporar nuevos tipos y estructuras.\"], \"reason\": \"The API routes requests to independently developable and deployable modules, and the model repository is assigned responsibility for accommodating new data types and structures.\"}, {\"req_id\": \"POCD-R011\", \"main_responsibility\": \"Expose open API contracts for third-party integration and extension.\", \"covered\": 1, \"evidence\": [\"component \\\"API de aplicación e integración\\\" as CMP02\", \"Exponer contratos abiertos para la integración y extensión por terceros\"], \"reason\": \"The integration API explicitly exposes open contracts for third-party integration and extension.\"}, {\"req_id\": \"POCD-R012\", \"main_responsibility\": \"Protect sensitive data in transit and retain operation logs for audits, retrospective review, and monitoring.\", \"covered\": 1, \"evidence\": [\"Proteger el tránsito de datos sensibles en los intercambios que gestiona y registrar las operaciones de entrada.\", \"Aplicar las operaciones de reparación que correspondan cuando el objetivo sea una base de datos conectada y proteger los datos sensibles durante el tránsito.\", \"CMP02 --> CMP20 : registro_de_operaciones_de_entrada\", \"Registrar y conservar los eventos de operación y sus resultados para auditorías de seguridad, revisión retrospectiva y monitoreo.\"], \"reason\": \"The view assigns transit protection to the API and MySQL access components and routes operation events to a dedicated audit log.\"}, {\"req_id\": \"POCD-R013\", \"main_responsibility\": \"Run detection asynchronously and support timely analysis of databases with thousands of entities.\", \"covered\": 1, \"evidence\": [\"Aceptar solicitudes de detección y devolver una referencia consultable sin esperar su finalización.\", \"CMP12 --> CMP13 : ejecucion_de_deteccion_en_segundo_plano\", \"Usar índices de entidades, atributos y relaciones para reducir las búsquedas repetidas.\"], \"reason\": \"The coordinator returns a status reference while detection runs in the background, and the engine uses indexes to reduce repeated lookups on large models.\"}]",
      "l2_requirement_coverage_raw_response": "{\n  \"requirement_assessments\": [\n    {\n      \"req_id\": \"POCD-R001\",\n      \"main_responsibility\": \"Account registration, login, account persistence, and role-based access control.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Registrar cuentas, autenticar el inicio de sesión y resolver decisiones de acceso a recursos protegidos según los roles de la cuenta.\",\n        \"CMP03 --> CMP04 : persistencia_de_cuentas\"\n      ],\n      \"reason\": \"The identity service handles registration, authentication, and role-based access decisions and delegates account persistence to a repository.\"\n    },\n    {\n      \"req_id\": \"POCD-R002\",\n      \"main_responsibility\": \"Manage stored class-diagram and database files and refresh the file list after changes.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Gestionar la carga, edición de metadatos, eliminación y descarga de archivos de diagramas de clases y bases de datos. Devolver el listado actualizado tras cada cambio y registrar las modificaciones en el historial.\",\n        \"CMP05 --> CMP06 : persistencia_y_consulta_de_archivos\"\n      ],\n      \"reason\": \"The file service handles file operations and list refresh, with a linked repository for storage and retrieval.\"\n    },\n    {\n      \"req_id\": \"POCD-R003\",\n      \"main_responsibility\": \"Parse StarUML MDJ and MySQL inputs and store normalized models for downstream analysis.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Interpretar diagramas StarUML MDJ y diseños o scripts MySQL, y analizar esquemas MySQL a partir de datos de conexión.\",\n        \"Extraer entidades, atributos, claves, disparadores y relaciones según corresponda, normalizar los resultados y almacenarlos para el análisis posterior.\",\n        \"CMP07 --> CMP08 : persistencia_de_modelos_normalizados\"\n      ],\n      \"reason\": \"The input analysis service handles parsing, extraction, and normalization across the specified inputs and stores the resulting models in the repository.\"\n    },\n    {\n      \"req_id\": \"POCD-R004\",\n      \"main_responsibility\": \"Establish and retain entity, attribute, and relationship matches between class-diagram and database models for detection.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Establecer y conservar correspondencias de entidades, atributos y relaciones entre los modelos de diagramas de clases y de bases de datos para su uso en la detección.\",\n        \"CMP09 --> CMP08 : lectura_de_modelos_y_persistencia_de_correspondencias\",\n        \"CMP13 --> CMP08 : lectura_de_modelos_y_correspondencias\"\n      ],\n      \"reason\": \"The matching service establishes the correspondences and stores them in the repository from which the detection engine reads.\"\n    },\n    {\n      \"req_id\": \"POCD-R005\",\n      \"main_responsibility\": \"Detect and report structural and relationship inconsistencies between class diagrams and databases.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"Motor de detección de inconsistencias\\\" as CMP13\",\n        \"Emitir hallazgos sobre nombres de campos, tipos de datos, correspondencias de atributo a columna y de clase a tabla, multiplicidades y tipos de relación, y relaciones faltantes o sobrantes.\"\n      ],\n      \"reason\": \"The detection engine compares the models and emits findings across the specified inconsistency categories.\"\n    },\n    {\n      \"req_id\": \"POCD-R006\",\n      \"main_responsibility\": \"Select, customize, and persist detection rules and class or table exclusions.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Gestionar la selección y personalización de reglas de detección y de exclusiones para clases y tablas, y suministrar la configuración guardada que se aplicará en cada ejecución.\",\n        \"CMP10 --> CMP11 : persistencia_y_consulta_de_configuraciones\"\n      ],\n      \"reason\": \"The configuration service manages rules and exclusions and uses a dedicated repository to save and retrieve them.\"\n    },\n    {\n      \"req_id\": \"POCD-R007\",\n      \"main_responsibility\": \"Retain detection and modification history, provide record details, and enable detection report export.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Conservar los registros de detección y modificación, suministrar sus detalles para consulta y generar informes de detección exportables.\",\n        \"CMP02 --> CMP14 : consulta_de_historial_y_exportacion_de_informes\",\n        \"CMP14 --> CMP15 : persistencia_y_consulta_del_historial\"\n      ],\n      \"reason\": \"The history and reporting service provides record details and report export through the API and persists history through its repository.\"\n    },\n    {\n      \"req_id\": \"POCD-R008-A\",\n      \"main_responsibility\": \"Generate and display repair suggestions for class diagrams and databases using detection findings and selected targets.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Generar sugerencias para diagramas de clases y bases de datos a partir de los hallazgos de detección y de los objetivos elegidos por el usuario. Entregar las sugerencias para su visualización y selección.\",\n        \"CMP02 --> CMP16 : seleccion_de_objetivos_y_consulta_de_sugerencias\"\n      ],\n      \"reason\": \"The repair suggestion service uses findings and selected targets for both artifact types and returns suggestions for display.\"\n    },\n    {\n      \"req_id\": \"POCD-R008-B\",\n      \"main_responsibility\": \"Execute requested repairs in dependency order, retain operations and results, and report execution exceptions.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Ejecutar reparaciones de diagramas de clases y bases de datos tras la selección del usuario o una solicitud explícita.\",\n        \"Ordenar las operaciones según sus dependencias antes de aplicarlas, conservar las operaciones y sus resultados, y comunicar las excepciones de ejecución.\",\n        \"CMP17 --> CMP14 : registro_de_operaciones_y_resultados_de_reparacion\"\n      ],\n      \"reason\": \"The repair execution service handles user-triggered repairs, orders dependent operations, records outcomes through the history service, and communicates exceptions.\"\n    },\n    {\n      \"req_id\": \"POCD-R009\",\n      \"main_responsibility\": \"Provide browsable and searchable help and detection examples with downloadable sample files.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Servir manuales y ejemplos de detección para navegación y búsqueda, y entregar archivos de ejemplo de diagramas de clases y bases de datos para descarga.\"\n      ],\n      \"reason\": \"The help and examples catalog serves searchable manuals and detection examples and provides downloads for both sample file types.\"\n    },\n    {\n      \"req_id\": \"POCD-R010\",\n      \"main_responsibility\": \"Support independent module development and deployment and accommodate new data types and structures.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"enrutar solicitudes a módulos desarrollables y desplegables de forma independiente\",\n        \"component \\\"Repositorio de modelos y correspondencias\\\" as CMP08\",\n        \"Admitir la evolución del modelo de datos para incorporar nuevos tipos y estructuras.\"\n      ],\n      \"reason\": \"The API routes requests to independently developable and deployable modules, and the model repository is assigned responsibility for accommodating new data types and structures.\"\n    },\n    {\n      \"req_id\": \"POCD-R011\",\n      \"main_responsibility\": \"Expose open API contracts for third-party integration and extension.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"API de aplicación e integración\\\" as CMP02\",\n        \"Exponer contratos abiertos para la integración y extensión por terceros\"\n      ],\n      \"reason\": \"The integration API explicitly exposes open contracts for third-party integration and extension.\"\n    },\n    {\n      \"req_id\": \"POCD-R012\",\n      \"main_responsibility\": \"Protect sensitive data in transit and retain operation logs for audits, retrospective review, and monitoring.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Proteger el tránsito de datos sensibles en los intercambios que gestiona y registrar las operaciones de entrada.\",\n        \"Aplicar las operaciones de reparación que correspondan cuando el objetivo sea una base de datos conectada y proteger los datos sensibles durante el tránsito.\",\n        \"CMP02 --> CMP20 : registro_de_operaciones_de_entrada\",\n        \"Registrar y conservar los eventos de operación y sus resultados para auditorías de seguridad, revisión retrospectiva y monitoreo.\"\n      ],\n      \"reason\": \"The view assigns transit protection to the API and MySQL access components and routes operation events to a dedicated audit log.\"\n    },\n    {\n      \"req_id\": \"POCD-R013\",\n      \"main_responsibility\": \"Run detection asynchronously and support timely analysis of databases with thousands of entities.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Aceptar solicitudes de detección y devolver una referencia consultable sin esperar su finalización.\",\n        \"CMP12 --> CMP13 : ejecucion_de_deteccion_en_segundo_plano\",\n        \"Usar índices de entidades, atributos y relaciones para reducir las búsquedas repetidas.\"\n      ],\n      \"reason\": \"The coordinator returns a status reference while detection runs in the background, and the engine uses indexes to reduce repeated lookups on large models.\"\n    }\n  ]\n}",
      "l2_input_signature": "d7390c0c2f15665ad68a1bb3aa35b4ee54956dab7f04c7d09a3baef701762745",
      "judge_metadata": {
        "transport": "codex-cli",
        "auth": "chatgpt",
        "model": "gpt-6.2-sol",
        "reasoning_effort": "medium"
      }
    }
  },
  "hashes": {
    "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/R2ABench/Dataset/E-R2A/JAVA/POCD/req_final.jsonl": "9d285b5f236f1991863e693448e150c6b506b8e7c6b63eef993c4f6ada7f7e52",
    "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/R2ABench/Dataset/E-R2A/JAVA/POCD/AD/ad.puml": "c76a92e86889b68f3ab47bcf738814e97f7199511252b3c6d96b23c66f9644fc",
    "experimentos/contexto_jsonl_codex_v1/salidas/JAVA/POCD/3_modelo_validado.json": "31892c7c43cb1e079c2c78eb53688c20112e29a7f7edb25e1a1fb1cafd924367",
    "experimentos/contexto_jsonl_codex_v1/salidas/JAVA/POCD/4_codigo_final.puml": "8321bdeb04b59352eece2c3ee6e8d71d3562b56688af0448b8d9c7a9456255db",
    "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/R2ABench/Dataset/E-R2A/JAVA/POCD/checked_srs.md": "f4695a8727c8e0f5ec718a1eb62c721f2e98faa979f9630a6a13a9b0f33978e6"
  }
}
```


## Tabla comparativa

| # | Lenguaje | Proyecto | Estado operativo | \|R\| entrada | \|R_A\| | \|C\| | \|K\| | Cobertura(R_A) | Revisión estructural | Render SVG | Nodos GT | Relaciones GT | \|C\|/Nodos GT | \|K\|/Rel. GT |
|---:|---|---|---|---:|---:|---:|---:|---:|:---:|:---:|---:|---:|---:|---:|
| 1 | JAVA | POCD | F3 aceptado | 14 | 14 | 20 | 32 | 100.0 % | Conforme | Satisfactorio | 33 | 4 | 0.61 | 8.00 |
| | | **Promedio** | | 14 | 14 | 20 | 32 | 100.0 % | | | 33 | 4 | 0.61 | 8.00 |

## Evaluación R2ABench

L1 jerárquico usa proporciones de 0 a 1. Las cinco dimensiones de L2 usan escala de 1 a 5. ReqCov se informa en porcentaje.

| Proyecto | L1 | Precisión | Recall | F1 | L2 | Completitud | Fidelidad al SRS | Racionalidad | Trazabilidad | Legibilidad | ReqCov % |
|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|
| JAVA/POCD | passed | 0.062 | 0.500 | 0.111 | passed | 3 | 4 | 3 | 3 | 3 | 100.0 |

## Estadísticas descriptivas

| Métrica | n | Media | Mediana | Mín. | Máx. |
|---|---:|---:|---:|---:|---:|
| \|R_A\| (requisitos del modelo) | 1 | 14.0 | 14.0 | 14.0 | 14.0 |
| \|C\| (componentes generados) | 1 | 20.0 | 20.0 | 20.0 | 20.0 |
| \|K\| (conectores generados) | 1 | 32.0 | 32.0 | 32.0 | 32.0 |
| Cobertura(R_A) % | 1 | 100.0 | 100.0 | 100.0 | 100.0 |
| Nodos GT | 1 | 33.0 | 33.0 | 33.0 | 33.0 |
| Relaciones GT | 1 | 4.0 | 4.0 | 4.0 | 4.0 |
| \|C\| / Nodos GT | 1 | 0.61 | 0.61 | 0.61 | 0.61 |
| \|K\| / Relaciones GT | 1 | 8.00 | 8.00 | 8.00 | 8.00 |

## Desglose del Ground Truth (`AD/ad.puml`)

| Proyecto | `rectangle` | `component` | `database` | `package` | `node` | `interface` | **Nodos** | `-->` | `..>` | `--` | `..` | **Relaciones** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| POCD | 27 | 0 | 0 | 6 | 0 | 0 | **33** | 4 | 0 | 0 | 0 | **4** |
| **Promedio** | 27.0 | 0.0 | 0.0 | 6.0 | 0.0 | 0.0 | 33.0 | 4.0 | 0.0 | 0.0 | 0.0 | 4.0 |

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
