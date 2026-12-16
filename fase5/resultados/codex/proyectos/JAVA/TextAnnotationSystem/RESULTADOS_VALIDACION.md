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
| JAVA/TextAnnotationSystem | passed | passed | passed | passed | not_run | not_run | passed | passed | passed |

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

#### JAVA/TextAnnotationSystem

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
      "comp-annotation-service": "compannotationservice",
      "comp-api-gateway": "compapigateway",
      "comp-async-conversion-worker": "compasyncconversionworker",
      "comp-auth-service": "compauthservice",
      "comp-cache": "compcache",
      "comp-document-service": "compdocumentservice",
      "comp-message-broker": "compmessagebroker",
      "comp-mining-service": "compminingservice",
      "comp-object-storage": "compobjectstorage",
      "comp-project-task-service": "compprojecttaskservice",
      "comp-relational-db": "comprelationaldb",
      "comp-web-client": "compwebclient"
    },
    "status": "passed"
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
      "l1_reference_node_count": 15,
      "l1_predicted_node_count": 12,
      "l1_reference_edge_count": 10,
      "l1_predicted_edge_count": 18,
      "l1_node_coverage": 0.666667,
      "l1_gen_precision": 1.0,
      "l1_edge_precision": 0.833333,
      "l1_edge_recall": 0.4,
      "l1_edge_f1": 0.540541,
      "l1_boundary_accuracy": 1.0,
      "l1_matched_group_count": 9,
      "l1_structural_similarity": 78.125,
      "l1_structural_discrepancy": 14,
      "l1_structural_denominator": 64,
      "l1_unmatched_reference_node_count": 5,
      "l1_unmatched_predicted_node_count": 0,
      "l1_matched_node_count": 12,
      "l1_layer_disagreement_count": 0,
      "l1_unmatched_reference_edge_count": 6,
      "l1_unmatched_predicted_edge_count": 3,
      "l1_comparable_reference_edge_count": 10,
      "l1_comparable_predicted_edge_count": 18,
      "l1_covered_reference_edge_count": 4,
      "l1_supported_predicted_edge_count": 15,
      "l1_excluded_internal_reference_edge_count": 0,
      "l1_excluded_internal_predicted_edge_count": 0,
      "l1_reference_grouping_node_count": 6,
      "l1_reference_container_edge_count": 10,
      "l1_reference_undirected_edge_count": 0,
      "l1_reference_duplicate_edge_count": 0,
      "l1_reference_layout_edge_count": 0,
      "l1_predicted_grouping_node_count": 0,
      "l1_predicted_container_edge_count": 0,
      "l1_predicted_undirected_edge_count": 0,
      "l1_predicted_duplicate_edge_count": 0,
      "l1_predicted_layout_edge_count": 0,
      "l1_alignment_metric_version": "l1-correspondence-v2",
      "l1_reference_graph_node_count": 21,
      "l1_reference_unanchored_edge_count": 3,
      "l1_reference_included_container_edge_count": 10,
      "l1_predicted_graph_node_count": 12,
      "l1_predicted_unanchored_edge_count": 0,
      "l1_predicted_included_container_edge_count": 0,
      "l1_god_ratio": 0.083333
    },
    "edge_audit": {
      "precision": 0.8333333333333334,
      "recall": 0.4,
      "f1": 0.5405405405405406,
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
          "Global::API Gateway and Reverse Proxy",
          "Global::Annotation Core Service"
        ],
        [
          "Global::API Gateway and Reverse Proxy",
          "Global::Authentication and Role Management Service"
        ],
        [
          "Global::API Gateway and Reverse Proxy",
          "Global::Document Management Service"
        ],
        [
          "Global::API Gateway and Reverse Proxy",
          "Global::Information Mining and Few-Shot Service"
        ],
        [
          "Global::API Gateway and Reverse Proxy",
          "Global::Project and Task Management Service"
        ],
        [
          "Global::Annotation Core Service",
          "Global::Information Mining and Few-Shot Service"
        ],
        [
          "Global::Annotation Core Service",
          "Global::Relational Database"
        ],
        [
          "Global::Authentication and Role Management Service",
          "Global::Distributed Cache Layer"
        ],
        [
          "Global::Authentication and Role Management Service",
          "Global::Relational Database"
        ],
        [
          "Global::Document Conversion Worker",
          "Global::Document Management Service"
        ],
        [
          "Global::Document Conversion Worker",
          "Global::Object Storage Service"
        ],
        [
          "Global::Document Management Service",
          "Global::Message and Event Broker"
        ],
        [
          "Global::Document Management Service",
          "Global::Object Storage Service"
        ],
        [
          "Global::Document Management Service",
          "Global::Relational Database"
        ],
        [
          "Global::Message and Event Broker",
          "Global::Document Conversion Worker"
        ],
        [
          "Global::Project and Task Management Service",
          "Global::Distributed Cache Layer"
        ],
        [
          "Global::Project and Task Management Service",
          "Global::Relational Database"
        ],
        [
          "Global::Single Page Web Application",
          "Global::API Gateway and Reverse Proxy"
        ]
      ],
      "covered_reference_edges": [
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
          "Global::Business Service Layer-\\nSpring Boot"
        ]
      ],
      "supported_predicted_edges": [
        [
          "Global::API Gateway and Reverse Proxy",
          "Global::Annotation Core Service"
        ],
        [
          "Global::API Gateway and Reverse Proxy",
          "Global::Authentication and Role Management Service"
        ],
        [
          "Global::API Gateway and Reverse Proxy",
          "Global::Document Management Service"
        ],
        [
          "Global::API Gateway and Reverse Proxy",
          "Global::Information Mining and Few-Shot Service"
        ],
        [
          "Global::API Gateway and Reverse Proxy",
          "Global::Project and Task Management Service"
        ],
        [
          "Global::Annotation Core Service",
          "Global::Relational Database"
        ],
        [
          "Global::Authentication and Role Management Service",
          "Global::Distributed Cache Layer"
        ],
        [
          "Global::Authentication and Role Management Service",
          "Global::Relational Database"
        ],
        [
          "Global::Document Conversion Worker",
          "Global::Object Storage Service"
        ],
        [
          "Global::Document Management Service",
          "Global::Object Storage Service"
        ],
        [
          "Global::Document Management Service",
          "Global::Relational Database"
        ],
        [
          "Global::Message and Event Broker",
          "Global::Document Conversion Worker"
        ],
        [
          "Global::Project and Task Management Service",
          "Global::Distributed Cache Layer"
        ],
        [
          "Global::Project and Task Management Service",
          "Global::Relational Database"
        ],
        [
          "Global::Single Page Web Application",
          "Global::API Gateway and Reverse Proxy"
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
          "Global::Annotation Core Service",
          "Global::Information Mining and Few-Shot Service"
        ],
        [
          "Global::Document Conversion Worker",
          "Global::Document Management Service"
        ],
        [
          "Global::Document Management Service",
          "Global::Message and Event Broker"
        ]
      ],
      "internal_reference_edges": [],
      "internal_predicted_edges": [],
      "reference_witnesses": [
        {
          "edge_index": 3,
          "counterpart_index": 17,
          "source_group": 0,
          "target_group": 7
        },
        {
          "edge_index": 4,
          "counterpart_index": 6,
          "source_group": 1,
          "target_group": 5
        },
        {
          "edge_index": 5,
          "counterpart_index": 0,
          "source_group": 7,
          "target_group": 1
        },
        {
          "edge_index": 7,
          "counterpart_index": 14,
          "source_group": 8,
          "target_group": 3
        }
      ],
      "predicted_witnesses": [
        {
          "edge_index": 0,
          "counterpart_index": 5,
          "source_group": 7,
          "target_group": 1
        },
        {
          "edge_index": 1,
          "counterpart_index": 5,
          "source_group": 7,
          "target_group": 2
        },
        {
          "edge_index": 2,
          "counterpart_index": 5,
          "source_group": 7,
          "target_group": 2
        },
        {
          "edge_index": 3,
          "counterpart_index": 5,
          "source_group": 7,
          "target_group": 3
        },
        {
          "edge_index": 4,
          "counterpart_index": 5,
          "source_group": 7,
          "target_group": 2
        },
        {
          "edge_index": 6,
          "counterpart_index": 4,
          "source_group": 1,
          "target_group": 5
        },
        {
          "edge_index": 7,
          "counterpart_index": 4,
          "source_group": 2,
          "target_group": 6
        },
        {
          "edge_index": 8,
          "counterpart_index": 4,
          "source_group": 2,
          "target_group": 5
        },
        {
          "edge_index": 10,
          "counterpart_index": 4,
          "source_group": 3,
          "target_group": 4
        },
        {
          "edge_index": 12,
          "counterpart_index": 4,
          "source_group": 2,
          "target_group": 4
        },
        {
          "edge_index": 13,
          "counterpart_index": 4,
          "source_group": 2,
          "target_group": 5
        },
        {
          "edge_index": 14,
          "counterpart_index": 7,
          "source_group": 8,
          "target_group": 3
        },
        {
          "edge_index": 15,
          "counterpart_index": 4,
          "source_group": 2,
          "target_group": 6
        },
        {
          "edge_index": 16,
          "counterpart_index": 4,
          "source_group": 2,
          "target_group": 5
        },
        {
          "edge_index": 17,
          "counterpart_index": 3,
          "source_group": 0,
          "target_group": 7
        }
      ],
      "reference_endpoint_anchors": {
        "Annotation Models::Entity Model - ChatGPT/\\nLLM": [],
        "Annotation Models::Paragraph Model - Google\\nBERT": [],
        "Application Layer-Ant\\nDesign / Vue.js::Intelligent Mining": [
          0
        ],
        "Application Layer-Ant\\nDesign / Vue.js::Preset Sharing": [],
        "Application Layer-Ant\\nDesign / Vue.js::Text Annotation": [
          0
        ],
        "Business Service Layer-\\nSpring Boot::Annotation Service": [
          1
        ],
        "Business Service Layer-\\nSpring Boot::Management Service": [
          2
        ],
        "Business Service Layer-\\nSpring Boot::Mining Service": [
          3
        ],
        "Data Storage Layer::MinIO Object Storage": [
          4
        ],
        "Data Storage Layer::MySQL Structured\\nDatabase": [
          5
        ],
        "Data Storage Layer::Redis Cache": [
          6
        ],
        "Gateway Layer::Nginx Gateway": [
          7
        ],
        "Global::Annotation Models": [],
        "Global::Application Layer-Ant\\nDesign / Vue.js": [
          0
        ],
        "Global::Business Service Layer-\\nSpring Boot": [
          1,
          2,
          3
        ],
        "Global::Data Storage Layer": [
          4,
          5,
          6
        ],
        "Global::Gateway Layer": [
          7
        ],
        "Global::Infrastructure Layer": [
          8
        ],
        "Infrastructure Layer::Docker Containerization": [],
        "Infrastructure Layer::RabbitMQ Message Queue": [
          8
        ],
        "Infrastructure Layer::Tencent Cloud Server": []
      },
      "predicted_endpoint_anchors": {
        "Global::API Gateway and Reverse Proxy": [
          7
        ],
        "Global::Annotation Core Service": [
          1
        ],
        "Global::Authentication and Role Management Service": [
          2
        ],
        "Global::Distributed Cache Layer": [
          6
        ],
        "Global::Document Conversion Worker": [
          3
        ],
        "Global::Document Management Service": [
          2
        ],
        "Global::Information Mining and Few-Shot Service": [
          3
        ],
        "Global::Message and Event Broker": [
          8
        ],
        "Global::Object Storage Service": [
          4
        ],
        "Global::Project and Task Management Service": [
          2
        ],
        "Global::Relational Database": [
          5
        ],
        "Global::Single Page Web Application": [
          0
        ]
      },
      "reference_unanchored_edges": [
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
        ]
      ],
      "predicted_unanchored_edges": []
    },
    "alignment_source": "judge",
    "alignment_file": "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/fase5/resultados/codex/proyectos/JAVA/TextAnnotationSystem/evidencias_benchmark/l1-42626bcac3d80c73ef861e92e9a66de3903b1fa644e7b4f9088d117db2e38395.json",
    "alignment_provenance": {
      "fingerprint": "c89e818843fb6cb882733cfb31ce85a4ecccbae7647b726968b3c8a12c87e2bb",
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
    "alignment_data_sha256": "d4ef7841eced8e297352d8ffa5424da7538ba61eb06d29dc2b44289ec75c772e"
  },
  "l2": {
    "status": "passed",
    "model": "gpt-6.2-sol",
    "source": "judge",
    "evidence_file": "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/fase5/resultados/codex/proyectos/JAVA/TextAnnotationSystem/evidencias_benchmark/l2-6563580209eccd70dadbf772a92733831f64d26928f31faea03a09fd24b2053f.json",
    "metrics": {
      "l2_status": "completed",
      "l2_completeness_score": 2,
      "l2_completeness_reasoning": "The diagram omits Docker and Tencent Cloud (C-009, C-010), Spring Cloud discovery and configuration (COM-003), and the Spring Gateway and Spring Security stack (C-003). It shows neither model selection nor the BERT paragraph model and external GPT entity interface (FR-019, FR-021, API-003, C-007). The generic annotation and task components leave preset management, task assignment and completion, and result export unauditable (FR-005, FR-011, FR-012, FR-016). ASR coverage counts 5 of 12 architectural concerns at the mechanism level: structured/object storage separation, caching, queued conversion, annotation-to-mining handoff, and few-shot extraction. The other seven lack adequate representation: preset-driven accuracy, model selection and integration, the prescribed web stack and asynchronous HTTP path, gateway security, service discovery/configuration/load balancing, layered data access, and containerized cloud deployment. Mechanism-level credit does not imply compliance with the named technology constraints.",
      "l2_faithfulness_score": 2,
      "l2_faithfulness_reasoning": "COM-001 specifies Axios HTTP calls, while the client edge adds WSS. COM-003 does not establish gRPC or REST for the depicted service calls, and COM-004 and C-008 specify RabbitMQ without a Kafka alternative. C-006 supports Redis and Minio, but does not establish a distributed cache topology or the depicted TCP/RESP and S3 API contracts. The unsupported inference rate counts 15 of 30 declarations and relations with at least one unsupported assertion: the distributed-cache declaration, seven gRPC-bearing edges, two edges offering Kafka, the WSS-bearing edge, two S3 API edges, and two TCP/RESP edges.",
      "l2_architectural_rationality_score": 3,
      "l2_architectural_rationality_reasoning": "A single gateway/proxy box obscures how Nginx forwarding and load balancing relate to Spring Gateway and Spring Security enforcement (COM-002, C-003). The annotation-to-mining arrow names a protocol without identifying the annotation results passed downstream (DIO-003). The conversion flow has no visible update path for the required PDF, HTML, and TXT references (DIF-001, DIO-002). Separate object and relational stores and a broker feeding a conversion worker nevertheless provide a sensible division of storage and asynchronous processing responsibilities.",
      "l2_traceability_score": 1,
      "l2_traceability_reasoning": "No component or relation cites a requirement ID. The broker-to-worker edge can be linked by inspection to COM-004, FR-018, and NFR-009, but its Kafka alternative has no source. The annotation-to-mining edge is consistent with AD-001, yet its label identifies neither DIO-003 nor the annotation results being transferred. Labels such as Relational Database also leave the explicit MySQL constraint in DSR-001 implicit, so an auditor must reconstruct even the strongest mappings.",
      "l2_readability_score": 3,
      "l2_readability_reasoning": "The flat component view has no subsystem, external-system, or deployment grouping, which makes the two ITAS subsystems and their runtime boundaries hard to locate. The gateway/proxy label merges two distinct responsibilities, and slash-separated protocol labels make it unclear whether each edge shows alternatives or simultaneous interfaces. Consistent component and arrow notation still makes the main request and conversion paths readable.",
      "l2_asr_coverage": 0.4167,
      "l2_unsupported_inference_rate": 0.5,
      "l2_raw_json": "{\"scores\": {\"completeness\": {\"score\": 2, \"reasoning\": \"The diagram omits Docker and Tencent Cloud (C-009, C-010), Spring Cloud discovery and configuration (COM-003), and the Spring Gateway and Spring Security stack (C-003). It shows neither model selection nor the BERT paragraph model and external GPT entity interface (FR-019, FR-021, API-003, C-007). The generic annotation and task components leave preset management, task assignment and completion, and result export unauditable (FR-005, FR-011, FR-012, FR-016). ASR coverage counts 5 of 12 architectural concerns at the mechanism level: structured/object storage separation, caching, queued conversion, annotation-to-mining handoff, and few-shot extraction. The other seven lack adequate representation: preset-driven accuracy, model selection and integration, the prescribed web stack and asynchronous HTTP path, gateway security, service discovery/configuration/load balancing, layered data access, and containerized cloud deployment. Mechanism-level credit does not imply compliance with the named technology constraints.\"}, \"faithfulness\": {\"score\": 2, \"reasoning\": \"COM-001 specifies Axios HTTP calls, while the client edge adds WSS. COM-003 does not establish gRPC or REST for the depicted service calls, and COM-004 and C-008 specify RabbitMQ without a Kafka alternative. C-006 supports Redis and Minio, but does not establish a distributed cache topology or the depicted TCP/RESP and S3 API contracts. The unsupported inference rate counts 15 of 30 declarations and relations with at least one unsupported assertion: the distributed-cache declaration, seven gRPC-bearing edges, two edges offering Kafka, the WSS-bearing edge, two S3 API edges, and two TCP/RESP edges.\"}, \"architectural_rationality\": {\"score\": 3, \"reasoning\": \"A single gateway/proxy box obscures how Nginx forwarding and load balancing relate to Spring Gateway and Spring Security enforcement (COM-002, C-003). The annotation-to-mining arrow names a protocol without identifying the annotation results passed downstream (DIO-003). The conversion flow has no visible update path for the required PDF, HTML, and TXT references (DIF-001, DIO-002). Separate object and relational stores and a broker feeding a conversion worker nevertheless provide a sensible division of storage and asynchronous processing responsibilities.\"}, \"traceability\": {\"score\": 1, \"reasoning\": \"No component or relation cites a requirement ID. The broker-to-worker edge can be linked by inspection to COM-004, FR-018, and NFR-009, but its Kafka alternative has no source. The annotation-to-mining edge is consistent with AD-001, yet its label identifies neither DIO-003 nor the annotation results being transferred. Labels such as Relational Database also leave the explicit MySQL constraint in DSR-001 implicit, so an auditor must reconstruct even the strongest mappings.\"}, \"readability\": {\"score\": 3, \"reasoning\": \"The flat component view has no subsystem, external-system, or deployment grouping, which makes the two ITAS subsystems and their runtime boundaries hard to locate. The gateway/proxy label merges two distinct responsibilities, and slash-separated protocol labels make it unclear whether each edge shows alternatives or simultaneous interfaces. Consistent component and arrow notation still makes the main request and conversion paths readable.\"}}, \"metrics\": {\"asr_coverage\": 0.4167, \"unsupported_inference_rate\": 0.5}}",
      "l2_raw_response": "{\n  \"scores\": {\n    \"completeness\": {\n      \"score\": 2,\n      \"reasoning\": \"The diagram omits Docker and Tencent Cloud (C-009, C-010), Spring Cloud discovery and configuration (COM-003), and the Spring Gateway and Spring Security stack (C-003). It shows neither model selection nor the BERT paragraph model and external GPT entity interface (FR-019, FR-021, API-003, C-007). The generic annotation and task components leave preset management, task assignment and completion, and result export unauditable (FR-005, FR-011, FR-012, FR-016). ASR coverage counts 5 of 12 architectural concerns at the mechanism level: structured/object storage separation, caching, queued conversion, annotation-to-mining handoff, and few-shot extraction. The other seven lack adequate representation: preset-driven accuracy, model selection and integration, the prescribed web stack and asynchronous HTTP path, gateway security, service discovery/configuration/load balancing, layered data access, and containerized cloud deployment. Mechanism-level credit does not imply compliance with the named technology constraints.\"\n    },\n    \"faithfulness\": {\n      \"score\": 2,\n      \"reasoning\": \"COM-001 specifies Axios HTTP calls, while the client edge adds WSS. COM-003 does not establish gRPC or REST for the depicted service calls, and COM-004 and C-008 specify RabbitMQ without a Kafka alternative. C-006 supports Redis and Minio, but does not establish a distributed cache topology or the depicted TCP/RESP and S3 API contracts. The unsupported inference rate counts 15 of 30 declarations and relations with at least one unsupported assertion: the distributed-cache declaration, seven gRPC-bearing edges, two edges offering Kafka, the WSS-bearing edge, two S3 API edges, and two TCP/RESP edges.\"\n    },\n    \"architectural_rationality\": {\n      \"score\": 3,\n      \"reasoning\": \"A single gateway/proxy box obscures how Nginx forwarding and load balancing relate to Spring Gateway and Spring Security enforcement (COM-002, C-003). The annotation-to-mining arrow names a protocol without identifying the annotation results passed downstream (DIO-003). The conversion flow has no visible update path for the required PDF, HTML, and TXT references (DIF-001, DIO-002). Separate object and relational stores and a broker feeding a conversion worker nevertheless provide a sensible division of storage and asynchronous processing responsibilities.\"\n    },\n    \"traceability\": {\n      \"score\": 1,\n      \"reasoning\": \"No component or relation cites a requirement ID. The broker-to-worker edge can be linked by inspection to COM-004, FR-018, and NFR-009, but its Kafka alternative has no source. The annotation-to-mining edge is consistent with AD-001, yet its label identifies neither DIO-003 nor the annotation results being transferred. Labels such as Relational Database also leave the explicit MySQL constraint in DSR-001 implicit, so an auditor must reconstruct even the strongest mappings.\"\n    },\n    \"readability\": {\n      \"score\": 3,\n      \"reasoning\": \"The flat component view has no subsystem, external-system, or deployment grouping, which makes the two ITAS subsystems and their runtime boundaries hard to locate. The gateway/proxy label merges two distinct responsibilities, and slash-separated protocol labels make it unclear whether each edge shows alternatives or simultaneous interfaces. Consistent component and arrow notation still makes the main request and conversion paths readable.\"\n    }\n  },\n  \"metrics\": {\n    \"asr_coverage\": 0.4167,\n    \"unsupported_inference_rate\": 0.5\n  }\n}",
      "l2_normalized_json": "{\"scores\": {\"completeness\": {\"score\": 2, \"reasoning\": \"The diagram omits Docker and Tencent Cloud (C-009, C-010), Spring Cloud discovery and configuration (COM-003), and the Spring Gateway and Spring Security stack (C-003). It shows neither model selection nor the BERT paragraph model and external GPT entity interface (FR-019, FR-021, API-003, C-007). The generic annotation and task components leave preset management, task assignment and completion, and result export unauditable (FR-005, FR-011, FR-012, FR-016). ASR coverage counts 5 of 12 architectural concerns at the mechanism level: structured/object storage separation, caching, queued conversion, annotation-to-mining handoff, and few-shot extraction. The other seven lack adequate representation: preset-driven accuracy, model selection and integration, the prescribed web stack and asynchronous HTTP path, gateway security, service discovery/configuration/load balancing, layered data access, and containerized cloud deployment. Mechanism-level credit does not imply compliance with the named technology constraints.\"}, \"faithfulness\": {\"score\": 2, \"reasoning\": \"COM-001 specifies Axios HTTP calls, while the client edge adds WSS. COM-003 does not establish gRPC or REST for the depicted service calls, and COM-004 and C-008 specify RabbitMQ without a Kafka alternative. C-006 supports Redis and Minio, but does not establish a distributed cache topology or the depicted TCP/RESP and S3 API contracts. The unsupported inference rate counts 15 of 30 declarations and relations with at least one unsupported assertion: the distributed-cache declaration, seven gRPC-bearing edges, two edges offering Kafka, the WSS-bearing edge, two S3 API edges, and two TCP/RESP edges.\"}, \"architectural_rationality\": {\"score\": 3, \"reasoning\": \"A single gateway/proxy box obscures how Nginx forwarding and load balancing relate to Spring Gateway and Spring Security enforcement (COM-002, C-003). The annotation-to-mining arrow names a protocol without identifying the annotation results passed downstream (DIO-003). The conversion flow has no visible update path for the required PDF, HTML, and TXT references (DIF-001, DIO-002). Separate object and relational stores and a broker feeding a conversion worker nevertheless provide a sensible division of storage and asynchronous processing responsibilities.\"}, \"traceability\": {\"score\": 1, \"reasoning\": \"No component or relation cites a requirement ID. The broker-to-worker edge can be linked by inspection to COM-004, FR-018, and NFR-009, but its Kafka alternative has no source. The annotation-to-mining edge is consistent with AD-001, yet its label identifies neither DIO-003 nor the annotation results being transferred. Labels such as Relational Database also leave the explicit MySQL constraint in DSR-001 implicit, so an auditor must reconstruct even the strongest mappings.\"}, \"readability\": {\"score\": 3, \"reasoning\": \"The flat component view has no subsystem, external-system, or deployment grouping, which makes the two ITAS subsystems and their runtime boundaries hard to locate. The gateway/proxy label merges two distinct responsibilities, and slash-separated protocol labels make it unclear whether each edge shows alternatives or simultaneous interfaces. Consistent component and arrow notation still makes the main request and conversion paths readable.\"}}, \"metrics\": {\"asr_coverage\": 0.4167, \"unsupported_inference_rate\": 0.5}}",
      "l2_format_repaired": false,
      "l2_error": null,
      "l2_requirement_coverage": 0.7333333333333333,
      "l2_requirement_coverage_percent": 73.33333333333333,
      "l2_requirement_coverage_status": "completed",
      "l2_requirement_coverage_error": null,
      "l2_requirement_coverage_version": "reqcov-main-responsibility-v1",
      "l2_requirement_count": 15,
      "l2_covered_requirement_count": 11,
      "l2_requirement_assessments_json": "[{\"req_id\": \"TextAnnotationSystem-R001-A\", \"main_responsibility\": \"User account registration, authentication, session access, and profile viewing\", \"covered\": 1, \"evidence\": [\"component \\\"Authentication and Role Management Service\\\" as compauthservice\", \"compapigateway --> compauthservice : gRPC/HTTP REST\", \"compauthservice --> comprelationaldb : SQL Connection\"], \"reason\": \"The gateway-accessible authentication service and its relational storage connection represent the account and session responsibility.\"}, {\"req_id\": \"TextAnnotationSystem-R001-B\", \"main_responsibility\": \"Support for distinct user roles and authorized role and task switching that preserves workflow context\", \"covered\": 0, \"evidence\": [\"component \\\"Authentication and Role Management Service\\\" as compauthservice\", \"component \\\"Project and Task Management Service\\\" as compprojecttaskservice\"], \"reason\": \"The view assigns role and task management to services but shows no responsibility or interaction for switching contexts while preserving workflow state.\"}, {\"req_id\": \"TextAnnotationSystem-R002-A\", \"main_responsibility\": \"Administrator configuration and maintenance of paragraph and entity annotation and extraction presets, rules, and templates\", \"covered\": 0, \"evidence\": [\"component \\\"Annotation Core Service\\\" as compannotationservice\", \"component \\\"Information Mining and Few-Shot Service\\\" as compminingservice\"], \"reason\": \"The annotation and mining services do not identify a responsibility for defining or maintaining configurable presets, rules, or templates.\"}, {\"req_id\": \"TextAnnotationSystem-R002-B\", \"main_responsibility\": \"Annotation project administration and management of project annotator assignments\", \"covered\": 1, \"evidence\": [\"component \\\"Project and Task Management Service\\\" as compprojecttaskservice\", \"compprojecttaskservice --> comprelationaldb : SQL Connection\"], \"reason\": \"The named service explicitly owns project management and has a persistence connection. Annotator membership operations are not individually depicted.\"}, {\"req_id\": \"TextAnnotationSystem-R003-A\", \"main_responsibility\": \"Project document management, including metadata, file references, and file access\", \"covered\": 1, \"evidence\": [\"component \\\"Document Management Service\\\" as compdocumentservice\", \"compdocumentservice --> compobjectstorage : S3 API\", \"compdocumentservice --> comprelationaldb : SQL Connection\"], \"reason\": \"The document service represents document management, with separate connections supporting metadata persistence and stored file access.\"}, {\"req_id\": \"TextAnnotationSystem-R003-B\", \"main_responsibility\": \"Annotation tag management and lookup of tags associated with tasks or documents\", \"covered\": 0, \"evidence\": [], \"reason\": \"No component, interface, or relation identifies tag management or tag lookup by task or document.\"}, {\"req_id\": \"TextAnnotationSystem-R003-C\", \"main_responsibility\": \"Annotation task management, including assignment, lookup, completion, and task statistics\", \"covered\": 1, \"evidence\": [\"component \\\"Project and Task Management Service\\\" as compprojecttaskservice\", \"compapigateway --> compprojecttaskservice : gRPC/HTTP REST\", \"compprojecttaskservice --> comprelationaldb : SQL Connection\"], \"reason\": \"The named service explicitly owns task management and exposes it through the gateway with relational persistence support.\"}, {\"req_id\": \"TextAnnotationSystem-R004\", \"main_responsibility\": \"Manage and persist annotation marks and supply annotation results to downstream mining\", \"covered\": 1, \"evidence\": [\"component \\\"Annotation Core Service\\\" as compannotationservice\", \"compannotationservice --> comprelationaldb : SQL Connection\", \"compannotationservice --> compminingservice : gRPC/HTTP REST\"], \"reason\": \"The annotation service represents the core annotation responsibility and connects to both persistent storage and the downstream mining service.\"}, {\"req_id\": \"TextAnnotationSystem-R005-A\", \"main_responsibility\": \"Accept documents and process format conversions asynchronously, retaining converted representations\", \"covered\": 1, \"evidence\": [\"component \\\"Document Management Service\\\" as compdocumentservice\", \"component \\\"Document Conversion Worker\\\" as compasyncconversionworker\", \"compdocumentservice --> compmessagebroker : AMQP/Kafka Protocol\", \"compmessagebroker --> compasyncconversionworker : AMQP/Kafka Protocol\", \"compasyncconversionworker --> compobjectstorage : S3 API\"], \"reason\": \"Document management sends conversion work through a broker to a dedicated worker connected to object storage.\"}, {\"req_id\": \"TextAnnotationSystem-R005-B\", \"main_responsibility\": \"Run researcher-selected model workflows to extract paragraphs, entities, and other key information from documents\", \"covered\": 1, \"evidence\": [\"component \\\"Information Mining and Few-Shot Service\\\" as compminingservice\", \"compapigateway --> compminingservice : gRPC/HTTP REST\"], \"reason\": \"The gateway-accessible mining service represents the core model-based extraction workflow. Model selection and provider interfaces are not shown.\"}, {\"req_id\": \"TextAnnotationSystem-R006\", \"main_responsibility\": \"Provide web interfaces for account, mining, document upload, project management, and annotation task workflows\", \"covered\": 1, \"evidence\": [\"component \\\"Single Page Web Application\\\" as compwebclient\", \"compwebclient --> compapigateway : HTTPS/WSS\", \"compapigateway --> compauthservice : gRPC/HTTP REST\", \"compapigateway --> compminingservice : gRPC/HTTP REST\", \"compapigateway --> compdocumentservice : gRPC/HTTP REST\", \"compapigateway --> compprojecttaskservice : gRPC/HTTP REST\", \"compapigateway --> compannotationservice : gRPC/HTTP REST\"], \"reason\": \"The web application reaches the services for the requested workflows through the gateway. Individual pages are not depicted.\"}, {\"req_id\": \"TextAnnotationSystem-R007-A\", \"main_responsibility\": \"Persist structured application records and unstructured document contents with references between them\", \"covered\": 1, \"evidence\": [\"compauthservice --> comprelationaldb : SQL Connection\", \"compprojecttaskservice --> comprelationaldb : SQL Connection\", \"compannotationservice --> comprelationaldb : SQL Connection\", \"compdocumentservice --> comprelationaldb : SQL Connection\", \"compdocumentservice --> compobjectstorage : S3 API\"], \"reason\": \"Domain services connect to relational storage for structured records, and document management spans relational and object storage, supporting the linkage of metadata to files.\"}, {\"req_id\": \"TextAnnotationSystem-R007-B\", \"main_responsibility\": \"Improve responsiveness through asynchronous client-server communication and backend caching\", \"covered\": 1, \"evidence\": [\"compwebclient --> compapigateway : HTTPS/WSS\", \"component \\\"Distributed Cache Layer\\\" as compcache\", \"compauthservice --> compcache : TCP/RESP\", \"compprojecttaskservice --> compcache : TCP/RESP\"], \"reason\": \"The explicit WebSocket connection supports asynchronous client-server messaging, and backend services connect to a dedicated distributed cache.\"}, {\"req_id\": \"TextAnnotationSystem-R007-C\", \"main_responsibility\": \"Support service extension and deployment scaling while preserving runtime consistency and deployment portability\", \"covered\": 0, \"evidence\": [\"component \\\"API Gateway and Reverse Proxy\\\" as compapigateway\", \"compapigateway --> compminingservice : gRPC/HTTP REST\", \"compapigateway --> compprojecttaskservice : gRPC/HTTP REST\"], \"reason\": \"The gateway and separate services support extension, but the view specifies no deployment scaling arrangement or mechanism for consistent, portable runtimes.\"}, {\"req_id\": \"TextAnnotationSystem-R010\", \"main_responsibility\": \"Support few-shot information extraction when annotated examples are scarce\", \"covered\": 1, \"evidence\": [\"component \\\"Information Mining and Few-Shot Service\\\" as compminingservice\"], \"reason\": \"The service name explicitly assigns few-shot capability to the information mining workflow.\"}]",
      "l2_requirement_coverage_raw_response": "{\n  \"requirement_assessments\": [\n    {\n      \"req_id\": \"TextAnnotationSystem-R001-A\",\n      \"main_responsibility\": \"User account registration, authentication, session access, and profile viewing\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"Authentication and Role Management Service\\\" as compauthservice\",\n        \"compapigateway --> compauthservice : gRPC/HTTP REST\",\n        \"compauthservice --> comprelationaldb : SQL Connection\"\n      ],\n      \"reason\": \"The gateway-accessible authentication service and its relational storage connection represent the account and session responsibility.\"\n    },\n    {\n      \"req_id\": \"TextAnnotationSystem-R001-B\",\n      \"main_responsibility\": \"Support for distinct user roles and authorized role and task switching that preserves workflow context\",\n      \"covered\": 0,\n      \"evidence\": [\n        \"component \\\"Authentication and Role Management Service\\\" as compauthservice\",\n        \"component \\\"Project and Task Management Service\\\" as compprojecttaskservice\"\n      ],\n      \"reason\": \"The view assigns role and task management to services but shows no responsibility or interaction for switching contexts while preserving workflow state.\"\n    },\n    {\n      \"req_id\": \"TextAnnotationSystem-R002-A\",\n      \"main_responsibility\": \"Administrator configuration and maintenance of paragraph and entity annotation and extraction presets, rules, and templates\",\n      \"covered\": 0,\n      \"evidence\": [\n        \"component \\\"Annotation Core Service\\\" as compannotationservice\",\n        \"component \\\"Information Mining and Few-Shot Service\\\" as compminingservice\"\n      ],\n      \"reason\": \"The annotation and mining services do not identify a responsibility for defining or maintaining configurable presets, rules, or templates.\"\n    },\n    {\n      \"req_id\": \"TextAnnotationSystem-R002-B\",\n      \"main_responsibility\": \"Annotation project administration and management of project annotator assignments\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"Project and Task Management Service\\\" as compprojecttaskservice\",\n        \"compprojecttaskservice --> comprelationaldb : SQL Connection\"\n      ],\n      \"reason\": \"The named service explicitly owns project management and has a persistence connection. Annotator membership operations are not individually depicted.\"\n    },\n    {\n      \"req_id\": \"TextAnnotationSystem-R003-A\",\n      \"main_responsibility\": \"Project document management, including metadata, file references, and file access\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"Document Management Service\\\" as compdocumentservice\",\n        \"compdocumentservice --> compobjectstorage : S3 API\",\n        \"compdocumentservice --> comprelationaldb : SQL Connection\"\n      ],\n      \"reason\": \"The document service represents document management, with separate connections supporting metadata persistence and stored file access.\"\n    },\n    {\n      \"req_id\": \"TextAnnotationSystem-R003-B\",\n      \"main_responsibility\": \"Annotation tag management and lookup of tags associated with tasks or documents\",\n      \"covered\": 0,\n      \"evidence\": [],\n      \"reason\": \"No component, interface, or relation identifies tag management or tag lookup by task or document.\"\n    },\n    {\n      \"req_id\": \"TextAnnotationSystem-R003-C\",\n      \"main_responsibility\": \"Annotation task management, including assignment, lookup, completion, and task statistics\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"Project and Task Management Service\\\" as compprojecttaskservice\",\n        \"compapigateway --> compprojecttaskservice : gRPC/HTTP REST\",\n        \"compprojecttaskservice --> comprelationaldb : SQL Connection\"\n      ],\n      \"reason\": \"The named service explicitly owns task management and exposes it through the gateway with relational persistence support.\"\n    },\n    {\n      \"req_id\": \"TextAnnotationSystem-R004\",\n      \"main_responsibility\": \"Manage and persist annotation marks and supply annotation results to downstream mining\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"Annotation Core Service\\\" as compannotationservice\",\n        \"compannotationservice --> comprelationaldb : SQL Connection\",\n        \"compannotationservice --> compminingservice : gRPC/HTTP REST\"\n      ],\n      \"reason\": \"The annotation service represents the core annotation responsibility and connects to both persistent storage and the downstream mining service.\"\n    },\n    {\n      \"req_id\": \"TextAnnotationSystem-R005-A\",\n      \"main_responsibility\": \"Accept documents and process format conversions asynchronously, retaining converted representations\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"Document Management Service\\\" as compdocumentservice\",\n        \"component \\\"Document Conversion Worker\\\" as compasyncconversionworker\",\n        \"compdocumentservice --> compmessagebroker : AMQP/Kafka Protocol\",\n        \"compmessagebroker --> compasyncconversionworker : AMQP/Kafka Protocol\",\n        \"compasyncconversionworker --> compobjectstorage : S3 API\"\n      ],\n      \"reason\": \"Document management sends conversion work through a broker to a dedicated worker connected to object storage.\"\n    },\n    {\n      \"req_id\": \"TextAnnotationSystem-R005-B\",\n      \"main_responsibility\": \"Run researcher-selected model workflows to extract paragraphs, entities, and other key information from documents\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"Information Mining and Few-Shot Service\\\" as compminingservice\",\n        \"compapigateway --> compminingservice : gRPC/HTTP REST\"\n      ],\n      \"reason\": \"The gateway-accessible mining service represents the core model-based extraction workflow. Model selection and provider interfaces are not shown.\"\n    },\n    {\n      \"req_id\": \"TextAnnotationSystem-R006\",\n      \"main_responsibility\": \"Provide web interfaces for account, mining, document upload, project management, and annotation task workflows\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"Single Page Web Application\\\" as compwebclient\",\n        \"compwebclient --> compapigateway : HTTPS/WSS\",\n        \"compapigateway --> compauthservice : gRPC/HTTP REST\",\n        \"compapigateway --> compminingservice : gRPC/HTTP REST\",\n        \"compapigateway --> compdocumentservice : gRPC/HTTP REST\",\n        \"compapigateway --> compprojecttaskservice : gRPC/HTTP REST\",\n        \"compapigateway --> compannotationservice : gRPC/HTTP REST\"\n      ],\n      \"reason\": \"The web application reaches the services for the requested workflows through the gateway. Individual pages are not depicted.\"\n    },\n    {\n      \"req_id\": \"TextAnnotationSystem-R007-A\",\n      \"main_responsibility\": \"Persist structured application records and unstructured document contents with references between them\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"compauthservice --> comprelationaldb : SQL Connection\",\n        \"compprojecttaskservice --> comprelationaldb : SQL Connection\",\n        \"compannotationservice --> comprelationaldb : SQL Connection\",\n        \"compdocumentservice --> comprelationaldb : SQL Connection\",\n        \"compdocumentservice --> compobjectstorage : S3 API\"\n      ],\n      \"reason\": \"Domain services connect to relational storage for structured records, and document management spans relational and object storage, supporting the linkage of metadata to files.\"\n    },\n    {\n      \"req_id\": \"TextAnnotationSystem-R007-B\",\n      \"main_responsibility\": \"Improve responsiveness through asynchronous client-server communication and backend caching\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"compwebclient --> compapigateway : HTTPS/WSS\",\n        \"component \\\"Distributed Cache Layer\\\" as compcache\",\n        \"compauthservice --> compcache : TCP/RESP\",\n        \"compprojecttaskservice --> compcache : TCP/RESP\"\n      ],\n      \"reason\": \"The explicit WebSocket connection supports asynchronous client-server messaging, and backend services connect to a dedicated distributed cache.\"\n    },\n    {\n      \"req_id\": \"TextAnnotationSystem-R007-C\",\n      \"main_responsibility\": \"Support service extension and deployment scaling while preserving runtime consistency and deployment portability\",\n      \"covered\": 0,\n      \"evidence\": [\n        \"component \\\"API Gateway and Reverse Proxy\\\" as compapigateway\",\n        \"compapigateway --> compminingservice : gRPC/HTTP REST\",\n        \"compapigateway --> compprojecttaskservice : gRPC/HTTP REST\"\n      ],\n      \"reason\": \"The gateway and separate services support extension, but the view specifies no deployment scaling arrangement or mechanism for consistent, portable runtimes.\"\n    },\n    {\n      \"req_id\": \"TextAnnotationSystem-R010\",\n      \"main_responsibility\": \"Support few-shot information extraction when annotated examples are scarce\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"Information Mining and Few-Shot Service\\\" as compminingservice\"\n      ],\n      \"reason\": \"The service name explicitly assigns few-shot capability to the information mining workflow.\"\n    }\n  ]\n}",
      "l2_input_signature": "7a0e87ae9a7f4070ef5945346f5bf14228e7ad767b1106a88b2fb1b6449a016f",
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
    "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/salidas_evaluacion/JAVA/TextAnnotationSystem/3_modelo_validado.json": "3e496e406e2e80c8a83cefb18929494ceb68318b8f7650fc364f78c408d33c2b",
    "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/salidas_evaluacion/JAVA/TextAnnotationSystem/4_codigo_final.puml": "110e198604a2553884e173afd8ff3aaae6c00e5ac7cfb70c8e7fe439aa80551d",
    "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/R2ABench/Dataset/E-R2A/JAVA/TextAnnotationSystem/checked_srs.md": "fca0ee66a1648ea556a9452aecb399ab81c5b0ee821cabbb6c9f9fc896592437"
  }
}
```


## Tabla comparativa

| # | Lenguaje | Proyecto | Estado operativo | \|R\| entrada | \|R_A\| | \|C\| | \|K\| | Cobertura(R_A) | Revisión estructural | Render SVG | Nodos GT | Relaciones GT | \|C\|/Nodos GT | \|K\|/Rel. GT |
|---:|---|---|---|---:|---:|---:|---:|---:|:---:|:---:|---:|---:|---:|---:|
| 1 | JAVA | TextAnnotationSystem | F3 aceptado | 15 | 15 | 12 | 18 | 100.0 % | Conforme | — | 21 | 10 | 0.57 | 1.80 |
| | | **Promedio** | | 15 | 15 | 12 | 18 | 100.0 % | | | 21 | 10 | 0.57 | 1.80 |

## Evaluación R2ABench

L1 jerárquico usa proporciones de 0 a 1. Las cinco dimensiones de L2 usan escala de 1 a 5. ReqCov se informa en porcentaje.

| Proyecto | L1 | Precisión | Recall | F1 | L2 | Completitud | Fidelidad al SRS | Racionalidad | Trazabilidad | Legibilidad | ReqCov % |
|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|
| JAVA/TextAnnotationSystem | passed | 0.833 | 0.400 | 0.541 | passed | 2 | 2 | 3 | 1 | 3 | 73.3 |

## Estadísticas descriptivas

| Métrica | n | Media | Mediana | Mín. | Máx. |
|---|---:|---:|---:|---:|---:|
| \|R_A\| (requisitos del modelo) | 1 | 15.0 | 15.0 | 15.0 | 15.0 |
| \|C\| (componentes generados) | 1 | 12.0 | 12.0 | 12.0 | 12.0 |
| \|K\| (conectores generados) | 1 | 18.0 | 18.0 | 18.0 | 18.0 |
| Cobertura(R_A) % | 1 | 100.0 | 100.0 | 100.0 | 100.0 |
| Nodos GT | 1 | 21.0 | 21.0 | 21.0 | 21.0 |
| Relaciones GT | 1 | 10.0 | 10.0 | 10.0 | 10.0 |
| \|C\| / Nodos GT | 1 | 0.57 | 0.57 | 0.57 | 0.57 |
| \|K\| / Relaciones GT | 1 | 1.80 | 1.80 | 1.80 | 1.80 |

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
