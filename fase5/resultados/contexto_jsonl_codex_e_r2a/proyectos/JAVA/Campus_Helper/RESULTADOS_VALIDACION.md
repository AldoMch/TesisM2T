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
| JAVA/Campus_Helper | passed | passed | passed | passed | passed | passed | passed | passed | passed |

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

#### JAVA/Campus_Helper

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
      "CMP_13": "CMP13"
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
        "/tmp/tesis_m2t_i3h7ocu5/candidate.puml"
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
      "duration_seconds": 1.559081855999466
    },
    "render": {
      "command": [
        "/usr/bin/plantuml",
        "-charset",
        "UTF-8",
        "-tsvg",
        "/tmp/tesis_m2t_i3h7ocu5/candidate.puml"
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
      "duration_seconds": 4.000469762999273,
      "artifact_sha256": "c15805874c667abc9a5f0f008628e80f18c37e20ba394aa07d0a1f0fb5723bac",
      "artifact": "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/fase5/resultados/contexto_jsonl_codex_e_r2a/proyectos/JAVA/Campus_Helper/evidencias_fase5/JAVA_Campus_Helper_2026-12-01_19-43-50_880532.svg"
    }
  },
  "l1": {
    "status": "passed",
    "metric_variant": "l1-hierarchy-offline-v1",
    "metrics": {
      "l1_metric_version": "l1-hierarchy-offline-v1",
      "l1_status": "completed",
      "l1_reference_node_count": 30,
      "l1_predicted_node_count": 13,
      "l1_reference_edge_count": 5,
      "l1_predicted_edge_count": 24,
      "l1_node_coverage": 0.6,
      "l1_gen_precision": 0.923077,
      "l1_edge_precision": 0.541667,
      "l1_edge_recall": 0.6,
      "l1_edge_f1": 0.569343,
      "l1_boundary_accuracy": 0.9,
      "l1_matched_group_count": 10,
      "l1_structural_similarity": 68.292683,
      "l1_structural_discrepancy": 26,
      "l1_structural_denominator": 82,
      "l1_unmatched_reference_node_count": 11,
      "l1_unmatched_predicted_node_count": 1,
      "l1_matched_node_count": 12,
      "l1_layer_disagreement_count": 1,
      "l1_unmatched_reference_edge_count": 2,
      "l1_unmatched_predicted_edge_count": 11,
      "l1_comparable_reference_edge_count": 5,
      "l1_comparable_predicted_edge_count": 24,
      "l1_covered_reference_edge_count": 3,
      "l1_supported_predicted_edge_count": 13,
      "l1_excluded_internal_reference_edge_count": 0,
      "l1_excluded_internal_predicted_edge_count": 0,
      "l1_reference_grouping_node_count": 8,
      "l1_reference_container_edge_count": 5,
      "l1_reference_undirected_edge_count": 7,
      "l1_reference_duplicate_edge_count": 0,
      "l1_reference_layout_edge_count": 0,
      "l1_predicted_grouping_node_count": 6,
      "l1_predicted_container_edge_count": 0,
      "l1_predicted_undirected_edge_count": 0,
      "l1_predicted_duplicate_edge_count": 0,
      "l1_predicted_layout_edge_count": 0,
      "l1_alignment_metric_version": "l1-correspondence-v2",
      "l1_reference_graph_node_count": 38,
      "l1_reference_unanchored_edge_count": 2,
      "l1_reference_included_container_edge_count": 5,
      "l1_predicted_graph_node_count": 19,
      "l1_predicted_unanchored_edge_count": 2,
      "l1_predicted_included_container_edge_count": 0,
      "l1_god_ratio": 0.076923
    },
    "edge_audit": {
      "precision": 0.5416666666666666,
      "recall": 0.6,
      "f1": 0.5693430656934306,
      "reference_edges": [
        [
          "Global::Business Layer",
          "Global::Data Layer"
        ],
        [
          "Global::Data Layer",
          "Global::Database"
        ],
        [
          "Global::Display Layer",
          "Global::Business Layer"
        ],
        [
          "Global::Mini-program UI",
          "Global::Display Layer"
        ],
        [
          "Global::Runtime Environment",
          "Global::Database"
        ]
      ],
      "predicted_edges": [
        [
          "application::Entrada y despacho de solicitudes",
          "business::Auditoría administrativa"
        ],
        [
          "application::Entrada y despacho de solicitudes",
          "business::Catálogo de productos"
        ],
        [
          "application::Entrada y despacho de solicitudes",
          "business::Centro personal"
        ],
        [
          "application::Entrada y despacho de solicitudes",
          "business::Gestión administrativa de pedidos"
        ],
        [
          "application::Entrada y despacho de solicitudes",
          "business::Gestión administrativa de productos"
        ],
        [
          "application::Entrada y despacho de solicitudes",
          "business::Gestión administrativa de usuarios"
        ],
        [
          "application::Entrada y despacho de solicitudes",
          "business::Servicio de pedidos"
        ],
        [
          "application::Entrada y despacho de solicitudes",
          "operations::Observabilidad operativa"
        ],
        [
          "application::Entrada y despacho de solicitudes",
          "security::Identidad y permisos"
        ],
        [
          "business::Auditoría administrativa",
          "data::Acceso y persistencia de datos"
        ],
        [
          "business::Catálogo de productos",
          "data::Acceso y persistencia de datos"
        ],
        [
          "business::Centro personal",
          "data::Acceso y persistencia de datos"
        ],
        [
          "business::Gestión administrativa de pedidos",
          "business::Auditoría administrativa"
        ],
        [
          "business::Gestión administrativa de pedidos",
          "data::Acceso y persistencia de datos"
        ],
        [
          "business::Gestión administrativa de productos",
          "business::Auditoría administrativa"
        ],
        [
          "business::Gestión administrativa de productos",
          "data::Acceso y persistencia de datos"
        ],
        [
          "business::Gestión administrativa de usuarios",
          "business::Auditoría administrativa"
        ],
        [
          "business::Gestión administrativa de usuarios",
          "data::Acceso y persistencia de datos"
        ],
        [
          "business::Servicio de pedidos",
          "data::Acceso y persistencia de datos"
        ],
        [
          "data::Acceso y persistencia de datos",
          "operations::Observabilidad operativa"
        ],
        [
          "operations::Recuperación de servicios",
          "application::Entrada y despacho de solicitudes"
        ],
        [
          "operations::Recuperación de servicios",
          "operations::Observabilidad operativa"
        ],
        [
          "presentation::Miniprograma de WeChat",
          "application::Entrada y despacho de solicitudes"
        ],
        [
          "security::Identidad y permisos",
          "data::Acceso y persistencia de datos"
        ]
      ],
      "covered_reference_edges": [
        [
          "Global::Business Layer",
          "Global::Data Layer"
        ],
        [
          "Global::Display Layer",
          "Global::Business Layer"
        ],
        [
          "Global::Mini-program UI",
          "Global::Display Layer"
        ]
      ],
      "supported_predicted_edges": [
        [
          "application::Entrada y despacho de solicitudes",
          "business::Catálogo de productos"
        ],
        [
          "application::Entrada y despacho de solicitudes",
          "business::Centro personal"
        ],
        [
          "application::Entrada y despacho de solicitudes",
          "business::Gestión administrativa de pedidos"
        ],
        [
          "application::Entrada y despacho de solicitudes",
          "business::Gestión administrativa de productos"
        ],
        [
          "application::Entrada y despacho de solicitudes",
          "business::Gestión administrativa de usuarios"
        ],
        [
          "application::Entrada y despacho de solicitudes",
          "business::Servicio de pedidos"
        ],
        [
          "business::Catálogo de productos",
          "data::Acceso y persistencia de datos"
        ],
        [
          "business::Centro personal",
          "data::Acceso y persistencia de datos"
        ],
        [
          "business::Gestión administrativa de pedidos",
          "data::Acceso y persistencia de datos"
        ],
        [
          "business::Gestión administrativa de productos",
          "data::Acceso y persistencia de datos"
        ],
        [
          "business::Gestión administrativa de usuarios",
          "data::Acceso y persistencia de datos"
        ],
        [
          "business::Servicio de pedidos",
          "data::Acceso y persistencia de datos"
        ],
        [
          "presentation::Miniprograma de WeChat",
          "application::Entrada y despacho de solicitudes"
        ]
      ],
      "unmatched_reference_edges": [
        [
          "Global::Data Layer",
          "Global::Database"
        ],
        [
          "Global::Runtime Environment",
          "Global::Database"
        ]
      ],
      "unmatched_predicted_edges": [
        [
          "application::Entrada y despacho de solicitudes",
          "business::Auditoría administrativa"
        ],
        [
          "application::Entrada y despacho de solicitudes",
          "operations::Observabilidad operativa"
        ],
        [
          "application::Entrada y despacho de solicitudes",
          "security::Identidad y permisos"
        ],
        [
          "business::Auditoría administrativa",
          "data::Acceso y persistencia de datos"
        ],
        [
          "business::Gestión administrativa de pedidos",
          "business::Auditoría administrativa"
        ],
        [
          "business::Gestión administrativa de productos",
          "business::Auditoría administrativa"
        ],
        [
          "business::Gestión administrativa de usuarios",
          "business::Auditoría administrativa"
        ],
        [
          "data::Acceso y persistencia de datos",
          "operations::Observabilidad operativa"
        ],
        [
          "operations::Recuperación de servicios",
          "application::Entrada y despacho de solicitudes"
        ],
        [
          "operations::Recuperación de servicios",
          "operations::Observabilidad operativa"
        ],
        [
          "security::Identidad y permisos",
          "data::Acceso y persistencia de datos"
        ]
      ],
      "internal_reference_edges": [],
      "internal_predicted_edges": [],
      "reference_witnesses": [
        {
          "edge_index": 0,
          "counterpart_index": 13,
          "source_group": 0,
          "target_group": 5
        },
        {
          "edge_index": 2,
          "counterpart_index": 3,
          "source_group": 6,
          "target_group": 0
        },
        {
          "edge_index": 3,
          "counterpart_index": 22,
          "source_group": 7,
          "target_group": 6
        }
      ],
      "predicted_witnesses": [
        {
          "edge_index": 1,
          "counterpart_index": 2,
          "source_group": 6,
          "target_group": 1
        },
        {
          "edge_index": 2,
          "counterpart_index": 2,
          "source_group": 6,
          "target_group": 3
        },
        {
          "edge_index": 3,
          "counterpart_index": 2,
          "source_group": 6,
          "target_group": 0
        },
        {
          "edge_index": 4,
          "counterpart_index": 2,
          "source_group": 6,
          "target_group": 0
        },
        {
          "edge_index": 5,
          "counterpart_index": 2,
          "source_group": 6,
          "target_group": 4
        },
        {
          "edge_index": 6,
          "counterpart_index": 2,
          "source_group": 6,
          "target_group": 2
        },
        {
          "edge_index": 10,
          "counterpart_index": 0,
          "source_group": 1,
          "target_group": 5
        },
        {
          "edge_index": 11,
          "counterpart_index": 0,
          "source_group": 3,
          "target_group": 5
        },
        {
          "edge_index": 13,
          "counterpart_index": 0,
          "source_group": 0,
          "target_group": 5
        },
        {
          "edge_index": 15,
          "counterpart_index": 0,
          "source_group": 0,
          "target_group": 5
        },
        {
          "edge_index": 17,
          "counterpart_index": 0,
          "source_group": 4,
          "target_group": 5
        },
        {
          "edge_index": 18,
          "counterpart_index": 0,
          "source_group": 2,
          "target_group": 5
        },
        {
          "edge_index": 22,
          "counterpart_index": 3,
          "source_group": 7,
          "target_group": 6
        }
      ],
      "reference_endpoint_anchors": {
        "Business Layer::Core Services": [
          0,
          1,
          2,
          3
        ],
        "Business Layer::Core Services::Admin Mgmt Service": [
          0
        ],
        "Business Layer::Core Services::Help Goods Service": [
          1
        ],
        "Business Layer::Core Services::Order Mgmt Service": [
          2
        ],
        "Business Layer::Core Services::Personal Center Service": [
          3
        ],
        "Business Layer::Functional Modules": [
          1,
          2,
          3,
          4
        ],
        "Business Layer::Functional Modules::......": [],
        "Business Layer::Functional Modules::Create Order Module": [
          2
        ],
        "Business Layer::Functional Modules::Favorites Module": [
          3
        ],
        "Business Layer::Functional Modules::Goods Category Module": [
          1
        ],
        "Business Layer::Functional Modules::Hot Items Module": [
          1
        ],
        "Business Layer::Functional Modules::Modify User Info Module": [
          4
        ],
        "Business Layer::Functional Modules::Order Record Module": [
          3
        ],
        "Business Layer::Functional Modules::Platform Mgmt Module": [],
        "Data Layer::Custom Functions": [],
        "Data Layer::Data Backup": [],
        "Data Layer::Data Cache": [],
        "Data Layer::Data Recovery": [],
        "Data Layer::Read/Write Database": [
          5
        ],
        "Data Layer::Stored Procedures": [],
        "Database::MySQL": [],
        "Display Layer::GET Request": [
          6
        ],
        "Display Layer::POST Request": [
          6
        ],
        "Display Layer::Template Engine Rendering\\n(pages)": [
          7
        ],
        "Display Layer::wx.request Interaction": [],
        "Global::Business Layer": [
          0,
          1,
          2,
          3,
          4
        ],
        "Global::Data Layer": [
          5
        ],
        "Global::Database": [],
        "Global::Display Layer": [
          6,
          7
        ],
        "Global::Log Recording": [
          8
        ],
        "Global::Mini-program UI": [
          7
        ],
        "Global::Permission Control": [
          9
        ],
        "Global::Runtime Environment": [],
        "Mini-program UI::JavaScript": [
          7
        ],
        "Mini-program UI::Wxml": [
          7
        ],
        "Mini-program UI::Wxss": [
          7
        ],
        "Runtime Environment::MySQL 106.55.224.139\\n2 Cores 4GB": [],
        "Runtime Environment::Tencent Cloud\\nLightweight App Server": []
      },
      "predicted_endpoint_anchors": {
        "Global::application": [
          6
        ],
        "Global::business": [
          0,
          1,
          2,
          3,
          4,
          8
        ],
        "Global::data": [
          5
        ],
        "Global::operations": [
          8
        ],
        "Global::presentation": [
          7
        ],
        "Global::security": [
          9
        ],
        "application::Entrada y despacho de solicitudes": [
          6
        ],
        "business::Auditoría administrativa": [
          8
        ],
        "business::Catálogo de productos": [
          1
        ],
        "business::Centro personal": [
          3
        ],
        "business::Gestión administrativa de pedidos": [
          0
        ],
        "business::Gestión administrativa de productos": [
          0
        ],
        "business::Gestión administrativa de usuarios": [
          4
        ],
        "business::Servicio de pedidos": [
          2
        ],
        "data::Acceso y persistencia de datos": [
          5
        ],
        "operations::Observabilidad operativa": [
          8
        ],
        "operations::Recuperación de servicios": [],
        "presentation::Miniprograma de WeChat": [
          7
        ],
        "security::Identidad y permisos": [
          9
        ]
      },
      "reference_unanchored_edges": [
        [
          "Global::Data Layer",
          "Global::Database"
        ],
        [
          "Global::Runtime Environment",
          "Global::Database"
        ]
      ],
      "predicted_unanchored_edges": [
        [
          "operations::Recuperación de servicios",
          "application::Entrada y despacho de solicitudes"
        ],
        [
          "operations::Recuperación de servicios",
          "operations::Observabilidad operativa"
        ]
      ]
    },
    "alignment_source": "judge",
    "alignment_file": "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/fase5/resultados/contexto_jsonl_codex_e_r2a/proyectos/JAVA/Campus_Helper/evidencias_benchmark/l1-e4cb156b861d9353a185fda70431ca640fc0bf5807d9fbe5b8f9f15c55ea5193.json",
    "alignment_provenance": {
      "fingerprint": "2d5572f2fba0941d18b0cfd4a4ba44f6babd715e4c894bb5f705515bb11ed0fe",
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
    "alignment_data_sha256": "fa53b0f620fde8f2edef0a1a9de58a61254f803cfa682afdc2bf995469f8abbd"
  },
  "l2": {
    "status": "passed",
    "model": "gpt-6.2-sol",
    "source": "judge",
    "evidence_file": "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/fase5/resultados/contexto_jsonl_codex_e_r2a/proyectos/JAVA/Campus_Helper/evidencias_benchmark/l2-1180383caf290c1e33daeaa3a6fd3dadc81312763ef52c21a0592cefdedaf6a0.json",
    "metrics": {
      "l2_status": "completed",
      "l2_completeness_score": 3,
      "l2_completeness_reasoning": "Faltan los flujos para publicar productos y añadir favoritos descritos en el alcance y las interfaces. CMP04 solo consulta el catálogo y CMP06 solo consulta favoritos e historial. CMP07 omite la eliminación por lotes y la segunda confirmación de FR-012. CMP11 concentra el acceso y la persistencia sin representar la base de datos como capa de entidades separada, tal como exige C-004. Tampoco se cubren la concurrencia de NFR-005, la capacidad de NFR-008, las pruebas con pocos datos de NFR-015, los plazos de recuperación de NFR-017 y NFR-018, ni el estudio de incidentes complejos de NFR-020. CMP01 recoge las versiones de Android y WeChat, pero omite la RAM y el almacenamiento del cliente exigidos por C-002. Las seis categorías funcionales principales, la auditoría y la observabilidad sí tienen responsables identificables. La cobertura ASR es de 12 sobre 20, tomando como conjunto NFR-001 a NFR-008, NFR-013 a NFR-020 y C-001 a C-004. Se da crédito cuando existe una responsabilidad o decisión arquitectónica concreta que aborda el requisito, aunque queden detalles pendientes. La medición de latencia y los límites de espera carecen de un diseño que respalde los objetivos de NFR-006.",
      "l2_faithfulness_score": 3,
      "l2_faithfulness_reasoning": "C-004 fija cuatro capas y el diagrama añade un paquete de aplicación sin mostrar la capa de entidades. El SRS tampoco establece el despacho central de CMP02, la coordinación de disponibilidad desde CMP13 hacia CMP02 ni que la interfaz administrativa deba estar dentro del miniprograma. Los límites de espera por módulo, las consultas parametrizadas y los índices tienen objetivos pertinentes, pero son decisiones inferidas que el diagrama presenta sin distinguirlas de lo especificado. La tasa cuenta siete inferencias sin respaldo concreto sobre 47 elementos evaluados, que comprenden 13 componentes, 24 relaciones, seis paquetes y cuatro decisiones adicionales de las notas. El catálogo, los pedidos, los permisos y la auditoría sí se apoyan directamente en FR-001 a FR-006, NFR-003 y DR-006.",
      "l2_architectural_rationality_score": 3,
      "l2_architectural_rationality_reasoning": "CMP02 concentra el acceso a todos los módulos y CMP11 concentra su persistencia. Esa dependencia compartida deja sin resolver cómo seguirían disponibles las rutas independientes ante un fallo, como exige NFR-013. CMP13 coordina la disponibilidad mediante CMP02, pero las relaciones no muestran cómo alcanza los servicios que debe reiniciar, revertir o actualizar según NFR-020. CMP12 mide los umbrales de NFR-006 y CMP11 propone índices para NFR-007, pero el diseño no explica cómo manejaría la carga concurrente de NFR-005 ni los límites de capacidad de NFR-008. La división de los servicios de negocio es coherente y las dependencias de los módulos administrativos hacia CMP10 responden a DR-006.",
      "l2_traceability_score": 3,
      "l2_traceability_reasoning": "Los identificadores Campus_Helper-R001 a Campus_Helper-R015 y las variantes R012-A y R012-B no existen en el SRS proporcionado. Las fuentes enumeradas permiten seguir trazas como CMP05 a FR-003–FR-006 y CMP10 a DR-006. Otras trazas atribuyen responsabilidades que el componente no demuestra. La de CMP02 a C-002 y C-003 remite a restricciones del cliente, y la de CMP11 a NFR-001 remite a detección de actividad automatizada y maliciosa que su nota no describe. La relación CMP13 → CMP02 carece de evidencia específica para la coordinación propuesta, y ningún elemento enlaza C-004 con una capa de entidades.",
      "l2_readability_score": 3,
      "l2_readability_reasoning": "Las notas extensas de CMP01 y CMP11 repiten grupos completos de requisitos y dificultan localizar la evidencia que respalda cada responsabilidad. La presentación aparece después de operaciones en el código y las flechas convergen en CMP02 y CMP11, lo que dificulta seguir el recorrido principal. Los seis paquetes usan la misma notación, de modo que no queda clara la diferencia entre las capas exigidas por C-004 y las funciones transversales. Los nombres de los módulos de negocio y las etiquetas de las relaciones permiten seguir los flujos principales.",
      "l2_asr_coverage": 0.6,
      "l2_unsupported_inference_rate": 0.149,
      "l2_raw_json": "{\"scores\": {\"completeness\": {\"score\": 3, \"reasoning\": \"Faltan los flujos para publicar productos y añadir favoritos descritos en el alcance y las interfaces. CMP04 solo consulta el catálogo y CMP06 solo consulta favoritos e historial. CMP07 omite la eliminación por lotes y la segunda confirmación de FR-012. CMP11 concentra el acceso y la persistencia sin representar la base de datos como capa de entidades separada, tal como exige C-004. Tampoco se cubren la concurrencia de NFR-005, la capacidad de NFR-008, las pruebas con pocos datos de NFR-015, los plazos de recuperación de NFR-017 y NFR-018, ni el estudio de incidentes complejos de NFR-020. CMP01 recoge las versiones de Android y WeChat, pero omite la RAM y el almacenamiento del cliente exigidos por C-002. Las seis categorías funcionales principales, la auditoría y la observabilidad sí tienen responsables identificables. La cobertura ASR es de 12 sobre 20, tomando como conjunto NFR-001 a NFR-008, NFR-013 a NFR-020 y C-001 a C-004. Se da crédito cuando existe una responsabilidad o decisión arquitectónica concreta que aborda el requisito, aunque queden detalles pendientes. La medición de latencia y los límites de espera carecen de un diseño que respalde los objetivos de NFR-006.\"}, \"faithfulness\": {\"score\": 3, \"reasoning\": \"C-004 fija cuatro capas y el diagrama añade un paquete de aplicación sin mostrar la capa de entidades. El SRS tampoco establece el despacho central de CMP02, la coordinación de disponibilidad desde CMP13 hacia CMP02 ni que la interfaz administrativa deba estar dentro del miniprograma. Los límites de espera por módulo, las consultas parametrizadas y los índices tienen objetivos pertinentes, pero son decisiones inferidas que el diagrama presenta sin distinguirlas de lo especificado. La tasa cuenta siete inferencias sin respaldo concreto sobre 47 elementos evaluados, que comprenden 13 componentes, 24 relaciones, seis paquetes y cuatro decisiones adicionales de las notas. El catálogo, los pedidos, los permisos y la auditoría sí se apoyan directamente en FR-001 a FR-006, NFR-003 y DR-006.\"}, \"architectural_rationality\": {\"score\": 3, \"reasoning\": \"CMP02 concentra el acceso a todos los módulos y CMP11 concentra su persistencia. Esa dependencia compartida deja sin resolver cómo seguirían disponibles las rutas independientes ante un fallo, como exige NFR-013. CMP13 coordina la disponibilidad mediante CMP02, pero las relaciones no muestran cómo alcanza los servicios que debe reiniciar, revertir o actualizar según NFR-020. CMP12 mide los umbrales de NFR-006 y CMP11 propone índices para NFR-007, pero el diseño no explica cómo manejaría la carga concurrente de NFR-005 ni los límites de capacidad de NFR-008. La división de los servicios de negocio es coherente y las dependencias de los módulos administrativos hacia CMP10 responden a DR-006.\"}, \"traceability\": {\"score\": 3, \"reasoning\": \"Los identificadores Campus_Helper-R001 a Campus_Helper-R015 y las variantes R012-A y R012-B no existen en el SRS proporcionado. Las fuentes enumeradas permiten seguir trazas como CMP05 a FR-003–FR-006 y CMP10 a DR-006. Otras trazas atribuyen responsabilidades que el componente no demuestra. La de CMP02 a C-002 y C-003 remite a restricciones del cliente, y la de CMP11 a NFR-001 remite a detección de actividad automatizada y maliciosa que su nota no describe. La relación CMP13 → CMP02 carece de evidencia específica para la coordinación propuesta, y ningún elemento enlaza C-004 con una capa de entidades.\"}, \"readability\": {\"score\": 3, \"reasoning\": \"Las notas extensas de CMP01 y CMP11 repiten grupos completos de requisitos y dificultan localizar la evidencia que respalda cada responsabilidad. La presentación aparece después de operaciones en el código y las flechas convergen en CMP02 y CMP11, lo que dificulta seguir el recorrido principal. Los seis paquetes usan la misma notación, de modo que no queda clara la diferencia entre las capas exigidas por C-004 y las funciones transversales. Los nombres de los módulos de negocio y las etiquetas de las relaciones permiten seguir los flujos principales.\"}}, \"metrics\": {\"asr_coverage\": 0.6, \"unsupported_inference_rate\": 0.149}}",
      "l2_raw_response": "{\n  \"scores\": {\n    \"completeness\": {\n      \"score\": 3,\n      \"reasoning\": \"Faltan los flujos para publicar productos y añadir favoritos descritos en el alcance y las interfaces. CMP04 solo consulta el catálogo y CMP06 solo consulta favoritos e historial. CMP07 omite la eliminación por lotes y la segunda confirmación de FR-012. CMP11 concentra el acceso y la persistencia sin representar la base de datos como capa de entidades separada, tal como exige C-004. Tampoco se cubren la concurrencia de NFR-005, la capacidad de NFR-008, las pruebas con pocos datos de NFR-015, los plazos de recuperación de NFR-017 y NFR-018, ni el estudio de incidentes complejos de NFR-020. CMP01 recoge las versiones de Android y WeChat, pero omite la RAM y el almacenamiento del cliente exigidos por C-002. Las seis categorías funcionales principales, la auditoría y la observabilidad sí tienen responsables identificables. La cobertura ASR es de 12 sobre 20, tomando como conjunto NFR-001 a NFR-008, NFR-013 a NFR-020 y C-001 a C-004. Se da crédito cuando existe una responsabilidad o decisión arquitectónica concreta que aborda el requisito, aunque queden detalles pendientes. La medición de latencia y los límites de espera carecen de un diseño que respalde los objetivos de NFR-006.\"\n    },\n    \"faithfulness\": {\n      \"score\": 3,\n      \"reasoning\": \"C-004 fija cuatro capas y el diagrama añade un paquete de aplicación sin mostrar la capa de entidades. El SRS tampoco establece el despacho central de CMP02, la coordinación de disponibilidad desde CMP13 hacia CMP02 ni que la interfaz administrativa deba estar dentro del miniprograma. Los límites de espera por módulo, las consultas parametrizadas y los índices tienen objetivos pertinentes, pero son decisiones inferidas que el diagrama presenta sin distinguirlas de lo especificado. La tasa cuenta siete inferencias sin respaldo concreto sobre 47 elementos evaluados, que comprenden 13 componentes, 24 relaciones, seis paquetes y cuatro decisiones adicionales de las notas. El catálogo, los pedidos, los permisos y la auditoría sí se apoyan directamente en FR-001 a FR-006, NFR-003 y DR-006.\"\n    },\n    \"architectural_rationality\": {\n      \"score\": 3,\n      \"reasoning\": \"CMP02 concentra el acceso a todos los módulos y CMP11 concentra su persistencia. Esa dependencia compartida deja sin resolver cómo seguirían disponibles las rutas independientes ante un fallo, como exige NFR-013. CMP13 coordina la disponibilidad mediante CMP02, pero las relaciones no muestran cómo alcanza los servicios que debe reiniciar, revertir o actualizar según NFR-020. CMP12 mide los umbrales de NFR-006 y CMP11 propone índices para NFR-007, pero el diseño no explica cómo manejaría la carga concurrente de NFR-005 ni los límites de capacidad de NFR-008. La división de los servicios de negocio es coherente y las dependencias de los módulos administrativos hacia CMP10 responden a DR-006.\"\n    },\n    \"traceability\": {\n      \"score\": 3,\n      \"reasoning\": \"Los identificadores Campus_Helper-R001 a Campus_Helper-R015 y las variantes R012-A y R012-B no existen en el SRS proporcionado. Las fuentes enumeradas permiten seguir trazas como CMP05 a FR-003–FR-006 y CMP10 a DR-006. Otras trazas atribuyen responsabilidades que el componente no demuestra. La de CMP02 a C-002 y C-003 remite a restricciones del cliente, y la de CMP11 a NFR-001 remite a detección de actividad automatizada y maliciosa que su nota no describe. La relación CMP13 → CMP02 carece de evidencia específica para la coordinación propuesta, y ningún elemento enlaza C-004 con una capa de entidades.\"\n    },\n    \"readability\": {\n      \"score\": 3,\n      \"reasoning\": \"Las notas extensas de CMP01 y CMP11 repiten grupos completos de requisitos y dificultan localizar la evidencia que respalda cada responsabilidad. La presentación aparece después de operaciones en el código y las flechas convergen en CMP02 y CMP11, lo que dificulta seguir el recorrido principal. Los seis paquetes usan la misma notación, de modo que no queda clara la diferencia entre las capas exigidas por C-004 y las funciones transversales. Los nombres de los módulos de negocio y las etiquetas de las relaciones permiten seguir los flujos principales.\"\n    }\n  },\n  \"metrics\": {\n    \"asr_coverage\": 0.6,\n    \"unsupported_inference_rate\": 0.149\n  }\n}",
      "l2_normalized_json": "{\"scores\": {\"completeness\": {\"score\": 3, \"reasoning\": \"Faltan los flujos para publicar productos y añadir favoritos descritos en el alcance y las interfaces. CMP04 solo consulta el catálogo y CMP06 solo consulta favoritos e historial. CMP07 omite la eliminación por lotes y la segunda confirmación de FR-012. CMP11 concentra el acceso y la persistencia sin representar la base de datos como capa de entidades separada, tal como exige C-004. Tampoco se cubren la concurrencia de NFR-005, la capacidad de NFR-008, las pruebas con pocos datos de NFR-015, los plazos de recuperación de NFR-017 y NFR-018, ni el estudio de incidentes complejos de NFR-020. CMP01 recoge las versiones de Android y WeChat, pero omite la RAM y el almacenamiento del cliente exigidos por C-002. Las seis categorías funcionales principales, la auditoría y la observabilidad sí tienen responsables identificables. La cobertura ASR es de 12 sobre 20, tomando como conjunto NFR-001 a NFR-008, NFR-013 a NFR-020 y C-001 a C-004. Se da crédito cuando existe una responsabilidad o decisión arquitectónica concreta que aborda el requisito, aunque queden detalles pendientes. La medición de latencia y los límites de espera carecen de un diseño que respalde los objetivos de NFR-006.\"}, \"faithfulness\": {\"score\": 3, \"reasoning\": \"C-004 fija cuatro capas y el diagrama añade un paquete de aplicación sin mostrar la capa de entidades. El SRS tampoco establece el despacho central de CMP02, la coordinación de disponibilidad desde CMP13 hacia CMP02 ni que la interfaz administrativa deba estar dentro del miniprograma. Los límites de espera por módulo, las consultas parametrizadas y los índices tienen objetivos pertinentes, pero son decisiones inferidas que el diagrama presenta sin distinguirlas de lo especificado. La tasa cuenta siete inferencias sin respaldo concreto sobre 47 elementos evaluados, que comprenden 13 componentes, 24 relaciones, seis paquetes y cuatro decisiones adicionales de las notas. El catálogo, los pedidos, los permisos y la auditoría sí se apoyan directamente en FR-001 a FR-006, NFR-003 y DR-006.\"}, \"architectural_rationality\": {\"score\": 3, \"reasoning\": \"CMP02 concentra el acceso a todos los módulos y CMP11 concentra su persistencia. Esa dependencia compartida deja sin resolver cómo seguirían disponibles las rutas independientes ante un fallo, como exige NFR-013. CMP13 coordina la disponibilidad mediante CMP02, pero las relaciones no muestran cómo alcanza los servicios que debe reiniciar, revertir o actualizar según NFR-020. CMP12 mide los umbrales de NFR-006 y CMP11 propone índices para NFR-007, pero el diseño no explica cómo manejaría la carga concurrente de NFR-005 ni los límites de capacidad de NFR-008. La división de los servicios de negocio es coherente y las dependencias de los módulos administrativos hacia CMP10 responden a DR-006.\"}, \"traceability\": {\"score\": 3, \"reasoning\": \"Los identificadores Campus_Helper-R001 a Campus_Helper-R015 y las variantes R012-A y R012-B no existen en el SRS proporcionado. Las fuentes enumeradas permiten seguir trazas como CMP05 a FR-003–FR-006 y CMP10 a DR-006. Otras trazas atribuyen responsabilidades que el componente no demuestra. La de CMP02 a C-002 y C-003 remite a restricciones del cliente, y la de CMP11 a NFR-001 remite a detección de actividad automatizada y maliciosa que su nota no describe. La relación CMP13 → CMP02 carece de evidencia específica para la coordinación propuesta, y ningún elemento enlaza C-004 con una capa de entidades.\"}, \"readability\": {\"score\": 3, \"reasoning\": \"Las notas extensas de CMP01 y CMP11 repiten grupos completos de requisitos y dificultan localizar la evidencia que respalda cada responsabilidad. La presentación aparece después de operaciones en el código y las flechas convergen en CMP02 y CMP11, lo que dificulta seguir el recorrido principal. Los seis paquetes usan la misma notación, de modo que no queda clara la diferencia entre las capas exigidas por C-004 y las funciones transversales. Los nombres de los módulos de negocio y las etiquetas de las relaciones permiten seguir los flujos principales.\"}}, \"metrics\": {\"asr_coverage\": 0.6, \"unsupported_inference_rate\": 0.149}}",
      "l2_format_repaired": false,
      "l2_error": null,
      "l2_requirement_coverage": 1.0,
      "l2_requirement_coverage_percent": 100.0,
      "l2_requirement_coverage_status": "completed",
      "l2_requirement_coverage_error": null,
      "l2_requirement_coverage_version": "reqcov-main-responsibility-v1",
      "l2_requirement_count": 16,
      "l2_covered_requirement_count": 16,
      "l2_requirement_assessments_json": "[{\"req_id\": \"Campus_Helper-R001\", \"main_responsibility\": \"Descubrimiento de productos por popularidad y categoría, con acceso al detalle para invitados y usuarios registrados.\", \"covered\": 1, \"evidence\": [\"component \\\"Catálogo de productos\\\" as CMP04\", \"Servir a invitados y usuarios registrados la exploración de productos por popularidad y categoría y la vista de detalle.\"], \"reason\": \"El catálogo ofrece ambas formas de exploración y la vista de detalle a los dos tipos de usuario.\"}, {\"req_id\": \"Campus_Helper-R002\", \"main_responsibility\": \"Gestión del ciclo de vida de los pedidos de usuarios autenticados, con validación y persistencia de cambios.\", \"covered\": 1, \"evidence\": [\"Crear pedidos de usuarios autenticados, validar entradas y estados, permitir modificar observaciones antes de la entrega o finalización, confirmar pedidos recibidos que permanezcan incompletos y cancelar pedidos antes de la entrega.\", \"CMP05 --> CMP11 : order_persistence\"], \"reason\": \"El servicio de pedidos gestiona las operaciones y sus condiciones de estado, valida las entradas y se conecta con la capa de persistencia.\"}, {\"req_id\": \"Campus_Helper-R003\", \"main_responsibility\": \"Consulta de favoritos e historial de pedidos propios en el centro personal del usuario autenticado.\", \"covered\": 1, \"evidence\": [\"component \\\"Centro personal\\\" as CMP06\", \"Consultar los productos favoritos y el historial de pedidos y limitar ambas consultas al usuario autenticado.\"], \"reason\": \"El centro personal reúne ambas consultas y limita sus resultados al usuario autenticado.\"}, {\"req_id\": \"Campus_Helper-R004\", \"main_responsibility\": \"Gestión de productos reservada a administradores, con vista general, detalle, búsqueda, modificación y eliminación.\", \"covered\": 1, \"evidence\": [\"Ofrecer a administradores la vista del estado general de los productos, la inspección de detalles, la búsqueda, la modificación y la eliminación.\", \"CMP02 --> CMP07 : authorized_product_management_request\"], \"reason\": \"El módulo administrativo de productos ofrece las operaciones indicadas y recibe solicitudes autorizadas.\"}, {\"req_id\": \"Campus_Helper-R005\", \"main_responsibility\": \"Listado, consulta de detalle y modificación de pedidos con permisos de administrador.\", \"covered\": 1, \"evidence\": [\"Ofrecer a administradores el listado, la consulta de detalle y la modificación de pedidos.\", \"CMP02 --> CMP08 : authorized_order_management_request\"], \"reason\": \"El módulo administrativo de pedidos reúne las tres operaciones y recibe solicitudes autorizadas.\"}, {\"req_id\": \"Campus_Helper-R006\", \"main_responsibility\": \"Listado, consulta de detalle y modificación de usuarios con permisos de administrador.\", \"covered\": 1, \"evidence\": [\"Ofrecer a administradores el listado, la consulta de detalle y la modificación de usuarios con acceso restringido a su información.\", \"CMP02 --> CMP09 : authorized_user_management_request\"], \"reason\": \"El módulo administrativo de usuarios reúne las tres operaciones y restringe el acceso a la información.\"}, {\"req_id\": \"Campus_Helper-R007\", \"main_responsibility\": \"Registro de operaciones administrativas y recuperación de registros mediante múltiples criterios de búsqueda.\", \"covered\": 1, \"evidence\": [\"Recibir y conservar registros de las operaciones administrativas del servidor y recuperar los registros mediante consultas que combinan múltiples condiciones de búsqueda.\", \"CMP10 --> CMP11 : audit_log_persistence_and_search\"], \"reason\": \"El componente de auditoría registra las operaciones y utiliza la capa de datos para conservarlas y consultarlas por varios criterios.\"}, {\"req_id\": \"Campus_Helper-R008\", \"main_responsibility\": \"Autenticación y control de permisos diferenciados para invitados, usuarios registrados y administradores.\", \"covered\": 1, \"evidence\": [\"CMP02 --> CMP03 : authentication_and_authorization\", \"Autenticar usuarios y resolver permisos para invitados, usuarios registrados que participan como compradores o vendedores y administradores.\"], \"reason\": \"El despacho delega la autenticación y la autorización al componente que distingue los tipos de usuario e identifica la participación como comprador o vendedor.\"}, {\"req_id\": \"Campus_Helper-R009\", \"main_responsibility\": \"Detección de actividad automatizada y maliciosa, validación de entradas en el servidor y protección contra inyección SQL.\", \"covered\": 1, \"evidence\": [\"Validar parámetros en el servidor, distinguir actividad humana y automatizada, detectar comportamiento malicioso\", \"usar consultas parametrizadas para proteger contra la inyección SQL\"], \"reason\": \"El punto de entrada asume la validación y la detección de actividad maliciosa o automatizada, y la capa de datos incorpora consultas parametrizadas.\"}, {\"req_id\": \"Campus_Helper-R010\", \"main_responsibility\": \"Protección de la información personal mediante control de acceso y revisión de los datos al persistirlos.\", \"covered\": 1, \"evidence\": [\"establecer la identidad con la que se acota el acceso a datos personales\", \"Restringir las lecturas y escrituras al alcance autorizado, revisar los datos antes o durante la persistencia\"], \"reason\": \"La identidad delimita el acceso a información personal, y la capa de datos aplica ese alcance y revisa los datos antes o durante el almacenamiento.\"}, {\"req_id\": \"Campus_Helper-R011\", \"main_responsibility\": \"Control de la latencia de respuesta en periodos normales y de alta demanda, incluidas las búsquedas por número o nombre fuera de picos.\", \"covered\": 1, \"evidence\": [\"acotar los tiempos de espera por módulo\", \"optimizar la búsqueda por número o nombre mediante índices adecuados.\", \"Medir el cumplimiento del 95 % dentro de 1,5 segundos en periodos normales y 4 segundos en periodos de alta demanda, y verificar el límite de 3 segundos para búsquedas por número o nombre fuera de picos.\"], \"reason\": \"El despacho limita la espera por módulo, la capa de datos acelera las búsquedas mediante índices y el componente de observabilidad mide los tiempos en cada escenario.\"}, {\"req_id\": \"Campus_Helper-R012-A\", \"main_responsibility\": \"Detección de entradas inválidas, contención de fallos y recuperación de servicios mediante reinicio, reversión o actualización de emergencia.\", \"covered\": 1, \"evidence\": [\"Validar parámetros en el servidor\", \"contener sus fallos para que las rutas independientes sigan disponibles.\", \"Usar diagnósticos de ejecución para localizar módulos afectados y coordinar su reinicio, reversión o actualización de emergencia, manteniendo disponibles los módulos independientes.\"], \"reason\": \"El despacho valida las entradas y contiene los fallos, mientras que el componente de recuperación coordina las intervenciones sobre los módulos afectados.\"}, {\"req_id\": \"Campus_Helper-R012-B\", \"main_responsibility\": \"Recopilación y correlación de métricas y registros de ejecución para localizar fallos.\", \"covered\": 1, \"evidence\": [\"Recopilar y correlacionar métricas y registros de recursos del servidor, tiempos de respuesta, tasas de solicitudes, códigos de error, actividad de base de datos, middleware y almacenamiento para localizar fallos.\", \"CMP02 --> CMP12 : request_metrics_and_error_logs\", \"CMP11 --> CMP12 : database_and_storage_telemetry\"], \"reason\": \"El componente de observabilidad reúne la telemetría del despacho y de la capa de datos y tiene asignada su correlación para localizar fallos.\"}, {\"req_id\": \"Campus_Helper-R013\", \"main_responsibility\": \"Separación de responsabilidades mediante límites de módulo desacoplados y puntos de extensión para futuras mejoras.\", \"covered\": 1, \"evidence\": [\"Mantener contratos y puntos de extensión para el despacho\", \"Proporcionar interfaces de acceso y almacenamiento para productos, favoritos, pedidos, usuarios y registros de auditoría.\", \"CMP02 --> CMP04 : product_discovery_request\", \"CMP02 --> CMP05 : authenticated_order_request\"], \"reason\": \"El despacho comunica con módulos de negocio diferenciados mediante contratos y ofrece puntos de extensión. Las interfaces de datos delimitan el acceso a la persistencia.\"}, {\"req_id\": \"Campus_Helper-R014\", \"main_responsibility\": \"Interacción coherente y fácil de descubrir, con navegación y ayuda que faciliten el aprendizaje y el uso.\", \"covered\": 1, \"evidence\": [\"Presentar las funciones del catálogo, pedidos, centro personal y administración mediante un estilo visual uniforme, accesos fáciles de encontrar, navegación y ayuda contextual.\"], \"reason\": \"El componente de presentación asume el estilo común, la facilidad para encontrar funciones, la navegación y la ayuda contextual.\"}, {\"req_id\": \"Campus_Helper-R015\", \"main_responsibility\": \"Prestación de servicios mediante un miniprograma de WeChat para Android 5.0 o posterior y WeChat 8.0 o posterior.\", \"covered\": 1, \"evidence\": [\"component \\\"Miniprograma de WeChat\\\" as CMP01\", \"CMP01 --> CMP02 : service_request\", \"Operar en Android 5.0 o posterior con WeChat 8.0 o posterior.\"], \"reason\": \"El miniprograma es el cliente conectado al despacho de solicitudes y su anotación especifica el entorno requerido.\"}]",
      "l2_requirement_coverage_raw_response": "{\n  \"requirement_assessments\": [\n    {\n      \"req_id\": \"Campus_Helper-R001\",\n      \"main_responsibility\": \"Descubrimiento de productos por popularidad y categoría, con acceso al detalle para invitados y usuarios registrados.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"Catálogo de productos\\\" as CMP04\",\n        \"Servir a invitados y usuarios registrados la exploración de productos por popularidad y categoría y la vista de detalle.\"\n      ],\n      \"reason\": \"El catálogo ofrece ambas formas de exploración y la vista de detalle a los dos tipos de usuario.\"\n    },\n    {\n      \"req_id\": \"Campus_Helper-R002\",\n      \"main_responsibility\": \"Gestión del ciclo de vida de los pedidos de usuarios autenticados, con validación y persistencia de cambios.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Crear pedidos de usuarios autenticados, validar entradas y estados, permitir modificar observaciones antes de la entrega o finalización, confirmar pedidos recibidos que permanezcan incompletos y cancelar pedidos antes de la entrega.\",\n        \"CMP05 --> CMP11 : order_persistence\"\n      ],\n      \"reason\": \"El servicio de pedidos gestiona las operaciones y sus condiciones de estado, valida las entradas y se conecta con la capa de persistencia.\"\n    },\n    {\n      \"req_id\": \"Campus_Helper-R003\",\n      \"main_responsibility\": \"Consulta de favoritos e historial de pedidos propios en el centro personal del usuario autenticado.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"Centro personal\\\" as CMP06\",\n        \"Consultar los productos favoritos y el historial de pedidos y limitar ambas consultas al usuario autenticado.\"\n      ],\n      \"reason\": \"El centro personal reúne ambas consultas y limita sus resultados al usuario autenticado.\"\n    },\n    {\n      \"req_id\": \"Campus_Helper-R004\",\n      \"main_responsibility\": \"Gestión de productos reservada a administradores, con vista general, detalle, búsqueda, modificación y eliminación.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Ofrecer a administradores la vista del estado general de los productos, la inspección de detalles, la búsqueda, la modificación y la eliminación.\",\n        \"CMP02 --> CMP07 : authorized_product_management_request\"\n      ],\n      \"reason\": \"El módulo administrativo de productos ofrece las operaciones indicadas y recibe solicitudes autorizadas.\"\n    },\n    {\n      \"req_id\": \"Campus_Helper-R005\",\n      \"main_responsibility\": \"Listado, consulta de detalle y modificación de pedidos con permisos de administrador.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Ofrecer a administradores el listado, la consulta de detalle y la modificación de pedidos.\",\n        \"CMP02 --> CMP08 : authorized_order_management_request\"\n      ],\n      \"reason\": \"El módulo administrativo de pedidos reúne las tres operaciones y recibe solicitudes autorizadas.\"\n    },\n    {\n      \"req_id\": \"Campus_Helper-R006\",\n      \"main_responsibility\": \"Listado, consulta de detalle y modificación de usuarios con permisos de administrador.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Ofrecer a administradores el listado, la consulta de detalle y la modificación de usuarios con acceso restringido a su información.\",\n        \"CMP02 --> CMP09 : authorized_user_management_request\"\n      ],\n      \"reason\": \"El módulo administrativo de usuarios reúne las tres operaciones y restringe el acceso a la información.\"\n    },\n    {\n      \"req_id\": \"Campus_Helper-R007\",\n      \"main_responsibility\": \"Registro de operaciones administrativas y recuperación de registros mediante múltiples criterios de búsqueda.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Recibir y conservar registros de las operaciones administrativas del servidor y recuperar los registros mediante consultas que combinan múltiples condiciones de búsqueda.\",\n        \"CMP10 --> CMP11 : audit_log_persistence_and_search\"\n      ],\n      \"reason\": \"El componente de auditoría registra las operaciones y utiliza la capa de datos para conservarlas y consultarlas por varios criterios.\"\n    },\n    {\n      \"req_id\": \"Campus_Helper-R008\",\n      \"main_responsibility\": \"Autenticación y control de permisos diferenciados para invitados, usuarios registrados y administradores.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"CMP02 --> CMP03 : authentication_and_authorization\",\n        \"Autenticar usuarios y resolver permisos para invitados, usuarios registrados que participan como compradores o vendedores y administradores.\"\n      ],\n      \"reason\": \"El despacho delega la autenticación y la autorización al componente que distingue los tipos de usuario e identifica la participación como comprador o vendedor.\"\n    },\n    {\n      \"req_id\": \"Campus_Helper-R009\",\n      \"main_responsibility\": \"Detección de actividad automatizada y maliciosa, validación de entradas en el servidor y protección contra inyección SQL.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Validar parámetros en el servidor, distinguir actividad humana y automatizada, detectar comportamiento malicioso\",\n        \"usar consultas parametrizadas para proteger contra la inyección SQL\"\n      ],\n      \"reason\": \"El punto de entrada asume la validación y la detección de actividad maliciosa o automatizada, y la capa de datos incorpora consultas parametrizadas.\"\n    },\n    {\n      \"req_id\": \"Campus_Helper-R010\",\n      \"main_responsibility\": \"Protección de la información personal mediante control de acceso y revisión de los datos al persistirlos.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"establecer la identidad con la que se acota el acceso a datos personales\",\n        \"Restringir las lecturas y escrituras al alcance autorizado, revisar los datos antes o durante la persistencia\"\n      ],\n      \"reason\": \"La identidad delimita el acceso a información personal, y la capa de datos aplica ese alcance y revisa los datos antes o durante el almacenamiento.\"\n    },\n    {\n      \"req_id\": \"Campus_Helper-R011\",\n      \"main_responsibility\": \"Control de la latencia de respuesta en periodos normales y de alta demanda, incluidas las búsquedas por número o nombre fuera de picos.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"acotar los tiempos de espera por módulo\",\n        \"optimizar la búsqueda por número o nombre mediante índices adecuados.\",\n        \"Medir el cumplimiento del 95 % dentro de 1,5 segundos en periodos normales y 4 segundos en periodos de alta demanda, y verificar el límite de 3 segundos para búsquedas por número o nombre fuera de picos.\"\n      ],\n      \"reason\": \"El despacho limita la espera por módulo, la capa de datos acelera las búsquedas mediante índices y el componente de observabilidad mide los tiempos en cada escenario.\"\n    },\n    {\n      \"req_id\": \"Campus_Helper-R012-A\",\n      \"main_responsibility\": \"Detección de entradas inválidas, contención de fallos y recuperación de servicios mediante reinicio, reversión o actualización de emergencia.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Validar parámetros en el servidor\",\n        \"contener sus fallos para que las rutas independientes sigan disponibles.\",\n        \"Usar diagnósticos de ejecución para localizar módulos afectados y coordinar su reinicio, reversión o actualización de emergencia, manteniendo disponibles los módulos independientes.\"\n      ],\n      \"reason\": \"El despacho valida las entradas y contiene los fallos, mientras que el componente de recuperación coordina las intervenciones sobre los módulos afectados.\"\n    },\n    {\n      \"req_id\": \"Campus_Helper-R012-B\",\n      \"main_responsibility\": \"Recopilación y correlación de métricas y registros de ejecución para localizar fallos.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Recopilar y correlacionar métricas y registros de recursos del servidor, tiempos de respuesta, tasas de solicitudes, códigos de error, actividad de base de datos, middleware y almacenamiento para localizar fallos.\",\n        \"CMP02 --> CMP12 : request_metrics_and_error_logs\",\n        \"CMP11 --> CMP12 : database_and_storage_telemetry\"\n      ],\n      \"reason\": \"El componente de observabilidad reúne la telemetría del despacho y de la capa de datos y tiene asignada su correlación para localizar fallos.\"\n    },\n    {\n      \"req_id\": \"Campus_Helper-R013\",\n      \"main_responsibility\": \"Separación de responsabilidades mediante límites de módulo desacoplados y puntos de extensión para futuras mejoras.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Mantener contratos y puntos de extensión para el despacho\",\n        \"Proporcionar interfaces de acceso y almacenamiento para productos, favoritos, pedidos, usuarios y registros de auditoría.\",\n        \"CMP02 --> CMP04 : product_discovery_request\",\n        \"CMP02 --> CMP05 : authenticated_order_request\"\n      ],\n      \"reason\": \"El despacho comunica con módulos de negocio diferenciados mediante contratos y ofrece puntos de extensión. Las interfaces de datos delimitan el acceso a la persistencia.\"\n    },\n    {\n      \"req_id\": \"Campus_Helper-R014\",\n      \"main_responsibility\": \"Interacción coherente y fácil de descubrir, con navegación y ayuda que faciliten el aprendizaje y el uso.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"Presentar las funciones del catálogo, pedidos, centro personal y administración mediante un estilo visual uniforme, accesos fáciles de encontrar, navegación y ayuda contextual.\"\n      ],\n      \"reason\": \"El componente de presentación asume el estilo común, la facilidad para encontrar funciones, la navegación y la ayuda contextual.\"\n    },\n    {\n      \"req_id\": \"Campus_Helper-R015\",\n      \"main_responsibility\": \"Prestación de servicios mediante un miniprograma de WeChat para Android 5.0 o posterior y WeChat 8.0 o posterior.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"Miniprograma de WeChat\\\" as CMP01\",\n        \"CMP01 --> CMP02 : service_request\",\n        \"Operar en Android 5.0 o posterior con WeChat 8.0 o posterior.\"\n      ],\n      \"reason\": \"El miniprograma es el cliente conectado al despacho de solicitudes y su anotación especifica el entorno requerido.\"\n    }\n  ]\n}",
      "l2_input_signature": "93f9140e44479983249b6171aa8bc4b6456956b9e1dc901901fc4907fd30c601",
      "judge_metadata": {
        "transport": "codex-cli",
        "auth": "chatgpt",
        "model": "gpt-6.2-sol",
        "reasoning_effort": "medium"
      }
    }
  },
  "hashes": {
    "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/R2ABench/Dataset/E-R2A/JAVA/Campus_Helper/req_final.jsonl": "4ce8344c9d8e7c2de5a66b537172662f3847f640ca1f009b3a14d06d4178d843",
    "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/R2ABench/Dataset/E-R2A/JAVA/Campus_Helper/AD/ad.puml": "82b31c5a464b01e451968c74f2bd47c334e8e1295bf959c6667cb6e5e5b07bf2",
    "experimentos/contexto_jsonl_codex_v1/salidas/JAVA/Campus_Helper/3_modelo_validado.json": "64a6accb78a6d34df754ae21fcc235b806c72fb4141ece877aa74f220327bce7",
    "experimentos/contexto_jsonl_codex_v1/salidas/JAVA/Campus_Helper/4_codigo_final.puml": "3c2a26c72fa640ad5bb77a92a4c573c8dae2a717dff4045f3728ab014726e3f6",
    "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/R2ABench/Dataset/E-R2A/JAVA/Campus_Helper/checked_srs.md": "a09aebd2fffa22d1442484de315a40a2f945f5de76c26428fa932b899f554f84"
  }
}
```


## Tabla comparativa

| # | Lenguaje | Proyecto | Estado operativo | \|R\| entrada | \|R_A\| | \|C\| | \|K\| | Cobertura(R_A) | Revisión estructural | Render SVG | Nodos GT | Relaciones GT | \|C\|/Nodos GT | \|K\|/Rel. GT |
|---:|---|---|---|---:|---:|---:|---:|---:|:---:|:---:|---:|---:|---:|---:|
| 1 | JAVA | Campus_Helper | F3 aceptado | 16 | 16 | 13 | 24 | 100.0 % | Conforme | Satisfactorio | 38 | 12 | 0.34 | 2.00 |
| | | **Promedio** | | 16 | 16 | 13 | 24 | 100.0 % | | | 38 | 12 | 0.34 | 2.00 |

## Evaluación R2ABench

L1 jerárquico usa proporciones de 0 a 1. Las cinco dimensiones de L2 usan escala de 1 a 5. ReqCov se informa en porcentaje.

| Proyecto | L1 | Precisión | Recall | F1 | L2 | Completitud | Fidelidad al SRS | Racionalidad | Trazabilidad | Legibilidad | ReqCov % |
|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|
| JAVA/Campus_Helper | passed | 0.542 | 0.600 | 0.569 | passed | 3 | 3 | 3 | 3 | 3 | 100.0 |

## Estadísticas descriptivas

| Métrica | n | Media | Mediana | Mín. | Máx. |
|---|---:|---:|---:|---:|---:|
| \|R_A\| (requisitos del modelo) | 1 | 16.0 | 16.0 | 16.0 | 16.0 |
| \|C\| (componentes generados) | 1 | 13.0 | 13.0 | 13.0 | 13.0 |
| \|K\| (conectores generados) | 1 | 24.0 | 24.0 | 24.0 | 24.0 |
| Cobertura(R_A) % | 1 | 100.0 | 100.0 | 100.0 | 100.0 |
| Nodos GT | 1 | 38.0 | 38.0 | 38.0 | 38.0 |
| Relaciones GT | 1 | 12.0 | 12.0 | 12.0 | 12.0 |
| \|C\| / Nodos GT | 1 | 0.34 | 0.34 | 0.34 | 0.34 |
| \|K\| / Relaciones GT | 1 | 2.00 | 2.00 | 2.00 | 2.00 |

## Desglose del Ground Truth (`AD/ad.puml`)

| Proyecto | `rectangle` | `component` | `database` | `package` | `node` | `interface` | **Nodos** | `-->` | `..>` | `--` | `..` | **Relaciones** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Campus_Helper | 27 | 0 | 1 | 8 | 2 | 0 | **38** | 5 | 0 | 2 | 5 | **12** |
| **Promedio** | 27.0 | 0.0 | 1.0 | 8.0 | 2.0 | 0.0 | 38.0 | 5.0 | 0.0 | 2.0 | 5.0 | 12.0 |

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
