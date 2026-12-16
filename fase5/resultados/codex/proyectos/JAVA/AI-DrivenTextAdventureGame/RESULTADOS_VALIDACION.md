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
| JAVA/AI-DrivenTextAdventureGame | passed | passed | passed | passed | not_run | not_run | passed | passed | passed |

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

#### JAVA/AI-DrivenTextAdventureGame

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
      "COMP-ADMIN-SVC": "COMPADMINSVC",
      "COMP-API-GATEWAY": "COMPAPIGATEWAY",
      "COMP-AUDIT-MONITOR": "COMPAUDITMONITOR",
      "COMP-AUTH-SVC": "COMPAUTHSVC",
      "COMP-CLIENT-UI": "COMPCLIENTUI",
      "COMP-COMMUNITY-SVC": "COMPCOMMUNITYSVC",
      "COMP-DATA-STORE": "COMPDATASTORE",
      "COMP-GAME-ENGINE": "COMPGAMEENGINE",
      "COMP-NOTIFICATION-SVC": "COMPNOTIFICATIONSVC",
      "COMP-PROFILE-SVC": "COMPPROFILESVC",
      "COMP-SAVE-MGR": "COMPSAVEMGR"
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
      "l1_reference_node_count": 20,
      "l1_predicted_node_count": 11,
      "l1_reference_edge_count": 5,
      "l1_predicted_edge_count": 18,
      "l1_node_coverage": 0.5,
      "l1_gen_precision": 1.0,
      "l1_edge_precision": 0.133333,
      "l1_edge_recall": 0.2,
      "l1_edge_f1": 0.16,
      "l1_boundary_accuracy": 1.0,
      "l1_matched_group_count": 8,
      "l1_structural_similarity": 52.542373,
      "l1_structural_discrepancy": 28,
      "l1_structural_denominator": 59,
      "l1_unmatched_reference_node_count": 11,
      "l1_unmatched_predicted_node_count": 0,
      "l1_matched_node_count": 11,
      "l1_layer_disagreement_count": 0,
      "l1_unmatched_reference_edge_count": 4,
      "l1_unmatched_predicted_edge_count": 13,
      "l1_comparable_reference_edge_count": 5,
      "l1_comparable_predicted_edge_count": 15,
      "l1_covered_reference_edge_count": 1,
      "l1_supported_predicted_edge_count": 2,
      "l1_excluded_internal_reference_edge_count": 0,
      "l1_excluded_internal_predicted_edge_count": 3,
      "l1_reference_grouping_node_count": 5,
      "l1_reference_container_edge_count": 5,
      "l1_reference_undirected_edge_count": 5,
      "l1_reference_duplicate_edge_count": 0,
      "l1_reference_layout_edge_count": 0,
      "l1_predicted_grouping_node_count": 0,
      "l1_predicted_container_edge_count": 0,
      "l1_predicted_undirected_edge_count": 0,
      "l1_predicted_duplicate_edge_count": 0,
      "l1_predicted_layout_edge_count": 0,
      "l1_alignment_metric_version": "l1-correspondence-v2",
      "l1_reference_graph_node_count": 25,
      "l1_reference_unanchored_edge_count": 3,
      "l1_reference_included_container_edge_count": 5,
      "l1_predicted_graph_node_count": 11,
      "l1_predicted_unanchored_edge_count": 0,
      "l1_predicted_included_container_edge_count": 0,
      "l1_god_ratio": 0.090909
    },
    "edge_audit": {
      "precision": 0.13333333333333333,
      "recall": 0.2,
      "f1": 0.16,
      "reference_edges": [
        [
          "Global::Business Layer",
          "Global::Data Layer"
        ],
        [
          "Global::Business Layer",
          "Presentation Layer::Template Rendering"
        ],
        [
          "Global::Data Layer",
          "Database Layer::MySQL"
        ],
        [
          "Global::Frontend UI Layer",
          "Global::Presentation Layer"
        ],
        [
          "Presentation Layer::Ajax Interaction",
          "Global::Business Layer"
        ]
      ],
      "predicted_edges": [
        [
          "Global::API Gateway & Security Proxy",
          "Global::AI Text-Adventure Engine"
        ],
        [
          "Global::API Gateway & Security Proxy",
          "Global::Admin Management & Moderation Service"
        ],
        [
          "Global::API Gateway & Security Proxy",
          "Global::Audit Logging & Observability Platform"
        ],
        [
          "Global::API Gateway & Security Proxy",
          "Global::Community & Interaction Service"
        ],
        [
          "Global::API Gateway & Security Proxy",
          "Global::Game Save Management Service"
        ],
        [
          "Global::API Gateway & Security Proxy",
          "Global::Notification Service"
        ],
        [
          "Global::API Gateway & Security Proxy",
          "Global::User Profile & History Service"
        ],
        [
          "Global::Admin Management & Moderation Service",
          "Global::Audit Logging & Observability Platform"
        ],
        [
          "Global::Admin Management & Moderation Service",
          "Global::Notification Service"
        ],
        [
          "Global::Admin Management & Moderation Service",
          "Global::User Profile & History Service"
        ],
        [
          "Global::Authentication & Access Control Service",
          "Global::Encrypted Persistence Store"
        ],
        [
          "Global::Community & Interaction Service",
          "Global::Encrypted Persistence Store"
        ],
        [
          "Global::Community & Interaction Service",
          "Global::Notification Service"
        ],
        [
          "Global::Cross-Platform Responsive Client",
          "Global::API Gateway & Security Proxy"
        ],
        [
          "Global::Game Save Management Service",
          "Global::Encrypted Persistence Store"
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
          "Global::Community & Interaction Service",
          "Global::Encrypted Persistence Store"
        ],
        [
          "Global::Game Save Management Service",
          "Global::Encrypted Persistence Store"
        ]
      ],
      "unmatched_reference_edges": [
        [
          "Global::Business Layer",
          "Presentation Layer::Template Rendering"
        ],
        [
          "Global::Data Layer",
          "Database Layer::MySQL"
        ],
        [
          "Global::Frontend UI Layer",
          "Global::Presentation Layer"
        ],
        [
          "Presentation Layer::Ajax Interaction",
          "Global::Business Layer"
        ]
      ],
      "unmatched_predicted_edges": [
        [
          "Global::API Gateway & Security Proxy",
          "Global::AI Text-Adventure Engine"
        ],
        [
          "Global::API Gateway & Security Proxy",
          "Global::Admin Management & Moderation Service"
        ],
        [
          "Global::API Gateway & Security Proxy",
          "Global::Audit Logging & Observability Platform"
        ],
        [
          "Global::API Gateway & Security Proxy",
          "Global::Community & Interaction Service"
        ],
        [
          "Global::API Gateway & Security Proxy",
          "Global::Game Save Management Service"
        ],
        [
          "Global::API Gateway & Security Proxy",
          "Global::Notification Service"
        ],
        [
          "Global::API Gateway & Security Proxy",
          "Global::User Profile & History Service"
        ],
        [
          "Global::Admin Management & Moderation Service",
          "Global::Audit Logging & Observability Platform"
        ],
        [
          "Global::Admin Management & Moderation Service",
          "Global::Notification Service"
        ],
        [
          "Global::Admin Management & Moderation Service",
          "Global::User Profile & History Service"
        ],
        [
          "Global::Authentication & Access Control Service",
          "Global::Encrypted Persistence Store"
        ],
        [
          "Global::Community & Interaction Service",
          "Global::Notification Service"
        ],
        [
          "Global::Cross-Platform Responsive Client",
          "Global::API Gateway & Security Proxy"
        ]
      ],
      "internal_reference_edges": [],
      "internal_predicted_edges": [
        [
          "Global::AI Text-Adventure Engine",
          "Global::Game Save Management Service"
        ],
        [
          "Global::API Gateway & Security Proxy",
          "Global::Authentication & Access Control Service"
        ],
        [
          "Global::Admin Management & Moderation Service",
          "Global::Community & Interaction Service"
        ]
      ],
      "reference_witnesses": [
        {
          "edge_index": 0,
          "counterpart_index": 11,
          "source_group": 0,
          "target_group": 4
        }
      ],
      "predicted_witnesses": [
        {
          "edge_index": 11,
          "counterpart_index": 0,
          "source_group": 0,
          "target_group": 4
        },
        {
          "edge_index": 14,
          "counterpart_index": 0,
          "source_group": 1,
          "target_group": 4
        }
      ],
      "reference_endpoint_anchors": {
        "Business Layer::Spring Boot": [
          0,
          1,
          2,
          3
        ],
        "Business Layer::Spring Boot::Community Management": [
          0
        ],
        "Business Layer::Spring Boot::Favorites Module": [],
        "Business Layer::Spring Boot::Game System": [
          1
        ],
        "Business Layer::Spring Boot::Notification Module": [
          2
        ],
        "Business Layer::Spring Boot::User Management": [
          3
        ],
        "Data Layer::Data Caching": [],
        "Data Layer::Read/Write Database": [],
        "Data Layer::Storage": [
          4
        ],
        "Database Layer::MySQL": [
          4
        ],
        "Frontend UI Layer::TypeScript": [],
        "Frontend UI Layer::Vite2": [],
        "Frontend UI Layer::Vue3": [
          5
        ],
        "Frontend UI Layer::element-plus": [],
        "Global::Business Layer": [
          0,
          1,
          2,
          3
        ],
        "Global::Data Layer": [
          4
        ],
        "Global::Database Layer": [
          4
        ],
        "Global::Frontend UI Layer": [
          5
        ],
        "Global::Log Recording": [
          6
        ],
        "Global::Permission Control": [
          7
        ],
        "Global::Presentation Layer": [],
        "Presentation Layer::Ajax Interaction": [],
        "Presentation Layer::Ajax Interaction::GET Request": [],
        "Presentation Layer::Ajax Interaction::POST Request": [],
        "Presentation Layer::Template Rendering": []
      },
      "predicted_endpoint_anchors": {
        "Global::AI Text-Adventure Engine": [
          1
        ],
        "Global::API Gateway & Security Proxy": [
          7
        ],
        "Global::Admin Management & Moderation Service": [
          0
        ],
        "Global::Audit Logging & Observability Platform": [
          6
        ],
        "Global::Authentication & Access Control Service": [
          7
        ],
        "Global::Community & Interaction Service": [
          0
        ],
        "Global::Cross-Platform Responsive Client": [
          5
        ],
        "Global::Encrypted Persistence Store": [
          4
        ],
        "Global::Game Save Management Service": [
          1
        ],
        "Global::Notification Service": [
          2
        ],
        "Global::User Profile & History Service": [
          3
        ]
      },
      "reference_unanchored_edges": [
        [
          "Global::Business Layer",
          "Presentation Layer::Template Rendering"
        ],
        [
          "Global::Frontend UI Layer",
          "Global::Presentation Layer"
        ],
        [
          "Presentation Layer::Ajax Interaction",
          "Global::Business Layer"
        ]
      ],
      "predicted_unanchored_edges": []
    },
    "alignment_source": "judge",
    "alignment_file": "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/fase5/resultados/codex/proyectos/JAVA/AI-DrivenTextAdventureGame/evidencias_benchmark/l1-0a4f0b0661a152386bd132556d0b99808fc2ed9d49de3b13b5b0e93e77686136.json",
    "alignment_provenance": {
      "fingerprint": "ddd41a4830bb85aaaf59bc9c2ee94c69087be9fe529fbb977d03253453aa27c1",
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
    "alignment_data_sha256": "59665968f188a931f0312b5c8a1c1f3119680ba6241317692277ea0bb3b1054e"
  },
  "l2": {
    "status": "passed",
    "model": "gpt-6.2-sol",
    "source": "judge",
    "evidence_file": "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/fase5/resultados/codex/proyectos/JAVA/AI-DrivenTextAdventureGame/evidencias_benchmark/l2-9bb2eddf716ed04579971e86a08950d98b22f5206d6b791a2be007f9b1ef0cfa.json",
    "metrics": {
      "l2_status": "completed",
      "l2_completeness_score": 2,
      "l2_completeness_reasoning": "Faltan la dependencia explícita del modelo de lenguaje (AD-004, FR-040), el guardado local cuando falla el guardado en la nube (FR-034, DR-010), la verificación de integridad al acceder a partidas (NFR-007) y el flujo para compartir partidas en la comunidad (FR-038). Tampoco se representan el envío de códigos por correo (FR-001, FR-004), la persistencia de perfiles y notificaciones (DR-002, DR-009), la retroalimentación audiovisual generada (NFR-032) ni el despliegue con Docker y Kubernetes (sección 3, C-012). Los componentes sí identifican los dominios principales de juego, comunidad, administración y notificaciones.",
      "l2_faithfulness_score": 2,
      "l2_faithfulness_reasoning": "La sección 3 deja sin especificar los protocolos y mecanismos de comunicación. El diagrama fija gRPC, HTTPS, WSS, TLS para las conexiones a la base de datos, colas asíncronas y OpenTelemetry sin evidencia para esas elecciones. Tampoco hay evidencia para imponer un gateway como punto de entrada único. En cambio, FR-031 respalda las dependencias de administración y comunidad hacia notificaciones, y NFR-010 respalda el cifrado como objetivo arquitectónico.",
      "l2_architectural_rationality_score": 3,
      "l2_architectural_rationality_reasoning": "El flujo hacia las funciones administrativas no muestra dónde se verifican los permisos (NFR-011). Los servicios de perfiles y notificaciones carecen de una ruta visible para guardar sus datos (DR-002, DR-009), y el camino de acceso a partidas carece de puntos de verificación de integridad y recuperación (NFR-007 a NFR-009). La separación entre el motor, la gestión de partidas y la comunidad da una base modular (NFR-014), y los enlaces de comunidad y moderación hacia notificaciones representan los orígenes de eventos de FR-031.",
      "l2_traceability_score": 1,
      "l2_traceability_reasoning": "Ningún componente ni relación cita identificadores del SRS. Se puede reconstruir el vínculo entre moderación y notificaciones a partir de FR-015 y FR-031, y el de persistencia cifrada a partir de NFR-010 y DR-016. El gateway, OpenTelemetry y los protocolos elegidos carecen de evidencia verificable en el SRS.",
      "l2_readability_score": 3,
      "l2_readability_reasoning": "El diagrama coloca cliente, gateway, módulos de aplicación y almacén en un mismo plano, sin límites que aclaren dónde se ejecuta cada responsabilidad. La etiqueta «gRPC / WSS» en el enlace del gateway al motor deja indeterminado si son alternativas o si ambos protocolos intervienen. Las flechas hacia notificaciones están rotuladas con el transporte, por lo que para identificar los eventos de comentarios, respuestas y revisión hay que consultar FR-031. Los nombres de los componentes y el sentido de las flechas permiten seguir la estructura general.",
      "l2_asr_coverage": 0.15,
      "l2_unsupported_inference_rate": 0.6552,
      "l2_raw_json": "{\"scores\": {\"completeness\": {\"score\": 2, \"reasoning\": \"Faltan la dependencia explícita del modelo de lenguaje (AD-004, FR-040), el guardado local cuando falla el guardado en la nube (FR-034, DR-010), la verificación de integridad al acceder a partidas (NFR-007) y el flujo para compartir partidas en la comunidad (FR-038). Tampoco se representan el envío de códigos por correo (FR-001, FR-004), la persistencia de perfiles y notificaciones (DR-002, DR-009), la retroalimentación audiovisual generada (NFR-032) ni el despliegue con Docker y Kubernetes (sección 3, C-012). Los componentes sí identifican los dominios principales de juego, comunidad, administración y notificaciones.\"}, \"faithfulness\": {\"score\": 2, \"reasoning\": \"La sección 3 deja sin especificar los protocolos y mecanismos de comunicación. El diagrama fija gRPC, HTTPS, WSS, TLS para las conexiones a la base de datos, colas asíncronas y OpenTelemetry sin evidencia para esas elecciones. Tampoco hay evidencia para imponer un gateway como punto de entrada único. En cambio, FR-031 respalda las dependencias de administración y comunidad hacia notificaciones, y NFR-010 respalda el cifrado como objetivo arquitectónico.\"}, \"architectural_rationality\": {\"score\": 3, \"reasoning\": \"El flujo hacia las funciones administrativas no muestra dónde se verifican los permisos (NFR-011). Los servicios de perfiles y notificaciones carecen de una ruta visible para guardar sus datos (DR-002, DR-009), y el camino de acceso a partidas carece de puntos de verificación de integridad y recuperación (NFR-007 a NFR-009). La separación entre el motor, la gestión de partidas y la comunidad da una base modular (NFR-014), y los enlaces de comunidad y moderación hacia notificaciones representan los orígenes de eventos de FR-031.\"}, \"traceability\": {\"score\": 1, \"reasoning\": \"Ningún componente ni relación cita identificadores del SRS. Se puede reconstruir el vínculo entre moderación y notificaciones a partir de FR-015 y FR-031, y el de persistencia cifrada a partir de NFR-010 y DR-016. El gateway, OpenTelemetry y los protocolos elegidos carecen de evidencia verificable en el SRS.\"}, \"readability\": {\"score\": 3, \"reasoning\": \"El diagrama coloca cliente, gateway, módulos de aplicación y almacén en un mismo plano, sin límites que aclaren dónde se ejecuta cada responsabilidad. La etiqueta «gRPC / WSS» en el enlace del gateway al motor deja indeterminado si son alternativas o si ambos protocolos intervienen. Las flechas hacia notificaciones están rotuladas con el transporte, por lo que para identificar los eventos de comentarios, respuestas y revisión hay que consultar FR-031. Los nombres de los componentes y el sentido de las flechas permiten seguir la estructura general.\"}}, \"metrics\": {\"asr_coverage\": 0.15, \"unsupported_inference_rate\": 0.6552}}",
      "l2_raw_response": "{\n  \"scores\": {\n    \"completeness\": {\n      \"score\": 2,\n      \"reasoning\": \"Faltan la dependencia explícita del modelo de lenguaje (AD-004, FR-040), el guardado local cuando falla el guardado en la nube (FR-034, DR-010), la verificación de integridad al acceder a partidas (NFR-007) y el flujo para compartir partidas en la comunidad (FR-038). Tampoco se representan el envío de códigos por correo (FR-001, FR-004), la persistencia de perfiles y notificaciones (DR-002, DR-009), la retroalimentación audiovisual generada (NFR-032) ni el despliegue con Docker y Kubernetes (sección 3, C-012). Los componentes sí identifican los dominios principales de juego, comunidad, administración y notificaciones.\"\n    },\n    \"faithfulness\": {\n      \"score\": 2,\n      \"reasoning\": \"La sección 3 deja sin especificar los protocolos y mecanismos de comunicación. El diagrama fija gRPC, HTTPS, WSS, TLS para las conexiones a la base de datos, colas asíncronas y OpenTelemetry sin evidencia para esas elecciones. Tampoco hay evidencia para imponer un gateway como punto de entrada único. En cambio, FR-031 respalda las dependencias de administración y comunidad hacia notificaciones, y NFR-010 respalda el cifrado como objetivo arquitectónico.\"\n    },\n    \"architectural_rationality\": {\n      \"score\": 3,\n      \"reasoning\": \"El flujo hacia las funciones administrativas no muestra dónde se verifican los permisos (NFR-011). Los servicios de perfiles y notificaciones carecen de una ruta visible para guardar sus datos (DR-002, DR-009), y el camino de acceso a partidas carece de puntos de verificación de integridad y recuperación (NFR-007 a NFR-009). La separación entre el motor, la gestión de partidas y la comunidad da una base modular (NFR-014), y los enlaces de comunidad y moderación hacia notificaciones representan los orígenes de eventos de FR-031.\"\n    },\n    \"traceability\": {\n      \"score\": 1,\n      \"reasoning\": \"Ningún componente ni relación cita identificadores del SRS. Se puede reconstruir el vínculo entre moderación y notificaciones a partir de FR-015 y FR-031, y el de persistencia cifrada a partir de NFR-010 y DR-016. El gateway, OpenTelemetry y los protocolos elegidos carecen de evidencia verificable en el SRS.\"\n    },\n    \"readability\": {\n      \"score\": 3,\n      \"reasoning\": \"El diagrama coloca cliente, gateway, módulos de aplicación y almacén en un mismo plano, sin límites que aclaren dónde se ejecuta cada responsabilidad. La etiqueta «gRPC / WSS» en el enlace del gateway al motor deja indeterminado si son alternativas o si ambos protocolos intervienen. Las flechas hacia notificaciones están rotuladas con el transporte, por lo que para identificar los eventos de comentarios, respuestas y revisión hay que consultar FR-031. Los nombres de los componentes y el sentido de las flechas permiten seguir la estructura general.\"\n    }\n  },\n  \"metrics\": {\n    \"asr_coverage\": 0.15,\n    \"unsupported_inference_rate\": 0.6552\n  }\n}",
      "l2_normalized_json": "{\"scores\": {\"completeness\": {\"score\": 2, \"reasoning\": \"Faltan la dependencia explícita del modelo de lenguaje (AD-004, FR-040), el guardado local cuando falla el guardado en la nube (FR-034, DR-010), la verificación de integridad al acceder a partidas (NFR-007) y el flujo para compartir partidas en la comunidad (FR-038). Tampoco se representan el envío de códigos por correo (FR-001, FR-004), la persistencia de perfiles y notificaciones (DR-002, DR-009), la retroalimentación audiovisual generada (NFR-032) ni el despliegue con Docker y Kubernetes (sección 3, C-012). Los componentes sí identifican los dominios principales de juego, comunidad, administración y notificaciones.\"}, \"faithfulness\": {\"score\": 2, \"reasoning\": \"La sección 3 deja sin especificar los protocolos y mecanismos de comunicación. El diagrama fija gRPC, HTTPS, WSS, TLS para las conexiones a la base de datos, colas asíncronas y OpenTelemetry sin evidencia para esas elecciones. Tampoco hay evidencia para imponer un gateway como punto de entrada único. En cambio, FR-031 respalda las dependencias de administración y comunidad hacia notificaciones, y NFR-010 respalda el cifrado como objetivo arquitectónico.\"}, \"architectural_rationality\": {\"score\": 3, \"reasoning\": \"El flujo hacia las funciones administrativas no muestra dónde se verifican los permisos (NFR-011). Los servicios de perfiles y notificaciones carecen de una ruta visible para guardar sus datos (DR-002, DR-009), y el camino de acceso a partidas carece de puntos de verificación de integridad y recuperación (NFR-007 a NFR-009). La separación entre el motor, la gestión de partidas y la comunidad da una base modular (NFR-014), y los enlaces de comunidad y moderación hacia notificaciones representan los orígenes de eventos de FR-031.\"}, \"traceability\": {\"score\": 1, \"reasoning\": \"Ningún componente ni relación cita identificadores del SRS. Se puede reconstruir el vínculo entre moderación y notificaciones a partir de FR-015 y FR-031, y el de persistencia cifrada a partir de NFR-010 y DR-016. El gateway, OpenTelemetry y los protocolos elegidos carecen de evidencia verificable en el SRS.\"}, \"readability\": {\"score\": 3, \"reasoning\": \"El diagrama coloca cliente, gateway, módulos de aplicación y almacén en un mismo plano, sin límites que aclaren dónde se ejecuta cada responsabilidad. La etiqueta «gRPC / WSS» en el enlace del gateway al motor deja indeterminado si son alternativas o si ambos protocolos intervienen. Las flechas hacia notificaciones están rotuladas con el transporte, por lo que para identificar los eventos de comentarios, respuestas y revisión hay que consultar FR-031. Los nombres de los componentes y el sentido de las flechas permiten seguir la estructura general.\"}}, \"metrics\": {\"asr_coverage\": 0.15, \"unsupported_inference_rate\": 0.6552}}",
      "l2_format_repaired": false,
      "l2_error": null,
      "l2_requirement_coverage": 0.8125,
      "l2_requirement_coverage_percent": 81.25,
      "l2_requirement_coverage_status": "completed",
      "l2_requirement_coverage_error": null,
      "l2_requirement_coverage_version": "reqcov-main-responsibility-v1",
      "l2_requirement_count": 16,
      "l2_covered_requirement_count": 13,
      "l2_requirement_assessments_json": "[{\"req_id\": \"AI-DrivenTextAdventureGame-R001\", \"main_responsibility\": \"Account and session management for community users and administrators\", \"covered\": 1, \"evidence\": [\"component \\\"Authentication & Access Control Service\\\" as COMPAUTHSVC\", \"COMPAPIGATEWAY --> COMPAUTHSVC : gRPC\", \"COMPAUTHSVC --> COMPDATASTORE : Database Protocol (TLS)\"], \"reason\": \"The authentication service provides a dedicated responsibility for account and session handling and has a direct persistence connection.\"}, {\"req_id\": \"AI-DrivenTextAdventureGame-R002-A\", \"main_responsibility\": \"Management of user profiles and personal homepages\", \"covered\": 1, \"evidence\": [\"component \\\"User Profile & History Service\\\" as COMPPROFILESVC\", \"COMPAPIGATEWAY --> COMPPROFILESVC : gRPC\"], \"reason\": \"The profile service assigns responsibility for user profile data and exposes it through the client-facing gateway.\"}, {\"req_id\": \"AI-DrivenTextAdventureGame-R002-B\", \"main_responsibility\": \"Storage and retrieval of users' personal browsing history\", \"covered\": 1, \"evidence\": [\"component \\\"User Profile & History Service\\\" as COMPPROFILESVC\", \"COMPAPIGATEWAY --> COMPPROFILESVC : gRPC\"], \"reason\": \"The profile service explicitly owns user history and is reachable through the gateway for history queries.\"}, {\"req_id\": \"AI-DrivenTextAdventureGame-R003\", \"main_responsibility\": \"Distinguishing administrator identities from ordinary users and verifying administrator status at login\", \"covered\": 0, \"evidence\": [\"component \\\"Authentication & Access Control Service\\\" as COMPAUTHSVC\", \"COMPAPIGATEWAY --> COMPADMINSVC : gRPC\", \"COMPAPIGATEWAY --> COMPAUTHSVC : gRPC\"], \"reason\": \"The separate gateway routes identify general authentication and administrative functions. The view gives no evidence of a role distinction or administrator-status check during login.\"}, {\"req_id\": \"AI-DrivenTextAdventureGame-R004-A\", \"main_responsibility\": \"Administrator oversight of users and enforcement of account status\", \"covered\": 1, \"evidence\": [\"component \\\"Admin Management & Moderation Service\\\" as COMPADMINSVC\", \"COMPADMINSVC --> COMPPROFILESVC : gRPC\"], \"reason\": \"The administrator management and moderation service connects directly to the user profile service, representing governance of community users.\"}, {\"req_id\": \"AI-DrivenTextAdventureGame-R004-B\", \"main_responsibility\": \"Administrator moderation of community content and handling of reports and feedback\", \"covered\": 1, \"evidence\": [\"component \\\"Admin Management & Moderation Service\\\" as COMPADMINSVC\", \"COMPADMINSVC --> COMPCOMMUNITYSVC : gRPC\", \"COMPADMINSVC --> COMPNOTIFICATIONSVC : Async Message Queue\"], \"reason\": \"The moderation service connects to the community service for content governance and to the notification service for moderation events.\"}, {\"req_id\": \"AI-DrivenTextAdventureGame-R005\", \"main_responsibility\": \"Retrieval and lifecycle management of community posts\", \"covered\": 1, \"evidence\": [\"component \\\"Community & Interaction Service\\\" as COMPCOMMUNITYSVC\", \"COMPAPIGATEWAY --> COMPCOMMUNITYSVC : gRPC\", \"COMPCOMMUNITYSVC --> COMPDATASTORE : Database Protocol (TLS)\", \"COMPADMINSVC --> COMPCOMMUNITYSVC : gRPC\"], \"reason\": \"The community service connects client requests, persistent community data, and administrator moderation, representing post access and lifecycle management.\"}, {\"req_id\": \"AI-DrivenTextAdventureGame-R006\", \"main_responsibility\": \"Management of user interactions with posts, including favorites and discussions\", \"covered\": 1, \"evidence\": [\"component \\\"Community & Interaction Service\\\" as COMPCOMMUNITYSVC\", \"COMPCOMMUNITYSVC --> COMPDATASTORE : Database Protocol (TLS)\", \"COMPCOMMUNITYSVC --> COMPNOTIFICATIONSVC : Async Message Queue\"], \"reason\": \"The community interaction service owns post interactions and has connections for storing interaction data and sending notification events.\"}, {\"req_id\": \"AI-DrivenTextAdventureGame-R007\", \"main_responsibility\": \"Management of user notifications and notification preferences\", \"covered\": 1, \"evidence\": [\"component \\\"Notification Service\\\" as COMPNOTIFICATIONSVC\", \"COMPAPIGATEWAY --> COMPNOTIFICATIONSVC : gRPC\", \"COMPCOMMUNITYSVC --> COMPNOTIFICATIONSVC : Async Message Queue\", \"COMPADMINSVC --> COMPNOTIFICATIONSVC : Async Message Queue\"], \"reason\": \"The notification service has a client-facing route and receives asynchronous events from the community and moderation services.\"}, {\"req_id\": \"AI-DrivenTextAdventureGame-R008\", \"main_responsibility\": \"Game-save lifecycle management, including sharing, cloud-first storage with local fallback, and integrity verification\", \"covered\": 1, \"evidence\": [\"component \\\"Game Save Management Service\\\" as COMPSAVEMGR\", \"COMPGAMEENGINE --> COMPSAVEMGR : gRPC\", \"COMPSAVEMGR --> COMPDATASTORE : Database Protocol (TLS)\"], \"reason\": \"The dedicated save management service represents the save lifecycle and links gameplay to persistent save storage.\"}, {\"req_id\": \"AI-DrivenTextAdventureGame-R009\", \"main_responsibility\": \"AI-driven, choice-based adventure progression consistent with the player's background and game state\", \"covered\": 1, \"evidence\": [\"component \\\"AI Text-Adventure Engine\\\" as COMPGAMEENGINE\", \"COMPAPIGATEWAY --> COMPGAMEENGINE : gRPC / WSS\", \"COMPGAMEENGINE --> COMPSAVEMGR : gRPC\"], \"reason\": \"The AI adventure engine owns the interactive game flow and connects to save management for persistent game state.\"}, {\"req_id\": \"AI-DrivenTextAdventureGame-R010\", \"main_responsibility\": \"Fault detection, recovery, and service continuity during failures\", \"covered\": 0, \"evidence\": [\"component \\\"Audit Logging & Observability Platform\\\" as COMPAUDITMONITOR\", \"COMPAPIGATEWAY --> COMPAUDITMONITOR : gRPC / OpenTelemetry\"], \"reason\": \"Observability supports fault detection. The view shows no mechanism for repair, failover, or continued service during network or server failures.\"}, {\"req_id\": \"AI-DrivenTextAdventureGame-R011\", \"main_responsibility\": \"Protection of sensitive data and privileged operations through encryption, access control, vulnerability management, and auditing\", \"covered\": 1, \"evidence\": [\"component \\\"Authentication & Access Control Service\\\" as COMPAUTHSVC\", \"component \\\"Encrypted Persistence Store\\\" as COMPDATASTORE\", \"COMPCLIENTUI --> COMPAPIGATEWAY : HTTPS / WSS\", \"COMPAUTHSVC --> COMPDATASTORE : Database Protocol (TLS)\", \"COMPADMINSVC --> COMPAUDITMONITOR : gRPC / Structured Logging\", \"COMPAPIGATEWAY --> COMPAUDITMONITOR : gRPC / OpenTelemetry\"], \"reason\": \"The view assigns access control, shows encryption in transit and at rest, and routes administrative logs and gateway telemetry to observability.\"}, {\"req_id\": \"AI-DrivenTextAdventureGame-R012\", \"main_responsibility\": \"Responsive core interactions under concurrent load with controlled resource use and timely client feedback\", \"covered\": 0, \"evidence\": [\"COMPAPIGATEWAY --> COMPGAMEENGINE : gRPC / WSS\", \"COMPCOMMUNITYSVC --> COMPNOTIFICATIONSVC : Async Message Queue\"], \"reason\": \"The game connection supports interactive messaging, and the queue decouples notifications. The view shows no mechanism for managing concurrent load or resource use on core interaction paths.\"}, {\"req_id\": \"AI-DrivenTextAdventureGame-R013\", \"main_responsibility\": \"Client compatibility across devices and operating systems, with layouts that adapt to screen sizes and resolutions\", \"covered\": 1, \"evidence\": [\"component \\\"Cross-Platform Responsive Client\\\" as COMPCLIENTUI\"], \"reason\": \"The client component explicitly owns cross-platform operation and responsive layout.\"}, {\"req_id\": \"AI-DrivenTextAdventureGame-R014\", \"main_responsibility\": \"Maintainable and extensible modular architecture with loose coupling and support for automated testing\", \"covered\": 1, \"evidence\": [\"component \\\"AI Text-Adventure Engine\\\" as COMPGAMEENGINE\", \"component \\\"Game Save Management Service\\\" as COMPSAVEMGR\", \"COMPGAMEENGINE --> COMPSAVEMGR : gRPC\", \"COMPCOMMUNITYSVC --> COMPNOTIFICATIONSVC : Async Message Queue\"], \"reason\": \"Separate domain services, explicit interfaces, and asynchronous notification messaging represent modularity and reduce coupling. The view does not depict automated testing.\"}]",
      "l2_requirement_coverage_raw_response": "{\n  \"requirement_assessments\": [\n    {\n      \"req_id\": \"AI-DrivenTextAdventureGame-R001\",\n      \"main_responsibility\": \"Account and session management for community users and administrators\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"Authentication & Access Control Service\\\" as COMPAUTHSVC\",\n        \"COMPAPIGATEWAY --> COMPAUTHSVC : gRPC\",\n        \"COMPAUTHSVC --> COMPDATASTORE : Database Protocol (TLS)\"\n      ],\n      \"reason\": \"The authentication service provides a dedicated responsibility for account and session handling and has a direct persistence connection.\"\n    },\n    {\n      \"req_id\": \"AI-DrivenTextAdventureGame-R002-A\",\n      \"main_responsibility\": \"Management of user profiles and personal homepages\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"User Profile & History Service\\\" as COMPPROFILESVC\",\n        \"COMPAPIGATEWAY --> COMPPROFILESVC : gRPC\"\n      ],\n      \"reason\": \"The profile service assigns responsibility for user profile data and exposes it through the client-facing gateway.\"\n    },\n    {\n      \"req_id\": \"AI-DrivenTextAdventureGame-R002-B\",\n      \"main_responsibility\": \"Storage and retrieval of users' personal browsing history\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"User Profile & History Service\\\" as COMPPROFILESVC\",\n        \"COMPAPIGATEWAY --> COMPPROFILESVC : gRPC\"\n      ],\n      \"reason\": \"The profile service explicitly owns user history and is reachable through the gateway for history queries.\"\n    },\n    {\n      \"req_id\": \"AI-DrivenTextAdventureGame-R003\",\n      \"main_responsibility\": \"Distinguishing administrator identities from ordinary users and verifying administrator status at login\",\n      \"covered\": 0,\n      \"evidence\": [\n        \"component \\\"Authentication & Access Control Service\\\" as COMPAUTHSVC\",\n        \"COMPAPIGATEWAY --> COMPADMINSVC : gRPC\",\n        \"COMPAPIGATEWAY --> COMPAUTHSVC : gRPC\"\n      ],\n      \"reason\": \"The separate gateway routes identify general authentication and administrative functions. The view gives no evidence of a role distinction or administrator-status check during login.\"\n    },\n    {\n      \"req_id\": \"AI-DrivenTextAdventureGame-R004-A\",\n      \"main_responsibility\": \"Administrator oversight of users and enforcement of account status\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"Admin Management & Moderation Service\\\" as COMPADMINSVC\",\n        \"COMPADMINSVC --> COMPPROFILESVC : gRPC\"\n      ],\n      \"reason\": \"The administrator management and moderation service connects directly to the user profile service, representing governance of community users.\"\n    },\n    {\n      \"req_id\": \"AI-DrivenTextAdventureGame-R004-B\",\n      \"main_responsibility\": \"Administrator moderation of community content and handling of reports and feedback\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"Admin Management & Moderation Service\\\" as COMPADMINSVC\",\n        \"COMPADMINSVC --> COMPCOMMUNITYSVC : gRPC\",\n        \"COMPADMINSVC --> COMPNOTIFICATIONSVC : Async Message Queue\"\n      ],\n      \"reason\": \"The moderation service connects to the community service for content governance and to the notification service for moderation events.\"\n    },\n    {\n      \"req_id\": \"AI-DrivenTextAdventureGame-R005\",\n      \"main_responsibility\": \"Retrieval and lifecycle management of community posts\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"Community & Interaction Service\\\" as COMPCOMMUNITYSVC\",\n        \"COMPAPIGATEWAY --> COMPCOMMUNITYSVC : gRPC\",\n        \"COMPCOMMUNITYSVC --> COMPDATASTORE : Database Protocol (TLS)\",\n        \"COMPADMINSVC --> COMPCOMMUNITYSVC : gRPC\"\n      ],\n      \"reason\": \"The community service connects client requests, persistent community data, and administrator moderation, representing post access and lifecycle management.\"\n    },\n    {\n      \"req_id\": \"AI-DrivenTextAdventureGame-R006\",\n      \"main_responsibility\": \"Management of user interactions with posts, including favorites and discussions\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"Community & Interaction Service\\\" as COMPCOMMUNITYSVC\",\n        \"COMPCOMMUNITYSVC --> COMPDATASTORE : Database Protocol (TLS)\",\n        \"COMPCOMMUNITYSVC --> COMPNOTIFICATIONSVC : Async Message Queue\"\n      ],\n      \"reason\": \"The community interaction service owns post interactions and has connections for storing interaction data and sending notification events.\"\n    },\n    {\n      \"req_id\": \"AI-DrivenTextAdventureGame-R007\",\n      \"main_responsibility\": \"Management of user notifications and notification preferences\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"Notification Service\\\" as COMPNOTIFICATIONSVC\",\n        \"COMPAPIGATEWAY --> COMPNOTIFICATIONSVC : gRPC\",\n        \"COMPCOMMUNITYSVC --> COMPNOTIFICATIONSVC : Async Message Queue\",\n        \"COMPADMINSVC --> COMPNOTIFICATIONSVC : Async Message Queue\"\n      ],\n      \"reason\": \"The notification service has a client-facing route and receives asynchronous events from the community and moderation services.\"\n    },\n    {\n      \"req_id\": \"AI-DrivenTextAdventureGame-R008\",\n      \"main_responsibility\": \"Game-save lifecycle management, including sharing, cloud-first storage with local fallback, and integrity verification\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"Game Save Management Service\\\" as COMPSAVEMGR\",\n        \"COMPGAMEENGINE --> COMPSAVEMGR : gRPC\",\n        \"COMPSAVEMGR --> COMPDATASTORE : Database Protocol (TLS)\"\n      ],\n      \"reason\": \"The dedicated save management service represents the save lifecycle and links gameplay to persistent save storage.\"\n    },\n    {\n      \"req_id\": \"AI-DrivenTextAdventureGame-R009\",\n      \"main_responsibility\": \"AI-driven, choice-based adventure progression consistent with the player's background and game state\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"AI Text-Adventure Engine\\\" as COMPGAMEENGINE\",\n        \"COMPAPIGATEWAY --> COMPGAMEENGINE : gRPC / WSS\",\n        \"COMPGAMEENGINE --> COMPSAVEMGR : gRPC\"\n      ],\n      \"reason\": \"The AI adventure engine owns the interactive game flow and connects to save management for persistent game state.\"\n    },\n    {\n      \"req_id\": \"AI-DrivenTextAdventureGame-R010\",\n      \"main_responsibility\": \"Fault detection, recovery, and service continuity during failures\",\n      \"covered\": 0,\n      \"evidence\": [\n        \"component \\\"Audit Logging & Observability Platform\\\" as COMPAUDITMONITOR\",\n        \"COMPAPIGATEWAY --> COMPAUDITMONITOR : gRPC / OpenTelemetry\"\n      ],\n      \"reason\": \"Observability supports fault detection. The view shows no mechanism for repair, failover, or continued service during network or server failures.\"\n    },\n    {\n      \"req_id\": \"AI-DrivenTextAdventureGame-R011\",\n      \"main_responsibility\": \"Protection of sensitive data and privileged operations through encryption, access control, vulnerability management, and auditing\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"Authentication & Access Control Service\\\" as COMPAUTHSVC\",\n        \"component \\\"Encrypted Persistence Store\\\" as COMPDATASTORE\",\n        \"COMPCLIENTUI --> COMPAPIGATEWAY : HTTPS / WSS\",\n        \"COMPAUTHSVC --> COMPDATASTORE : Database Protocol (TLS)\",\n        \"COMPADMINSVC --> COMPAUDITMONITOR : gRPC / Structured Logging\",\n        \"COMPAPIGATEWAY --> COMPAUDITMONITOR : gRPC / OpenTelemetry\"\n      ],\n      \"reason\": \"The view assigns access control, shows encryption in transit and at rest, and routes administrative logs and gateway telemetry to observability.\"\n    },\n    {\n      \"req_id\": \"AI-DrivenTextAdventureGame-R012\",\n      \"main_responsibility\": \"Responsive core interactions under concurrent load with controlled resource use and timely client feedback\",\n      \"covered\": 0,\n      \"evidence\": [\n        \"COMPAPIGATEWAY --> COMPGAMEENGINE : gRPC / WSS\",\n        \"COMPCOMMUNITYSVC --> COMPNOTIFICATIONSVC : Async Message Queue\"\n      ],\n      \"reason\": \"The game connection supports interactive messaging, and the queue decouples notifications. The view shows no mechanism for managing concurrent load or resource use on core interaction paths.\"\n    },\n    {\n      \"req_id\": \"AI-DrivenTextAdventureGame-R013\",\n      \"main_responsibility\": \"Client compatibility across devices and operating systems, with layouts that adapt to screen sizes and resolutions\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"Cross-Platform Responsive Client\\\" as COMPCLIENTUI\"\n      ],\n      \"reason\": \"The client component explicitly owns cross-platform operation and responsive layout.\"\n    },\n    {\n      \"req_id\": \"AI-DrivenTextAdventureGame-R014\",\n      \"main_responsibility\": \"Maintainable and extensible modular architecture with loose coupling and support for automated testing\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"AI Text-Adventure Engine\\\" as COMPGAMEENGINE\",\n        \"component \\\"Game Save Management Service\\\" as COMPSAVEMGR\",\n        \"COMPGAMEENGINE --> COMPSAVEMGR : gRPC\",\n        \"COMPCOMMUNITYSVC --> COMPNOTIFICATIONSVC : Async Message Queue\"\n      ],\n      \"reason\": \"Separate domain services, explicit interfaces, and asynchronous notification messaging represent modularity and reduce coupling. The view does not depict automated testing.\"\n    }\n  ]\n}",
      "l2_input_signature": "dad8c6d976ee6e3bf5fd486a9fddc0560789e2f9a8fe438104b51bd0b34bb64b",
      "judge_metadata": {
        "transport": "codex-cli",
        "auth": "chatgpt",
        "model": "gpt-6.2-sol",
        "reasoning_effort": "medium"
      }
    }
  },
  "hashes": {
    "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/R2ABench/Dataset/E-R2A/JAVA/AI-DrivenTextAdventureGame/req_final.jsonl": "783f97c3609600933c9dbfc25559d377bf2326ffe9cb423d200b205e45cd1cd4",
    "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/R2ABench/Dataset/E-R2A/JAVA/AI-DrivenTextAdventureGame/AD/ad.puml": "10a5ef4ece9bb8b25e94b8850a10b92866b31ddf565cdc29a2aa1c1e4fc429e5",
    "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/salidas_evaluacion/JAVA/AI-DrivenTextAdventureGame/3_modelo_validado.json": "8691443c81576664d0572870260ca92489421967692dfc809e75219b8c79a0c2",
    "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/salidas_evaluacion/JAVA/AI-DrivenTextAdventureGame/4_codigo_final.puml": "4d32735137ac843abc23703758c0ce06fa1fae67431fea09524c72eac17d058d",
    "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/R2ABench/Dataset/E-R2A/JAVA/AI-DrivenTextAdventureGame/checked_srs.md": "3b6ee635da91b17f9450bc2d41fda492471f7844ae7ce895101dc578cbded743"
  }
}
```


## Tabla comparativa

| # | Lenguaje | Proyecto | Estado operativo | \|R\| entrada | \|R_A\| | \|C\| | \|K\| | Cobertura(R_A) | Revisión estructural | Render SVG | Nodos GT | Relaciones GT | \|C\|/Nodos GT | \|K\|/Rel. GT |
|---:|---|---|---|---:|---:|---:|---:|---:|:---:|:---:|---:|---:|---:|---:|
| 1 | JAVA | AI-DrivenTextAdventureGame | F3 aceptado | 16 | 16 | 11 | 18 | 100.0 % | Conforme | — | 25 | 10 | 0.44 | 1.80 |
| | | **Promedio** | | 16 | 16 | 11 | 18 | 100.0 % | | | 25 | 10 | 0.44 | 1.80 |

## Evaluación R2ABench

L1 jerárquico usa proporciones de 0 a 1. Las cinco dimensiones de L2 usan escala de 1 a 5. ReqCov se informa en porcentaje.

| Proyecto | L1 | Precisión | Recall | F1 | L2 | Completitud | Fidelidad al SRS | Racionalidad | Trazabilidad | Legibilidad | ReqCov % |
|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|
| JAVA/AI-DrivenTextAdventureGame | passed | 0.133 | 0.200 | 0.160 | passed | 2 | 2 | 3 | 1 | 3 | 81.2 |

## Estadísticas descriptivas

| Métrica | n | Media | Mediana | Mín. | Máx. |
|---|---:|---:|---:|---:|---:|
| \|R_A\| (requisitos del modelo) | 1 | 16.0 | 16.0 | 16.0 | 16.0 |
| \|C\| (componentes generados) | 1 | 11.0 | 11.0 | 11.0 | 11.0 |
| \|K\| (conectores generados) | 1 | 18.0 | 18.0 | 18.0 | 18.0 |
| Cobertura(R_A) % | 1 | 100.0 | 100.0 | 100.0 | 100.0 |
| Nodos GT | 1 | 25.0 | 25.0 | 25.0 | 25.0 |
| Relaciones GT | 1 | 10.0 | 10.0 | 10.0 | 10.0 |
| \|C\| / Nodos GT | 1 | 0.44 | 0.44 | 0.44 | 0.44 |
| \|K\| / Relaciones GT | 1 | 1.80 | 1.80 | 1.80 | 1.80 |

## Desglose del Ground Truth (`AD/ad.puml`)

| Proyecto | `rectangle` | `component` | `database` | `package` | `node` | `interface` | **Nodos** | `-->` | `..>` | `--` | `..` | **Relaciones** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| AI-DrivenTextAdventureGame | 19 | 0 | 1 | 5 | 0 | 0 | **25** | 5 | 0 | 0 | 5 | **10** |
| **Promedio** | 19.0 | 0.0 | 1.0 | 5.0 | 0.0 | 0.0 | 25.0 | 5.0 | 0.0 | 0.0 | 5.0 | 10.0 |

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
