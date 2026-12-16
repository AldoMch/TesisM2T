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
| Python/modelevolution | passed | passed | passed | passed | passed | passed | passed | passed | passed |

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

#### Python/modelevolution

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
      "CMP_09": "CMP09"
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
        "/tmp/tesis_m2t_rvyrurf_/candidate.puml"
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
      "duration_seconds": 1.1978705410001567
    },
    "render": {
      "command": [
        "/usr/bin/plantuml",
        "-charset",
        "UTF-8",
        "-tsvg",
        "/tmp/tesis_m2t_rvyrurf_/candidate.puml"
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
      "duration_seconds": 3.3275310410008387,
      "artifact_sha256": "d8b99080ad76b4607914895a4684c779340a6f8e130deecde5c2b4ed90bf0e59",
      "artifact": "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/fase5/resultados/contexto_jsonl_codex_e_r2a/proyectos/Python/modelevolution/evidencias_fase5/Python_modelevolution_2026-12-01_19-44-05_071427.svg"
    }
  },
  "l1": {
    "status": "passed",
    "metric_variant": "l1-hierarchy-offline-v1",
    "metrics": {
      "l1_metric_version": "l1-hierarchy-offline-v1",
      "l1_status": "completed",
      "l1_reference_node_count": 10,
      "l1_predicted_node_count": 9,
      "l1_reference_edge_count": 10,
      "l1_predicted_edge_count": 17,
      "l1_node_coverage": 0.3,
      "l1_gen_precision": 0.444444,
      "l1_edge_precision": 0.0,
      "l1_edge_recall": 0.0,
      "l1_edge_f1": 0.0,
      "l1_boundary_accuracy": 0.75,
      "l1_matched_group_count": 4,
      "l1_structural_similarity": 22.0,
      "l1_structural_discrepancy": 39,
      "l1_structural_denominator": 50,
      "l1_unmatched_reference_node_count": 6,
      "l1_unmatched_predicted_node_count": 5,
      "l1_matched_node_count": 4,
      "l1_layer_disagreement_count": 1,
      "l1_unmatched_reference_edge_count": 10,
      "l1_unmatched_predicted_edge_count": 17,
      "l1_comparable_reference_edge_count": 10,
      "l1_comparable_predicted_edge_count": 17,
      "l1_covered_reference_edge_count": 0,
      "l1_supported_predicted_edge_count": 0,
      "l1_excluded_internal_reference_edge_count": 0,
      "l1_excluded_internal_predicted_edge_count": 0,
      "l1_reference_grouping_node_count": 4,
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
      "l1_reference_graph_node_count": 14,
      "l1_reference_unanchored_edge_count": 10,
      "l1_reference_included_container_edge_count": 0,
      "l1_predicted_graph_node_count": 14,
      "l1_predicted_unanchored_edge_count": 17,
      "l1_predicted_included_container_edge_count": 0,
      "l1_god_ratio": 0.0
    },
    "edge_audit": {
      "precision": 0.0,
      "recall": 0.0,
      "f1": 0.0,
      "reference_edges": [
        [
          "Backend Layer::Flask: Backend Framework",
          "Backend Layer::Netron: Model Conversion & Parsing"
        ],
        [
          "Backend Layer::Flask: Backend Framework",
          "Backend Layer::SQLAlchemy: ORM Framework"
        ],
        [
          "Backend Layer::Flask: Backend Framework",
          "Storage / Database Layer::Neo4j: Graph Database"
        ],
        [
          "Backend Layer::SQLAlchemy: ORM Framework",
          "Storage / Database Layer::MySQL: Relational Database"
        ],
        [
          "Data Presentation Layer::Netron: Graph Representation Language",
          "Backend Layer::Flask: Backend Framework"
        ],
        [
          "Data Presentation Layer::RESTful API Design",
          "Backend Layer::Flask: Backend Framework"
        ],
        [
          "Frontend Layer::Netron: Node Drawing Features",
          "Data Presentation Layer::Netron: Graph Representation Language"
        ],
        [
          "Frontend Layer::React Framework",
          "Data Presentation Layer::RESTful API Design"
        ],
        [
          "Frontend Layer::React Framework",
          "Frontend Layer::Netron: Node Drawing Features"
        ],
        [
          "Frontend Layer::React Framework",
          "Frontend Layer::React-Router: Page Navigation"
        ]
      ],
      "predicted_edges": [
        [
          "business::Servicio de cuentas y permisos",
          "data::Repositorio de cuentas y modelos en MySQL"
        ],
        [
          "business::Servicio de cuentas y permisos",
          "security::Autenticación y control de acceso"
        ],
        [
          "business::Servicio de cuentas y permisos",
          "security::Protección de datos en tránsito"
        ],
        [
          "business::Servicio de evolución de modelos",
          "algorithm::Módulo de soporte algorítmico"
        ],
        [
          "business::Servicio de evolución de modelos",
          "data::Repositorio de evolución en Neo4j"
        ],
        [
          "business::Servicio de evolución de modelos",
          "security::Autenticación y control de acceso"
        ],
        [
          "business::Servicio de evolución de modelos",
          "security::Protección de datos en tránsito"
        ],
        [
          "business::Servicio de modelos",
          "data::Repositorio de cuentas y modelos en MySQL"
        ],
        [
          "business::Servicio de modelos",
          "security::Autenticación y control de acceso"
        ],
        [
          "business::Servicio de modelos",
          "security::Protección de datos en tránsito"
        ],
        [
          "presentation::Interfaz web",
          "business::Servicio de cuentas y permisos"
        ],
        [
          "presentation::Interfaz web",
          "business::Servicio de evolución de modelos"
        ],
        [
          "presentation::Interfaz web",
          "business::Servicio de modelos"
        ],
        [
          "presentation::Interfaz web",
          "security::Autenticación y control de acceso"
        ],
        [
          "presentation::Interfaz web",
          "security::Protección de datos en tránsito"
        ],
        [
          "security::Autenticación y control de acceso",
          "data::Repositorio de cuentas y modelos en MySQL"
        ],
        [
          "security::Autenticación y control de acceso",
          "security::Protección de datos en tránsito"
        ]
      ],
      "covered_reference_edges": [],
      "supported_predicted_edges": [],
      "unmatched_reference_edges": [
        [
          "Backend Layer::Flask: Backend Framework",
          "Backend Layer::Netron: Model Conversion & Parsing"
        ],
        [
          "Backend Layer::Flask: Backend Framework",
          "Backend Layer::SQLAlchemy: ORM Framework"
        ],
        [
          "Backend Layer::Flask: Backend Framework",
          "Storage / Database Layer::Neo4j: Graph Database"
        ],
        [
          "Backend Layer::SQLAlchemy: ORM Framework",
          "Storage / Database Layer::MySQL: Relational Database"
        ],
        [
          "Data Presentation Layer::Netron: Graph Representation Language",
          "Backend Layer::Flask: Backend Framework"
        ],
        [
          "Data Presentation Layer::RESTful API Design",
          "Backend Layer::Flask: Backend Framework"
        ],
        [
          "Frontend Layer::Netron: Node Drawing Features",
          "Data Presentation Layer::Netron: Graph Representation Language"
        ],
        [
          "Frontend Layer::React Framework",
          "Data Presentation Layer::RESTful API Design"
        ],
        [
          "Frontend Layer::React Framework",
          "Frontend Layer::Netron: Node Drawing Features"
        ],
        [
          "Frontend Layer::React Framework",
          "Frontend Layer::React-Router: Page Navigation"
        ]
      ],
      "unmatched_predicted_edges": [
        [
          "business::Servicio de cuentas y permisos",
          "data::Repositorio de cuentas y modelos en MySQL"
        ],
        [
          "business::Servicio de cuentas y permisos",
          "security::Autenticación y control de acceso"
        ],
        [
          "business::Servicio de cuentas y permisos",
          "security::Protección de datos en tránsito"
        ],
        [
          "business::Servicio de evolución de modelos",
          "algorithm::Módulo de soporte algorítmico"
        ],
        [
          "business::Servicio de evolución de modelos",
          "data::Repositorio de evolución en Neo4j"
        ],
        [
          "business::Servicio de evolución de modelos",
          "security::Autenticación y control de acceso"
        ],
        [
          "business::Servicio de evolución de modelos",
          "security::Protección de datos en tránsito"
        ],
        [
          "business::Servicio de modelos",
          "data::Repositorio de cuentas y modelos en MySQL"
        ],
        [
          "business::Servicio de modelos",
          "security::Autenticación y control de acceso"
        ],
        [
          "business::Servicio de modelos",
          "security::Protección de datos en tránsito"
        ],
        [
          "presentation::Interfaz web",
          "business::Servicio de cuentas y permisos"
        ],
        [
          "presentation::Interfaz web",
          "business::Servicio de evolución de modelos"
        ],
        [
          "presentation::Interfaz web",
          "business::Servicio de modelos"
        ],
        [
          "presentation::Interfaz web",
          "security::Autenticación y control de acceso"
        ],
        [
          "presentation::Interfaz web",
          "security::Protección de datos en tránsito"
        ],
        [
          "security::Autenticación y control de acceso",
          "data::Repositorio de cuentas y modelos en MySQL"
        ],
        [
          "security::Autenticación y control de acceso",
          "security::Protección de datos en tránsito"
        ]
      ],
      "internal_reference_edges": [],
      "internal_predicted_edges": [],
      "reference_witnesses": [],
      "predicted_witnesses": [],
      "reference_endpoint_anchors": {
        "Backend Layer::Flask: Backend Framework": [],
        "Backend Layer::Netron: Model Conversion & Parsing": [
          0
        ],
        "Backend Layer::SQLAlchemy: ORM Framework": [],
        "Data Presentation Layer::Netron: Graph Representation Language": [],
        "Data Presentation Layer::RESTful API Design": [],
        "Frontend Layer::Netron: Node Drawing Features": [],
        "Frontend Layer::React Framework": [
          1
        ],
        "Frontend Layer::React-Router: Page Navigation": [],
        "Global::Backend Layer": [
          0
        ],
        "Global::Data Presentation Layer": [],
        "Global::Frontend Layer": [
          1
        ],
        "Global::Storage / Database Layer": [
          2,
          3
        ],
        "Storage / Database Layer::MySQL: Relational Database": [
          2
        ],
        "Storage / Database Layer::Neo4j: Graph Database": [
          3
        ]
      },
      "predicted_endpoint_anchors": {
        "Global::algorithm": [
          0
        ],
        "Global::business": [],
        "Global::data": [
          2,
          3
        ],
        "Global::presentation": [
          1
        ],
        "Global::security": [],
        "algorithm::Módulo de soporte algorítmico": [
          0
        ],
        "business::Servicio de cuentas y permisos": [],
        "business::Servicio de evolución de modelos": [],
        "business::Servicio de modelos": [],
        "data::Repositorio de cuentas y modelos en MySQL": [
          2
        ],
        "data::Repositorio de evolución en Neo4j": [
          3
        ],
        "presentation::Interfaz web": [
          1
        ],
        "security::Autenticación y control de acceso": [],
        "security::Protección de datos en tránsito": []
      },
      "reference_unanchored_edges": [
        [
          "Backend Layer::Flask: Backend Framework",
          "Backend Layer::Netron: Model Conversion & Parsing"
        ],
        [
          "Backend Layer::Flask: Backend Framework",
          "Backend Layer::SQLAlchemy: ORM Framework"
        ],
        [
          "Backend Layer::Flask: Backend Framework",
          "Storage / Database Layer::Neo4j: Graph Database"
        ],
        [
          "Backend Layer::SQLAlchemy: ORM Framework",
          "Storage / Database Layer::MySQL: Relational Database"
        ],
        [
          "Data Presentation Layer::Netron: Graph Representation Language",
          "Backend Layer::Flask: Backend Framework"
        ],
        [
          "Data Presentation Layer::RESTful API Design",
          "Backend Layer::Flask: Backend Framework"
        ],
        [
          "Frontend Layer::Netron: Node Drawing Features",
          "Data Presentation Layer::Netron: Graph Representation Language"
        ],
        [
          "Frontend Layer::React Framework",
          "Data Presentation Layer::RESTful API Design"
        ],
        [
          "Frontend Layer::React Framework",
          "Frontend Layer::Netron: Node Drawing Features"
        ],
        [
          "Frontend Layer::React Framework",
          "Frontend Layer::React-Router: Page Navigation"
        ]
      ],
      "predicted_unanchored_edges": [
        [
          "business::Servicio de cuentas y permisos",
          "data::Repositorio de cuentas y modelos en MySQL"
        ],
        [
          "business::Servicio de cuentas y permisos",
          "security::Autenticación y control de acceso"
        ],
        [
          "business::Servicio de cuentas y permisos",
          "security::Protección de datos en tránsito"
        ],
        [
          "business::Servicio de evolución de modelos",
          "algorithm::Módulo de soporte algorítmico"
        ],
        [
          "business::Servicio de evolución de modelos",
          "data::Repositorio de evolución en Neo4j"
        ],
        [
          "business::Servicio de evolución de modelos",
          "security::Autenticación y control de acceso"
        ],
        [
          "business::Servicio de evolución de modelos",
          "security::Protección de datos en tránsito"
        ],
        [
          "business::Servicio de modelos",
          "data::Repositorio de cuentas y modelos en MySQL"
        ],
        [
          "business::Servicio de modelos",
          "security::Autenticación y control de acceso"
        ],
        [
          "business::Servicio de modelos",
          "security::Protección de datos en tránsito"
        ],
        [
          "presentation::Interfaz web",
          "business::Servicio de cuentas y permisos"
        ],
        [
          "presentation::Interfaz web",
          "business::Servicio de evolución de modelos"
        ],
        [
          "presentation::Interfaz web",
          "business::Servicio de modelos"
        ],
        [
          "presentation::Interfaz web",
          "security::Autenticación y control de acceso"
        ],
        [
          "presentation::Interfaz web",
          "security::Protección de datos en tránsito"
        ],
        [
          "security::Autenticación y control de acceso",
          "data::Repositorio de cuentas y modelos en MySQL"
        ],
        [
          "security::Autenticación y control de acceso",
          "security::Protección de datos en tránsito"
        ]
      ]
    },
    "alignment_source": "judge",
    "alignment_file": "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/fase5/resultados/contexto_jsonl_codex_e_r2a/proyectos/Python/modelevolution/evidencias_benchmark/l1-f47c32c77be6ea5cfa74db1e09d14e07ae5a0bd2d94ecc1d3bc20d42dbe89505.json",
    "alignment_provenance": {
      "fingerprint": "993524773e4e6a7b523bd17a88c6276611834ac14bc76022100d5dd2f1700deb",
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
    "alignment_data_sha256": "1880947b002b8dfbc2f0e72fd9b1ae0fb7a6ce9bfb8d8c150a4efde2665cda53"
  },
  "l2": {
    "status": "passed",
    "model": "gpt-6.2-sol",
    "source": "judge",
    "evidence_file": "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/fase5/resultados/contexto_jsonl_codex_e_r2a/proyectos/Python/modelevolution/evidencias_benchmark/l2-348082a40e4d60e4f3954b038dae7b5477c93ff75d42634405283fee14e92056.json",
    "metrics": {
      "l2_status": "completed",
      "l2_completeness_score": 2,
      "l2_completeness_reasoning": "El diagrama omite los objetivos de concurrencia, capacidad y latencia de NFR-001 a NFR-004, la disponibilidad y recuperación de NFR-005 a NFR-007 y la consistencia ante ediciones simultáneas de NFR-008. CMP03 menciona la autorización de borrado, pero CMP04 no asume la eliminación de modelos de FR-015 y el diagrama no explicita la regla de NFR-014 para modelos aprobados. Faltan las interfaces de Python y browser Console de C-006, los protocolos de C-007 y el consentimiento de NFR-017. Sí aparecen los tres módulos principales, las dos bases de datos y los flujos centrales de búsqueda, contribución y visualización.",
      "l2_faithfulness_score": 3,
      "l2_faithfulness_reasoning": "Los cinco enlaces hacia CMP09 convierten la protección de los intercambios en dependencias directas de un componente común. NFR-011 y C-010 exigen protección de datos, pero no sustentan esa estructura. AD-003 exige un módulo de soporte algorítmico y FR-009 y FR-010 exigen topologías, pero ninguna fuente asigna su preparación específicamente a CMP06. CMP05 también declara crear y eliminar relaciones de reutilización de capas, mientras que FR-018 especifica su modificación y FR-016 y FR-017 se refieren a relaciones de evolución entre modelos. La arquitectura navegador-servidor y el uso de MySQL y Neo4j sí tienen respaldo explícito.",
      "l2_architectural_rationality_score": 3,
      "l2_architectural_rationality_reasoning": "CMP09 se presenta como dependencia de cinco consumidores, pero el diagrama no sitúa TLS en los enlaces navegador–servidor, entre módulos o hacia los repositorios, pese a NFR-011 y C-010. CMP04 y CMP05 separan las escrituras en MySQL y Neo4j sin mostrar cómo se preserva la coherencia entre modelos y relaciones durante cambios concurrentes, como exige NFR-008, ni dónde se aplica la restricción sobre modelos aprobados de NFR-014. La división entre cuentas, modelos, evolución y autorización da una estructura lógica a los flujos principales.",
      "l2_traceability_score": 2,
      "l2_traceability_reasoning": "Los identificadores modelevolution-R001 a modelevolution-R009 y modelevolution-R013 carecen de definición en el extracto. Las referencias a FR, NFR, DR, AD y C sí existen, pero se agrupan con poca precisión y ninguna flecha lleva una traza propia. Por ejemplo, FR-009 y FR-010 respaldan la salida topológica de CMP06 sin justificar que ese módulo la prepare. Las trazas de CMP07 y CMP08 omiten DR-012 y C-008, que son las referencias directas a las bases de datos y su política de seguridad.",
      "l2_readability_score": 3,
      "l2_readability_reasoning": "Las notas repiten listas extensas de fuentes y obligan a buscar entre varios grupos para comprobar una sola responsabilidad. Las cinco flechas convergentes en CMP09 dificultan distinguir un intercambio real de una dependencia lógica de seguridad. Los paquetes business y security tampoco muestran un límite explícito del back end. Los nombres de componentes y las etiquetas de las demás dependencias permiten seguir los flujos principales.",
      "l2_asr_coverage": 0.3621,
      "l2_unsupported_inference_rate": 0.2692,
      "l2_raw_json": "{\"scores\": {\"completeness\": {\"score\": 2, \"reasoning\": \"El diagrama omite los objetivos de concurrencia, capacidad y latencia de NFR-001 a NFR-004, la disponibilidad y recuperación de NFR-005 a NFR-007 y la consistencia ante ediciones simultáneas de NFR-008. CMP03 menciona la autorización de borrado, pero CMP04 no asume la eliminación de modelos de FR-015 y el diagrama no explicita la regla de NFR-014 para modelos aprobados. Faltan las interfaces de Python y browser Console de C-006, los protocolos de C-007 y el consentimiento de NFR-017. Sí aparecen los tres módulos principales, las dos bases de datos y los flujos centrales de búsqueda, contribución y visualización.\"}, \"faithfulness\": {\"score\": 3, \"reasoning\": \"Los cinco enlaces hacia CMP09 convierten la protección de los intercambios en dependencias directas de un componente común. NFR-011 y C-010 exigen protección de datos, pero no sustentan esa estructura. AD-003 exige un módulo de soporte algorítmico y FR-009 y FR-010 exigen topologías, pero ninguna fuente asigna su preparación específicamente a CMP06. CMP05 también declara crear y eliminar relaciones de reutilización de capas, mientras que FR-018 especifica su modificación y FR-016 y FR-017 se refieren a relaciones de evolución entre modelos. La arquitectura navegador-servidor y el uso de MySQL y Neo4j sí tienen respaldo explícito.\"}, \"architectural_rationality\": {\"score\": 3, \"reasoning\": \"CMP09 se presenta como dependencia de cinco consumidores, pero el diagrama no sitúa TLS en los enlaces navegador–servidor, entre módulos o hacia los repositorios, pese a NFR-011 y C-010. CMP04 y CMP05 separan las escrituras en MySQL y Neo4j sin mostrar cómo se preserva la coherencia entre modelos y relaciones durante cambios concurrentes, como exige NFR-008, ni dónde se aplica la restricción sobre modelos aprobados de NFR-014. La división entre cuentas, modelos, evolución y autorización da una estructura lógica a los flujos principales.\"}, \"traceability\": {\"score\": 2, \"reasoning\": \"Los identificadores modelevolution-R001 a modelevolution-R009 y modelevolution-R013 carecen de definición en el extracto. Las referencias a FR, NFR, DR, AD y C sí existen, pero se agrupan con poca precisión y ninguna flecha lleva una traza propia. Por ejemplo, FR-009 y FR-010 respaldan la salida topológica de CMP06 sin justificar que ese módulo la prepare. Las trazas de CMP07 y CMP08 omiten DR-012 y C-008, que son las referencias directas a las bases de datos y su política de seguridad.\"}, \"readability\": {\"score\": 3, \"reasoning\": \"Las notas repiten listas extensas de fuentes y obligan a buscar entre varios grupos para comprobar una sola responsabilidad. Las cinco flechas convergentes en CMP09 dificultan distinguir un intercambio real de una dependencia lógica de seguridad. Los paquetes business y security tampoco muestran un límite explícito del back end. Los nombres de componentes y las etiquetas de las demás dependencias permiten seguir los flujos principales.\"}}, \"metrics\": {\"asr_coverage\": 0.3621, \"unsupported_inference_rate\": 0.2692}}",
      "l2_raw_response": "{\n  \"scores\": {\n    \"completeness\": {\n      \"score\": 2,\n      \"reasoning\": \"El diagrama omite los objetivos de concurrencia, capacidad y latencia de NFR-001 a NFR-004, la disponibilidad y recuperación de NFR-005 a NFR-007 y la consistencia ante ediciones simultáneas de NFR-008. CMP03 menciona la autorización de borrado, pero CMP04 no asume la eliminación de modelos de FR-015 y el diagrama no explicita la regla de NFR-014 para modelos aprobados. Faltan las interfaces de Python y browser Console de C-006, los protocolos de C-007 y el consentimiento de NFR-017. Sí aparecen los tres módulos principales, las dos bases de datos y los flujos centrales de búsqueda, contribución y visualización.\"\n    },\n    \"faithfulness\": {\n      \"score\": 3,\n      \"reasoning\": \"Los cinco enlaces hacia CMP09 convierten la protección de los intercambios en dependencias directas de un componente común. NFR-011 y C-010 exigen protección de datos, pero no sustentan esa estructura. AD-003 exige un módulo de soporte algorítmico y FR-009 y FR-010 exigen topologías, pero ninguna fuente asigna su preparación específicamente a CMP06. CMP05 también declara crear y eliminar relaciones de reutilización de capas, mientras que FR-018 especifica su modificación y FR-016 y FR-017 se refieren a relaciones de evolución entre modelos. La arquitectura navegador-servidor y el uso de MySQL y Neo4j sí tienen respaldo explícito.\"\n    },\n    \"architectural_rationality\": {\n      \"score\": 3,\n      \"reasoning\": \"CMP09 se presenta como dependencia de cinco consumidores, pero el diagrama no sitúa TLS en los enlaces navegador–servidor, entre módulos o hacia los repositorios, pese a NFR-011 y C-010. CMP04 y CMP05 separan las escrituras en MySQL y Neo4j sin mostrar cómo se preserva la coherencia entre modelos y relaciones durante cambios concurrentes, como exige NFR-008, ni dónde se aplica la restricción sobre modelos aprobados de NFR-014. La división entre cuentas, modelos, evolución y autorización da una estructura lógica a los flujos principales.\"\n    },\n    \"traceability\": {\n      \"score\": 2,\n      \"reasoning\": \"Los identificadores modelevolution-R001 a modelevolution-R009 y modelevolution-R013 carecen de definición en el extracto. Las referencias a FR, NFR, DR, AD y C sí existen, pero se agrupan con poca precisión y ninguna flecha lleva una traza propia. Por ejemplo, FR-009 y FR-010 respaldan la salida topológica de CMP06 sin justificar que ese módulo la prepare. Las trazas de CMP07 y CMP08 omiten DR-012 y C-008, que son las referencias directas a las bases de datos y su política de seguridad.\"\n    },\n    \"readability\": {\n      \"score\": 3,\n      \"reasoning\": \"Las notas repiten listas extensas de fuentes y obligan a buscar entre varios grupos para comprobar una sola responsabilidad. Las cinco flechas convergentes en CMP09 dificultan distinguir un intercambio real de una dependencia lógica de seguridad. Los paquetes business y security tampoco muestran un límite explícito del back end. Los nombres de componentes y las etiquetas de las demás dependencias permiten seguir los flujos principales.\"\n    }\n  },\n  \"metrics\": {\n    \"asr_coverage\": 0.3621,\n    \"unsupported_inference_rate\": 0.2692\n  }\n}",
      "l2_normalized_json": "{\"scores\": {\"completeness\": {\"score\": 2, \"reasoning\": \"El diagrama omite los objetivos de concurrencia, capacidad y latencia de NFR-001 a NFR-004, la disponibilidad y recuperación de NFR-005 a NFR-007 y la consistencia ante ediciones simultáneas de NFR-008. CMP03 menciona la autorización de borrado, pero CMP04 no asume la eliminación de modelos de FR-015 y el diagrama no explicita la regla de NFR-014 para modelos aprobados. Faltan las interfaces de Python y browser Console de C-006, los protocolos de C-007 y el consentimiento de NFR-017. Sí aparecen los tres módulos principales, las dos bases de datos y los flujos centrales de búsqueda, contribución y visualización.\"}, \"faithfulness\": {\"score\": 3, \"reasoning\": \"Los cinco enlaces hacia CMP09 convierten la protección de los intercambios en dependencias directas de un componente común. NFR-011 y C-010 exigen protección de datos, pero no sustentan esa estructura. AD-003 exige un módulo de soporte algorítmico y FR-009 y FR-010 exigen topologías, pero ninguna fuente asigna su preparación específicamente a CMP06. CMP05 también declara crear y eliminar relaciones de reutilización de capas, mientras que FR-018 especifica su modificación y FR-016 y FR-017 se refieren a relaciones de evolución entre modelos. La arquitectura navegador-servidor y el uso de MySQL y Neo4j sí tienen respaldo explícito.\"}, \"architectural_rationality\": {\"score\": 3, \"reasoning\": \"CMP09 se presenta como dependencia de cinco consumidores, pero el diagrama no sitúa TLS en los enlaces navegador–servidor, entre módulos o hacia los repositorios, pese a NFR-011 y C-010. CMP04 y CMP05 separan las escrituras en MySQL y Neo4j sin mostrar cómo se preserva la coherencia entre modelos y relaciones durante cambios concurrentes, como exige NFR-008, ni dónde se aplica la restricción sobre modelos aprobados de NFR-014. La división entre cuentas, modelos, evolución y autorización da una estructura lógica a los flujos principales.\"}, \"traceability\": {\"score\": 2, \"reasoning\": \"Los identificadores modelevolution-R001 a modelevolution-R009 y modelevolution-R013 carecen de definición en el extracto. Las referencias a FR, NFR, DR, AD y C sí existen, pero se agrupan con poca precisión y ninguna flecha lleva una traza propia. Por ejemplo, FR-009 y FR-010 respaldan la salida topológica de CMP06 sin justificar que ese módulo la prepare. Las trazas de CMP07 y CMP08 omiten DR-012 y C-008, que son las referencias directas a las bases de datos y su política de seguridad.\"}, \"readability\": {\"score\": 3, \"reasoning\": \"Las notas repiten listas extensas de fuentes y obligan a buscar entre varios grupos para comprobar una sola responsabilidad. Las cinco flechas convergentes en CMP09 dificultan distinguir un intercambio real de una dependencia lógica de seguridad. Los paquetes business y security tampoco muestran un límite explícito del back end. Los nombres de componentes y las etiquetas de las demás dependencias permiten seguir los flujos principales.\"}}, \"metrics\": {\"asr_coverage\": 0.3621, \"unsupported_inference_rate\": 0.2692}}",
      "l2_format_repaired": false,
      "l2_error": null,
      "l2_requirement_coverage": 1.0,
      "l2_requirement_coverage_percent": 100.0,
      "l2_requirement_coverage_status": "completed",
      "l2_requirement_coverage_error": null,
      "l2_requirement_coverage_version": "reqcov-main-responsibility-v1",
      "l2_requirement_count": 10,
      "l2_covered_requirement_count": 10,
      "l2_requirement_assessments_json": "[{\"req_id\": \"modelevolution-R001\", \"main_responsibility\": \"Provide a browser-accessed platform with collaborating front-end, back-end, and algorithm-support modules and Neo4j and MySQL persistence.\", \"covered\": 1, \"evidence\": [\"Ofrecer en el navegador las funciones de cuenta y administración\", \"CMP01 --> CMP05 : consulta y edición de relaciones\", \"CMP05 --> CMP06 : preparación de topología para visualización\", \"component \\\"Módulo de soporte algorítmico\\\" as CMP06\", \"component \\\"Repositorio de cuentas y modelos en MySQL\\\" as CMP07\", \"component \\\"Repositorio de evolución en Neo4j\\\" as CMP08\"], \"reason\": \"The browser interface calls back-end services, the evolution service invokes algorithm support, and the repositories assign account and model data to MySQL and evolution data to Neo4j.\"}, {\"req_id\": \"modelevolution-R002\", \"main_responsibility\": \"Manage account lifecycle, sessions, roles, and permission-change requests for learners, contributors, and administrators.\", \"covered\": 1, \"evidence\": [\"Registrar cuentas, gestionar cambios de contraseña y conservar los roles de estudiante, colaborador y administrador.\", \"Recibir solicitudes de cambio de permisos\", \"Gestionar el inicio y cierre de sesión con OAuth 2.0 y autenticación de dos factores en el inicio.\"], \"reason\": \"The account service handles registration, password changes, roles, and permission requests, while the authentication component handles login and logout.\"}, {\"req_id\": \"modelevolution-R003\", \"main_responsibility\": \"Use two-factor authentication and OAuth 2.0 or an equivalent protocol for login.\", \"covered\": 1, \"evidence\": [\"Gestionar el inicio y cierre de sesión con OAuth 2.0 y autenticación de dos factores en el inicio.\"], \"reason\": \"The authentication component explicitly assigns OAuth 2.0 and two-factor authentication to login.\"}, {\"req_id\": \"modelevolution-R004\", \"main_responsibility\": \"Gate model and evolution-data changes on valid sessions and roles, and reject unauthorized or tampered operations.\", \"covered\": 1, \"evidence\": [\"CMP04 --> CMP03 : autorización de escritura de modelos\", \"CMP05 --> CMP03 : autorización de escritura y eliminación de relaciones\", \"Validar la autenticidad e integridad de los datos de sesión y el rol vigente antes de autorizar escrituras o eliminaciones de modelos y relaciones\", \"previa validación de sesión, permisos e integridad de la solicitud\"], \"reason\": \"Both domain services use access control, which checks session authenticity, integrity, and current roles before authorizing changes. The evolution service also validates request integrity.\"}, {\"req_id\": \"modelevolution-R005\", \"main_responsibility\": \"Support model search and viewing, including textual attributes and performance metrics and topology views of evolution relationships and structural changes.\", \"covered\": 1, \"evidence\": [\"la búsqueda y consulta de modelos, la visualización de topologías y cambios estructurales\", \"Buscar modelos y recuperar sus artefactos, atributos básicos y métricas de rendimiento.\", \"Preparar la topología a partir de las relaciones de evolución y de reutilización de capas, incorporando los detalles de cambios estructurales registrados para su visualización en el navegador.\"], \"reason\": \"The browser interface provides search and viewing, the model service retrieves attributes and metrics, and the algorithm module prepares topology views with structural details.\"}, {\"req_id\": \"modelevolution-R006\", \"main_responsibility\": \"Let contributors upload ONNX and PyTorch source files, edit PyTorch code online, and update model profiles.\", \"covered\": 1, \"evidence\": [\"Tras verificar los permisos del colaborador, aceptar cargas de ONNX y código fuente PyTorch, guardar las ediciones en línea del código y actualizar los perfiles.\"], \"reason\": \"The model service is assigned contributor permission checks, both upload formats, saving online code edits, and profile updates.\"}, {\"req_id\": \"modelevolution-R007\", \"main_responsibility\": \"Manage evolution and internal layer-reuse relationships and record associated datasets, trained-model information, and structural changes for visualization.\", \"covered\": 1, \"evidence\": [\"Crear, modificar y eliminar relaciones de evolución y de reutilización de capas internas\", \"Registrar los conjuntos de datos asociados, la información de los modelos entrenados y los cambios estructurales, y obtener la topología y los detalles para su visualización.\", \"CMP05 --> CMP08 : persistencia y consulta del grafo\"], \"reason\": \"The evolution service manages both relationship types, records the associated details, and retrieves topology and details for visualization with graph repository support.\"}, {\"req_id\": \"modelevolution-R008\", \"main_responsibility\": \"Enable administrators to manage and delete users and review and adjust permission changes.\", \"covered\": 1, \"evidence\": [\"permitir que los administradores autorizados gestionen y eliminen usuarios, revisen solicitudes y ajusten permisos.\", \"CMP02 --> CMP03 : autorización administrativa\"], \"reason\": \"The account service owns user management and permission review and delegates administrator authorization to the access-control component.\"}, {\"req_id\": \"modelevolution-R009\", \"main_responsibility\": \"Persist and retrieve model artifacts, basic attributes, and performance metrics in the back end.\", \"covered\": 1, \"evidence\": [\"CMP04 --> CMP07 : persistencia y consulta de modelos\", \"Persistir y recuperar cuentas, roles, solicitudes de permisos, artefactos de modelos, atributos básicos y métricas de rendimiento.\"], \"reason\": \"The model service uses the MySQL repository, which explicitly persists and retrieves all three model data categories.\"}, {\"req_id\": \"modelevolution-R013\", \"main_responsibility\": \"Protect sensitive data in transit and at rest, including encryption of stored models.\", \"covered\": 1, \"evidence\": [\"Proteger la confidencialidad e integridad de los datos sensibles durante los intercambios entre el navegador y el back end, entre los módulos y en las comunicaciones con los repositorios.\", \"Cifrar los modelos almacenados y proteger los demás datos sensibles en reposo.\", \"Proteger los datos sensibles del grafo en reposo.\"], \"reason\": \"A dedicated component handles protection in transit, and the repositories are assigned protection at rest, with stored-model encryption explicitly assigned to the MySQL repository.\"}]",
      "l2_requirement_coverage_raw_response": "{\n  \"requirement_assessments\": [\n    {\n      \"req_id\": \"modelevolution-R001\",\n      \"main_responsibility\": \"Provide a browser-accessed platform with collaborating front-end, back-end, and algorithm-support modules and Neo4j and MySQL persistence.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Ofrecer en el navegador las funciones de cuenta y administración\",\n        \"CMP01 --> CMP05 : consulta y edición de relaciones\",\n        \"CMP05 --> CMP06 : preparación de topología para visualización\",\n        \"component \\\"Módulo de soporte algorítmico\\\" as CMP06\",\n        \"component \\\"Repositorio de cuentas y modelos en MySQL\\\" as CMP07\",\n        \"component \\\"Repositorio de evolución en Neo4j\\\" as CMP08\"\n      ],\n      \"reason\": \"The browser interface calls back-end services, the evolution service invokes algorithm support, and the repositories assign account and model data to MySQL and evolution data to Neo4j.\"\n    },\n    {\n      \"req_id\": \"modelevolution-R002\",\n      \"main_responsibility\": \"Manage account lifecycle, sessions, roles, and permission-change requests for learners, contributors, and administrators.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Registrar cuentas, gestionar cambios de contraseña y conservar los roles de estudiante, colaborador y administrador.\",\n        \"Recibir solicitudes de cambio de permisos\",\n        \"Gestionar el inicio y cierre de sesión con OAuth 2.0 y autenticación de dos factores en el inicio.\"\n      ],\n      \"reason\": \"The account service handles registration, password changes, roles, and permission requests, while the authentication component handles login and logout.\"\n    },\n    {\n      \"req_id\": \"modelevolution-R003\",\n      \"main_responsibility\": \"Use two-factor authentication and OAuth 2.0 or an equivalent protocol for login.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Gestionar el inicio y cierre de sesión con OAuth 2.0 y autenticación de dos factores en el inicio.\"\n      ],\n      \"reason\": \"The authentication component explicitly assigns OAuth 2.0 and two-factor authentication to login.\"\n    },\n    {\n      \"req_id\": \"modelevolution-R004\",\n      \"main_responsibility\": \"Gate model and evolution-data changes on valid sessions and roles, and reject unauthorized or tampered operations.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"CMP04 --> CMP03 : autorización de escritura de modelos\",\n        \"CMP05 --> CMP03 : autorización de escritura y eliminación de relaciones\",\n        \"Validar la autenticidad e integridad de los datos de sesión y el rol vigente antes de autorizar escrituras o eliminaciones de modelos y relaciones\",\n        \"previa validación de sesión, permisos e integridad de la solicitud\"\n      ],\n      \"reason\": \"Both domain services use access control, which checks session authenticity, integrity, and current roles before authorizing changes. The evolution service also validates request integrity.\"\n    },\n    {\n      \"req_id\": \"modelevolution-R005\",\n      \"main_responsibility\": \"Support model search and viewing, including textual attributes and performance metrics and topology views of evolution relationships and structural changes.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"la búsqueda y consulta de modelos, la visualización de topologías y cambios estructurales\",\n        \"Buscar modelos y recuperar sus artefactos, atributos básicos y métricas de rendimiento.\",\n        \"Preparar la topología a partir de las relaciones de evolución y de reutilización de capas, incorporando los detalles de cambios estructurales registrados para su visualización en el navegador.\"\n      ],\n      \"reason\": \"The browser interface provides search and viewing, the model service retrieves attributes and metrics, and the algorithm module prepares topology views with structural details.\"\n    },\n    {\n      \"req_id\": \"modelevolution-R006\",\n      \"main_responsibility\": \"Let contributors upload ONNX and PyTorch source files, edit PyTorch code online, and update model profiles.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Tras verificar los permisos del colaborador, aceptar cargas de ONNX y código fuente PyTorch, guardar las ediciones en línea del código y actualizar los perfiles.\"\n      ],\n      \"reason\": \"The model service is assigned contributor permission checks, both upload formats, saving online code edits, and profile updates.\"\n    },\n    {\n      \"req_id\": \"modelevolution-R007\",\n      \"main_responsibility\": \"Manage evolution and internal layer-reuse relationships and record associated datasets, trained-model information, and structural changes for visualization.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Crear, modificar y eliminar relaciones de evolución y de reutilización de capas internas\",\n        \"Registrar los conjuntos de datos asociados, la información de los modelos entrenados y los cambios estructurales, y obtener la topología y los detalles para su visualización.\",\n        \"CMP05 --> CMP08 : persistencia y consulta del grafo\"\n      ],\n      \"reason\": \"The evolution service manages both relationship types, records the associated details, and retrieves topology and details for visualization with graph repository support.\"\n    },\n    {\n      \"req_id\": \"modelevolution-R008\",\n      \"main_responsibility\": \"Enable administrators to manage and delete users and review and adjust permission changes.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"permitir que los administradores autorizados gestionen y eliminen usuarios, revisen solicitudes y ajusten permisos.\",\n        \"CMP02 --> CMP03 : autorización administrativa\"\n      ],\n      \"reason\": \"The account service owns user management and permission review and delegates administrator authorization to the access-control component.\"\n    },\n    {\n      \"req_id\": \"modelevolution-R009\",\n      \"main_responsibility\": \"Persist and retrieve model artifacts, basic attributes, and performance metrics in the back end.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"CMP04 --> CMP07 : persistencia y consulta de modelos\",\n        \"Persistir y recuperar cuentas, roles, solicitudes de permisos, artefactos de modelos, atributos básicos y métricas de rendimiento.\"\n      ],\n      \"reason\": \"The model service uses the MySQL repository, which explicitly persists and retrieves all three model data categories.\"\n    },\n    {\n      \"req_id\": \"modelevolution-R013\",\n      \"main_responsibility\": \"Protect sensitive data in transit and at rest, including encryption of stored models.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Proteger la confidencialidad e integridad de los datos sensibles durante los intercambios entre el navegador y el back end, entre los módulos y en las comunicaciones con los repositorios.\",\n        \"Cifrar los modelos almacenados y proteger los demás datos sensibles en reposo.\",\n        \"Proteger los datos sensibles del grafo en reposo.\"\n      ],\n      \"reason\": \"A dedicated component handles protection in transit, and the repositories are assigned protection at rest, with stored-model encryption explicitly assigned to the MySQL repository.\"\n    }\n  ]\n}",
      "l2_input_signature": "450cbe9cdd641519c6f3255fbfdd0ebea0997c2cad6dcd952273f79bbe906b6b",
      "judge_metadata": {
        "transport": "codex-cli",
        "auth": "chatgpt",
        "model": "gpt-6.2-sol",
        "reasoning_effort": "medium"
      }
    }
  },
  "hashes": {
    "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/R2ABench/Dataset/E-R2A/Python/modelevolution/req_final.jsonl": "10c90b3d2177d2f3aaac40872233463ad85d5cf20190b92c857a4f979e4eba67",
    "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/R2ABench/Dataset/E-R2A/Python/modelevolution/AD/ad.puml": "5348f451a266b6169762623e836ca32fafd216e467cb45f95620b001a51890a6",
    "experimentos/contexto_jsonl_codex_v1/salidas/Python/modelevolution/3_modelo_validado.json": "e1fe0641bf90229649642d089e4908cab02b5d0538e0e7bde419547a597893c9",
    "experimentos/contexto_jsonl_codex_v1/salidas/Python/modelevolution/4_codigo_final.puml": "94535106174869770717460f74a94eca10e7737ce32f61eafe17207598a87f23",
    "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/R2ABench/Dataset/E-R2A/Python/modelevolution/checked_srs.md": "9eff35443349730fce23f6ab58561f05adccbb8ca7d47452f5ecd7cd20b5208d"
  }
}
```


## Tabla comparativa

| # | Lenguaje | Proyecto | Estado operativo | \|R\| entrada | \|R_A\| | \|C\| | \|K\| | Cobertura(R_A) | Revisión estructural | Render SVG | Nodos GT | Relaciones GT | \|C\|/Nodos GT | \|K\|/Rel. GT |
|---:|---|---|---|---:|---:|---:|---:|---:|:---:|:---:|---:|---:|---:|---:|
| 1 | Python | modelevolution | F3 aceptado | 10 | 10 | 9 | 17 | 100.0 % | Conforme | Satisfactorio | 14 | 10 | 0.64 | 1.70 |
| | | **Promedio** | | 10 | 10 | 9 | 17 | 100.0 % | | | 14 | 10 | 0.64 | 1.70 |

## Evaluación R2ABench

L1 jerárquico usa proporciones de 0 a 1. Las cinco dimensiones de L2 usan escala de 1 a 5. ReqCov se informa en porcentaje.

| Proyecto | L1 | Precisión | Recall | F1 | L2 | Completitud | Fidelidad al SRS | Racionalidad | Trazabilidad | Legibilidad | ReqCov % |
|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|
| Python/modelevolution | passed | 0.000 | 0.000 | 0.000 | passed | 2 | 3 | 3 | 2 | 3 | 100.0 |

## Estadísticas descriptivas

| Métrica | n | Media | Mediana | Mín. | Máx. |
|---|---:|---:|---:|---:|---:|
| \|R_A\| (requisitos del modelo) | 1 | 10.0 | 10.0 | 10.0 | 10.0 |
| \|C\| (componentes generados) | 1 | 9.0 | 9.0 | 9.0 | 9.0 |
| \|K\| (conectores generados) | 1 | 17.0 | 17.0 | 17.0 | 17.0 |
| Cobertura(R_A) % | 1 | 100.0 | 100.0 | 100.0 | 100.0 |
| Nodos GT | 1 | 14.0 | 14.0 | 14.0 | 14.0 |
| Relaciones GT | 1 | 10.0 | 10.0 | 10.0 | 10.0 |
| \|C\| / Nodos GT | 1 | 0.64 | 0.64 | 0.64 | 0.64 |
| \|K\| / Relaciones GT | 1 | 1.70 | 1.70 | 1.70 | 1.70 |

## Desglose del Ground Truth (`AD/ad.puml`)

| Proyecto | `rectangle` | `component` | `database` | `package` | `node` | `interface` | **Nodos** | `-->` | `..>` | `--` | `..` | **Relaciones** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| modelevolution | 8 | 0 | 2 | 4 | 0 | 0 | **14** | 10 | 0 | 0 | 0 | **10** |
| **Promedio** | 8.0 | 0.0 | 2.0 | 4.0 | 0.0 | 0.0 | 14.0 | 10.0 | 0.0 | 0.0 | 0.0 | 10.0 |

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
