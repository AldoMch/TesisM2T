# Resultados de validación: 1 proyecto E-R2A

Generado por `fase5_reporte_validacion.py` el 2026-11-23 17:13 (America/Lima).

## Resumen

- Proyectos E-R2A evaluados: **1**
- Modelos aceptados en la fase 3 (`3_modelo_validado.json`): **1/1**
- Modelos con Cobertura(R_A) = 100 %: **1/1**
- Salidas elegibles conformes a gramática local: **1/1**
- Archivos históricos inspeccionados por separado: **0**
- PlantUML renderizados a SVG: **0/1**
- Proyectos con F3, conservación, gramática y fidelidad aprobados: **1/1**
- Renderizador: deshabilitado mediante --sin-render

Unidad: carpeta de proyecto; no hay identificadores de intento en estas salidas.
Hashes identifican contenido, no demuestran procedencia común.

| Proyecto | F2/F3 | Conservación | Gramática local | Fidelidad | Motor/sintaxis | Render | Referencia | L1 | L2 |
|---|---|---|---|---|---|---|---|---|---|
| Python/easylatex | passed | passed | passed | passed | not_run | not_run | passed | passed | passed |

Total carpetas: 1; elegibles tras F3: 1.
- prior: passed 1/1 totales; evaluados 1/1; estados {'passed': 1}.
- requirements: passed 1/1 totales; evaluados 1/1; estados {'passed': 1}.
- grammar: passed 1/1 totales; evaluados 1/1; estados {'passed': 1}.
- fidelity: passed 1/1 totales; evaluados 1/1; estados {'passed': 1}.
- syntax: passed 0/1 totales; evaluados 0/1; estados {'not_run': 1}.
- render: passed 0/1 totales; evaluados 0/1; estados {'not_run': 1}.
- reference: passed 1/1 totales; evaluados 1/1; estados {'passed': 1}.
- l1: passed 1/1 totales; evaluados 1/1; estados {'passed': 1}.
- l2: passed 1/1 totales; evaluados 1/1; estados {'passed': 1}.

### Diferencias y evidencias por proyecto

#### Python/easylatex

Procedencia: unverified: sin manifiesto de intento. ID de ejecución: desconocido.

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
      "comp-api-gateway": "compapigateway",
      "comp-auth-service": "compauthservice",
      "comp-collab-service": "compcollabservice",
      "comp-data-persistence": "compdatapersistence",
      "comp-latex-engine": "complatexengine",
      "comp-recognition-service": "comprecognitionservice",
      "comp-version-service": "compversionservice",
      "comp-web-client": "compwebclient"
    },
    "status": "passed"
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
    "syntax": {
      "status": "not_run",
      "reason": "Deshabilitado mediante --sin-render."
    },
    "render": {
      "status": "not_run",
      "reason": "Deshabilitado mediante --sin-render."
    }
  },
  "l1": {
    "status": "passed",
    "metric_variant": "l1-hierarchy-offline-v1",
    "metrics": {
      "l1_metric_version": "l1-hierarchy-offline-v1",
      "l1_status": "completed",
      "l1_reference_node_count": 22,
      "l1_predicted_node_count": 8,
      "l1_reference_edge_count": 3,
      "l1_predicted_edge_count": 11,
      "l1_node_coverage": 0.727273,
      "l1_gen_precision": 0.875,
      "l1_edge_precision": 0.363636,
      "l1_edge_recall": 0.333333,
      "l1_edge_f1": 0.347826,
      "l1_boundary_accuracy": 1.0,
      "l1_matched_group_count": 6,
      "l1_structural_similarity": 64.0,
      "l1_structural_discrepancy": 18,
      "l1_structural_denominator": 50,
      "l1_unmatched_reference_node_count": 7,
      "l1_unmatched_predicted_node_count": 2,
      "l1_matched_node_count": 6,
      "l1_layer_disagreement_count": 0,
      "l1_unmatched_reference_edge_count": 2,
      "l1_unmatched_predicted_edge_count": 7,
      "l1_comparable_reference_edge_count": 3,
      "l1_comparable_predicted_edge_count": 11,
      "l1_covered_reference_edge_count": 1,
      "l1_supported_predicted_edge_count": 4,
      "l1_excluded_internal_reference_edge_count": 0,
      "l1_excluded_internal_predicted_edge_count": 0,
      "l1_reference_grouping_node_count": 0,
      "l1_reference_container_edge_count": 0,
      "l1_reference_undirected_edge_count": 0,
      "l1_reference_duplicate_edge_count": 0,
      "l1_reference_layout_edge_count": 0,
      "l1_predicted_grouping_node_count": 0,
      "l1_predicted_container_edge_count": 0,
      "l1_predicted_undirected_edge_count": 0,
      "l1_predicted_duplicate_edge_count": 0,
      "l1_predicted_layout_edge_count": 0,
      "l1_alignment_metric_version": "l1-correspondence-v2",
      "l1_reference_graph_node_count": 22,
      "l1_reference_unanchored_edge_count": 1,
      "l1_reference_included_container_edge_count": 0,
      "l1_predicted_graph_node_count": 8,
      "l1_predicted_unanchored_edge_count": 6,
      "l1_predicted_included_container_edge_count": 0,
      "l1_god_ratio": 0.125
    },
    "edge_audit": {
      "precision": 0.36363636363636365,
      "recall": 0.3333333333333333,
      "f1": 0.34782608695652173,
      "reference_edges": [
        [
          "Global::Application Layer / Backend Services",
          "Global::Data Layer / Storage"
        ],
        [
          "Global::Presentation Layer / Frontend",
          "Global::Application Layer / Backend Services"
        ],
        [
          "Global::User Layer / Client Layer",
          "Global::Presentation Layer / Frontend"
        ]
      ],
      "predicted_edges": [
        [
          "Global::API & Security Gateway",
          "Global::Authentication and Account Service"
        ],
        [
          "Global::API & Security Gateway",
          "Global::Document Ingestion & Recognition Service"
        ],
        [
          "Global::API & Security Gateway",
          "Global::LaTeX Rendering & Export Engine"
        ],
        [
          "Global::API & Security Gateway",
          "Global::Project & Collaboration Service"
        ],
        [
          "Global::API & Security Gateway",
          "Global::Version Control Service"
        ],
        [
          "Global::Authentication and Account Service",
          "Global::Data Persistence Layer"
        ],
        [
          "Global::Document Ingestion & Recognition Service",
          "Global::Data Persistence Layer"
        ],
        [
          "Global::Project & Collaboration Service",
          "Global::Data Persistence Layer"
        ],
        [
          "Global::Project & Collaboration Service",
          "Global::Version Control Service"
        ],
        [
          "Global::Version Control Service",
          "Global::Data Persistence Layer"
        ],
        [
          "Global::Web Client Application",
          "Global::API & Security Gateway"
        ]
      ],
      "covered_reference_edges": [
        [
          "Global::Application Layer / Backend Services",
          "Global::Data Layer / Storage"
        ]
      ],
      "supported_predicted_edges": [
        [
          "Global::Authentication and Account Service",
          "Global::Data Persistence Layer"
        ],
        [
          "Global::Document Ingestion & Recognition Service",
          "Global::Data Persistence Layer"
        ],
        [
          "Global::Project & Collaboration Service",
          "Global::Data Persistence Layer"
        ],
        [
          "Global::Version Control Service",
          "Global::Data Persistence Layer"
        ]
      ],
      "unmatched_reference_edges": [
        [
          "Global::Presentation Layer / Frontend",
          "Global::Application Layer / Backend Services"
        ],
        [
          "Global::User Layer / Client Layer",
          "Global::Presentation Layer / Frontend"
        ]
      ],
      "unmatched_predicted_edges": [
        [
          "Global::API & Security Gateway",
          "Global::Authentication and Account Service"
        ],
        [
          "Global::API & Security Gateway",
          "Global::Document Ingestion & Recognition Service"
        ],
        [
          "Global::API & Security Gateway",
          "Global::LaTeX Rendering & Export Engine"
        ],
        [
          "Global::API & Security Gateway",
          "Global::Project & Collaboration Service"
        ],
        [
          "Global::API & Security Gateway",
          "Global::Version Control Service"
        ],
        [
          "Global::Project & Collaboration Service",
          "Global::Version Control Service"
        ],
        [
          "Global::Web Client Application",
          "Global::API & Security Gateway"
        ]
      ],
      "internal_reference_edges": [],
      "internal_predicted_edges": [],
      "reference_witnesses": [
        {
          "edge_index": 0,
          "counterpart_index": 6,
          "source_group": 0,
          "target_group": 4
        }
      ],
      "predicted_witnesses": [
        {
          "edge_index": 5,
          "counterpart_index": 0,
          "source_group": 3,
          "target_group": 4
        },
        {
          "edge_index": 6,
          "counterpart_index": 0,
          "source_group": 0,
          "target_group": 4
        },
        {
          "edge_index": 7,
          "counterpart_index": 0,
          "source_group": 2,
          "target_group": 4
        },
        {
          "edge_index": 9,
          "counterpart_index": 0,
          "source_group": 1,
          "target_group": 4
        }
      ],
      "reference_endpoint_anchors": {
        "Application Layer / Backend Services::AI Module": [
          0
        ],
        "Application Layer / Backend Services::AI Module::Image Pre-processing Module": [],
        "Application Layer / Backend Services::AI Module::LaTeX Generation Module": [],
        "Application Layer / Backend Services::AI Module::Result Processing Module": [],
        "Application Layer / Backend Services::File Processing Service": [
          0
        ],
        "Application Layer / Backend Services::Project Management Service": [
          1,
          2
        ],
        "Application Layer / Backend Services::Project Management Service::Collaboration & Permissions Service": [
          2
        ],
        "Application Layer / Backend Services::Project Management Service::Project Basic Services": [
          2
        ],
        "Application Layer / Backend Services::User Management Service": [
          3
        ],
        "Data Layer / Storage::Project & Article Info": [
          4
        ],
        "Data Layer / Storage::Team Learning Data": [
          4
        ],
        "Data Layer / Storage::User Information": [
          4
        ],
        "Global::Application Layer / Backend Services": [
          0,
          1,
          2,
          3
        ],
        "Global::Data Layer / Storage": [
          4
        ],
        "Global::Presentation Layer / Frontend": [
          5
        ],
        "Global::User Layer / Client Layer": [],
        "Presentation Layer / Frontend::File Upload Interface": [
          5
        ],
        "Presentation Layer / Frontend::LaTeX Rendering Interface": [
          5
        ],
        "Presentation Layer / Frontend::Registration & Login Interface": [
          5
        ],
        "Presentation Layer / Frontend::Workspace Interface": [
          5
        ],
        "User Layer / Client Layer::Mobile Browser": [],
        "User Layer / Client Layer::PC Browser": []
      },
      "predicted_endpoint_anchors": {
        "Global::API & Security Gateway": [],
        "Global::Authentication and Account Service": [
          3
        ],
        "Global::Data Persistence Layer": [
          4
        ],
        "Global::Document Ingestion & Recognition Service": [
          0
        ],
        "Global::LaTeX Rendering & Export Engine": [],
        "Global::Project & Collaboration Service": [
          2
        ],
        "Global::Version Control Service": [
          1
        ],
        "Global::Web Client Application": [
          5
        ]
      },
      "reference_unanchored_edges": [
        [
          "Global::User Layer / Client Layer",
          "Global::Presentation Layer / Frontend"
        ]
      ],
      "predicted_unanchored_edges": [
        [
          "Global::API & Security Gateway",
          "Global::Authentication and Account Service"
        ],
        [
          "Global::API & Security Gateway",
          "Global::Document Ingestion & Recognition Service"
        ],
        [
          "Global::API & Security Gateway",
          "Global::LaTeX Rendering & Export Engine"
        ],
        [
          "Global::API & Security Gateway",
          "Global::Project & Collaboration Service"
        ],
        [
          "Global::API & Security Gateway",
          "Global::Version Control Service"
        ],
        [
          "Global::Web Client Application",
          "Global::API & Security Gateway"
        ]
      ]
    },
    "alignment_source": "judge",
    "alignment_file": "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/fase5/resultados/codex/proyectos/Python/easylatex/evidencias_benchmark/l1-0241db68b8ced2f2ed3e1144d3024f78512fd13b9d2210c6e8d5ff6df4b96cb7.json",
    "alignment_provenance": {
      "fingerprint": "51b2235430aefc61863357bef5e1834e23a1f9ab8d217dda180c36722e8aa09b",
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
    "alignment_data_sha256": "536f47ba655e8dbae08a61adebb838414dea891257758f43a56241cfd86e8e79"
  },
  "l2": {
    "status": "passed",
    "model": "gpt-6.2-sol",
    "source": "judge",
    "evidence_file": "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/fase5/resultados/codex/proyectos/Python/easylatex/evidencias_benchmark/l2-4f1ca27166c0fab78b507107a54ae02d06e77794493ed696983c8eaf8192527c.json",
    "metrics": {
      "l2_status": "completed",
      "l2_completeness_score": 2,
      "l2_completeness_reasoning": "El servicio de ingesta y reconocimiento no muestra los formatos admitidos, el procesamiento de varias hojas ni la generación de LaTeX (FR-001 a FR-004, NFR-006). Tampoco se representan la edición conectada a la vista previa en tiempo real (FR-012 y FR-013), los roles de propietario y colaborador (NFR-009), las defensas web (NFR-010), la base de datos relacional (C-008) ni el entorno de ejecución (C-009 y C-010). El diagrama sí asigna responsabilidades de cuentas, colaboración, versiones, renderizado, exportación y persistencia, pero deja sin tratar los objetivos de precisión, latencia y concurrencia de NFR-001 a NFR-004.",
      "l2_faithfulness_score": 2,
      "l2_faithfulness_reasoning": "La SRS respalda una interfaz externa HTTP/REST (C-011), APIs internas y navegadores compatibles con WebSocket (C-001). El diagrama añade una pasarela dedicada, gRPC en seis relaciones y almacenamiento de blobs en la relación de reconocimiento con persistencia. Además, especifica un controlador de base de datos cifrado en cuatro relaciones, aunque NFR-008 y DR-006 exigen proteger los datos y dejan abierto el mecanismo. La etiqueta HTTPS / WSS es coherente con el cifrado en tránsito y la capacidad del navegador, pero presupone el uso efectivo de WebSocket en esa conexión y deja sin identificar el contrato REST externo.",
      "l2_architectural_rationality_score": 3,
      "l2_architectural_rationality_reasoning": "La separación lógica entre cliente, cuentas, proyectos, versiones, reconocimiento y renderizado concuerda con las responsabilidades de la SRS. Las dependencias dibujadas dejan sin explicar cómo el reconocimiento produce LaTeX editable y cómo los cambios del editor actualizan la vista previa (FR-001 a FR-004, FR-012 y FR-013). La pasarela concentra la entrada, pero el diagrama no ubica la aplicación de permisos de proyecto ni muestra decisiones que atiendan la latencia de renderizado y las 100 solicitudes concurrentes (NFR-002, NFR-004 y NFR-009).",
      "l2_traceability_score": 1,
      "l2_traceability_reasoning": "Ninguno de los ocho componentes ni de las once relaciones cita un requisito o una fuente de evidencia. Se pueden reconstruir correspondencias por los nombres, como Version Control Service con FR-010 y Data Persistence Layer con FR-015, pero el diagrama no las documenta. Tampoco ofrece evidencia verificable para gRPC, Blob Storage ni los controladores cifrados. No hay IDs inventados porque no se cita ningún ID.",
      "l2_readability_score": 3,
      "l2_readability_reasoning": "Los ocho nombres de componentes son descriptivos y las flechas tienen una dirección consistente. La disposición plana dificulta distinguir los límites del cliente, el backend y la persistencia. Las etiquetas gRPC / Internal REST, Encrypted Database Driver / Blob Storage y HTTPS / WSS mezclan mecanismos sin aclarar si son alternativas o si se usan en flujos distintos. Esto dificulta seguir el recorrido desde la carga hasta la vista previa y reconocer la interfaz REST exigida por C-011. La métrica de ASR considera 23 impulsores arquitectónicos: los 12 NFR, C-001 y C-008 a C-011, y seis grupos funcionales de cuentas, proyectos y colaboración, versiones, ingesta y conversión, renderizado y exportación, y persistencia. Se acreditan cinco grupos funcionales a nivel de responsabilidad y C-001 a nivel de capacidad de comunicación. La tasa de inferencias se calcula sobre ocho componentes y once relaciones. Se marcan la pasarela, seis relaciones con gRPC, cuatro con controlador cifrado y la relación cliente-pasarela por la asignación de WSS. Cada elemento se cuenta una sola vez aunque contenga varias decisiones sin respaldo.",
      "l2_asr_coverage": 0.2609,
      "l2_unsupported_inference_rate": 0.6316,
      "l2_raw_json": "{\"scores\": {\"completeness\": {\"score\": 2, \"reasoning\": \"El servicio de ingesta y reconocimiento no muestra los formatos admitidos, el procesamiento de varias hojas ni la generación de LaTeX (FR-001 a FR-004, NFR-006). Tampoco se representan la edición conectada a la vista previa en tiempo real (FR-012 y FR-013), los roles de propietario y colaborador (NFR-009), las defensas web (NFR-010), la base de datos relacional (C-008) ni el entorno de ejecución (C-009 y C-010). El diagrama sí asigna responsabilidades de cuentas, colaboración, versiones, renderizado, exportación y persistencia, pero deja sin tratar los objetivos de precisión, latencia y concurrencia de NFR-001 a NFR-004.\"}, \"faithfulness\": {\"score\": 2, \"reasoning\": \"La SRS respalda una interfaz externa HTTP/REST (C-011), APIs internas y navegadores compatibles con WebSocket (C-001). El diagrama añade una pasarela dedicada, gRPC en seis relaciones y almacenamiento de blobs en la relación de reconocimiento con persistencia. Además, especifica un controlador de base de datos cifrado en cuatro relaciones, aunque NFR-008 y DR-006 exigen proteger los datos y dejan abierto el mecanismo. La etiqueta HTTPS / WSS es coherente con el cifrado en tránsito y la capacidad del navegador, pero presupone el uso efectivo de WebSocket en esa conexión y deja sin identificar el contrato REST externo.\"}, \"architectural_rationality\": {\"score\": 3, \"reasoning\": \"La separación lógica entre cliente, cuentas, proyectos, versiones, reconocimiento y renderizado concuerda con las responsabilidades de la SRS. Las dependencias dibujadas dejan sin explicar cómo el reconocimiento produce LaTeX editable y cómo los cambios del editor actualizan la vista previa (FR-001 a FR-004, FR-012 y FR-013). La pasarela concentra la entrada, pero el diagrama no ubica la aplicación de permisos de proyecto ni muestra decisiones que atiendan la latencia de renderizado y las 100 solicitudes concurrentes (NFR-002, NFR-004 y NFR-009).\"}, \"traceability\": {\"score\": 1, \"reasoning\": \"Ninguno de los ocho componentes ni de las once relaciones cita un requisito o una fuente de evidencia. Se pueden reconstruir correspondencias por los nombres, como Version Control Service con FR-010 y Data Persistence Layer con FR-015, pero el diagrama no las documenta. Tampoco ofrece evidencia verificable para gRPC, Blob Storage ni los controladores cifrados. No hay IDs inventados porque no se cita ningún ID.\"}, \"readability\": {\"score\": 3, \"reasoning\": \"Los ocho nombres de componentes son descriptivos y las flechas tienen una dirección consistente. La disposición plana dificulta distinguir los límites del cliente, el backend y la persistencia. Las etiquetas gRPC / Internal REST, Encrypted Database Driver / Blob Storage y HTTPS / WSS mezclan mecanismos sin aclarar si son alternativas o si se usan en flujos distintos. Esto dificulta seguir el recorrido desde la carga hasta la vista previa y reconocer la interfaz REST exigida por C-011. La métrica de ASR considera 23 impulsores arquitectónicos: los 12 NFR, C-001 y C-008 a C-011, y seis grupos funcionales de cuentas, proyectos y colaboración, versiones, ingesta y conversión, renderizado y exportación, y persistencia. Se acreditan cinco grupos funcionales a nivel de responsabilidad y C-001 a nivel de capacidad de comunicación. La tasa de inferencias se calcula sobre ocho componentes y once relaciones. Se marcan la pasarela, seis relaciones con gRPC, cuatro con controlador cifrado y la relación cliente-pasarela por la asignación de WSS. Cada elemento se cuenta una sola vez aunque contenga varias decisiones sin respaldo.\"}}, \"metrics\": {\"asr_coverage\": 0.2609, \"unsupported_inference_rate\": 0.6316}}",
      "l2_raw_response": "{\n  \"scores\": {\n    \"completeness\": {\n      \"score\": 2,\n      \"reasoning\": \"El servicio de ingesta y reconocimiento no muestra los formatos admitidos, el procesamiento de varias hojas ni la generación de LaTeX (FR-001 a FR-004, NFR-006). Tampoco se representan la edición conectada a la vista previa en tiempo real (FR-012 y FR-013), los roles de propietario y colaborador (NFR-009), las defensas web (NFR-010), la base de datos relacional (C-008) ni el entorno de ejecución (C-009 y C-010). El diagrama sí asigna responsabilidades de cuentas, colaboración, versiones, renderizado, exportación y persistencia, pero deja sin tratar los objetivos de precisión, latencia y concurrencia de NFR-001 a NFR-004.\"\n    },\n    \"faithfulness\": {\n      \"score\": 2,\n      \"reasoning\": \"La SRS respalda una interfaz externa HTTP/REST (C-011), APIs internas y navegadores compatibles con WebSocket (C-001). El diagrama añade una pasarela dedicada, gRPC en seis relaciones y almacenamiento de blobs en la relación de reconocimiento con persistencia. Además, especifica un controlador de base de datos cifrado en cuatro relaciones, aunque NFR-008 y DR-006 exigen proteger los datos y dejan abierto el mecanismo. La etiqueta HTTPS / WSS es coherente con el cifrado en tránsito y la capacidad del navegador, pero presupone el uso efectivo de WebSocket en esa conexión y deja sin identificar el contrato REST externo.\"\n    },\n    \"architectural_rationality\": {\n      \"score\": 3,\n      \"reasoning\": \"La separación lógica entre cliente, cuentas, proyectos, versiones, reconocimiento y renderizado concuerda con las responsabilidades de la SRS. Las dependencias dibujadas dejan sin explicar cómo el reconocimiento produce LaTeX editable y cómo los cambios del editor actualizan la vista previa (FR-001 a FR-004, FR-012 y FR-013). La pasarela concentra la entrada, pero el diagrama no ubica la aplicación de permisos de proyecto ni muestra decisiones que atiendan la latencia de renderizado y las 100 solicitudes concurrentes (NFR-002, NFR-004 y NFR-009).\"\n    },\n    \"traceability\": {\n      \"score\": 1,\n      \"reasoning\": \"Ninguno de los ocho componentes ni de las once relaciones cita un requisito o una fuente de evidencia. Se pueden reconstruir correspondencias por los nombres, como Version Control Service con FR-010 y Data Persistence Layer con FR-015, pero el diagrama no las documenta. Tampoco ofrece evidencia verificable para gRPC, Blob Storage ni los controladores cifrados. No hay IDs inventados porque no se cita ningún ID.\"\n    },\n    \"readability\": {\n      \"score\": 3,\n      \"reasoning\": \"Los ocho nombres de componentes son descriptivos y las flechas tienen una dirección consistente. La disposición plana dificulta distinguir los límites del cliente, el backend y la persistencia. Las etiquetas gRPC / Internal REST, Encrypted Database Driver / Blob Storage y HTTPS / WSS mezclan mecanismos sin aclarar si son alternativas o si se usan en flujos distintos. Esto dificulta seguir el recorrido desde la carga hasta la vista previa y reconocer la interfaz REST exigida por C-011. La métrica de ASR considera 23 impulsores arquitectónicos: los 12 NFR, C-001 y C-008 a C-011, y seis grupos funcionales de cuentas, proyectos y colaboración, versiones, ingesta y conversión, renderizado y exportación, y persistencia. Se acreditan cinco grupos funcionales a nivel de responsabilidad y C-001 a nivel de capacidad de comunicación. La tasa de inferencias se calcula sobre ocho componentes y once relaciones. Se marcan la pasarela, seis relaciones con gRPC, cuatro con controlador cifrado y la relación cliente-pasarela por la asignación de WSS. Cada elemento se cuenta una sola vez aunque contenga varias decisiones sin respaldo.\"\n    }\n  },\n  \"metrics\": {\n    \"asr_coverage\": 0.2609,\n    \"unsupported_inference_rate\": 0.6316\n  }\n}",
      "l2_normalized_json": "{\"scores\": {\"completeness\": {\"score\": 2, \"reasoning\": \"El servicio de ingesta y reconocimiento no muestra los formatos admitidos, el procesamiento de varias hojas ni la generación de LaTeX (FR-001 a FR-004, NFR-006). Tampoco se representan la edición conectada a la vista previa en tiempo real (FR-012 y FR-013), los roles de propietario y colaborador (NFR-009), las defensas web (NFR-010), la base de datos relacional (C-008) ni el entorno de ejecución (C-009 y C-010). El diagrama sí asigna responsabilidades de cuentas, colaboración, versiones, renderizado, exportación y persistencia, pero deja sin tratar los objetivos de precisión, latencia y concurrencia de NFR-001 a NFR-004.\"}, \"faithfulness\": {\"score\": 2, \"reasoning\": \"La SRS respalda una interfaz externa HTTP/REST (C-011), APIs internas y navegadores compatibles con WebSocket (C-001). El diagrama añade una pasarela dedicada, gRPC en seis relaciones y almacenamiento de blobs en la relación de reconocimiento con persistencia. Además, especifica un controlador de base de datos cifrado en cuatro relaciones, aunque NFR-008 y DR-006 exigen proteger los datos y dejan abierto el mecanismo. La etiqueta HTTPS / WSS es coherente con el cifrado en tránsito y la capacidad del navegador, pero presupone el uso efectivo de WebSocket en esa conexión y deja sin identificar el contrato REST externo.\"}, \"architectural_rationality\": {\"score\": 3, \"reasoning\": \"La separación lógica entre cliente, cuentas, proyectos, versiones, reconocimiento y renderizado concuerda con las responsabilidades de la SRS. Las dependencias dibujadas dejan sin explicar cómo el reconocimiento produce LaTeX editable y cómo los cambios del editor actualizan la vista previa (FR-001 a FR-004, FR-012 y FR-013). La pasarela concentra la entrada, pero el diagrama no ubica la aplicación de permisos de proyecto ni muestra decisiones que atiendan la latencia de renderizado y las 100 solicitudes concurrentes (NFR-002, NFR-004 y NFR-009).\"}, \"traceability\": {\"score\": 1, \"reasoning\": \"Ninguno de los ocho componentes ni de las once relaciones cita un requisito o una fuente de evidencia. Se pueden reconstruir correspondencias por los nombres, como Version Control Service con FR-010 y Data Persistence Layer con FR-015, pero el diagrama no las documenta. Tampoco ofrece evidencia verificable para gRPC, Blob Storage ni los controladores cifrados. No hay IDs inventados porque no se cita ningún ID.\"}, \"readability\": {\"score\": 3, \"reasoning\": \"Los ocho nombres de componentes son descriptivos y las flechas tienen una dirección consistente. La disposición plana dificulta distinguir los límites del cliente, el backend y la persistencia. Las etiquetas gRPC / Internal REST, Encrypted Database Driver / Blob Storage y HTTPS / WSS mezclan mecanismos sin aclarar si son alternativas o si se usan en flujos distintos. Esto dificulta seguir el recorrido desde la carga hasta la vista previa y reconocer la interfaz REST exigida por C-011. La métrica de ASR considera 23 impulsores arquitectónicos: los 12 NFR, C-001 y C-008 a C-011, y seis grupos funcionales de cuentas, proyectos y colaboración, versiones, ingesta y conversión, renderizado y exportación, y persistencia. Se acreditan cinco grupos funcionales a nivel de responsabilidad y C-001 a nivel de capacidad de comunicación. La tasa de inferencias se calcula sobre ocho componentes y once relaciones. Se marcan la pasarela, seis relaciones con gRPC, cuatro con controlador cifrado y la relación cliente-pasarela por la asignación de WSS. Cada elemento se cuenta una sola vez aunque contenga varias decisiones sin respaldo.\"}}, \"metrics\": {\"asr_coverage\": 0.2609, \"unsupported_inference_rate\": 0.6316}}",
      "l2_format_repaired": false,
      "l2_error": null,
      "l2_requirement_coverage": 0.7777777777777778,
      "l2_requirement_coverage_percent": 77.77777777777777,
      "l2_requirement_coverage_status": "completed",
      "l2_requirement_coverage_error": null,
      "l2_requirement_coverage_version": "reqcov-main-responsibility-v1",
      "l2_requirement_count": 9,
      "l2_covered_requirement_count": 7,
      "l2_requirement_assessments_json": "[{\"req_id\": \"easylatex-R001\", \"main_responsibility\": \"Ingest and parse supported inputs, then convert recognized formulas and tables into normalized LaTeX source.\", \"covered\": 0, \"evidence\": [\"component \\\"Document Ingestion & Recognition Service\\\" as comprecognitionservice\", \"component \\\"LaTeX Rendering & Export Engine\\\" as complatexengine\"], \"reason\": \"The view assigns ingestion, recognition, rendering, and export responsibilities. It leaves the conversion of recognized content into normalized LaTeX source unassigned.\"}, {\"req_id\": \"easylatex-R002\", \"main_responsibility\": \"Authenticate users and manage the user account lifecycle.\", \"covered\": 1, \"evidence\": [\"component \\\"Authentication and Account Service\\\" as compauthservice\"], \"reason\": \"The service explicitly owns authentication and account management.\"}, {\"req_id\": \"easylatex-R003\", \"main_responsibility\": \"Manage projects, collaboration groups, shared resources, and role-based access.\", \"covered\": 1, \"evidence\": [\"component \\\"Project & Collaboration Service\\\" as compcollabservice\"], \"reason\": \"The service explicitly owns project management and collaboration.\"}, {\"req_id\": \"easylatex-R004\", \"main_responsibility\": \"Manage branching project history and operations on project versions.\", \"covered\": 1, \"evidence\": [\"component \\\"Version Control Service\\\" as compversionservice\", \"compcollabservice --> compversionservice : gRPC / Internal REST\"], \"reason\": \"A dedicated version control service is integrated with the project and collaboration service.\"}, {\"req_id\": \"easylatex-R005\", \"main_responsibility\": \"Support editing of generated LaTeX, live rendering for preview, and export to source and rendered formats.\", \"covered\": 1, \"evidence\": [\"component \\\"LaTeX Rendering & Export Engine\\\" as complatexengine\", \"compapigateway --> complatexengine : gRPC / Internal REST\", \"compwebclient --> compapigateway : HTTPS / WSS\"], \"reason\": \"The engine explicitly owns LaTeX rendering and export and is reachable through the gateway from the WebSocket-capable client.\"}, {\"req_id\": \"easylatex-R006\", \"main_responsibility\": \"Persist and retrieve application records and content under database schema constraints.\", \"covered\": 1, \"evidence\": [\"component \\\"Data Persistence Layer\\\" as compdatapersistence\", \"compauthservice --> compdatapersistence : Encrypted Database Driver\", \"compcollabservice --> compdatapersistence : Encrypted Database Driver\", \"comprecognitionservice --> compdatapersistence : Encrypted Database Driver / Blob Storage\", \"compversionservice --> compdatapersistence : Encrypted Database Driver\"], \"reason\": \"The dedicated persistence layer provides a shared storage boundary for account, collaboration, recognition, and version services.\"}, {\"req_id\": \"easylatex-R007\", \"main_responsibility\": \"Provide browser-based workflows and WebSocket communication for real-time interaction.\", \"covered\": 1, \"evidence\": [\"component \\\"Web Client Application\\\" as compwebclient\", \"compwebclient --> compapigateway : HTTPS / WSS\"], \"reason\": \"The web client connects to the gateway over HTTPS and secure WebSockets.\"}, {\"req_id\": \"easylatex-R008\", \"main_responsibility\": \"Expose an external HTTP API for application workflows and define internal service interfaces.\", \"covered\": 1, \"evidence\": [\"component \\\"API & Security Gateway\\\" as compapigateway\", \"compwebclient --> compapigateway : HTTPS / WSS\", \"compapigateway --> compauthservice : gRPC / Internal REST\", \"compapigateway --> compcollabservice : gRPC / Internal REST\", \"compapigateway --> complatexengine : gRPC / Internal REST\", \"compapigateway --> comprecognitionservice : gRPC / Internal REST\", \"compapigateway --> compversionservice : gRPC / Internal REST\"], \"reason\": \"The API gateway provides a client-facing HTTPS boundary and explicitly labeled interfaces to the domain services.\"}, {\"req_id\": \"easylatex-R009\", \"main_responsibility\": \"Protect sensitive data through encryption and defend web inputs against common attacks.\", \"covered\": 0, \"evidence\": [\"component \\\"API & Security Gateway\\\" as compapigateway\", \"compwebclient --> compapigateway : HTTPS / WSS\", \"compauthservice --> compdatapersistence : Encrypted Database Driver\"], \"reason\": \"The secure protocols and database driver provide encryption-related support. The view identifies no input-defense mechanism or assigned responsibility for SQL injection, XSS, or CSRF.\"}]",
      "l2_requirement_coverage_raw_response": "{\n  \"requirement_assessments\": [\n    {\n      \"req_id\": \"easylatex-R001\",\n      \"main_responsibility\": \"Ingest and parse supported inputs, then convert recognized formulas and tables into normalized LaTeX source.\",\n      \"covered\": 0,\n      \"evidence\": [\n        \"component \\\"Document Ingestion & Recognition Service\\\" as comprecognitionservice\",\n        \"component \\\"LaTeX Rendering & Export Engine\\\" as complatexengine\"\n      ],\n      \"reason\": \"The view assigns ingestion, recognition, rendering, and export responsibilities. It leaves the conversion of recognized content into normalized LaTeX source unassigned.\"\n    },\n    {\n      \"req_id\": \"easylatex-R002\",\n      \"main_responsibility\": \"Authenticate users and manage the user account lifecycle.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"Authentication and Account Service\\\" as compauthservice\"\n      ],\n      \"reason\": \"The service explicitly owns authentication and account management.\"\n    },\n    {\n      \"req_id\": \"easylatex-R003\",\n      \"main_responsibility\": \"Manage projects, collaboration groups, shared resources, and role-based access.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"Project & Collaboration Service\\\" as compcollabservice\"\n      ],\n      \"reason\": \"The service explicitly owns project management and collaboration.\"\n    },\n    {\n      \"req_id\": \"easylatex-R004\",\n      \"main_responsibility\": \"Manage branching project history and operations on project versions.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"Version Control Service\\\" as compversionservice\",\n        \"compcollabservice --> compversionservice : gRPC / Internal REST\"\n      ],\n      \"reason\": \"A dedicated version control service is integrated with the project and collaboration service.\"\n    },\n    {\n      \"req_id\": \"easylatex-R005\",\n      \"main_responsibility\": \"Support editing of generated LaTeX, live rendering for preview, and export to source and rendered formats.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"LaTeX Rendering & Export Engine\\\" as complatexengine\",\n        \"compapigateway --> complatexengine : gRPC / Internal REST\",\n        \"compwebclient --> compapigateway : HTTPS / WSS\"\n      ],\n      \"reason\": \"The engine explicitly owns LaTeX rendering and export and is reachable through the gateway from the WebSocket-capable client.\"\n    },\n    {\n      \"req_id\": \"easylatex-R006\",\n      \"main_responsibility\": \"Persist and retrieve application records and content under database schema constraints.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"Data Persistence Layer\\\" as compdatapersistence\",\n        \"compauthservice --> compdatapersistence : Encrypted Database Driver\",\n        \"compcollabservice --> compdatapersistence : Encrypted Database Driver\",\n        \"comprecognitionservice --> compdatapersistence : Encrypted Database Driver / Blob Storage\",\n        \"compversionservice --> compdatapersistence : Encrypted Database Driver\"\n      ],\n      \"reason\": \"The dedicated persistence layer provides a shared storage boundary for account, collaboration, recognition, and version services.\"\n    },\n    {\n      \"req_id\": \"easylatex-R007\",\n      \"main_responsibility\": \"Provide browser-based workflows and WebSocket communication for real-time interaction.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"Web Client Application\\\" as compwebclient\",\n        \"compwebclient --> compapigateway : HTTPS / WSS\"\n      ],\n      \"reason\": \"The web client connects to the gateway over HTTPS and secure WebSockets.\"\n    },\n    {\n      \"req_id\": \"easylatex-R008\",\n      \"main_responsibility\": \"Expose an external HTTP API for application workflows and define internal service interfaces.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"API & Security Gateway\\\" as compapigateway\",\n        \"compwebclient --> compapigateway : HTTPS / WSS\",\n        \"compapigateway --> compauthservice : gRPC / Internal REST\",\n        \"compapigateway --> compcollabservice : gRPC / Internal REST\",\n        \"compapigateway --> complatexengine : gRPC / Internal REST\",\n        \"compapigateway --> comprecognitionservice : gRPC / Internal REST\",\n        \"compapigateway --> compversionservice : gRPC / Internal REST\"\n      ],\n      \"reason\": \"The API gateway provides a client-facing HTTPS boundary and explicitly labeled interfaces to the domain services.\"\n    },\n    {\n      \"req_id\": \"easylatex-R009\",\n      \"main_responsibility\": \"Protect sensitive data through encryption and defend web inputs against common attacks.\",\n      \"covered\": 0,\n      \"evidence\": [\n        \"component \\\"API & Security Gateway\\\" as compapigateway\",\n        \"compwebclient --> compapigateway : HTTPS / WSS\",\n        \"compauthservice --> compdatapersistence : Encrypted Database Driver\"\n      ],\n      \"reason\": \"The secure protocols and database driver provide encryption-related support. The view identifies no input-defense mechanism or assigned responsibility for SQL injection, XSS, or CSRF.\"\n    }\n  ]\n}",
      "l2_input_signature": "a4baa9937fdfb7c30cd29db74a18ad1abfbd9a74fa148bafad4f251ea0fd22d2",
      "judge_metadata": {
        "transport": "codex-cli",
        "auth": "chatgpt",
        "model": "gpt-6.2-sol",
        "reasoning_effort": "medium"
      }
    }
  },
  "hashes": {
    "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/R2ABench/Dataset/E-R2A/Python/easylatex/req_final.jsonl": "f4abd7c05270cde540dc25b0953475acb93c990573914ddd5b7a4092fc54b050",
    "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/R2ABench/Dataset/E-R2A/Python/easylatex/AD/ad.puml": "215df2ed3b4eef7a0a44390113c6e52c1309972e98bb35250d289ec549dd6901",
    "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/salidas_evaluacion/Python/easylatex/3_modelo_validado.json": "64695f8acd713ed7c9371245a49aec4a776fabc69d5a112b2c263d6aae62da08",
    "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/salidas_evaluacion/Python/easylatex/4_codigo_final.puml": "4817f707f9ca4212a9a9e09db8bc56f6726c5f9858413cea04e5b82d534f8614",
    "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/R2ABench/Dataset/E-R2A/Python/easylatex/checked_srs.md": "df2ca16ee6fa87977bb27f988f2c7ed537c987f09879f18b527376e7efeaf9fa"
  }
}
```


## Tabla comparativa

| # | Lenguaje | Proyecto | Estado operativo | \|R\| entrada | \|R_A\| | \|C\| | \|K\| | Cobertura(R_A) | Revisión estructural | Render SVG | Nodos GT | Relaciones GT | \|C\|/Nodos GT | \|K\|/Rel. GT |
|---:|---|---|---|---:|---:|---:|---:|---:|:---:|:---:|---:|---:|---:|---:|
| 1 | Python | easylatex | F3 aceptado | 9 | 9 | 8 | 11 | 100.0 % | Conforme | — | 22 | 3 | 0.36 | 3.67 |
| | | **Promedio** | | 9 | 9 | 8 | 11 | 100.0 % | | | 22 | 3 | 0.36 | 3.67 |

## Evaluación R2ABench

L1 jerárquico usa proporciones de 0 a 1. Las cinco dimensiones de L2 usan escala de 1 a 5. ReqCov se informa en porcentaje.

| Proyecto | L1 | Precisión | Recall | F1 | L2 | Completitud | Fidelidad al SRS | Racionalidad | Trazabilidad | Legibilidad | ReqCov % |
|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|
| Python/easylatex | passed | 0.364 | 0.333 | 0.348 | passed | 2 | 2 | 3 | 1 | 3 | 77.8 |

## Estadísticas descriptivas

| Métrica | n | Media | Mediana | Mín. | Máx. |
|---|---:|---:|---:|---:|---:|
| \|R_A\| (requisitos del modelo) | 1 | 9.0 | 9.0 | 9.0 | 9.0 |
| \|C\| (componentes generados) | 1 | 8.0 | 8.0 | 8.0 | 8.0 |
| \|K\| (conectores generados) | 1 | 11.0 | 11.0 | 11.0 | 11.0 |
| Cobertura(R_A) % | 1 | 100.0 | 100.0 | 100.0 | 100.0 |
| Nodos GT | 1 | 22.0 | 22.0 | 22.0 | 22.0 |
| Relaciones GT | 1 | 3.0 | 3.0 | 3.0 | 3.0 |
| \|C\| / Nodos GT | 1 | 0.36 | 0.36 | 0.36 | 0.36 |
| \|K\| / Relaciones GT | 1 | 3.67 | 3.67 | 3.67 | 3.67 |

## Desglose del Ground Truth (`AD/ad.puml`)

| Proyecto | `rectangle` | `component` | `database` | `package` | `node` | `interface` | **Nodos** | `-->` | `..>` | `--` | `..` | **Relaciones** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| easylatex | 6 | 13 | 3 | 0 | 0 | 0 | **22** | 3 | 0 | 0 | 0 | **3** |
| **Promedio** | 6.0 | 13.0 | 3.0 | 0.0 | 0.0 | 0.0 | 22.0 | 3.0 | 0.0 | 0.0 | 0.0 | 3.0 |

## Incidencias

Ningún proyecto presentó incidencias.

## Definiciones

- **\|R\| entrada**: registros JSON válidos con req_id/requirement; conservación comparada por ID y texto exactos.
- **\|R_A\|**: IDs únicos de requisitos en `3_modelo_validado.json`. Se compara por ID/texto con \|R\| entrada.
- **\|C\| / \|K\|**: componentes y conectores del modelo validado.
- **Cobertura(R_A)** = \|{r ∈ R_A : ∃ c ∈ C, r ∈ c.tracesTo}\| / \|R_A\| × 100. Es una cobertura *declarada*: no prueba que el componente satisfaga el requisito.
- **Revisión estructural del contrato local (no sintaxis oficial)**: `@startuml`/`@enduml`, nombres escapados, solo líneas `component` y `-->`, alias únicos y conectores entre alias declarados. La fidelidad se comprueba por separado, incluyendo multiplicidades.
- Esta revisión local no sustituye el L0 completo de R2ABench: sin renderizador no se acredita renderizado.
- Un PUML marcado como **histórico** se revisa como archivo, pero no se acepta ni se incluye en las métricas de modelos validados si tiene un reporte de rechazo de una fase previa.
- **Render SVG**: procesamiento real con PlantUML; `not_run`/`unavailable` no equivalen a aprobación. Evidencias en JSON.
- **Nodos GT**: declaraciones `rectangle`, `component`, `database`, `package`, `node`, `interface` en `AD/ad.puml`. Incluye contenedores (`package`), así que no equivale a \|C\|: el generador solo emite `component` planos.
- **Relaciones GT**: `-->` sólida dirigida (incluye `->`, `<--`, `-down->`), `..>` punteada dirigida, `--` sólida no dirigida, `..` punteada no dirigida. Se omiten comentarios, notas y leyendas.
- Los cocientes \|C\|/Nodos GT y \|K\|/Rel. GT comparan **tamaño**, no correspondencia. L1 jerárquico y L2 se reportan cuando están configurados y se ejecutan.
- Proyección M2T: alias por ID, nombres escapados y multigrafo dirigido etiquetado; layer, responsibility y tracesTo no se representan visualmente.
- Denominador de cobertura cero: indefinido (null); F3 rechaza requisitos vacíos.
- Los promedios se calculan sobre los proyectos en los que la métrica existe (ver n en la tabla descriptiva).
