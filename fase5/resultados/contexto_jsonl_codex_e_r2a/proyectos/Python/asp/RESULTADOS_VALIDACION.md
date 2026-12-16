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
| Python/asp | passed | passed | passed | passed | passed | passed | passed | passed | passed |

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

#### Python/asp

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
      "CMP_16": "CMP16"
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
        "/tmp/tesis_m2t_24xvexi9/candidate.puml"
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
      "duration_seconds": 1.2841821599995455
    },
    "render": {
      "command": [
        "/usr/bin/plantuml",
        "-charset",
        "UTF-8",
        "-tsvg",
        "/tmp/tesis_m2t_24xvexi9/candidate.puml"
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
      "duration_seconds": 3.402537343000404,
      "artifact_sha256": "e02c6c5b0985e6c885d85e8065451ece469e1f2590c7967970ee553aa0ad32be",
      "artifact": "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/fase5/resultados/contexto_jsonl_codex_e_r2a/proyectos/Python/asp/evidencias_fase5/Python_asp_2026-12-01_19-44-00_542545.svg"
    }
  },
  "l1": {
    "status": "passed",
    "metric_variant": "l1-hierarchy-offline-v1",
    "metrics": {
      "l1_metric_version": "l1-hierarchy-offline-v1",
      "l1_status": "completed",
      "l1_reference_node_count": 23,
      "l1_predicted_node_count": 16,
      "l1_reference_edge_count": 26,
      "l1_predicted_edge_count": 30,
      "l1_node_coverage": 0.304348,
      "l1_gen_precision": 0.75,
      "l1_edge_precision": 0.296296,
      "l1_edge_recall": 0.153846,
      "l1_edge_f1": 0.202532,
      "l1_boundary_accuracy": 1.0,
      "l1_matched_group_count": 5,
      "l1_structural_similarity": 34.020619,
      "l1_structural_discrepancy": 64,
      "l1_structural_denominator": 97,
      "l1_unmatched_reference_node_count": 17,
      "l1_unmatched_predicted_node_count": 6,
      "l1_matched_node_count": 10,
      "l1_layer_disagreement_count": 0,
      "l1_unmatched_reference_edge_count": 22,
      "l1_unmatched_predicted_edge_count": 19,
      "l1_comparable_reference_edge_count": 26,
      "l1_comparable_predicted_edge_count": 27,
      "l1_covered_reference_edge_count": 4,
      "l1_supported_predicted_edge_count": 8,
      "l1_excluded_internal_reference_edge_count": 0,
      "l1_excluded_internal_predicted_edge_count": 3,
      "l1_reference_grouping_node_count": 0,
      "l1_reference_container_edge_count": 0,
      "l1_reference_undirected_edge_count": 0,
      "l1_reference_duplicate_edge_count": 2,
      "l1_reference_layout_edge_count": 0,
      "l1_predicted_grouping_node_count": 3,
      "l1_predicted_container_edge_count": 0,
      "l1_predicted_undirected_edge_count": 0,
      "l1_predicted_duplicate_edge_count": 0,
      "l1_predicted_layout_edge_count": 0,
      "l1_alignment_metric_version": "l1-correspondence-v2",
      "l1_reference_graph_node_count": 23,
      "l1_reference_unanchored_edge_count": 22,
      "l1_reference_included_container_edge_count": 0,
      "l1_predicted_graph_node_count": 19,
      "l1_predicted_unanchored_edge_count": 16,
      "l1_predicted_included_container_edge_count": 0,
      "l1_god_ratio": 0.0625
    },
    "edge_audit": {
      "precision": 0.2962962962962963,
      "recall": 0.15384615384615385,
      "f1": 0.20253164556962028,
      "reference_edges": [
        [
          "Client Layer::Client Terminal",
          "Client Layer::Cloud DNS"
        ],
        [
          "Client Layer::Client Terminal",
          "Network / Gateway Layer::Machine 01::LVS - Linux Virtual Server"
        ],
        [
          "Client Layer::Client Terminal",
          "Network / Gateway Layer::Machine 02::LVS - Linux Virtual Server"
        ],
        [
          "Client Layer::Client Terminal",
          "Network / Gateway Layer::Machine 03::LVS - Linux Virtual Server"
        ],
        [
          "Network / Gateway Layer::Machine 01::LVS - Linux Virtual Server",
          "Network / Gateway Layer::Machine 01::Nginx"
        ],
        [
          "Network / Gateway Layer::Machine 01::Nginx",
          "Service / Backend Layer::Django Service Clusters"
        ],
        [
          "Network / Gateway Layer::Machine 02::LVS - Linux Virtual Server",
          "Network / Gateway Layer::Machine 02::Nginx"
        ],
        [
          "Network / Gateway Layer::Machine 02::Nginx",
          "Service / Backend Layer::Django Service Clusters"
        ],
        [
          "Network / Gateway Layer::Machine 03::LVS - Linux Virtual Server",
          "Network / Gateway Layer::Machine 03::Nginx"
        ],
        [
          "Network / Gateway Layer::Machine 03::Nginx",
          "Service / Backend Layer::Django Service Clusters"
        ],
        [
          "Service / Backend Layer::Back-office Management",
          "Storage / Database Layer::Elasticsearch"
        ],
        [
          "Service / Backend Layer::Back-office Management",
          "Storage / Database Layer::MySQL Database"
        ],
        [
          "Service / Backend Layer::Back-office Management",
          "Storage / Database Layer::Redis Cache"
        ],
        [
          "Service / Backend Layer::Django Service Clusters",
          "Service / Backend Layer::Back-office Management"
        ],
        [
          "Service / Backend Layer::Django Service Clusters",
          "Service / Backend Layer::Literature Service"
        ],
        [
          "Service / Backend Layer::Django Service Clusters",
          "Service / Backend Layer::Socializing Service"
        ],
        [
          "Service / Backend Layer::Django Service Clusters",
          "Service / Backend Layer::User Information Service"
        ],
        [
          "Service / Backend Layer::Literature Service",
          "Storage / Database Layer::Elasticsearch"
        ],
        [
          "Service / Backend Layer::Literature Service",
          "Storage / Database Layer::MySQL Database"
        ],
        [
          "Service / Backend Layer::Literature Service",
          "Storage / Database Layer::Redis Cache"
        ],
        [
          "Service / Backend Layer::Socializing Service",
          "Storage / Database Layer::Elasticsearch"
        ],
        [
          "Service / Backend Layer::Socializing Service",
          "Storage / Database Layer::MySQL Database"
        ],
        [
          "Service / Backend Layer::Socializing Service",
          "Storage / Database Layer::Redis Cache"
        ],
        [
          "Service / Backend Layer::User Information Service",
          "Storage / Database Layer::Elasticsearch"
        ],
        [
          "Service / Backend Layer::User Information Service",
          "Storage / Database Layer::MySQL Database"
        ],
        [
          "Service / Backend Layer::User Information Service",
          "Storage / Database Layer::Redis Cache"
        ]
      ],
      "predicted_edges": [
        [
          "application::Consulta y descubrimiento de literatura",
          "infrastructure::Persistencia híbrida y respaldos"
        ],
        [
          "application::Cuentas y perfiles académicos",
          "infrastructure::Persistencia híbrida y respaldos"
        ],
        [
          "application::Cuentas y perfiles académicos",
          "support::Control de acceso y divulgación académica"
        ],
        [
          "application::Gestión de instituciones de investigación",
          "infrastructure::Persistencia híbrida y respaldos"
        ],
        [
          "application::Gestión de instituciones de investigación",
          "support::Identidad y permisos"
        ],
        [
          "application::Gestión de logros académicos",
          "infrastructure::Persistencia híbrida y respaldos"
        ],
        [
          "application::Gestión de logros académicos",
          "support::Control de acceso y divulgación académica"
        ],
        [
          "application::Gestión de logros académicos",
          "support::Identidad y permisos"
        ],
        [
          "application::Interacción académica",
          "infrastructure::Canal de mensajería privada"
        ],
        [
          "application::Interacción académica",
          "infrastructure::Persistencia híbrida y respaldos"
        ],
        [
          "application::Interacción académica",
          "support::Análisis de actividad e influencia académica"
        ],
        [
          "application::Interacción académica",
          "support::Control de acceso y divulgación académica"
        ],
        [
          "application::Interacción académica",
          "support::Identidad y permisos"
        ],
        [
          "application::Revisión de integridad académica",
          "support::Detección de conductas académicas indebidas"
        ],
        [
          "infrastructure::Adquisición y preparación de datos académicos",
          "infrastructure::Persistencia híbrida y respaldos"
        ],
        [
          "infrastructure::Ejecución de procesos periódicos",
          "infrastructure::Adquisición y preparación de datos académicos"
        ],
        [
          "infrastructure::Ejecución de procesos periódicos",
          "infrastructure::Persistencia híbrida y respaldos"
        ],
        [
          "infrastructure::Ejecución de procesos periódicos",
          "support::Análisis de actividad e influencia académica"
        ],
        [
          "support::Análisis de actividad e influencia académica",
          "infrastructure::Persistencia híbrida y respaldos"
        ],
        [
          "support::Análisis de actividad e influencia académica",
          "support::Control de acceso y divulgación académica"
        ],
        [
          "support::Búsqueda multilingüe de literatura",
          "infrastructure::Persistencia híbrida y respaldos"
        ],
        [
          "support::Búsqueda multilingüe de literatura",
          "support::Control de acceso y divulgación académica"
        ],
        [
          "support::Control de acceso y divulgación académica",
          "infrastructure::Persistencia híbrida y respaldos"
        ],
        [
          "support::Detección de conductas académicas indebidas",
          "infrastructure::Persistencia híbrida y respaldos"
        ],
        [
          "support::Identidad y permisos",
          "infrastructure::Persistencia híbrida y respaldos"
        ],
        [
          "support::Personalización y diversidad",
          "infrastructure::Persistencia híbrida y respaldos"
        ],
        [
          "support::Personalización y diversidad",
          "support::Control de acceso y divulgación académica"
        ]
      ],
      "covered_reference_edges": [
        [
          "Service / Backend Layer::Back-office Management",
          "Storage / Database Layer::MySQL Database"
        ],
        [
          "Service / Backend Layer::Literature Service",
          "Storage / Database Layer::MySQL Database"
        ],
        [
          "Service / Backend Layer::Socializing Service",
          "Storage / Database Layer::MySQL Database"
        ],
        [
          "Service / Backend Layer::User Information Service",
          "Storage / Database Layer::MySQL Database"
        ]
      ],
      "supported_predicted_edges": [
        [
          "application::Consulta y descubrimiento de literatura",
          "infrastructure::Persistencia híbrida y respaldos"
        ],
        [
          "application::Cuentas y perfiles académicos",
          "infrastructure::Persistencia híbrida y respaldos"
        ],
        [
          "application::Gestión de instituciones de investigación",
          "infrastructure::Persistencia híbrida y respaldos"
        ],
        [
          "application::Gestión de logros académicos",
          "infrastructure::Persistencia híbrida y respaldos"
        ],
        [
          "application::Interacción académica",
          "infrastructure::Persistencia híbrida y respaldos"
        ],
        [
          "support::Búsqueda multilingüe de literatura",
          "infrastructure::Persistencia híbrida y respaldos"
        ],
        [
          "support::Identidad y permisos",
          "infrastructure::Persistencia híbrida y respaldos"
        ],
        [
          "support::Personalización y diversidad",
          "infrastructure::Persistencia híbrida y respaldos"
        ]
      ],
      "unmatched_reference_edges": [
        [
          "Client Layer::Client Terminal",
          "Client Layer::Cloud DNS"
        ],
        [
          "Client Layer::Client Terminal",
          "Network / Gateway Layer::Machine 01::LVS - Linux Virtual Server"
        ],
        [
          "Client Layer::Client Terminal",
          "Network / Gateway Layer::Machine 02::LVS - Linux Virtual Server"
        ],
        [
          "Client Layer::Client Terminal",
          "Network / Gateway Layer::Machine 03::LVS - Linux Virtual Server"
        ],
        [
          "Network / Gateway Layer::Machine 01::LVS - Linux Virtual Server",
          "Network / Gateway Layer::Machine 01::Nginx"
        ],
        [
          "Network / Gateway Layer::Machine 01::Nginx",
          "Service / Backend Layer::Django Service Clusters"
        ],
        [
          "Network / Gateway Layer::Machine 02::LVS - Linux Virtual Server",
          "Network / Gateway Layer::Machine 02::Nginx"
        ],
        [
          "Network / Gateway Layer::Machine 02::Nginx",
          "Service / Backend Layer::Django Service Clusters"
        ],
        [
          "Network / Gateway Layer::Machine 03::LVS - Linux Virtual Server",
          "Network / Gateway Layer::Machine 03::Nginx"
        ],
        [
          "Network / Gateway Layer::Machine 03::Nginx",
          "Service / Backend Layer::Django Service Clusters"
        ],
        [
          "Service / Backend Layer::Back-office Management",
          "Storage / Database Layer::Elasticsearch"
        ],
        [
          "Service / Backend Layer::Back-office Management",
          "Storage / Database Layer::Redis Cache"
        ],
        [
          "Service / Backend Layer::Django Service Clusters",
          "Service / Backend Layer::Back-office Management"
        ],
        [
          "Service / Backend Layer::Django Service Clusters",
          "Service / Backend Layer::Literature Service"
        ],
        [
          "Service / Backend Layer::Django Service Clusters",
          "Service / Backend Layer::Socializing Service"
        ],
        [
          "Service / Backend Layer::Django Service Clusters",
          "Service / Backend Layer::User Information Service"
        ],
        [
          "Service / Backend Layer::Literature Service",
          "Storage / Database Layer::Elasticsearch"
        ],
        [
          "Service / Backend Layer::Literature Service",
          "Storage / Database Layer::Redis Cache"
        ],
        [
          "Service / Backend Layer::Socializing Service",
          "Storage / Database Layer::Elasticsearch"
        ],
        [
          "Service / Backend Layer::Socializing Service",
          "Storage / Database Layer::Redis Cache"
        ],
        [
          "Service / Backend Layer::User Information Service",
          "Storage / Database Layer::Elasticsearch"
        ],
        [
          "Service / Backend Layer::User Information Service",
          "Storage / Database Layer::Redis Cache"
        ]
      ],
      "unmatched_predicted_edges": [
        [
          "application::Cuentas y perfiles académicos",
          "support::Control de acceso y divulgación académica"
        ],
        [
          "application::Gestión de instituciones de investigación",
          "support::Identidad y permisos"
        ],
        [
          "application::Gestión de logros académicos",
          "support::Control de acceso y divulgación académica"
        ],
        [
          "application::Gestión de logros académicos",
          "support::Identidad y permisos"
        ],
        [
          "application::Interacción académica",
          "infrastructure::Canal de mensajería privada"
        ],
        [
          "application::Interacción académica",
          "support::Análisis de actividad e influencia académica"
        ],
        [
          "application::Interacción académica",
          "support::Control de acceso y divulgación académica"
        ],
        [
          "application::Interacción académica",
          "support::Identidad y permisos"
        ],
        [
          "application::Revisión de integridad académica",
          "support::Detección de conductas académicas indebidas"
        ],
        [
          "infrastructure::Adquisición y preparación de datos académicos",
          "infrastructure::Persistencia híbrida y respaldos"
        ],
        [
          "infrastructure::Ejecución de procesos periódicos",
          "infrastructure::Adquisición y preparación de datos académicos"
        ],
        [
          "infrastructure::Ejecución de procesos periódicos",
          "infrastructure::Persistencia híbrida y respaldos"
        ],
        [
          "infrastructure::Ejecución de procesos periódicos",
          "support::Análisis de actividad e influencia académica"
        ],
        [
          "support::Análisis de actividad e influencia académica",
          "infrastructure::Persistencia híbrida y respaldos"
        ],
        [
          "support::Análisis de actividad e influencia académica",
          "support::Control de acceso y divulgación académica"
        ],
        [
          "support::Búsqueda multilingüe de literatura",
          "support::Control de acceso y divulgación académica"
        ],
        [
          "support::Control de acceso y divulgación académica",
          "infrastructure::Persistencia híbrida y respaldos"
        ],
        [
          "support::Detección de conductas académicas indebidas",
          "infrastructure::Persistencia híbrida y respaldos"
        ],
        [
          "support::Personalización y diversidad",
          "support::Control de acceso y divulgación académica"
        ]
      ],
      "internal_reference_edges": [],
      "internal_predicted_edges": [
        [
          "application::Consulta y descubrimiento de literatura",
          "support::Búsqueda multilingüe de literatura"
        ],
        [
          "application::Consulta y descubrimiento de literatura",
          "support::Personalización y diversidad"
        ],
        [
          "application::Cuentas y perfiles académicos",
          "support::Identidad y permisos"
        ]
      ],
      "reference_witnesses": [
        {
          "edge_index": 11,
          "counterpart_index": 3,
          "source_group": 1,
          "target_group": 0
        },
        {
          "edge_index": 18,
          "counterpart_index": 0,
          "source_group": 2,
          "target_group": 0
        },
        {
          "edge_index": 21,
          "counterpart_index": 9,
          "source_group": 3,
          "target_group": 0
        },
        {
          "edge_index": 24,
          "counterpart_index": 1,
          "source_group": 4,
          "target_group": 0
        }
      ],
      "predicted_witnesses": [
        {
          "edge_index": 0,
          "counterpart_index": 18,
          "source_group": 2,
          "target_group": 0
        },
        {
          "edge_index": 1,
          "counterpart_index": 24,
          "source_group": 4,
          "target_group": 0
        },
        {
          "edge_index": 3,
          "counterpart_index": 11,
          "source_group": 1,
          "target_group": 0
        },
        {
          "edge_index": 5,
          "counterpart_index": 11,
          "source_group": 1,
          "target_group": 0
        },
        {
          "edge_index": 9,
          "counterpart_index": 21,
          "source_group": 3,
          "target_group": 0
        },
        {
          "edge_index": 20,
          "counterpart_index": 18,
          "source_group": 2,
          "target_group": 0
        },
        {
          "edge_index": 24,
          "counterpart_index": 24,
          "source_group": 4,
          "target_group": 0
        },
        {
          "edge_index": 25,
          "counterpart_index": 18,
          "source_group": 2,
          "target_group": 0
        }
      ],
      "reference_endpoint_anchors": {
        "Client Layer::Client Terminal": [],
        "Client Layer::Cloud DNS": [],
        "Global::Client Layer": [],
        "Global::Network / Gateway Layer": [],
        "Global::Service / Backend Layer": [
          1,
          2,
          3,
          4
        ],
        "Global::Storage / Database Layer": [
          0
        ],
        "Network / Gateway Layer::Machine 01": [],
        "Network / Gateway Layer::Machine 01::LVS - Linux Virtual Server": [],
        "Network / Gateway Layer::Machine 01::Nginx": [],
        "Network / Gateway Layer::Machine 02": [],
        "Network / Gateway Layer::Machine 02::LVS - Linux Virtual Server": [],
        "Network / Gateway Layer::Machine 02::Nginx": [],
        "Network / Gateway Layer::Machine 03": [],
        "Network / Gateway Layer::Machine 03::LVS - Linux Virtual Server": [],
        "Network / Gateway Layer::Machine 03::Nginx": [],
        "Service / Backend Layer::Back-office Management": [
          1
        ],
        "Service / Backend Layer::Django Service Clusters": [],
        "Service / Backend Layer::Literature Service": [
          2
        ],
        "Service / Backend Layer::Socializing Service": [
          3
        ],
        "Service / Backend Layer::User Information Service": [
          4
        ],
        "Storage / Database Layer::Elasticsearch": [],
        "Storage / Database Layer::MySQL Database": [
          0
        ],
        "Storage / Database Layer::Redis Cache": []
      },
      "predicted_endpoint_anchors": {
        "Global::application": [
          1,
          2,
          3,
          4
        ],
        "Global::infrastructure": [
          0
        ],
        "Global::support": [
          2,
          4
        ],
        "application::Consulta y descubrimiento de literatura": [
          2
        ],
        "application::Cuentas y perfiles académicos": [
          4
        ],
        "application::Gestión de instituciones de investigación": [
          1
        ],
        "application::Gestión de logros académicos": [
          1
        ],
        "application::Interacción académica": [
          3
        ],
        "application::Revisión de integridad académica": [
          1
        ],
        "infrastructure::Adquisición y preparación de datos académicos": [],
        "infrastructure::Canal de mensajería privada": [],
        "infrastructure::Ejecución de procesos periódicos": [],
        "infrastructure::Persistencia híbrida y respaldos": [
          0
        ],
        "support::Análisis de actividad e influencia académica": [],
        "support::Búsqueda multilingüe de literatura": [
          2
        ],
        "support::Control de acceso y divulgación académica": [],
        "support::Detección de conductas académicas indebidas": [],
        "support::Identidad y permisos": [
          4
        ],
        "support::Personalización y diversidad": [
          2
        ]
      },
      "reference_unanchored_edges": [
        [
          "Client Layer::Client Terminal",
          "Client Layer::Cloud DNS"
        ],
        [
          "Client Layer::Client Terminal",
          "Network / Gateway Layer::Machine 01::LVS - Linux Virtual Server"
        ],
        [
          "Client Layer::Client Terminal",
          "Network / Gateway Layer::Machine 02::LVS - Linux Virtual Server"
        ],
        [
          "Client Layer::Client Terminal",
          "Network / Gateway Layer::Machine 03::LVS - Linux Virtual Server"
        ],
        [
          "Network / Gateway Layer::Machine 01::LVS - Linux Virtual Server",
          "Network / Gateway Layer::Machine 01::Nginx"
        ],
        [
          "Network / Gateway Layer::Machine 01::Nginx",
          "Service / Backend Layer::Django Service Clusters"
        ],
        [
          "Network / Gateway Layer::Machine 02::LVS - Linux Virtual Server",
          "Network / Gateway Layer::Machine 02::Nginx"
        ],
        [
          "Network / Gateway Layer::Machine 02::Nginx",
          "Service / Backend Layer::Django Service Clusters"
        ],
        [
          "Network / Gateway Layer::Machine 03::LVS - Linux Virtual Server",
          "Network / Gateway Layer::Machine 03::Nginx"
        ],
        [
          "Network / Gateway Layer::Machine 03::Nginx",
          "Service / Backend Layer::Django Service Clusters"
        ],
        [
          "Service / Backend Layer::Back-office Management",
          "Storage / Database Layer::Elasticsearch"
        ],
        [
          "Service / Backend Layer::Back-office Management",
          "Storage / Database Layer::Redis Cache"
        ],
        [
          "Service / Backend Layer::Django Service Clusters",
          "Service / Backend Layer::Back-office Management"
        ],
        [
          "Service / Backend Layer::Django Service Clusters",
          "Service / Backend Layer::Literature Service"
        ],
        [
          "Service / Backend Layer::Django Service Clusters",
          "Service / Backend Layer::Socializing Service"
        ],
        [
          "Service / Backend Layer::Django Service Clusters",
          "Service / Backend Layer::User Information Service"
        ],
        [
          "Service / Backend Layer::Literature Service",
          "Storage / Database Layer::Elasticsearch"
        ],
        [
          "Service / Backend Layer::Literature Service",
          "Storage / Database Layer::Redis Cache"
        ],
        [
          "Service / Backend Layer::Socializing Service",
          "Storage / Database Layer::Elasticsearch"
        ],
        [
          "Service / Backend Layer::Socializing Service",
          "Storage / Database Layer::Redis Cache"
        ],
        [
          "Service / Backend Layer::User Information Service",
          "Storage / Database Layer::Elasticsearch"
        ],
        [
          "Service / Backend Layer::User Information Service",
          "Storage / Database Layer::Redis Cache"
        ]
      ],
      "predicted_unanchored_edges": [
        [
          "application::Cuentas y perfiles académicos",
          "support::Control de acceso y divulgación académica"
        ],
        [
          "application::Gestión de logros académicos",
          "support::Control de acceso y divulgación académica"
        ],
        [
          "application::Interacción académica",
          "infrastructure::Canal de mensajería privada"
        ],
        [
          "application::Interacción académica",
          "support::Análisis de actividad e influencia académica"
        ],
        [
          "application::Interacción académica",
          "support::Control de acceso y divulgación académica"
        ],
        [
          "application::Revisión de integridad académica",
          "support::Detección de conductas académicas indebidas"
        ],
        [
          "infrastructure::Adquisición y preparación de datos académicos",
          "infrastructure::Persistencia híbrida y respaldos"
        ],
        [
          "infrastructure::Ejecución de procesos periódicos",
          "infrastructure::Adquisición y preparación de datos académicos"
        ],
        [
          "infrastructure::Ejecución de procesos periódicos",
          "infrastructure::Persistencia híbrida y respaldos"
        ],
        [
          "infrastructure::Ejecución de procesos periódicos",
          "support::Análisis de actividad e influencia académica"
        ],
        [
          "support::Análisis de actividad e influencia académica",
          "infrastructure::Persistencia híbrida y respaldos"
        ],
        [
          "support::Análisis de actividad e influencia académica",
          "support::Control de acceso y divulgación académica"
        ],
        [
          "support::Búsqueda multilingüe de literatura",
          "support::Control de acceso y divulgación académica"
        ],
        [
          "support::Control de acceso y divulgación académica",
          "infrastructure::Persistencia híbrida y respaldos"
        ],
        [
          "support::Detección de conductas académicas indebidas",
          "infrastructure::Persistencia híbrida y respaldos"
        ],
        [
          "support::Personalización y diversidad",
          "support::Control de acceso y divulgación académica"
        ]
      ]
    },
    "alignment_source": "judge",
    "alignment_file": "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/fase5/resultados/contexto_jsonl_codex_e_r2a/proyectos/Python/asp/evidencias_benchmark/l1-4c817dc9ce497b61d2e3d3841c6ae82533c4d459edd42b8a40c7efe35a0adfaf.json",
    "alignment_provenance": {
      "fingerprint": "2d9fb558aa7c8bb782e0a0d76e4f97a245007a0b0d709c91b1db82740ce31f18",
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
    "alignment_data_sha256": "d30ee76afe54cfa57b9d650977ed4814935e2f4b929336de88515980a7940ca0"
  },
  "l2": {
    "status": "passed",
    "model": "gpt-6.2-sol",
    "source": "judge",
    "evidence_file": "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/fase5/resultados/contexto_jsonl_codex_e_r2a/proyectos/Python/asp/evidencias_benchmark/l2-d9f1e3fee7bf870d0679b492569f4440b2f8f2195892b9bd230af287f961b7a4.json",
    "metrics": {
      "l2_status": "completed",
      "l2_completeness_score": 2,
      "l2_completeness_reasoning": "Faltan los objetivos de latencia y concurrencia de NFR-001 y NFR-002, el hash de contraseñas de NFR-003, el acceso web cifrado de NFR-004 y la restauración conjunta mediante una cadena válida de NFR-006. Tampoco se representan el navegador, Vue 3.3, Django 4.2 LTS, MySQL 8.0 con soporte de clúster ni las bases académicas como sistemas externos. CMP04 muestra las etapas de disputa, pero omite la conservación de evidencia y decisiones de FR-014. CMP13 muestra la sincronización diaria, pero omite los estados de fallo y la recuperación tras reintentos de FR-024. Para la métrica ASR se ponderaron por igual los diez NFR, las siete restricciones y catorce FR seleccionados por su impacto arquitectónico. C-004 recibió 1. NFR-004 a NFR-007, NFR-009, C-003, C-006, C-007, FR-007, FR-008, FR-013, FR-014, FR-016, FR-019 y FR-021 a FR-028 recibieron 0.5 por representación parcial. Los demás NFR y restricciones recibieron 0. El resultado es 12 de 31.",
      "l2_faithfulness_score": 4,
      "l2_faithfulness_reasoning": "CMP15 especifica transporte punto a punto, mientras que FR-019 exige cifrado, verificación de identidad y acceso restringido a participantes sin fijar la topología. La dependencia CMP12→CMP14 presupone que la detección consulta literatura de referencia en la persistencia interna. FR-028 respalda la comprobación de plagio y el filtrado por lista de bloqueo, pero deja abierto el mecanismo y el origen del corpus de comparación. La estructura principal se ajusta a C-004 y la programación de CMP16 se apoya en FR-024, FR-025 y NFR-006. La tasa cuenta los dos elementos con decisiones sin respaldo explícito entre 16 componentes y 30 relaciones, una vez por decisión.",
      "l2_architectural_rationality_score": 3,
      "l2_architectural_rationality_reasoning": "CMP14 concentra la persistencia relacional, el contenido no estructurado y los respaldos sin mostrar cómo se coordinan la restauración ni la expansión del corpus exigidas por NFR-006 y NFR-007. CMP07 y CMP10 separan identidad y divulgación, pero las dependencias selectivas dejan sin mostrar un punto de aplicación uniforme de roles, alcance institucional, permisos de recurso y divulgación para todas las interfaces, como exige NFR-005. La escritura CMP13→CMP14 tampoco muestra cómo se protegen las asociaciones verificadas al reprocesar datos según FR-023 y C-007. La separación de capas y el uso compartido de CMP10 por búsqueda, recomendaciones y análisis son decisiones coherentes con C-004.",
      "l2_traceability_score": 1,
      "l2_traceability_reasoning": "Ninguno de los identificadores asp-R001 a asp-R011 figura en el SRS. Las notas declaran que carecen de identificador de origen y repiten asp-R011 en los 16 componentes. Así, CMP14 no enlaza sus decisiones de cifrado y respaldo con NFR-004 y NFR-006, y la relación CMP08→CMP10 carece de traza a FR-026 o NFR-005. Las descripciones permiten reconstruir algunas correspondencias por su contenido, pero las trazas declaradas no permiten verificarlas.",
      "l2_readability_score": 3,
      "l2_readability_reasoning": "Las 16 notas extensas y las trazas de origen repetidas dificultan seguir las 30 dependencias, especialmente alrededor de CMP14. Las etiquetas en inglés mezclan flujos de datos, consultas y disparadores programados bajo el mismo tipo de flecha. La agrupación en application, support e infrastructure y los nombres descriptivos de los componentes permiten identificar las responsabilidades principales.",
      "l2_asr_coverage": 0.3871,
      "l2_unsupported_inference_rate": 0.04348,
      "l2_raw_json": "{\"scores\": {\"completeness\": {\"score\": 2, \"reasoning\": \"Faltan los objetivos de latencia y concurrencia de NFR-001 y NFR-002, el hash de contraseñas de NFR-003, el acceso web cifrado de NFR-004 y la restauración conjunta mediante una cadena válida de NFR-006. Tampoco se representan el navegador, Vue 3.3, Django 4.2 LTS, MySQL 8.0 con soporte de clúster ni las bases académicas como sistemas externos. CMP04 muestra las etapas de disputa, pero omite la conservación de evidencia y decisiones de FR-014. CMP13 muestra la sincronización diaria, pero omite los estados de fallo y la recuperación tras reintentos de FR-024. Para la métrica ASR se ponderaron por igual los diez NFR, las siete restricciones y catorce FR seleccionados por su impacto arquitectónico. C-004 recibió 1. NFR-004 a NFR-007, NFR-009, C-003, C-006, C-007, FR-007, FR-008, FR-013, FR-014, FR-016, FR-019 y FR-021 a FR-028 recibieron 0.5 por representación parcial. Los demás NFR y restricciones recibieron 0. El resultado es 12 de 31.\"}, \"faithfulness\": {\"score\": 4, \"reasoning\": \"CMP15 especifica transporte punto a punto, mientras que FR-019 exige cifrado, verificación de identidad y acceso restringido a participantes sin fijar la topología. La dependencia CMP12→CMP14 presupone que la detección consulta literatura de referencia en la persistencia interna. FR-028 respalda la comprobación de plagio y el filtrado por lista de bloqueo, pero deja abierto el mecanismo y el origen del corpus de comparación. La estructura principal se ajusta a C-004 y la programación de CMP16 se apoya en FR-024, FR-025 y NFR-006. La tasa cuenta los dos elementos con decisiones sin respaldo explícito entre 16 componentes y 30 relaciones, una vez por decisión.\"}, \"architectural_rationality\": {\"score\": 3, \"reasoning\": \"CMP14 concentra la persistencia relacional, el contenido no estructurado y los respaldos sin mostrar cómo se coordinan la restauración ni la expansión del corpus exigidas por NFR-006 y NFR-007. CMP07 y CMP10 separan identidad y divulgación, pero las dependencias selectivas dejan sin mostrar un punto de aplicación uniforme de roles, alcance institucional, permisos de recurso y divulgación para todas las interfaces, como exige NFR-005. La escritura CMP13→CMP14 tampoco muestra cómo se protegen las asociaciones verificadas al reprocesar datos según FR-023 y C-007. La separación de capas y el uso compartido de CMP10 por búsqueda, recomendaciones y análisis son decisiones coherentes con C-004.\"}, \"traceability\": {\"score\": 1, \"reasoning\": \"Ninguno de los identificadores asp-R001 a asp-R011 figura en el SRS. Las notas declaran que carecen de identificador de origen y repiten asp-R011 en los 16 componentes. Así, CMP14 no enlaza sus decisiones de cifrado y respaldo con NFR-004 y NFR-006, y la relación CMP08→CMP10 carece de traza a FR-026 o NFR-005. Las descripciones permiten reconstruir algunas correspondencias por su contenido, pero las trazas declaradas no permiten verificarlas.\"}, \"readability\": {\"score\": 3, \"reasoning\": \"Las 16 notas extensas y las trazas de origen repetidas dificultan seguir las 30 dependencias, especialmente alrededor de CMP14. Las etiquetas en inglés mezclan flujos de datos, consultas y disparadores programados bajo el mismo tipo de flecha. La agrupación en application, support e infrastructure y los nombres descriptivos de los componentes permiten identificar las responsabilidades principales.\"}}, \"metrics\": {\"asr_coverage\": 0.3871, \"unsupported_inference_rate\": 0.04348}}",
      "l2_raw_response": "{\n  \"scores\": {\n    \"completeness\": {\n      \"score\": 2,\n      \"reasoning\": \"Faltan los objetivos de latencia y concurrencia de NFR-001 y NFR-002, el hash de contraseñas de NFR-003, el acceso web cifrado de NFR-004 y la restauración conjunta mediante una cadena válida de NFR-006. Tampoco se representan el navegador, Vue 3.3, Django 4.2 LTS, MySQL 8.0 con soporte de clúster ni las bases académicas como sistemas externos. CMP04 muestra las etapas de disputa, pero omite la conservación de evidencia y decisiones de FR-014. CMP13 muestra la sincronización diaria, pero omite los estados de fallo y la recuperación tras reintentos de FR-024. Para la métrica ASR se ponderaron por igual los diez NFR, las siete restricciones y catorce FR seleccionados por su impacto arquitectónico. C-004 recibió 1. NFR-004 a NFR-007, NFR-009, C-003, C-006, C-007, FR-007, FR-008, FR-013, FR-014, FR-016, FR-019 y FR-021 a FR-028 recibieron 0.5 por representación parcial. Los demás NFR y restricciones recibieron 0. El resultado es 12 de 31.\"\n    },\n    \"faithfulness\": {\n      \"score\": 4,\n      \"reasoning\": \"CMP15 especifica transporte punto a punto, mientras que FR-019 exige cifrado, verificación de identidad y acceso restringido a participantes sin fijar la topología. La dependencia CMP12→CMP14 presupone que la detección consulta literatura de referencia en la persistencia interna. FR-028 respalda la comprobación de plagio y el filtrado por lista de bloqueo, pero deja abierto el mecanismo y el origen del corpus de comparación. La estructura principal se ajusta a C-004 y la programación de CMP16 se apoya en FR-024, FR-025 y NFR-006. La tasa cuenta los dos elementos con decisiones sin respaldo explícito entre 16 componentes y 30 relaciones, una vez por decisión.\"\n    },\n    \"architectural_rationality\": {\n      \"score\": 3,\n      \"reasoning\": \"CMP14 concentra la persistencia relacional, el contenido no estructurado y los respaldos sin mostrar cómo se coordinan la restauración ni la expansión del corpus exigidas por NFR-006 y NFR-007. CMP07 y CMP10 separan identidad y divulgación, pero las dependencias selectivas dejan sin mostrar un punto de aplicación uniforme de roles, alcance institucional, permisos de recurso y divulgación para todas las interfaces, como exige NFR-005. La escritura CMP13→CMP14 tampoco muestra cómo se protegen las asociaciones verificadas al reprocesar datos según FR-023 y C-007. La separación de capas y el uso compartido de CMP10 por búsqueda, recomendaciones y análisis son decisiones coherentes con C-004.\"\n    },\n    \"traceability\": {\n      \"score\": 1,\n      \"reasoning\": \"Ninguno de los identificadores asp-R001 a asp-R011 figura en el SRS. Las notas declaran que carecen de identificador de origen y repiten asp-R011 en los 16 componentes. Así, CMP14 no enlaza sus decisiones de cifrado y respaldo con NFR-004 y NFR-006, y la relación CMP08→CMP10 carece de traza a FR-026 o NFR-005. Las descripciones permiten reconstruir algunas correspondencias por su contenido, pero las trazas declaradas no permiten verificarlas.\"\n    },\n    \"readability\": {\n      \"score\": 3,\n      \"reasoning\": \"Las 16 notas extensas y las trazas de origen repetidas dificultan seguir las 30 dependencias, especialmente alrededor de CMP14. Las etiquetas en inglés mezclan flujos de datos, consultas y disparadores programados bajo el mismo tipo de flecha. La agrupación en application, support e infrastructure y los nombres descriptivos de los componentes permiten identificar las responsabilidades principales.\"\n    }\n  },\n  \"metrics\": {\n    \"asr_coverage\": 0.3871,\n    \"unsupported_inference_rate\": 0.04348\n  }\n}",
      "l2_normalized_json": "{\"scores\": {\"completeness\": {\"score\": 2, \"reasoning\": \"Faltan los objetivos de latencia y concurrencia de NFR-001 y NFR-002, el hash de contraseñas de NFR-003, el acceso web cifrado de NFR-004 y la restauración conjunta mediante una cadena válida de NFR-006. Tampoco se representan el navegador, Vue 3.3, Django 4.2 LTS, MySQL 8.0 con soporte de clúster ni las bases académicas como sistemas externos. CMP04 muestra las etapas de disputa, pero omite la conservación de evidencia y decisiones de FR-014. CMP13 muestra la sincronización diaria, pero omite los estados de fallo y la recuperación tras reintentos de FR-024. Para la métrica ASR se ponderaron por igual los diez NFR, las siete restricciones y catorce FR seleccionados por su impacto arquitectónico. C-004 recibió 1. NFR-004 a NFR-007, NFR-009, C-003, C-006, C-007, FR-007, FR-008, FR-013, FR-014, FR-016, FR-019 y FR-021 a FR-028 recibieron 0.5 por representación parcial. Los demás NFR y restricciones recibieron 0. El resultado es 12 de 31.\"}, \"faithfulness\": {\"score\": 4, \"reasoning\": \"CMP15 especifica transporte punto a punto, mientras que FR-019 exige cifrado, verificación de identidad y acceso restringido a participantes sin fijar la topología. La dependencia CMP12→CMP14 presupone que la detección consulta literatura de referencia en la persistencia interna. FR-028 respalda la comprobación de plagio y el filtrado por lista de bloqueo, pero deja abierto el mecanismo y el origen del corpus de comparación. La estructura principal se ajusta a C-004 y la programación de CMP16 se apoya en FR-024, FR-025 y NFR-006. La tasa cuenta los dos elementos con decisiones sin respaldo explícito entre 16 componentes y 30 relaciones, una vez por decisión.\"}, \"architectural_rationality\": {\"score\": 3, \"reasoning\": \"CMP14 concentra la persistencia relacional, el contenido no estructurado y los respaldos sin mostrar cómo se coordinan la restauración ni la expansión del corpus exigidas por NFR-006 y NFR-007. CMP07 y CMP10 separan identidad y divulgación, pero las dependencias selectivas dejan sin mostrar un punto de aplicación uniforme de roles, alcance institucional, permisos de recurso y divulgación para todas las interfaces, como exige NFR-005. La escritura CMP13→CMP14 tampoco muestra cómo se protegen las asociaciones verificadas al reprocesar datos según FR-023 y C-007. La separación de capas y el uso compartido de CMP10 por búsqueda, recomendaciones y análisis son decisiones coherentes con C-004.\"}, \"traceability\": {\"score\": 1, \"reasoning\": \"Ninguno de los identificadores asp-R001 a asp-R011 figura en el SRS. Las notas declaran que carecen de identificador de origen y repiten asp-R011 en los 16 componentes. Así, CMP14 no enlaza sus decisiones de cifrado y respaldo con NFR-004 y NFR-006, y la relación CMP08→CMP10 carece de traza a FR-026 o NFR-005. Las descripciones permiten reconstruir algunas correspondencias por su contenido, pero las trazas declaradas no permiten verificarlas.\"}, \"readability\": {\"score\": 3, \"reasoning\": \"Las 16 notas extensas y las trazas de origen repetidas dificultan seguir las 30 dependencias, especialmente alrededor de CMP14. Las etiquetas en inglés mezclan flujos de datos, consultas y disparadores programados bajo el mismo tipo de flecha. La agrupación en application, support e infrastructure y los nombres descriptivos de los componentes permiten identificar las responsabilidades principales.\"}}, \"metrics\": {\"asr_coverage\": 0.3871, \"unsupported_inference_rate\": 0.04348}}",
      "l2_format_repaired": false,
      "l2_error": null,
      "l2_requirement_coverage": 1.0,
      "l2_requirement_coverage_percent": 100.0,
      "l2_requirement_coverage_status": "completed",
      "l2_requirement_coverage_error": null,
      "l2_requirement_coverage_version": "reqcov-main-responsibility-v1",
      "l2_requirement_count": 11,
      "l2_covered_requirement_count": 11,
      "l2_requirement_assessments_json": "[{\"req_id\": \"asp-R001\", \"main_responsibility\": \"Account registration and authentication, scholar certification, and scholar profile management and display.\", \"covered\": 1, \"evidence\": [\"Responsabilidad declarada: Gestionar el registro con información personal básica, el inicio de sesión con credenciales, el trámite de certificación y la edición del apodo, correo y afiliación institucional de los académicos. Mostrar sus datos básicos, logros académicos y redes de colaboración.\", \"conceder permisos de académico solo tras la aprobación de la certificación por un administrador\"], \"reason\": \"The accounts and profiles component owns the account and scholar profile functions, and the identity service gates scholar permissions on administrator approval.\"}, {\"req_id\": \"asp-R002\", \"main_responsibility\": \"Multidimensional, conversational, and multilingual literature search with translation, filtering, and ranking.\", \"covered\": 1, \"evidence\": [\"component \\\"Búsqueda multilingüe de literatura\\\" as CMP08\", \"Recuperar literatura por palabras clave, disciplinas, instituciones y autores. Interpretar consultas en lenguaje natural con contexto de varios turnos, corrección semántica y correspondencia de términos entre idiomas. Devolver resultados multilingües y ofrecer traducción para literatura en chino, inglés, japonés y alemán. Filtrar y ordenar resultados por relevancia, número de citas o fecha de publicación.\"], \"reason\": \"The literature search service explicitly owns retrieval, semantic interpretation across turns and languages, translation, filtering, and ranking.\"}, {\"req_id\": \"asp-R003\", \"main_responsibility\": \"Academic discussion and collaboration through moderated comments, author questions, verified private messaging, following, annotations, and report sharing.\", \"covered\": 1, \"evidence\": [\"Gestionar comentarios en páginas de logros y publicarlos tras su revisión y aprobación. Permitir preguntas de usuarios regulares y académicos a los autores en páginas de literatura, seguimiento de académicos, anotaciones colaborativas y uso compartido de informes de análisis.\", \"CMP03 --> CMP07 : participant_identity_verification\", \"CMP03 --> CMP15 : encrypted_private_message_delivery\"], \"reason\": \"The academic interaction component owns discussion and collaboration and delegates participant verification and encrypted message delivery to dedicated components.\"}, {\"req_id\": \"asp-R004\", \"main_responsibility\": \"Multilevel achievement classification, verified scholar claims and binding, and staged claim appeals.\", \"covered\": 1, \"evidence\": [\"Construir y actualizar clasificaciones multinivel de campos académicos. Verificar la asociación entre la identidad del solicitante y el logro reclamado, vincular los logros confirmados al académico y gestionar apelaciones con revisión preliminar del sistema, revisión de expertos y revisión final de la dirección.\"], \"reason\": \"The achievement management component is explicitly responsible for classification, verifying and binding claims, and handling appeals across review stages.\"}, {\"req_id\": \"asp-R005\", \"main_responsibility\": \"Institution creation and membership applications, administrator review, and maintenance of the institution hierarchy.\", \"covered\": 1, \"evidence\": [\"Gestionar las solicitudes de incorporación y creación de instituciones, su revisión por administradores institucionales o del sistema y la actualización del árbol de tres niveles de universidades, institutos y laboratorios.\"], \"reason\": \"The institution management component owns applications, administrator review, and updates to the university, institute, and laboratory hierarchy.\"}, {\"req_id\": \"asp-R006\", \"main_responsibility\": \"Scheduled external academic data collection, preparation, incremental synchronization, and generation of research hotspot reports and influence profiles.\", \"covered\": 1, \"evidence\": [\"Recolectar periódicamente perfiles de académicos y literatura de bases de datos públicas mediante rastreadores web y API. Estandarizar, deduplicar y estructurar los datos recolectados y sincronizar a diario las actualizaciones incrementales de logros académicos.\", \"Generar periódicamente informes sobre temas de investigación emergentes y perfiles de influencia a partir de los datos académicos recopilados.\", \"CMP16 --> CMP13 : scheduled_collection_and_sync_trigger\", \"CMP16 --> CMP11 : scheduled_analysis_trigger\"], \"reason\": \"The scheduler triggers collection, synchronization, and analysis. Dedicated components own data preparation and generation of the requested analytical outputs.\"}, {\"req_id\": \"asp-R007\", \"main_responsibility\": \"Profile-based recommendations and literature presentation, with cross-disciplinary researcher recommendations triggered by repeated same-field searches.\", \"covered\": 1, \"evidence\": [\"Personalizar las recomendaciones de contenido y la presentación de literatura con datos del perfil de usuario. Detectar búsquedas repetidas en un mismo campo y recomendar investigadores prometedores de otras disciplinas cuando se activen las reglas de diversidad.\", \"CMP02 --> CMP09 : personalization_request\"], \"reason\": \"The literature discovery component calls a service that owns both profile-based personalization and the diversity rules for researcher recommendations.\"}, {\"req_id\": \"asp-R008\", \"main_responsibility\": \"Protection of academic data through institutional authorization, delayed disclosure, and encryption of private messages and sensitive stored data.\", \"covered\": 1, \"evidence\": [\"Evaluar solicitudes de acceso a logros inéditos según la autorización del administrador institucional y diferir durante tres meses la divulgación de información sensible, incluidas las clasificaciones de influencia.\", \"CMP03 --> CMP15 : encrypted_private_message_delivery\", \"Cifrar con AES-256 los datos sensibles de usuarios y logros académicos.\"], \"reason\": \"The view assigns institutional authorization and delayed release to the disclosure service, encrypted delivery to the private messaging channel, and AES-256 protection to persistence.\"}, {\"req_id\": \"asp-R009\", \"main_responsibility\": \"Persistent hybrid storage for relational and unstructured data with scheduled full and incremental backups and retention.\", \"covered\": 1, \"evidence\": [\"Persistir datos relacionales y no estructurados, incluidas las entradas bibliográficas y los registros de comportamiento de usuarios.\", \"Realizar respaldos completos diarios e incrementales cada hora y conservarlos durante 30 días.\", \"CMP16 --> CMP14 : scheduled_backup_trigger\"], \"reason\": \"The persistence component owns both data types and backup retention, and the scheduler triggers backups.\"}, {\"req_id\": \"asp-R010\", \"main_responsibility\": \"Academic misconduct detection through draft plagiarism checking and blacklist filtering.\", \"covered\": 1, \"evidence\": [\"Comprobar indicios de plagio en borradores mediante comparación con literatura de referencia y aplicar filtros basados en listas de bloqueo.\", \"CMP06 --> CMP12 : misconduct_check\"], \"reason\": \"The academic integrity review component calls a detection service explicitly responsible for draft comparison and blacklist filtering.\"}, {\"req_id\": \"asp-R011\", \"main_responsibility\": \"Separation of user-facing application logic, shared support services called by the application, and infrastructure for computing, acquisition, and persistence.\", \"covered\": 1, \"evidence\": [\"package \\\"application\\\" as CAPA_1 {\\ncomponent \\\"Cuentas y perfiles académicos\\\" as CMP01\\ncomponent \\\"Consulta y descubrimiento de literatura\\\" as CMP02\", \"package \\\"support\\\" as CAPA_3 {\\ncomponent \\\"Identidad y permisos\\\" as CMP07\\ncomponent \\\"Búsqueda multilingüe de literatura\\\" as CMP08\", \"package \\\"infrastructure\\\" as CAPA_2 {\\ncomponent \\\"Adquisición y preparación de datos académicos\\\" as CMP13\\ncomponent \\\"Persistencia híbrida y respaldos\\\" as CMP14\\ncomponent \\\"Canal de mensajería privada\\\" as CMP15\\ncomponent \\\"Ejecución de procesos periódicos\\\" as CMP16\\n}\", \"CMP01 --> CMP07 : authentication_and_scholar_permissions\", \"CMP02 --> CMP08 : literature_search\"], \"reason\": \"The three packages separate business functions, shared services, and infrastructure responsibilities. Application components explicitly call support services, while infrastructure contains scheduled execution, acquisition, and persistence.\"}]",
      "l2_requirement_coverage_raw_response": "{\n  \"requirement_assessments\": [\n    {\n      \"req_id\": \"asp-R001\",\n      \"main_responsibility\": \"Account registration and authentication, scholar certification, and scholar profile management and display.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Responsabilidad declarada: Gestionar el registro con información personal básica, el inicio de sesión con credenciales, el trámite de certificación y la edición del apodo, correo y afiliación institucional de los académicos. Mostrar sus datos básicos, logros académicos y redes de colaboración.\",\n        \"conceder permisos de académico solo tras la aprobación de la certificación por un administrador\"\n      ],\n      \"reason\": \"The accounts and profiles component owns the account and scholar profile functions, and the identity service gates scholar permissions on administrator approval.\"\n    },\n    {\n      \"req_id\": \"asp-R002\",\n      \"main_responsibility\": \"Multidimensional, conversational, and multilingual literature search with translation, filtering, and ranking.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"Búsqueda multilingüe de literatura\\\" as CMP08\",\n        \"Recuperar literatura por palabras clave, disciplinas, instituciones y autores. Interpretar consultas en lenguaje natural con contexto de varios turnos, corrección semántica y correspondencia de términos entre idiomas. Devolver resultados multilingües y ofrecer traducción para literatura en chino, inglés, japonés y alemán. Filtrar y ordenar resultados por relevancia, número de citas o fecha de publicación.\"\n      ],\n      \"reason\": \"The literature search service explicitly owns retrieval, semantic interpretation across turns and languages, translation, filtering, and ranking.\"\n    },\n    {\n      \"req_id\": \"asp-R003\",\n      \"main_responsibility\": \"Academic discussion and collaboration through moderated comments, author questions, verified private messaging, following, annotations, and report sharing.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Gestionar comentarios en páginas de logros y publicarlos tras su revisión y aprobación. Permitir preguntas de usuarios regulares y académicos a los autores en páginas de literatura, seguimiento de académicos, anotaciones colaborativas y uso compartido de informes de análisis.\",\n        \"CMP03 --> CMP07 : participant_identity_verification\",\n        \"CMP03 --> CMP15 : encrypted_private_message_delivery\"\n      ],\n      \"reason\": \"The academic interaction component owns discussion and collaboration and delegates participant verification and encrypted message delivery to dedicated components.\"\n    },\n    {\n      \"req_id\": \"asp-R004\",\n      \"main_responsibility\": \"Multilevel achievement classification, verified scholar claims and binding, and staged claim appeals.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Construir y actualizar clasificaciones multinivel de campos académicos. Verificar la asociación entre la identidad del solicitante y el logro reclamado, vincular los logros confirmados al académico y gestionar apelaciones con revisión preliminar del sistema, revisión de expertos y revisión final de la dirección.\"\n      ],\n      \"reason\": \"The achievement management component is explicitly responsible for classification, verifying and binding claims, and handling appeals across review stages.\"\n    },\n    {\n      \"req_id\": \"asp-R005\",\n      \"main_responsibility\": \"Institution creation and membership applications, administrator review, and maintenance of the institution hierarchy.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Gestionar las solicitudes de incorporación y creación de instituciones, su revisión por administradores institucionales o del sistema y la actualización del árbol de tres niveles de universidades, institutos y laboratorios.\"\n      ],\n      \"reason\": \"The institution management component owns applications, administrator review, and updates to the university, institute, and laboratory hierarchy.\"\n    },\n    {\n      \"req_id\": \"asp-R006\",\n      \"main_responsibility\": \"Scheduled external academic data collection, preparation, incremental synchronization, and generation of research hotspot reports and influence profiles.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Recolectar periódicamente perfiles de académicos y literatura de bases de datos públicas mediante rastreadores web y API. Estandarizar, deduplicar y estructurar los datos recolectados y sincronizar a diario las actualizaciones incrementales de logros académicos.\",\n        \"Generar periódicamente informes sobre temas de investigación emergentes y perfiles de influencia a partir de los datos académicos recopilados.\",\n        \"CMP16 --> CMP13 : scheduled_collection_and_sync_trigger\",\n        \"CMP16 --> CMP11 : scheduled_analysis_trigger\"\n      ],\n      \"reason\": \"The scheduler triggers collection, synchronization, and analysis. Dedicated components own data preparation and generation of the requested analytical outputs.\"\n    },\n    {\n      \"req_id\": \"asp-R007\",\n      \"main_responsibility\": \"Profile-based recommendations and literature presentation, with cross-disciplinary researcher recommendations triggered by repeated same-field searches.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Personalizar las recomendaciones de contenido y la presentación de literatura con datos del perfil de usuario. Detectar búsquedas repetidas en un mismo campo y recomendar investigadores prometedores de otras disciplinas cuando se activen las reglas de diversidad.\",\n        \"CMP02 --> CMP09 : personalization_request\"\n      ],\n      \"reason\": \"The literature discovery component calls a service that owns both profile-based personalization and the diversity rules for researcher recommendations.\"\n    },\n    {\n      \"req_id\": \"asp-R008\",\n      \"main_responsibility\": \"Protection of academic data through institutional authorization, delayed disclosure, and encryption of private messages and sensitive stored data.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Evaluar solicitudes de acceso a logros inéditos según la autorización del administrador institucional y diferir durante tres meses la divulgación de información sensible, incluidas las clasificaciones de influencia.\",\n        \"CMP03 --> CMP15 : encrypted_private_message_delivery\",\n        \"Cifrar con AES-256 los datos sensibles de usuarios y logros académicos.\"\n      ],\n      \"reason\": \"The view assigns institutional authorization and delayed release to the disclosure service, encrypted delivery to the private messaging channel, and AES-256 protection to persistence.\"\n    },\n    {\n      \"req_id\": \"asp-R009\",\n      \"main_responsibility\": \"Persistent hybrid storage for relational and unstructured data with scheduled full and incremental backups and retention.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Persistir datos relacionales y no estructurados, incluidas las entradas bibliográficas y los registros de comportamiento de usuarios.\",\n        \"Realizar respaldos completos diarios e incrementales cada hora y conservarlos durante 30 días.\",\n        \"CMP16 --> CMP14 : scheduled_backup_trigger\"\n      ],\n      \"reason\": \"The persistence component owns both data types and backup retention, and the scheduler triggers backups.\"\n    },\n    {\n      \"req_id\": \"asp-R010\",\n      \"main_responsibility\": \"Academic misconduct detection through draft plagiarism checking and blacklist filtering.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Comprobar indicios de plagio en borradores mediante comparación con literatura de referencia y aplicar filtros basados en listas de bloqueo.\",\n        \"CMP06 --> CMP12 : misconduct_check\"\n      ],\n      \"reason\": \"The academic integrity review component calls a detection service explicitly responsible for draft comparison and blacklist filtering.\"\n    },\n    {\n      \"req_id\": \"asp-R011\",\n      \"main_responsibility\": \"Separation of user-facing application logic, shared support services called by the application, and infrastructure for computing, acquisition, and persistence.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"package \\\"application\\\" as CAPA_1 {\\ncomponent \\\"Cuentas y perfiles académicos\\\" as CMP01\\ncomponent \\\"Consulta y descubrimiento de literatura\\\" as CMP02\",\n        \"package \\\"support\\\" as CAPA_3 {\\ncomponent \\\"Identidad y permisos\\\" as CMP07\\ncomponent \\\"Búsqueda multilingüe de literatura\\\" as CMP08\",\n        \"package \\\"infrastructure\\\" as CAPA_2 {\\ncomponent \\\"Adquisición y preparación de datos académicos\\\" as CMP13\\ncomponent \\\"Persistencia híbrida y respaldos\\\" as CMP14\\ncomponent \\\"Canal de mensajería privada\\\" as CMP15\\ncomponent \\\"Ejecución de procesos periódicos\\\" as CMP16\\n}\",\n        \"CMP01 --> CMP07 : authentication_and_scholar_permissions\",\n        \"CMP02 --> CMP08 : literature_search\"\n      ],\n      \"reason\": \"The three packages separate business functions, shared services, and infrastructure responsibilities. Application components explicitly call support services, while infrastructure contains scheduled execution, acquisition, and persistence.\"\n    }\n  ]\n}",
      "l2_input_signature": "1c89a09e8a55a5450102d6f8f5a09fbfe34b891ed68b476b9f38d8e9328b00ff",
      "judge_metadata": {
        "transport": "codex-cli",
        "auth": "chatgpt",
        "model": "gpt-6.2-sol",
        "reasoning_effort": "medium"
      }
    }
  },
  "hashes": {
    "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/R2ABench/Dataset/E-R2A/Python/asp/req_final.jsonl": "681adf82534eb20d1e5da4bc467495d77971b1343b77ed08edb255c5cbe60b76",
    "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/R2ABench/Dataset/E-R2A/Python/asp/AD/ad.puml": "bac1c0eba3780568aa69be42178258b262f1d9d5fb238fcae4890efc17ba6a3f",
    "experimentos/contexto_jsonl_codex_v1/salidas/Python/asp/3_modelo_validado.json": "2f655ea4a194052d283806e16df5ce83d299cd3b6756c7725ccee793e249ce18",
    "experimentos/contexto_jsonl_codex_v1/salidas/Python/asp/4_codigo_final.puml": "29f47c9865469cf6b043cd96bcbaed41e8ffbac0e6b7f1c50aa382e4927e5df2",
    "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/R2ABench/Dataset/E-R2A/Python/asp/checked_srs.md": "d98894bda70394d5f39eea1c2dc9d708cc4347f62e11328edb7c19d27730c9a3"
  }
}
```


## Tabla comparativa

| # | Lenguaje | Proyecto | Estado operativo | \|R\| entrada | \|R_A\| | \|C\| | \|K\| | Cobertura(R_A) | Revisión estructural | Render SVG | Nodos GT | Relaciones GT | \|C\|/Nodos GT | \|K\|/Rel. GT |
|---:|---|---|---|---:|---:|---:|---:|---:|:---:|:---:|---:|---:|---:|---:|
| 1 | Python | asp | F3 aceptado | 11 | 11 | 16 | 30 | 100.0 % | Conforme | Satisfactorio | 24 | 28 | 0.67 | 1.07 |
| | | **Promedio** | | 11 | 11 | 16 | 30 | 100.0 % | | | 24 | 28 | 0.67 | 1.07 |

## Evaluación R2ABench

L1 jerárquico usa proporciones de 0 a 1. Las cinco dimensiones de L2 usan escala de 1 a 5. ReqCov se informa en porcentaje.

| Proyecto | L1 | Precisión | Recall | F1 | L2 | Completitud | Fidelidad al SRS | Racionalidad | Trazabilidad | Legibilidad | ReqCov % |
|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|
| Python/asp | passed | 0.296 | 0.154 | 0.203 | passed | 2 | 4 | 3 | 1 | 3 | 100.0 |

## Estadísticas descriptivas

| Métrica | n | Media | Mediana | Mín. | Máx. |
|---|---:|---:|---:|---:|---:|
| \|R_A\| (requisitos del modelo) | 1 | 11.0 | 11.0 | 11.0 | 11.0 |
| \|C\| (componentes generados) | 1 | 16.0 | 16.0 | 16.0 | 16.0 |
| \|K\| (conectores generados) | 1 | 30.0 | 30.0 | 30.0 | 30.0 |
| Cobertura(R_A) % | 1 | 100.0 | 100.0 | 100.0 | 100.0 |
| Nodos GT | 1 | 24.0 | 24.0 | 24.0 | 24.0 |
| Relaciones GT | 1 | 28.0 | 28.0 | 28.0 | 28.0 |
| \|C\| / Nodos GT | 1 | 0.67 | 0.67 | 0.67 | 0.67 |
| \|K\| / Relaciones GT | 1 | 1.07 | 1.07 | 1.07 | 1.07 |

## Desglose del Ground Truth (`AD/ad.puml`)

| Proyecto | `rectangle` | `component` | `database` | `package` | `node` | `interface` | **Nodos** | `-->` | `..>` | `--` | `..` | **Relaciones** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| asp | 7 | 14 | 3 | 0 | 0 | 0 | **24** | 28 | 0 | 0 | 0 | **28** |
| **Promedio** | 7.0 | 14.0 | 3.0 | 0.0 | 0.0 | 0.0 | 24.0 | 28.0 | 0.0 | 0.0 | 0.0 | 28.0 |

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
