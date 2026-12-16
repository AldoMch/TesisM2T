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
| JAVA/Campus_Helper | passed | passed | passed | passed | not_run | not_run | passed | passed | passed |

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

#### JAVA/Campus_Helper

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
      "COMP-ADMIN-WEB": "COMPADMINWEB",
      "COMP-API-GW": "COMPAPIGW",
      "COMP-AUDIT-SVC": "COMPAUDITSVC",
      "COMP-AUTH-SVC": "COMPAUTHSVC",
      "COMP-CACHE": "COMPCACHE",
      "COMP-DATASTORE": "COMPDATASTORE",
      "COMP-OBSERVABILITY": "COMPOBSERVABILITY",
      "COMP-ORDER-SVC": "COMPORDERSVC",
      "COMP-PROD-SVC": "COMPPRODSVC",
      "COMP-WMP-CLIENT": "COMPWMPCLIENT"
    },
    "status": "passed"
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
      "l1_reference_node_count": 30,
      "l1_predicted_node_count": 10,
      "l1_reference_edge_count": 5,
      "l1_predicted_edge_count": 13,
      "l1_node_coverage": 0.533333,
      "l1_gen_precision": 0.9,
      "l1_edge_precision": 0.076923,
      "l1_edge_recall": 0.2,
      "l1_edge_f1": 0.111111,
      "l1_boundary_accuracy": 0.888889,
      "l1_matched_group_count": 9,
      "l1_structural_similarity": 53.731343,
      "l1_structural_discrepancy": 31,
      "l1_structural_denominator": 67,
      "l1_unmatched_reference_node_count": 13,
      "l1_unmatched_predicted_node_count": 1,
      "l1_matched_node_count": 9,
      "l1_layer_disagreement_count": 1,
      "l1_unmatched_reference_edge_count": 4,
      "l1_unmatched_predicted_edge_count": 12,
      "l1_comparable_reference_edge_count": 5,
      "l1_comparable_predicted_edge_count": 13,
      "l1_covered_reference_edge_count": 1,
      "l1_supported_predicted_edge_count": 1,
      "l1_excluded_internal_reference_edge_count": 0,
      "l1_excluded_internal_predicted_edge_count": 0,
      "l1_reference_grouping_node_count": 8,
      "l1_reference_container_edge_count": 5,
      "l1_reference_undirected_edge_count": 7,
      "l1_reference_duplicate_edge_count": 0,
      "l1_reference_layout_edge_count": 0,
      "l1_predicted_grouping_node_count": 0,
      "l1_predicted_container_edge_count": 0,
      "l1_predicted_undirected_edge_count": 0,
      "l1_predicted_duplicate_edge_count": 1,
      "l1_predicted_layout_edge_count": 0,
      "l1_alignment_metric_version": "l1-correspondence-v2",
      "l1_reference_graph_node_count": 38,
      "l1_reference_unanchored_edge_count": 1,
      "l1_reference_included_container_edge_count": 5,
      "l1_predicted_graph_node_count": 10,
      "l1_predicted_unanchored_edge_count": 2,
      "l1_predicted_included_container_edge_count": 0,
      "l1_god_ratio": 0.1
    },
    "edge_audit": {
      "precision": 0.07692307692307693,
      "recall": 0.2,
      "f1": 0.1111111111111111,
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
          "Global::API Gateway & Security Filter",
          "Global::Audit Logging Service"
        ],
        [
          "Global::API Gateway & Security Filter",
          "Global::Observability & Telemetry System"
        ],
        [
          "Global::API Gateway & Security Filter",
          "Global::Order Management Service"
        ],
        [
          "Global::API Gateway & Security Filter",
          "Global::Product Catalog Service"
        ],
        [
          "Global::API Gateway & Security Filter",
          "Global::User & Authentication Service"
        ],
        [
          "Global::Admin Web Console",
          "Global::API Gateway & Security Filter"
        ],
        [
          "Global::Audit Logging Service",
          "Global::Relational Persistence Store"
        ],
        [
          "Global::Order Management Service",
          "Global::Observability & Telemetry System"
        ],
        [
          "Global::Order Management Service",
          "Global::Relational Persistence Store"
        ],
        [
          "Global::Product Catalog Service",
          "Global::Distributed Cache Cluster"
        ],
        [
          "Global::Product Catalog Service",
          "Global::Relational Persistence Store"
        ],
        [
          "Global::User & Authentication Service",
          "Global::Relational Persistence Store"
        ],
        [
          "Global::WeChat Mini Program Client",
          "Global::API Gateway & Security Filter"
        ]
      ],
      "covered_reference_edges": [
        [
          "Global::Business Layer",
          "Global::Data Layer"
        ]
      ],
      "supported_predicted_edges": [
        [
          "Global::Product Catalog Service",
          "Global::Distributed Cache Cluster"
        ]
      ],
      "unmatched_reference_edges": [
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
      "unmatched_predicted_edges": [
        [
          "Global::API Gateway & Security Filter",
          "Global::Audit Logging Service"
        ],
        [
          "Global::API Gateway & Security Filter",
          "Global::Observability & Telemetry System"
        ],
        [
          "Global::API Gateway & Security Filter",
          "Global::Order Management Service"
        ],
        [
          "Global::API Gateway & Security Filter",
          "Global::Product Catalog Service"
        ],
        [
          "Global::API Gateway & Security Filter",
          "Global::User & Authentication Service"
        ],
        [
          "Global::Admin Web Console",
          "Global::API Gateway & Security Filter"
        ],
        [
          "Global::Audit Logging Service",
          "Global::Relational Persistence Store"
        ],
        [
          "Global::Order Management Service",
          "Global::Observability & Telemetry System"
        ],
        [
          "Global::Order Management Service",
          "Global::Relational Persistence Store"
        ],
        [
          "Global::Product Catalog Service",
          "Global::Relational Persistence Store"
        ],
        [
          "Global::User & Authentication Service",
          "Global::Relational Persistence Store"
        ],
        [
          "Global::WeChat Mini Program Client",
          "Global::API Gateway & Security Filter"
        ]
      ],
      "internal_reference_edges": [],
      "internal_predicted_edges": [],
      "reference_witnesses": [
        {
          "edge_index": 0,
          "counterpart_index": 9,
          "source_group": 5,
          "target_group": 3
        }
      ],
      "predicted_witnesses": [
        {
          "edge_index": 9,
          "counterpart_index": 0,
          "source_group": 5,
          "target_group": 3
        }
      ],
      "reference_endpoint_anchors": {
        "Business Layer::Core Services": [
          1,
          4,
          5
        ],
        "Business Layer::Core Services::Admin Mgmt Service": [
          1
        ],
        "Business Layer::Core Services::Help Goods Service": [
          5
        ],
        "Business Layer::Core Services::Order Mgmt Service": [
          4
        ],
        "Business Layer::Core Services::Personal Center Service": [],
        "Business Layer::Functional Modules": [
          1,
          4,
          5,
          7
        ],
        "Business Layer::Functional Modules::......": [],
        "Business Layer::Functional Modules::Create Order Module": [
          4
        ],
        "Business Layer::Functional Modules::Favorites Module": [],
        "Business Layer::Functional Modules::Goods Category Module": [
          5
        ],
        "Business Layer::Functional Modules::Hot Items Module": [],
        "Business Layer::Functional Modules::Modify User Info Module": [
          7
        ],
        "Business Layer::Functional Modules::Order Record Module": [
          4
        ],
        "Business Layer::Functional Modules::Platform Mgmt Module": [
          1
        ],
        "Data Layer::Custom Functions": [],
        "Data Layer::Data Backup": [],
        "Data Layer::Data Cache": [
          3
        ],
        "Data Layer::Data Recovery": [],
        "Data Layer::Read/Write Database": [],
        "Data Layer::Stored Procedures": [],
        "Database::MySQL": [
          6
        ],
        "Display Layer::GET Request": [],
        "Display Layer::POST Request": [],
        "Display Layer::Template Engine Rendering\\n(pages)": [
          8
        ],
        "Display Layer::wx.request Interaction": [
          8
        ],
        "Global::Business Layer": [
          1,
          4,
          5,
          7
        ],
        "Global::Data Layer": [
          3
        ],
        "Global::Database": [
          6
        ],
        "Global::Display Layer": [
          8
        ],
        "Global::Log Recording": [
          2
        ],
        "Global::Mini-program UI": [
          8
        ],
        "Global::Permission Control": [
          0
        ],
        "Global::Runtime Environment": [],
        "Mini-program UI::JavaScript": [
          8
        ],
        "Mini-program UI::Wxml": [
          8
        ],
        "Mini-program UI::Wxss": [
          8
        ],
        "Runtime Environment::MySQL 106.55.224.139\\n2 Cores 4GB": [],
        "Runtime Environment::Tencent Cloud\\nLightweight App Server": []
      },
      "predicted_endpoint_anchors": {
        "Global::API Gateway & Security Filter": [
          0
        ],
        "Global::Admin Web Console": [
          1
        ],
        "Global::Audit Logging Service": [
          2
        ],
        "Global::Distributed Cache Cluster": [
          3
        ],
        "Global::Observability & Telemetry System": [],
        "Global::Order Management Service": [
          4
        ],
        "Global::Product Catalog Service": [
          5
        ],
        "Global::Relational Persistence Store": [
          6
        ],
        "Global::User & Authentication Service": [
          7
        ],
        "Global::WeChat Mini Program Client": [
          8
        ]
      },
      "reference_unanchored_edges": [
        [
          "Global::Runtime Environment",
          "Global::Database"
        ]
      ],
      "predicted_unanchored_edges": [
        [
          "Global::API Gateway & Security Filter",
          "Global::Observability & Telemetry System"
        ],
        [
          "Global::Order Management Service",
          "Global::Observability & Telemetry System"
        ]
      ]
    },
    "alignment_source": "judge",
    "alignment_file": "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/fase5/resultados/codex/proyectos/JAVA/Campus_Helper/evidencias_benchmark/l1-d0a3623518ee5de225a905b731f3319c0c63717958ad323e5160a5cfe8fecc9c.json",
    "alignment_provenance": {
      "fingerprint": "ab05f9c1e3a10673db84eaebd8a8f90dc1c6ed8ae6a3216c86289d4be532215e",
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
    "alignment_data_sha256": "f8392751b8aefb6c997bee5f5679edf46ccc3bc9931537e5328a30f6fae42060"
  },
  "l2": {
    "status": "passed",
    "model": "gpt-6.2-sol",
    "source": "judge",
    "evidence_file": "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/fase5/resultados/codex/proyectos/JAVA/Campus_Helper/evidencias_benchmark/l2-44597345b1732e4b52467be1c711420e2d65ce975f76e9736043f9605ce58843.json",
    "metrics": {
      "l2_status": "completed",
      "l2_completeness_score": 2,
      "l2_completeness_reasoning": "El diagrama omite la publicación de productos, los favoritos y el centro personal (FR-007, FR-008 y DR-005). Los servicios de catálogo, pedidos y usuarios no muestran las operaciones administrativas de FR-009 a FR-018, y el servicio de auditoría carece de una ruta de consulta por múltiples criterios (DR-006). Tampoco se representan la revisión de datos y la protección de la privacidad (NFR-004 y DR-008), los límites de capacidad (NFR-008), la recuperación operativa (NFR-017, NFR-018 y NFR-020) ni las restricciones del entorno cliente (C-002 y C-003). Se reconocen el cliente WeChat, el catálogo, los pedidos, la autenticación, la persistencia y la monitorización básica.",
      "l2_faithfulness_score": 2,
      "l2_faithfulness_reasoning": "La SRS exige una interfaz administrativa, controles de seguridad y una base de datos. El diagrama añade una consola web, un API Gateway, un clúster de caché distribuida y un almacén relacional sin evidencia que establezca esas decisiones concretas. La mención de métricas de caché en NFR-019 no especifica su topología. Las 14 relaciones incorporan protocolos o mecanismos de integración que la SRS deja abiertos, entre ellos HTTPS/REST, gRPC, eventos asíncronos, OTLP/OpenTelemetry, SQL/TLS y el protocolo Redis.",
      "l2_architectural_rationality_score": 2,
      "l2_architectural_rationality_reasoning": "Los servicios de catálogo, pedidos, autenticación y auditoría acceden directamente al almacén sin que aparezca la capa de datos diferenciada de la capa de entidad exigida por C-004. La auditoría recibe dos enlaces desde el gateway, sin indicar cuál registra las operaciones administrativas completadas (DR-006). El gateway y el almacén concentran dependencias, y el diagrama no muestra cómo se aislaría un fallo de módulo conforme a NFR-013. La división entre catálogo, pedidos y usuarios aporta límites funcionales reconocibles, pero la caché de catálogo solo constituye una respuesta parcial a las exigencias de concurrencia y latencia de NFR-005 y NFR-006.",
      "l2_traceability_score": 1,
      "l2_traceability_reasoning": "Ningún componente ni relación cita IDs de requisitos o incluye enlaces a la evidencia. Por nombre se pueden reconstruir correspondencias como el cliente WeChat con C-001, la persistencia de pedidos con DR-004 y la telemetría con NFR-019. El diagrama no documenta esas correspondencias ni aporta respaldo para las decisiones específicas de integración y topología.",
      "l2_readability_score": 3,
      "l2_readability_reasoning": "La estructura plana no permite ubicar los componentes en las cuatro capas de C-004 ni distinguir los recorridos del cliente y de administración después de que ambos llegan al gateway. Los dos enlaces hacia auditoría, rotulados «Asynchronous Event/gRPC» y «gRPC», tienen el mismo origen y destino y no indican su propósito. Los nombres de los componentes y la dirección de las flechas permiten seguir el flujo general.",
      "l2_asr_coverage": 0.1458,
      "l2_unsupported_inference_rate": 0.75,
      "l2_raw_json": "{\"scores\": {\"completeness\": {\"score\": 2, \"reasoning\": \"El diagrama omite la publicación de productos, los favoritos y el centro personal (FR-007, FR-008 y DR-005). Los servicios de catálogo, pedidos y usuarios no muestran las operaciones administrativas de FR-009 a FR-018, y el servicio de auditoría carece de una ruta de consulta por múltiples criterios (DR-006). Tampoco se representan la revisión de datos y la protección de la privacidad (NFR-004 y DR-008), los límites de capacidad (NFR-008), la recuperación operativa (NFR-017, NFR-018 y NFR-020) ni las restricciones del entorno cliente (C-002 y C-003). Se reconocen el cliente WeChat, el catálogo, los pedidos, la autenticación, la persistencia y la monitorización básica.\"}, \"faithfulness\": {\"score\": 2, \"reasoning\": \"La SRS exige una interfaz administrativa, controles de seguridad y una base de datos. El diagrama añade una consola web, un API Gateway, un clúster de caché distribuida y un almacén relacional sin evidencia que establezca esas decisiones concretas. La mención de métricas de caché en NFR-019 no especifica su topología. Las 14 relaciones incorporan protocolos o mecanismos de integración que la SRS deja abiertos, entre ellos HTTPS/REST, gRPC, eventos asíncronos, OTLP/OpenTelemetry, SQL/TLS y el protocolo Redis.\"}, \"architectural_rationality\": {\"score\": 2, \"reasoning\": \"Los servicios de catálogo, pedidos, autenticación y auditoría acceden directamente al almacén sin que aparezca la capa de datos diferenciada de la capa de entidad exigida por C-004. La auditoría recibe dos enlaces desde el gateway, sin indicar cuál registra las operaciones administrativas completadas (DR-006). El gateway y el almacén concentran dependencias, y el diagrama no muestra cómo se aislaría un fallo de módulo conforme a NFR-013. La división entre catálogo, pedidos y usuarios aporta límites funcionales reconocibles, pero la caché de catálogo solo constituye una respuesta parcial a las exigencias de concurrencia y latencia de NFR-005 y NFR-006.\"}, \"traceability\": {\"score\": 1, \"reasoning\": \"Ningún componente ni relación cita IDs de requisitos o incluye enlaces a la evidencia. Por nombre se pueden reconstruir correspondencias como el cliente WeChat con C-001, la persistencia de pedidos con DR-004 y la telemetría con NFR-019. El diagrama no documenta esas correspondencias ni aporta respaldo para las decisiones específicas de integración y topología.\"}, \"readability\": {\"score\": 3, \"reasoning\": \"La estructura plana no permite ubicar los componentes en las cuatro capas de C-004 ni distinguir los recorridos del cliente y de administración después de que ambos llegan al gateway. Los dos enlaces hacia auditoría, rotulados «Asynchronous Event/gRPC» y «gRPC», tienen el mismo origen y destino y no indican su propósito. Los nombres de los componentes y la dirección de las flechas permiten seguir el flujo general.\"}}, \"metrics\": {\"asr_coverage\": 0.1458, \"unsupported_inference_rate\": 0.75}}",
      "l2_raw_response": "{\n  \"scores\": {\n    \"completeness\": {\n      \"score\": 2,\n      \"reasoning\": \"El diagrama omite la publicación de productos, los favoritos y el centro personal (FR-007, FR-008 y DR-005). Los servicios de catálogo, pedidos y usuarios no muestran las operaciones administrativas de FR-009 a FR-018, y el servicio de auditoría carece de una ruta de consulta por múltiples criterios (DR-006). Tampoco se representan la revisión de datos y la protección de la privacidad (NFR-004 y DR-008), los límites de capacidad (NFR-008), la recuperación operativa (NFR-017, NFR-018 y NFR-020) ni las restricciones del entorno cliente (C-002 y C-003). Se reconocen el cliente WeChat, el catálogo, los pedidos, la autenticación, la persistencia y la monitorización básica.\"\n    },\n    \"faithfulness\": {\n      \"score\": 2,\n      \"reasoning\": \"La SRS exige una interfaz administrativa, controles de seguridad y una base de datos. El diagrama añade una consola web, un API Gateway, un clúster de caché distribuida y un almacén relacional sin evidencia que establezca esas decisiones concretas. La mención de métricas de caché en NFR-019 no especifica su topología. Las 14 relaciones incorporan protocolos o mecanismos de integración que la SRS deja abiertos, entre ellos HTTPS/REST, gRPC, eventos asíncronos, OTLP/OpenTelemetry, SQL/TLS y el protocolo Redis.\"\n    },\n    \"architectural_rationality\": {\n      \"score\": 2,\n      \"reasoning\": \"Los servicios de catálogo, pedidos, autenticación y auditoría acceden directamente al almacén sin que aparezca la capa de datos diferenciada de la capa de entidad exigida por C-004. La auditoría recibe dos enlaces desde el gateway, sin indicar cuál registra las operaciones administrativas completadas (DR-006). El gateway y el almacén concentran dependencias, y el diagrama no muestra cómo se aislaría un fallo de módulo conforme a NFR-013. La división entre catálogo, pedidos y usuarios aporta límites funcionales reconocibles, pero la caché de catálogo solo constituye una respuesta parcial a las exigencias de concurrencia y latencia de NFR-005 y NFR-006.\"\n    },\n    \"traceability\": {\n      \"score\": 1,\n      \"reasoning\": \"Ningún componente ni relación cita IDs de requisitos o incluye enlaces a la evidencia. Por nombre se pueden reconstruir correspondencias como el cliente WeChat con C-001, la persistencia de pedidos con DR-004 y la telemetría con NFR-019. El diagrama no documenta esas correspondencias ni aporta respaldo para las decisiones específicas de integración y topología.\"\n    },\n    \"readability\": {\n      \"score\": 3,\n      \"reasoning\": \"La estructura plana no permite ubicar los componentes en las cuatro capas de C-004 ni distinguir los recorridos del cliente y de administración después de que ambos llegan al gateway. Los dos enlaces hacia auditoría, rotulados «Asynchronous Event/gRPC» y «gRPC», tienen el mismo origen y destino y no indican su propósito. Los nombres de los componentes y la dirección de las flechas permiten seguir el flujo general.\"\n    }\n  },\n  \"metrics\": {\n    \"asr_coverage\": 0.1458,\n    \"unsupported_inference_rate\": 0.75\n  }\n}",
      "l2_normalized_json": "{\"scores\": {\"completeness\": {\"score\": 2, \"reasoning\": \"El diagrama omite la publicación de productos, los favoritos y el centro personal (FR-007, FR-008 y DR-005). Los servicios de catálogo, pedidos y usuarios no muestran las operaciones administrativas de FR-009 a FR-018, y el servicio de auditoría carece de una ruta de consulta por múltiples criterios (DR-006). Tampoco se representan la revisión de datos y la protección de la privacidad (NFR-004 y DR-008), los límites de capacidad (NFR-008), la recuperación operativa (NFR-017, NFR-018 y NFR-020) ni las restricciones del entorno cliente (C-002 y C-003). Se reconocen el cliente WeChat, el catálogo, los pedidos, la autenticación, la persistencia y la monitorización básica.\"}, \"faithfulness\": {\"score\": 2, \"reasoning\": \"La SRS exige una interfaz administrativa, controles de seguridad y una base de datos. El diagrama añade una consola web, un API Gateway, un clúster de caché distribuida y un almacén relacional sin evidencia que establezca esas decisiones concretas. La mención de métricas de caché en NFR-019 no especifica su topología. Las 14 relaciones incorporan protocolos o mecanismos de integración que la SRS deja abiertos, entre ellos HTTPS/REST, gRPC, eventos asíncronos, OTLP/OpenTelemetry, SQL/TLS y el protocolo Redis.\"}, \"architectural_rationality\": {\"score\": 2, \"reasoning\": \"Los servicios de catálogo, pedidos, autenticación y auditoría acceden directamente al almacén sin que aparezca la capa de datos diferenciada de la capa de entidad exigida por C-004. La auditoría recibe dos enlaces desde el gateway, sin indicar cuál registra las operaciones administrativas completadas (DR-006). El gateway y el almacén concentran dependencias, y el diagrama no muestra cómo se aislaría un fallo de módulo conforme a NFR-013. La división entre catálogo, pedidos y usuarios aporta límites funcionales reconocibles, pero la caché de catálogo solo constituye una respuesta parcial a las exigencias de concurrencia y latencia de NFR-005 y NFR-006.\"}, \"traceability\": {\"score\": 1, \"reasoning\": \"Ningún componente ni relación cita IDs de requisitos o incluye enlaces a la evidencia. Por nombre se pueden reconstruir correspondencias como el cliente WeChat con C-001, la persistencia de pedidos con DR-004 y la telemetría con NFR-019. El diagrama no documenta esas correspondencias ni aporta respaldo para las decisiones específicas de integración y topología.\"}, \"readability\": {\"score\": 3, \"reasoning\": \"La estructura plana no permite ubicar los componentes en las cuatro capas de C-004 ni distinguir los recorridos del cliente y de administración después de que ambos llegan al gateway. Los dos enlaces hacia auditoría, rotulados «Asynchronous Event/gRPC» y «gRPC», tienen el mismo origen y destino y no indican su propósito. Los nombres de los componentes y la dirección de las flechas permiten seguir el flujo general.\"}}, \"metrics\": {\"asr_coverage\": 0.1458, \"unsupported_inference_rate\": 0.75}}",
      "l2_format_repaired": false,
      "l2_error": null,
      "l2_requirement_coverage": 0.6875,
      "l2_requirement_coverage_percent": 68.75,
      "l2_requirement_coverage_status": "completed",
      "l2_requirement_coverage_error": null,
      "l2_requirement_coverage_version": "reqcov-main-responsibility-v1",
      "l2_requirement_count": 16,
      "l2_covered_requirement_count": 11,
      "l2_requirement_assessments_json": "[{\"req_id\": \"Campus_Helper-R001\", \"main_responsibility\": \"Product discovery through ranked and categorized browsing and product details for guests and registered users.\", \"covered\": 1, \"evidence\": [\"component \\\"Product Catalog Service\\\" as COMPPRODSVC\", \"COMPWMPCLIENT --> COMPAPIGW : HTTPS/REST\", \"COMPAPIGW --> COMPPRODSVC : gRPC\"], \"reason\": \"The product catalog is reachable from the WeChat client and represents the product discovery responsibility.\"}, {\"req_id\": \"Campus_Helper-R002\", \"main_responsibility\": \"Manage and persist the order lifecycle for logged-in users.\", \"covered\": 1, \"evidence\": [\"COMPWMPCLIENT --> COMPAPIGW : HTTPS/REST\", \"COMPAPIGW --> COMPORDERSVC : gRPC\", \"component \\\"Order Management Service\\\" as COMPORDERSVC\", \"COMPORDERSVC --> COMPDATASTORE : SQL/TLS\"], \"reason\": \"The client reaches a dedicated order management service with a direct persistence interface.\"}, {\"req_id\": \"Campus_Helper-R003\", \"main_responsibility\": \"Provide a personal center for viewing a user's favorites and order history.\", \"covered\": 0, \"evidence\": [], \"reason\": \"The view lacks a personal center, a favorites responsibility, or a relationship that groups favorites and order history for the current user.\"}, {\"req_id\": \"Campus_Helper-R004\", \"main_responsibility\": \"Enable administrators to inspect, search, modify, and delete products.\", \"covered\": 1, \"evidence\": [\"component \\\"Admin Web Console\\\" as COMPADMINWEB\", \"COMPADMINWEB --> COMPAPIGW : HTTPS/REST\", \"COMPAPIGW --> COMPPRODSVC : gRPC\", \"component \\\"Product Catalog Service\\\" as COMPPRODSVC\"], \"reason\": \"The administrator console and its gateway route to the product catalog jointly represent catalog administration.\"}, {\"req_id\": \"Campus_Helper-R005\", \"main_responsibility\": \"Enable administrators to view and modify orders.\", \"covered\": 1, \"evidence\": [\"component \\\"Admin Web Console\\\" as COMPADMINWEB\", \"COMPADMINWEB --> COMPAPIGW : HTTPS/REST\", \"COMPAPIGW --> COMPORDERSVC : gRPC\", \"component \\\"Order Management Service\\\" as COMPORDERSVC\"], \"reason\": \"The administrator console reaches the dedicated order management service through the gateway.\"}, {\"req_id\": \"Campus_Helper-R006\", \"main_responsibility\": \"Enable administrators to list, inspect, and modify user records.\", \"covered\": 1, \"evidence\": [\"component \\\"Admin Web Console\\\" as COMPADMINWEB\", \"COMPADMINWEB --> COMPAPIGW : HTTPS/REST\", \"COMPAPIGW --> COMPAUTHSVC : gRPC\", \"component \\\"User & Authentication Service\\\" as COMPAUTHSVC\", \"COMPAUTHSVC --> COMPDATASTORE : SQL/TLS\"], \"reason\": \"The administrator console reaches a service with an explicit user responsibility and access to persistent records.\"}, {\"req_id\": \"Campus_Helper-R007\", \"main_responsibility\": \"Record administrator operations and support filtered retrieval of audit logs.\", \"covered\": 1, \"evidence\": [\"COMPADMINWEB --> COMPAPIGW : HTTPS/REST\", \"component \\\"Audit Logging Service\\\" as COMPAUDITSVC\", \"COMPAPIGW --> COMPAUDITSVC : Asynchronous Event/gRPC\", \"COMPAPIGW --> COMPAUDITSVC : gRPC\", \"COMPAUDITSVC --> COMPDATASTORE : SQL/TLS\"], \"reason\": \"The audit service has an event path from the gateway for recording, a separate RPC connection for access, and persistent storage.\"}, {\"req_id\": \"Campus_Helper-R008\", \"main_responsibility\": \"Authenticate users and enforce access according to guest, registered-user, and administrator permissions.\", \"covered\": 1, \"evidence\": [\"component \\\"API Gateway & Security Filter\\\" as COMPAPIGW\", \"component \\\"User & Authentication Service\\\" as COMPAUTHSVC\", \"COMPAPIGW --> COMPAUTHSVC : gRPC\", \"COMPADMINWEB --> COMPAPIGW : HTTPS/REST\", \"COMPWMPCLIENT --> COMPAPIGW : HTTPS/REST\"], \"reason\": \"The security gateway provides an enforcement point for both client entry points and connects to a dedicated user and authentication service.\"}, {\"req_id\": \"Campus_Helper-R009\", \"main_responsibility\": \"Detect automated and malicious activity and protect server-side request processing through input validation and SQL injection defenses.\", \"covered\": 0, \"evidence\": [\"component \\\"API Gateway & Security Filter\\\" as COMPAPIGW\"], \"reason\": \"The general security filter leaves abuse detection, input validation, and SQL injection protection unspecified.\"}, {\"req_id\": \"Campus_Helper-R010\", \"main_responsibility\": \"Protect personalized data from unauthorized access and review data before or during persistence.\", \"covered\": 0, \"evidence\": [\"component \\\"API Gateway & Security Filter\\\" as COMPAPIGW\", \"COMPAUTHSVC --> COMPDATASTORE : SQL/TLS\"], \"reason\": \"Gateway filtering and encrypted transport provide general security support, while personal-data controls and review at the persistence boundary are absent.\"}, {\"req_id\": \"Campus_Helper-R011\", \"main_responsibility\": \"Keep service and search response times low under normal and peak demand.\", \"covered\": 1, \"evidence\": [\"component \\\"Distributed Cache Cluster\\\" as COMPCACHE\", \"COMPPRODSVC --> COMPCACHE : Redis Protocol\", \"COMPPRODSVC --> COMPDATASTORE : SQL/TLS\"], \"reason\": \"The catalog's dedicated distributed cache supports lower read latency and reduced database load.\"}, {\"req_id\": \"Campus_Helper-R012-A\", \"main_responsibility\": \"Contain faults, keep unaffected modules available, and recover services through restart, rollback, or emergency updates.\", \"covered\": 0, \"evidence\": [], \"reason\": \"The service boundaries identify separate responsibilities, while fault containment and service recovery mechanisms are unspecified.\"}, {\"req_id\": \"Campus_Helper-R012-B\", \"main_responsibility\": \"Collect runtime metrics and logs to locate faults across services and infrastructure.\", \"covered\": 1, \"evidence\": [\"component \\\"Observability & Telemetry System\\\" as COMPOBSERVABILITY\", \"COMPAPIGW --> COMPOBSERVABILITY : OTLP/OpenTelemetry\", \"COMPORDERSVC --> COMPOBSERVABILITY : OTLP/OpenTelemetry\"], \"reason\": \"A dedicated observability system receives telemetry from multiple components and provides an architectural basis for fault localization.\"}, {\"req_id\": \"Campus_Helper-R013\", \"main_responsibility\": \"Maintain decoupled modules with interface boundaries that support future upgrades.\", \"covered\": 1, \"evidence\": [\"COMPAPIGW --> COMPAUTHSVC : gRPC\", \"COMPAPIGW --> COMPORDERSVC : gRPC\", \"COMPAPIGW --> COMPPRODSVC : gRPC\"], \"reason\": \"Separate services behind explicit gateway interfaces provide boundaries for extending or upgrading individual capabilities.\"}, {\"req_id\": \"Campus_Helper-R014\", \"main_responsibility\": \"Provide a coherent, discoverable interface with navigation or help that supports self-learning.\", \"covered\": 0, \"evidence\": [\"component \\\"WeChat Mini Program Client\\\" as COMPWMPCLIENT\", \"component \\\"Admin Web Console\\\" as COMPADMINWEB\"], \"reason\": \"The client components identify presentation entry points, while navigation, help, and shared interaction structure are unspecified.\"}, {\"req_id\": \"Campus_Helper-R015\", \"main_responsibility\": \"Deliver platform services through a WeChat Mini Program for the specified Android and WeChat environment.\", \"covered\": 1, \"evidence\": [\"component \\\"WeChat Mini Program Client\\\" as COMPWMPCLIENT\", \"COMPWMPCLIENT --> COMPAPIGW : HTTPS/REST\"], \"reason\": \"The view explicitly identifies a WeChat Mini Program as the client that accesses platform services.\"}]",
      "l2_requirement_coverage_raw_response": "{\n  \"requirement_assessments\": [\n    {\n      \"req_id\": \"Campus_Helper-R001\",\n      \"main_responsibility\": \"Product discovery through ranked and categorized browsing and product details for guests and registered users.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"Product Catalog Service\\\" as COMPPRODSVC\",\n        \"COMPWMPCLIENT --> COMPAPIGW : HTTPS/REST\",\n        \"COMPAPIGW --> COMPPRODSVC : gRPC\"\n      ],\n      \"reason\": \"The product catalog is reachable from the WeChat client and represents the product discovery responsibility.\"\n    },\n    {\n      \"req_id\": \"Campus_Helper-R002\",\n      \"main_responsibility\": \"Manage and persist the order lifecycle for logged-in users.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"COMPWMPCLIENT --> COMPAPIGW : HTTPS/REST\",\n        \"COMPAPIGW --> COMPORDERSVC : gRPC\",\n        \"component \\\"Order Management Service\\\" as COMPORDERSVC\",\n        \"COMPORDERSVC --> COMPDATASTORE : SQL/TLS\"\n      ],\n      \"reason\": \"The client reaches a dedicated order management service with a direct persistence interface.\"\n    },\n    {\n      \"req_id\": \"Campus_Helper-R003\",\n      \"main_responsibility\": \"Provide a personal center for viewing a user's favorites and order history.\",\n      \"covered\": 0,\n      \"evidence\": [],\n      \"reason\": \"The view lacks a personal center, a favorites responsibility, or a relationship that groups favorites and order history for the current user.\"\n    },\n    {\n      \"req_id\": \"Campus_Helper-R004\",\n      \"main_responsibility\": \"Enable administrators to inspect, search, modify, and delete products.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"Admin Web Console\\\" as COMPADMINWEB\",\n        \"COMPADMINWEB --> COMPAPIGW : HTTPS/REST\",\n        \"COMPAPIGW --> COMPPRODSVC : gRPC\",\n        \"component \\\"Product Catalog Service\\\" as COMPPRODSVC\"\n      ],\n      \"reason\": \"The administrator console and its gateway route to the product catalog jointly represent catalog administration.\"\n    },\n    {\n      \"req_id\": \"Campus_Helper-R005\",\n      \"main_responsibility\": \"Enable administrators to view and modify orders.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"Admin Web Console\\\" as COMPADMINWEB\",\n        \"COMPADMINWEB --> COMPAPIGW : HTTPS/REST\",\n        \"COMPAPIGW --> COMPORDERSVC : gRPC\",\n        \"component \\\"Order Management Service\\\" as COMPORDERSVC\"\n      ],\n      \"reason\": \"The administrator console reaches the dedicated order management service through the gateway.\"\n    },\n    {\n      \"req_id\": \"Campus_Helper-R006\",\n      \"main_responsibility\": \"Enable administrators to list, inspect, and modify user records.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"Admin Web Console\\\" as COMPADMINWEB\",\n        \"COMPADMINWEB --> COMPAPIGW : HTTPS/REST\",\n        \"COMPAPIGW --> COMPAUTHSVC : gRPC\",\n        \"component \\\"User & Authentication Service\\\" as COMPAUTHSVC\",\n        \"COMPAUTHSVC --> COMPDATASTORE : SQL/TLS\"\n      ],\n      \"reason\": \"The administrator console reaches a service with an explicit user responsibility and access to persistent records.\"\n    },\n    {\n      \"req_id\": \"Campus_Helper-R007\",\n      \"main_responsibility\": \"Record administrator operations and support filtered retrieval of audit logs.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"COMPADMINWEB --> COMPAPIGW : HTTPS/REST\",\n        \"component \\\"Audit Logging Service\\\" as COMPAUDITSVC\",\n        \"COMPAPIGW --> COMPAUDITSVC : Asynchronous Event/gRPC\",\n        \"COMPAPIGW --> COMPAUDITSVC : gRPC\",\n        \"COMPAUDITSVC --> COMPDATASTORE : SQL/TLS\"\n      ],\n      \"reason\": \"The audit service has an event path from the gateway for recording, a separate RPC connection for access, and persistent storage.\"\n    },\n    {\n      \"req_id\": \"Campus_Helper-R008\",\n      \"main_responsibility\": \"Authenticate users and enforce access according to guest, registered-user, and administrator permissions.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"API Gateway & Security Filter\\\" as COMPAPIGW\",\n        \"component \\\"User & Authentication Service\\\" as COMPAUTHSVC\",\n        \"COMPAPIGW --> COMPAUTHSVC : gRPC\",\n        \"COMPADMINWEB --> COMPAPIGW : HTTPS/REST\",\n        \"COMPWMPCLIENT --> COMPAPIGW : HTTPS/REST\"\n      ],\n      \"reason\": \"The security gateway provides an enforcement point for both client entry points and connects to a dedicated user and authentication service.\"\n    },\n    {\n      \"req_id\": \"Campus_Helper-R009\",\n      \"main_responsibility\": \"Detect automated and malicious activity and protect server-side request processing through input validation and SQL injection defenses.\",\n      \"covered\": 0,\n      \"evidence\": [\n        \"component \\\"API Gateway & Security Filter\\\" as COMPAPIGW\"\n      ],\n      \"reason\": \"The general security filter leaves abuse detection, input validation, and SQL injection protection unspecified.\"\n    },\n    {\n      \"req_id\": \"Campus_Helper-R010\",\n      \"main_responsibility\": \"Protect personalized data from unauthorized access and review data before or during persistence.\",\n      \"covered\": 0,\n      \"evidence\": [\n        \"component \\\"API Gateway & Security Filter\\\" as COMPAPIGW\",\n        \"COMPAUTHSVC --> COMPDATASTORE : SQL/TLS\"\n      ],\n      \"reason\": \"Gateway filtering and encrypted transport provide general security support, while personal-data controls and review at the persistence boundary are absent.\"\n    },\n    {\n      \"req_id\": \"Campus_Helper-R011\",\n      \"main_responsibility\": \"Keep service and search response times low under normal and peak demand.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"Distributed Cache Cluster\\\" as COMPCACHE\",\n        \"COMPPRODSVC --> COMPCACHE : Redis Protocol\",\n        \"COMPPRODSVC --> COMPDATASTORE : SQL/TLS\"\n      ],\n      \"reason\": \"The catalog's dedicated distributed cache supports lower read latency and reduced database load.\"\n    },\n    {\n      \"req_id\": \"Campus_Helper-R012-A\",\n      \"main_responsibility\": \"Contain faults, keep unaffected modules available, and recover services through restart, rollback, or emergency updates.\",\n      \"covered\": 0,\n      \"evidence\": [],\n      \"reason\": \"The service boundaries identify separate responsibilities, while fault containment and service recovery mechanisms are unspecified.\"\n    },\n    {\n      \"req_id\": \"Campus_Helper-R012-B\",\n      \"main_responsibility\": \"Collect runtime metrics and logs to locate faults across services and infrastructure.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"Observability & Telemetry System\\\" as COMPOBSERVABILITY\",\n        \"COMPAPIGW --> COMPOBSERVABILITY : OTLP/OpenTelemetry\",\n        \"COMPORDERSVC --> COMPOBSERVABILITY : OTLP/OpenTelemetry\"\n      ],\n      \"reason\": \"A dedicated observability system receives telemetry from multiple components and provides an architectural basis for fault localization.\"\n    },\n    {\n      \"req_id\": \"Campus_Helper-R013\",\n      \"main_responsibility\": \"Maintain decoupled modules with interface boundaries that support future upgrades.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"COMPAPIGW --> COMPAUTHSVC : gRPC\",\n        \"COMPAPIGW --> COMPORDERSVC : gRPC\",\n        \"COMPAPIGW --> COMPPRODSVC : gRPC\"\n      ],\n      \"reason\": \"Separate services behind explicit gateway interfaces provide boundaries for extending or upgrading individual capabilities.\"\n    },\n    {\n      \"req_id\": \"Campus_Helper-R014\",\n      \"main_responsibility\": \"Provide a coherent, discoverable interface with navigation or help that supports self-learning.\",\n      \"covered\": 0,\n      \"evidence\": [\n        \"component \\\"WeChat Mini Program Client\\\" as COMPWMPCLIENT\",\n        \"component \\\"Admin Web Console\\\" as COMPADMINWEB\"\n      ],\n      \"reason\": \"The client components identify presentation entry points, while navigation, help, and shared interaction structure are unspecified.\"\n    },\n    {\n      \"req_id\": \"Campus_Helper-R015\",\n      \"main_responsibility\": \"Deliver platform services through a WeChat Mini Program for the specified Android and WeChat environment.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"WeChat Mini Program Client\\\" as COMPWMPCLIENT\",\n        \"COMPWMPCLIENT --> COMPAPIGW : HTTPS/REST\"\n      ],\n      \"reason\": \"The view explicitly identifies a WeChat Mini Program as the client that accesses platform services.\"\n    }\n  ]\n}",
      "l2_input_signature": "f79f1838c2f330ae34e2af3b730ebe4aa6124eba1a55d6ae09564d4e1f29e81b",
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
    "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/salidas_evaluacion/JAVA/Campus_Helper/3_modelo_validado.json": "ef5c3685d3b8d2897b994c967773203a1b4ee4982a3b375771bcb25d83073bb9",
    "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/salidas_evaluacion/JAVA/Campus_Helper/4_codigo_final.puml": "1ffcbe8506d313ac548aa9a5aee1691039cd3424ec6f4ed9355e36fae7912695",
    "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/R2ABench/Dataset/E-R2A/JAVA/Campus_Helper/checked_srs.md": "a09aebd2fffa22d1442484de315a40a2f945f5de76c26428fa932b899f554f84"
  }
}
```


## Tabla comparativa

| # | Lenguaje | Proyecto | Estado operativo | \|R\| entrada | \|R_A\| | \|C\| | \|K\| | Cobertura(R_A) | Revisión estructural | Render SVG | Nodos GT | Relaciones GT | \|C\|/Nodos GT | \|K\|/Rel. GT |
|---:|---|---|---|---:|---:|---:|---:|---:|:---:|:---:|---:|---:|---:|---:|
| 1 | JAVA | Campus_Helper | F3 aceptado | 16 | 16 | 10 | 14 | 100.0 % | Conforme | — | 38 | 12 | 0.26 | 1.17 |
| | | **Promedio** | | 16 | 16 | 10 | 14 | 100.0 % | | | 38 | 12 | 0.26 | 1.17 |

## Evaluación R2ABench

L1 jerárquico usa proporciones de 0 a 1. Las cinco dimensiones de L2 usan escala de 1 a 5. ReqCov se informa en porcentaje.

| Proyecto | L1 | Precisión | Recall | F1 | L2 | Completitud | Fidelidad al SRS | Racionalidad | Trazabilidad | Legibilidad | ReqCov % |
|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|
| JAVA/Campus_Helper | passed | 0.077 | 0.200 | 0.111 | passed | 2 | 2 | 2 | 1 | 3 | 68.8 |

## Estadísticas descriptivas

| Métrica | n | Media | Mediana | Mín. | Máx. |
|---|---:|---:|---:|---:|---:|
| \|R_A\| (requisitos del modelo) | 1 | 16.0 | 16.0 | 16.0 | 16.0 |
| \|C\| (componentes generados) | 1 | 10.0 | 10.0 | 10.0 | 10.0 |
| \|K\| (conectores generados) | 1 | 14.0 | 14.0 | 14.0 | 14.0 |
| Cobertura(R_A) % | 1 | 100.0 | 100.0 | 100.0 | 100.0 |
| Nodos GT | 1 | 38.0 | 38.0 | 38.0 | 38.0 |
| Relaciones GT | 1 | 12.0 | 12.0 | 12.0 | 12.0 |
| \|C\| / Nodos GT | 1 | 0.26 | 0.26 | 0.26 | 0.26 |
| \|K\| / Relaciones GT | 1 | 1.17 | 1.17 | 1.17 | 1.17 |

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
