# Resultados de validación: 1 proyecto E-R2A

Generado por `fase5_reporte_validacion.py` el 2026-11-23 17:13 (America/Lima).

## Resumen

- Proyectos E-R2A evaluados: **1**
- Modelos aceptados en la fase 3 (`3_modelo_validado.json`): **1/1**
- Modelos con Cobertura(R_A) = 100 %: **1/1**
- Salidas elegibles conformes a gramática local: **1/1**
- Archivos históricos inspeccionados por separado: **0**
- PlantUML renderizados a SVG: **0/1**
- Proyectos con F3, conservación, gramática y fidelidad aprobados: **0/1**
- Renderizador: deshabilitado mediante --sin-render

Unidad: carpeta de proyecto; no hay identificadores de intento en estas salidas.
Hashes identifican contenido, no demuestran procedencia común.

| Proyecto | F2/F3 | Conservación | Gramática local | Fidelidad | Motor/sintaxis | Render | Referencia | L1 | L2 |
|---|---|---|---|---|---|---|---|---|---|
| Python/asp | passed | failed | passed | passed | not_run | not_run | passed | passed | passed |

Total carpetas: 1; elegibles tras F3: 1.
- prior: passed 1/1 totales; evaluados 1/1; estados {'passed': 1}.
- requirements: passed 0/1 totales; evaluados 1/1; estados {'failed': 1}.
- grammar: passed 1/1 totales; evaluados 1/1; estados {'passed': 1}.
- fidelity: passed 1/1 totales; evaluados 1/1; estados {'passed': 1}.
- syntax: passed 0/1 totales; evaluados 0/1; estados {'not_run': 1}.
- render: passed 0/1 totales; evaluados 0/1; estados {'not_run': 1}.
- reference: passed 1/1 totales; evaluados 1/1; estados {'passed': 1}.
- l1: passed 1/1 totales; evaluados 1/1; estados {'passed': 1}.
- l2: passed 1/1 totales; evaluados 1/1; estados {'passed': 1}.

### Diferencias y evidencias por proyecto

#### Python/asp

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
      "comp-achievement-service": "compachievementservice",
      "comp-analytics-service": "companalyticsservice",
      "comp-api-gateway": "compapigateway",
      "comp-backup-management-system": "compbackupmanagementsystem",
      "comp-data-ingestion-pipeline": "compdataingestionpipeline",
      "comp-hybrid-storage-engine": "comphybridstorageengine",
      "comp-institution-service": "compinstitutionservice",
      "comp-interaction-service": "compinteractionservice",
      "comp-misconduct-detection-service": "compmisconductdetectionservice",
      "comp-nlp-search-engine": "compnlpsearchengine",
      "comp-recommendation-service": "comprecommendationservice",
      "comp-search-conversational-service": "compsearchconversationalservice",
      "comp-user-management": "compusermanagement"
    },
    "status": "passed"
  },
  "requirements": {
    "status": "failed",
    "missing_requirements": [],
    "unexpected_requirements": [],
    "modified_requirements": [
      {
        "id": "asp-R001",
        "expected": "The system shall allow users to register accounts with basic personal information and log in using account credentials; allow logged-in regular users to submit scholar certification information for administrator approval before receiving scholar permissions; allow scholars to edit their nickname, email address, and institutional affiliation; and display scholars' basic information, academic achievements, and cooperation networks.",
        "observed": "User registration, scholar certification, profile editing, and display of achievements and cooperation networks."
      },
      {
        "id": "asp-R002",
        "expected": "The system shall retrieve literature across dimensions including keywords, disciplines, institutions, and authors; support natural-language and multi-turn conversational search using semantic error correction and cross-language term mapping, with multilingual results and translation support for Chinese, English, Japanese, and German literature; and allow users to filter results and sort them by relevance, citation count, and publication time.",
        "observed": "Literature retrieval across multiple dimensions, conversational/natural-language search, semantic correction, multilingual support, filtering, and sorting."
      },
      {
        "id": "asp-R003",
        "expected": "The system shall support academic interaction through user comments on achievement pages that are publicly displayed after review and approval, questions from regular users and scholars to authors on literature detail pages, point-to-point private messaging after both participants pass two-way identity verification, following scholars, collaborative annotations, and sharing analysis reports.",
        "observed": "Academic interaction including moderated comments, Q&A, encrypted 1-to-1 private messaging with mutual verification, following, annotations, and sharing."
      },
      {
        "id": "asp-R004",
        "expected": "The system shall manage academic achievements through dynamically constructed multi-level academic field classifications, scholar claims with verification of the association between claimant identity and achievement and binding of confirmed achievements to scholars, and claim appeals handled through system preliminary review, expert review, and management final review.",
        "observed": "Academic achievement management, hierarchical field classification, claim verification, and multi-stage claim appeal workflow."
      },
      {
        "id": "asp-R005",
        "expected": "The system shall support applications to join or create research institutions, review by institutional or system administrators, and dynamic management of a three-level university, institute, and laboratory relationship tree.",
        "observed": "Institution membership and creation workflows, administrative review, and three-level institution hierarchy (university, institute, laboratory)."
      },
      {
        "id": "asp-R006",
        "expected": "The system shall periodically collect scholar profiles and literature from public databases through web crawlers and APIs, standardize, deduplicate, and structure the collected data, synchronize incremental academic achievement updates daily, and periodically generate research hotspot analysis reports and influence profiles from the collected academic data.",
        "observed": "Periodic data collection via crawlers/APIs, deduplication/cleaning, daily incremental sync, hotspot analysis, and influence profiles."
      },
      {
        "id": "asp-R007",
        "expected": "The system shall use user profiles to personalize content recommendations and literature presentation and recommend promising researchers from other disciplines when repeated same-field searches trigger diversity rules.",
        "observed": "Personalized content and literature recommendations, including interdisciplinary diversity rules."
      },
      {
        "id": "asp-R008",
        "expected": "The system shall protect access to and disclosure of academic data by requiring institutional administrator authorization to view unpublished achievements, delaying disclosure of sensitive information such as influence rankings for three months, protecting private messaging through an encrypted communication channel, and protecting sensitive user and academic achievement data using AES-256 encryption.",
        "observed": "Access control for unpublished works, 3-month delayed disclosure for sensitive rankings, encrypted messaging, and AES-256 data protection."
      },
      {
        "id": "asp-R009",
        "expected": "The system shall provide persistent hybrid storage for relational and unstructured data, including literature entries and user behavior logs, with daily full backups and hourly incremental backups retained for 30 days.",
        "observed": "Persistent hybrid storage for relational and unstructured data, with daily full and hourly incremental backups kept for 30 days."
      },
      {
        "id": "asp-R010",
        "expected": "The system shall provide academic misconduct detection mechanisms including draft plagiarism checking and blacklist filtering.",
        "observed": "Academic misconduct detection via draft plagiarism checking and blacklist filtering."
      },
      {
        "id": "asp-R011",
        "expected": "The system shall separate user-facing business logic in an application layer, shared academic services in a support layer called by the application layer, and underlying computing, data acquisition, and persistence in an infrastructure layer.",
        "observed": "Three-tier architecture separating application layer, support services layer, and infrastructure layer."
      }
    ],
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
      "l1_reference_node_count": 23,
      "l1_predicted_node_count": 13,
      "l1_reference_edge_count": 26,
      "l1_predicted_edge_count": 14,
      "l1_node_coverage": 0.304348,
      "l1_gen_precision": 0.692308,
      "l1_edge_precision": 0.153846,
      "l1_edge_recall": 0.076923,
      "l1_edge_f1": 0.102564,
      "l1_boundary_accuracy": 0.857143,
      "l1_matched_group_count": 7,
      "l1_structural_similarity": 32.926829,
      "l1_structural_discrepancy": 55,
      "l1_structural_denominator": 82,
      "l1_unmatched_reference_node_count": 15,
      "l1_unmatched_predicted_node_count": 4,
      "l1_matched_node_count": 9,
      "l1_layer_disagreement_count": 1,
      "l1_unmatched_reference_edge_count": 24,
      "l1_unmatched_predicted_edge_count": 11,
      "l1_comparable_reference_edge_count": 26,
      "l1_comparable_predicted_edge_count": 13,
      "l1_covered_reference_edge_count": 2,
      "l1_supported_predicted_edge_count": 2,
      "l1_excluded_internal_reference_edge_count": 0,
      "l1_excluded_internal_predicted_edge_count": 1,
      "l1_reference_grouping_node_count": 0,
      "l1_reference_container_edge_count": 0,
      "l1_reference_undirected_edge_count": 0,
      "l1_reference_duplicate_edge_count": 2,
      "l1_reference_layout_edge_count": 0,
      "l1_predicted_grouping_node_count": 0,
      "l1_predicted_container_edge_count": 0,
      "l1_predicted_undirected_edge_count": 0,
      "l1_predicted_duplicate_edge_count": 0,
      "l1_predicted_layout_edge_count": 0,
      "l1_alignment_metric_version": "l1-correspondence-v2",
      "l1_reference_graph_node_count": 23,
      "l1_reference_unanchored_edge_count": 18,
      "l1_reference_included_container_edge_count": 0,
      "l1_predicted_graph_node_count": 13,
      "l1_predicted_unanchored_edge_count": 5,
      "l1_predicted_included_container_edge_count": 0,
      "l1_god_ratio": 0.076923
    },
    "edge_audit": {
      "precision": 0.15384615384615385,
      "recall": 0.07692307692307693,
      "f1": 0.10256410256410257,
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
          "Global::API Gateway & Security Controller",
          "Global::Academic Collaboration & Messaging Service"
        ],
        [
          "Global::API Gateway & Security Controller",
          "Global::Conversational Search & Translation Gateway"
        ],
        [
          "Global::API Gateway & Security Controller",
          "Global::User and Scholar Profile Service"
        ],
        [
          "Global::Academic Collaboration & Messaging Service",
          "Global::Achievement & Claim Lifecycle Service"
        ],
        [
          "Global::Achievement & Claim Lifecycle Service",
          "Global::Academic Misconduct Detection Service"
        ],
        [
          "Global::Achievement & Claim Lifecycle Service",
          "Global::Secure Hybrid Persistence Layer"
        ],
        [
          "Global::Conversational Search & Translation Gateway",
          "Global::Multilingual Semantic Search Engine"
        ],
        [
          "Global::Data Collection & ETL Pipeline",
          "Global::Hotspot & Influence Analytics Engine"
        ],
        [
          "Global::Data Collection & ETL Pipeline",
          "Global::Secure Hybrid Persistence Layer"
        ],
        [
          "Global::Hotspot & Influence Analytics Engine",
          "Global::Secure Hybrid Persistence Layer"
        ],
        [
          "Global::Multilingual Semantic Search Engine",
          "Global::Secure Hybrid Persistence Layer"
        ],
        [
          "Global::Secure Hybrid Persistence Layer",
          "Global::Automated Backup & Retention System"
        ],
        [
          "Global::User and Scholar Profile Service",
          "Global::Institution Hierarchy Management Service"
        ]
      ],
      "covered_reference_edges": [
        [
          "Service / Backend Layer::Back-office Management",
          "Storage / Database Layer::MySQL Database"
        ],
        [
          "Service / Backend Layer::Literature Service",
          "Storage / Database Layer::Elasticsearch"
        ]
      ],
      "supported_predicted_edges": [
        [
          "Global::Achievement & Claim Lifecycle Service",
          "Global::Secure Hybrid Persistence Layer"
        ],
        [
          "Global::Conversational Search & Translation Gateway",
          "Global::Multilingual Semantic Search Engine"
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
      "unmatched_predicted_edges": [
        [
          "Global::API Gateway & Security Controller",
          "Global::Academic Collaboration & Messaging Service"
        ],
        [
          "Global::API Gateway & Security Controller",
          "Global::Conversational Search & Translation Gateway"
        ],
        [
          "Global::API Gateway & Security Controller",
          "Global::User and Scholar Profile Service"
        ],
        [
          "Global::Academic Collaboration & Messaging Service",
          "Global::Achievement & Claim Lifecycle Service"
        ],
        [
          "Global::Achievement & Claim Lifecycle Service",
          "Global::Academic Misconduct Detection Service"
        ],
        [
          "Global::Data Collection & ETL Pipeline",
          "Global::Hotspot & Influence Analytics Engine"
        ],
        [
          "Global::Data Collection & ETL Pipeline",
          "Global::Secure Hybrid Persistence Layer"
        ],
        [
          "Global::Hotspot & Influence Analytics Engine",
          "Global::Secure Hybrid Persistence Layer"
        ],
        [
          "Global::Multilingual Semantic Search Engine",
          "Global::Secure Hybrid Persistence Layer"
        ],
        [
          "Global::Secure Hybrid Persistence Layer",
          "Global::Automated Backup & Retention System"
        ],
        [
          "Global::User and Scholar Profile Service",
          "Global::Institution Hierarchy Management Service"
        ]
      ],
      "internal_reference_edges": [],
      "internal_predicted_edges": [
        [
          "Global::Conversational Search & Translation Gateway",
          "Global::Recommendation & Discovery Engine"
        ]
      ],
      "reference_witnesses": [
        {
          "edge_index": 11,
          "counterpart_index": 5,
          "source_group": 2,
          "target_group": 1
        },
        {
          "edge_index": 17,
          "counterpart_index": 6,
          "source_group": 3,
          "target_group": 6
        }
      ],
      "predicted_witnesses": [
        {
          "edge_index": 5,
          "counterpart_index": 11,
          "source_group": 2,
          "target_group": 1
        },
        {
          "edge_index": 6,
          "counterpart_index": 17,
          "source_group": 3,
          "target_group": 6
        }
      ],
      "reference_endpoint_anchors": {
        "Client Layer::Client Terminal": [],
        "Client Layer::Cloud DNS": [],
        "Global::Client Layer": [],
        "Global::Network / Gateway Layer": [
          0
        ],
        "Global::Service / Backend Layer": [
          2,
          3,
          4,
          5
        ],
        "Global::Storage / Database Layer": [
          1,
          6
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
          2
        ],
        "Service / Backend Layer::Django Service Clusters": [],
        "Service / Backend Layer::Literature Service": [
          3
        ],
        "Service / Backend Layer::Socializing Service": [
          4
        ],
        "Service / Backend Layer::User Information Service": [
          5
        ],
        "Storage / Database Layer::Elasticsearch": [
          6
        ],
        "Storage / Database Layer::MySQL Database": [
          1
        ],
        "Storage / Database Layer::Redis Cache": []
      },
      "predicted_endpoint_anchors": {
        "Global::API Gateway & Security Controller": [
          0
        ],
        "Global::Academic Collaboration & Messaging Service": [
          4
        ],
        "Global::Academic Misconduct Detection Service": [],
        "Global::Achievement & Claim Lifecycle Service": [
          2
        ],
        "Global::Automated Backup & Retention System": [],
        "Global::Conversational Search & Translation Gateway": [
          3
        ],
        "Global::Data Collection & ETL Pipeline": [],
        "Global::Hotspot & Influence Analytics Engine": [],
        "Global::Institution Hierarchy Management Service": [
          2
        ],
        "Global::Multilingual Semantic Search Engine": [
          6
        ],
        "Global::Recommendation & Discovery Engine": [
          3
        ],
        "Global::Secure Hybrid Persistence Layer": [
          1
        ],
        "Global::User and Scholar Profile Service": [
          5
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
          "Storage / Database Layer::Redis Cache"
        ],
        [
          "Service / Backend Layer::Socializing Service",
          "Storage / Database Layer::Redis Cache"
        ],
        [
          "Service / Backend Layer::User Information Service",
          "Storage / Database Layer::Redis Cache"
        ]
      ],
      "predicted_unanchored_edges": [
        [
          "Global::Achievement & Claim Lifecycle Service",
          "Global::Academic Misconduct Detection Service"
        ],
        [
          "Global::Data Collection & ETL Pipeline",
          "Global::Hotspot & Influence Analytics Engine"
        ],
        [
          "Global::Data Collection & ETL Pipeline",
          "Global::Secure Hybrid Persistence Layer"
        ],
        [
          "Global::Hotspot & Influence Analytics Engine",
          "Global::Secure Hybrid Persistence Layer"
        ],
        [
          "Global::Secure Hybrid Persistence Layer",
          "Global::Automated Backup & Retention System"
        ]
      ]
    },
    "alignment_source": "judge",
    "alignment_file": "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/fase5/resultados/codex/proyectos/Python/asp/evidencias_benchmark/l1-959e6006e3880e13e34a42e5f58c4d48490a5bcd27c6be7d1e76b1e418da6f73.json",
    "alignment_provenance": {
      "fingerprint": "2bf37b8e657d649e701d3b93db97763ea0840f19cd715b291793154a36f323de",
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
    "alignment_data_sha256": "f9bc5eae72e727e0cc6e1e6a030ba3589ca66444c0d0fa34d61526a28e67bfbb"
  },
  "l2": {
    "status": "passed",
    "model": "gpt-6.2-sol",
    "source": "judge",
    "evidence_file": "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/fase5/resultados/codex/proyectos/Python/asp/evidencias_benchmark/l2-f6c9ac132b1ea8fee886495bf3702e17643ad055f52eb410c9f09376e920c7ac.json",
    "metrics": {
      "l2_status": "completed",
      "l2_completeness_score": 2,
      "l2_completeness_reasoning": "Faltan el navegador, las bases académicas externas, las tres capas explícitas y las tecnologías obligatorias Vue 3.3, Django 4.2 LTS y MySQL 8.0 con soporte de clúster. Tampoco se representan la resolución de disputas en tres etapas (FR-014), la autorización institucional del contenido inédito (FR-026), el embargo de tres meses (FR-027), los objetivos de latencia y concurrencia (NFR-001 y NFR-002) ni la restauración conjunta de registros y contenidos (NFR-006). El diagrama sí cubre a grandes rasgos la búsqueda, las recomendaciones, los perfiles, las instituciones, la colaboración, la ingesta, el análisis y las copias de seguridad.",
      "l2_faithfulness_score": 3,
      "l2_faithfulness_reasoning": "El SRS exige una interfaz navegador/backend con autorización, pero no especifica una puerta de enlace API centralizada. FR-028 exige comprobaciones de plagio y listas negras, pero no establece que el flujo de reclamaciones las dispare. La consulta a un índice y el suministro de volcados y registros de transacciones son decisiones de implementación sin respaldo concreto en FR-006, FR-009, NFR-006 ni DR-011. En cambio, la búsqueda semántica multilingüe, las recomendaciones interdisciplinarias, la persistencia híbrida y las frecuencias de respaldo sí tienen respaldo explícito.",
      "l2_architectural_rationality_score": 2,
      "l2_architectural_rationality_reasoning": "La puerta de enlace y controlador de seguridad solo muestra rutas a perfiles, búsqueda y colaboración. No se ve cómo las consultas de logros, los portales, las recomendaciones y los informes aplican las mismas reglas de autorización y divulgación exigidas por C-004, NFR-005 y FR-026–FR-027. La relación entre perfiles e instituciones deja sin precisar dónde se garantiza que una afiliación editada no se convierta en una membresía aprobada (FR-004 y FR-015). La ingesta escribe en persistencia sin mostrar cómo conserva las decisiones verificadas ni cómo evita duplicados al reintentar (C-007 y NFR-010). La separación de búsqueda, análisis, ingesta y almacenamiento ofrece una base razonable, pero estas dependencias no resuelven requisitos transversales clave.",
      "l2_traceability_score": 2,
      "l2_traceability_reasoning": "Ninguno de los 13 componentes ni de las 14 relaciones cita un ID del SRS. Algunas correspondencias se pueden reconstruir, como la relación de diversidad con FR-011 y las frecuencias de respaldo con NFR-006. Otras carecen de evidencia verificable, como el índice de búsqueda y el disparo de controles de integridad desde las reclamaciones. Las etiquetas descriptivas tampoco permiten distinguir qué partes de un requisito compuesto cubre cada relación. Por ejemplo, el enlace de respaldo muestra frecuencias, pero omite la retención y la restauración exigidas por NFR-006.",
      "l2_readability_score": 3,
      "l2_readability_reasoning": "La vista plana de 13 componentes y 14 relaciones dificulta reconocer las capas exigidas por C-004. Los dos componentes que usan «Gateway» tienen límites ambiguos, y «Secure Hybrid Persistence Layer» no permite distinguir el almacenamiento relacional, el contenido no estructurado y el índice mencionado en una relación. Los nombres de los servicios y las flechas etiquetadas permiten seguir varios flujos funcionales.",
      "l2_asr_coverage": 0.1765,
      "l2_unsupported_inference_rate": 0.1481,
      "l2_raw_json": "{\"scores\": {\"completeness\": {\"score\": 2, \"reasoning\": \"Faltan el navegador, las bases académicas externas, las tres capas explícitas y las tecnologías obligatorias Vue 3.3, Django 4.2 LTS y MySQL 8.0 con soporte de clúster. Tampoco se representan la resolución de disputas en tres etapas (FR-014), la autorización institucional del contenido inédito (FR-026), el embargo de tres meses (FR-027), los objetivos de latencia y concurrencia (NFR-001 y NFR-002) ni la restauración conjunta de registros y contenidos (NFR-006). El diagrama sí cubre a grandes rasgos la búsqueda, las recomendaciones, los perfiles, las instituciones, la colaboración, la ingesta, el análisis y las copias de seguridad.\"}, \"faithfulness\": {\"score\": 3, \"reasoning\": \"El SRS exige una interfaz navegador/backend con autorización, pero no especifica una puerta de enlace API centralizada. FR-028 exige comprobaciones de plagio y listas negras, pero no establece que el flujo de reclamaciones las dispare. La consulta a un índice y el suministro de volcados y registros de transacciones son decisiones de implementación sin respaldo concreto en FR-006, FR-009, NFR-006 ni DR-011. En cambio, la búsqueda semántica multilingüe, las recomendaciones interdisciplinarias, la persistencia híbrida y las frecuencias de respaldo sí tienen respaldo explícito.\"}, \"architectural_rationality\": {\"score\": 2, \"reasoning\": \"La puerta de enlace y controlador de seguridad solo muestra rutas a perfiles, búsqueda y colaboración. No se ve cómo las consultas de logros, los portales, las recomendaciones y los informes aplican las mismas reglas de autorización y divulgación exigidas por C-004, NFR-005 y FR-026–FR-027. La relación entre perfiles e instituciones deja sin precisar dónde se garantiza que una afiliación editada no se convierta en una membresía aprobada (FR-004 y FR-015). La ingesta escribe en persistencia sin mostrar cómo conserva las decisiones verificadas ni cómo evita duplicados al reintentar (C-007 y NFR-010). La separación de búsqueda, análisis, ingesta y almacenamiento ofrece una base razonable, pero estas dependencias no resuelven requisitos transversales clave.\"}, \"traceability\": {\"score\": 2, \"reasoning\": \"Ninguno de los 13 componentes ni de las 14 relaciones cita un ID del SRS. Algunas correspondencias se pueden reconstruir, como la relación de diversidad con FR-011 y las frecuencias de respaldo con NFR-006. Otras carecen de evidencia verificable, como el índice de búsqueda y el disparo de controles de integridad desde las reclamaciones. Las etiquetas descriptivas tampoco permiten distinguir qué partes de un requisito compuesto cubre cada relación. Por ejemplo, el enlace de respaldo muestra frecuencias, pero omite la retención y la restauración exigidas por NFR-006.\"}, \"readability\": {\"score\": 3, \"reasoning\": \"La vista plana de 13 componentes y 14 relaciones dificulta reconocer las capas exigidas por C-004. Los dos componentes que usan «Gateway» tienen límites ambiguos, y «Secure Hybrid Persistence Layer» no permite distinguir el almacenamiento relacional, el contenido no estructurado y el índice mencionado en una relación. Los nombres de los servicios y las flechas etiquetadas permiten seguir varios flujos funcionales.\"}}, \"metrics\": {\"asr_coverage\": 0.1765, \"unsupported_inference_rate\": 0.1481}}",
      "l2_raw_response": "{\n  \"scores\": {\n    \"completeness\": {\n      \"score\": 2,\n      \"reasoning\": \"Faltan el navegador, las bases académicas externas, las tres capas explícitas y las tecnologías obligatorias Vue 3.3, Django 4.2 LTS y MySQL 8.0 con soporte de clúster. Tampoco se representan la resolución de disputas en tres etapas (FR-014), la autorización institucional del contenido inédito (FR-026), el embargo de tres meses (FR-027), los objetivos de latencia y concurrencia (NFR-001 y NFR-002) ni la restauración conjunta de registros y contenidos (NFR-006). El diagrama sí cubre a grandes rasgos la búsqueda, las recomendaciones, los perfiles, las instituciones, la colaboración, la ingesta, el análisis y las copias de seguridad.\"\n    },\n    \"faithfulness\": {\n      \"score\": 3,\n      \"reasoning\": \"El SRS exige una interfaz navegador/backend con autorización, pero no especifica una puerta de enlace API centralizada. FR-028 exige comprobaciones de plagio y listas negras, pero no establece que el flujo de reclamaciones las dispare. La consulta a un índice y el suministro de volcados y registros de transacciones son decisiones de implementación sin respaldo concreto en FR-006, FR-009, NFR-006 ni DR-011. En cambio, la búsqueda semántica multilingüe, las recomendaciones interdisciplinarias, la persistencia híbrida y las frecuencias de respaldo sí tienen respaldo explícito.\"\n    },\n    \"architectural_rationality\": {\n      \"score\": 2,\n      \"reasoning\": \"La puerta de enlace y controlador de seguridad solo muestra rutas a perfiles, búsqueda y colaboración. No se ve cómo las consultas de logros, los portales, las recomendaciones y los informes aplican las mismas reglas de autorización y divulgación exigidas por C-004, NFR-005 y FR-026–FR-027. La relación entre perfiles e instituciones deja sin precisar dónde se garantiza que una afiliación editada no se convierta en una membresía aprobada (FR-004 y FR-015). La ingesta escribe en persistencia sin mostrar cómo conserva las decisiones verificadas ni cómo evita duplicados al reintentar (C-007 y NFR-010). La separación de búsqueda, análisis, ingesta y almacenamiento ofrece una base razonable, pero estas dependencias no resuelven requisitos transversales clave.\"\n    },\n    \"traceability\": {\n      \"score\": 2,\n      \"reasoning\": \"Ninguno de los 13 componentes ni de las 14 relaciones cita un ID del SRS. Algunas correspondencias se pueden reconstruir, como la relación de diversidad con FR-011 y las frecuencias de respaldo con NFR-006. Otras carecen de evidencia verificable, como el índice de búsqueda y el disparo de controles de integridad desde las reclamaciones. Las etiquetas descriptivas tampoco permiten distinguir qué partes de un requisito compuesto cubre cada relación. Por ejemplo, el enlace de respaldo muestra frecuencias, pero omite la retención y la restauración exigidas por NFR-006.\"\n    },\n    \"readability\": {\n      \"score\": 3,\n      \"reasoning\": \"La vista plana de 13 componentes y 14 relaciones dificulta reconocer las capas exigidas por C-004. Los dos componentes que usan «Gateway» tienen límites ambiguos, y «Secure Hybrid Persistence Layer» no permite distinguir el almacenamiento relacional, el contenido no estructurado y el índice mencionado en una relación. Los nombres de los servicios y las flechas etiquetadas permiten seguir varios flujos funcionales.\"\n    }\n  },\n  \"metrics\": {\n    \"asr_coverage\": 0.1765,\n    \"unsupported_inference_rate\": 0.1481\n  }\n}",
      "l2_normalized_json": "{\"scores\": {\"completeness\": {\"score\": 2, \"reasoning\": \"Faltan el navegador, las bases académicas externas, las tres capas explícitas y las tecnologías obligatorias Vue 3.3, Django 4.2 LTS y MySQL 8.0 con soporte de clúster. Tampoco se representan la resolución de disputas en tres etapas (FR-014), la autorización institucional del contenido inédito (FR-026), el embargo de tres meses (FR-027), los objetivos de latencia y concurrencia (NFR-001 y NFR-002) ni la restauración conjunta de registros y contenidos (NFR-006). El diagrama sí cubre a grandes rasgos la búsqueda, las recomendaciones, los perfiles, las instituciones, la colaboración, la ingesta, el análisis y las copias de seguridad.\"}, \"faithfulness\": {\"score\": 3, \"reasoning\": \"El SRS exige una interfaz navegador/backend con autorización, pero no especifica una puerta de enlace API centralizada. FR-028 exige comprobaciones de plagio y listas negras, pero no establece que el flujo de reclamaciones las dispare. La consulta a un índice y el suministro de volcados y registros de transacciones son decisiones de implementación sin respaldo concreto en FR-006, FR-009, NFR-006 ni DR-011. En cambio, la búsqueda semántica multilingüe, las recomendaciones interdisciplinarias, la persistencia híbrida y las frecuencias de respaldo sí tienen respaldo explícito.\"}, \"architectural_rationality\": {\"score\": 2, \"reasoning\": \"La puerta de enlace y controlador de seguridad solo muestra rutas a perfiles, búsqueda y colaboración. No se ve cómo las consultas de logros, los portales, las recomendaciones y los informes aplican las mismas reglas de autorización y divulgación exigidas por C-004, NFR-005 y FR-026–FR-027. La relación entre perfiles e instituciones deja sin precisar dónde se garantiza que una afiliación editada no se convierta en una membresía aprobada (FR-004 y FR-015). La ingesta escribe en persistencia sin mostrar cómo conserva las decisiones verificadas ni cómo evita duplicados al reintentar (C-007 y NFR-010). La separación de búsqueda, análisis, ingesta y almacenamiento ofrece una base razonable, pero estas dependencias no resuelven requisitos transversales clave.\"}, \"traceability\": {\"score\": 2, \"reasoning\": \"Ninguno de los 13 componentes ni de las 14 relaciones cita un ID del SRS. Algunas correspondencias se pueden reconstruir, como la relación de diversidad con FR-011 y las frecuencias de respaldo con NFR-006. Otras carecen de evidencia verificable, como el índice de búsqueda y el disparo de controles de integridad desde las reclamaciones. Las etiquetas descriptivas tampoco permiten distinguir qué partes de un requisito compuesto cubre cada relación. Por ejemplo, el enlace de respaldo muestra frecuencias, pero omite la retención y la restauración exigidas por NFR-006.\"}, \"readability\": {\"score\": 3, \"reasoning\": \"La vista plana de 13 componentes y 14 relaciones dificulta reconocer las capas exigidas por C-004. Los dos componentes que usan «Gateway» tienen límites ambiguos, y «Secure Hybrid Persistence Layer» no permite distinguir el almacenamiento relacional, el contenido no estructurado y el índice mencionado en una relación. Los nombres de los servicios y las flechas etiquetadas permiten seguir varios flujos funcionales.\"}}, \"metrics\": {\"asr_coverage\": 0.1765, \"unsupported_inference_rate\": 0.1481}}",
      "l2_format_repaired": false,
      "l2_error": null,
      "l2_requirement_coverage": 0.8181818181818182,
      "l2_requirement_coverage_percent": 81.81818181818181,
      "l2_requirement_coverage_status": "completed",
      "l2_requirement_coverage_error": null,
      "l2_requirement_coverage_version": "reqcov-main-responsibility-v1",
      "l2_requirement_count": 11,
      "l2_covered_requirement_count": 9,
      "l2_requirement_assessments_json": "[{\"req_id\": \"asp-R001\", \"main_responsibility\": \"Manage user accounts, scholar certification, and scholar profiles.\", \"covered\": 1, \"evidence\": [\"component \\\"User and Scholar Profile Service\\\" as compusermanagement\", \"compapigateway --> compusermanagement : Routes user authentication, profile requests, and scholar verification actions.\"], \"reason\": \"The profile service handles authentication, profile requests, and scholar verification as part of a shared user and scholar identity responsibility.\"}, {\"req_id\": \"asp-R002\", \"main_responsibility\": \"Retrieve literature across academic dimensions through multilingual semantic and conversational search, with translation, filtering, and ranking.\", \"covered\": 1, \"evidence\": [\"component \\\"Multilingual Semantic Search Engine\\\" as compnlpsearchengine\", \"component \\\"Conversational Search & Translation Gateway\\\" as compsearchconversationalservice\", \"compsearchconversationalservice --> compnlpsearchengine : Dispatches parsed search terms and conversational contexts for semantic retrieval.\", \"compnlpsearchengine --> comphybridstorageengine : Queries index and unstructured literature corpora for search and filtering.\"], \"reason\": \"The gateway passes conversational context to the multilingual semantic engine, which retrieves and filters literature.\"}, {\"req_id\": \"asp-R003\", \"main_responsibility\": \"Support academic discussion, collaboration, and identity-verified private messaging.\", \"covered\": 1, \"evidence\": [\"component \\\"Academic Collaboration & Messaging Service\\\" as compinteractionservice\", \"compapigateway --> compinteractionservice : Transfers comment submissions, questions, and mutual-verification private messaging sessions.\", \"compinteractionservice --> compachievementservice : Verifies literature and achievement bindings for commentary, annotations, and Q&A.\"], \"reason\": \"The collaboration service handles comments, questions, annotations, and private messaging with mutual verification.\"}, {\"req_id\": \"asp-R004\", \"main_responsibility\": \"Manage academic achievement classifications and the lifecycle of scholar claims, including verification, binding, and appeals.\", \"covered\": 1, \"evidence\": [\"component \\\"Achievement & Claim Lifecycle Service\\\" as compachievementservice\", \"compachievementservice --> comphybridstorageengine : Stores and reads achievement classifications, claims, and status records with AES-256 encryption.\"], \"reason\": \"The lifecycle service owns achievement classification and claim management, with persisted claim and status records.\"}, {\"req_id\": \"asp-R005\", \"main_responsibility\": \"Manage research institutions, including creation and membership applications and the university, institute, and laboratory hierarchy.\", \"covered\": 1, \"evidence\": [\"component \\\"Institution Hierarchy Management Service\\\" as compinstitutionservice\", \"compusermanagement --> compinstitutionservice : Queries and associates scholar profiles with institutional nodes in the hierarchy.\"], \"reason\": \"A dedicated service manages the institutional hierarchy and supports scholar associations with its nodes.\"}, {\"req_id\": \"asp-R006\", \"main_responsibility\": \"Collect, normalize, and synchronize external academic data and use it to produce hotspot and influence analyses.\", \"covered\": 1, \"evidence\": [\"component \\\"Data Collection & ETL Pipeline\\\" as compdataingestionpipeline\", \"component \\\"Hotspot & Influence Analytics Engine\\\" as companalyticsservice\", \"compdataingestionpipeline --> companalyticsservice : Feeds synchronized and cleaned academic data for hotspot computation and influence scoring.\"], \"reason\": \"The collection pipeline supplies cleaned and synchronized academic data to a dedicated hotspot and influence analytics engine.\"}, {\"req_id\": \"asp-R007\", \"main_responsibility\": \"Personalize recommendations and literature presentation and use search behavior to diversify researcher recommendations.\", \"covered\": 1, \"evidence\": [\"component \\\"Recommendation & Discovery Engine\\\" as comprecommendationservice\", \"compsearchconversationalservice --> comprecommendationservice : Passes user query patterns to inform cross-disciplinary recommendation diversity rules.\"], \"reason\": \"The recommendation engine receives user-specific search patterns and uses them to support cross-disciplinary recommendation rules.\"}, {\"req_id\": \"asp-R008\", \"main_responsibility\": \"Control access to unpublished achievements and disclosure of sensitive academic information, and protect sensitive data and messages through encryption.\", \"covered\": 0, \"evidence\": [\"component \\\"API Gateway & Security Controller\\\" as compapigateway\", \"compachievementservice --> comphybridstorageengine : Stores and reads achievement classifications, claims, and status records with AES-256 encryption.\"], \"reason\": \"The view specifies achievement storage encryption. It leaves institutional authorization for unpublished achievements and delayed disclosure of sensitive information unassigned.\"}, {\"req_id\": \"asp-R009\", \"main_responsibility\": \"Persist relational and unstructured data in hybrid storage with scheduled backups and retention.\", \"covered\": 1, \"evidence\": [\"component \\\"Secure Hybrid Persistence Layer\\\" as comphybridstorageengine\", \"component \\\"Automated Backup & Retention System\\\" as compbackupmanagementsystem\", \"compdataingestionpipeline --> comphybridstorageengine : Persists structured and unstructured academic data into storage.\", \"comphybridstorageengine --> compbackupmanagementsystem : Supplies database dumps and transaction logs for hourly incremental and daily full backups.\"], \"reason\": \"Hybrid persistence accepts structured and unstructured data and feeds full and incremental backups into a dedicated backup and retention system.\"}, {\"req_id\": \"asp-R010\", \"main_responsibility\": \"Detect academic misconduct through draft plagiarism checks and blacklist filtering.\", \"covered\": 1, \"evidence\": [\"component \\\"Academic Misconduct Detection Service\\\" as compmisconductdetectionservice\", \"compachievementservice --> compmisconductdetectionservice : Triggers plagiarism checks and blacklist validations on claimed or submitted drafts.\"], \"reason\": \"The achievement service delegates draft plagiarism checks and blacklist validation to a dedicated misconduct detection service.\"}, {\"req_id\": \"asp-R011\", \"main_responsibility\": \"Separate user-facing business logic, shared academic services, and infrastructure into three layers, with the application layer calling the support layer.\", \"covered\": 0, \"evidence\": [\"component \\\"Secure Hybrid Persistence Layer\\\" as comphybridstorageengine\", \"compapigateway --> compsearchconversationalservice : Directs conversational search queries and filter parameters.\", \"compsearchconversationalservice --> compnlpsearchengine : Dispatches parsed search terms and conversational contexts for semantic retrieval.\"], \"reason\": \"The individual service dependencies and persistence component leave the application, shared support, and infrastructure boundaries unspecified.\"}]",
      "l2_requirement_coverage_raw_response": "{\n  \"requirement_assessments\": [\n    {\n      \"req_id\": \"asp-R001\",\n      \"main_responsibility\": \"Manage user accounts, scholar certification, and scholar profiles.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"User and Scholar Profile Service\\\" as compusermanagement\",\n        \"compapigateway --> compusermanagement : Routes user authentication, profile requests, and scholar verification actions.\"\n      ],\n      \"reason\": \"The profile service handles authentication, profile requests, and scholar verification as part of a shared user and scholar identity responsibility.\"\n    },\n    {\n      \"req_id\": \"asp-R002\",\n      \"main_responsibility\": \"Retrieve literature across academic dimensions through multilingual semantic and conversational search, with translation, filtering, and ranking.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"Multilingual Semantic Search Engine\\\" as compnlpsearchengine\",\n        \"component \\\"Conversational Search & Translation Gateway\\\" as compsearchconversationalservice\",\n        \"compsearchconversationalservice --> compnlpsearchengine : Dispatches parsed search terms and conversational contexts for semantic retrieval.\",\n        \"compnlpsearchengine --> comphybridstorageengine : Queries index and unstructured literature corpora for search and filtering.\"\n      ],\n      \"reason\": \"The gateway passes conversational context to the multilingual semantic engine, which retrieves and filters literature.\"\n    },\n    {\n      \"req_id\": \"asp-R003\",\n      \"main_responsibility\": \"Support academic discussion, collaboration, and identity-verified private messaging.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"Academic Collaboration & Messaging Service\\\" as compinteractionservice\",\n        \"compapigateway --> compinteractionservice : Transfers comment submissions, questions, and mutual-verification private messaging sessions.\",\n        \"compinteractionservice --> compachievementservice : Verifies literature and achievement bindings for commentary, annotations, and Q&A.\"\n      ],\n      \"reason\": \"The collaboration service handles comments, questions, annotations, and private messaging with mutual verification.\"\n    },\n    {\n      \"req_id\": \"asp-R004\",\n      \"main_responsibility\": \"Manage academic achievement classifications and the lifecycle of scholar claims, including verification, binding, and appeals.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"Achievement & Claim Lifecycle Service\\\" as compachievementservice\",\n        \"compachievementservice --> comphybridstorageengine : Stores and reads achievement classifications, claims, and status records with AES-256 encryption.\"\n      ],\n      \"reason\": \"The lifecycle service owns achievement classification and claim management, with persisted claim and status records.\"\n    },\n    {\n      \"req_id\": \"asp-R005\",\n      \"main_responsibility\": \"Manage research institutions, including creation and membership applications and the university, institute, and laboratory hierarchy.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"Institution Hierarchy Management Service\\\" as compinstitutionservice\",\n        \"compusermanagement --> compinstitutionservice : Queries and associates scholar profiles with institutional nodes in the hierarchy.\"\n      ],\n      \"reason\": \"A dedicated service manages the institutional hierarchy and supports scholar associations with its nodes.\"\n    },\n    {\n      \"req_id\": \"asp-R006\",\n      \"main_responsibility\": \"Collect, normalize, and synchronize external academic data and use it to produce hotspot and influence analyses.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"Data Collection & ETL Pipeline\\\" as compdataingestionpipeline\",\n        \"component \\\"Hotspot & Influence Analytics Engine\\\" as companalyticsservice\",\n        \"compdataingestionpipeline --> companalyticsservice : Feeds synchronized and cleaned academic data for hotspot computation and influence scoring.\"\n      ],\n      \"reason\": \"The collection pipeline supplies cleaned and synchronized academic data to a dedicated hotspot and influence analytics engine.\"\n    },\n    {\n      \"req_id\": \"asp-R007\",\n      \"main_responsibility\": \"Personalize recommendations and literature presentation and use search behavior to diversify researcher recommendations.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"Recommendation & Discovery Engine\\\" as comprecommendationservice\",\n        \"compsearchconversationalservice --> comprecommendationservice : Passes user query patterns to inform cross-disciplinary recommendation diversity rules.\"\n      ],\n      \"reason\": \"The recommendation engine receives user-specific search patterns and uses them to support cross-disciplinary recommendation rules.\"\n    },\n    {\n      \"req_id\": \"asp-R008\",\n      \"main_responsibility\": \"Control access to unpublished achievements and disclosure of sensitive academic information, and protect sensitive data and messages through encryption.\",\n      \"covered\": 0,\n      \"evidence\": [\n        \"component \\\"API Gateway & Security Controller\\\" as compapigateway\",\n        \"compachievementservice --> comphybridstorageengine : Stores and reads achievement classifications, claims, and status records with AES-256 encryption.\"\n      ],\n      \"reason\": \"The view specifies achievement storage encryption. It leaves institutional authorization for unpublished achievements and delayed disclosure of sensitive information unassigned.\"\n    },\n    {\n      \"req_id\": \"asp-R009\",\n      \"main_responsibility\": \"Persist relational and unstructured data in hybrid storage with scheduled backups and retention.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"Secure Hybrid Persistence Layer\\\" as comphybridstorageengine\",\n        \"component \\\"Automated Backup & Retention System\\\" as compbackupmanagementsystem\",\n        \"compdataingestionpipeline --> comphybridstorageengine : Persists structured and unstructured academic data into storage.\",\n        \"comphybridstorageengine --> compbackupmanagementsystem : Supplies database dumps and transaction logs for hourly incremental and daily full backups.\"\n      ],\n      \"reason\": \"Hybrid persistence accepts structured and unstructured data and feeds full and incremental backups into a dedicated backup and retention system.\"\n    },\n    {\n      \"req_id\": \"asp-R010\",\n      \"main_responsibility\": \"Detect academic misconduct through draft plagiarism checks and blacklist filtering.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"Academic Misconduct Detection Service\\\" as compmisconductdetectionservice\",\n        \"compachievementservice --> compmisconductdetectionservice : Triggers plagiarism checks and blacklist validations on claimed or submitted drafts.\"\n      ],\n      \"reason\": \"The achievement service delegates draft plagiarism checks and blacklist validation to a dedicated misconduct detection service.\"\n    },\n    {\n      \"req_id\": \"asp-R011\",\n      \"main_responsibility\": \"Separate user-facing business logic, shared academic services, and infrastructure into three layers, with the application layer calling the support layer.\",\n      \"covered\": 0,\n      \"evidence\": [\n        \"component \\\"Secure Hybrid Persistence Layer\\\" as comphybridstorageengine\",\n        \"compapigateway --> compsearchconversationalservice : Directs conversational search queries and filter parameters.\",\n        \"compsearchconversationalservice --> compnlpsearchengine : Dispatches parsed search terms and conversational contexts for semantic retrieval.\"\n      ],\n      \"reason\": \"The individual service dependencies and persistence component leave the application, shared support, and infrastructure boundaries unspecified.\"\n    }\n  ]\n}",
      "l2_input_signature": "20fdff6951e2da23a130f0cb1402f9c5c58c6b6750297061cdbe6a9077660156",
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
    "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/salidas_evaluacion/Python/asp/3_modelo_validado.json": "3b7b1f4b356beb5cfb615d99c17aeacc9cc3b115b4307034d099499b8ec47571",
    "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/salidas_evaluacion/Python/asp/4_codigo_final.puml": "d0c1d2d85d1b04187da2554f11ec74d40237afd81f7c1710f56cb4e9da72649a",
    "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/R2ABench/Dataset/E-R2A/Python/asp/checked_srs.md": "d98894bda70394d5f39eea1c2dc9d708cc4347f62e11328edb7c19d27730c9a3"
  }
}
```


## Tabla comparativa

| # | Lenguaje | Proyecto | Estado operativo | \|R\| entrada | \|R_A\| | \|C\| | \|K\| | Cobertura(R_A) | Revisión estructural | Render SVG | Nodos GT | Relaciones GT | \|C\|/Nodos GT | \|K\|/Rel. GT |
|---:|---|---|---|---:|---:|---:|---:|---:|:---:|:---:|---:|---:|---:|---:|
| 1 | Python | asp | F3 aceptado | 11 | 11 | 13 | 14 | 100.0 % | Conforme | — | 24 | 28 | 0.54 | 0.50 |
| | | **Promedio** | | 11 | 11 | 13 | 14 | 100.0 % | | | 24 | 28 | 0.54 | 0.50 |

## Evaluación R2ABench

L1 jerárquico usa proporciones de 0 a 1. Las cinco dimensiones de L2 usan escala de 1 a 5. ReqCov se informa en porcentaje.

| Proyecto | L1 | Precisión | Recall | F1 | L2 | Completitud | Fidelidad al SRS | Racionalidad | Trazabilidad | Legibilidad | ReqCov % |
|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|
| Python/asp | passed | 0.154 | 0.077 | 0.103 | passed | 2 | 3 | 2 | 2 | 3 | 81.8 |

## Estadísticas descriptivas

| Métrica | n | Media | Mediana | Mín. | Máx. |
|---|---:|---:|---:|---:|---:|
| \|R_A\| (requisitos del modelo) | 1 | 11.0 | 11.0 | 11.0 | 11.0 |
| \|C\| (componentes generados) | 1 | 13.0 | 13.0 | 13.0 | 13.0 |
| \|K\| (conectores generados) | 1 | 14.0 | 14.0 | 14.0 | 14.0 |
| Cobertura(R_A) % | 1 | 100.0 | 100.0 | 100.0 | 100.0 |
| Nodos GT | 1 | 24.0 | 24.0 | 24.0 | 24.0 |
| Relaciones GT | 1 | 28.0 | 28.0 | 28.0 | 28.0 |
| \|C\| / Nodos GT | 1 | 0.54 | 0.54 | 0.54 | 0.54 |
| \|K\| / Relaciones GT | 1 | 0.50 | 0.50 | 0.50 | 0.50 |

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
