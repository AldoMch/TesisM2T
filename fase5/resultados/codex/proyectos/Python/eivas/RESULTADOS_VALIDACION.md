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
| Python/eivas | passed | passed | passed | passed | not_run | not_run | passed | passed | passed |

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

#### Python/eivas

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
      "api-gateway": "apigateway",
      "case-reporting-service": "casereportingservice",
      "central-datastore": "centraldatastore",
      "epidemiological-analytics-engine": "epidemiologicalanalyticsengine",
      "gis-visualization-service": "gisvisualizationservice",
      "itinerary-service": "itineraryservice",
      "web-frontend": "webfrontend"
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
      "l1_reference_node_count": 26,
      "l1_predicted_node_count": 7,
      "l1_reference_edge_count": 5,
      "l1_predicted_edge_count": 10,
      "l1_node_coverage": 0.769231,
      "l1_gen_precision": 0.857143,
      "l1_edge_precision": 0.4,
      "l1_edge_recall": 0.6,
      "l1_edge_f1": 0.48,
      "l1_boundary_accuracy": 1.0,
      "l1_matched_group_count": 6,
      "l1_structural_similarity": 75.925926,
      "l1_structural_discrepancy": 13,
      "l1_structural_denominator": 54,
      "l1_unmatched_reference_node_count": 4,
      "l1_unmatched_predicted_node_count": 1,
      "l1_matched_node_count": 6,
      "l1_layer_disagreement_count": 0,
      "l1_unmatched_reference_edge_count": 2,
      "l1_unmatched_predicted_edge_count": 6,
      "l1_comparable_reference_edge_count": 5,
      "l1_comparable_predicted_edge_count": 10,
      "l1_covered_reference_edge_count": 3,
      "l1_supported_predicted_edge_count": 4,
      "l1_excluded_internal_reference_edge_count": 0,
      "l1_excluded_internal_predicted_edge_count": 0,
      "l1_reference_grouping_node_count": 12,
      "l1_reference_container_edge_count": 5,
      "l1_reference_undirected_edge_count": 0,
      "l1_reference_duplicate_edge_count": 0,
      "l1_reference_layout_edge_count": 0,
      "l1_predicted_grouping_node_count": 0,
      "l1_predicted_container_edge_count": 0,
      "l1_predicted_undirected_edge_count": 0,
      "l1_predicted_duplicate_edge_count": 0,
      "l1_predicted_layout_edge_count": 0,
      "l1_alignment_metric_version": "l1-correspondence-v2",
      "l1_reference_graph_node_count": 38,
      "l1_reference_unanchored_edge_count": 1,
      "l1_reference_included_container_edge_count": 5,
      "l1_predicted_graph_node_count": 7,
      "l1_predicted_unanchored_edge_count": 5,
      "l1_predicted_included_container_edge_count": 0,
      "l1_god_ratio": 0.0
    },
    "edge_audit": {
      "precision": 0.4,
      "recall": 0.6,
      "f1": 0.48,
      "reference_edges": [
        [
          "Global::Frontend Layer (React, Antd, AMap)",
          "Service Layer (Django)::Epidemic Tracing & Analysis"
        ],
        [
          "Service Layer (Django)::Data Collection & Entry",
          "Storage Layer (Neo4j, MongoDB)::Epidemiological Database"
        ],
        [
          "Service Layer (Django)::Epidemic Tracing & Analysis",
          "Service Layer (Django)::Data Collection & Entry"
        ],
        [
          "Service Layer (Django)::Epidemic Tracing & Analysis",
          "Storage Layer (Neo4j, MongoDB)::External Data"
        ],
        [
          "Service Layer (Django)::Epidemic Tracing & Analysis",
          "Storage Layer (Neo4j, MongoDB)::Graph Database"
        ]
      ],
      "predicted_edges": [
        [
          "Global::API Gateway and Security Guard",
          "Global::Case Management and Reporting Service"
        ],
        [
          "Global::API Gateway and Security Guard",
          "Global::Epidemiological Algorithm Engine"
        ],
        [
          "Global::API Gateway and Security Guard",
          "Global::Geographic Visualization Service"
        ],
        [
          "Global::API Gateway and Security Guard",
          "Global::Itinerary and Location Assistance Service"
        ],
        [
          "Global::Case Management and Reporting Service",
          "Global::Primary Database"
        ],
        [
          "Global::Epidemiological Algorithm Engine",
          "Global::Geographic Visualization Service"
        ],
        [
          "Global::Epidemiological Algorithm Engine",
          "Global::Primary Database"
        ],
        [
          "Global::Itinerary and Location Assistance Service",
          "Global::Geographic Visualization Service"
        ],
        [
          "Global::Itinerary and Location Assistance Service",
          "Global::Primary Database"
        ],
        [
          "Global::Web Application Frontend",
          "Global::API Gateway and Security Guard"
        ]
      ],
      "covered_reference_edges": [
        [
          "Service Layer (Django)::Data Collection & Entry",
          "Storage Layer (Neo4j, MongoDB)::Epidemiological Database"
        ],
        [
          "Service Layer (Django)::Epidemic Tracing & Analysis",
          "Service Layer (Django)::Data Collection & Entry"
        ],
        [
          "Service Layer (Django)::Epidemic Tracing & Analysis",
          "Storage Layer (Neo4j, MongoDB)::Graph Database"
        ]
      ],
      "supported_predicted_edges": [
        [
          "Global::Case Management and Reporting Service",
          "Global::Primary Database"
        ],
        [
          "Global::Epidemiological Algorithm Engine",
          "Global::Geographic Visualization Service"
        ],
        [
          "Global::Epidemiological Algorithm Engine",
          "Global::Primary Database"
        ],
        [
          "Global::Itinerary and Location Assistance Service",
          "Global::Primary Database"
        ]
      ],
      "unmatched_reference_edges": [
        [
          "Global::Frontend Layer (React, Antd, AMap)",
          "Service Layer (Django)::Epidemic Tracing & Analysis"
        ],
        [
          "Service Layer (Django)::Epidemic Tracing & Analysis",
          "Storage Layer (Neo4j, MongoDB)::External Data"
        ]
      ],
      "unmatched_predicted_edges": [
        [
          "Global::API Gateway and Security Guard",
          "Global::Case Management and Reporting Service"
        ],
        [
          "Global::API Gateway and Security Guard",
          "Global::Epidemiological Algorithm Engine"
        ],
        [
          "Global::API Gateway and Security Guard",
          "Global::Geographic Visualization Service"
        ],
        [
          "Global::API Gateway and Security Guard",
          "Global::Itinerary and Location Assistance Service"
        ],
        [
          "Global::Itinerary and Location Assistance Service",
          "Global::Geographic Visualization Service"
        ],
        [
          "Global::Web Application Frontend",
          "Global::API Gateway and Security Guard"
        ]
      ],
      "internal_reference_edges": [],
      "internal_predicted_edges": [],
      "reference_witnesses": [
        {
          "edge_index": 1,
          "counterpart_index": 8,
          "source_group": 1,
          "target_group": 5
        },
        {
          "edge_index": 2,
          "counterpart_index": 5,
          "source_group": 4,
          "target_group": 2
        },
        {
          "edge_index": 4,
          "counterpart_index": 6,
          "source_group": 4,
          "target_group": 5
        }
      ],
      "predicted_witnesses": [
        {
          "edge_index": 4,
          "counterpart_index": 1,
          "source_group": 3,
          "target_group": 5
        },
        {
          "edge_index": 5,
          "counterpart_index": 2,
          "source_group": 4,
          "target_group": 2
        },
        {
          "edge_index": 6,
          "counterpart_index": 4,
          "source_group": 4,
          "target_group": 5
        },
        {
          "edge_index": 8,
          "counterpart_index": 1,
          "source_group": 1,
          "target_group": 5
        }
      ],
      "reference_endpoint_anchors": {
        "Frontend Layer (React, Antd, AMap)::Case Management": [
          0
        ],
        "Frontend Layer (React, Antd, AMap)::Case Management::Case Inquiry": [
          0
        ],
        "Frontend Layer (React, Antd, AMap)::Case Management::Filtering & Sorting": [
          0
        ],
        "Frontend Layer (React, Antd, AMap)::Epidemic Overview": [
          0
        ],
        "Frontend Layer (React, Antd, AMap)::Epidemic Overview::Natural Characteristics": [
          0
        ],
        "Frontend Layer (React, Antd, AMap)::Epidemic Overview::Population Characteristics": [
          0
        ],
        "Frontend Layer (React, Antd, AMap)::Epidemic Reporting": [
          0
        ],
        "Frontend Layer (React, Antd, AMap)::Epidemic Reporting::Information Trigger": [
          0
        ],
        "Frontend Layer (React, Antd, AMap)::Epidemic Reporting::Travel Visualization": [
          0
        ],
        "Frontend Layer (React, Antd, AMap)::Individual Case Analysis": [
          0
        ],
        "Frontend Layer (React, Antd, AMap)::Individual Case Analysis::Associated Location Inquiry": [
          0
        ],
        "Frontend Layer (React, Antd, AMap)::Individual Case Analysis::Person Relationship Map": [
          0
        ],
        "Frontend Layer (React, Antd, AMap)::Overall Analysis": [
          0
        ],
        "Frontend Layer (React, Antd, AMap)::Overall Analysis::Aggregate Transmission Viz": [
          0
        ],
        "Frontend Layer (React, Antd, AMap)::Overall Analysis::Regional Flow Viz": [
          0
        ],
        "Global::Frontend Layer (React, Antd, AMap)": [
          0
        ],
        "Global::Service Layer (Django)": [
          1,
          2,
          3,
          4
        ],
        "Global::Storage Layer (Neo4j, MongoDB)": [
          5
        ],
        "Service Layer (Django)::Data Collection & Entry": [
          1,
          2,
          3
        ],
        "Service Layer (Django)::Data Collection & Entry::Auto-Brief Generation": [],
        "Service Layer (Django)::Data Collection & Entry::Fast Query Matching": [
          1
        ],
        "Service Layer (Django)::Data Collection & Entry::Map Data Interaction": [
          2
        ],
        "Service Layer (Django)::Data Collection & Entry::Metadata Standardization": [
          3
        ],
        "Service Layer (Django)::Epidemic Tracing & Analysis": [
          4
        ],
        "Service Layer (Django)::Epidemic Tracing & Analysis::Aggregate Block Generation": [
          4
        ],
        "Service Layer (Django)::Epidemic Tracing & Analysis::Graph Matching & Generation": [
          4
        ],
        "Service Layer (Django)::Epidemic Tracing & Analysis::Location Co-presence Query": [],
        "Service Layer (Django)::Epidemic Tracing & Analysis::Similarity Calculation": [
          4
        ],
        "Service Layer (Django)::Epidemic Tracing & Analysis::Transmission Relation Calculation": [],
        "Service Layer (Django)::Epidemic Tracing & Analysis::Travel Risk Calculation": [
          4
        ],
        "Storage Layer (Neo4j, MongoDB)::Epidemiological Database": [
          5
        ],
        "Storage Layer (Neo4j, MongoDB)::Epidemiological Database::Basic Info": [
          5
        ],
        "Storage Layer (Neo4j, MongoDB)::Epidemiological Database::Diagnosis Info": [
          5
        ],
        "Storage Layer (Neo4j, MongoDB)::Epidemiological Database::Travel Info": [
          5
        ],
        "Storage Layer (Neo4j, MongoDB)::External Data": [],
        "Storage Layer (Neo4j, MongoDB)::Graph Database": [
          5
        ],
        "Storage Layer (Neo4j, MongoDB)::Graph Database::Close Contact Relations": [
          5
        ],
        "Storage Layer (Neo4j, MongoDB)::Graph Database::Location Relations": [
          5
        ]
      },
      "predicted_endpoint_anchors": {
        "Global::API Gateway and Security Guard": [],
        "Global::Case Management and Reporting Service": [
          3
        ],
        "Global::Epidemiological Algorithm Engine": [
          4
        ],
        "Global::Geographic Visualization Service": [
          2
        ],
        "Global::Itinerary and Location Assistance Service": [
          1
        ],
        "Global::Primary Database": [
          5
        ],
        "Global::Web Application Frontend": [
          0
        ]
      },
      "reference_unanchored_edges": [
        [
          "Service Layer (Django)::Epidemic Tracing & Analysis",
          "Storage Layer (Neo4j, MongoDB)::External Data"
        ]
      ],
      "predicted_unanchored_edges": [
        [
          "Global::API Gateway and Security Guard",
          "Global::Case Management and Reporting Service"
        ],
        [
          "Global::API Gateway and Security Guard",
          "Global::Epidemiological Algorithm Engine"
        ],
        [
          "Global::API Gateway and Security Guard",
          "Global::Geographic Visualization Service"
        ],
        [
          "Global::API Gateway and Security Guard",
          "Global::Itinerary and Location Assistance Service"
        ],
        [
          "Global::Web Application Frontend",
          "Global::API Gateway and Security Guard"
        ]
      ]
    },
    "alignment_source": "judge",
    "alignment_file": "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/fase5/resultados/codex/proyectos/Python/eivas/evidencias_benchmark/l1-2eaa1dc153d1bf6988b17a44d39cc6426e482bbd37d77b26e0d403bcf6204bf4.json",
    "alignment_provenance": {
      "fingerprint": "1b061ca0d02c790c97c50bfc5e3232c568401e2080e48ea72163b57efba3f5ef",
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
    "alignment_data_sha256": "7eb37ba3a7c27ddb921c0794b61348e6fded98b2ee51d8444d4a91d29f436447"
  },
  "l2": {
    "status": "passed",
    "model": "gpt-6.2-sol",
    "source": "judge",
    "evidence_file": "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/fase5/resultados/codex/proyectos/Python/eivas/evidencias_benchmark/l2-b26821f18b7c78110f1f9f3d51c0a6aeb1d5fae52d610221f410d04ef940caed.json",
    "metrics": {
      "l2_status": "completed",
      "l2_completeness_score": 2,
      "l2_completeness_reasoning": "El diagrama no muestra el servidor de respaldo ni la conmutación en 20 minutos de NFR-003 y C-005, el enfriamiento por IP de NFR-005, ni un mecanismo que responda a 100 envíos simultáneos en menos de un segundo según NFR-002. Tampoco se distinguen la consulta por umbrales espacio-temporales y el grafo de relaciones de FR-010 y FR-011, los cinco gráficos de FR-014 a FR-018 ni la validación previa al análisis con error y orientación hacia la gestión de casos de FR-012, FR-013 y DR-008. El frontend web, la base de datos, el motor de algoritmos y la visualización geográfica sí representan capacidades centrales.",
      "l2_faithfulness_score": 2,
      "l2_faithfulness_reasoning": "El SRS justifica cifrar las consultas de datos personales y limitar las consultas frecuentes por IP, pero no prescribe un gateway que concentre el acceso a cuatro servicios. AD-004 deja abierta la topología y la sección de interfaces de comunicación no fija gRPC, HTTPS/WSS ni InternalRPC. Tampoco se sustenta el acceso directo del motor a la base de datos ni su llamada directa al servicio geográfico. AD-001 a AD-003 y C-001 respaldan la base de datos, el módulo algorítmico, la capacidad cartográfica y el frontend web.",
      "l2_architectural_rationality_score": 3,
      "l2_architectural_rationality_reasoning": "El gateway mezcla enrutamiento y seguridad sin identificar dónde se aplica el enfriamiento por IP ni cómo se preserva el cifrado de consultas personales después del ingreso. El acceso directo del motor a la base de datos deja sin responsable visible la comprobación de calidad de FR-012, FR-013 y DR-008. Tampoco se muestra una decisión que atienda la concurrencia de NFR-002 o la conmutación de NFR-003. La separación entre captura y gestión de casos, asistencia de itinerarios, análisis y visualización es una descomposición lógica razonable para FR-001 a FR-004 y FR-009 a FR-013.",
      "l2_traceability_score": 2,
      "l2_traceability_reasoning": "Ningún componente ni enlace cita IDs de requisitos. Se pueden reconstruir vínculos entre la base de datos y AD-001, el motor y AD-002, y la visualización geográfica y AD-003. La etiqueta del gateway no permite verificar dónde se satisfacen NFR-004 y NFR-005, y los enlaces gRPC e InternalRPC carecen de evidencia que justifique su elección. Tampoco se puede asignar con claridad FR-010, FR-011 o DR-008 a un componente responsable.",
      "l2_readability_score": 4,
      "l2_readability_reasoning": "La vista carece de agrupaciones que distingan la entrada web, la lógica de aplicación y la persistencia. La etiqueta HTTPS/WSS no indica qué flujo usa cada protocolo, y «Primary Database» puede sugerir una configuración de respaldo que la vista no aclara. Los siete componentes tienen nombres descriptivos y las flechas dirigidas permiten seguir las dependencias principales.",
      "l2_asr_coverage": 0.2857,
      "l2_unsupported_inference_rate": 0.5294,
      "l2_raw_json": "{\"scores\": {\"completeness\": {\"score\": 2, \"reasoning\": \"El diagrama no muestra el servidor de respaldo ni la conmutación en 20 minutos de NFR-003 y C-005, el enfriamiento por IP de NFR-005, ni un mecanismo que responda a 100 envíos simultáneos en menos de un segundo según NFR-002. Tampoco se distinguen la consulta por umbrales espacio-temporales y el grafo de relaciones de FR-010 y FR-011, los cinco gráficos de FR-014 a FR-018 ni la validación previa al análisis con error y orientación hacia la gestión de casos de FR-012, FR-013 y DR-008. El frontend web, la base de datos, el motor de algoritmos y la visualización geográfica sí representan capacidades centrales.\"}, \"faithfulness\": {\"score\": 2, \"reasoning\": \"El SRS justifica cifrar las consultas de datos personales y limitar las consultas frecuentes por IP, pero no prescribe un gateway que concentre el acceso a cuatro servicios. AD-004 deja abierta la topología y la sección de interfaces de comunicación no fija gRPC, HTTPS/WSS ni InternalRPC. Tampoco se sustenta el acceso directo del motor a la base de datos ni su llamada directa al servicio geográfico. AD-001 a AD-003 y C-001 respaldan la base de datos, el módulo algorítmico, la capacidad cartográfica y el frontend web.\"}, \"architectural_rationality\": {\"score\": 3, \"reasoning\": \"El gateway mezcla enrutamiento y seguridad sin identificar dónde se aplica el enfriamiento por IP ni cómo se preserva el cifrado de consultas personales después del ingreso. El acceso directo del motor a la base de datos deja sin responsable visible la comprobación de calidad de FR-012, FR-013 y DR-008. Tampoco se muestra una decisión que atienda la concurrencia de NFR-002 o la conmutación de NFR-003. La separación entre captura y gestión de casos, asistencia de itinerarios, análisis y visualización es una descomposición lógica razonable para FR-001 a FR-004 y FR-009 a FR-013.\"}, \"traceability\": {\"score\": 2, \"reasoning\": \"Ningún componente ni enlace cita IDs de requisitos. Se pueden reconstruir vínculos entre la base de datos y AD-001, el motor y AD-002, y la visualización geográfica y AD-003. La etiqueta del gateway no permite verificar dónde se satisfacen NFR-004 y NFR-005, y los enlaces gRPC e InternalRPC carecen de evidencia que justifique su elección. Tampoco se puede asignar con claridad FR-010, FR-011 o DR-008 a un componente responsable.\"}, \"readability\": {\"score\": 4, \"reasoning\": \"La vista carece de agrupaciones que distingan la entrada web, la lógica de aplicación y la persistencia. La etiqueta HTTPS/WSS no indica qué flujo usa cada protocolo, y «Primary Database» puede sugerir una configuración de respaldo que la vista no aclara. Los siete componentes tienen nombres descriptivos y las flechas dirigidas permiten seguir las dependencias principales.\"}}, \"metrics\": {\"asr_coverage\": 0.2857, \"unsupported_inference_rate\": 0.5294}}",
      "l2_raw_response": "{\n  \"scores\": {\n    \"completeness\": {\n      \"score\": 2,\n      \"reasoning\": \"El diagrama no muestra el servidor de respaldo ni la conmutación en 20 minutos de NFR-003 y C-005, el enfriamiento por IP de NFR-005, ni un mecanismo que responda a 100 envíos simultáneos en menos de un segundo según NFR-002. Tampoco se distinguen la consulta por umbrales espacio-temporales y el grafo de relaciones de FR-010 y FR-011, los cinco gráficos de FR-014 a FR-018 ni la validación previa al análisis con error y orientación hacia la gestión de casos de FR-012, FR-013 y DR-008. El frontend web, la base de datos, el motor de algoritmos y la visualización geográfica sí representan capacidades centrales.\"\n    },\n    \"faithfulness\": {\n      \"score\": 2,\n      \"reasoning\": \"El SRS justifica cifrar las consultas de datos personales y limitar las consultas frecuentes por IP, pero no prescribe un gateway que concentre el acceso a cuatro servicios. AD-004 deja abierta la topología y la sección de interfaces de comunicación no fija gRPC, HTTPS/WSS ni InternalRPC. Tampoco se sustenta el acceso directo del motor a la base de datos ni su llamada directa al servicio geográfico. AD-001 a AD-003 y C-001 respaldan la base de datos, el módulo algorítmico, la capacidad cartográfica y el frontend web.\"\n    },\n    \"architectural_rationality\": {\n      \"score\": 3,\n      \"reasoning\": \"El gateway mezcla enrutamiento y seguridad sin identificar dónde se aplica el enfriamiento por IP ni cómo se preserva el cifrado de consultas personales después del ingreso. El acceso directo del motor a la base de datos deja sin responsable visible la comprobación de calidad de FR-012, FR-013 y DR-008. Tampoco se muestra una decisión que atienda la concurrencia de NFR-002 o la conmutación de NFR-003. La separación entre captura y gestión de casos, asistencia de itinerarios, análisis y visualización es una descomposición lógica razonable para FR-001 a FR-004 y FR-009 a FR-013.\"\n    },\n    \"traceability\": {\n      \"score\": 2,\n      \"reasoning\": \"Ningún componente ni enlace cita IDs de requisitos. Se pueden reconstruir vínculos entre la base de datos y AD-001, el motor y AD-002, y la visualización geográfica y AD-003. La etiqueta del gateway no permite verificar dónde se satisfacen NFR-004 y NFR-005, y los enlaces gRPC e InternalRPC carecen de evidencia que justifique su elección. Tampoco se puede asignar con claridad FR-010, FR-011 o DR-008 a un componente responsable.\"\n    },\n    \"readability\": {\n      \"score\": 4,\n      \"reasoning\": \"La vista carece de agrupaciones que distingan la entrada web, la lógica de aplicación y la persistencia. La etiqueta HTTPS/WSS no indica qué flujo usa cada protocolo, y «Primary Database» puede sugerir una configuración de respaldo que la vista no aclara. Los siete componentes tienen nombres descriptivos y las flechas dirigidas permiten seguir las dependencias principales.\"\n    }\n  },\n  \"metrics\": {\n    \"asr_coverage\": 0.2857,\n    \"unsupported_inference_rate\": 0.5294\n  }\n}",
      "l2_normalized_json": "{\"scores\": {\"completeness\": {\"score\": 2, \"reasoning\": \"El diagrama no muestra el servidor de respaldo ni la conmutación en 20 minutos de NFR-003 y C-005, el enfriamiento por IP de NFR-005, ni un mecanismo que responda a 100 envíos simultáneos en menos de un segundo según NFR-002. Tampoco se distinguen la consulta por umbrales espacio-temporales y el grafo de relaciones de FR-010 y FR-011, los cinco gráficos de FR-014 a FR-018 ni la validación previa al análisis con error y orientación hacia la gestión de casos de FR-012, FR-013 y DR-008. El frontend web, la base de datos, el motor de algoritmos y la visualización geográfica sí representan capacidades centrales.\"}, \"faithfulness\": {\"score\": 2, \"reasoning\": \"El SRS justifica cifrar las consultas de datos personales y limitar las consultas frecuentes por IP, pero no prescribe un gateway que concentre el acceso a cuatro servicios. AD-004 deja abierta la topología y la sección de interfaces de comunicación no fija gRPC, HTTPS/WSS ni InternalRPC. Tampoco se sustenta el acceso directo del motor a la base de datos ni su llamada directa al servicio geográfico. AD-001 a AD-003 y C-001 respaldan la base de datos, el módulo algorítmico, la capacidad cartográfica y el frontend web.\"}, \"architectural_rationality\": {\"score\": 3, \"reasoning\": \"El gateway mezcla enrutamiento y seguridad sin identificar dónde se aplica el enfriamiento por IP ni cómo se preserva el cifrado de consultas personales después del ingreso. El acceso directo del motor a la base de datos deja sin responsable visible la comprobación de calidad de FR-012, FR-013 y DR-008. Tampoco se muestra una decisión que atienda la concurrencia de NFR-002 o la conmutación de NFR-003. La separación entre captura y gestión de casos, asistencia de itinerarios, análisis y visualización es una descomposición lógica razonable para FR-001 a FR-004 y FR-009 a FR-013.\"}, \"traceability\": {\"score\": 2, \"reasoning\": \"Ningún componente ni enlace cita IDs de requisitos. Se pueden reconstruir vínculos entre la base de datos y AD-001, el motor y AD-002, y la visualización geográfica y AD-003. La etiqueta del gateway no permite verificar dónde se satisfacen NFR-004 y NFR-005, y los enlaces gRPC e InternalRPC carecen de evidencia que justifique su elección. Tampoco se puede asignar con claridad FR-010, FR-011 o DR-008 a un componente responsable.\"}, \"readability\": {\"score\": 4, \"reasoning\": \"La vista carece de agrupaciones que distingan la entrada web, la lógica de aplicación y la persistencia. La etiqueta HTTPS/WSS no indica qué flujo usa cada protocolo, y «Primary Database» puede sugerir una configuración de respaldo que la vista no aclara. Los siete componentes tienen nombres descriptivos y las flechas dirigidas permiten seguir las dependencias principales.\"}}, \"metrics\": {\"asr_coverage\": 0.2857, \"unsupported_inference_rate\": 0.5294}}",
      "l2_format_repaired": false,
      "l2_error": null,
      "l2_requirement_coverage": 0.5555555555555556,
      "l2_requirement_coverage_percent": 55.55555555555556,
      "l2_requirement_coverage_status": "completed",
      "l2_requirement_coverage_error": null,
      "l2_requirement_coverage_version": "reqcov-main-responsibility-v1",
      "l2_requirement_count": 9,
      "l2_covered_requirement_count": 5,
      "l2_requirement_assessments_json": "[{\"req_id\": \"eivas-R001\", \"main_responsibility\": \"Provide a database-backed web application with epidemiological analysis and geographic visualization.\", \"covered\": 1, \"evidence\": [\"component \\\"Web Application Frontend\\\" as webfrontend\", \"webfrontend --> apigateway : HTTPS/WSS\", \"casereportingservice --> centraldatastore : DatabaseClient\", \"itineraryservice --> centraldatastore : DatabaseClient\", \"epidemiologicalanalyticsengine --> centraldatastore : DatabaseClient\", \"epidemiologicalanalyticsengine --> gisvisualizationservice : InternalRPC\"], \"reason\": \"The view shows a web frontend, shared persistence for reporting, itineraries, and analysis, and an analysis engine connected to geographic visualization.\"}, {\"req_id\": \"eivas-R002\", \"main_responsibility\": \"Capture, submit, and persist epidemiological investigation reports for analysis.\", \"covered\": 1, \"evidence\": [\"component \\\"Case Management and Reporting Service\\\" as casereportingservice\", \"webfrontend --> apigateway : HTTPS/WSS\", \"apigateway --> casereportingservice : gRPC\", \"casereportingservice --> centraldatastore : DatabaseClient\", \"epidemiologicalanalyticsengine --> centraldatastore : DatabaseClient\"], \"reason\": \"The reporting service provides a path from the web frontend to the database that the analysis engine also accesses.\"}, {\"req_id\": \"eivas-R003\", \"main_responsibility\": \"Browse, query, and maintain existing case records, including their completion status.\", \"covered\": 1, \"evidence\": [\"component \\\"Case Management and Reporting Service\\\" as casereportingservice\", \"apigateway --> casereportingservice : gRPC\", \"casereportingservice --> centraldatastore : DatabaseClient\"], \"reason\": \"The named case management service owns case-record management and is connected to the application gateway and database.\"}, {\"req_id\": \"eivas-R004\", \"main_responsibility\": \"Assist itinerary investigations using historical records and map-based location confirmation and itinerary display.\", \"covered\": 1, \"evidence\": [\"component \\\"Itinerary and Location Assistance Service\\\" as itineraryservice\", \"itineraryservice --> centraldatastore : DatabaseClient\", \"itineraryservice --> gisvisualizationservice : InternalRPC\"], \"reason\": \"The itinerary and location assistance service has both data access and a connection to geographic visualization, representing the investigation workflow.\"}, {\"req_id\": \"eivas-R005\", \"main_responsibility\": \"Identify related cases by spatial and temporal proximity and present a relationship graph centered on a confirmed case.\", \"covered\": 0, \"evidence\": [\"component \\\"Epidemiological Algorithm Engine\\\" as epidemiologicalanalyticsengine\", \"epidemiologicalanalyticsengine --> gisvisualizationservice : InternalRPC\"], \"reason\": \"The analysis engine and geographic visualization link leave individual case association and relationship graph generation unspecified.\"}, {\"req_id\": \"eivas-R006\", \"main_responsibility\": \"Analyze outbreaks using case data to produce regional flow maps and case clustering graphs, with feedback when data are insufficient.\", \"covered\": 1, \"evidence\": [\"component \\\"Epidemiological Algorithm Engine\\\" as epidemiologicalanalyticsengine\", \"apigateway --> epidemiologicalanalyticsengine : gRPC\", \"epidemiologicalanalyticsengine --> centraldatastore : DatabaseClient\", \"epidemiologicalanalyticsengine --> gisvisualizationservice : InternalRPC\"], \"reason\": \"The named engine matches the outbreak algorithm module and connects persisted case data to visualization, representing the main analysis flow. Data sufficiency checks and management prompts are unspecified.\"}, {\"req_id\": \"eivas-R007\", \"main_responsibility\": \"Present an outbreak overview with heat maps, climate trends, demographic distributions, and transportation statistics.\", \"covered\": 0, \"evidence\": [\"component \\\"Geographic Visualization Service\\\" as gisvisualizationservice\", \"component \\\"Epidemiological Algorithm Engine\\\" as epidemiologicalanalyticsengine\"], \"reason\": \"Geographic visualization represents map rendering. The view leaves statistical aggregation and the broader outbreak overview unspecified.\"}, {\"req_id\": \"eivas-R008\", \"main_responsibility\": \"Protect personal-information queries through encryption and protect service resources through per-IP query throttling.\", \"covered\": 0, \"evidence\": [\"component \\\"API Gateway and Security Guard\\\" as apigateway\", \"webfrontend --> apigateway : HTTPS/WSS\"], \"reason\": \"HTTPS/WSS represents encrypted frontend transport. The gateway label leaves per-IP query throttling unspecified.\"}, {\"req_id\": \"eivas-R009\", \"main_responsibility\": \"Keep the system running when it receives abnormal or out-of-spec input.\", \"covered\": 0, \"evidence\": [\"component \\\"API Gateway and Security Guard\\\" as apigateway\"], \"reason\": \"The gateway's general security role leaves input validation, safe rejection, and fault containment unspecified.\"}]",
      "l2_requirement_coverage_raw_response": "{\n  \"requirement_assessments\": [\n    {\n      \"req_id\": \"eivas-R001\",\n      \"main_responsibility\": \"Provide a database-backed web application with epidemiological analysis and geographic visualization.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"Web Application Frontend\\\" as webfrontend\",\n        \"webfrontend --> apigateway : HTTPS/WSS\",\n        \"casereportingservice --> centraldatastore : DatabaseClient\",\n        \"itineraryservice --> centraldatastore : DatabaseClient\",\n        \"epidemiologicalanalyticsengine --> centraldatastore : DatabaseClient\",\n        \"epidemiologicalanalyticsengine --> gisvisualizationservice : InternalRPC\"\n      ],\n      \"reason\": \"The view shows a web frontend, shared persistence for reporting, itineraries, and analysis, and an analysis engine connected to geographic visualization.\"\n    },\n    {\n      \"req_id\": \"eivas-R002\",\n      \"main_responsibility\": \"Capture, submit, and persist epidemiological investigation reports for analysis.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"Case Management and Reporting Service\\\" as casereportingservice\",\n        \"webfrontend --> apigateway : HTTPS/WSS\",\n        \"apigateway --> casereportingservice : gRPC\",\n        \"casereportingservice --> centraldatastore : DatabaseClient\",\n        \"epidemiologicalanalyticsengine --> centraldatastore : DatabaseClient\"\n      ],\n      \"reason\": \"The reporting service provides a path from the web frontend to the database that the analysis engine also accesses.\"\n    },\n    {\n      \"req_id\": \"eivas-R003\",\n      \"main_responsibility\": \"Browse, query, and maintain existing case records, including their completion status.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"Case Management and Reporting Service\\\" as casereportingservice\",\n        \"apigateway --> casereportingservice : gRPC\",\n        \"casereportingservice --> centraldatastore : DatabaseClient\"\n      ],\n      \"reason\": \"The named case management service owns case-record management and is connected to the application gateway and database.\"\n    },\n    {\n      \"req_id\": \"eivas-R004\",\n      \"main_responsibility\": \"Assist itinerary investigations using historical records and map-based location confirmation and itinerary display.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"Itinerary and Location Assistance Service\\\" as itineraryservice\",\n        \"itineraryservice --> centraldatastore : DatabaseClient\",\n        \"itineraryservice --> gisvisualizationservice : InternalRPC\"\n      ],\n      \"reason\": \"The itinerary and location assistance service has both data access and a connection to geographic visualization, representing the investigation workflow.\"\n    },\n    {\n      \"req_id\": \"eivas-R005\",\n      \"main_responsibility\": \"Identify related cases by spatial and temporal proximity and present a relationship graph centered on a confirmed case.\",\n      \"covered\": 0,\n      \"evidence\": [\n        \"component \\\"Epidemiological Algorithm Engine\\\" as epidemiologicalanalyticsengine\",\n        \"epidemiologicalanalyticsengine --> gisvisualizationservice : InternalRPC\"\n      ],\n      \"reason\": \"The analysis engine and geographic visualization link leave individual case association and relationship graph generation unspecified.\"\n    },\n    {\n      \"req_id\": \"eivas-R006\",\n      \"main_responsibility\": \"Analyze outbreaks using case data to produce regional flow maps and case clustering graphs, with feedback when data are insufficient.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"Epidemiological Algorithm Engine\\\" as epidemiologicalanalyticsengine\",\n        \"apigateway --> epidemiologicalanalyticsengine : gRPC\",\n        \"epidemiologicalanalyticsengine --> centraldatastore : DatabaseClient\",\n        \"epidemiologicalanalyticsengine --> gisvisualizationservice : InternalRPC\"\n      ],\n      \"reason\": \"The named engine matches the outbreak algorithm module and connects persisted case data to visualization, representing the main analysis flow. Data sufficiency checks and management prompts are unspecified.\"\n    },\n    {\n      \"req_id\": \"eivas-R007\",\n      \"main_responsibility\": \"Present an outbreak overview with heat maps, climate trends, demographic distributions, and transportation statistics.\",\n      \"covered\": 0,\n      \"evidence\": [\n        \"component \\\"Geographic Visualization Service\\\" as gisvisualizationservice\",\n        \"component \\\"Epidemiological Algorithm Engine\\\" as epidemiologicalanalyticsengine\"\n      ],\n      \"reason\": \"Geographic visualization represents map rendering. The view leaves statistical aggregation and the broader outbreak overview unspecified.\"\n    },\n    {\n      \"req_id\": \"eivas-R008\",\n      \"main_responsibility\": \"Protect personal-information queries through encryption and protect service resources through per-IP query throttling.\",\n      \"covered\": 0,\n      \"evidence\": [\n        \"component \\\"API Gateway and Security Guard\\\" as apigateway\",\n        \"webfrontend --> apigateway : HTTPS/WSS\"\n      ],\n      \"reason\": \"HTTPS/WSS represents encrypted frontend transport. The gateway label leaves per-IP query throttling unspecified.\"\n    },\n    {\n      \"req_id\": \"eivas-R009\",\n      \"main_responsibility\": \"Keep the system running when it receives abnormal or out-of-spec input.\",\n      \"covered\": 0,\n      \"evidence\": [\n        \"component \\\"API Gateway and Security Guard\\\" as apigateway\"\n      ],\n      \"reason\": \"The gateway's general security role leaves input validation, safe rejection, and fault containment unspecified.\"\n    }\n  ]\n}",
      "l2_input_signature": "861fd1f35a2ddab15ad475e8294180efb8e46bfc8d826862373740969be3759c",
      "judge_metadata": {
        "transport": "codex-cli",
        "auth": "chatgpt",
        "model": "gpt-6.2-sol",
        "reasoning_effort": "medium"
      }
    }
  },
  "hashes": {
    "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/R2ABench/Dataset/E-R2A/Python/eivas/req_final.jsonl": "f1dd8efe0df6d5ccb0d6ddd08a6aef5413f9fc7ef3fe0744ad3b2c7cc93fcbea",
    "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/R2ABench/Dataset/E-R2A/Python/eivas/AD/ad.puml": "6f1b414b86745e5b58c64509d84f2ce72248d0a8d41fea79775ff2ab5caacf70",
    "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/salidas_evaluacion/Python/eivas/3_modelo_validado.json": "42669fecb80d32b5fc04258447916b79db41ac6b56268eb1526050b0b6ec74a6",
    "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/salidas_evaluacion/Python/eivas/4_codigo_final.puml": "218d77bd0536d3ca5c18cc3d354c9f0418d39a1e8f610c2812e97a30059fe959",
    "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/R2ABench/Dataset/E-R2A/Python/eivas/checked_srs.md": "86bd041d36e0503db9d65ed7b69b47f4a278e44bbe8a6ba39cc4bbeb230af6c1"
  }
}
```


## Tabla comparativa

| # | Lenguaje | Proyecto | Estado operativo | \|R\| entrada | \|R_A\| | \|C\| | \|K\| | Cobertura(R_A) | Revisión estructural | Render SVG | Nodos GT | Relaciones GT | \|C\|/Nodos GT | \|K\|/Rel. GT |
|---:|---|---|---|---:|---:|---:|---:|---:|:---:|:---:|---:|---:|---:|---:|
| 1 | Python | eivas | F3 aceptado | 9 | 9 | 7 | 10 | 100.0 % | Conforme | — | 38 | 5 | 0.18 | 2.00 |
| | | **Promedio** | | 9 | 9 | 7 | 10 | 100.0 % | | | 38 | 5 | 0.18 | 2.00 |

## Evaluación R2ABench

L1 jerárquico usa proporciones de 0 a 1. Las cinco dimensiones de L2 usan escala de 1 a 5. ReqCov se informa en porcentaje.

| Proyecto | L1 | Precisión | Recall | F1 | L2 | Completitud | Fidelidad al SRS | Racionalidad | Trazabilidad | Legibilidad | ReqCov % |
|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|
| Python/eivas | passed | 0.400 | 0.600 | 0.480 | passed | 2 | 2 | 3 | 2 | 4 | 55.6 |

## Estadísticas descriptivas

| Métrica | n | Media | Mediana | Mín. | Máx. |
|---|---:|---:|---:|---:|---:|
| \|R_A\| (requisitos del modelo) | 1 | 9.0 | 9.0 | 9.0 | 9.0 |
| \|C\| (componentes generados) | 1 | 7.0 | 7.0 | 7.0 | 7.0 |
| \|K\| (conectores generados) | 1 | 10.0 | 10.0 | 10.0 | 10.0 |
| Cobertura(R_A) % | 1 | 100.0 | 100.0 | 100.0 | 100.0 |
| Nodos GT | 1 | 38.0 | 38.0 | 38.0 | 38.0 |
| Relaciones GT | 1 | 5.0 | 5.0 | 5.0 | 5.0 |
| \|C\| / Nodos GT | 1 | 0.18 | 0.18 | 0.18 | 0.18 |
| \|K\| / Relaciones GT | 1 | 2.00 | 2.00 | 2.00 | 2.00 |

## Desglose del Ground Truth (`AD/ad.puml`)

| Proyecto | `rectangle` | `component` | `database` | `package` | `node` | `interface` | **Nodos** | `-->` | `..>` | `--` | `..` | **Relaciones** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| eivas | 25 | 0 | 1 | 12 | 0 | 0 | **38** | 5 | 0 | 0 | 0 | **5** |
| **Promedio** | 25.0 | 0.0 | 1.0 | 12.0 | 0.0 | 0.0 | 38.0 | 5.0 | 0.0 | 0.0 | 0.0 | 5.0 |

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
