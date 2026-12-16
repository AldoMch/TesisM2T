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
| Python/prompthub | passed | passed | passed | passed | not_run | not_run | passed | passed | passed |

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

#### Python/prompthub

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
      "admin-portal-service": "adminportalservice",
      "artwork-catalog-search-service": "artworkcatalogsearchservice",
      "artwork-lifecycle-service": "artworklifecycleservice",
      "auth-identity-service": "authidentityservice",
      "comment-discussion-service": "commentdiscussionservice",
      "favorites-service": "favoritesservice",
      "notification-service": "notificationservice",
      "recommendation-service": "recommendationservice",
      "security-edge-gateway": "securityedgegateway",
      "user-profile-service": "userprofileservice"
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
      "l1_reference_node_count": 51,
      "l1_predicted_node_count": 10,
      "l1_reference_edge_count": 5,
      "l1_predicted_edge_count": 17,
      "l1_node_coverage": 0.254902,
      "l1_gen_precision": 0.9,
      "l1_edge_precision": 0.176471,
      "l1_edge_recall": 0.2,
      "l1_edge_f1": 0.1875,
      "l1_boundary_accuracy": 0.777778,
      "l1_matched_group_count": 9,
      "l1_structural_similarity": 44.565217,
      "l1_structural_discrepancy": 51,
      "l1_structural_denominator": 92,
      "l1_unmatched_reference_node_count": 30,
      "l1_unmatched_predicted_node_count": 1,
      "l1_matched_node_count": 9,
      "l1_layer_disagreement_count": 2,
      "l1_unmatched_reference_edge_count": 4,
      "l1_unmatched_predicted_edge_count": 14,
      "l1_comparable_reference_edge_count": 5,
      "l1_comparable_predicted_edge_count": 17,
      "l1_covered_reference_edge_count": 1,
      "l1_supported_predicted_edge_count": 3,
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
      "l1_reference_graph_node_count": 51,
      "l1_reference_unanchored_edge_count": 3,
      "l1_reference_included_container_edge_count": 0,
      "l1_predicted_graph_node_count": 10,
      "l1_predicted_unanchored_edge_count": 9,
      "l1_predicted_included_container_edge_count": 0,
      "l1_god_ratio": 0.1
    },
    "edge_audit": {
      "precision": 0.17647058823529413,
      "recall": 0.2,
      "f1": 0.18750000000000003,
      "reference_edges": [
        [
          "Global::Frontend / Client Layer",
          "Service / Backend Layer::Business Services"
        ],
        [
          "Global::Service / Backend Layer",
          "Infrastructure::Docker Deployment"
        ],
        [
          "Service / Backend Layer::Business Services",
          "Service / Backend Layer::Recommendation Algorithms"
        ],
        [
          "Service / Backend Layer::Recommendation Algorithms",
          "Service / Backend Layer::Backend Framework: Django"
        ],
        [
          "Service / Backend Layer::Recommendation Algorithms",
          "Service / Backend Layer::SQLite Database"
        ]
      ],
      "predicted_edges": [
        [
          "Global::Administrator Portal Service",
          "Global::Artwork Lifecycle & Moderation Service"
        ],
        [
          "Global::Administrator Portal Service",
          "Global::Comments & Discussion Service"
        ],
        [
          "Global::Administrator Portal Service",
          "Global::User Profile & Social Graph Service"
        ],
        [
          "Global::Artwork Lifecycle & Moderation Service",
          "Global::Artwork Catalog & Search Service"
        ],
        [
          "Global::Artwork Lifecycle & Moderation Service",
          "Global::Notification Management Service"
        ],
        [
          "Global::Comments & Discussion Service",
          "Global::Notification Management Service"
        ],
        [
          "Global::Recommendation Engine Service",
          "Global::Artwork Catalog & Search Service"
        ],
        [
          "Global::Recommendation Engine Service",
          "Global::User Profile & Social Graph Service"
        ],
        [
          "Global::Security & API Gateway",
          "Global::Administrator Portal Service"
        ],
        [
          "Global::Security & API Gateway",
          "Global::Artwork Catalog & Search Service"
        ],
        [
          "Global::Security & API Gateway",
          "Global::Artwork Lifecycle & Moderation Service"
        ],
        [
          "Global::Security & API Gateway",
          "Global::Authentication & Identity Service"
        ],
        [
          "Global::Security & API Gateway",
          "Global::Comments & Discussion Service"
        ],
        [
          "Global::Security & API Gateway",
          "Global::Favorites & Collections Service"
        ],
        [
          "Global::Security & API Gateway",
          "Global::Notification Management Service"
        ],
        [
          "Global::Security & API Gateway",
          "Global::Recommendation Engine Service"
        ],
        [
          "Global::Security & API Gateway",
          "Global::User Profile & Social Graph Service"
        ]
      ],
      "covered_reference_edges": [
        [
          "Global::Frontend / Client Layer",
          "Service / Backend Layer::Business Services"
        ]
      ],
      "supported_predicted_edges": [
        [
          "Global::Administrator Portal Service",
          "Global::Artwork Lifecycle & Moderation Service"
        ],
        [
          "Global::Administrator Portal Service",
          "Global::User Profile & Social Graph Service"
        ],
        [
          "Global::Comments & Discussion Service",
          "Global::Notification Management Service"
        ]
      ],
      "unmatched_reference_edges": [
        [
          "Global::Service / Backend Layer",
          "Infrastructure::Docker Deployment"
        ],
        [
          "Service / Backend Layer::Business Services",
          "Service / Backend Layer::Recommendation Algorithms"
        ],
        [
          "Service / Backend Layer::Recommendation Algorithms",
          "Service / Backend Layer::Backend Framework: Django"
        ],
        [
          "Service / Backend Layer::Recommendation Algorithms",
          "Service / Backend Layer::SQLite Database"
        ]
      ],
      "unmatched_predicted_edges": [
        [
          "Global::Administrator Portal Service",
          "Global::Comments & Discussion Service"
        ],
        [
          "Global::Artwork Lifecycle & Moderation Service",
          "Global::Artwork Catalog & Search Service"
        ],
        [
          "Global::Artwork Lifecycle & Moderation Service",
          "Global::Notification Management Service"
        ],
        [
          "Global::Recommendation Engine Service",
          "Global::Artwork Catalog & Search Service"
        ],
        [
          "Global::Recommendation Engine Service",
          "Global::User Profile & Social Graph Service"
        ],
        [
          "Global::Security & API Gateway",
          "Global::Administrator Portal Service"
        ],
        [
          "Global::Security & API Gateway",
          "Global::Artwork Catalog & Search Service"
        ],
        [
          "Global::Security & API Gateway",
          "Global::Artwork Lifecycle & Moderation Service"
        ],
        [
          "Global::Security & API Gateway",
          "Global::Authentication & Identity Service"
        ],
        [
          "Global::Security & API Gateway",
          "Global::Comments & Discussion Service"
        ],
        [
          "Global::Security & API Gateway",
          "Global::Favorites & Collections Service"
        ],
        [
          "Global::Security & API Gateway",
          "Global::Notification Management Service"
        ],
        [
          "Global::Security & API Gateway",
          "Global::Recommendation Engine Service"
        ],
        [
          "Global::Security & API Gateway",
          "Global::User Profile & Social Graph Service"
        ]
      ],
      "internal_reference_edges": [],
      "internal_predicted_edges": [],
      "reference_witnesses": [
        {
          "edge_index": 0,
          "counterpart_index": 0,
          "source_group": 0,
          "target_group": 2
        }
      ],
      "predicted_witnesses": [
        {
          "edge_index": 0,
          "counterpart_index": 0,
          "source_group": 0,
          "target_group": 2
        },
        {
          "edge_index": 2,
          "counterpart_index": 0,
          "source_group": 0,
          "target_group": 8
        },
        {
          "edge_index": 5,
          "counterpart_index": 0,
          "source_group": 4,
          "target_group": 6
        }
      ],
      "reference_endpoint_anchors": {
        "Frontend / Client Layer::Admin System": [
          0
        ],
        "Frontend / Client Layer::Admin System::Admin Login": [
          0
        ],
        "Frontend / Client Layer::Admin System::Audit / Review Works": [
          0
        ],
        "Frontend / Client Layer::Admin System::View User List": [
          0
        ],
        "Frontend / Client Layer::Admin System::View Works List": [
          0
        ],
        "Frontend / Client Layer::Collection System": [
          5
        ],
        "Frontend / Client Layer::Collection System::Add Collection": [
          5
        ],
        "Frontend / Client Layer::Collection System::Collection Category": [
          5
        ],
        "Frontend / Client Layer::Collection System::Edit Collection": [
          5
        ],
        "Frontend / Client Layer::Collection System::Query Collection": [
          5
        ],
        "Frontend / Client Layer::Comment System": [
          4
        ],
        "Frontend / Client Layer::Comment System::Comment on Works": [
          4
        ],
        "Frontend / Client Layer::Comment System::Delete Comment": [
          4
        ],
        "Frontend / Client Layer::Comment System::Delete Reply": [
          4
        ],
        "Frontend / Client Layer::Comment System::Reply to Comment": [
          4
        ],
        "Frontend / Client Layer::Display System": [],
        "Frontend / Client Layer::Display System::Query Upload Progress": [],
        "Frontend / Client Layer::Display System::Query Works": [],
        "Frontend / Client Layer::Display System::Upload Works": [],
        "Frontend / Client Layer::Display System::View Works": [],
        "Frontend / Client Layer::Notification System": [],
        "Frontend / Client Layer::Notification System::Audit Notification": [],
        "Frontend / Client Layer::Notification System::Comment Notification": [],
        "Frontend / Client Layer::Notification System::Private Message - TBD": [],
        "Frontend / Client Layer::Notification System::Reply Notification": [],
        "Frontend / Client Layer::Recommendation System": [],
        "Frontend / Client Layer::Recommendation System::Close Recommendations": [],
        "Frontend / Client Layer::Recommendation System::Hot Recommendations": [],
        "Frontend / Client Layer::Recommendation System::Personalized Recommendations": [],
        "Frontend / Client Layer::User System": [],
        "Frontend / Client Layer::User System::Browse History": [],
        "Frontend / Client Layer::User System::Follow Others": [],
        "Frontend / Client Layer::User System::User Login": [],
        "Frontend / Client Layer::User System::View Home Page": [],
        "Global::Frontend / Client Layer": [
          0,
          4,
          5
        ],
        "Global::Infrastructure": [],
        "Global::Service / Backend Layer": [
          1,
          2,
          3,
          6,
          7,
          8
        ],
        "Infrastructure::Docker Deployment": [],
        "Service / Backend Layer::Backend Framework: Django": [],
        "Service / Backend Layer::Business Services": [
          1,
          2,
          3,
          6,
          8
        ],
        "Service / Backend Layer::Business Services::Account Service": [
          8
        ],
        "Service / Backend Layer::Business Services::Audit Service": [
          2
        ],
        "Service / Backend Layer::Business Services::Authentication Service": [
          3
        ],
        "Service / Backend Layer::Business Services::Notification Service": [
          6
        ],
        "Service / Backend Layer::Business Services::Resource Service": [],
        "Service / Backend Layer::Business Services::Works Service": [
          1
        ],
        "Service / Backend Layer::Recommendation Algorithms": [
          7
        ],
        "Service / Backend Layer::Recommendation Algorithms::Content Heat / Popularity Based": [],
        "Service / Backend Layer::Recommendation Algorithms::Social Relation Based": [],
        "Service / Backend Layer::Recommendation Algorithms::User Collection / History Based": [],
        "Service / Backend Layer::SQLite Database": []
      },
      "predicted_endpoint_anchors": {
        "Global::Administrator Portal Service": [
          0
        ],
        "Global::Artwork Catalog & Search Service": [
          1
        ],
        "Global::Artwork Lifecycle & Moderation Service": [
          2
        ],
        "Global::Authentication & Identity Service": [
          3
        ],
        "Global::Comments & Discussion Service": [
          4
        ],
        "Global::Favorites & Collections Service": [
          5
        ],
        "Global::Notification Management Service": [
          6
        ],
        "Global::Recommendation Engine Service": [
          7
        ],
        "Global::Security & API Gateway": [],
        "Global::User Profile & Social Graph Service": [
          8
        ]
      },
      "reference_unanchored_edges": [
        [
          "Global::Service / Backend Layer",
          "Infrastructure::Docker Deployment"
        ],
        [
          "Service / Backend Layer::Recommendation Algorithms",
          "Service / Backend Layer::Backend Framework: Django"
        ],
        [
          "Service / Backend Layer::Recommendation Algorithms",
          "Service / Backend Layer::SQLite Database"
        ]
      ],
      "predicted_unanchored_edges": [
        [
          "Global::Security & API Gateway",
          "Global::Administrator Portal Service"
        ],
        [
          "Global::Security & API Gateway",
          "Global::Artwork Catalog & Search Service"
        ],
        [
          "Global::Security & API Gateway",
          "Global::Artwork Lifecycle & Moderation Service"
        ],
        [
          "Global::Security & API Gateway",
          "Global::Authentication & Identity Service"
        ],
        [
          "Global::Security & API Gateway",
          "Global::Comments & Discussion Service"
        ],
        [
          "Global::Security & API Gateway",
          "Global::Favorites & Collections Service"
        ],
        [
          "Global::Security & API Gateway",
          "Global::Notification Management Service"
        ],
        [
          "Global::Security & API Gateway",
          "Global::Recommendation Engine Service"
        ],
        [
          "Global::Security & API Gateway",
          "Global::User Profile & Social Graph Service"
        ]
      ]
    },
    "alignment_source": "judge",
    "alignment_file": "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/fase5/resultados/codex/proyectos/Python/prompthub/evidencias_benchmark/l1-09f44fb3fca0a1e2b311be7ae320c17d98d81005a9ed32e3b932d4f94583979b.json",
    "alignment_provenance": {
      "fingerprint": "7c2c8cf2e7d3051c811b86385253425331b44b3fcae8c48287ddd8e936c05777",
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
    "alignment_data_sha256": "622881425e6b380fdead03089a057d8359c233ea192f39b6ec30f1df8f94c41f"
  },
  "l2": {
    "status": "passed",
    "model": "gpt-6.2-sol",
    "source": "judge",
    "evidence_file": "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/fase5/resultados/codex/proyectos/Python/prompthub/evidencias_benchmark/l2-b0b0fcf91b554885e4e57d2faee12ac7e512b24d4d7a024907c4575e500fdbd7.json",
    "metrics": {
      "l2_status": "completed",
      "l2_completeness_score": 2,
      "l2_completeness_reasoning": "Faltan el cliente web, SQLite y el despliegue en Ubuntu con Docker exigidos por C-004, C-007 y C-013. Authentication & Identity no muestra el envío de códigos por correo de FR-001 y FR-005. Artwork Lifecycle & Moderation no muestra la cola persistente ni la consulta de progreso de FR-027, FR-028, FR-032 y DR-004. Notification Management recibe dos dependencias, pero deja sin representar el estado de lectura y el conteo de FR-050 y FR-051. Tampoco aparecen mecanismos para la latencia, el límite de accesos simultáneos, la recuperación, el respaldo externo ni la conservación de logs.",
      "l2_faithfulness_score": 2,
      "l2_faithfulness_reasoning": "Security & API Gateway introduce un punto de entrada central que NFR-009 y NFR-010 no especifican. Las 17 relaciones incorporan alguna decisión sin respaldo sobre REST, gRPC, Event/PubSub o su aplicación a enlaces internos. FR-050 sí sustenta la reacción a comentarios, respuestas y cambios de revisión, pero deja abierta la forma de implementarla. Las funciones de los otros nueve componentes tienen respaldo como responsabilidades lógicas. Para la tasa de inferencia se contó cada nodo y cada relación una sola vez. Se marcaron el gateway y las 17 relaciones por contener al menos una afirmación sin respaldo, lo que da 18 de 27 elementos.",
      "l2_architectural_rationality_score": 2,
      "l2_architectural_rationality_reasoning": "Los diez componentes están en el mismo nivel y carecen de límites que distingan el front-end, el back-end y el soporte algorítmico exigidos por la perspectiva del producto y C-004 a C-006. El flujo de Recommendation Engine hacia el catálogo y el perfil deja sin explicar cómo accede a los favoritos y al historial de DR-012 o cómo aplica la preferencia de FR-049. Sin una ruta de persistencia, no se puede seguir la actualización del estado de revisión ni la creación de la notificación y el incremento del conteo tras el evento. Las dependencias del gateway tampoco muestran dónde se aplican los controles de autorización, concurrencia o recuperación.",
      "l2_traceability_score": 1,
      "l2_traceability_reasoning": "Ningún nodo ni relación cita un ID de requisito. Se pueden reconstruir vínculos por el nombre, como Artwork Catalog & Search con FR-030 y FR-031 y Favorites & Collections con FR-033 a FR-042. Para las flechas hacia Notification Management, FR-050 respalda la dependencia funcional, pero no el rótulo Event/PubSub. Sin referencias explícitas, el lector debe reconstruir qué requisito sustenta cada responsabilidad y qué parte del enlace es una decisión añadida.",
      "l2_readability_score": 3,
      "l2_readability_reasoning": "El diagrama es plano y mezcla funciones de negocio, seguridad de entrada y soporte algorítmico sin agrupaciones. No se distingue si Administrator Portal representa una interfaz o un servicio de negocio. Las etiquetas de protocolo dominan las flechas y dejan implícitos su propósito y dirección semántica. Por ejemplo, no se distingue si Artwork Lifecycle publica una actualización para el catálogo o le envía una orden. Los nombres de los dominios siguen siendo reconocibles y las dependencias se pueden recorrer.",
      "l2_asr_coverage": 0.1389,
      "l2_unsupported_inference_rate": 0.6667,
      "l2_raw_json": "{\"scores\": {\"completeness\": {\"score\": 2, \"reasoning\": \"Faltan el cliente web, SQLite y el despliegue en Ubuntu con Docker exigidos por C-004, C-007 y C-013. Authentication & Identity no muestra el envío de códigos por correo de FR-001 y FR-005. Artwork Lifecycle & Moderation no muestra la cola persistente ni la consulta de progreso de FR-027, FR-028, FR-032 y DR-004. Notification Management recibe dos dependencias, pero deja sin representar el estado de lectura y el conteo de FR-050 y FR-051. Tampoco aparecen mecanismos para la latencia, el límite de accesos simultáneos, la recuperación, el respaldo externo ni la conservación de logs.\"}, \"faithfulness\": {\"score\": 2, \"reasoning\": \"Security & API Gateway introduce un punto de entrada central que NFR-009 y NFR-010 no especifican. Las 17 relaciones incorporan alguna decisión sin respaldo sobre REST, gRPC, Event/PubSub o su aplicación a enlaces internos. FR-050 sí sustenta la reacción a comentarios, respuestas y cambios de revisión, pero deja abierta la forma de implementarla. Las funciones de los otros nueve componentes tienen respaldo como responsabilidades lógicas. Para la tasa de inferencia se contó cada nodo y cada relación una sola vez. Se marcaron el gateway y las 17 relaciones por contener al menos una afirmación sin respaldo, lo que da 18 de 27 elementos.\"}, \"architectural_rationality\": {\"score\": 2, \"reasoning\": \"Los diez componentes están en el mismo nivel y carecen de límites que distingan el front-end, el back-end y el soporte algorítmico exigidos por la perspectiva del producto y C-004 a C-006. El flujo de Recommendation Engine hacia el catálogo y el perfil deja sin explicar cómo accede a los favoritos y al historial de DR-012 o cómo aplica la preferencia de FR-049. Sin una ruta de persistencia, no se puede seguir la actualización del estado de revisión ni la creación de la notificación y el incremento del conteo tras el evento. Las dependencias del gateway tampoco muestran dónde se aplican los controles de autorización, concurrencia o recuperación.\"}, \"traceability\": {\"score\": 1, \"reasoning\": \"Ningún nodo ni relación cita un ID de requisito. Se pueden reconstruir vínculos por el nombre, como Artwork Catalog & Search con FR-030 y FR-031 y Favorites & Collections con FR-033 a FR-042. Para las flechas hacia Notification Management, FR-050 respalda la dependencia funcional, pero no el rótulo Event/PubSub. Sin referencias explícitas, el lector debe reconstruir qué requisito sustenta cada responsabilidad y qué parte del enlace es una decisión añadida.\"}, \"readability\": {\"score\": 3, \"reasoning\": \"El diagrama es plano y mezcla funciones de negocio, seguridad de entrada y soporte algorítmico sin agrupaciones. No se distingue si Administrator Portal representa una interfaz o un servicio de negocio. Las etiquetas de protocolo dominan las flechas y dejan implícitos su propósito y dirección semántica. Por ejemplo, no se distingue si Artwork Lifecycle publica una actualización para el catálogo o le envía una orden. Los nombres de los dominios siguen siendo reconocibles y las dependencias se pueden recorrer.\"}}, \"metrics\": {\"asr_coverage\": 0.1389, \"unsupported_inference_rate\": 0.6667}}",
      "l2_raw_response": "{\n  \"scores\": {\n    \"completeness\": {\n      \"score\": 2,\n      \"reasoning\": \"Faltan el cliente web, SQLite y el despliegue en Ubuntu con Docker exigidos por C-004, C-007 y C-013. Authentication & Identity no muestra el envío de códigos por correo de FR-001 y FR-005. Artwork Lifecycle & Moderation no muestra la cola persistente ni la consulta de progreso de FR-027, FR-028, FR-032 y DR-004. Notification Management recibe dos dependencias, pero deja sin representar el estado de lectura y el conteo de FR-050 y FR-051. Tampoco aparecen mecanismos para la latencia, el límite de accesos simultáneos, la recuperación, el respaldo externo ni la conservación de logs.\"\n    },\n    \"faithfulness\": {\n      \"score\": 2,\n      \"reasoning\": \"Security & API Gateway introduce un punto de entrada central que NFR-009 y NFR-010 no especifican. Las 17 relaciones incorporan alguna decisión sin respaldo sobre REST, gRPC, Event/PubSub o su aplicación a enlaces internos. FR-050 sí sustenta la reacción a comentarios, respuestas y cambios de revisión, pero deja abierta la forma de implementarla. Las funciones de los otros nueve componentes tienen respaldo como responsabilidades lógicas. Para la tasa de inferencia se contó cada nodo y cada relación una sola vez. Se marcaron el gateway y las 17 relaciones por contener al menos una afirmación sin respaldo, lo que da 18 de 27 elementos.\"\n    },\n    \"architectural_rationality\": {\n      \"score\": 2,\n      \"reasoning\": \"Los diez componentes están en el mismo nivel y carecen de límites que distingan el front-end, el back-end y el soporte algorítmico exigidos por la perspectiva del producto y C-004 a C-006. El flujo de Recommendation Engine hacia el catálogo y el perfil deja sin explicar cómo accede a los favoritos y al historial de DR-012 o cómo aplica la preferencia de FR-049. Sin una ruta de persistencia, no se puede seguir la actualización del estado de revisión ni la creación de la notificación y el incremento del conteo tras el evento. Las dependencias del gateway tampoco muestran dónde se aplican los controles de autorización, concurrencia o recuperación.\"\n    },\n    \"traceability\": {\n      \"score\": 1,\n      \"reasoning\": \"Ningún nodo ni relación cita un ID de requisito. Se pueden reconstruir vínculos por el nombre, como Artwork Catalog & Search con FR-030 y FR-031 y Favorites & Collections con FR-033 a FR-042. Para las flechas hacia Notification Management, FR-050 respalda la dependencia funcional, pero no el rótulo Event/PubSub. Sin referencias explícitas, el lector debe reconstruir qué requisito sustenta cada responsabilidad y qué parte del enlace es una decisión añadida.\"\n    },\n    \"readability\": {\n      \"score\": 3,\n      \"reasoning\": \"El diagrama es plano y mezcla funciones de negocio, seguridad de entrada y soporte algorítmico sin agrupaciones. No se distingue si Administrator Portal representa una interfaz o un servicio de negocio. Las etiquetas de protocolo dominan las flechas y dejan implícitos su propósito y dirección semántica. Por ejemplo, no se distingue si Artwork Lifecycle publica una actualización para el catálogo o le envía una orden. Los nombres de los dominios siguen siendo reconocibles y las dependencias se pueden recorrer.\"\n    }\n  },\n  \"metrics\": {\n    \"asr_coverage\": 0.1389,\n    \"unsupported_inference_rate\": 0.6667\n  }\n}",
      "l2_normalized_json": "{\"scores\": {\"completeness\": {\"score\": 2, \"reasoning\": \"Faltan el cliente web, SQLite y el despliegue en Ubuntu con Docker exigidos por C-004, C-007 y C-013. Authentication & Identity no muestra el envío de códigos por correo de FR-001 y FR-005. Artwork Lifecycle & Moderation no muestra la cola persistente ni la consulta de progreso de FR-027, FR-028, FR-032 y DR-004. Notification Management recibe dos dependencias, pero deja sin representar el estado de lectura y el conteo de FR-050 y FR-051. Tampoco aparecen mecanismos para la latencia, el límite de accesos simultáneos, la recuperación, el respaldo externo ni la conservación de logs.\"}, \"faithfulness\": {\"score\": 2, \"reasoning\": \"Security & API Gateway introduce un punto de entrada central que NFR-009 y NFR-010 no especifican. Las 17 relaciones incorporan alguna decisión sin respaldo sobre REST, gRPC, Event/PubSub o su aplicación a enlaces internos. FR-050 sí sustenta la reacción a comentarios, respuestas y cambios de revisión, pero deja abierta la forma de implementarla. Las funciones de los otros nueve componentes tienen respaldo como responsabilidades lógicas. Para la tasa de inferencia se contó cada nodo y cada relación una sola vez. Se marcaron el gateway y las 17 relaciones por contener al menos una afirmación sin respaldo, lo que da 18 de 27 elementos.\"}, \"architectural_rationality\": {\"score\": 2, \"reasoning\": \"Los diez componentes están en el mismo nivel y carecen de límites que distingan el front-end, el back-end y el soporte algorítmico exigidos por la perspectiva del producto y C-004 a C-006. El flujo de Recommendation Engine hacia el catálogo y el perfil deja sin explicar cómo accede a los favoritos y al historial de DR-012 o cómo aplica la preferencia de FR-049. Sin una ruta de persistencia, no se puede seguir la actualización del estado de revisión ni la creación de la notificación y el incremento del conteo tras el evento. Las dependencias del gateway tampoco muestran dónde se aplican los controles de autorización, concurrencia o recuperación.\"}, \"traceability\": {\"score\": 1, \"reasoning\": \"Ningún nodo ni relación cita un ID de requisito. Se pueden reconstruir vínculos por el nombre, como Artwork Catalog & Search con FR-030 y FR-031 y Favorites & Collections con FR-033 a FR-042. Para las flechas hacia Notification Management, FR-050 respalda la dependencia funcional, pero no el rótulo Event/PubSub. Sin referencias explícitas, el lector debe reconstruir qué requisito sustenta cada responsabilidad y qué parte del enlace es una decisión añadida.\"}, \"readability\": {\"score\": 3, \"reasoning\": \"El diagrama es plano y mezcla funciones de negocio, seguridad de entrada y soporte algorítmico sin agrupaciones. No se distingue si Administrator Portal representa una interfaz o un servicio de negocio. Las etiquetas de protocolo dominan las flechas y dejan implícitos su propósito y dirección semántica. Por ejemplo, no se distingue si Artwork Lifecycle publica una actualización para el catálogo o le envía una orden. Los nombres de los dominios siguen siendo reconocibles y las dependencias se pueden recorrer.\"}}, \"metrics\": {\"asr_coverage\": 0.1389, \"unsupported_inference_rate\": 0.6667}}",
      "l2_format_repaired": false,
      "l2_error": null,
      "l2_requirement_coverage": 1.0,
      "l2_requirement_coverage_percent": 100.0,
      "l2_requirement_coverage_status": "completed",
      "l2_requirement_coverage_error": null,
      "l2_requirement_coverage_version": "reqcov-main-responsibility-v1",
      "l2_requirement_count": 10,
      "l2_covered_requirement_count": 10,
      "l2_requirement_assessments_json": "[{\"req_id\": \"prompthub-R001\", \"main_responsibility\": \"Manage user account identity and credentials across registration, sign-in, sign-out, password changes, and recovery.\", \"covered\": 1, \"evidence\": [\"component \\\"Authentication & Identity Service\\\" as authidentityservice\"], \"reason\": \"The dedicated service gives account identity and credential handling an architectural home.\"}, {\"req_id\": \"prompthub-R002\", \"main_responsibility\": \"Authenticate administrator sessions and provide administrative access to user and artwork lists.\", \"covered\": 1, \"evidence\": [\"component \\\"Administrator Portal Service\\\" as adminportalservice\", \"securityedgegateway --> adminportalservice : HTTPS/REST\", \"securityedgegateway --> authidentityservice : HTTPS/gRPC\", \"adminportalservice --> userprofileservice : gRPC\", \"adminportalservice --> artworklifecycleservice : gRPC\"], \"reason\": \"The gateway connects the administrator portal and authentication service, and the portal connects to the services that handle users and artworks.\"}, {\"req_id\": \"prompthub-R003\", \"main_responsibility\": \"Manage user profiles and follow relationships, including profile maintenance and access to uploaded works and browsing history.\", \"covered\": 1, \"evidence\": [\"component \\\"User Profile & Social Graph Service\\\" as userprofileservice\"], \"reason\": \"The service explicitly owns user profiles and the social graph, representing profile management and follow relationships.\"}, {\"req_id\": \"prompthub-R004\", \"main_responsibility\": \"Manage the artwork submission lifecycle, including changes to uploaded works, review progress, and administrator approval or rejection.\", \"covered\": 1, \"evidence\": [\"component \\\"Artwork Lifecycle & Moderation Service\\\" as artworklifecycleservice\", \"adminportalservice --> artworklifecycleservice : gRPC\"], \"reason\": \"The service owns the artwork lifecycle and moderation, and the administrator portal connects to it for the administrative side of the workflow.\"}, {\"req_id\": \"prompthub-R005\", \"main_responsibility\": \"Provide artwork discovery and retrieval through browsing, search, sorting, filtering, and detail lookup.\", \"covered\": 1, \"evidence\": [\"component \\\"Artwork Catalog & Search Service\\\" as artworkcatalogsearchservice\"], \"reason\": \"The artwork catalog and search service explicitly represents artwork discovery and retrieval.\"}, {\"req_id\": \"prompthub-R006\", \"main_responsibility\": \"Recommend popular and personalized artworks and let users disable personalization.\", \"covered\": 1, \"evidence\": [\"component \\\"Recommendation Engine Service\\\" as recommendationservice\", \"recommendationservice --> artworkcatalogsearchservice : gRPC\", \"recommendationservice --> userprofileservice : gRPC\"], \"reason\": \"The recommendation engine owns artwork recommendations and connects to the catalog and user profiles, providing an architectural basis for personalization.\"}, {\"req_id\": \"prompthub-R007\", \"main_responsibility\": \"Manage artwork favorites and their collections, including visibility and access to shared favorites.\", \"covered\": 1, \"evidence\": [\"component \\\"Favorites & Collections Service\\\" as favoritesservice\"], \"reason\": \"The dedicated service explicitly owns both favorites and the collections that organize them.\"}, {\"req_id\": \"prompthub-R008\", \"main_responsibility\": \"Manage comments and replies, support administrator moderation, and create notifications from discussion and artwork review events.\", \"covered\": 1, \"evidence\": [\"component \\\"Comments & Discussion Service\\\" as commentdiscussionservice\", \"adminportalservice --> commentdiscussionservice : gRPC\", \"artworklifecycleservice --> notificationservice : Event/PubSub\", \"commentdiscussionservice --> notificationservice : Event/PubSub\"], \"reason\": \"The administrator portal connects to the discussion service, and both discussion and artwork lifecycle services send events to notification management.\"}, {\"req_id\": \"prompthub-R009\", \"main_responsibility\": \"Manage user notifications, including unread retrieval, read-state changes, and deletion.\", \"covered\": 1, \"evidence\": [\"component \\\"Notification Management Service\\\" as notificationservice\", \"securityedgegateway --> notificationservice : HTTPS/REST\"], \"reason\": \"The dedicated service owns notification management and is reachable through the API gateway.\"}, {\"req_id\": \"prompthub-R010\", \"main_responsibility\": \"Protect web requests, authenticated operations, and sensitive user data through transport security, server-side safeguards, dependency checks, encryption, and revalidation.\", \"covered\": 1, \"evidence\": [\"component \\\"Security & API Gateway\\\" as securityedgegateway\", \"component \\\"Authentication & Identity Service\\\" as authidentityservice\", \"securityedgegateway --> authidentityservice : HTTPS/gRPC\", \"securityedgegateway --> userprofileservice : HTTPS/REST\"], \"reason\": \"The gateway’s HTTPS connections and dedicated authentication service provide concrete architectural support for secure transport and operation authentication.\"}]",
      "l2_requirement_coverage_raw_response": "{\n  \"requirement_assessments\": [\n    {\n      \"req_id\": \"prompthub-R001\",\n      \"main_responsibility\": \"Manage user account identity and credentials across registration, sign-in, sign-out, password changes, and recovery.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"Authentication & Identity Service\\\" as authidentityservice\"\n      ],\n      \"reason\": \"The dedicated service gives account identity and credential handling an architectural home.\"\n    },\n    {\n      \"req_id\": \"prompthub-R002\",\n      \"main_responsibility\": \"Authenticate administrator sessions and provide administrative access to user and artwork lists.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"Administrator Portal Service\\\" as adminportalservice\",\n        \"securityedgegateway --> adminportalservice : HTTPS/REST\",\n        \"securityedgegateway --> authidentityservice : HTTPS/gRPC\",\n        \"adminportalservice --> userprofileservice : gRPC\",\n        \"adminportalservice --> artworklifecycleservice : gRPC\"\n      ],\n      \"reason\": \"The gateway connects the administrator portal and authentication service, and the portal connects to the services that handle users and artworks.\"\n    },\n    {\n      \"req_id\": \"prompthub-R003\",\n      \"main_responsibility\": \"Manage user profiles and follow relationships, including profile maintenance and access to uploaded works and browsing history.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"User Profile & Social Graph Service\\\" as userprofileservice\"\n      ],\n      \"reason\": \"The service explicitly owns user profiles and the social graph, representing profile management and follow relationships.\"\n    },\n    {\n      \"req_id\": \"prompthub-R004\",\n      \"main_responsibility\": \"Manage the artwork submission lifecycle, including changes to uploaded works, review progress, and administrator approval or rejection.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"Artwork Lifecycle & Moderation Service\\\" as artworklifecycleservice\",\n        \"adminportalservice --> artworklifecycleservice : gRPC\"\n      ],\n      \"reason\": \"The service owns the artwork lifecycle and moderation, and the administrator portal connects to it for the administrative side of the workflow.\"\n    },\n    {\n      \"req_id\": \"prompthub-R005\",\n      \"main_responsibility\": \"Provide artwork discovery and retrieval through browsing, search, sorting, filtering, and detail lookup.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"Artwork Catalog & Search Service\\\" as artworkcatalogsearchservice\"\n      ],\n      \"reason\": \"The artwork catalog and search service explicitly represents artwork discovery and retrieval.\"\n    },\n    {\n      \"req_id\": \"prompthub-R006\",\n      \"main_responsibility\": \"Recommend popular and personalized artworks and let users disable personalization.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"Recommendation Engine Service\\\" as recommendationservice\",\n        \"recommendationservice --> artworkcatalogsearchservice : gRPC\",\n        \"recommendationservice --> userprofileservice : gRPC\"\n      ],\n      \"reason\": \"The recommendation engine owns artwork recommendations and connects to the catalog and user profiles, providing an architectural basis for personalization.\"\n    },\n    {\n      \"req_id\": \"prompthub-R007\",\n      \"main_responsibility\": \"Manage artwork favorites and their collections, including visibility and access to shared favorites.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"Favorites & Collections Service\\\" as favoritesservice\"\n      ],\n      \"reason\": \"The dedicated service explicitly owns both favorites and the collections that organize them.\"\n    },\n    {\n      \"req_id\": \"prompthub-R008\",\n      \"main_responsibility\": \"Manage comments and replies, support administrator moderation, and create notifications from discussion and artwork review events.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"Comments & Discussion Service\\\" as commentdiscussionservice\",\n        \"adminportalservice --> commentdiscussionservice : gRPC\",\n        \"artworklifecycleservice --> notificationservice : Event/PubSub\",\n        \"commentdiscussionservice --> notificationservice : Event/PubSub\"\n      ],\n      \"reason\": \"The administrator portal connects to the discussion service, and both discussion and artwork lifecycle services send events to notification management.\"\n    },\n    {\n      \"req_id\": \"prompthub-R009\",\n      \"main_responsibility\": \"Manage user notifications, including unread retrieval, read-state changes, and deletion.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"Notification Management Service\\\" as notificationservice\",\n        \"securityedgegateway --> notificationservice : HTTPS/REST\"\n      ],\n      \"reason\": \"The dedicated service owns notification management and is reachable through the API gateway.\"\n    },\n    {\n      \"req_id\": \"prompthub-R010\",\n      \"main_responsibility\": \"Protect web requests, authenticated operations, and sensitive user data through transport security, server-side safeguards, dependency checks, encryption, and revalidation.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"Security & API Gateway\\\" as securityedgegateway\",\n        \"component \\\"Authentication & Identity Service\\\" as authidentityservice\",\n        \"securityedgegateway --> authidentityservice : HTTPS/gRPC\",\n        \"securityedgegateway --> userprofileservice : HTTPS/REST\"\n      ],\n      \"reason\": \"The gateway’s HTTPS connections and dedicated authentication service provide concrete architectural support for secure transport and operation authentication.\"\n    }\n  ]\n}",
      "l2_input_signature": "a7257248df293f2e753033ef22d24dc54a952cd2c33cb0f37910acd9f238090a",
      "judge_metadata": {
        "transport": "codex-cli",
        "auth": "chatgpt",
        "model": "gpt-6.2-sol",
        "reasoning_effort": "medium"
      }
    }
  },
  "hashes": {
    "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/R2ABench/Dataset/E-R2A/Python/prompthub/req_final.jsonl": "eb38cd53e7c957f16de84ed3c3225242a6ca57ea3c84b5dcb345ed609e25638e",
    "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/R2ABench/Dataset/E-R2A/Python/prompthub/AD/ad.puml": "3c6c50970fc0df13e4df1403c01fb55896af20519b146de31ec62a95c620fc17",
    "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/salidas_evaluacion/Python/prompthub/3_modelo_validado.json": "50b0756e7cf30ec7b23169ca84b98727cf788fc3e5c1b7bc2394527cd32832ef",
    "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/salidas_evaluacion/Python/prompthub/4_codigo_final.puml": "155990f1170f15e28c4efa2de5d5b4d66352008b1d5715b8313c4c2e496df5b9",
    "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/R2ABench/Dataset/E-R2A/Python/prompthub/checked_srs.md": "1cd003dee0fa1708c6c873ca0447a41196b46960fc49d1f4151e5a3ff9be81e9"
  }
}
```


## Tabla comparativa

| # | Lenguaje | Proyecto | Estado operativo | \|R\| entrada | \|R_A\| | \|C\| | \|K\| | Cobertura(R_A) | Revisión estructural | Render SVG | Nodos GT | Relaciones GT | \|C\|/Nodos GT | \|K\|/Rel. GT |
|---:|---|---|---|---:|---:|---:|---:|---:|:---:|:---:|---:|---:|---:|---:|
| 1 | Python | prompthub | F3 aceptado | 10 | 10 | 10 | 17 | 100.0 % | Conforme | — | 51 | 5 | 0.20 | 3.40 |
| | | **Promedio** | | 10 | 10 | 10 | 17 | 100.0 % | | | 51 | 5 | 0.20 | 3.40 |

## Evaluación R2ABench

L1 jerárquico usa proporciones de 0 a 1. Las cinco dimensiones de L2 usan escala de 1 a 5. ReqCov se informa en porcentaje.

| Proyecto | L1 | Precisión | Recall | F1 | L2 | Completitud | Fidelidad al SRS | Racionalidad | Trazabilidad | Legibilidad | ReqCov % |
|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|
| Python/prompthub | passed | 0.176 | 0.200 | 0.188 | passed | 2 | 2 | 2 | 1 | 3 | 100.0 |

## Estadísticas descriptivas

| Métrica | n | Media | Mediana | Mín. | Máx. |
|---|---:|---:|---:|---:|---:|
| \|R_A\| (requisitos del modelo) | 1 | 10.0 | 10.0 | 10.0 | 10.0 |
| \|C\| (componentes generados) | 1 | 10.0 | 10.0 | 10.0 | 10.0 |
| \|K\| (conectores generados) | 1 | 17.0 | 17.0 | 17.0 | 17.0 |
| Cobertura(R_A) % | 1 | 100.0 | 100.0 | 100.0 | 100.0 |
| Nodos GT | 1 | 51.0 | 51.0 | 51.0 | 51.0 |
| Relaciones GT | 1 | 5.0 | 5.0 | 5.0 | 5.0 |
| \|C\| / Nodos GT | 1 | 0.20 | 0.20 | 0.20 | 0.20 |
| \|K\| / Relaciones GT | 1 | 3.40 | 3.40 | 3.40 | 3.40 |

## Desglose del Ground Truth (`AD/ad.puml`)

| Proyecto | `rectangle` | `component` | `database` | `package` | `node` | `interface` | **Nodos** | `-->` | `..>` | `--` | `..` | **Relaciones** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| prompthub | 13 | 0 | 1 | 0 | 37 | 0 | **51** | 4 | 1 | 0 | 0 | **5** |
| **Promedio** | 13.0 | 0.0 | 1.0 | 0.0 | 37.0 | 0.0 | 51.0 | 4.0 | 1.0 | 0.0 | 0.0 | 5.0 |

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
