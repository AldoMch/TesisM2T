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
| Python/eivas | passed | passed | passed | passed | passed | passed | passed | passed | passed |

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

#### Python/eivas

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
        "/tmp/tesis_m2t_4ix6ia57/candidate.puml"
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
      "duration_seconds": 1.4224906130002637
    },
    "render": {
      "command": [
        "/usr/bin/plantuml",
        "-charset",
        "UTF-8",
        "-tsvg",
        "/tmp/tesis_m2t_4ix6ia57/candidate.puml"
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
      "duration_seconds": 3.228886402000171,
      "artifact_sha256": "ed7e95040a977e0a062927cde4192d39f89f2f19b5d9e8e585039842ac14b663",
      "artifact": "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/fase5/resultados/contexto_jsonl_codex_e_r2a/proyectos/Python/eivas/evidencias_fase5/Python_eivas_2026-12-01_19-44-00_839268.svg"
    }
  },
  "l1": {
    "status": "passed",
    "metric_variant": "l1-hierarchy-offline-v1",
    "metrics": {
      "l1_metric_version": "l1-hierarchy-offline-v1",
      "l1_status": "completed",
      "l1_reference_node_count": 26,
      "l1_predicted_node_count": 12,
      "l1_reference_edge_count": 5,
      "l1_predicted_edge_count": 16,
      "l1_node_coverage": 0.692308,
      "l1_gen_precision": 0.916667,
      "l1_edge_precision": 0.25,
      "l1_edge_recall": 0.6,
      "l1_edge_f1": 0.352941,
      "l1_boundary_accuracy": 0.7,
      "l1_matched_group_count": 10,
      "l1_structural_similarity": 63.768116,
      "l1_structural_discrepancy": 25,
      "l1_structural_denominator": 69,
      "l1_unmatched_reference_node_count": 6,
      "l1_unmatched_predicted_node_count": 2,
      "l1_matched_node_count": 10,
      "l1_layer_disagreement_count": 3,
      "l1_unmatched_reference_edge_count": 2,
      "l1_unmatched_predicted_edge_count": 12,
      "l1_comparable_reference_edge_count": 5,
      "l1_comparable_predicted_edge_count": 16,
      "l1_covered_reference_edge_count": 3,
      "l1_supported_predicted_edge_count": 4,
      "l1_excluded_internal_reference_edge_count": 0,
      "l1_excluded_internal_predicted_edge_count": 0,
      "l1_reference_grouping_node_count": 12,
      "l1_reference_container_edge_count": 5,
      "l1_reference_undirected_edge_count": 0,
      "l1_reference_duplicate_edge_count": 0,
      "l1_reference_layout_edge_count": 0,
      "l1_predicted_grouping_node_count": 5,
      "l1_predicted_container_edge_count": 0,
      "l1_predicted_undirected_edge_count": 0,
      "l1_predicted_duplicate_edge_count": 0,
      "l1_predicted_layout_edge_count": 0,
      "l1_alignment_metric_version": "l1-correspondence-v2",
      "l1_reference_graph_node_count": 38,
      "l1_reference_unanchored_edge_count": 0,
      "l1_reference_included_container_edge_count": 5,
      "l1_predicted_graph_node_count": 17,
      "l1_predicted_unanchored_edge_count": 8,
      "l1_predicted_included_container_edge_count": 0,
      "l1_god_ratio": 0.083333
    },
    "edge_audit": {
      "precision": 0.25,
      "recall": 0.6,
      "f1": 0.35294117647058826,
      "reference_edges": [
        [
          "Global::Frontend Layer (React, Antd, AMap)",
          "Service Layer (Django)::Epidemic Tracing & Analysis"
        ],
        [
          "Service Layer (Django)::Data Collection & Entry",
          "Storage Layer (Neo4j, MongoDB)::Epidemiological Database"
        ],
        [
          "Service Layer (Django)::Epidemic Tracing & Analysis",
          "Service Layer (Django)::Data Collection & Entry"
        ],
        [
          "Service Layer (Django)::Epidemic Tracing & Analysis",
          "Storage Layer (Neo4j, MongoDB)::External Data"
        ],
        [
          "Service Layer (Django)::Epidemic Tracing & Analysis",
          "Storage Layer (Neo4j, MongoDB)::Graph Database"
        ]
      ],
      "predicted_edges": [
        [
          "application::Control de solicitudes",
          "business::Servicio de análisis de asociaciones"
        ],
        [
          "application::Control de solicitudes",
          "business::Servicio de análisis de brotes"
        ],
        [
          "application::Control de solicitudes",
          "business::Servicio de estadísticas epidemiológicas"
        ],
        [
          "application::Control de solicitudes",
          "business::Servicio de gestión de casos"
        ],
        [
          "application::Control de solicitudes",
          "business::Servicio de informes"
        ],
        [
          "application::Control de solicitudes",
          "business::Servicio de investigación de itinerarios"
        ],
        [
          "business::Servicio de análisis de asociaciones",
          "data::Base de datos epidemiológica"
        ],
        [
          "business::Servicio de análisis de brotes",
          "analysis::Módulo de algoritmos"
        ],
        [
          "business::Servicio de análisis de brotes",
          "data::Base de datos epidemiológica"
        ],
        [
          "business::Servicio de estadísticas epidemiológicas",
          "data::Acceso a datos climáticos"
        ],
        [
          "business::Servicio de estadísticas epidemiológicas",
          "data::Base de datos epidemiológica"
        ],
        [
          "business::Servicio de gestión de casos",
          "data::Base de datos epidemiológica"
        ],
        [
          "business::Servicio de informes",
          "data::Base de datos epidemiológica"
        ],
        [
          "business::Servicio de investigación de itinerarios",
          "data::Base de datos epidemiológica"
        ],
        [
          "presentation::Interfaz web de investigación epidemiológica",
          "application::Control de solicitudes"
        ],
        [
          "presentation::Interfaz web de investigación epidemiológica",
          "presentation::Visualizador geográfico"
        ]
      ],
      "covered_reference_edges": [
        [
          "Global::Frontend Layer (React, Antd, AMap)",
          "Service Layer (Django)::Epidemic Tracing & Analysis"
        ],
        [
          "Service Layer (Django)::Data Collection & Entry",
          "Storage Layer (Neo4j, MongoDB)::Epidemiological Database"
        ],
        [
          "Service Layer (Django)::Epidemic Tracing & Analysis",
          "Storage Layer (Neo4j, MongoDB)::Graph Database"
        ]
      ],
      "supported_predicted_edges": [
        [
          "business::Servicio de análisis de asociaciones",
          "data::Base de datos epidemiológica"
        ],
        [
          "business::Servicio de análisis de brotes",
          "analysis::Módulo de algoritmos"
        ],
        [
          "business::Servicio de informes",
          "data::Base de datos epidemiológica"
        ],
        [
          "business::Servicio de investigación de itinerarios",
          "data::Base de datos epidemiológica"
        ]
      ],
      "unmatched_reference_edges": [
        [
          "Service Layer (Django)::Epidemic Tracing & Analysis",
          "Service Layer (Django)::Data Collection & Entry"
        ],
        [
          "Service Layer (Django)::Epidemic Tracing & Analysis",
          "Storage Layer (Neo4j, MongoDB)::External Data"
        ]
      ],
      "unmatched_predicted_edges": [
        [
          "application::Control de solicitudes",
          "business::Servicio de análisis de asociaciones"
        ],
        [
          "application::Control de solicitudes",
          "business::Servicio de análisis de brotes"
        ],
        [
          "application::Control de solicitudes",
          "business::Servicio de estadísticas epidemiológicas"
        ],
        [
          "application::Control de solicitudes",
          "business::Servicio de gestión de casos"
        ],
        [
          "application::Control de solicitudes",
          "business::Servicio de informes"
        ],
        [
          "application::Control de solicitudes",
          "business::Servicio de investigación de itinerarios"
        ],
        [
          "business::Servicio de análisis de brotes",
          "data::Base de datos epidemiológica"
        ],
        [
          "business::Servicio de estadísticas epidemiológicas",
          "data::Acceso a datos climáticos"
        ],
        [
          "business::Servicio de estadísticas epidemiológicas",
          "data::Base de datos epidemiológica"
        ],
        [
          "business::Servicio de gestión de casos",
          "data::Base de datos epidemiológica"
        ],
        [
          "presentation::Interfaz web de investigación epidemiológica",
          "application::Control de solicitudes"
        ],
        [
          "presentation::Interfaz web de investigación epidemiológica",
          "presentation::Visualizador geográfico"
        ]
      ],
      "internal_reference_edges": [],
      "internal_predicted_edges": [],
      "reference_witnesses": [
        {
          "edge_index": 0,
          "counterpart_index": 7,
          "source_group": 3,
          "target_group": 6
        },
        {
          "edge_index": 1,
          "counterpart_index": 13,
          "source_group": 4,
          "target_group": 8
        },
        {
          "edge_index": 4,
          "counterpart_index": 6,
          "source_group": 7,
          "target_group": 8
        }
      ],
      "predicted_witnesses": [
        {
          "edge_index": 6,
          "counterpart_index": 4,
          "source_group": 7,
          "target_group": 8
        },
        {
          "edge_index": 7,
          "counterpart_index": 0,
          "source_group": 3,
          "target_group": 6
        },
        {
          "edge_index": 12,
          "counterpart_index": 1,
          "source_group": 5,
          "target_group": 8
        },
        {
          "edge_index": 13,
          "counterpart_index": 1,
          "source_group": 4,
          "target_group": 8
        }
      ],
      "reference_endpoint_anchors": {
        "Frontend Layer (React, Antd, AMap)::Case Management": [
          0
        ],
        "Frontend Layer (React, Antd, AMap)::Case Management::Case Inquiry": [
          0
        ],
        "Frontend Layer (React, Antd, AMap)::Case Management::Filtering & Sorting": [
          0
        ],
        "Frontend Layer (React, Antd, AMap)::Epidemic Overview": [
          1
        ],
        "Frontend Layer (React, Antd, AMap)::Epidemic Overview::Natural Characteristics": [
          1
        ],
        "Frontend Layer (React, Antd, AMap)::Epidemic Overview::Population Characteristics": [
          1
        ],
        "Frontend Layer (React, Antd, AMap)::Epidemic Reporting": [
          2
        ],
        "Frontend Layer (React, Antd, AMap)::Epidemic Reporting::Information Trigger": [],
        "Frontend Layer (React, Antd, AMap)::Epidemic Reporting::Travel Visualization": [
          2
        ],
        "Frontend Layer (React, Antd, AMap)::Individual Case Analysis": [],
        "Frontend Layer (React, Antd, AMap)::Individual Case Analysis::Associated Location Inquiry": [],
        "Frontend Layer (React, Antd, AMap)::Individual Case Analysis::Person Relationship Map": [],
        "Frontend Layer (React, Antd, AMap)::Overall Analysis": [
          2,
          3
        ],
        "Frontend Layer (React, Antd, AMap)::Overall Analysis::Aggregate Transmission Viz": [
          3
        ],
        "Frontend Layer (React, Antd, AMap)::Overall Analysis::Regional Flow Viz": [
          2
        ],
        "Global::Frontend Layer (React, Antd, AMap)": [
          0,
          1,
          2,
          3
        ],
        "Global::Service Layer (Django)": [
          4,
          5,
          6,
          7
        ],
        "Global::Storage Layer (Neo4j, MongoDB)": [
          8,
          9
        ],
        "Service Layer (Django)::Data Collection & Entry": [
          4,
          5
        ],
        "Service Layer (Django)::Data Collection & Entry::Auto-Brief Generation": [],
        "Service Layer (Django)::Data Collection & Entry::Fast Query Matching": [
          4
        ],
        "Service Layer (Django)::Data Collection & Entry::Map Data Interaction": [],
        "Service Layer (Django)::Data Collection & Entry::Metadata Standardization": [
          5
        ],
        "Service Layer (Django)::Epidemic Tracing & Analysis": [
          6,
          7
        ],
        "Service Layer (Django)::Epidemic Tracing & Analysis::Aggregate Block Generation": [
          6
        ],
        "Service Layer (Django)::Epidemic Tracing & Analysis::Graph Matching & Generation": [
          7
        ],
        "Service Layer (Django)::Epidemic Tracing & Analysis::Location Co-presence Query": [
          7
        ],
        "Service Layer (Django)::Epidemic Tracing & Analysis::Similarity Calculation": [],
        "Service Layer (Django)::Epidemic Tracing & Analysis::Transmission Relation Calculation": [
          7
        ],
        "Service Layer (Django)::Epidemic Tracing & Analysis::Travel Risk Calculation": [
          6
        ],
        "Storage Layer (Neo4j, MongoDB)::Epidemiological Database": [
          8
        ],
        "Storage Layer (Neo4j, MongoDB)::Epidemiological Database::Basic Info": [
          8
        ],
        "Storage Layer (Neo4j, MongoDB)::Epidemiological Database::Diagnosis Info": [
          8
        ],
        "Storage Layer (Neo4j, MongoDB)::Epidemiological Database::Travel Info": [
          8
        ],
        "Storage Layer (Neo4j, MongoDB)::External Data": [
          9
        ],
        "Storage Layer (Neo4j, MongoDB)::Graph Database": [
          8
        ],
        "Storage Layer (Neo4j, MongoDB)::Graph Database::Close Contact Relations": [
          8
        ],
        "Storage Layer (Neo4j, MongoDB)::Graph Database::Location Relations": [
          8
        ]
      },
      "predicted_endpoint_anchors": {
        "Global::analysis": [
          6
        ],
        "Global::application": [],
        "Global::business": [
          0,
          1,
          3,
          4,
          5,
          7
        ],
        "Global::data": [
          8,
          9
        ],
        "Global::presentation": [
          2
        ],
        "analysis::Módulo de algoritmos": [
          6
        ],
        "application::Control de solicitudes": [],
        "business::Servicio de análisis de asociaciones": [
          7
        ],
        "business::Servicio de análisis de brotes": [
          3
        ],
        "business::Servicio de estadísticas epidemiológicas": [
          1
        ],
        "business::Servicio de gestión de casos": [
          0
        ],
        "business::Servicio de informes": [
          5
        ],
        "business::Servicio de investigación de itinerarios": [
          4
        ],
        "data::Acceso a datos climáticos": [
          9
        ],
        "data::Base de datos epidemiológica": [
          8
        ],
        "presentation::Interfaz web de investigación epidemiológica": [],
        "presentation::Visualizador geográfico": [
          2
        ]
      },
      "reference_unanchored_edges": [],
      "predicted_unanchored_edges": [
        [
          "application::Control de solicitudes",
          "business::Servicio de análisis de asociaciones"
        ],
        [
          "application::Control de solicitudes",
          "business::Servicio de análisis de brotes"
        ],
        [
          "application::Control de solicitudes",
          "business::Servicio de estadísticas epidemiológicas"
        ],
        [
          "application::Control de solicitudes",
          "business::Servicio de gestión de casos"
        ],
        [
          "application::Control de solicitudes",
          "business::Servicio de informes"
        ],
        [
          "application::Control de solicitudes",
          "business::Servicio de investigación de itinerarios"
        ],
        [
          "presentation::Interfaz web de investigación epidemiológica",
          "application::Control de solicitudes"
        ],
        [
          "presentation::Interfaz web de investigación epidemiológica",
          "presentation::Visualizador geográfico"
        ]
      ]
    },
    "alignment_source": "judge",
    "alignment_file": "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/fase5/resultados/contexto_jsonl_codex_e_r2a/proyectos/Python/eivas/evidencias_benchmark/l1-fcdd36b3b36e75b4274bbd16fdc373b7a3bcdfb2027b542af20d0f9df48cf302.json",
    "alignment_provenance": {
      "fingerprint": "f810de44383bc20b1d7ed58ecdc313a4db402701b3ec813cdc08f5bd6345fb0a",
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
    "alignment_data_sha256": "dda624b7ffb64aace2b01de33dba5a41650d523adbb38242fec1e082bcb289ce"
  },
  "l2": {
    "status": "passed",
    "model": "gpt-6.2-sol",
    "source": "judge",
    "evidence_file": "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/fase5/resultados/contexto_jsonl_codex_e_r2a/proyectos/Python/eivas/evidencias_benchmark/l2-a7c253fb8db948e0f60b9cf2f45ea961dacce23eaeb7e565a4412a92a3d74aff.json",
    "metrics": {
      "l2_status": "completed",
      "l2_completeness_score": 3,
      "l2_completeness_reasoning": "Faltan el diseño para 100 envíos simultáneos con respuesta inferior a un segundo (NFR-002), el servidor de respaldo y la conmutación en 20 minutos (NFR-003, C-005), y el tratamiento de la compatibilidad entre navegadores y sistemas operativos (NFR-006, C-003). La interfaz web tampoco explicita la claridad exigida por NFR-008 ni la ayuda operativa general de NFR-009. El diagrama sí representa los flujos principales de reporte, gestión, itinerarios, asociaciones y estadísticas, así como la base de datos, el módulo de algoritmos y la validación previa al análisis global (FR-012, FR-013, DR-008). La cobertura ASR cuenta 8 de 14 criterios distintos, sin duplicar restricciones equivalentes. Los 14 incluyen los nueve NFR, la aplicación web (C-001), las tres capacidades de AD-001 a AD-003 y el control de calidad previo al análisis. Se cuentan como representados NFR-001, NFR-004 y NFR-005, además de esos cinco criterios adicionales. La modularidad y los mensajes de error específicos dan apoyo parcial a NFR-007 y NFR-009, respectivamente.",
      "l2_faithfulness_score": 4,
      "l2_faithfulness_reasoning": "CMP03 concentra la recepción, el control y el enrutamiento de todas las solicitudes en un componente separado. NFR-001, NFR-004 y NFR-005 respaldan la validación, el cifrado y el enfriamiento por IP, pero la SRS deja abierta su asignación a un intermediario único. El servicio climático CMP12 tiene respaldo como acceso lógico a temperatura y humedad en FR-015 y DR-007, aunque la fuente de esos datos sigue indeterminada. La tasa cuenta 8 inferencias estructurales sin respaldo específico entre 28 elementos evaluados, correspondientes a 12 componentes y 16 relaciones. Son CMP03 y las siete relaciones que fijan su papel de intermediario obligatorio. La base de datos, la visualización geográfica y el módulo de algoritmos tienen respaldo directo en AD-001, AD-003 y AD-002.",
      "l2_architectural_rationality_score": 3,
      "l2_architectural_rationality_reasoning": "El cifrado aparece como responsabilidad interna de CMP03, pero la relación CMP01 → CMP03 solo indica el envío de solicitudes web y deja sin identificar dónde se protege la consulta personal en tránsito (NFR-004, DR-005). La vista lógica tampoco ofrece una decisión de ejecución para la carga concurrente de NFR-002 ni una vista de despliegue para verificar la conmutación de NFR-003. La separación entre CMP08 y CMP09 sí asigna de forma coherente la comprobación de datos al servicio de análisis y el cálculo de flujos y agrupamientos al módulo de algoritmos (FR-012, FR-013, DR-008).",
      "l2_traceability_score": 3,
      "l2_traceability_reasoning": "Los identificadores eivas-R001 a eivas-R009 carecen de una definición verificable en la SRS suministrada. Los identificadores fuente sí existen, pero varios se aplican mediante bloques demasiado amplios. CMP12 cita FR-014 y FR-016 a FR-018 aunque su responsabilidad climática se respalda en FR-015 y DR-007. CMP02 cita FR-013 aunque su nota describe mapas y recorridos, sin asignarle la visualización del grafo de agrupamiento. Las flechas carecen de trazas propias. Se pueden verificar vínculos concretos como CMP04 con FR-001 y DR-001 a DR-004, y CMP08 con FR-012, FR-013 y DR-008.",
      "l2_readability_score": 3,
      "l2_readability_reasoning": "Las notas de CMP01 y CMP11 repiten largos bloques de identificadores, lo que dificulta localizar la evidencia de cada responsabilidad. La flecha CMP01 → CMP03 lleva una etiqueta genérica y obliga a buscar en la nota de CMP03 el tratamiento de las consultas personales, sin aclarar el límite del cifrado. Los paquetes distinguen las capas lógicas y las etiquetas de las relaciones hacia la base de datos y el módulo de algoritmos permiten seguir los flujos principales.",
      "l2_asr_coverage": 0.5714,
      "l2_unsupported_inference_rate": 0.2857,
      "l2_raw_json": "{\"scores\": {\"completeness\": {\"score\": 3, \"reasoning\": \"Faltan el diseño para 100 envíos simultáneos con respuesta inferior a un segundo (NFR-002), el servidor de respaldo y la conmutación en 20 minutos (NFR-003, C-005), y el tratamiento de la compatibilidad entre navegadores y sistemas operativos (NFR-006, C-003). La interfaz web tampoco explicita la claridad exigida por NFR-008 ni la ayuda operativa general de NFR-009. El diagrama sí representa los flujos principales de reporte, gestión, itinerarios, asociaciones y estadísticas, así como la base de datos, el módulo de algoritmos y la validación previa al análisis global (FR-012, FR-013, DR-008). La cobertura ASR cuenta 8 de 14 criterios distintos, sin duplicar restricciones equivalentes. Los 14 incluyen los nueve NFR, la aplicación web (C-001), las tres capacidades de AD-001 a AD-003 y el control de calidad previo al análisis. Se cuentan como representados NFR-001, NFR-004 y NFR-005, además de esos cinco criterios adicionales. La modularidad y los mensajes de error específicos dan apoyo parcial a NFR-007 y NFR-009, respectivamente.\"}, \"faithfulness\": {\"score\": 4, \"reasoning\": \"CMP03 concentra la recepción, el control y el enrutamiento de todas las solicitudes en un componente separado. NFR-001, NFR-004 y NFR-005 respaldan la validación, el cifrado y el enfriamiento por IP, pero la SRS deja abierta su asignación a un intermediario único. El servicio climático CMP12 tiene respaldo como acceso lógico a temperatura y humedad en FR-015 y DR-007, aunque la fuente de esos datos sigue indeterminada. La tasa cuenta 8 inferencias estructurales sin respaldo específico entre 28 elementos evaluados, correspondientes a 12 componentes y 16 relaciones. Son CMP03 y las siete relaciones que fijan su papel de intermediario obligatorio. La base de datos, la visualización geográfica y el módulo de algoritmos tienen respaldo directo en AD-001, AD-003 y AD-002.\"}, \"architectural_rationality\": {\"score\": 3, \"reasoning\": \"El cifrado aparece como responsabilidad interna de CMP03, pero la relación CMP01 → CMP03 solo indica el envío de solicitudes web y deja sin identificar dónde se protege la consulta personal en tránsito (NFR-004, DR-005). La vista lógica tampoco ofrece una decisión de ejecución para la carga concurrente de NFR-002 ni una vista de despliegue para verificar la conmutación de NFR-003. La separación entre CMP08 y CMP09 sí asigna de forma coherente la comprobación de datos al servicio de análisis y el cálculo de flujos y agrupamientos al módulo de algoritmos (FR-012, FR-013, DR-008).\"}, \"traceability\": {\"score\": 3, \"reasoning\": \"Los identificadores eivas-R001 a eivas-R009 carecen de una definición verificable en la SRS suministrada. Los identificadores fuente sí existen, pero varios se aplican mediante bloques demasiado amplios. CMP12 cita FR-014 y FR-016 a FR-018 aunque su responsabilidad climática se respalda en FR-015 y DR-007. CMP02 cita FR-013 aunque su nota describe mapas y recorridos, sin asignarle la visualización del grafo de agrupamiento. Las flechas carecen de trazas propias. Se pueden verificar vínculos concretos como CMP04 con FR-001 y DR-001 a DR-004, y CMP08 con FR-012, FR-013 y DR-008.\"}, \"readability\": {\"score\": 3, \"reasoning\": \"Las notas de CMP01 y CMP11 repiten largos bloques de identificadores, lo que dificulta localizar la evidencia de cada responsabilidad. La flecha CMP01 → CMP03 lleva una etiqueta genérica y obliga a buscar en la nota de CMP03 el tratamiento de las consultas personales, sin aclarar el límite del cifrado. Los paquetes distinguen las capas lógicas y las etiquetas de las relaciones hacia la base de datos y el módulo de algoritmos permiten seguir los flujos principales.\"}}, \"metrics\": {\"asr_coverage\": 0.5714, \"unsupported_inference_rate\": 0.2857}}",
      "l2_raw_response": "{\n  \"scores\": {\n    \"completeness\": {\n      \"score\": 3,\n      \"reasoning\": \"Faltan el diseño para 100 envíos simultáneos con respuesta inferior a un segundo (NFR-002), el servidor de respaldo y la conmutación en 20 minutos (NFR-003, C-005), y el tratamiento de la compatibilidad entre navegadores y sistemas operativos (NFR-006, C-003). La interfaz web tampoco explicita la claridad exigida por NFR-008 ni la ayuda operativa general de NFR-009. El diagrama sí representa los flujos principales de reporte, gestión, itinerarios, asociaciones y estadísticas, así como la base de datos, el módulo de algoritmos y la validación previa al análisis global (FR-012, FR-013, DR-008). La cobertura ASR cuenta 8 de 14 criterios distintos, sin duplicar restricciones equivalentes. Los 14 incluyen los nueve NFR, la aplicación web (C-001), las tres capacidades de AD-001 a AD-003 y el control de calidad previo al análisis. Se cuentan como representados NFR-001, NFR-004 y NFR-005, además de esos cinco criterios adicionales. La modularidad y los mensajes de error específicos dan apoyo parcial a NFR-007 y NFR-009, respectivamente.\"\n    },\n    \"faithfulness\": {\n      \"score\": 4,\n      \"reasoning\": \"CMP03 concentra la recepción, el control y el enrutamiento de todas las solicitudes en un componente separado. NFR-001, NFR-004 y NFR-005 respaldan la validación, el cifrado y el enfriamiento por IP, pero la SRS deja abierta su asignación a un intermediario único. El servicio climático CMP12 tiene respaldo como acceso lógico a temperatura y humedad en FR-015 y DR-007, aunque la fuente de esos datos sigue indeterminada. La tasa cuenta 8 inferencias estructurales sin respaldo específico entre 28 elementos evaluados, correspondientes a 12 componentes y 16 relaciones. Son CMP03 y las siete relaciones que fijan su papel de intermediario obligatorio. La base de datos, la visualización geográfica y el módulo de algoritmos tienen respaldo directo en AD-001, AD-003 y AD-002.\"\n    },\n    \"architectural_rationality\": {\n      \"score\": 3,\n      \"reasoning\": \"El cifrado aparece como responsabilidad interna de CMP03, pero la relación CMP01 → CMP03 solo indica el envío de solicitudes web y deja sin identificar dónde se protege la consulta personal en tránsito (NFR-004, DR-005). La vista lógica tampoco ofrece una decisión de ejecución para la carga concurrente de NFR-002 ni una vista de despliegue para verificar la conmutación de NFR-003. La separación entre CMP08 y CMP09 sí asigna de forma coherente la comprobación de datos al servicio de análisis y el cálculo de flujos y agrupamientos al módulo de algoritmos (FR-012, FR-013, DR-008).\"\n    },\n    \"traceability\": {\n      \"score\": 3,\n      \"reasoning\": \"Los identificadores eivas-R001 a eivas-R009 carecen de una definición verificable en la SRS suministrada. Los identificadores fuente sí existen, pero varios se aplican mediante bloques demasiado amplios. CMP12 cita FR-014 y FR-016 a FR-018 aunque su responsabilidad climática se respalda en FR-015 y DR-007. CMP02 cita FR-013 aunque su nota describe mapas y recorridos, sin asignarle la visualización del grafo de agrupamiento. Las flechas carecen de trazas propias. Se pueden verificar vínculos concretos como CMP04 con FR-001 y DR-001 a DR-004, y CMP08 con FR-012, FR-013 y DR-008.\"\n    },\n    \"readability\": {\n      \"score\": 3,\n      \"reasoning\": \"Las notas de CMP01 y CMP11 repiten largos bloques de identificadores, lo que dificulta localizar la evidencia de cada responsabilidad. La flecha CMP01 → CMP03 lleva una etiqueta genérica y obliga a buscar en la nota de CMP03 el tratamiento de las consultas personales, sin aclarar el límite del cifrado. Los paquetes distinguen las capas lógicas y las etiquetas de las relaciones hacia la base de datos y el módulo de algoritmos permiten seguir los flujos principales.\"\n    }\n  },\n  \"metrics\": {\n    \"asr_coverage\": 0.5714,\n    \"unsupported_inference_rate\": 0.2857\n  }\n}",
      "l2_normalized_json": "{\"scores\": {\"completeness\": {\"score\": 3, \"reasoning\": \"Faltan el diseño para 100 envíos simultáneos con respuesta inferior a un segundo (NFR-002), el servidor de respaldo y la conmutación en 20 minutos (NFR-003, C-005), y el tratamiento de la compatibilidad entre navegadores y sistemas operativos (NFR-006, C-003). La interfaz web tampoco explicita la claridad exigida por NFR-008 ni la ayuda operativa general de NFR-009. El diagrama sí representa los flujos principales de reporte, gestión, itinerarios, asociaciones y estadísticas, así como la base de datos, el módulo de algoritmos y la validación previa al análisis global (FR-012, FR-013, DR-008). La cobertura ASR cuenta 8 de 14 criterios distintos, sin duplicar restricciones equivalentes. Los 14 incluyen los nueve NFR, la aplicación web (C-001), las tres capacidades de AD-001 a AD-003 y el control de calidad previo al análisis. Se cuentan como representados NFR-001, NFR-004 y NFR-005, además de esos cinco criterios adicionales. La modularidad y los mensajes de error específicos dan apoyo parcial a NFR-007 y NFR-009, respectivamente.\"}, \"faithfulness\": {\"score\": 4, \"reasoning\": \"CMP03 concentra la recepción, el control y el enrutamiento de todas las solicitudes en un componente separado. NFR-001, NFR-004 y NFR-005 respaldan la validación, el cifrado y el enfriamiento por IP, pero la SRS deja abierta su asignación a un intermediario único. El servicio climático CMP12 tiene respaldo como acceso lógico a temperatura y humedad en FR-015 y DR-007, aunque la fuente de esos datos sigue indeterminada. La tasa cuenta 8 inferencias estructurales sin respaldo específico entre 28 elementos evaluados, correspondientes a 12 componentes y 16 relaciones. Son CMP03 y las siete relaciones que fijan su papel de intermediario obligatorio. La base de datos, la visualización geográfica y el módulo de algoritmos tienen respaldo directo en AD-001, AD-003 y AD-002.\"}, \"architectural_rationality\": {\"score\": 3, \"reasoning\": \"El cifrado aparece como responsabilidad interna de CMP03, pero la relación CMP01 → CMP03 solo indica el envío de solicitudes web y deja sin identificar dónde se protege la consulta personal en tránsito (NFR-004, DR-005). La vista lógica tampoco ofrece una decisión de ejecución para la carga concurrente de NFR-002 ni una vista de despliegue para verificar la conmutación de NFR-003. La separación entre CMP08 y CMP09 sí asigna de forma coherente la comprobación de datos al servicio de análisis y el cálculo de flujos y agrupamientos al módulo de algoritmos (FR-012, FR-013, DR-008).\"}, \"traceability\": {\"score\": 3, \"reasoning\": \"Los identificadores eivas-R001 a eivas-R009 carecen de una definición verificable en la SRS suministrada. Los identificadores fuente sí existen, pero varios se aplican mediante bloques demasiado amplios. CMP12 cita FR-014 y FR-016 a FR-018 aunque su responsabilidad climática se respalda en FR-015 y DR-007. CMP02 cita FR-013 aunque su nota describe mapas y recorridos, sin asignarle la visualización del grafo de agrupamiento. Las flechas carecen de trazas propias. Se pueden verificar vínculos concretos como CMP04 con FR-001 y DR-001 a DR-004, y CMP08 con FR-012, FR-013 y DR-008.\"}, \"readability\": {\"score\": 3, \"reasoning\": \"Las notas de CMP01 y CMP11 repiten largos bloques de identificadores, lo que dificulta localizar la evidencia de cada responsabilidad. La flecha CMP01 → CMP03 lleva una etiqueta genérica y obliga a buscar en la nota de CMP03 el tratamiento de las consultas personales, sin aclarar el límite del cifrado. Los paquetes distinguen las capas lógicas y las etiquetas de las relaciones hacia la base de datos y el módulo de algoritmos permiten seguir los flujos principales.\"}}, \"metrics\": {\"asr_coverage\": 0.5714, \"unsupported_inference_rate\": 0.2857}}",
      "l2_format_repaired": false,
      "l2_error": null,
      "l2_requirement_coverage": 1.0,
      "l2_requirement_coverage_percent": 100.0,
      "l2_requirement_coverage_status": "completed",
      "l2_requirement_coverage_error": null,
      "l2_requirement_coverage_version": "reqcov-main-responsibility-v1",
      "l2_requirement_count": 9,
      "l2_covered_requirement_count": 9,
      "l2_requirement_assessments_json": "[{\"req_id\": \"eivas-R001\", \"main_responsibility\": \"Provide a web application with epidemiological data storage, regional flow and clustering analysis, and geographic visualization.\", \"covered\": 1, \"evidence\": [\"component \\\"Interfaz web de investigación epidemiológica\\\" as CMP01\", \"Responsabilidad declarada: Persistir los registros de investigación y los datos de casos, itinerarios, paradas y asociaciones.\", \"CMP08 --> CMP09 : solicitud de cálculo de flujos y agrupamientos\", \"Responsabilidad declarada: Representar ubicaciones, recorridos de casos, flujos regionales y mapas de calor\"], \"reason\": \"The view assigns web access, storage of cases, itineraries and associations, flow and clustering computation, and geographic display to identifiable components.\"}, {\"req_id\": \"eivas-R002\", \"main_responsibility\": \"Capture, format, submit, and store epidemiological investigation reports and make them available for analysis.\", \"covered\": 1, \"evidence\": [\"Responsabilidad declarada: Capturar los datos de los informes\", \"Responsabilidad declarada: Formatear y procesar el envío de los informes de investigación con datos básicos del caso, información de la enfermedad, trayectorias y datos opcionales de casos importados. Guardar los registros y sus itinerarios para su consulta y análisis.\", \"CMP04 --> CMP11 : persistencia de informes e itinerarios\"], \"reason\": \"The web interface captures report data, and the reporting service formats and processes submissions and stores them for retrieval and analysis.\"}, {\"req_id\": \"eivas-R003\", \"main_responsibility\": \"Display, search, sort, filter, complete, and correct case records and show their completion status.\", \"covered\": 1, \"evidence\": [\"presentar los registros, su estado de completitud\", \"Responsabilidad declarada: Consultar, buscar, ordenar y filtrar registros de casos, aplicar correcciones y adiciones a los registros existentes y devolver su estado de completitud.\"], \"reason\": \"The case management service handles queries and updates and returns completion status, and the web interface displays the records and their status.\"}, {\"req_id\": \"eivas-R004\", \"main_responsibility\": \"Assist itinerary investigations with historical lookups, location suggestions, map confirmation, and itinerary visualization.\", \"covered\": 1, \"evidence\": [\"Responsabilidad declarada: Consultar el historial de itinerarios, sugerir ubicaciones detalladas de actividad cuando falten datos por dificultades de recuerdo, preparar las direcciones ambiguas para su confirmación y proporcionar los recorridos de los casos para su visualización.\", \"Responsabilidad declarada: Representar ubicaciones, recorridos de casos, flujos regionales y mapas de calor, y permitir confirmar en el mapa las ubicaciones correspondientes a direcciones ambiguas.\"], \"reason\": \"The investigation service retrieves history and suggests locations, while the geographic viewer displays itineraries and supports address confirmation.\"}, {\"req_id\": \"eivas-R005\", \"main_responsibility\": \"Filter case associations by spatial and temporal thresholds and display a relationship graph centered on a confirmed case.\", \"covered\": 1, \"evidence\": [\"Responsabilidad declarada: Filtrar los casos asociados mediante umbrales espaciales y temporales y preparar el grafo de relaciones centrado en el caso confirmado.\", \"los grafos de asociaciones y agrupamientos\"], \"reason\": \"The association service filters cases and prepares the confirmed-case-centered graph, and the web interface presents association graphs.\"}, {\"req_id\": \"eivas-R006\", \"main_responsibility\": \"Check case data for outbreak analysis, report data problems with management prompts, and generate regional flow maps and case clustering graphs.\", \"covered\": 1, \"evidence\": [\"Responsabilidad declarada: Comprobar la suficiencia y consistencia de los datos de casos para el análisis, devolver errores e indicaciones para gestionar los datos problemáticos y solicitar al módulo de algoritmos los resultados de flujo regional y agrupamiento cuando los datos sean suficientes.\", \"Responsabilidad declarada: Calcular flujos regionales y agrupamientos a partir de los datos de casos e itinerarios recibidos y devolver los resultados necesarios para representar los mapas y grafos.\"], \"reason\": \"The outbreak analysis service checks the data and returns errors and guidance. The algorithm module computes the results used for the maps and graphs.\"}, {\"req_id\": \"eivas-R007\", \"main_responsibility\": \"Present outbreak heat maps, climate trends, demographic distributions, and transportation statistics from case, stopover, and climate data.\", \"covered\": 1, \"evidence\": [\"Responsabilidad declarada: Preparar los datos de mapas de calor, tendencias de temperatura y humedad, distribuciones por edad y ocupación y estadísticas de transporte a partir de los datos pertinentes de casos, paradas y clima.\", \"CMP10 --> CMP11 : lectura de casos y paradas para estadísticas\", \"CMP10 --> CMP12 : consulta de temperatura y humedad\", \"los grafos de asociaciones y agrupamientos, las estadísticas\", \"Representar ubicaciones, recorridos de casos, flujos regionales y mapas de calor\"], \"reason\": \"The statistics service prepares the specified outputs from the identified data sources. The web interface presents statistics, and the geographic viewer renders heat maps.\"}, {\"req_id\": \"eivas-R008\", \"main_responsibility\": \"Protect personal-information queries through encryption and limit frequent queries by IP address.\", \"covered\": 1, \"evidence\": [\"component \\\"Control de solicitudes\\\" as CMP03\", \"Responsabilidad declarada: Aplicar manejo cifrado a las consultas de información personal, limitar la frecuencia de consultas por IP\"], \"reason\": \"Request control is explicitly assigned both encrypted handling of personal-information queries and per-IP query throttling.\"}, {\"req_id\": \"eivas-R009\", \"main_responsibility\": \"Handle abnormal or out-of-specification input without crashing.\", \"covered\": 1, \"evidence\": [\"component \\\"Control de solicitudes\\\" as CMP03\", \"validar la estructura de las solicitudes antes de derivarlas. Responder de forma controlada ante entradas anómalas o fuera de especificación.\"], \"reason\": \"Request control validates input structure before dispatch and is responsible for responding in a controlled manner to abnormal or out-of-specification input.\"}]",
      "l2_requirement_coverage_raw_response": "{\n  \"requirement_assessments\": [\n    {\n      \"req_id\": \"eivas-R001\",\n      \"main_responsibility\": \"Provide a web application with epidemiological data storage, regional flow and clustering analysis, and geographic visualization.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"Interfaz web de investigación epidemiológica\\\" as CMP01\",\n        \"Responsabilidad declarada: Persistir los registros de investigación y los datos de casos, itinerarios, paradas y asociaciones.\",\n        \"CMP08 --> CMP09 : solicitud de cálculo de flujos y agrupamientos\",\n        \"Responsabilidad declarada: Representar ubicaciones, recorridos de casos, flujos regionales y mapas de calor\"\n      ],\n      \"reason\": \"The view assigns web access, storage of cases, itineraries and associations, flow and clustering computation, and geographic display to identifiable components.\"\n    },\n    {\n      \"req_id\": \"eivas-R002\",\n      \"main_responsibility\": \"Capture, format, submit, and store epidemiological investigation reports and make them available for analysis.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Responsabilidad declarada: Capturar los datos de los informes\",\n        \"Responsabilidad declarada: Formatear y procesar el envío de los informes de investigación con datos básicos del caso, información de la enfermedad, trayectorias y datos opcionales de casos importados. Guardar los registros y sus itinerarios para su consulta y análisis.\",\n        \"CMP04 --> CMP11 : persistencia de informes e itinerarios\"\n      ],\n      \"reason\": \"The web interface captures report data, and the reporting service formats and processes submissions and stores them for retrieval and analysis.\"\n    },\n    {\n      \"req_id\": \"eivas-R003\",\n      \"main_responsibility\": \"Display, search, sort, filter, complete, and correct case records and show their completion status.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"presentar los registros, su estado de completitud\",\n        \"Responsabilidad declarada: Consultar, buscar, ordenar y filtrar registros de casos, aplicar correcciones y adiciones a los registros existentes y devolver su estado de completitud.\"\n      ],\n      \"reason\": \"The case management service handles queries and updates and returns completion status, and the web interface displays the records and their status.\"\n    },\n    {\n      \"req_id\": \"eivas-R004\",\n      \"main_responsibility\": \"Assist itinerary investigations with historical lookups, location suggestions, map confirmation, and itinerary visualization.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Responsabilidad declarada: Consultar el historial de itinerarios, sugerir ubicaciones detalladas de actividad cuando falten datos por dificultades de recuerdo, preparar las direcciones ambiguas para su confirmación y proporcionar los recorridos de los casos para su visualización.\",\n        \"Responsabilidad declarada: Representar ubicaciones, recorridos de casos, flujos regionales y mapas de calor, y permitir confirmar en el mapa las ubicaciones correspondientes a direcciones ambiguas.\"\n      ],\n      \"reason\": \"The investigation service retrieves history and suggests locations, while the geographic viewer displays itineraries and supports address confirmation.\"\n    },\n    {\n      \"req_id\": \"eivas-R005\",\n      \"main_responsibility\": \"Filter case associations by spatial and temporal thresholds and display a relationship graph centered on a confirmed case.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Responsabilidad declarada: Filtrar los casos asociados mediante umbrales espaciales y temporales y preparar el grafo de relaciones centrado en el caso confirmado.\",\n        \"los grafos de asociaciones y agrupamientos\"\n      ],\n      \"reason\": \"The association service filters cases and prepares the confirmed-case-centered graph, and the web interface presents association graphs.\"\n    },\n    {\n      \"req_id\": \"eivas-R006\",\n      \"main_responsibility\": \"Check case data for outbreak analysis, report data problems with management prompts, and generate regional flow maps and case clustering graphs.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Responsabilidad declarada: Comprobar la suficiencia y consistencia de los datos de casos para el análisis, devolver errores e indicaciones para gestionar los datos problemáticos y solicitar al módulo de algoritmos los resultados de flujo regional y agrupamiento cuando los datos sean suficientes.\",\n        \"Responsabilidad declarada: Calcular flujos regionales y agrupamientos a partir de los datos de casos e itinerarios recibidos y devolver los resultados necesarios para representar los mapas y grafos.\"\n      ],\n      \"reason\": \"The outbreak analysis service checks the data and returns errors and guidance. The algorithm module computes the results used for the maps and graphs.\"\n    },\n    {\n      \"req_id\": \"eivas-R007\",\n      \"main_responsibility\": \"Present outbreak heat maps, climate trends, demographic distributions, and transportation statistics from case, stopover, and climate data.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Responsabilidad declarada: Preparar los datos de mapas de calor, tendencias de temperatura y humedad, distribuciones por edad y ocupación y estadísticas de transporte a partir de los datos pertinentes de casos, paradas y clima.\",\n        \"CMP10 --> CMP11 : lectura de casos y paradas para estadísticas\",\n        \"CMP10 --> CMP12 : consulta de temperatura y humedad\",\n        \"los grafos de asociaciones y agrupamientos, las estadísticas\",\n        \"Representar ubicaciones, recorridos de casos, flujos regionales y mapas de calor\"\n      ],\n      \"reason\": \"The statistics service prepares the specified outputs from the identified data sources. The web interface presents statistics, and the geographic viewer renders heat maps.\"\n    },\n    {\n      \"req_id\": \"eivas-R008\",\n      \"main_responsibility\": \"Protect personal-information queries through encryption and limit frequent queries by IP address.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"Control de solicitudes\\\" as CMP03\",\n        \"Responsabilidad declarada: Aplicar manejo cifrado a las consultas de información personal, limitar la frecuencia de consultas por IP\"\n      ],\n      \"reason\": \"Request control is explicitly assigned both encrypted handling of personal-information queries and per-IP query throttling.\"\n    },\n    {\n      \"req_id\": \"eivas-R009\",\n      \"main_responsibility\": \"Handle abnormal or out-of-specification input without crashing.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"Control de solicitudes\\\" as CMP03\",\n        \"validar la estructura de las solicitudes antes de derivarlas. Responder de forma controlada ante entradas anómalas o fuera de especificación.\"\n      ],\n      \"reason\": \"Request control validates input structure before dispatch and is responsible for responding in a controlled manner to abnormal or out-of-specification input.\"\n    }\n  ]\n}",
      "l2_input_signature": "3f915fe6bef29b2fc68ac4cae176009e8d382f2e38ca4dc7ae2ff8190da443a4",
      "judge_metadata": {
        "transport": "codex-cli",
        "auth": "chatgpt",
        "model": "gpt-6.2-sol",
        "reasoning_effort": "medium"
      }
    }
  },
  "hashes": {
    "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/R2ABench/Dataset/E-R2A/Python/eivas/req_final.jsonl": "f1dd8efe0df6d5ccb0d6ddd08a6aef5413f9fc7ef3fe0744ad3b2c7cc93fcbea",
    "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/R2ABench/Dataset/E-R2A/Python/eivas/AD/ad.puml": "6f1b414b86745e5b58c64509d84f2ce72248d0a8d41fea79775ff2ab5caacf70",
    "experimentos/contexto_jsonl_codex_v1/salidas/Python/eivas/3_modelo_validado.json": "5d8755c6c2d5c716daeff2dad09feafce9c27bd620a51bf3c76d20b8179a38e0",
    "experimentos/contexto_jsonl_codex_v1/salidas/Python/eivas/4_codigo_final.puml": "22d360781b5a2b3f3391e4adaed9d648b9351aa42392f9e5a20223f348d55623",
    "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/R2ABench/Dataset/E-R2A/Python/eivas/checked_srs.md": "86bd041d36e0503db9d65ed7b69b47f4a278e44bbe8a6ba39cc4bbeb230af6c1"
  }
}
```


## Tabla comparativa

| # | Lenguaje | Proyecto | Estado operativo | \|R\| entrada | \|R_A\| | \|C\| | \|K\| | Cobertura(R_A) | Revisión estructural | Render SVG | Nodos GT | Relaciones GT | \|C\|/Nodos GT | \|K\|/Rel. GT |
|---:|---|---|---|---:|---:|---:|---:|---:|:---:|:---:|---:|---:|---:|---:|
| 1 | Python | eivas | F3 aceptado | 9 | 9 | 12 | 16 | 100.0 % | Conforme | Satisfactorio | 38 | 5 | 0.32 | 3.20 |
| | | **Promedio** | | 9 | 9 | 12 | 16 | 100.0 % | | | 38 | 5 | 0.32 | 3.20 |

## Evaluación R2ABench

L1 jerárquico usa proporciones de 0 a 1. Las cinco dimensiones de L2 usan escala de 1 a 5. ReqCov se informa en porcentaje.

| Proyecto | L1 | Precisión | Recall | F1 | L2 | Completitud | Fidelidad al SRS | Racionalidad | Trazabilidad | Legibilidad | ReqCov % |
|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|
| Python/eivas | passed | 0.250 | 0.600 | 0.353 | passed | 3 | 4 | 3 | 3 | 3 | 100.0 |

## Estadísticas descriptivas

| Métrica | n | Media | Mediana | Mín. | Máx. |
|---|---:|---:|---:|---:|---:|
| \|R_A\| (requisitos del modelo) | 1 | 9.0 | 9.0 | 9.0 | 9.0 |
| \|C\| (componentes generados) | 1 | 12.0 | 12.0 | 12.0 | 12.0 |
| \|K\| (conectores generados) | 1 | 16.0 | 16.0 | 16.0 | 16.0 |
| Cobertura(R_A) % | 1 | 100.0 | 100.0 | 100.0 | 100.0 |
| Nodos GT | 1 | 38.0 | 38.0 | 38.0 | 38.0 |
| Relaciones GT | 1 | 5.0 | 5.0 | 5.0 | 5.0 |
| \|C\| / Nodos GT | 1 | 0.32 | 0.32 | 0.32 | 0.32 |
| \|K\| / Relaciones GT | 1 | 3.20 | 3.20 | 3.20 | 3.20 |

## Desglose del Ground Truth (`AD/ad.puml`)

| Proyecto | `rectangle` | `component` | `database` | `package` | `node` | `interface` | **Nodos** | `-->` | `..>` | `--` | `..` | **Relaciones** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| eivas | 25 | 0 | 1 | 12 | 0 | 0 | **38** | 5 | 0 | 0 | 0 | **5** |
| **Promedio** | 25.0 | 0.0 | 1.0 | 12.0 | 0.0 | 0.0 | 38.0 | 5.0 | 0.0 | 0.0 | 0.0 | 5.0 |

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
