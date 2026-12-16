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
| JAVA/deepcode | passed | passed | passed | passed | not_run | not_run | passed | passed | passed |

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

#### JAVA/deepcode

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
      "CMP_API_GATEWAY": "CMPAPIGATEWAY",
      "CMP_CACHE_BROKER": "CMPCACHEBROKER",
      "CMP_FORUM_SERVICE": "CMPFORUMSERVICE",
      "CMP_JUDGING_ENGINE": "CMPJUDGINGENGINE",
      "CMP_LLM_INTEGRATION_SERVICE": "CMPLLMINTEGRATIONSERVICE",
      "CMP_MONITORING_ALERTING": "CMPMONITORINGALERTING",
      "CMP_NOTIFICATION_SERVICE": "CMPNOTIFICATIONSERVICE",
      "CMP_OBJECT_STORAGE": "CMPOBJECTSTORAGE",
      "CMP_ORCHESTRATION_PLATFORM": "CMPORCHESTRATIONPLATFORM",
      "CMP_PROBLEM_SERVICE": "CMPPROBLEMSERVICE",
      "CMP_RELATIONAL_DB": "CMPRELATIONALDB",
      "CMP_SUBMISSION_SERVICE": "CMPSUBMISSIONSERVICE",
      "CMP_USER_SERVICE": "CMPUSERSERVICE",
      "CMP_WEB_CLIENT": "CMPWEBCLIENT"
    },
    "status": "passed"
  },
  "requirements": {
    "status": "passed",
    "missing_requirements": [],
    "unexpected_requirements": [],
    "modified_requirements": [],
    "input_count": 22,
    "candidate_count": 22,
    "declared_coverage": {
      "universe": "R_A = IDs del candidato (contrato actual F3)",
      "numerator": 22,
      "denominator": 22,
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
      "l1_reference_node_count": 33,
      "l1_predicted_node_count": 14,
      "l1_reference_edge_count": 7,
      "l1_predicted_edge_count": 25,
      "l1_node_coverage": 0.545455,
      "l1_gen_precision": 0.5,
      "l1_edge_precision": 0.08,
      "l1_edge_recall": 0.285714,
      "l1_edge_f1": 0.125,
      "l1_boundary_accuracy": 0.714286,
      "l1_matched_group_count": 7,
      "l1_structural_similarity": 39.534884,
      "l1_structural_discrepancy": 52,
      "l1_structural_denominator": 86,
      "l1_unmatched_reference_node_count": 15,
      "l1_unmatched_predicted_node_count": 7,
      "l1_matched_node_count": 7,
      "l1_layer_disagreement_count": 2,
      "l1_unmatched_reference_edge_count": 5,
      "l1_unmatched_predicted_edge_count": 23,
      "l1_comparable_reference_edge_count": 7,
      "l1_comparable_predicted_edge_count": 25,
      "l1_covered_reference_edge_count": 2,
      "l1_supported_predicted_edge_count": 2,
      "l1_excluded_internal_reference_edge_count": 0,
      "l1_excluded_internal_predicted_edge_count": 0,
      "l1_reference_grouping_node_count": 13,
      "l1_reference_container_edge_count": 7,
      "l1_reference_undirected_edge_count": 14,
      "l1_reference_duplicate_edge_count": 0,
      "l1_reference_layout_edge_count": 0,
      "l1_predicted_grouping_node_count": 0,
      "l1_predicted_container_edge_count": 0,
      "l1_predicted_undirected_edge_count": 0,
      "l1_predicted_duplicate_edge_count": 0,
      "l1_predicted_layout_edge_count": 0,
      "l1_alignment_metric_version": "l1-correspondence-v2",
      "l1_reference_graph_node_count": 46,
      "l1_reference_unanchored_edge_count": 2,
      "l1_reference_included_container_edge_count": 7,
      "l1_predicted_graph_node_count": 14,
      "l1_predicted_unanchored_edge_count": 22,
      "l1_predicted_included_container_edge_count": 0,
      "l1_god_ratio": 0.0
    },
    "edge_audit": {
      "precision": 0.08,
      "recall": 0.2857142857142857,
      "f1": 0.125,
      "reference_edges": [
        [
          "Global::Access Layer",
          "Global::Security Sandbox"
        ],
        [
          "Global::Business Layer",
          "Global::Access Layer"
        ],
        [
          "Global::Frontend Layer",
          "Global::Presentation Layer"
        ],
        [
          "Global::Persistence Layer",
          "Global::Data Layer"
        ],
        [
          "Global::Presentation Layer",
          "Network / Proxy Layer::Nginx Reverse Proxy"
        ],
        [
          "Global::Security Sandbox",
          "Global::Persistence Layer"
        ],
        [
          "Network / Proxy Layer::Nginx Reverse Proxy",
          "Global::Business Layer"
        ]
      ],
      "predicted_edges": [
        [
          "Global::API Gateway & Security Filter",
          "Global::Community Forum Service"
        ],
        [
          "Global::API Gateway & Security Filter",
          "Global::LLM Integration Service"
        ],
        [
          "Global::API Gateway & Security Filter",
          "Global::Problem & Solution Service"
        ],
        [
          "Global::API Gateway & Security Filter",
          "Global::Submission Orchestration Service"
        ],
        [
          "Global::API Gateway & Security Filter",
          "Global::User & Social Management Service"
        ],
        [
          "Global::Community Forum Service",
          "Global::Cache & Task Queue Broker"
        ],
        [
          "Global::Community Forum Service",
          "Global::LLM Integration Service"
        ],
        [
          "Global::Community Forum Service",
          "Global::Relational Database Management System"
        ],
        [
          "Global::Container Orchestration & CI/CD Platform",
          "Global::Isolated Judging Engine"
        ],
        [
          "Global::Isolated Judging Engine",
          "Global::Cache & Task Queue Broker"
        ],
        [
          "Global::Isolated Judging Engine",
          "Global::Object Storage Service"
        ],
        [
          "Global::Isolated Judging Engine",
          "Global::Submission Orchestration Service"
        ],
        [
          "Global::LLM Integration Service",
          "Global::Cache & Task Queue Broker"
        ],
        [
          "Global::LLM Integration Service",
          "Global::Relational Database Management System"
        ],
        [
          "Global::Monitoring & Alerting System",
          "Global::API Gateway & Security Filter"
        ],
        [
          "Global::Monitoring & Alerting System",
          "Global::Relational Database Management System"
        ],
        [
          "Global::Problem & Solution Service",
          "Global::LLM Integration Service"
        ],
        [
          "Global::Problem & Solution Service",
          "Global::Notification & Email Service"
        ],
        [
          "Global::Problem & Solution Service",
          "Global::Object Storage Service"
        ],
        [
          "Global::Problem & Solution Service",
          "Global::Relational Database Management System"
        ],
        [
          "Global::Submission Orchestration Service",
          "Global::Cache & Task Queue Broker"
        ],
        [
          "Global::Submission Orchestration Service",
          "Global::Problem & Solution Service"
        ],
        [
          "Global::Submission Orchestration Service",
          "Global::Relational Database Management System"
        ],
        [
          "Global::User & Social Management Service",
          "Global::Relational Database Management System"
        ],
        [
          "Global::Web Frontend Client",
          "Global::API Gateway & Security Filter"
        ]
      ],
      "covered_reference_edges": [
        [
          "Global::Presentation Layer",
          "Network / Proxy Layer::Nginx Reverse Proxy"
        ],
        [
          "Global::Security Sandbox",
          "Global::Persistence Layer"
        ]
      ],
      "supported_predicted_edges": [
        [
          "Global::Isolated Judging Engine",
          "Global::Cache & Task Queue Broker"
        ],
        [
          "Global::Web Frontend Client",
          "Global::API Gateway & Security Filter"
        ]
      ],
      "unmatched_reference_edges": [
        [
          "Global::Access Layer",
          "Global::Security Sandbox"
        ],
        [
          "Global::Business Layer",
          "Global::Access Layer"
        ],
        [
          "Global::Frontend Layer",
          "Global::Presentation Layer"
        ],
        [
          "Global::Persistence Layer",
          "Global::Data Layer"
        ],
        [
          "Network / Proxy Layer::Nginx Reverse Proxy",
          "Global::Business Layer"
        ]
      ],
      "unmatched_predicted_edges": [
        [
          "Global::API Gateway & Security Filter",
          "Global::Community Forum Service"
        ],
        [
          "Global::API Gateway & Security Filter",
          "Global::LLM Integration Service"
        ],
        [
          "Global::API Gateway & Security Filter",
          "Global::Problem & Solution Service"
        ],
        [
          "Global::API Gateway & Security Filter",
          "Global::Submission Orchestration Service"
        ],
        [
          "Global::API Gateway & Security Filter",
          "Global::User & Social Management Service"
        ],
        [
          "Global::Community Forum Service",
          "Global::Cache & Task Queue Broker"
        ],
        [
          "Global::Community Forum Service",
          "Global::LLM Integration Service"
        ],
        [
          "Global::Community Forum Service",
          "Global::Relational Database Management System"
        ],
        [
          "Global::Container Orchestration & CI/CD Platform",
          "Global::Isolated Judging Engine"
        ],
        [
          "Global::Isolated Judging Engine",
          "Global::Object Storage Service"
        ],
        [
          "Global::Isolated Judging Engine",
          "Global::Submission Orchestration Service"
        ],
        [
          "Global::LLM Integration Service",
          "Global::Cache & Task Queue Broker"
        ],
        [
          "Global::LLM Integration Service",
          "Global::Relational Database Management System"
        ],
        [
          "Global::Monitoring & Alerting System",
          "Global::API Gateway & Security Filter"
        ],
        [
          "Global::Monitoring & Alerting System",
          "Global::Relational Database Management System"
        ],
        [
          "Global::Problem & Solution Service",
          "Global::LLM Integration Service"
        ],
        [
          "Global::Problem & Solution Service",
          "Global::Notification & Email Service"
        ],
        [
          "Global::Problem & Solution Service",
          "Global::Object Storage Service"
        ],
        [
          "Global::Problem & Solution Service",
          "Global::Relational Database Management System"
        ],
        [
          "Global::Submission Orchestration Service",
          "Global::Cache & Task Queue Broker"
        ],
        [
          "Global::Submission Orchestration Service",
          "Global::Problem & Solution Service"
        ],
        [
          "Global::Submission Orchestration Service",
          "Global::Relational Database Management System"
        ],
        [
          "Global::User & Social Management Service",
          "Global::Relational Database Management System"
        ]
      ],
      "internal_reference_edges": [],
      "internal_predicted_edges": [],
      "reference_witnesses": [
        {
          "edge_index": 4,
          "counterpart_index": 24,
          "source_group": 6,
          "target_group": 0
        },
        {
          "edge_index": 5,
          "counterpart_index": 9,
          "source_group": 2,
          "target_group": 1
        }
      ],
      "predicted_witnesses": [
        {
          "edge_index": 9,
          "counterpart_index": 5,
          "source_group": 2,
          "target_group": 1
        },
        {
          "edge_index": 24,
          "counterpart_index": 4,
          "source_group": 6,
          "target_group": 0
        }
      ],
      "reference_endpoint_anchors": {
        "Access Layer::Thread Pool": [],
        "Access Layer::WebFlux": [],
        "Business Layer::Interceptor": [
          0
        ],
        "Business Layer::JWT Authentication": [
          0
        ],
        "Business Layer::LomBok": [],
        "Business Layer::Mybatis Plus": [],
        "Business Layer::SMTP Service": [
          3
        ],
        "Business Layer::Sandbox Management": [
          2
        ],
        "Business Layer::Spring Boot": [],
        "Business Layer::Swagger API": [],
        "Data Layer::Database": [
          1,
          5
        ],
        "Data Layer::Database::MySQL": [
          5
        ],
        "Data Layer::Database::Redis": [
          1
        ],
        "Data Layer::Distributed Storage": [
          4
        ],
        "Data Layer::Distributed Storage::Object Storage Service OSS": [
          4
        ],
        "Data Layer::Distributed Storage::Qiniu Cloud Storage": [
          4
        ],
        "Frontend Layer::ESLint": [],
        "Frontend Layer::TypeScript": [],
        "Frontend Layer::Vue3": [
          6
        ],
        "Frontend Layer::Vuex": [],
        "Frontend Layer::Webpack": [],
        "Frontend Layer::antd-vue": [],
        "Frontend Layer::axios": [
          6
        ],
        "Frontend Layer::vue-router": [
          6
        ],
        "Global::Access Layer": [],
        "Global::Business Layer": [
          0,
          2,
          3
        ],
        "Global::Data Layer": [
          1,
          4,
          5
        ],
        "Global::Frontend Layer": [
          6
        ],
        "Global::Logging / Log Record": [],
        "Global::Network / Proxy Layer": [
          0
        ],
        "Global::Permission / Access Control": [
          0
        ],
        "Global::Persistence Layer": [
          1
        ],
        "Global::Presentation Layer": [
          6
        ],
        "Global::Security Sandbox": [
          2
        ],
        "Network / Proxy Layer::Nginx Reverse Proxy": [
          0
        ],
        "Persistence Layer::Concurrency Control": [],
        "Persistence Layer::Data Caching": [
          1
        ],
        "Persistence Layer::Optimistic Locking": [],
        "Persistence Layer::Transaction Control": [],
        "Presentation Layer::Ajax Interaction: GET POST PUT DELETE": [
          6
        ],
        "Presentation Layer::Routing Control": [
          6
        ],
        "Presentation Layer::Vue Template Rendering Engine": [
          6
        ],
        "Security Sandbox::Docker Singleton Mode": [
          2
        ],
        "Security Sandbox::Docker Singleton Mode::Seccomp: Restrict System Calls": [
          2
        ],
        "Security Sandbox::Docker Singleton Mode::Seccomp: Restrict System Calls::uLimit: Restrict Process Resources": [
          2
        ],
        "Security Sandbox::Docker Singleton Mode::Seccomp: Restrict System Calls::uLimit: Restrict Process Resources::Execute User Code": [
          2
        ]
      },
      "predicted_endpoint_anchors": {
        "Global::API Gateway & Security Filter": [
          0
        ],
        "Global::Cache & Task Queue Broker": [
          1
        ],
        "Global::Community Forum Service": [],
        "Global::Container Orchestration & CI/CD Platform": [],
        "Global::Isolated Judging Engine": [
          2
        ],
        "Global::LLM Integration Service": [],
        "Global::Monitoring & Alerting System": [],
        "Global::Notification & Email Service": [
          3
        ],
        "Global::Object Storage Service": [
          4
        ],
        "Global::Problem & Solution Service": [],
        "Global::Relational Database Management System": [
          5
        ],
        "Global::Submission Orchestration Service": [],
        "Global::User & Social Management Service": [],
        "Global::Web Frontend Client": [
          6
        ]
      },
      "reference_unanchored_edges": [
        [
          "Global::Access Layer",
          "Global::Security Sandbox"
        ],
        [
          "Global::Business Layer",
          "Global::Access Layer"
        ]
      ],
      "predicted_unanchored_edges": [
        [
          "Global::API Gateway & Security Filter",
          "Global::Community Forum Service"
        ],
        [
          "Global::API Gateway & Security Filter",
          "Global::LLM Integration Service"
        ],
        [
          "Global::API Gateway & Security Filter",
          "Global::Problem & Solution Service"
        ],
        [
          "Global::API Gateway & Security Filter",
          "Global::Submission Orchestration Service"
        ],
        [
          "Global::API Gateway & Security Filter",
          "Global::User & Social Management Service"
        ],
        [
          "Global::Community Forum Service",
          "Global::Cache & Task Queue Broker"
        ],
        [
          "Global::Community Forum Service",
          "Global::LLM Integration Service"
        ],
        [
          "Global::Community Forum Service",
          "Global::Relational Database Management System"
        ],
        [
          "Global::Container Orchestration & CI/CD Platform",
          "Global::Isolated Judging Engine"
        ],
        [
          "Global::Isolated Judging Engine",
          "Global::Submission Orchestration Service"
        ],
        [
          "Global::LLM Integration Service",
          "Global::Cache & Task Queue Broker"
        ],
        [
          "Global::LLM Integration Service",
          "Global::Relational Database Management System"
        ],
        [
          "Global::Monitoring & Alerting System",
          "Global::API Gateway & Security Filter"
        ],
        [
          "Global::Monitoring & Alerting System",
          "Global::Relational Database Management System"
        ],
        [
          "Global::Problem & Solution Service",
          "Global::LLM Integration Service"
        ],
        [
          "Global::Problem & Solution Service",
          "Global::Notification & Email Service"
        ],
        [
          "Global::Problem & Solution Service",
          "Global::Object Storage Service"
        ],
        [
          "Global::Problem & Solution Service",
          "Global::Relational Database Management System"
        ],
        [
          "Global::Submission Orchestration Service",
          "Global::Cache & Task Queue Broker"
        ],
        [
          "Global::Submission Orchestration Service",
          "Global::Problem & Solution Service"
        ],
        [
          "Global::Submission Orchestration Service",
          "Global::Relational Database Management System"
        ],
        [
          "Global::User & Social Management Service",
          "Global::Relational Database Management System"
        ]
      ]
    },
    "alignment_source": "judge",
    "alignment_file": "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/fase5/resultados/codex/proyectos/JAVA/deepcode/evidencias_benchmark/l1-d61c99196bb1858c4d652f77b6b030169d653010e8211847c358051b0c8bb92f.json",
    "alignment_provenance": {
      "fingerprint": "0b508576582d0d391a4b0bc93f49305d8b7f2088d287e04ab617f2a4798b1df0",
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
    "alignment_data_sha256": "80bc6d1e0e80b71976c75cff3096f6c0673783140d5533751bb36bf92b4ce9c1"
  },
  "l2": {
    "status": "passed",
    "model": "gpt-6.2-sol",
    "source": "judge",
    "evidence_file": "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/fase5/resultados/codex/proyectos/JAVA/deepcode/evidencias_benchmark/l2-4fb2129f27aeb160b3879580161bcc7e360d33b7fdd112869351dae447501503.json",
    "metrics": {
      "l2_status": "completed",
      "l2_completeness_score": 2,
      "l2_completeness_reasoning": "Faltan las capas de Spring Boot, la separación JudgeHost/JudgeCore y la llamada HTTP de C-005, el aislamiento Docker con límites y seccomp de NFR-005 y NFR-006, y la respuesta de saturación de NFR-014. El diagrama tampoco muestra el proveedor LLM y LangChain4j, los flujos de aprobación y moderación, Nginx, CDN, DNS, el cortafuegos, la copia diaria externa ni la topología de producción. Para calcular asr_coverage se ponderaron por igual 20 grupos de requisitos arquitectónicamente significativos, con 1 punto por cobertura explícita, 0,5 por cobertura parcial y 0 por ausencia. La obtención de casos de prueba desde almacenamiento de objetos recibe 1 punto por FR-008, AD-004 y DR-013. Reciben 0,5 cada uno la arquitectura web por capas y REST, HTTPS externo, autenticación y autorización, aislamiento de ejecución, capacidad de la cola, módulos funcionales y permisos, servicios de datos, integración LLM, correo, observabilidad y despliegue automatizado. Reciben 0 la infraestructura de red y distribución estática, la validación de entradas, la separación e interfaz HTTP del juez, el manejo de fallos y la reutilización de análisis de IA, la protección de datos sensibles y el rollback transaccional, los respaldos, el diseño relacional y los entornos de ejecución. Total de 6,5 sobre 20.",
      "l2_faithfulness_score": 2,
      "l2_faithfulness_reasoning": "FR-008 y NFR-014 sitúan la asignación de hilos, la espera y el rechazo por saturación en JudgeHost. El diagrama introduce un broker compartido, un consumidor y un callback sin respaldo y omite la llamada HTTP prescrita por C-005. C-004 especifica REST entre el cliente y el backend, mientras que el diagrama lo asigna a cinco dependencias internas. Para unsupported_inference_rate se contaron 18 elementos con al menos una decisión material sin respaldo entre 39 elementos, incluidos 14 componentes y 25 flechas. Los tres componentes son el gateway como componente diferenciado del backend, el broker combinado con la caché y el orquestador de envíos separado. Las 15 flechas son las cinco REST internas, el uso específico de caché por Foro e IA, el evento Foro–IA, la publicación y el consumo de la cola del broker, el callback del juez, la gestión directa del juez por la plataforma de orquestación, los RPC Problemas–IA y Envíos–Problemas, y el evento Problemas–Notificaciones. Las omisiones se evaluaron en completitud.",
      "l2_architectural_rationality_score": 2,
      "l2_architectural_rationality_reasoning": "La responsabilidad de admisión del juez queda repartida entre el orquestador de envíos, el broker y un motor opaco. Ese reparto impide localizar la asignación de hilos, el rechazo por saturación y el límite de ejecución exigidos por FR-008, FR-009 y NFR-014. El filtro aparece junto al gateway, sin una frontera de backend que permita verificar el control previo a la capa de negocio de NFR-003. La monitorización del gateway y de la base de datos deja sin modelar las métricas de infraestructura y los umbrales de NFR-015 y NFR-016. La separación de dominios y de tipos de almacenamiento aporta estructura, pero el diagrama mezcla dependencias de ejecución con operaciones de despliegue en una misma vista plana.",
      "l2_traceability_score": 1,
      "l2_traceability_reasoning": "Ningún componente ni relación cita un ID o un vínculo de evidencia verificable. La flecha del juez al almacenamiento de objetos puede vincularse por inspección con FR-008 y DR-013, y el HTTPS del cliente con NFR-001. Las etiquetas «rpc», «event» y «callback» carecen de respaldo identificable, y la ruta broker–juez resulta incongruente con la asignación de responsabilidades de FR-008 y con la interfaz de C-005.",
      "l2_readability_score": 3,
      "l2_readability_reasoning": "Los nombres descriptivos y las flechas dirigidas permiten reconocer los dominios principales. La vista plana dificulta seguir el flujo cliente–backend–juez y distinguir las capas de la sección 2 de las fronteras de despliegue. «Cache & Task Queue Broker» combina responsabilidades distintas en una sola caja, «Isolated Judging Engine» oculta la separación de C-005 y etiquetas como «event» o «rpc» dejan ambiguo qué se intercambia. Las conexiones de negocio, monitorización y despliegue usan la misma notación.",
      "l2_asr_coverage": 0.325,
      "l2_unsupported_inference_rate": 0.461538,
      "l2_raw_json": "{\"scores\": {\"completeness\": {\"score\": 2, \"reasoning\": \"Faltan las capas de Spring Boot, la separación JudgeHost/JudgeCore y la llamada HTTP de C-005, el aislamiento Docker con límites y seccomp de NFR-005 y NFR-006, y la respuesta de saturación de NFR-014. El diagrama tampoco muestra el proveedor LLM y LangChain4j, los flujos de aprobación y moderación, Nginx, CDN, DNS, el cortafuegos, la copia diaria externa ni la topología de producción. Para calcular asr_coverage se ponderaron por igual 20 grupos de requisitos arquitectónicamente significativos, con 1 punto por cobertura explícita, 0,5 por cobertura parcial y 0 por ausencia. La obtención de casos de prueba desde almacenamiento de objetos recibe 1 punto por FR-008, AD-004 y DR-013. Reciben 0,5 cada uno la arquitectura web por capas y REST, HTTPS externo, autenticación y autorización, aislamiento de ejecución, capacidad de la cola, módulos funcionales y permisos, servicios de datos, integración LLM, correo, observabilidad y despliegue automatizado. Reciben 0 la infraestructura de red y distribución estática, la validación de entradas, la separación e interfaz HTTP del juez, el manejo de fallos y la reutilización de análisis de IA, la protección de datos sensibles y el rollback transaccional, los respaldos, el diseño relacional y los entornos de ejecución. Total de 6,5 sobre 20.\"}, \"faithfulness\": {\"score\": 2, \"reasoning\": \"FR-008 y NFR-014 sitúan la asignación de hilos, la espera y el rechazo por saturación en JudgeHost. El diagrama introduce un broker compartido, un consumidor y un callback sin respaldo y omite la llamada HTTP prescrita por C-005. C-004 especifica REST entre el cliente y el backend, mientras que el diagrama lo asigna a cinco dependencias internas. Para unsupported_inference_rate se contaron 18 elementos con al menos una decisión material sin respaldo entre 39 elementos, incluidos 14 componentes y 25 flechas. Los tres componentes son el gateway como componente diferenciado del backend, el broker combinado con la caché y el orquestador de envíos separado. Las 15 flechas son las cinco REST internas, el uso específico de caché por Foro e IA, el evento Foro–IA, la publicación y el consumo de la cola del broker, el callback del juez, la gestión directa del juez por la plataforma de orquestación, los RPC Problemas–IA y Envíos–Problemas, y el evento Problemas–Notificaciones. Las omisiones se evaluaron en completitud.\"}, \"architectural_rationality\": {\"score\": 2, \"reasoning\": \"La responsabilidad de admisión del juez queda repartida entre el orquestador de envíos, el broker y un motor opaco. Ese reparto impide localizar la asignación de hilos, el rechazo por saturación y el límite de ejecución exigidos por FR-008, FR-009 y NFR-014. El filtro aparece junto al gateway, sin una frontera de backend que permita verificar el control previo a la capa de negocio de NFR-003. La monitorización del gateway y de la base de datos deja sin modelar las métricas de infraestructura y los umbrales de NFR-015 y NFR-016. La separación de dominios y de tipos de almacenamiento aporta estructura, pero el diagrama mezcla dependencias de ejecución con operaciones de despliegue en una misma vista plana.\"}, \"traceability\": {\"score\": 1, \"reasoning\": \"Ningún componente ni relación cita un ID o un vínculo de evidencia verificable. La flecha del juez al almacenamiento de objetos puede vincularse por inspección con FR-008 y DR-013, y el HTTPS del cliente con NFR-001. Las etiquetas «rpc», «event» y «callback» carecen de respaldo identificable, y la ruta broker–juez resulta incongruente con la asignación de responsabilidades de FR-008 y con la interfaz de C-005.\"}, \"readability\": {\"score\": 3, \"reasoning\": \"Los nombres descriptivos y las flechas dirigidas permiten reconocer los dominios principales. La vista plana dificulta seguir el flujo cliente–backend–juez y distinguir las capas de la sección 2 de las fronteras de despliegue. «Cache & Task Queue Broker» combina responsabilidades distintas en una sola caja, «Isolated Judging Engine» oculta la separación de C-005 y etiquetas como «event» o «rpc» dejan ambiguo qué se intercambia. Las conexiones de negocio, monitorización y despliegue usan la misma notación.\"}}, \"metrics\": {\"asr_coverage\": 0.325, \"unsupported_inference_rate\": 0.461538}}",
      "l2_raw_response": "{\n  \"scores\": {\n    \"completeness\": {\n      \"score\": 2,\n      \"reasoning\": \"Faltan las capas de Spring Boot, la separación JudgeHost/JudgeCore y la llamada HTTP de C-005, el aislamiento Docker con límites y seccomp de NFR-005 y NFR-006, y la respuesta de saturación de NFR-014. El diagrama tampoco muestra el proveedor LLM y LangChain4j, los flujos de aprobación y moderación, Nginx, CDN, DNS, el cortafuegos, la copia diaria externa ni la topología de producción. Para calcular asr_coverage se ponderaron por igual 20 grupos de requisitos arquitectónicamente significativos, con 1 punto por cobertura explícita, 0,5 por cobertura parcial y 0 por ausencia. La obtención de casos de prueba desde almacenamiento de objetos recibe 1 punto por FR-008, AD-004 y DR-013. Reciben 0,5 cada uno la arquitectura web por capas y REST, HTTPS externo, autenticación y autorización, aislamiento de ejecución, capacidad de la cola, módulos funcionales y permisos, servicios de datos, integración LLM, correo, observabilidad y despliegue automatizado. Reciben 0 la infraestructura de red y distribución estática, la validación de entradas, la separación e interfaz HTTP del juez, el manejo de fallos y la reutilización de análisis de IA, la protección de datos sensibles y el rollback transaccional, los respaldos, el diseño relacional y los entornos de ejecución. Total de 6,5 sobre 20.\"\n    },\n    \"faithfulness\": {\n      \"score\": 2,\n      \"reasoning\": \"FR-008 y NFR-014 sitúan la asignación de hilos, la espera y el rechazo por saturación en JudgeHost. El diagrama introduce un broker compartido, un consumidor y un callback sin respaldo y omite la llamada HTTP prescrita por C-005. C-004 especifica REST entre el cliente y el backend, mientras que el diagrama lo asigna a cinco dependencias internas. Para unsupported_inference_rate se contaron 18 elementos con al menos una decisión material sin respaldo entre 39 elementos, incluidos 14 componentes y 25 flechas. Los tres componentes son el gateway como componente diferenciado del backend, el broker combinado con la caché y el orquestador de envíos separado. Las 15 flechas son las cinco REST internas, el uso específico de caché por Foro e IA, el evento Foro–IA, la publicación y el consumo de la cola del broker, el callback del juez, la gestión directa del juez por la plataforma de orquestación, los RPC Problemas–IA y Envíos–Problemas, y el evento Problemas–Notificaciones. Las omisiones se evaluaron en completitud.\"\n    },\n    \"architectural_rationality\": {\n      \"score\": 2,\n      \"reasoning\": \"La responsabilidad de admisión del juez queda repartida entre el orquestador de envíos, el broker y un motor opaco. Ese reparto impide localizar la asignación de hilos, el rechazo por saturación y el límite de ejecución exigidos por FR-008, FR-009 y NFR-014. El filtro aparece junto al gateway, sin una frontera de backend que permita verificar el control previo a la capa de negocio de NFR-003. La monitorización del gateway y de la base de datos deja sin modelar las métricas de infraestructura y los umbrales de NFR-015 y NFR-016. La separación de dominios y de tipos de almacenamiento aporta estructura, pero el diagrama mezcla dependencias de ejecución con operaciones de despliegue en una misma vista plana.\"\n    },\n    \"traceability\": {\n      \"score\": 1,\n      \"reasoning\": \"Ningún componente ni relación cita un ID o un vínculo de evidencia verificable. La flecha del juez al almacenamiento de objetos puede vincularse por inspección con FR-008 y DR-013, y el HTTPS del cliente con NFR-001. Las etiquetas «rpc», «event» y «callback» carecen de respaldo identificable, y la ruta broker–juez resulta incongruente con la asignación de responsabilidades de FR-008 y con la interfaz de C-005.\"\n    },\n    \"readability\": {\n      \"score\": 3,\n      \"reasoning\": \"Los nombres descriptivos y las flechas dirigidas permiten reconocer los dominios principales. La vista plana dificulta seguir el flujo cliente–backend–juez y distinguir las capas de la sección 2 de las fronteras de despliegue. «Cache & Task Queue Broker» combina responsabilidades distintas en una sola caja, «Isolated Judging Engine» oculta la separación de C-005 y etiquetas como «event» o «rpc» dejan ambiguo qué se intercambia. Las conexiones de negocio, monitorización y despliegue usan la misma notación.\"\n    }\n  },\n  \"metrics\": {\n    \"asr_coverage\": 0.325,\n    \"unsupported_inference_rate\": 0.461538\n  }\n}",
      "l2_normalized_json": "{\"scores\": {\"completeness\": {\"score\": 2, \"reasoning\": \"Faltan las capas de Spring Boot, la separación JudgeHost/JudgeCore y la llamada HTTP de C-005, el aislamiento Docker con límites y seccomp de NFR-005 y NFR-006, y la respuesta de saturación de NFR-014. El diagrama tampoco muestra el proveedor LLM y LangChain4j, los flujos de aprobación y moderación, Nginx, CDN, DNS, el cortafuegos, la copia diaria externa ni la topología de producción. Para calcular asr_coverage se ponderaron por igual 20 grupos de requisitos arquitectónicamente significativos, con 1 punto por cobertura explícita, 0,5 por cobertura parcial y 0 por ausencia. La obtención de casos de prueba desde almacenamiento de objetos recibe 1 punto por FR-008, AD-004 y DR-013. Reciben 0,5 cada uno la arquitectura web por capas y REST, HTTPS externo, autenticación y autorización, aislamiento de ejecución, capacidad de la cola, módulos funcionales y permisos, servicios de datos, integración LLM, correo, observabilidad y despliegue automatizado. Reciben 0 la infraestructura de red y distribución estática, la validación de entradas, la separación e interfaz HTTP del juez, el manejo de fallos y la reutilización de análisis de IA, la protección de datos sensibles y el rollback transaccional, los respaldos, el diseño relacional y los entornos de ejecución. Total de 6,5 sobre 20.\"}, \"faithfulness\": {\"score\": 2, \"reasoning\": \"FR-008 y NFR-014 sitúan la asignación de hilos, la espera y el rechazo por saturación en JudgeHost. El diagrama introduce un broker compartido, un consumidor y un callback sin respaldo y omite la llamada HTTP prescrita por C-005. C-004 especifica REST entre el cliente y el backend, mientras que el diagrama lo asigna a cinco dependencias internas. Para unsupported_inference_rate se contaron 18 elementos con al menos una decisión material sin respaldo entre 39 elementos, incluidos 14 componentes y 25 flechas. Los tres componentes son el gateway como componente diferenciado del backend, el broker combinado con la caché y el orquestador de envíos separado. Las 15 flechas son las cinco REST internas, el uso específico de caché por Foro e IA, el evento Foro–IA, la publicación y el consumo de la cola del broker, el callback del juez, la gestión directa del juez por la plataforma de orquestación, los RPC Problemas–IA y Envíos–Problemas, y el evento Problemas–Notificaciones. Las omisiones se evaluaron en completitud.\"}, \"architectural_rationality\": {\"score\": 2, \"reasoning\": \"La responsabilidad de admisión del juez queda repartida entre el orquestador de envíos, el broker y un motor opaco. Ese reparto impide localizar la asignación de hilos, el rechazo por saturación y el límite de ejecución exigidos por FR-008, FR-009 y NFR-014. El filtro aparece junto al gateway, sin una frontera de backend que permita verificar el control previo a la capa de negocio de NFR-003. La monitorización del gateway y de la base de datos deja sin modelar las métricas de infraestructura y los umbrales de NFR-015 y NFR-016. La separación de dominios y de tipos de almacenamiento aporta estructura, pero el diagrama mezcla dependencias de ejecución con operaciones de despliegue en una misma vista plana.\"}, \"traceability\": {\"score\": 1, \"reasoning\": \"Ningún componente ni relación cita un ID o un vínculo de evidencia verificable. La flecha del juez al almacenamiento de objetos puede vincularse por inspección con FR-008 y DR-013, y el HTTPS del cliente con NFR-001. Las etiquetas «rpc», «event» y «callback» carecen de respaldo identificable, y la ruta broker–juez resulta incongruente con la asignación de responsabilidades de FR-008 y con la interfaz de C-005.\"}, \"readability\": {\"score\": 3, \"reasoning\": \"Los nombres descriptivos y las flechas dirigidas permiten reconocer los dominios principales. La vista plana dificulta seguir el flujo cliente–backend–juez y distinguir las capas de la sección 2 de las fronteras de despliegue. «Cache & Task Queue Broker» combina responsabilidades distintas en una sola caja, «Isolated Judging Engine» oculta la separación de C-005 y etiquetas como «event» o «rpc» dejan ambiguo qué se intercambia. Las conexiones de negocio, monitorización y despliegue usan la misma notación.\"}}, \"metrics\": {\"asr_coverage\": 0.325, \"unsupported_inference_rate\": 0.461538}}",
      "l2_format_repaired": false,
      "l2_error": null,
      "l2_requirement_coverage": 0.6363636363636364,
      "l2_requirement_coverage_percent": 63.63636363636363,
      "l2_requirement_coverage_status": "completed",
      "l2_requirement_coverage_error": null,
      "l2_requirement_coverage_version": "reqcov-main-responsibility-v1",
      "l2_requirement_count": 22,
      "l2_covered_requirement_count": 14,
      "l2_requirement_assessments_json": "[{\"req_id\": \"deepcode-R001\", \"main_responsibility\": \"Authenticated account access and profile management\", \"covered\": 1, \"evidence\": [\"component \\\"API Gateway & Security Filter\\\" as CMPAPIGATEWAY\", \"component \\\"User & Social Management Service\\\" as CMPUSERSERVICE\", \"CMPAPIGATEWAY --> CMPUSERSERVICE : rest\"], \"reason\": \"The user management service provides an identifiable account and profile responsibility behind the gateway's security filter.\"}, {\"req_id\": \"deepcode-R002\", \"main_responsibility\": \"Administrator control of user status and permissions\", \"covered\": 0, \"evidence\": [\"component \\\"User & Social Management Service\\\" as CMPUSERSERVICE\"], \"reason\": \"The general user service has no identifiable administrative interface or assigned responsibility for managing account restrictions and permissions.\"}, {\"req_id\": \"deepcode-R003\", \"main_responsibility\": \"Browse problems and provide authenticated access to solutions and submission records\", \"covered\": 1, \"evidence\": [\"component \\\"API Gateway & Security Filter\\\" as CMPAPIGATEWAY\", \"component \\\"Problem & Solution Service\\\" as CMPPROBLEMSERVICE\", \"CMPAPIGATEWAY --> CMPPROBLEMSERVICE : rest\", \"CMPAPIGATEWAY --> CMPSUBMISSIONSERVICE : rest\", \"CMPSUBMISSIONSERVICE --> CMPRELATIONALDB : sql\"], \"reason\": \"The gateway provides a security-filtered access path to the problem and solution service and to the submission service with its record store.\"}, {\"req_id\": \"deepcode-R004-A\", \"main_responsibility\": \"Manage problem uploads through administrator review and disposition\", \"covered\": 0, \"evidence\": [\"CMPPROBLEMSERVICE --> CMPOBJECTSTORAGE : storage-api\", \"CMPPROBLEMSERVICE --> CMPNOTIFICATIONSERVICE : event\"], \"reason\": \"The problem service can use storage and send notification events, but the view does not identify a pending review workflow or an administrative review responsibility.\"}, {\"req_id\": \"deepcode-R004-B\", \"main_responsibility\": \"Manage edits and controlled deletion of problems and related content\", \"covered\": 1, \"evidence\": [\"component \\\"Problem & Solution Service\\\" as CMPPROBLEMSERVICE\", \"component \\\"API Gateway & Security Filter\\\" as CMPAPIGATEWAY\", \"CMPAPIGATEWAY --> CMPPROBLEMSERVICE : rest\", \"CMPPROBLEMSERVICE --> CMPRELATIONALDB : sql\", \"CMPSUBMISSIONSERVICE --> CMPPROBLEMSERVICE : rpc\"], \"reason\": \"The problem and solution service owns persisted domain content behind a security filter and has an interface with the submission service.\"}, {\"req_id\": \"deepcode-R005-A\", \"main_responsibility\": \"Accept and persist code submissions and coordinate queued judging\", \"covered\": 1, \"evidence\": [\"component \\\"Isolated Judging Engine\\\" as CMPJUDGINGENGINE\", \"component \\\"Submission Orchestration Service\\\" as CMPSUBMISSIONSERVICE\", \"CMPSUBMISSIONSERVICE --> CMPPROBLEMSERVICE : rpc\", \"CMPSUBMISSIONSERVICE --> CMPRELATIONALDB : sql\", \"CMPSUBMISSIONSERVICE --> CMPCACHEBROKER : queue\", \"CMPJUDGINGENGINE --> CMPCACHEBROKER : queue-consumer\", \"CMPJUDGINGENGINE --> CMPOBJECTSTORAGE : storage-api\", \"CMPJUDGINGENGINE --> CMPSUBMISSIONSERVICE : callback\"], \"reason\": \"The submission service can consult the problem service, persist records, and queue work for a judging engine that can access stored test files and return results.\"}, {\"req_id\": \"deepcode-R005-B\", \"main_responsibility\": \"Isolate submitted code and constrain its execution\", \"covered\": 1, \"evidence\": [\"component \\\"Isolated Judging Engine\\\" as CMPJUDGINGENGINE\", \"CMPORCHESTRATIONPLATFORM --> CMPJUDGINGENGINE : container-management\"], \"reason\": \"Code execution is assigned to an explicitly isolated judging engine under container management.\"}, {\"req_id\": \"deepcode-R006\", \"main_responsibility\": \"Provide forum browsing, participation, and content management\", \"covered\": 1, \"evidence\": [\"component \\\"Community Forum Service\\\" as CMPFORUMSERVICE\", \"CMPAPIGATEWAY --> CMPFORUMSERVICE : rest\", \"CMPFORUMSERVICE --> CMPRELATIONALDB : sql\"], \"reason\": \"The dedicated forum service represents community browsing and participation and has API access and persistent storage.\"}, {\"req_id\": \"deepcode-R007-A\", \"main_responsibility\": \"Recommend problems with an LLM using learning history and a beginner fallback\", \"covered\": 0, \"evidence\": [\"CMPPROBLEMSERVICE --> CMPLLMINTEGRATIONSERVICE : rpc\"], \"reason\": \"The RPC establishes a problem-related LLM call, but no element identifies recommendation or connects it to the user's learning history.\"}, {\"req_id\": \"deepcode-R007-B\", \"main_responsibility\": \"Generate LLM analyses and code explanations and reuse stored results\", \"covered\": 1, \"evidence\": [\"CMPPROBLEMSERVICE --> CMPLLMINTEGRATIONSERVICE : rpc\", \"CMPAPIGATEWAY --> CMPLLMINTEGRATIONSERVICE : rest\", \"CMPLLMINTEGRATIONSERVICE --> CMPRELATIONALDB : sql\", \"CMPLLMINTEGRATIONSERVICE --> CMPCACHEBROKER : cache\"], \"reason\": \"The problem service can invoke the LLM service, which is exposed through the API and has database and cache access to support retaining and retrieving results.\"}, {\"req_id\": \"deepcode-R007-C\", \"main_responsibility\": \"Provide LLM-generated problem review suggestions to administrators\", \"covered\": 0, \"evidence\": [\"CMPPROBLEMSERVICE --> CMPLLMINTEGRATIONSERVICE : rpc\"], \"reason\": \"The problem-to-LLM call has no review-specific role or identifiable administrative entry point.\"}, {\"req_id\": \"deepcode-R007-D\", \"main_responsibility\": \"Generate and publish LLM replies triggered by forum mentions\", \"covered\": 1, \"evidence\": [\"component \\\"Community Forum Service\\\" as CMPFORUMSERVICE\", \"component \\\"LLM Integration Service\\\" as CMPLLMINTEGRATIONSERVICE\", \"CMPFORUMSERVICE --> CMPLLMINTEGRATIONSERVICE : event\"], \"reason\": \"The event connection from the forum service to the LLM service represents forum-triggered AI processing.\"}, {\"req_id\": \"deepcode-R009-A\", \"main_responsibility\": \"Persist business records and files and cache temporary or frequently accessed data\", \"covered\": 1, \"evidence\": [\"CMPPROBLEMSERVICE --> CMPRELATIONALDB : sql\", \"CMPPROBLEMSERVICE --> CMPOBJECTSTORAGE : storage-api\", \"CMPFORUMSERVICE --> CMPCACHEBROKER : cache\"], \"reason\": \"The view assigns record persistence, file storage, and caching to distinct services with explicit usage relations.\"}, {\"req_id\": \"deepcode-R009-B\", \"main_responsibility\": \"Protect stored passwords and sensitive information from plaintext exposure\", \"covered\": 0, \"evidence\": [], \"reason\": \"The view identifies no hashing, encryption, or secure storage responsibility for sensitive data.\"}, {\"req_id\": \"deepcode-R009-C\", \"main_responsibility\": \"Preserve consistency across related records and roll back failed database operations\", \"covered\": 0, \"evidence\": [\"component \\\"Relational Database Management System\\\" as CMPRELATIONALDB\"], \"reason\": \"The database is shown without transaction boundaries, rollback handling, or constraints on related records.\"}, {\"req_id\": \"deepcode-R010-A\", \"main_responsibility\": \"Collect operational metrics and trigger alerts\", \"covered\": 1, \"evidence\": [\"component \\\"Monitoring & Alerting System\\\" as CMPMONITORINGALERTING\", \"CMPMONITORINGALERTING --> CMPAPIGATEWAY : metrics\", \"CMPMONITORINGALERTING --> CMPRELATIONALDB : metrics\"], \"reason\": \"An explicit monitoring and alerting system collects metrics from the API gateway and database.\"}, {\"req_id\": \"deepcode-R010-B\", \"main_responsibility\": \"Back up the database and retain copies offsite\", \"covered\": 0, \"evidence\": [], \"reason\": \"The view identifies no database backup process or offsite backup destination.\"}, {\"req_id\": \"deepcode-R011\", \"main_responsibility\": \"Automate builds and manage container deployment, scaling, and rollback\", \"covered\": 1, \"evidence\": [\"component \\\"Container Orchestration & CI/CD Platform\\\" as CMPORCHESTRATIONPLATFORM\", \"CMPORCHESTRATIONPLATFORM --> CMPJUDGINGENGINE : container-management\"], \"reason\": \"The platform explicitly combines CI/CD with container orchestration and is assigned container management for the judging engine.\"}, {\"req_id\": \"deepcode-R012\", \"main_responsibility\": \"Filter untrusted input and limit external network exposure\", \"covered\": 1, \"evidence\": [\"component \\\"API Gateway & Security Filter\\\" as CMPAPIGATEWAY\", \"CMPWEBCLIENT --> CMPAPIGATEWAY : https\", \"CMPAPIGATEWAY --> CMPFORUMSERVICE : rest\", \"CMPAPIGATEWAY --> CMPPROBLEMSERVICE : rest\"], \"reason\": \"The security filter provides a centralized request-screening point, and client access to the depicted back-end services is routed through the gateway.\"}, {\"req_id\": \"deepcode-R013\", \"main_responsibility\": \"Support HTML5-compatible mainstream browsers\", \"covered\": 0, \"evidence\": [\"component \\\"Web Frontend Client\\\" as CMPWEBCLIENT\"], \"reason\": \"The client is identified as web-based, with no HTML5 or browser compatibility declaration.\"}, {\"req_id\": \"deepcode-R016\", \"main_responsibility\": \"Persist user-follow relationships and their follow dates\", \"covered\": 1, \"evidence\": [\"component \\\"User & Social Management Service\\\" as CMPUSERSERVICE\", \"CMPUSERSERVICE --> CMPRELATIONALDB : sql\"], \"reason\": \"The user service has an explicit social management role and a relational database connection, representing persistence of user relationships.\"}, {\"req_id\": \"deepcode-R021\", \"main_responsibility\": \"Provide backend email delivery through SMTP\", \"covered\": 1, \"evidence\": [\"component \\\"Notification & Email Service\\\" as CMPNOTIFICATIONSERVICE\", \"CMPPROBLEMSERVICE --> CMPNOTIFICATIONSERVICE : event\"], \"reason\": \"A dedicated email service receives backend events, representing email delivery while leaving the transport protocol unspecified.\"}]",
      "l2_requirement_coverage_raw_response": "{\n  \"requirement_assessments\": [\n    {\n      \"req_id\": \"deepcode-R001\",\n      \"main_responsibility\": \"Authenticated account access and profile management\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"API Gateway & Security Filter\\\" as CMPAPIGATEWAY\",\n        \"component \\\"User & Social Management Service\\\" as CMPUSERSERVICE\",\n        \"CMPAPIGATEWAY --> CMPUSERSERVICE : rest\"\n      ],\n      \"reason\": \"The user management service provides an identifiable account and profile responsibility behind the gateway's security filter.\"\n    },\n    {\n      \"req_id\": \"deepcode-R002\",\n      \"main_responsibility\": \"Administrator control of user status and permissions\",\n      \"covered\": 0,\n      \"evidence\": [\n        \"component \\\"User & Social Management Service\\\" as CMPUSERSERVICE\"\n      ],\n      \"reason\": \"The general user service has no identifiable administrative interface or assigned responsibility for managing account restrictions and permissions.\"\n    },\n    {\n      \"req_id\": \"deepcode-R003\",\n      \"main_responsibility\": \"Browse problems and provide authenticated access to solutions and submission records\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"API Gateway & Security Filter\\\" as CMPAPIGATEWAY\",\n        \"component \\\"Problem & Solution Service\\\" as CMPPROBLEMSERVICE\",\n        \"CMPAPIGATEWAY --> CMPPROBLEMSERVICE : rest\",\n        \"CMPAPIGATEWAY --> CMPSUBMISSIONSERVICE : rest\",\n        \"CMPSUBMISSIONSERVICE --> CMPRELATIONALDB : sql\"\n      ],\n      \"reason\": \"The gateway provides a security-filtered access path to the problem and solution service and to the submission service with its record store.\"\n    },\n    {\n      \"req_id\": \"deepcode-R004-A\",\n      \"main_responsibility\": \"Manage problem uploads through administrator review and disposition\",\n      \"covered\": 0,\n      \"evidence\": [\n        \"CMPPROBLEMSERVICE --> CMPOBJECTSTORAGE : storage-api\",\n        \"CMPPROBLEMSERVICE --> CMPNOTIFICATIONSERVICE : event\"\n      ],\n      \"reason\": \"The problem service can use storage and send notification events, but the view does not identify a pending review workflow or an administrative review responsibility.\"\n    },\n    {\n      \"req_id\": \"deepcode-R004-B\",\n      \"main_responsibility\": \"Manage edits and controlled deletion of problems and related content\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"Problem & Solution Service\\\" as CMPPROBLEMSERVICE\",\n        \"component \\\"API Gateway & Security Filter\\\" as CMPAPIGATEWAY\",\n        \"CMPAPIGATEWAY --> CMPPROBLEMSERVICE : rest\",\n        \"CMPPROBLEMSERVICE --> CMPRELATIONALDB : sql\",\n        \"CMPSUBMISSIONSERVICE --> CMPPROBLEMSERVICE : rpc\"\n      ],\n      \"reason\": \"The problem and solution service owns persisted domain content behind a security filter and has an interface with the submission service.\"\n    },\n    {\n      \"req_id\": \"deepcode-R005-A\",\n      \"main_responsibility\": \"Accept and persist code submissions and coordinate queued judging\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"Isolated Judging Engine\\\" as CMPJUDGINGENGINE\",\n        \"component \\\"Submission Orchestration Service\\\" as CMPSUBMISSIONSERVICE\",\n        \"CMPSUBMISSIONSERVICE --> CMPPROBLEMSERVICE : rpc\",\n        \"CMPSUBMISSIONSERVICE --> CMPRELATIONALDB : sql\",\n        \"CMPSUBMISSIONSERVICE --> CMPCACHEBROKER : queue\",\n        \"CMPJUDGINGENGINE --> CMPCACHEBROKER : queue-consumer\",\n        \"CMPJUDGINGENGINE --> CMPOBJECTSTORAGE : storage-api\",\n        \"CMPJUDGINGENGINE --> CMPSUBMISSIONSERVICE : callback\"\n      ],\n      \"reason\": \"The submission service can consult the problem service, persist records, and queue work for a judging engine that can access stored test files and return results.\"\n    },\n    {\n      \"req_id\": \"deepcode-R005-B\",\n      \"main_responsibility\": \"Isolate submitted code and constrain its execution\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"Isolated Judging Engine\\\" as CMPJUDGINGENGINE\",\n        \"CMPORCHESTRATIONPLATFORM --> CMPJUDGINGENGINE : container-management\"\n      ],\n      \"reason\": \"Code execution is assigned to an explicitly isolated judging engine under container management.\"\n    },\n    {\n      \"req_id\": \"deepcode-R006\",\n      \"main_responsibility\": \"Provide forum browsing, participation, and content management\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"Community Forum Service\\\" as CMPFORUMSERVICE\",\n        \"CMPAPIGATEWAY --> CMPFORUMSERVICE : rest\",\n        \"CMPFORUMSERVICE --> CMPRELATIONALDB : sql\"\n      ],\n      \"reason\": \"The dedicated forum service represents community browsing and participation and has API access and persistent storage.\"\n    },\n    {\n      \"req_id\": \"deepcode-R007-A\",\n      \"main_responsibility\": \"Recommend problems with an LLM using learning history and a beginner fallback\",\n      \"covered\": 0,\n      \"evidence\": [\n        \"CMPPROBLEMSERVICE --> CMPLLMINTEGRATIONSERVICE : rpc\"\n      ],\n      \"reason\": \"The RPC establishes a problem-related LLM call, but no element identifies recommendation or connects it to the user's learning history.\"\n    },\n    {\n      \"req_id\": \"deepcode-R007-B\",\n      \"main_responsibility\": \"Generate LLM analyses and code explanations and reuse stored results\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"CMPPROBLEMSERVICE --> CMPLLMINTEGRATIONSERVICE : rpc\",\n        \"CMPAPIGATEWAY --> CMPLLMINTEGRATIONSERVICE : rest\",\n        \"CMPLLMINTEGRATIONSERVICE --> CMPRELATIONALDB : sql\",\n        \"CMPLLMINTEGRATIONSERVICE --> CMPCACHEBROKER : cache\"\n      ],\n      \"reason\": \"The problem service can invoke the LLM service, which is exposed through the API and has database and cache access to support retaining and retrieving results.\"\n    },\n    {\n      \"req_id\": \"deepcode-R007-C\",\n      \"main_responsibility\": \"Provide LLM-generated problem review suggestions to administrators\",\n      \"covered\": 0,\n      \"evidence\": [\n        \"CMPPROBLEMSERVICE --> CMPLLMINTEGRATIONSERVICE : rpc\"\n      ],\n      \"reason\": \"The problem-to-LLM call has no review-specific role or identifiable administrative entry point.\"\n    },\n    {\n      \"req_id\": \"deepcode-R007-D\",\n      \"main_responsibility\": \"Generate and publish LLM replies triggered by forum mentions\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"Community Forum Service\\\" as CMPFORUMSERVICE\",\n        \"component \\\"LLM Integration Service\\\" as CMPLLMINTEGRATIONSERVICE\",\n        \"CMPFORUMSERVICE --> CMPLLMINTEGRATIONSERVICE : event\"\n      ],\n      \"reason\": \"The event connection from the forum service to the LLM service represents forum-triggered AI processing.\"\n    },\n    {\n      \"req_id\": \"deepcode-R009-A\",\n      \"main_responsibility\": \"Persist business records and files and cache temporary or frequently accessed data\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"CMPPROBLEMSERVICE --> CMPRELATIONALDB : sql\",\n        \"CMPPROBLEMSERVICE --> CMPOBJECTSTORAGE : storage-api\",\n        \"CMPFORUMSERVICE --> CMPCACHEBROKER : cache\"\n      ],\n      \"reason\": \"The view assigns record persistence, file storage, and caching to distinct services with explicit usage relations.\"\n    },\n    {\n      \"req_id\": \"deepcode-R009-B\",\n      \"main_responsibility\": \"Protect stored passwords and sensitive information from plaintext exposure\",\n      \"covered\": 0,\n      \"evidence\": [],\n      \"reason\": \"The view identifies no hashing, encryption, or secure storage responsibility for sensitive data.\"\n    },\n    {\n      \"req_id\": \"deepcode-R009-C\",\n      \"main_responsibility\": \"Preserve consistency across related records and roll back failed database operations\",\n      \"covered\": 0,\n      \"evidence\": [\n        \"component \\\"Relational Database Management System\\\" as CMPRELATIONALDB\"\n      ],\n      \"reason\": \"The database is shown without transaction boundaries, rollback handling, or constraints on related records.\"\n    },\n    {\n      \"req_id\": \"deepcode-R010-A\",\n      \"main_responsibility\": \"Collect operational metrics and trigger alerts\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"Monitoring & Alerting System\\\" as CMPMONITORINGALERTING\",\n        \"CMPMONITORINGALERTING --> CMPAPIGATEWAY : metrics\",\n        \"CMPMONITORINGALERTING --> CMPRELATIONALDB : metrics\"\n      ],\n      \"reason\": \"An explicit monitoring and alerting system collects metrics from the API gateway and database.\"\n    },\n    {\n      \"req_id\": \"deepcode-R010-B\",\n      \"main_responsibility\": \"Back up the database and retain copies offsite\",\n      \"covered\": 0,\n      \"evidence\": [],\n      \"reason\": \"The view identifies no database backup process or offsite backup destination.\"\n    },\n    {\n      \"req_id\": \"deepcode-R011\",\n      \"main_responsibility\": \"Automate builds and manage container deployment, scaling, and rollback\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"Container Orchestration & CI/CD Platform\\\" as CMPORCHESTRATIONPLATFORM\",\n        \"CMPORCHESTRATIONPLATFORM --> CMPJUDGINGENGINE : container-management\"\n      ],\n      \"reason\": \"The platform explicitly combines CI/CD with container orchestration and is assigned container management for the judging engine.\"\n    },\n    {\n      \"req_id\": \"deepcode-R012\",\n      \"main_responsibility\": \"Filter untrusted input and limit external network exposure\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"API Gateway & Security Filter\\\" as CMPAPIGATEWAY\",\n        \"CMPWEBCLIENT --> CMPAPIGATEWAY : https\",\n        \"CMPAPIGATEWAY --> CMPFORUMSERVICE : rest\",\n        \"CMPAPIGATEWAY --> CMPPROBLEMSERVICE : rest\"\n      ],\n      \"reason\": \"The security filter provides a centralized request-screening point, and client access to the depicted back-end services is routed through the gateway.\"\n    },\n    {\n      \"req_id\": \"deepcode-R013\",\n      \"main_responsibility\": \"Support HTML5-compatible mainstream browsers\",\n      \"covered\": 0,\n      \"evidence\": [\n        \"component \\\"Web Frontend Client\\\" as CMPWEBCLIENT\"\n      ],\n      \"reason\": \"The client is identified as web-based, with no HTML5 or browser compatibility declaration.\"\n    },\n    {\n      \"req_id\": \"deepcode-R016\",\n      \"main_responsibility\": \"Persist user-follow relationships and their follow dates\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"User & Social Management Service\\\" as CMPUSERSERVICE\",\n        \"CMPUSERSERVICE --> CMPRELATIONALDB : sql\"\n      ],\n      \"reason\": \"The user service has an explicit social management role and a relational database connection, representing persistence of user relationships.\"\n    },\n    {\n      \"req_id\": \"deepcode-R021\",\n      \"main_responsibility\": \"Provide backend email delivery through SMTP\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"Notification & Email Service\\\" as CMPNOTIFICATIONSERVICE\",\n        \"CMPPROBLEMSERVICE --> CMPNOTIFICATIONSERVICE : event\"\n      ],\n      \"reason\": \"A dedicated email service receives backend events, representing email delivery while leaving the transport protocol unspecified.\"\n    }\n  ]\n}",
      "l2_input_signature": "9bf1c4ccb106b929d7e0b6bd0bc32b4a53457ecf9eb4ea35ed26a00654a13156",
      "judge_metadata": {
        "transport": "codex-cli",
        "auth": "chatgpt",
        "model": "gpt-6.2-sol",
        "reasoning_effort": "medium"
      }
    }
  },
  "hashes": {
    "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/R2ABench/Dataset/E-R2A/JAVA/deepcode/req_final.jsonl": "5723257eb0c4f0c47ad3a801483be1a3f0924831c2ee89b250fd618d69bb981b",
    "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/R2ABench/Dataset/E-R2A/JAVA/deepcode/AD/ad.puml": "7eef80a61060cb9988c12a7ecc53186be6b459af9aa85452a0a0cd67e7e97db2",
    "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/salidas_evaluacion/JAVA/deepcode/3_modelo_validado.json": "fb3be5dcc50b1adefe78cd5f66450162bec4c4e3728fa8a2bdd0d14f0eb5ba76",
    "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/salidas_evaluacion/JAVA/deepcode/4_codigo_final.puml": "aae9f02985fcf4f067430d811aae689b7894af74fe44859a4c8d740c1ea289b3",
    "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/R2ABench/Dataset/E-R2A/JAVA/deepcode/checked_srs.md": "8789484ac3a6af64c36aa7c7f7a0dbd90e41b5409031679ae9d027b1676d0870"
  }
}
```


## Tabla comparativa

| # | Lenguaje | Proyecto | Estado operativo | \|R\| entrada | \|R_A\| | \|C\| | \|K\| | Cobertura(R_A) | Revisión estructural | Render SVG | Nodos GT | Relaciones GT | \|C\|/Nodos GT | \|K\|/Rel. GT |
|---:|---|---|---|---:|---:|---:|---:|---:|:---:|:---:|---:|---:|---:|---:|
| 1 | JAVA | deepcode | F3 aceptado | 22 | 22 | 14 | 25 | 100.0 % | Conforme | — | 46 | 21 | 0.30 | 1.19 |
| | | **Promedio** | | 22 | 22 | 14 | 25 | 100.0 % | | | 46 | 21 | 0.30 | 1.19 |

## Evaluación R2ABench

L1 jerárquico usa proporciones de 0 a 1. Las cinco dimensiones de L2 usan escala de 1 a 5. ReqCov se informa en porcentaje.

| Proyecto | L1 | Precisión | Recall | F1 | L2 | Completitud | Fidelidad al SRS | Racionalidad | Trazabilidad | Legibilidad | ReqCov % |
|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|
| JAVA/deepcode | passed | 0.080 | 0.286 | 0.125 | passed | 2 | 2 | 2 | 1 | 3 | 63.6 |

## Estadísticas descriptivas

| Métrica | n | Media | Mediana | Mín. | Máx. |
|---|---:|---:|---:|---:|---:|
| \|R_A\| (requisitos del modelo) | 1 | 22.0 | 22.0 | 22.0 | 22.0 |
| \|C\| (componentes generados) | 1 | 14.0 | 14.0 | 14.0 | 14.0 |
| \|K\| (conectores generados) | 1 | 25.0 | 25.0 | 25.0 | 25.0 |
| Cobertura(R_A) % | 1 | 100.0 | 100.0 | 100.0 | 100.0 |
| Nodos GT | 1 | 46.0 | 46.0 | 46.0 | 46.0 |
| Relaciones GT | 1 | 21.0 | 21.0 | 21.0 | 21.0 |
| \|C\| / Nodos GT | 1 | 0.30 | 0.30 | 0.30 | 0.30 |
| \|K\| / Relaciones GT | 1 | 1.19 | 1.19 | 1.19 | 1.19 |

## Desglose del Ground Truth (`AD/ad.puml`)

| Proyecto | `rectangle` | `component` | `database` | `package` | `node` | `interface` | **Nodos** | `-->` | `..>` | `--` | `..` | **Relaciones** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| deepcode | 31 | 0 | 2 | 13 | 0 | 0 | **46** | 7 | 0 | 0 | 14 | **21** |
| **Promedio** | 31.0 | 0.0 | 2.0 | 13.0 | 0.0 | 0.0 | 46.0 | 7.0 | 0.0 | 0.0 | 14.0 | 21.0 |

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
