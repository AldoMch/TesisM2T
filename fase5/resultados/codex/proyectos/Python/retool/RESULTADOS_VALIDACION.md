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
| Python/retool | passed | passed | passed | passed | not_run | not_run | passed | passed | passed |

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

#### Python/retool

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
      "comp-algorithm-service": "compalgorithmservice",
      "comp-api-gateway": "compapigateway",
      "comp-frontend-app": "compfrontendapp",
      "comp-mongodb-cluster": "compmongodbcluster",
      "comp-project-service": "compprojectservice",
      "comp-requirement-service": "comprequirementservice",
      "comp-user-service": "compuserservice"
    },
    "status": "passed"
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
      "l1_reference_node_count": 19,
      "l1_predicted_node_count": 7,
      "l1_reference_edge_count": 5,
      "l1_predicted_edge_count": 10,
      "l1_node_coverage": 0.894737,
      "l1_gen_precision": 1.0,
      "l1_edge_precision": 0.7,
      "l1_edge_recall": 0.4,
      "l1_edge_f1": 0.509091,
      "l1_boundary_accuracy": 1.0,
      "l1_matched_group_count": 7,
      "l1_structural_similarity": 62.5,
      "l1_structural_discrepancy": 18,
      "l1_structural_denominator": 48,
      "l1_unmatched_reference_node_count": 12,
      "l1_unmatched_predicted_node_count": 0,
      "l1_matched_node_count": 7,
      "l1_layer_disagreement_count": 0,
      "l1_unmatched_reference_edge_count": 3,
      "l1_unmatched_predicted_edge_count": 3,
      "l1_comparable_reference_edge_count": 5,
      "l1_comparable_predicted_edge_count": 10,
      "l1_covered_reference_edge_count": 2,
      "l1_supported_predicted_edge_count": 7,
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
      "l1_reference_graph_node_count": 19,
      "l1_reference_unanchored_edge_count": 3,
      "l1_reference_included_container_edge_count": 0,
      "l1_predicted_graph_node_count": 7,
      "l1_predicted_unanchored_edge_count": 0,
      "l1_predicted_included_container_edge_count": 0,
      "l1_god_ratio": 0.0
    },
    "edge_audit": {
      "precision": 0.7,
      "recall": 0.4,
      "f1": 0.509090909090909,
      "reference_edges": [
        [
          "Backend (Flask Microservices)::Microservices",
          "Backend (Flask Microservices)::Internal HTTP"
        ],
        [
          "Frontend (Vue.js 2.0)::Browser / Client",
          "Network & Gateway Layer::HTTP Protocol"
        ],
        [
          "Global::Backend (Flask Microservices)",
          "Global::Storage Layer (MongoDB)"
        ],
        [
          "Network & Gateway Layer::API Gateway",
          "Backend (Flask Microservices)::Microservices"
        ],
        [
          "Network & Gateway Layer::HTTP Protocol",
          "Network & Gateway Layer::API Gateway"
        ]
      ],
      "predicted_edges": [
        [
          "Global::API Gateway & Security Boundary",
          "Global::Project Management Microservice"
        ],
        [
          "Global::API Gateway & Security Boundary",
          "Global::Requirement Lifecycle Microservice"
        ],
        [
          "Global::API Gateway & Security Boundary",
          "Global::User Management Microservice"
        ],
        [
          "Global::Algorithm & Analysis Service",
          "Global::MongoDB Database"
        ],
        [
          "Global::Frontend Web Application",
          "Global::API Gateway & Security Boundary"
        ],
        [
          "Global::Project Management Microservice",
          "Global::MongoDB Database"
        ],
        [
          "Global::Project Management Microservice",
          "Global::Requirement Lifecycle Microservice"
        ],
        [
          "Global::Requirement Lifecycle Microservice",
          "Global::Algorithm & Analysis Service"
        ],
        [
          "Global::Requirement Lifecycle Microservice",
          "Global::MongoDB Database"
        ],
        [
          "Global::User Management Microservice",
          "Global::MongoDB Database"
        ]
      ],
      "covered_reference_edges": [
        [
          "Global::Backend (Flask Microservices)",
          "Global::Storage Layer (MongoDB)"
        ],
        [
          "Network & Gateway Layer::API Gateway",
          "Backend (Flask Microservices)::Microservices"
        ]
      ],
      "supported_predicted_edges": [
        [
          "Global::API Gateway & Security Boundary",
          "Global::Project Management Microservice"
        ],
        [
          "Global::API Gateway & Security Boundary",
          "Global::Requirement Lifecycle Microservice"
        ],
        [
          "Global::API Gateway & Security Boundary",
          "Global::User Management Microservice"
        ],
        [
          "Global::Algorithm & Analysis Service",
          "Global::MongoDB Database"
        ],
        [
          "Global::Project Management Microservice",
          "Global::MongoDB Database"
        ],
        [
          "Global::Requirement Lifecycle Microservice",
          "Global::MongoDB Database"
        ],
        [
          "Global::User Management Microservice",
          "Global::MongoDB Database"
        ]
      ],
      "unmatched_reference_edges": [
        [
          "Backend (Flask Microservices)::Microservices",
          "Backend (Flask Microservices)::Internal HTTP"
        ],
        [
          "Frontend (Vue.js 2.0)::Browser / Client",
          "Network & Gateway Layer::HTTP Protocol"
        ],
        [
          "Network & Gateway Layer::HTTP Protocol",
          "Network & Gateway Layer::API Gateway"
        ]
      ],
      "unmatched_predicted_edges": [
        [
          "Global::Frontend Web Application",
          "Global::API Gateway & Security Boundary"
        ],
        [
          "Global::Project Management Microservice",
          "Global::Requirement Lifecycle Microservice"
        ],
        [
          "Global::Requirement Lifecycle Microservice",
          "Global::Algorithm & Analysis Service"
        ]
      ],
      "internal_reference_edges": [],
      "internal_predicted_edges": [],
      "reference_witnesses": [
        {
          "edge_index": 2,
          "counterpart_index": 3,
          "source_group": 1,
          "target_group": 3
        },
        {
          "edge_index": 3,
          "counterpart_index": 0,
          "source_group": 0,
          "target_group": 4
        }
      ],
      "predicted_witnesses": [
        {
          "edge_index": 0,
          "counterpart_index": 3,
          "source_group": 0,
          "target_group": 4
        },
        {
          "edge_index": 1,
          "counterpart_index": 3,
          "source_group": 0,
          "target_group": 5
        },
        {
          "edge_index": 2,
          "counterpart_index": 3,
          "source_group": 0,
          "target_group": 6
        },
        {
          "edge_index": 3,
          "counterpart_index": 2,
          "source_group": 1,
          "target_group": 3
        },
        {
          "edge_index": 5,
          "counterpart_index": 2,
          "source_group": 4,
          "target_group": 3
        },
        {
          "edge_index": 8,
          "counterpart_index": 2,
          "source_group": 5,
          "target_group": 3
        },
        {
          "edge_index": 9,
          "counterpart_index": 2,
          "source_group": 6,
          "target_group": 3
        }
      ],
      "reference_endpoint_anchors": {
        "Backend (Flask Microservices)::Internal HTTP": [],
        "Backend (Flask Microservices)::Microservices": [
          1,
          4,
          5,
          6
        ],
        "Backend (Flask Microservices)::Microservices::Algorithm Service": [
          1
        ],
        "Backend (Flask Microservices)::Microservices::Project Management Service": [
          4
        ],
        "Backend (Flask Microservices)::Microservices::Requirement Management Service": [
          5
        ],
        "Backend (Flask Microservices)::Microservices::User Management Service": [
          6
        ],
        "Frontend (Vue.js 2.0)::Browser / Client": [],
        "Global::Backend (Flask Microservices)": [
          1,
          4,
          5,
          6
        ],
        "Global::Frontend (Vue.js 2.0)": [
          2
        ],
        "Global::Network & Gateway Layer": [
          0
        ],
        "Global::Storage Layer (MongoDB)": [
          3
        ],
        "Network & Gateway Layer::API Gateway": [
          0
        ],
        "Network & Gateway Layer::API Gateway::Identity Verification": [],
        "Network & Gateway Layer::API Gateway::Request Forwarding": [],
        "Network & Gateway Layer::API Gateway::Return Response": [],
        "Network & Gateway Layer::HTTP Protocol": [],
        "Storage Layer (MongoDB)::Project Collection": [],
        "Storage Layer (MongoDB)::Requirement Collection": [],
        "Storage Layer (MongoDB)::User Collection": []
      },
      "predicted_endpoint_anchors": {
        "Global::API Gateway & Security Boundary": [
          0
        ],
        "Global::Algorithm & Analysis Service": [
          1
        ],
        "Global::Frontend Web Application": [
          2
        ],
        "Global::MongoDB Database": [
          3
        ],
        "Global::Project Management Microservice": [
          4
        ],
        "Global::Requirement Lifecycle Microservice": [
          5
        ],
        "Global::User Management Microservice": [
          6
        ]
      },
      "reference_unanchored_edges": [
        [
          "Backend (Flask Microservices)::Microservices",
          "Backend (Flask Microservices)::Internal HTTP"
        ],
        [
          "Frontend (Vue.js 2.0)::Browser / Client",
          "Network & Gateway Layer::HTTP Protocol"
        ],
        [
          "Network & Gateway Layer::HTTP Protocol",
          "Network & Gateway Layer::API Gateway"
        ]
      ],
      "predicted_unanchored_edges": []
    },
    "alignment_source": "judge",
    "alignment_file": "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/fase5/resultados/codex/proyectos/Python/retool/evidencias_benchmark/l1-53a354ea83a4e9d0069df483ddeace970883fb272ff9a093b2af97301b5bda85.json",
    "alignment_provenance": {
      "fingerprint": "8edcf96c667dd22625f096a855251ffc0630e1e9ccea4023f6c6ac462418e61c",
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
    "alignment_data_sha256": "6de0d85383aca6e6949ad9de0b4f3dbe4f85d5e19664ed40f754906c994a3288"
  },
  "l2": {
    "status": "passed",
    "model": "gpt-6.2-sol",
    "source": "judge",
    "evidence_file": "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/fase5/resultados/codex/proyectos/Python/retool/evidencias_benchmark/l2-9a267c8d09b8290b808457de122f9c6438c4d19c0b57c427f43b21062c923a16.json",
    "metrics": {
      "l2_status": "completed",
      "l2_completeness_score": 2,
      "l2_completeness_reasoning": "The diagram omits Vue.js (C-003), the required local-versus-server deployment split (C-006 and C-007), and peak-load blocking and waiting (C-005). It shows no architecture for automatic recovery (NFR-005), periodic three-copy offsite backups (NFR-009), persistent logs (NFR-019 and DR-015), or saving uploads to disk in under one second (NFR-006). The generic service labels also leave immutable baselines (FR-016 and DR-006), Word import and itemization (FR-027 and FR-028), and forward tracing (FR-033 and FR-041) implicit. The diagram does show the front-end/back-end split, the named service roles, and MongoDB.",
      "l2_faithfulness_score": 2,
      "l2_faithfulness_reasoning": "All ten relations assert protocol choices the SRS leaves unspecified, including gRPC/HTTP, gRPC/REST, HTTPS/WSS, and MongoDB Wire Protocol. The SRS requires security measures but does not designate the gateway as the security boundary. It also does not establish the direct Project Management-to-Requirement Lifecycle dependency or direct Algorithm Service access to MongoDB. The seven core component roles are supported by the Product Perspective. Counting each component or relation once, 11 of 17 contain at least one unsupported claim.",
      "l2_architectural_rationality_score": 2,
      "l2_architectural_rationality_reasoning": "The flat component view obscures the machine boundary that addresses the algorithm service's performance needs (AD-003, C-006, and C-007). Calling the gateway the security boundary leaves unclear which service enforces project-specific permissions (AD-005 and DR-005) and validates requirement input before database operations (NFR-013). The Project Management-to-Requirement Lifecycle arrow does not explain how baseline snapshots become immutable (FR-016 and DR-006). Separating algorithm processing from requirements management is consistent with the SRS, but the diagram gives too little deployment or behavioral detail to assess the main quality scenarios.",
      "l2_traceability_score": 1,
      "l2_traceability_reasoning": "No component, boundary, or relation cites a requirement ID or source section. A reviewer can infer links from the front-end component to C-002 and from MongoDB to C-014. The gateway security boundary cannot be traced to an allocation in NFR-010 through NFR-016, and the protocol labels cannot be traced to the Communication Interfaces section, which leaves those choices unspecified.",
      "l2_readability_score": 3,
      "l2_readability_reasoning": "The seven named components and directed arrows make the basic topology easy to scan. The flat layout hides the local and remote deployment groups required by C-006 and C-007. Slash-separated labels such as gRPC/REST and HTTPS/WSS leave it unclear whether both entries apply or represent alternatives. Labeling the gateway a security boundary without drawing its extent makes the scope of that claim hard to audit.",
      "l2_asr_coverage": 0.081,
      "l2_unsupported_inference_rate": 0.647,
      "l2_raw_json": "{\"scores\": {\"completeness\": {\"score\": 2, \"reasoning\": \"The diagram omits Vue.js (C-003), the required local-versus-server deployment split (C-006 and C-007), and peak-load blocking and waiting (C-005). It shows no architecture for automatic recovery (NFR-005), periodic three-copy offsite backups (NFR-009), persistent logs (NFR-019 and DR-015), or saving uploads to disk in under one second (NFR-006). The generic service labels also leave immutable baselines (FR-016 and DR-006), Word import and itemization (FR-027 and FR-028), and forward tracing (FR-033 and FR-041) implicit. The diagram does show the front-end/back-end split, the named service roles, and MongoDB.\"}, \"faithfulness\": {\"score\": 2, \"reasoning\": \"All ten relations assert protocol choices the SRS leaves unspecified, including gRPC/HTTP, gRPC/REST, HTTPS/WSS, and MongoDB Wire Protocol. The SRS requires security measures but does not designate the gateway as the security boundary. It also does not establish the direct Project Management-to-Requirement Lifecycle dependency or direct Algorithm Service access to MongoDB. The seven core component roles are supported by the Product Perspective. Counting each component or relation once, 11 of 17 contain at least one unsupported claim.\"}, \"architectural_rationality\": {\"score\": 2, \"reasoning\": \"The flat component view obscures the machine boundary that addresses the algorithm service's performance needs (AD-003, C-006, and C-007). Calling the gateway the security boundary leaves unclear which service enforces project-specific permissions (AD-005 and DR-005) and validates requirement input before database operations (NFR-013). The Project Management-to-Requirement Lifecycle arrow does not explain how baseline snapshots become immutable (FR-016 and DR-006). Separating algorithm processing from requirements management is consistent with the SRS, but the diagram gives too little deployment or behavioral detail to assess the main quality scenarios.\"}, \"traceability\": {\"score\": 1, \"reasoning\": \"No component, boundary, or relation cites a requirement ID or source section. A reviewer can infer links from the front-end component to C-002 and from MongoDB to C-014. The gateway security boundary cannot be traced to an allocation in NFR-010 through NFR-016, and the protocol labels cannot be traced to the Communication Interfaces section, which leaves those choices unspecified.\"}, \"readability\": {\"score\": 3, \"reasoning\": \"The seven named components and directed arrows make the basic topology easy to scan. The flat layout hides the local and remote deployment groups required by C-006 and C-007. Slash-separated labels such as gRPC/REST and HTTPS/WSS leave it unclear whether both entries apply or represent alternatives. Labeling the gateway a security boundary without drawing its extent makes the scope of that claim hard to audit.\"}}, \"metrics\": {\"asr_coverage\": 0.081, \"unsupported_inference_rate\": 0.647}}",
      "l2_raw_response": "{\n  \"scores\": {\n    \"completeness\": {\n      \"score\": 2,\n      \"reasoning\": \"The diagram omits Vue.js (C-003), the required local-versus-server deployment split (C-006 and C-007), and peak-load blocking and waiting (C-005). It shows no architecture for automatic recovery (NFR-005), periodic three-copy offsite backups (NFR-009), persistent logs (NFR-019 and DR-015), or saving uploads to disk in under one second (NFR-006). The generic service labels also leave immutable baselines (FR-016 and DR-006), Word import and itemization (FR-027 and FR-028), and forward tracing (FR-033 and FR-041) implicit. The diagram does show the front-end/back-end split, the named service roles, and MongoDB.\"\n    },\n    \"faithfulness\": {\n      \"score\": 2,\n      \"reasoning\": \"All ten relations assert protocol choices the SRS leaves unspecified, including gRPC/HTTP, gRPC/REST, HTTPS/WSS, and MongoDB Wire Protocol. The SRS requires security measures but does not designate the gateway as the security boundary. It also does not establish the direct Project Management-to-Requirement Lifecycle dependency or direct Algorithm Service access to MongoDB. The seven core component roles are supported by the Product Perspective. Counting each component or relation once, 11 of 17 contain at least one unsupported claim.\"\n    },\n    \"architectural_rationality\": {\n      \"score\": 2,\n      \"reasoning\": \"The flat component view obscures the machine boundary that addresses the algorithm service's performance needs (AD-003, C-006, and C-007). Calling the gateway the security boundary leaves unclear which service enforces project-specific permissions (AD-005 and DR-005) and validates requirement input before database operations (NFR-013). The Project Management-to-Requirement Lifecycle arrow does not explain how baseline snapshots become immutable (FR-016 and DR-006). Separating algorithm processing from requirements management is consistent with the SRS, but the diagram gives too little deployment or behavioral detail to assess the main quality scenarios.\"\n    },\n    \"traceability\": {\n      \"score\": 1,\n      \"reasoning\": \"No component, boundary, or relation cites a requirement ID or source section. A reviewer can infer links from the front-end component to C-002 and from MongoDB to C-014. The gateway security boundary cannot be traced to an allocation in NFR-010 through NFR-016, and the protocol labels cannot be traced to the Communication Interfaces section, which leaves those choices unspecified.\"\n    },\n    \"readability\": {\n      \"score\": 3,\n      \"reasoning\": \"The seven named components and directed arrows make the basic topology easy to scan. The flat layout hides the local and remote deployment groups required by C-006 and C-007. Slash-separated labels such as gRPC/REST and HTTPS/WSS leave it unclear whether both entries apply or represent alternatives. Labeling the gateway a security boundary without drawing its extent makes the scope of that claim hard to audit.\"\n    }\n  },\n  \"metrics\": {\n    \"asr_coverage\": 0.081,\n    \"unsupported_inference_rate\": 0.647\n  }\n}",
      "l2_normalized_json": "{\"scores\": {\"completeness\": {\"score\": 2, \"reasoning\": \"The diagram omits Vue.js (C-003), the required local-versus-server deployment split (C-006 and C-007), and peak-load blocking and waiting (C-005). It shows no architecture for automatic recovery (NFR-005), periodic three-copy offsite backups (NFR-009), persistent logs (NFR-019 and DR-015), or saving uploads to disk in under one second (NFR-006). The generic service labels also leave immutable baselines (FR-016 and DR-006), Word import and itemization (FR-027 and FR-028), and forward tracing (FR-033 and FR-041) implicit. The diagram does show the front-end/back-end split, the named service roles, and MongoDB.\"}, \"faithfulness\": {\"score\": 2, \"reasoning\": \"All ten relations assert protocol choices the SRS leaves unspecified, including gRPC/HTTP, gRPC/REST, HTTPS/WSS, and MongoDB Wire Protocol. The SRS requires security measures but does not designate the gateway as the security boundary. It also does not establish the direct Project Management-to-Requirement Lifecycle dependency or direct Algorithm Service access to MongoDB. The seven core component roles are supported by the Product Perspective. Counting each component or relation once, 11 of 17 contain at least one unsupported claim.\"}, \"architectural_rationality\": {\"score\": 2, \"reasoning\": \"The flat component view obscures the machine boundary that addresses the algorithm service's performance needs (AD-003, C-006, and C-007). Calling the gateway the security boundary leaves unclear which service enforces project-specific permissions (AD-005 and DR-005) and validates requirement input before database operations (NFR-013). The Project Management-to-Requirement Lifecycle arrow does not explain how baseline snapshots become immutable (FR-016 and DR-006). Separating algorithm processing from requirements management is consistent with the SRS, but the diagram gives too little deployment or behavioral detail to assess the main quality scenarios.\"}, \"traceability\": {\"score\": 1, \"reasoning\": \"No component, boundary, or relation cites a requirement ID or source section. A reviewer can infer links from the front-end component to C-002 and from MongoDB to C-014. The gateway security boundary cannot be traced to an allocation in NFR-010 through NFR-016, and the protocol labels cannot be traced to the Communication Interfaces section, which leaves those choices unspecified.\"}, \"readability\": {\"score\": 3, \"reasoning\": \"The seven named components and directed arrows make the basic topology easy to scan. The flat layout hides the local and remote deployment groups required by C-006 and C-007. Slash-separated labels such as gRPC/REST and HTTPS/WSS leave it unclear whether both entries apply or represent alternatives. Labeling the gateway a security boundary without drawing its extent makes the scope of that claim hard to audit.\"}}, \"metrics\": {\"asr_coverage\": 0.081, \"unsupported_inference_rate\": 0.647}}",
      "l2_format_repaired": false,
      "l2_error": null,
      "l2_requirement_coverage": 0.7,
      "l2_requirement_coverage_percent": 70.0,
      "l2_requirement_coverage_status": "completed",
      "l2_requirement_coverage_error": null,
      "l2_requirement_coverage_version": "reqcov-main-responsibility-v1",
      "l2_requirement_count": 10,
      "l2_covered_requirement_count": 7,
      "l2_requirement_assessments_json": "[{\"req_id\": \"retool-R001\", \"main_responsibility\": \"Manage the end-user account lifecycle and persist account data.\", \"covered\": 1, \"evidence\": [\"component \\\"User Management Microservice\\\" as compuserservice\", \"compapigateway --> compuserservice : gRPC/HTTP\", \"compuserservice --> compmongodbcluster : MongoDB Wire Protocol\"], \"reason\": \"The user management service owns account management, is reachable through the gateway, and has a direct persistence connection.\"}, {\"req_id\": \"retool-R002\", \"main_responsibility\": \"Administer system users, credentials, roles, and permissions.\", \"covered\": 1, \"evidence\": [\"component \\\"User Management Microservice\\\" as compuserservice\", \"compuserservice --> compmongodbcluster : MongoDB Wire Protocol\"], \"reason\": \"The user management service provides a clear architectural home for administrative user management and has a persistence connection for user records.\"}, {\"req_id\": \"retool-R003\", \"main_responsibility\": \"Manage projects, project membership, and project-specific roles and permissions.\", \"covered\": 1, \"evidence\": [\"component \\\"Project Management Microservice\\\" as compprojectservice\", \"compprojectservice --> compmongodbcluster : MongoDB Wire Protocol\"], \"reason\": \"The project management service represents ownership of project records, including membership and project roles within the stated project management scope.\"}, {\"req_id\": \"retool-R004\", \"main_responsibility\": \"Create and view versioned project baselines that archive and freeze requirement items.\", \"covered\": 0, \"evidence\": [], \"reason\": \"The view shows a project-to-requirements connection but provides no identifiable responsibility for snapshots, archival, or freezing baseline items.\"}, {\"req_id\": \"retool-R005\", \"main_responsibility\": \"Manage the lifecycle of requirement items organized in a tree.\", \"covered\": 1, \"evidence\": [\"component \\\"Requirement Lifecycle Microservice\\\" as comprequirementservice\", \"comprequirementservice --> compmongodbcluster : MongoDB Wire Protocol\"], \"reason\": \"The dedicated service explicitly owns the requirement item lifecycle and has a persistence connection. The view leaves the tree structure implicit.\"}, {\"req_id\": \"retool-R006\", \"main_responsibility\": \"Import Word documents and convert their contents into requirement items.\", \"covered\": 0, \"evidence\": [], \"reason\": \"The requirements-to-analysis connection does not identify a Word import, document upload, or itemization responsibility.\"}, {\"req_id\": \"retool-R007\", \"main_responsibility\": \"Analyze requirements for structure, commonality, conflicts, and associations, and persist or display the results.\", \"covered\": 1, \"evidence\": [\"component \\\"Algorithm & Analysis Service\\\" as compalgorithmservice\", \"comprequirementservice --> compalgorithmservice : gRPC/REST\", \"compalgorithmservice --> compmongodbcluster : MongoDB Wire Protocol\"], \"reason\": \"The requirements service calls a dedicated analysis service that can persist results through its direct MongoDB connection.\"}, {\"req_id\": \"retool-R008\", \"main_responsibility\": \"Store and display forward traces from requirements to code, test cases, and personnel.\", \"covered\": 0, \"evidence\": [], \"reason\": \"The view shows general requirement persistence but provides no identifiable forward-tracing responsibility or relationship to trace targets.\"}, {\"req_id\": \"retool-R009\", \"main_responsibility\": \"Separate the web front end from networked backend microservices, with gateway routing, a separately deployed algorithm service, and MongoDB persistence.\", \"covered\": 1, \"evidence\": [\"compfrontendapp --> compapigateway : HTTPS/WSS\", \"compapigateway --> compprojectservice : gRPC/HTTP\", \"compapigateway --> comprequirementservice : gRPC/HTTP\", \"compapigateway --> compuserservice : gRPC/HTTP\", \"comprequirementservice --> compalgorithmservice : gRPC/REST\", \"component \\\"MongoDB Database\\\" as compmongodbcluster\", \"comprequirementservice --> compmongodbcluster : MongoDB Wire Protocol\"], \"reason\": \"The view represents the frontend/backend split, gateway-mediated microservices, a separately addressable algorithm service, and MongoDB persistence. Physical deployment locations are unspecified.\"}, {\"req_id\": \"retool-R010\", \"main_responsibility\": \"Enforce security boundaries for web access, sensitive data and operations, and untrusted inputs.\", \"covered\": 1, \"evidence\": [\"component \\\"API Gateway & Security Boundary\\\" as compapigateway\", \"compfrontendapp --> compapigateway : HTTPS/WSS\", \"compapigateway --> compprojectservice : gRPC/HTTP\", \"compapigateway --> comprequirementservice : gRPC/HTTP\", \"compapigateway --> compuserservice : gRPC/HTTP\"], \"reason\": \"The gateway is explicitly assigned the security boundary role and mediates the depicted frontend access to backend services over HTTPS/WSS. Specific enforcement controls are unspecified.\"}]",
      "l2_requirement_coverage_raw_response": "{\n  \"requirement_assessments\": [\n    {\n      \"req_id\": \"retool-R001\",\n      \"main_responsibility\": \"Manage the end-user account lifecycle and persist account data.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"User Management Microservice\\\" as compuserservice\",\n        \"compapigateway --> compuserservice : gRPC/HTTP\",\n        \"compuserservice --> compmongodbcluster : MongoDB Wire Protocol\"\n      ],\n      \"reason\": \"The user management service owns account management, is reachable through the gateway, and has a direct persistence connection.\"\n    },\n    {\n      \"req_id\": \"retool-R002\",\n      \"main_responsibility\": \"Administer system users, credentials, roles, and permissions.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"User Management Microservice\\\" as compuserservice\",\n        \"compuserservice --> compmongodbcluster : MongoDB Wire Protocol\"\n      ],\n      \"reason\": \"The user management service provides a clear architectural home for administrative user management and has a persistence connection for user records.\"\n    },\n    {\n      \"req_id\": \"retool-R003\",\n      \"main_responsibility\": \"Manage projects, project membership, and project-specific roles and permissions.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"Project Management Microservice\\\" as compprojectservice\",\n        \"compprojectservice --> compmongodbcluster : MongoDB Wire Protocol\"\n      ],\n      \"reason\": \"The project management service represents ownership of project records, including membership and project roles within the stated project management scope.\"\n    },\n    {\n      \"req_id\": \"retool-R004\",\n      \"main_responsibility\": \"Create and view versioned project baselines that archive and freeze requirement items.\",\n      \"covered\": 0,\n      \"evidence\": [],\n      \"reason\": \"The view shows a project-to-requirements connection but provides no identifiable responsibility for snapshots, archival, or freezing baseline items.\"\n    },\n    {\n      \"req_id\": \"retool-R005\",\n      \"main_responsibility\": \"Manage the lifecycle of requirement items organized in a tree.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"Requirement Lifecycle Microservice\\\" as comprequirementservice\",\n        \"comprequirementservice --> compmongodbcluster : MongoDB Wire Protocol\"\n      ],\n      \"reason\": \"The dedicated service explicitly owns the requirement item lifecycle and has a persistence connection. The view leaves the tree structure implicit.\"\n    },\n    {\n      \"req_id\": \"retool-R006\",\n      \"main_responsibility\": \"Import Word documents and convert their contents into requirement items.\",\n      \"covered\": 0,\n      \"evidence\": [],\n      \"reason\": \"The requirements-to-analysis connection does not identify a Word import, document upload, or itemization responsibility.\"\n    },\n    {\n      \"req_id\": \"retool-R007\",\n      \"main_responsibility\": \"Analyze requirements for structure, commonality, conflicts, and associations, and persist or display the results.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"Algorithm & Analysis Service\\\" as compalgorithmservice\",\n        \"comprequirementservice --> compalgorithmservice : gRPC/REST\",\n        \"compalgorithmservice --> compmongodbcluster : MongoDB Wire Protocol\"\n      ],\n      \"reason\": \"The requirements service calls a dedicated analysis service that can persist results through its direct MongoDB connection.\"\n    },\n    {\n      \"req_id\": \"retool-R008\",\n      \"main_responsibility\": \"Store and display forward traces from requirements to code, test cases, and personnel.\",\n      \"covered\": 0,\n      \"evidence\": [],\n      \"reason\": \"The view shows general requirement persistence but provides no identifiable forward-tracing responsibility or relationship to trace targets.\"\n    },\n    {\n      \"req_id\": \"retool-R009\",\n      \"main_responsibility\": \"Separate the web front end from networked backend microservices, with gateway routing, a separately deployed algorithm service, and MongoDB persistence.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"compfrontendapp --> compapigateway : HTTPS/WSS\",\n        \"compapigateway --> compprojectservice : gRPC/HTTP\",\n        \"compapigateway --> comprequirementservice : gRPC/HTTP\",\n        \"compapigateway --> compuserservice : gRPC/HTTP\",\n        \"comprequirementservice --> compalgorithmservice : gRPC/REST\",\n        \"component \\\"MongoDB Database\\\" as compmongodbcluster\",\n        \"comprequirementservice --> compmongodbcluster : MongoDB Wire Protocol\"\n      ],\n      \"reason\": \"The view represents the frontend/backend split, gateway-mediated microservices, a separately addressable algorithm service, and MongoDB persistence. Physical deployment locations are unspecified.\"\n    },\n    {\n      \"req_id\": \"retool-R010\",\n      \"main_responsibility\": \"Enforce security boundaries for web access, sensitive data and operations, and untrusted inputs.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"API Gateway & Security Boundary\\\" as compapigateway\",\n        \"compfrontendapp --> compapigateway : HTTPS/WSS\",\n        \"compapigateway --> compprojectservice : gRPC/HTTP\",\n        \"compapigateway --> comprequirementservice : gRPC/HTTP\",\n        \"compapigateway --> compuserservice : gRPC/HTTP\"\n      ],\n      \"reason\": \"The gateway is explicitly assigned the security boundary role and mediates the depicted frontend access to backend services over HTTPS/WSS. Specific enforcement controls are unspecified.\"\n    }\n  ]\n}",
      "l2_input_signature": "a97741e0ad5ecbcc0225834f50fc4f5b56235085bc06a1666e436e2c9ea53eb7",
      "judge_metadata": {
        "transport": "codex-cli",
        "auth": "chatgpt",
        "model": "gpt-6.2-sol",
        "reasoning_effort": "medium"
      }
    }
  },
  "hashes": {
    "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/R2ABench/Dataset/E-R2A/Python/retool/req_final.jsonl": "d06a440e3776812c70c35e4a78ced50d2a17d9973d8fc4292db4b818599239a4",
    "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/R2ABench/Dataset/E-R2A/Python/retool/AD/ad.puml": "981e5c96d80b49f77c4ea66fcdd0a856db637d1145ca2e2b90dd533b1c390af9",
    "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/salidas_evaluacion/Python/retool/3_modelo_validado.json": "84746f9ce9a0ac8d0888c9a6d53560043c0b84ab3a180bb7bb2557b8dcc6c8e7",
    "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/salidas_evaluacion/Python/retool/4_codigo_final.puml": "f166bf54c8a5d344d7005378d32b1e40a64abb4750ff5960883ada628d8320fa",
    "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/R2ABench/Dataset/E-R2A/Python/retool/checked_srs.md": "ed06a5e517ac7f5b37a5bb3fa8ccdaeb362ebc1c21573c477ec3346fce77115f"
  }
}
```


## Tabla comparativa

| # | Lenguaje | Proyecto | Estado operativo | \|R\| entrada | \|R_A\| | \|C\| | \|K\| | Cobertura(R_A) | Revisión estructural | Render SVG | Nodos GT | Relaciones GT | \|C\|/Nodos GT | \|K\|/Rel. GT |
|---:|---|---|---|---:|---:|---:|---:|---:|:---:|:---:|---:|---:|---:|---:|
| 1 | Python | retool | F3 aceptado | 10 | 10 | 7 | 10 | 100.0 % | Conforme | — | 19 | 5 | 0.37 | 2.00 |
| | | **Promedio** | | 10 | 10 | 7 | 10 | 100.0 % | | | 19 | 5 | 0.37 | 2.00 |

## Evaluación R2ABench

L1 jerárquico usa proporciones de 0 a 1. Las cinco dimensiones de L2 usan escala de 1 a 5. ReqCov se informa en porcentaje.

| Proyecto | L1 | Precisión | Recall | F1 | L2 | Completitud | Fidelidad al SRS | Racionalidad | Trazabilidad | Legibilidad | ReqCov % |
|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|
| Python/retool | passed | 0.700 | 0.400 | 0.509 | passed | 2 | 2 | 2 | 1 | 3 | 70.0 |

## Estadísticas descriptivas

| Métrica | n | Media | Mediana | Mín. | Máx. |
|---|---:|---:|---:|---:|---:|
| \|R_A\| (requisitos del modelo) | 1 | 10.0 | 10.0 | 10.0 | 10.0 |
| \|C\| (componentes generados) | 1 | 7.0 | 7.0 | 7.0 | 7.0 |
| \|K\| (conectores generados) | 1 | 10.0 | 10.0 | 10.0 | 10.0 |
| Cobertura(R_A) % | 1 | 100.0 | 100.0 | 100.0 | 100.0 |
| Nodos GT | 1 | 19.0 | 19.0 | 19.0 | 19.0 |
| Relaciones GT | 1 | 5.0 | 5.0 | 5.0 | 5.0 |
| \|C\| / Nodos GT | 1 | 0.37 | 0.37 | 0.37 | 0.37 |
| \|K\| / Relaciones GT | 1 | 2.00 | 2.00 | 2.00 | 2.00 |

## Desglose del Ground Truth (`AD/ad.puml`)

| Proyecto | `rectangle` | `component` | `database` | `package` | `node` | `interface` | **Nodos** | `-->` | `..>` | `--` | `..` | **Relaciones** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| retool | 14 | 0 | 3 | 0 | 0 | 2 | **19** | 5 | 0 | 0 | 0 | **5** |
| **Promedio** | 14.0 | 0.0 | 3.0 | 0.0 | 0.0 | 2.0 | 19.0 | 5.0 | 0.0 | 0.0 | 0.0 | 5.0 |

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
