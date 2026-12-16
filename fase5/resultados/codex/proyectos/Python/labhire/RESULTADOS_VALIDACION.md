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
| Python/labhire | passed | passed | passed | passed | not_run | not_run | passed | passed | passed |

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

#### Python/labhire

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
      "comp-admin-audit-service": "compadminauditservice",
      "comp-api-gateway": "compapigateway",
      "comp-auth-service": "compauthservice",
      "comp-chat-service": "compchatservice",
      "comp-community-service": "compcommunityservice",
      "comp-notification-service": "compnotificationservice",
      "comp-project-discovery-service": "compprojectdiscoveryservice",
      "comp-project-lifecycle-service": "compprojectlifecycleservice",
      "comp-user-profile-service": "compuserprofileservice"
    },
    "status": "passed"
  },
  "requirements": {
    "status": "passed",
    "missing_requirements": [],
    "unexpected_requirements": [],
    "modified_requirements": [],
    "input_count": 8,
    "candidate_count": 8,
    "declared_coverage": {
      "universe": "R_A = IDs del candidato (contrato actual F3)",
      "numerator": 8,
      "denominator": 8,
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
      "l1_reference_node_count": 32,
      "l1_predicted_node_count": 9,
      "l1_reference_edge_count": 3,
      "l1_predicted_edge_count": 15,
      "l1_node_coverage": 0.46875,
      "l1_gen_precision": 0.888889,
      "l1_edge_precision": 0.0,
      "l1_edge_recall": 0.0,
      "l1_edge_f1": 0.0,
      "l1_boundary_accuracy": 1.0,
      "l1_matched_group_count": 7,
      "l1_structural_similarity": 43.939394,
      "l1_structural_discrepancy": 37,
      "l1_structural_denominator": 66,
      "l1_unmatched_reference_node_count": 17,
      "l1_unmatched_predicted_node_count": 2,
      "l1_matched_node_count": 7,
      "l1_layer_disagreement_count": 0,
      "l1_unmatched_reference_edge_count": 3,
      "l1_unmatched_predicted_edge_count": 15,
      "l1_comparable_reference_edge_count": 3,
      "l1_comparable_predicted_edge_count": 15,
      "l1_covered_reference_edge_count": 0,
      "l1_supported_predicted_edge_count": 0,
      "l1_excluded_internal_reference_edge_count": 0,
      "l1_excluded_internal_predicted_edge_count": 0,
      "l1_reference_grouping_node_count": 8,
      "l1_reference_container_edge_count": 3,
      "l1_reference_undirected_edge_count": 0,
      "l1_reference_duplicate_edge_count": 0,
      "l1_reference_layout_edge_count": 0,
      "l1_predicted_grouping_node_count": 0,
      "l1_predicted_container_edge_count": 0,
      "l1_predicted_undirected_edge_count": 0,
      "l1_predicted_duplicate_edge_count": 1,
      "l1_predicted_layout_edge_count": 0,
      "l1_alignment_metric_version": "l1-correspondence-v2",
      "l1_reference_graph_node_count": 40,
      "l1_reference_unanchored_edge_count": 3,
      "l1_reference_included_container_edge_count": 3,
      "l1_predicted_graph_node_count": 9,
      "l1_predicted_unanchored_edge_count": 9,
      "l1_predicted_included_container_edge_count": 0,
      "l1_god_ratio": 0.111111
    },
    "edge_audit": {
      "precision": 0.0,
      "recall": 0.0,
      "f1": 0.0,
      "reference_edges": [
        [
          "Global::Business Logic Layer - Django",
          "Global::Data Access Layer - PyMySQL"
        ],
        [
          "Global::Data Access Layer - PyMySQL",
          "Global::Storage Layer - MySQL"
        ],
        [
          "Global::User Interface Layer - WeChat Mini Program / Vue.js",
          "Global::Business Logic Layer - Django"
        ]
      ],
      "predicted_edges": [
        [
          "Global::API Gateway & Access Controller",
          "Global::Admin Moderation & Risk Audit Service"
        ],
        [
          "Global::API Gateway & Access Controller",
          "Global::Authentication & Identity Service"
        ],
        [
          "Global::API Gateway & Access Controller",
          "Global::Community & Referral Post Service"
        ],
        [
          "Global::API Gateway & Access Controller",
          "Global::Encrypted Messaging & Chat Service"
        ],
        [
          "Global::API Gateway & Access Controller",
          "Global::Project Lifecycle & Application Manager"
        ],
        [
          "Global::API Gateway & Access Controller",
          "Global::Project Search & Recommendation Engine"
        ],
        [
          "Global::API Gateway & Access Controller",
          "Global::User Profile & Document Service"
        ],
        [
          "Global::Admin Moderation & Risk Audit Service",
          "Global::Authentication & Identity Service"
        ],
        [
          "Global::Admin Moderation & Risk Audit Service",
          "Global::Community & Referral Post Service"
        ],
        [
          "Global::Community & Referral Post Service",
          "Global::Authentication & Identity Service"
        ],
        [
          "Global::Encrypted Messaging & Chat Service",
          "Global::Notification & Event Dispatcher"
        ],
        [
          "Global::Project Lifecycle & Application Manager",
          "Global::Encrypted Messaging & Chat Service"
        ],
        [
          "Global::Project Lifecycle & Application Manager",
          "Global::Notification & Event Dispatcher"
        ],
        [
          "Global::Project Lifecycle & Application Manager",
          "Global::Project Search & Recommendation Engine"
        ],
        [
          "Global::Project Lifecycle & Application Manager",
          "Global::User Profile & Document Service"
        ]
      ],
      "covered_reference_edges": [],
      "supported_predicted_edges": [],
      "unmatched_reference_edges": [
        [
          "Global::Business Logic Layer - Django",
          "Global::Data Access Layer - PyMySQL"
        ],
        [
          "Global::Data Access Layer - PyMySQL",
          "Global::Storage Layer - MySQL"
        ],
        [
          "Global::User Interface Layer - WeChat Mini Program / Vue.js",
          "Global::Business Logic Layer - Django"
        ]
      ],
      "unmatched_predicted_edges": [
        [
          "Global::API Gateway & Access Controller",
          "Global::Admin Moderation & Risk Audit Service"
        ],
        [
          "Global::API Gateway & Access Controller",
          "Global::Authentication & Identity Service"
        ],
        [
          "Global::API Gateway & Access Controller",
          "Global::Community & Referral Post Service"
        ],
        [
          "Global::API Gateway & Access Controller",
          "Global::Encrypted Messaging & Chat Service"
        ],
        [
          "Global::API Gateway & Access Controller",
          "Global::Project Lifecycle & Application Manager"
        ],
        [
          "Global::API Gateway & Access Controller",
          "Global::Project Search & Recommendation Engine"
        ],
        [
          "Global::API Gateway & Access Controller",
          "Global::User Profile & Document Service"
        ],
        [
          "Global::Admin Moderation & Risk Audit Service",
          "Global::Authentication & Identity Service"
        ],
        [
          "Global::Admin Moderation & Risk Audit Service",
          "Global::Community & Referral Post Service"
        ],
        [
          "Global::Community & Referral Post Service",
          "Global::Authentication & Identity Service"
        ],
        [
          "Global::Encrypted Messaging & Chat Service",
          "Global::Notification & Event Dispatcher"
        ],
        [
          "Global::Project Lifecycle & Application Manager",
          "Global::Encrypted Messaging & Chat Service"
        ],
        [
          "Global::Project Lifecycle & Application Manager",
          "Global::Notification & Event Dispatcher"
        ],
        [
          "Global::Project Lifecycle & Application Manager",
          "Global::Project Search & Recommendation Engine"
        ],
        [
          "Global::Project Lifecycle & Application Manager",
          "Global::User Profile & Document Service"
        ]
      ],
      "internal_reference_edges": [],
      "internal_predicted_edges": [],
      "reference_witnesses": [],
      "predicted_witnesses": [],
      "reference_endpoint_anchors": {
        "Business Logic Layer - Django::Community Module": [
          0
        ],
        "Business Logic Layer - Django::Community Module::Like/Favorite": [
          0
        ],
        "Business Logic Layer - Django::Community Module::Post/Comment Display": [
          0
        ],
        "Business Logic Layer - Django::Community Module::Publish Post/Comment": [
          0
        ],
        "Business Logic Layer - Django::Management Module": [
          1
        ],
        "Business Logic Layer - Django::Management Module::Admin Info Maintenance": [],
        "Business Logic Layer - Django::Management Module::Post/Comment Audit": [
          1
        ],
        "Business Logic Layer - Django::Management Module::User Qualification Audit": [],
        "Business Logic Layer - Django::Project Module": [
          2,
          3,
          4
        ],
        "Business Logic Layer - Django::Project Module::Favorite Project": [],
        "Business Logic Layer - Django::Project Module::Project Enrollment": [
          2
        ],
        "Business Logic Layer - Django::Project Module::Project Info View": [
          2
        ],
        "Business Logic Layer - Django::Project Module::Project Management": [
          2
        ],
        "Business Logic Layer - Django::Project Module::Project Message Reminder": [
          3
        ],
        "Business Logic Layer - Django::Project Module::Project Recommendation": [
          4
        ],
        "Business Logic Layer - Django::Project Module::Project Search": [
          4
        ],
        "Business Logic Layer - Django::Project Module::Publish Project": [
          2
        ],
        "Business Logic Layer - Django::Project Module::Teacher-Student Interaction": [],
        "Business Logic Layer - Django::User Module": [
          5,
          6
        ],
        "Business Logic Layer - Django::User Module::Login/Registration": [
          5
        ],
        "Business Logic Layer - Django::User Module::Personal Info Maintenance": [
          6
        ],
        "Business Logic Layer - Django::User Module::Resume Maintenance": [
          6
        ],
        "Business Logic Layer - Django::User Module::Student/Enterprise Verification": [
          5
        ],
        "Business Logic Layer - Django::User Module::User Search & Favorite": [],
        "Data Access Layer - PyMySQL::Database Connection": [],
        "Data Access Layer - PyMySQL::File Data Parsing": [],
        "Global::Business Logic Layer - Django": [
          0,
          1,
          2,
          3,
          4,
          5,
          6
        ],
        "Global::Data Access Layer - PyMySQL": [],
        "Global::Storage Layer - MySQL": [],
        "Global::User Interface Layer - WeChat Mini Program / Vue.js": [],
        "Storage Layer - MySQL::Community Data DB": [],
        "Storage Layer - MySQL::Other Data DB": [],
        "Storage Layer - MySQL::Project Data DB": [],
        "Storage Layer - MySQL::User Info DB": [],
        "User Interface Layer - WeChat Mini Program / Vue.js::File Transfer": [],
        "User Interface Layer - WeChat Mini Program / Vue.js::Message Notification": [],
        "User Interface Layer - WeChat Mini Program / Vue.js::Personal Info": [],
        "User Interface Layer - WeChat Mini Program / Vue.js::Post Information": [],
        "User Interface Layer - WeChat Mini Program / Vue.js::Project Info": [],
        "User Interface Layer - WeChat Mini Program / Vue.js::Project Registration": []
      },
      "predicted_endpoint_anchors": {
        "Global::API Gateway & Access Controller": [],
        "Global::Admin Moderation & Risk Audit Service": [
          1
        ],
        "Global::Authentication & Identity Service": [
          5
        ],
        "Global::Community & Referral Post Service": [
          0
        ],
        "Global::Encrypted Messaging & Chat Service": [],
        "Global::Notification & Event Dispatcher": [
          3
        ],
        "Global::Project Lifecycle & Application Manager": [
          2
        ],
        "Global::Project Search & Recommendation Engine": [
          4
        ],
        "Global::User Profile & Document Service": [
          6
        ]
      },
      "reference_unanchored_edges": [
        [
          "Global::Business Logic Layer - Django",
          "Global::Data Access Layer - PyMySQL"
        ],
        [
          "Global::Data Access Layer - PyMySQL",
          "Global::Storage Layer - MySQL"
        ],
        [
          "Global::User Interface Layer - WeChat Mini Program / Vue.js",
          "Global::Business Logic Layer - Django"
        ]
      ],
      "predicted_unanchored_edges": [
        [
          "Global::API Gateway & Access Controller",
          "Global::Admin Moderation & Risk Audit Service"
        ],
        [
          "Global::API Gateway & Access Controller",
          "Global::Authentication & Identity Service"
        ],
        [
          "Global::API Gateway & Access Controller",
          "Global::Community & Referral Post Service"
        ],
        [
          "Global::API Gateway & Access Controller",
          "Global::Encrypted Messaging & Chat Service"
        ],
        [
          "Global::API Gateway & Access Controller",
          "Global::Project Lifecycle & Application Manager"
        ],
        [
          "Global::API Gateway & Access Controller",
          "Global::Project Search & Recommendation Engine"
        ],
        [
          "Global::API Gateway & Access Controller",
          "Global::User Profile & Document Service"
        ],
        [
          "Global::Encrypted Messaging & Chat Service",
          "Global::Notification & Event Dispatcher"
        ],
        [
          "Global::Project Lifecycle & Application Manager",
          "Global::Encrypted Messaging & Chat Service"
        ]
      ]
    },
    "alignment_source": "judge",
    "alignment_file": "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/fase5/resultados/codex/proyectos/Python/labhire/evidencias_benchmark/l1-7412d9f3e32fd263b6a7c08d68e2ac2a5fc35fe0a5b70392814c9bca3448aca4.json",
    "alignment_provenance": {
      "fingerprint": "f1530c81fc8ee62e3ff191e7d58bbbef66b54952397d6487c335371b3d97f71b",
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
    "alignment_data_sha256": "8bba88ab350b350ffdb86a8004fd9b7188c60e399e5a28bb9a880cd59b0dc0ca"
  },
  "l2": {
    "status": "passed",
    "model": "gpt-6.2-sol",
    "source": "judge",
    "evidence_file": "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/fase5/resultados/codex/proyectos/Python/labhire/evidencias_benchmark/l2-21ebe33c073810a6e58a808f2d129071e40b0ad0919acd90c3d7c63d0fbe4ea6.json",
    "metrics": {
      "l2_status": "completed",
      "l2_completeness_score": 2,
      "l2_completeness_reasoning": "Faltan la base de datos que aprovisiona las cuentas administrativas (FR-021, C-004) y las dependencias de correo, verificación por SMS y notificación por los canales exigidos (FR-010, FR-012, FR-022, NFR-005). Tampoco se representan la evaluación mutua tras el cierre (FR-008), los favoritos de proyectos, mentores y publicaciones (FR-006, FR-014, FR-019), ni los clientes y entornos de acceso móvil y de escritorio (NFR-012, NFR-013, C-008, C-009). La métrica usa 14 escenarios ASR representativos y asigna medio punto a cada respuesta parcial. Nueve tienen respuesta parcial: autorización de materiales, cifrado, auditoría, extensibilidad, moderación, habilitación de referidos, revisión de identidad, notificaciones y recomendación. Cinco carecen de respuesta arquitectónica explícita: latencia, robustez ante entradas anómalas, prevención de abuso, compatibilidad y portabilidad de clientes, y aprovisionamiento de cuentas administrativas.",
      "l2_faithfulness_score": 2,
      "l2_faithfulness_reasoning": "AD-005 y los requisitos de interfaces dejan abiertos los protocolos y la topología. El diagrama introduce un gateway central, etiqueta las 16 relaciones con protocolos o mecanismos de interacción sin respaldo concreto y añade dos vías entre el gateway y moderación sin explicar sus responsabilidades. FR-005 y FR-007 respaldan la integración funcional de la gestión de proyectos con el chat y las notificaciones, aunque sus mecanismos concretos quedan abiertos. La tasa cuenta cada declaración de componente y cada flecha como un elemento. Una flecha se considera afectada si alguna parte de su etiqueta carece de respaldo. Resultan 17 elementos afectados de 25, correspondientes al gateway y las 16 flechas.",
      "l2_architectural_rationality_score": 2,
      "l2_architectural_rationality_reasoning": "El controlador de acceso carece de un flujo que vincule la selección del estudiante en un proyecto con la autorización de descarga del currículo (NFR-003, DR-005, DR-008). La conexión entre comunidad e identidad permite inferir una consulta de elegibilidad, pero no expone cómo la aprobación empresarial habilita la publicación de referidos (FR-012, FR-023). Las dos vías hacia moderación no distinguen la validación automática, la revisión manual ni el seguimiento del plazo de 72 horas (FR-022, C-005). Separar el descubrimiento de proyectos, su gestión y las notificaciones es coherente con FR-001, FR-005 y FR-007, aunque el diagrama deja sin respuesta arquitectónica la retroalimentación en un segundo y la tolerancia a entradas anómalas (NFR-001, NFR-002).",
      "l2_traceability_score": 2,
      "l2_traceability_reasoning": "El diagrama carece de identificadores de requisitos y enlaces a evidencia. Los nombres permiten asociar manualmente el motor de recomendación con FR-001 y el chat cifrado con parte de NFR-004, pero no permiten verificar las estrategias de recomendación ni la protección del inicio de sesión y el registro. Las flechas etiquetadas solo por tecnología no identifican el comportamiento que respaldan. Por ejemplo, la relación de moderación con identidad no distingue la revisión universitaria de FR-022 de la revisión empresarial de FR-023.",
      "l2_readability_score": 3,
      "l2_readability_reasoning": "Los nueve componentes tienen nombres reconocibles y las flechas tienen dirección. La vista plana y el conjunto de enlaces que parten del gateway dificultan seguir cada flujo. Las dos flechas hacia moderación se distinguen por su tecnología, pero no por su propósito, y la etiqueta «Event/Async» no identifica qué evento circula. La ausencia de límites visibles para clientes, servicios y persistencia dificulta ubicar los puntos de entrada y seguir los flujos de autenticación y revisión.",
      "l2_asr_coverage": 0.3214,
      "l2_unsupported_inference_rate": 0.68,
      "l2_raw_json": "{\"scores\": {\"completeness\": {\"score\": 2, \"reasoning\": \"Faltan la base de datos que aprovisiona las cuentas administrativas (FR-021, C-004) y las dependencias de correo, verificación por SMS y notificación por los canales exigidos (FR-010, FR-012, FR-022, NFR-005). Tampoco se representan la evaluación mutua tras el cierre (FR-008), los favoritos de proyectos, mentores y publicaciones (FR-006, FR-014, FR-019), ni los clientes y entornos de acceso móvil y de escritorio (NFR-012, NFR-013, C-008, C-009). La métrica usa 14 escenarios ASR representativos y asigna medio punto a cada respuesta parcial. Nueve tienen respuesta parcial: autorización de materiales, cifrado, auditoría, extensibilidad, moderación, habilitación de referidos, revisión de identidad, notificaciones y recomendación. Cinco carecen de respuesta arquitectónica explícita: latencia, robustez ante entradas anómalas, prevención de abuso, compatibilidad y portabilidad de clientes, y aprovisionamiento de cuentas administrativas.\"}, \"faithfulness\": {\"score\": 2, \"reasoning\": \"AD-005 y los requisitos de interfaces dejan abiertos los protocolos y la topología. El diagrama introduce un gateway central, etiqueta las 16 relaciones con protocolos o mecanismos de interacción sin respaldo concreto y añade dos vías entre el gateway y moderación sin explicar sus responsabilidades. FR-005 y FR-007 respaldan la integración funcional de la gestión de proyectos con el chat y las notificaciones, aunque sus mecanismos concretos quedan abiertos. La tasa cuenta cada declaración de componente y cada flecha como un elemento. Una flecha se considera afectada si alguna parte de su etiqueta carece de respaldo. Resultan 17 elementos afectados de 25, correspondientes al gateway y las 16 flechas.\"}, \"architectural_rationality\": {\"score\": 2, \"reasoning\": \"El controlador de acceso carece de un flujo que vincule la selección del estudiante en un proyecto con la autorización de descarga del currículo (NFR-003, DR-005, DR-008). La conexión entre comunidad e identidad permite inferir una consulta de elegibilidad, pero no expone cómo la aprobación empresarial habilita la publicación de referidos (FR-012, FR-023). Las dos vías hacia moderación no distinguen la validación automática, la revisión manual ni el seguimiento del plazo de 72 horas (FR-022, C-005). Separar el descubrimiento de proyectos, su gestión y las notificaciones es coherente con FR-001, FR-005 y FR-007, aunque el diagrama deja sin respuesta arquitectónica la retroalimentación en un segundo y la tolerancia a entradas anómalas (NFR-001, NFR-002).\"}, \"traceability\": {\"score\": 2, \"reasoning\": \"El diagrama carece de identificadores de requisitos y enlaces a evidencia. Los nombres permiten asociar manualmente el motor de recomendación con FR-001 y el chat cifrado con parte de NFR-004, pero no permiten verificar las estrategias de recomendación ni la protección del inicio de sesión y el registro. Las flechas etiquetadas solo por tecnología no identifican el comportamiento que respaldan. Por ejemplo, la relación de moderación con identidad no distingue la revisión universitaria de FR-022 de la revisión empresarial de FR-023.\"}, \"readability\": {\"score\": 3, \"reasoning\": \"Los nueve componentes tienen nombres reconocibles y las flechas tienen dirección. La vista plana y el conjunto de enlaces que parten del gateway dificultan seguir cada flujo. Las dos flechas hacia moderación se distinguen por su tecnología, pero no por su propósito, y la etiqueta «Event/Async» no identifica qué evento circula. La ausencia de límites visibles para clientes, servicios y persistencia dificulta ubicar los puntos de entrada y seguir los flujos de autenticación y revisión.\"}}, \"metrics\": {\"asr_coverage\": 0.3214, \"unsupported_inference_rate\": 0.68}}",
      "l2_raw_response": "{\n  \"scores\": {\n    \"completeness\": {\n      \"score\": 2,\n      \"reasoning\": \"Faltan la base de datos que aprovisiona las cuentas administrativas (FR-021, C-004) y las dependencias de correo, verificación por SMS y notificación por los canales exigidos (FR-010, FR-012, FR-022, NFR-005). Tampoco se representan la evaluación mutua tras el cierre (FR-008), los favoritos de proyectos, mentores y publicaciones (FR-006, FR-014, FR-019), ni los clientes y entornos de acceso móvil y de escritorio (NFR-012, NFR-013, C-008, C-009). La métrica usa 14 escenarios ASR representativos y asigna medio punto a cada respuesta parcial. Nueve tienen respuesta parcial: autorización de materiales, cifrado, auditoría, extensibilidad, moderación, habilitación de referidos, revisión de identidad, notificaciones y recomendación. Cinco carecen de respuesta arquitectónica explícita: latencia, robustez ante entradas anómalas, prevención de abuso, compatibilidad y portabilidad de clientes, y aprovisionamiento de cuentas administrativas.\"\n    },\n    \"faithfulness\": {\n      \"score\": 2,\n      \"reasoning\": \"AD-005 y los requisitos de interfaces dejan abiertos los protocolos y la topología. El diagrama introduce un gateway central, etiqueta las 16 relaciones con protocolos o mecanismos de interacción sin respaldo concreto y añade dos vías entre el gateway y moderación sin explicar sus responsabilidades. FR-005 y FR-007 respaldan la integración funcional de la gestión de proyectos con el chat y las notificaciones, aunque sus mecanismos concretos quedan abiertos. La tasa cuenta cada declaración de componente y cada flecha como un elemento. Una flecha se considera afectada si alguna parte de su etiqueta carece de respaldo. Resultan 17 elementos afectados de 25, correspondientes al gateway y las 16 flechas.\"\n    },\n    \"architectural_rationality\": {\n      \"score\": 2,\n      \"reasoning\": \"El controlador de acceso carece de un flujo que vincule la selección del estudiante en un proyecto con la autorización de descarga del currículo (NFR-003, DR-005, DR-008). La conexión entre comunidad e identidad permite inferir una consulta de elegibilidad, pero no expone cómo la aprobación empresarial habilita la publicación de referidos (FR-012, FR-023). Las dos vías hacia moderación no distinguen la validación automática, la revisión manual ni el seguimiento del plazo de 72 horas (FR-022, C-005). Separar el descubrimiento de proyectos, su gestión y las notificaciones es coherente con FR-001, FR-005 y FR-007, aunque el diagrama deja sin respuesta arquitectónica la retroalimentación en un segundo y la tolerancia a entradas anómalas (NFR-001, NFR-002).\"\n    },\n    \"traceability\": {\n      \"score\": 2,\n      \"reasoning\": \"El diagrama carece de identificadores de requisitos y enlaces a evidencia. Los nombres permiten asociar manualmente el motor de recomendación con FR-001 y el chat cifrado con parte de NFR-004, pero no permiten verificar las estrategias de recomendación ni la protección del inicio de sesión y el registro. Las flechas etiquetadas solo por tecnología no identifican el comportamiento que respaldan. Por ejemplo, la relación de moderación con identidad no distingue la revisión universitaria de FR-022 de la revisión empresarial de FR-023.\"\n    },\n    \"readability\": {\n      \"score\": 3,\n      \"reasoning\": \"Los nueve componentes tienen nombres reconocibles y las flechas tienen dirección. La vista plana y el conjunto de enlaces que parten del gateway dificultan seguir cada flujo. Las dos flechas hacia moderación se distinguen por su tecnología, pero no por su propósito, y la etiqueta «Event/Async» no identifica qué evento circula. La ausencia de límites visibles para clientes, servicios y persistencia dificulta ubicar los puntos de entrada y seguir los flujos de autenticación y revisión.\"\n    }\n  },\n  \"metrics\": {\n    \"asr_coverage\": 0.3214,\n    \"unsupported_inference_rate\": 0.68\n  }\n}",
      "l2_normalized_json": "{\"scores\": {\"completeness\": {\"score\": 2, \"reasoning\": \"Faltan la base de datos que aprovisiona las cuentas administrativas (FR-021, C-004) y las dependencias de correo, verificación por SMS y notificación por los canales exigidos (FR-010, FR-012, FR-022, NFR-005). Tampoco se representan la evaluación mutua tras el cierre (FR-008), los favoritos de proyectos, mentores y publicaciones (FR-006, FR-014, FR-019), ni los clientes y entornos de acceso móvil y de escritorio (NFR-012, NFR-013, C-008, C-009). La métrica usa 14 escenarios ASR representativos y asigna medio punto a cada respuesta parcial. Nueve tienen respuesta parcial: autorización de materiales, cifrado, auditoría, extensibilidad, moderación, habilitación de referidos, revisión de identidad, notificaciones y recomendación. Cinco carecen de respuesta arquitectónica explícita: latencia, robustez ante entradas anómalas, prevención de abuso, compatibilidad y portabilidad de clientes, y aprovisionamiento de cuentas administrativas.\"}, \"faithfulness\": {\"score\": 2, \"reasoning\": \"AD-005 y los requisitos de interfaces dejan abiertos los protocolos y la topología. El diagrama introduce un gateway central, etiqueta las 16 relaciones con protocolos o mecanismos de interacción sin respaldo concreto y añade dos vías entre el gateway y moderación sin explicar sus responsabilidades. FR-005 y FR-007 respaldan la integración funcional de la gestión de proyectos con el chat y las notificaciones, aunque sus mecanismos concretos quedan abiertos. La tasa cuenta cada declaración de componente y cada flecha como un elemento. Una flecha se considera afectada si alguna parte de su etiqueta carece de respaldo. Resultan 17 elementos afectados de 25, correspondientes al gateway y las 16 flechas.\"}, \"architectural_rationality\": {\"score\": 2, \"reasoning\": \"El controlador de acceso carece de un flujo que vincule la selección del estudiante en un proyecto con la autorización de descarga del currículo (NFR-003, DR-005, DR-008). La conexión entre comunidad e identidad permite inferir una consulta de elegibilidad, pero no expone cómo la aprobación empresarial habilita la publicación de referidos (FR-012, FR-023). Las dos vías hacia moderación no distinguen la validación automática, la revisión manual ni el seguimiento del plazo de 72 horas (FR-022, C-005). Separar el descubrimiento de proyectos, su gestión y las notificaciones es coherente con FR-001, FR-005 y FR-007, aunque el diagrama deja sin respuesta arquitectónica la retroalimentación en un segundo y la tolerancia a entradas anómalas (NFR-001, NFR-002).\"}, \"traceability\": {\"score\": 2, \"reasoning\": \"El diagrama carece de identificadores de requisitos y enlaces a evidencia. Los nombres permiten asociar manualmente el motor de recomendación con FR-001 y el chat cifrado con parte de NFR-004, pero no permiten verificar las estrategias de recomendación ni la protección del inicio de sesión y el registro. Las flechas etiquetadas solo por tecnología no identifican el comportamiento que respaldan. Por ejemplo, la relación de moderación con identidad no distingue la revisión universitaria de FR-022 de la revisión empresarial de FR-023.\"}, \"readability\": {\"score\": 3, \"reasoning\": \"Los nueve componentes tienen nombres reconocibles y las flechas tienen dirección. La vista plana y el conjunto de enlaces que parten del gateway dificultan seguir cada flujo. Las dos flechas hacia moderación se distinguen por su tecnología, pero no por su propósito, y la etiqueta «Event/Async» no identifica qué evento circula. La ausencia de límites visibles para clientes, servicios y persistencia dificulta ubicar los puntos de entrada y seguir los flujos de autenticación y revisión.\"}}, \"metrics\": {\"asr_coverage\": 0.3214, \"unsupported_inference_rate\": 0.68}}",
      "l2_format_repaired": false,
      "l2_error": null,
      "l2_requirement_coverage": 1.0,
      "l2_requirement_coverage_percent": 100.0,
      "l2_requirement_coverage_status": "completed",
      "l2_requirement_coverage_error": null,
      "l2_requirement_coverage_version": "reqcov-main-responsibility-v1",
      "l2_requirement_count": 8,
      "l2_covered_requirement_count": 8,
      "l2_requirement_assessments_json": "[{\"req_id\": \"labhire-R001\", \"main_responsibility\": \"Personalized discovery of research internship projects.\", \"covered\": 1, \"evidence\": [\"component \\\"Project Search & Recommendation Engine\\\" as compprojectdiscoveryservice\"], \"reason\": \"The discovery engine explicitly owns project search and recommendation, the central capabilities for finding relevant projects.\"}, {\"req_id\": \"labhire-R002\", \"main_responsibility\": \"Manage the research internship project lifecycle, including applications, mutual evaluation, and mentor-applicant communication.\", \"covered\": 1, \"evidence\": [\"component \\\"Project Lifecycle & Application Manager\\\" as compprojectlifecycleservice\", \"component \\\"Encrypted Messaging & Chat Service\\\" as compchatservice\", \"compprojectlifecycleservice --> compchatservice : gRPC\"], \"reason\": \"The lifecycle manager owns project and application workflows and integrates with the chat service. Mutual evaluation is implicit in the lifecycle scope.\"}, {\"req_id\": \"labhire-R003\", \"main_responsibility\": \"Authenticate users and administrators, verify university and enterprise identities, and gate referral publication by enterprise certification.\", \"covered\": 1, \"evidence\": [\"component \\\"Authentication & Identity Service\\\" as compauthservice\", \"component \\\"Community & Referral Post Service\\\" as compcommunityservice\", \"compcommunityservice --> compauthservice : gRPC\", \"compadminauditservice --> compauthservice : gRPC\"], \"reason\": \"The identity service owns authentication and is integrated with both administration and referral posting. These links support identity-based access, while the email verification flows and administrator enrollment rules remain unspecified.\"}, {\"req_id\": \"labhire-R004\", \"main_responsibility\": \"Manage user profiles and resumes, support mentor discovery, and control access to personal information during two-way selection.\", \"covered\": 1, \"evidence\": [\"component \\\"User Profile & Document Service\\\" as compuserprofileservice\", \"component \\\"API Gateway & Access Controller\\\" as compapigateway\", \"compapigateway --> compuserprofileservice : HTTPS/REST\", \"compprojectlifecycleservice --> compuserprofileservice : gRPC\"], \"reason\": \"The profile and document service represents personal materials, with an access-controlled entry point and an integration into project selection. Mentor search and favorites remain unspecified.\"}, {\"req_id\": \"labhire-R005\", \"main_responsibility\": \"Manage community posts and interactions, with separate publication permissions for internship referrals.\", \"covered\": 1, \"evidence\": [\"component \\\"Community & Referral Post Service\\\" as compcommunityservice\", \"component \\\"Authentication & Identity Service\\\" as compauthservice\", \"compcommunityservice --> compauthservice : gRPC\"], \"reason\": \"The community service explicitly distinguishes referral posts and integrates with the identity service, providing an architectural basis for certification-based publication permissions.\"}, {\"req_id\": \"labhire-R006\", \"main_responsibility\": \"Dispatch reminders for project and interaction events and maintain chat and notification records.\", \"covered\": 1, \"evidence\": [\"component \\\"Notification & Event Dispatcher\\\" as compnotificationservice\", \"component \\\"Encrypted Messaging & Chat Service\\\" as compchatservice\", \"compchatservice --> compnotificationservice : Event/Async\", \"compprojectlifecycleservice --> compnotificationservice : Event/Async\"], \"reason\": \"The dispatcher receives asynchronous events from chat and project workflows, representing the main reminder responsibility. Record persistence remains unspecified.\"}, {\"req_id\": \"labhire-R007\", \"main_responsibility\": \"Administer university identity and enterprise certification reviews and moderate violating posts and comments.\", \"covered\": 1, \"evidence\": [\"component \\\"Admin Moderation & Risk Audit Service\\\" as compadminauditservice\", \"compadminauditservice --> compauthservice : gRPC\", \"compadminauditservice --> compcommunityservice : gRPC\"], \"reason\": \"The administration service owns moderation and connects to the identity and community services, representing the two areas of administrative review. Individual workflow steps remain unspecified.\"}, {\"req_id\": \"labhire-R008\", \"main_responsibility\": \"Enforce access permissions, protect authentication and chat data, restrict abnormal behavior, and audit security risks.\", \"covered\": 1, \"evidence\": [\"component \\\"API Gateway & Access Controller\\\" as compapigateway\", \"component \\\"Encrypted Messaging & Chat Service\\\" as compchatservice\", \"component \\\"Admin Moderation & Risk Audit Service\\\" as compadminauditservice\", \"compapigateway --> compauthservice : HTTPS/REST\", \"compapigateway --> compadminauditservice : Event/Async\"], \"reason\": \"The view assigns access control, encrypted messaging, and risk auditing to dedicated components and specifies HTTPS on the authentication connection. A mechanism for actively restricting abnormal behavior remains unspecified.\"}]",
      "l2_requirement_coverage_raw_response": "{\n  \"requirement_assessments\": [\n    {\n      \"req_id\": \"labhire-R001\",\n      \"main_responsibility\": \"Personalized discovery of research internship projects.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"Project Search & Recommendation Engine\\\" as compprojectdiscoveryservice\"\n      ],\n      \"reason\": \"The discovery engine explicitly owns project search and recommendation, the central capabilities for finding relevant projects.\"\n    },\n    {\n      \"req_id\": \"labhire-R002\",\n      \"main_responsibility\": \"Manage the research internship project lifecycle, including applications, mutual evaluation, and mentor-applicant communication.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"Project Lifecycle & Application Manager\\\" as compprojectlifecycleservice\",\n        \"component \\\"Encrypted Messaging & Chat Service\\\" as compchatservice\",\n        \"compprojectlifecycleservice --> compchatservice : gRPC\"\n      ],\n      \"reason\": \"The lifecycle manager owns project and application workflows and integrates with the chat service. Mutual evaluation is implicit in the lifecycle scope.\"\n    },\n    {\n      \"req_id\": \"labhire-R003\",\n      \"main_responsibility\": \"Authenticate users and administrators, verify university and enterprise identities, and gate referral publication by enterprise certification.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"Authentication & Identity Service\\\" as compauthservice\",\n        \"component \\\"Community & Referral Post Service\\\" as compcommunityservice\",\n        \"compcommunityservice --> compauthservice : gRPC\",\n        \"compadminauditservice --> compauthservice : gRPC\"\n      ],\n      \"reason\": \"The identity service owns authentication and is integrated with both administration and referral posting. These links support identity-based access, while the email verification flows and administrator enrollment rules remain unspecified.\"\n    },\n    {\n      \"req_id\": \"labhire-R004\",\n      \"main_responsibility\": \"Manage user profiles and resumes, support mentor discovery, and control access to personal information during two-way selection.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"User Profile & Document Service\\\" as compuserprofileservice\",\n        \"component \\\"API Gateway & Access Controller\\\" as compapigateway\",\n        \"compapigateway --> compuserprofileservice : HTTPS/REST\",\n        \"compprojectlifecycleservice --> compuserprofileservice : gRPC\"\n      ],\n      \"reason\": \"The profile and document service represents personal materials, with an access-controlled entry point and an integration into project selection. Mentor search and favorites remain unspecified.\"\n    },\n    {\n      \"req_id\": \"labhire-R005\",\n      \"main_responsibility\": \"Manage community posts and interactions, with separate publication permissions for internship referrals.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"Community & Referral Post Service\\\" as compcommunityservice\",\n        \"component \\\"Authentication & Identity Service\\\" as compauthservice\",\n        \"compcommunityservice --> compauthservice : gRPC\"\n      ],\n      \"reason\": \"The community service explicitly distinguishes referral posts and integrates with the identity service, providing an architectural basis for certification-based publication permissions.\"\n    },\n    {\n      \"req_id\": \"labhire-R006\",\n      \"main_responsibility\": \"Dispatch reminders for project and interaction events and maintain chat and notification records.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"Notification & Event Dispatcher\\\" as compnotificationservice\",\n        \"component \\\"Encrypted Messaging & Chat Service\\\" as compchatservice\",\n        \"compchatservice --> compnotificationservice : Event/Async\",\n        \"compprojectlifecycleservice --> compnotificationservice : Event/Async\"\n      ],\n      \"reason\": \"The dispatcher receives asynchronous events from chat and project workflows, representing the main reminder responsibility. Record persistence remains unspecified.\"\n    },\n    {\n      \"req_id\": \"labhire-R007\",\n      \"main_responsibility\": \"Administer university identity and enterprise certification reviews and moderate violating posts and comments.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"Admin Moderation & Risk Audit Service\\\" as compadminauditservice\",\n        \"compadminauditservice --> compauthservice : gRPC\",\n        \"compadminauditservice --> compcommunityservice : gRPC\"\n      ],\n      \"reason\": \"The administration service owns moderation and connects to the identity and community services, representing the two areas of administrative review. Individual workflow steps remain unspecified.\"\n    },\n    {\n      \"req_id\": \"labhire-R008\",\n      \"main_responsibility\": \"Enforce access permissions, protect authentication and chat data, restrict abnormal behavior, and audit security risks.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"API Gateway & Access Controller\\\" as compapigateway\",\n        \"component \\\"Encrypted Messaging & Chat Service\\\" as compchatservice\",\n        \"component \\\"Admin Moderation & Risk Audit Service\\\" as compadminauditservice\",\n        \"compapigateway --> compauthservice : HTTPS/REST\",\n        \"compapigateway --> compadminauditservice : Event/Async\"\n      ],\n      \"reason\": \"The view assigns access control, encrypted messaging, and risk auditing to dedicated components and specifies HTTPS on the authentication connection. A mechanism for actively restricting abnormal behavior remains unspecified.\"\n    }\n  ]\n}",
      "l2_input_signature": "9a0a453eb0fe3f047f3b8b2329c4aebbd018db276ea3914f095191ac62277c9c",
      "judge_metadata": {
        "transport": "codex-cli",
        "auth": "chatgpt",
        "model": "gpt-6.2-sol",
        "reasoning_effort": "medium"
      }
    }
  },
  "hashes": {
    "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/R2ABench/Dataset/E-R2A/Python/labhire/req_final.jsonl": "cc6316bf0be004a81f42ddf9a869f3d6f706244b93c29a57da535868e83789a4",
    "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/R2ABench/Dataset/E-R2A/Python/labhire/AD/ad.puml": "f4248fcd2744f63ae348731c706d3e0afafeb30d25b484a29e3978396f6bf4f6",
    "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/salidas_evaluacion/Python/labhire/3_modelo_validado.json": "b2485d83ac6725a3b6b39fc87bb5e1793f6f6950edeedc40a4851c74197cc523",
    "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/salidas_evaluacion/Python/labhire/4_codigo_final.puml": "42e52acd9c7faf1932dba648e3cf6dfed2d4eb8222cf504f1cc29ffe5b4c93da",
    "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/R2ABench/Dataset/E-R2A/Python/labhire/checked_srs.md": "d51f8c253b38d60786dc05d390334f26e1562e98fa4016c8f81158116f4bcc45"
  }
}
```


## Tabla comparativa

| # | Lenguaje | Proyecto | Estado operativo | \|R\| entrada | \|R_A\| | \|C\| | \|K\| | Cobertura(R_A) | Revisión estructural | Render SVG | Nodos GT | Relaciones GT | \|C\|/Nodos GT | \|K\|/Rel. GT |
|---:|---|---|---|---:|---:|---:|---:|---:|:---:|:---:|---:|---:|---:|---:|
| 1 | Python | labhire | F3 aceptado | 8 | 8 | 9 | 16 | 100.0 % | Conforme | — | 40 | 3 | 0.23 | 5.33 |
| | | **Promedio** | | 8 | 8 | 9 | 16 | 100.0 % | | | 40 | 3 | 0.23 | 5.33 |

## Evaluación R2ABench

L1 jerárquico usa proporciones de 0 a 1. Las cinco dimensiones de L2 usan escala de 1 a 5. ReqCov se informa en porcentaje.

| Proyecto | L1 | Precisión | Recall | F1 | L2 | Completitud | Fidelidad al SRS | Racionalidad | Trazabilidad | Legibilidad | ReqCov % |
|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|
| Python/labhire | passed | 0.000 | 0.000 | 0.000 | passed | 2 | 2 | 2 | 2 | 3 | 100.0 |

## Estadísticas descriptivas

| Métrica | n | Media | Mediana | Mín. | Máx. |
|---|---:|---:|---:|---:|---:|
| \|R_A\| (requisitos del modelo) | 1 | 8.0 | 8.0 | 8.0 | 8.0 |
| \|C\| (componentes generados) | 1 | 9.0 | 9.0 | 9.0 | 9.0 |
| \|K\| (conectores generados) | 1 | 16.0 | 16.0 | 16.0 | 16.0 |
| Cobertura(R_A) % | 1 | 100.0 | 100.0 | 100.0 | 100.0 |
| Nodos GT | 1 | 40.0 | 40.0 | 40.0 | 40.0 |
| Relaciones GT | 1 | 3.0 | 3.0 | 3.0 | 3.0 |
| \|C\| / Nodos GT | 1 | 0.23 | 0.23 | 0.23 | 0.23 |
| \|K\| / Relaciones GT | 1 | 5.33 | 5.33 | 5.33 | 5.33 |

## Desglose del Ground Truth (`AD/ad.puml`)

| Proyecto | `rectangle` | `component` | `database` | `package` | `node` | `interface` | **Nodos** | `-->` | `..>` | `--` | `..` | **Relaciones** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| labhire | 28 | 0 | 4 | 8 | 0 | 0 | **40** | 3 | 0 | 0 | 0 | **3** |
| **Promedio** | 28.0 | 0.0 | 4.0 | 8.0 | 0.0 | 0.0 | 40.0 | 3.0 | 0.0 | 0.0 | 0.0 | 3.0 |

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
