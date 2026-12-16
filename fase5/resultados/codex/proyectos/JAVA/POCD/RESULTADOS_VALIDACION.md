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
| JAVA/POCD | passed | passed | passed | passed | not_run | not_run | passed | passed | passed |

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

#### JAVA/POCD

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
      "COMP-AUDIT": "COMPAUDIT",
      "COMP-AUTH": "COMPAUTH",
      "COMP-DETECTOR": "COMPDETECTOR",
      "COMP-FILE": "COMPFILE",
      "COMP-GATEWAY": "COMPGATEWAY",
      "COMP-HELP": "COMPHELP",
      "COMP-JOB-BROKER": "COMPJOBBROKER",
      "COMP-MAPPER": "COMPMAPPER",
      "COMP-PARSER": "COMPPARSER",
      "COMP-REPAIR-ADVISOR": "COMPREPAIRADVISOR",
      "COMP-REPAIR-EXEC": "COMPREPAIREXEC",
      "COMP-REPORT": "COMPREPORT",
      "COMP-RULE": "COMPRULE"
    },
    "status": "passed"
  },
  "requirements": {
    "status": "passed",
    "missing_requirements": [],
    "unexpected_requirements": [],
    "modified_requirements": [],
    "input_count": 14,
    "candidate_count": 14,
    "declared_coverage": {
      "universe": "R_A = IDs del candidato (contrato actual F3)",
      "numerator": 14,
      "denominator": 14,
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
      "l1_reference_node_count": 27,
      "l1_predicted_node_count": 13,
      "l1_reference_edge_count": 4,
      "l1_predicted_edge_count": 15,
      "l1_node_coverage": 0.518519,
      "l1_gen_precision": 0.692308,
      "l1_edge_precision": 0.0,
      "l1_edge_recall": 0.0,
      "l1_edge_f1": 0.0,
      "l1_boundary_accuracy": 0.444444,
      "l1_matched_group_count": 9,
      "l1_structural_similarity": 39.705882,
      "l1_structural_discrepancy": 41,
      "l1_structural_denominator": 68,
      "l1_unmatched_reference_node_count": 13,
      "l1_unmatched_predicted_node_count": 4,
      "l1_matched_node_count": 9,
      "l1_layer_disagreement_count": 5,
      "l1_unmatched_reference_edge_count": 4,
      "l1_unmatched_predicted_edge_count": 15,
      "l1_comparable_reference_edge_count": 4,
      "l1_comparable_predicted_edge_count": 15,
      "l1_covered_reference_edge_count": 0,
      "l1_supported_predicted_edge_count": 0,
      "l1_excluded_internal_reference_edge_count": 0,
      "l1_excluded_internal_predicted_edge_count": 0,
      "l1_reference_grouping_node_count": 6,
      "l1_reference_container_edge_count": 4,
      "l1_reference_undirected_edge_count": 0,
      "l1_reference_duplicate_edge_count": 0,
      "l1_reference_layout_edge_count": 0,
      "l1_predicted_grouping_node_count": 0,
      "l1_predicted_container_edge_count": 0,
      "l1_predicted_undirected_edge_count": 0,
      "l1_predicted_duplicate_edge_count": 0,
      "l1_predicted_layout_edge_count": 0,
      "l1_alignment_metric_version": "l1-correspondence-v2",
      "l1_reference_graph_node_count": 33,
      "l1_reference_unanchored_edge_count": 3,
      "l1_reference_included_container_edge_count": 4,
      "l1_predicted_graph_node_count": 13,
      "l1_predicted_unanchored_edge_count": 10,
      "l1_predicted_included_container_edge_count": 0,
      "l1_god_ratio": 0.076923
    },
    "edge_audit": {
      "precision": 0.0,
      "recall": 0.0,
      "f1": 0.0,
      "reference_edges": [
        [
          "Backend::Base Algorithm Layer",
          "Backend::Unified Abstraction Layer"
        ],
        [
          "Backend::Business Logic Layer",
          "Backend::Base Algorithm Layer"
        ],
        [
          "Backend::Unified Abstraction Layer",
          "Backend::Data Access Layer"
        ],
        [
          "Global::Frontend (User Interface Layer)",
          "Backend::Business Logic Layer"
        ]
      ],
      "predicted_edges": [
        [
          "Global::API Gateway & Security Proxy",
          "Global::Asynchronous Message Broker & Task Dispatcher"
        ],
        [
          "Global::API Gateway & Security Proxy",
          "Global::Audit Logging & Monitoring Service"
        ],
        [
          "Global::API Gateway & Security Proxy",
          "Global::Design Artifact Storage & File Manager"
        ],
        [
          "Global::API Gateway & Security Proxy",
          "Global::Help Center & Sample Data Service"
        ],
        [
          "Global::API Gateway & Security Proxy",
          "Global::Identity & Access Management Service"
        ],
        [
          "Global::API Gateway & Security Proxy",
          "Global::Rule & Exclusion Configuration Service"
        ],
        [
          "Global::Asynchronous Message Broker & Task Dispatcher",
          "Global::Consistency Detection Engine"
        ],
        [
          "Global::Asynchronous Message Broker & Task Dispatcher",
          "Global::Repair Execution & Orchestration Engine"
        ],
        [
          "Global::Consistency Detection Engine",
          "Global::History & Report Management Service"
        ],
        [
          "Global::Consistency Detection Engine",
          "Global::Model Alignment & Mapping Service"
        ],
        [
          "Global::Consistency Detection Engine",
          "Global::Repair Recommendation Service"
        ],
        [
          "Global::Consistency Detection Engine",
          "Global::Rule & Exclusion Configuration Service"
        ],
        [
          "Global::Design Artifact Storage & File Manager",
          "Global::Multi-Format Parsing Engine"
        ],
        [
          "Global::Multi-Format Parsing Engine",
          "Global::Model Alignment & Mapping Service"
        ],
        [
          "Global::Repair Execution & Orchestration Engine",
          "Global::History & Report Management Service"
        ]
      ],
      "covered_reference_edges": [],
      "supported_predicted_edges": [],
      "unmatched_reference_edges": [
        [
          "Backend::Base Algorithm Layer",
          "Backend::Unified Abstraction Layer"
        ],
        [
          "Backend::Business Logic Layer",
          "Backend::Base Algorithm Layer"
        ],
        [
          "Backend::Unified Abstraction Layer",
          "Backend::Data Access Layer"
        ],
        [
          "Global::Frontend (User Interface Layer)",
          "Backend::Business Logic Layer"
        ]
      ],
      "unmatched_predicted_edges": [
        [
          "Global::API Gateway & Security Proxy",
          "Global::Asynchronous Message Broker & Task Dispatcher"
        ],
        [
          "Global::API Gateway & Security Proxy",
          "Global::Audit Logging & Monitoring Service"
        ],
        [
          "Global::API Gateway & Security Proxy",
          "Global::Design Artifact Storage & File Manager"
        ],
        [
          "Global::API Gateway & Security Proxy",
          "Global::Help Center & Sample Data Service"
        ],
        [
          "Global::API Gateway & Security Proxy",
          "Global::Identity & Access Management Service"
        ],
        [
          "Global::API Gateway & Security Proxy",
          "Global::Rule & Exclusion Configuration Service"
        ],
        [
          "Global::Asynchronous Message Broker & Task Dispatcher",
          "Global::Consistency Detection Engine"
        ],
        [
          "Global::Asynchronous Message Broker & Task Dispatcher",
          "Global::Repair Execution & Orchestration Engine"
        ],
        [
          "Global::Consistency Detection Engine",
          "Global::History & Report Management Service"
        ],
        [
          "Global::Consistency Detection Engine",
          "Global::Model Alignment & Mapping Service"
        ],
        [
          "Global::Consistency Detection Engine",
          "Global::Repair Recommendation Service"
        ],
        [
          "Global::Consistency Detection Engine",
          "Global::Rule & Exclusion Configuration Service"
        ],
        [
          "Global::Design Artifact Storage & File Manager",
          "Global::Multi-Format Parsing Engine"
        ],
        [
          "Global::Multi-Format Parsing Engine",
          "Global::Model Alignment & Mapping Service"
        ],
        [
          "Global::Repair Execution & Orchestration Engine",
          "Global::History & Report Management Service"
        ]
      ],
      "internal_reference_edges": [],
      "internal_predicted_edges": [],
      "reference_witnesses": [],
      "predicted_witnesses": [],
      "reference_endpoint_anchors": {
        "Backend::Base Algorithm Layer": [],
        "Backend::Base Algorithm Layer::Bipartite Matching": [],
        "Backend::Base Algorithm Layer::Strict Matching": [],
        "Backend::Base Algorithm Layer::String Similarity": [],
        "Backend::Base Algorithm Layer::Type Similarity": [],
        "Backend::Base Algorithm Layer::Weighted Graph Construction": [],
        "Backend::Business Logic Layer": [
          0,
          4,
          6
        ],
        "Backend::Business Logic Layer::Build Topology": [
          6
        ],
        "Backend::Business Logic Layer::Class Attr vs DB Field Inconsistency Detection": [
          0
        ],
        "Backend::Business Logic Layer::Class Diagram Modification": [
          6
        ],
        "Backend::Business Logic Layer::Class vs DB Table Inconsistency Detection": [
          0
        ],
        "Backend::Business Logic Layer::DB & Class Diagram Format Conversion": [],
        "Backend::Business Logic Layer::DB & Class Diagram Matching": [
          4
        ],
        "Backend::Business Logic Layer::Generate Modification Command": [],
        "Backend::Business Logic Layer::Relationship Inconsistency Detection": [
          0
        ],
        "Backend::Business Logic Layer::User Input Acquisition": [],
        "Backend::Data Access Layer": [
          5
        ],
        "Backend::Data Access Layer::Class Diagram Parser": [
          5
        ],
        "Backend::Data Access Layer::Database Connection": [],
        "Backend::Data Access Layer::Database Parser": [
          5
        ],
        "Backend::Unified Abstraction Layer": [],
        "Backend::Unified Abstraction Layer::Comparable Entity Construction": [],
        "Backend::Unified Abstraction Layer::Data Type Mapping": [],
        "Backend::Unified Abstraction Layer::Database Relationship Identification": [],
        "Frontend (User Interface Layer)::Detection Settings": [
          8
        ],
        "Frontend (User Interface Layer)::Display Modification Results": [],
        "Frontend (User Interface Layer)::File Management": [
          1
        ],
        "Frontend (User Interface Layer)::Generate Modification Suggestions": [
          7
        ],
        "Frontend (User Interface Layer)::New User Tutorial": [
          2
        ],
        "Frontend (User Interface Layer)::User Login": [
          3
        ],
        "Frontend (User Interface Layer)::User Registration": [
          3
        ],
        "Global::Backend": [
          0,
          4,
          5,
          6
        ],
        "Global::Frontend (User Interface Layer)": [
          1,
          2,
          3,
          7,
          8
        ]
      },
      "predicted_endpoint_anchors": {
        "Global::API Gateway & Security Proxy": [],
        "Global::Asynchronous Message Broker & Task Dispatcher": [],
        "Global::Audit Logging & Monitoring Service": [],
        "Global::Consistency Detection Engine": [
          0
        ],
        "Global::Design Artifact Storage & File Manager": [
          1
        ],
        "Global::Help Center & Sample Data Service": [
          2
        ],
        "Global::History & Report Management Service": [],
        "Global::Identity & Access Management Service": [
          3
        ],
        "Global::Model Alignment & Mapping Service": [
          4
        ],
        "Global::Multi-Format Parsing Engine": [
          5
        ],
        "Global::Repair Execution & Orchestration Engine": [
          6
        ],
        "Global::Repair Recommendation Service": [
          7
        ],
        "Global::Rule & Exclusion Configuration Service": [
          8
        ]
      },
      "reference_unanchored_edges": [
        [
          "Backend::Base Algorithm Layer",
          "Backend::Unified Abstraction Layer"
        ],
        [
          "Backend::Business Logic Layer",
          "Backend::Base Algorithm Layer"
        ],
        [
          "Backend::Unified Abstraction Layer",
          "Backend::Data Access Layer"
        ]
      ],
      "predicted_unanchored_edges": [
        [
          "Global::API Gateway & Security Proxy",
          "Global::Asynchronous Message Broker & Task Dispatcher"
        ],
        [
          "Global::API Gateway & Security Proxy",
          "Global::Audit Logging & Monitoring Service"
        ],
        [
          "Global::API Gateway & Security Proxy",
          "Global::Design Artifact Storage & File Manager"
        ],
        [
          "Global::API Gateway & Security Proxy",
          "Global::Help Center & Sample Data Service"
        ],
        [
          "Global::API Gateway & Security Proxy",
          "Global::Identity & Access Management Service"
        ],
        [
          "Global::API Gateway & Security Proxy",
          "Global::Rule & Exclusion Configuration Service"
        ],
        [
          "Global::Asynchronous Message Broker & Task Dispatcher",
          "Global::Consistency Detection Engine"
        ],
        [
          "Global::Asynchronous Message Broker & Task Dispatcher",
          "Global::Repair Execution & Orchestration Engine"
        ],
        [
          "Global::Consistency Detection Engine",
          "Global::History & Report Management Service"
        ],
        [
          "Global::Repair Execution & Orchestration Engine",
          "Global::History & Report Management Service"
        ]
      ]
    },
    "alignment_source": "judge",
    "alignment_file": "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/fase5/resultados/codex/proyectos/JAVA/POCD/evidencias_benchmark/l1-96c68a4e8b636e4446f1858253f8016f0361adebb2b899802237981fa25cc7df.json",
    "alignment_provenance": {
      "fingerprint": "cd2b40b6c2652f449cb1b2f467127e4376f693abb2219498017bfd33c837dc32",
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
    "alignment_data_sha256": "7ae97762a1ea0b3cf987298964d126e1fa71b4eca8f83820c9eca42984a3cf41"
  },
  "l2": {
    "status": "passed",
    "model": "gpt-6.2-sol",
    "source": "judge",
    "evidence_file": "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/fase5/resultados/codex/proyectos/JAVA/POCD/evidencias_benchmark/l2-08b60446a8f693dbb6dc9967017343510eef69ca96ac29d0a2e30fef12178f18.json",
    "metrics": {
      "l2_status": "completed",
      "l2_completeness_score": 2,
      "l2_completeness_reasoning": "Faltan la interfaz de usuario, la separación frontend/backend y la capa de acceso a datos exigidas por C-001 y C-002. Multi-Format Parsing Engine no identifica las entradas StarUML MDJ y MySQL, la conexión JDBC ni la conversión mediante Jackson a JSON. Tampoco se muestran los límites de tiempo, CPU y memoria de NFR-001 a NFR-003, el cifrado de todos los flujos sensibles, el acceso por roles ni la selección y autorización previa a la reparación. El diagrama sí representa las capacidades principales de detección y reparación, además de archivos, ayuda, reglas, historial, informes y auditoría. La cobertura ASR cuenta 7 de 22 unidades con una responsabilidad o mecanismo discernible. Las 22 unidades son FR-013 a FR-016 por separado, FR-017 a FR-023 como grupo, FR-024 y FR-026 como grupo de sugerencias, FR-025 y FR-027 como grupo de ejecución, NFR-001 a NFR-004 y NFR-007 a NFR-013 por separado, C-001, C-002 y C-005 por separado, y C-006 y C-007 como grupo. Se acreditan el emparejamiento, la detección, las sugerencias, la ejecución, la asincronía, el registro de operaciones y la modularidad lógica. Este último crédito no verifica el despliegue independiente.",
      "l2_faithfulness_score": 2,
      "l2_faithfulness_reasoning": "NFR-004 respalda la detección asíncrona, pero no aporta evidencia para un intermediario de mensajes ni para aplicar la misma cola a la reparación. NFR-007 y NFR-012 respaldan el cifrado y una API abierta, pero no especifican un API Gateway & Security Proxy. Las relaciones introducen elecciones de integración sin respaldo en el SRS, entre ellas gRPC para el emparejamiento, AMQP para el despacho y un flujo asíncrono de eventos para la auditoría. Se cuentan 17 de 28 elementos con al menos una inferencia sin respaldo concreto, incluidos 2 de los 13 componentes y las 15 relaciones etiquetadas. Cada relación se cuenta una vez cuando su etiqueta añade un mecanismo no especificado, aunque la dependencia funcional sí tenga respaldo.",
      "l2_architectural_rationality_score": 2,
      "l2_architectural_rationality_reasoning": "La vista plana no materializa las tres capas de C-001 ni el límite frontend/backend de C-002. File Manager se conecta al analizador, pero el diagrama no muestra la adquisición de metadatos desde MySQL mediante JDBC ni cómo se entregan los modelos JSON al núcleo. El motor de detección apunta al servicio de sugerencias y el despachador al ejecutor, sin representar la selección del usuario, la autorización, la detección previa exitosa para la reparación de base de datos o el orden de reparación de FR-024 a FR-027 y AD-004. El despacho asíncrono responde a NFR-004, pero no muestra cómo se controlan el tiempo, la CPU y la memoria conforme a NFR-001 a NFR-003.",
      "l2_traceability_score": 1,
      "l2_traceability_reasoning": "Ninguno de los 13 componentes ni de las 15 relaciones cita un ID de requisito o un vínculo de evidencia. Los nombres permiten inferir correspondencias como Rule & Exclusion Configuration Service con FR-007 y FR-008, y Audit Logging & Monitoring Service con NFR-010 y DR-013. Esas correspondencias no justifican las decisiones de integración. Por ejemplo, no se puede vincular Parser → Mapper mediante gRPC con C-006 y C-007, que exigen la conversión de datos a JSON mediante Jackson, ni el consumo de una cola por el ejecutor con FR-025 y FR-027.",
      "l2_readability_score": 3,
      "l2_readability_reasoning": "Los nombres de los componentes permiten reconocer el flujo central, pero la presentación plana dificulta distinguir la interfaz, la lógica de negocio, el acceso a datos y los sistemas externos. Rótulos como Database/RPC y REST/Event dejan ambiguo si indican alternativas o mecanismos simultáneos. También resulta difícil seguir el recorrido del usuario hasta las sugerencias, los resultados de reparación y el historial porque la vista carece de un actor y solo muestra conexiones entrantes a History & Report Management Service desde el motor de detección y el ejecutor de reparaciones.",
      "l2_asr_coverage": 0.3182,
      "l2_unsupported_inference_rate": 0.6071,
      "l2_raw_json": "{\"scores\": {\"completeness\": {\"score\": 2, \"reasoning\": \"Faltan la interfaz de usuario, la separación frontend/backend y la capa de acceso a datos exigidas por C-001 y C-002. Multi-Format Parsing Engine no identifica las entradas StarUML MDJ y MySQL, la conexión JDBC ni la conversión mediante Jackson a JSON. Tampoco se muestran los límites de tiempo, CPU y memoria de NFR-001 a NFR-003, el cifrado de todos los flujos sensibles, el acceso por roles ni la selección y autorización previa a la reparación. El diagrama sí representa las capacidades principales de detección y reparación, además de archivos, ayuda, reglas, historial, informes y auditoría. La cobertura ASR cuenta 7 de 22 unidades con una responsabilidad o mecanismo discernible. Las 22 unidades son FR-013 a FR-016 por separado, FR-017 a FR-023 como grupo, FR-024 y FR-026 como grupo de sugerencias, FR-025 y FR-027 como grupo de ejecución, NFR-001 a NFR-004 y NFR-007 a NFR-013 por separado, C-001, C-002 y C-005 por separado, y C-006 y C-007 como grupo. Se acreditan el emparejamiento, la detección, las sugerencias, la ejecución, la asincronía, el registro de operaciones y la modularidad lógica. Este último crédito no verifica el despliegue independiente.\"}, \"faithfulness\": {\"score\": 2, \"reasoning\": \"NFR-004 respalda la detección asíncrona, pero no aporta evidencia para un intermediario de mensajes ni para aplicar la misma cola a la reparación. NFR-007 y NFR-012 respaldan el cifrado y una API abierta, pero no especifican un API Gateway & Security Proxy. Las relaciones introducen elecciones de integración sin respaldo en el SRS, entre ellas gRPC para el emparejamiento, AMQP para el despacho y un flujo asíncrono de eventos para la auditoría. Se cuentan 17 de 28 elementos con al menos una inferencia sin respaldo concreto, incluidos 2 de los 13 componentes y las 15 relaciones etiquetadas. Cada relación se cuenta una vez cuando su etiqueta añade un mecanismo no especificado, aunque la dependencia funcional sí tenga respaldo.\"}, \"architectural_rationality\": {\"score\": 2, \"reasoning\": \"La vista plana no materializa las tres capas de C-001 ni el límite frontend/backend de C-002. File Manager se conecta al analizador, pero el diagrama no muestra la adquisición de metadatos desde MySQL mediante JDBC ni cómo se entregan los modelos JSON al núcleo. El motor de detección apunta al servicio de sugerencias y el despachador al ejecutor, sin representar la selección del usuario, la autorización, la detección previa exitosa para la reparación de base de datos o el orden de reparación de FR-024 a FR-027 y AD-004. El despacho asíncrono responde a NFR-004, pero no muestra cómo se controlan el tiempo, la CPU y la memoria conforme a NFR-001 a NFR-003.\"}, \"traceability\": {\"score\": 1, \"reasoning\": \"Ninguno de los 13 componentes ni de las 15 relaciones cita un ID de requisito o un vínculo de evidencia. Los nombres permiten inferir correspondencias como Rule & Exclusion Configuration Service con FR-007 y FR-008, y Audit Logging & Monitoring Service con NFR-010 y DR-013. Esas correspondencias no justifican las decisiones de integración. Por ejemplo, no se puede vincular Parser → Mapper mediante gRPC con C-006 y C-007, que exigen la conversión de datos a JSON mediante Jackson, ni el consumo de una cola por el ejecutor con FR-025 y FR-027.\"}, \"readability\": {\"score\": 3, \"reasoning\": \"Los nombres de los componentes permiten reconocer el flujo central, pero la presentación plana dificulta distinguir la interfaz, la lógica de negocio, el acceso a datos y los sistemas externos. Rótulos como Database/RPC y REST/Event dejan ambiguo si indican alternativas o mecanismos simultáneos. También resulta difícil seguir el recorrido del usuario hasta las sugerencias, los resultados de reparación y el historial porque la vista carece de un actor y solo muestra conexiones entrantes a History & Report Management Service desde el motor de detección y el ejecutor de reparaciones.\"}}, \"metrics\": {\"asr_coverage\": 0.3182, \"unsupported_inference_rate\": 0.6071}}",
      "l2_raw_response": "{\n  \"scores\": {\n    \"completeness\": {\n      \"score\": 2,\n      \"reasoning\": \"Faltan la interfaz de usuario, la separación frontend/backend y la capa de acceso a datos exigidas por C-001 y C-002. Multi-Format Parsing Engine no identifica las entradas StarUML MDJ y MySQL, la conexión JDBC ni la conversión mediante Jackson a JSON. Tampoco se muestran los límites de tiempo, CPU y memoria de NFR-001 a NFR-003, el cifrado de todos los flujos sensibles, el acceso por roles ni la selección y autorización previa a la reparación. El diagrama sí representa las capacidades principales de detección y reparación, además de archivos, ayuda, reglas, historial, informes y auditoría. La cobertura ASR cuenta 7 de 22 unidades con una responsabilidad o mecanismo discernible. Las 22 unidades son FR-013 a FR-016 por separado, FR-017 a FR-023 como grupo, FR-024 y FR-026 como grupo de sugerencias, FR-025 y FR-027 como grupo de ejecución, NFR-001 a NFR-004 y NFR-007 a NFR-013 por separado, C-001, C-002 y C-005 por separado, y C-006 y C-007 como grupo. Se acreditan el emparejamiento, la detección, las sugerencias, la ejecución, la asincronía, el registro de operaciones y la modularidad lógica. Este último crédito no verifica el despliegue independiente.\"\n    },\n    \"faithfulness\": {\n      \"score\": 2,\n      \"reasoning\": \"NFR-004 respalda la detección asíncrona, pero no aporta evidencia para un intermediario de mensajes ni para aplicar la misma cola a la reparación. NFR-007 y NFR-012 respaldan el cifrado y una API abierta, pero no especifican un API Gateway & Security Proxy. Las relaciones introducen elecciones de integración sin respaldo en el SRS, entre ellas gRPC para el emparejamiento, AMQP para el despacho y un flujo asíncrono de eventos para la auditoría. Se cuentan 17 de 28 elementos con al menos una inferencia sin respaldo concreto, incluidos 2 de los 13 componentes y las 15 relaciones etiquetadas. Cada relación se cuenta una vez cuando su etiqueta añade un mecanismo no especificado, aunque la dependencia funcional sí tenga respaldo.\"\n    },\n    \"architectural_rationality\": {\n      \"score\": 2,\n      \"reasoning\": \"La vista plana no materializa las tres capas de C-001 ni el límite frontend/backend de C-002. File Manager se conecta al analizador, pero el diagrama no muestra la adquisición de metadatos desde MySQL mediante JDBC ni cómo se entregan los modelos JSON al núcleo. El motor de detección apunta al servicio de sugerencias y el despachador al ejecutor, sin representar la selección del usuario, la autorización, la detección previa exitosa para la reparación de base de datos o el orden de reparación de FR-024 a FR-027 y AD-004. El despacho asíncrono responde a NFR-004, pero no muestra cómo se controlan el tiempo, la CPU y la memoria conforme a NFR-001 a NFR-003.\"\n    },\n    \"traceability\": {\n      \"score\": 1,\n      \"reasoning\": \"Ninguno de los 13 componentes ni de las 15 relaciones cita un ID de requisito o un vínculo de evidencia. Los nombres permiten inferir correspondencias como Rule & Exclusion Configuration Service con FR-007 y FR-008, y Audit Logging & Monitoring Service con NFR-010 y DR-013. Esas correspondencias no justifican las decisiones de integración. Por ejemplo, no se puede vincular Parser → Mapper mediante gRPC con C-006 y C-007, que exigen la conversión de datos a JSON mediante Jackson, ni el consumo de una cola por el ejecutor con FR-025 y FR-027.\"\n    },\n    \"readability\": {\n      \"score\": 3,\n      \"reasoning\": \"Los nombres de los componentes permiten reconocer el flujo central, pero la presentación plana dificulta distinguir la interfaz, la lógica de negocio, el acceso a datos y los sistemas externos. Rótulos como Database/RPC y REST/Event dejan ambiguo si indican alternativas o mecanismos simultáneos. También resulta difícil seguir el recorrido del usuario hasta las sugerencias, los resultados de reparación y el historial porque la vista carece de un actor y solo muestra conexiones entrantes a History & Report Management Service desde el motor de detección y el ejecutor de reparaciones.\"\n    }\n  },\n  \"metrics\": {\n    \"asr_coverage\": 0.3182,\n    \"unsupported_inference_rate\": 0.6071\n  }\n}",
      "l2_normalized_json": "{\"scores\": {\"completeness\": {\"score\": 2, \"reasoning\": \"Faltan la interfaz de usuario, la separación frontend/backend y la capa de acceso a datos exigidas por C-001 y C-002. Multi-Format Parsing Engine no identifica las entradas StarUML MDJ y MySQL, la conexión JDBC ni la conversión mediante Jackson a JSON. Tampoco se muestran los límites de tiempo, CPU y memoria de NFR-001 a NFR-003, el cifrado de todos los flujos sensibles, el acceso por roles ni la selección y autorización previa a la reparación. El diagrama sí representa las capacidades principales de detección y reparación, además de archivos, ayuda, reglas, historial, informes y auditoría. La cobertura ASR cuenta 7 de 22 unidades con una responsabilidad o mecanismo discernible. Las 22 unidades son FR-013 a FR-016 por separado, FR-017 a FR-023 como grupo, FR-024 y FR-026 como grupo de sugerencias, FR-025 y FR-027 como grupo de ejecución, NFR-001 a NFR-004 y NFR-007 a NFR-013 por separado, C-001, C-002 y C-005 por separado, y C-006 y C-007 como grupo. Se acreditan el emparejamiento, la detección, las sugerencias, la ejecución, la asincronía, el registro de operaciones y la modularidad lógica. Este último crédito no verifica el despliegue independiente.\"}, \"faithfulness\": {\"score\": 2, \"reasoning\": \"NFR-004 respalda la detección asíncrona, pero no aporta evidencia para un intermediario de mensajes ni para aplicar la misma cola a la reparación. NFR-007 y NFR-012 respaldan el cifrado y una API abierta, pero no especifican un API Gateway & Security Proxy. Las relaciones introducen elecciones de integración sin respaldo en el SRS, entre ellas gRPC para el emparejamiento, AMQP para el despacho y un flujo asíncrono de eventos para la auditoría. Se cuentan 17 de 28 elementos con al menos una inferencia sin respaldo concreto, incluidos 2 de los 13 componentes y las 15 relaciones etiquetadas. Cada relación se cuenta una vez cuando su etiqueta añade un mecanismo no especificado, aunque la dependencia funcional sí tenga respaldo.\"}, \"architectural_rationality\": {\"score\": 2, \"reasoning\": \"La vista plana no materializa las tres capas de C-001 ni el límite frontend/backend de C-002. File Manager se conecta al analizador, pero el diagrama no muestra la adquisición de metadatos desde MySQL mediante JDBC ni cómo se entregan los modelos JSON al núcleo. El motor de detección apunta al servicio de sugerencias y el despachador al ejecutor, sin representar la selección del usuario, la autorización, la detección previa exitosa para la reparación de base de datos o el orden de reparación de FR-024 a FR-027 y AD-004. El despacho asíncrono responde a NFR-004, pero no muestra cómo se controlan el tiempo, la CPU y la memoria conforme a NFR-001 a NFR-003.\"}, \"traceability\": {\"score\": 1, \"reasoning\": \"Ninguno de los 13 componentes ni de las 15 relaciones cita un ID de requisito o un vínculo de evidencia. Los nombres permiten inferir correspondencias como Rule & Exclusion Configuration Service con FR-007 y FR-008, y Audit Logging & Monitoring Service con NFR-010 y DR-013. Esas correspondencias no justifican las decisiones de integración. Por ejemplo, no se puede vincular Parser → Mapper mediante gRPC con C-006 y C-007, que exigen la conversión de datos a JSON mediante Jackson, ni el consumo de una cola por el ejecutor con FR-025 y FR-027.\"}, \"readability\": {\"score\": 3, \"reasoning\": \"Los nombres de los componentes permiten reconocer el flujo central, pero la presentación plana dificulta distinguir la interfaz, la lógica de negocio, el acceso a datos y los sistemas externos. Rótulos como Database/RPC y REST/Event dejan ambiguo si indican alternativas o mecanismos simultáneos. También resulta difícil seguir el recorrido del usuario hasta las sugerencias, los resultados de reparación y el historial porque la vista carece de un actor y solo muestra conexiones entrantes a History & Report Management Service desde el motor de detección y el ejecutor de reparaciones.\"}}, \"metrics\": {\"asr_coverage\": 0.3182, \"unsupported_inference_rate\": 0.6071}}",
      "l2_format_repaired": false,
      "l2_error": null,
      "l2_requirement_coverage": 0.8571428571428571,
      "l2_requirement_coverage_percent": 85.71428571428571,
      "l2_requirement_coverage_status": "completed",
      "l2_requirement_coverage_error": null,
      "l2_requirement_coverage_version": "reqcov-main-responsibility-v1",
      "l2_requirement_count": 14,
      "l2_covered_requirement_count": 12,
      "l2_requirement_assessments_json": "[{\"req_id\": \"POCD-R001\", \"main_responsibility\": \"Manage account registration, login, and persistent account data, and enforce role-based access to protected resources.\", \"covered\": 1, \"evidence\": [\"component \\\"Identity & Access Management Service\\\" as COMPAUTH\", \"COMPGATEWAY --> COMPAUTH : gRPC/HTTPS\"], \"reason\": \"The identity service represents account and access management, and the gateway connection places it on the resource access path.\"}, {\"req_id\": \"POCD-R002\", \"main_responsibility\": \"Manage class-diagram and database files and their metadata for logged-in users, with persistent storage and an up-to-date file list.\", \"covered\": 1, \"evidence\": [\"component \\\"Design Artifact Storage & File Manager\\\" as COMPFILE\", \"COMPGATEWAY --> COMPFILE : HTTPS/REST\"], \"reason\": \"The file manager owns design artifact management and storage, and the gateway provides an access path to it.\"}, {\"req_id\": \"POCD-R003\", \"main_responsibility\": \"Parse StarUML MDJ and MySQL design inputs, extract their model data, and normalize and retain the parsed models for downstream analysis.\", \"covered\": 1, \"evidence\": [\"component \\\"Multi-Format Parsing Engine\\\" as COMPPARSER\", \"COMPFILE --> COMPPARSER : REST/RPC\", \"COMPPARSER --> COMPMAPPER : gRPC\"], \"reason\": \"The multi-format parser receives design artifacts and supplies parsed data to the mapping service.\"}, {\"req_id\": \"POCD-R004\", \"main_responsibility\": \"Establish and retain correspondences between class-diagram and database entities, attributes, and relationships for later consistency detection.\", \"covered\": 1, \"evidence\": [\"component \\\"Model Alignment & Mapping Service\\\" as COMPMAPPER\", \"COMPPARSER --> COMPMAPPER : gRPC\", \"COMPDETECTOR --> COMPMAPPER : Database/RPC\"], \"reason\": \"The mapping service receives parsed models and makes model correspondences available to the detection engine.\"}, {\"req_id\": \"POCD-R005\", \"main_responsibility\": \"Detect and report structural and relationship inconsistencies between class diagrams and databases.\", \"covered\": 1, \"evidence\": [\"component \\\"Consistency Detection Engine\\\" as COMPDETECTOR\", \"COMPDETECTOR --> COMPMAPPER : Database/RPC\", \"COMPDETECTOR --> COMPREPORT : REST/Event\"], \"reason\": \"The detection engine uses model mappings and has a direct path to the reporting service.\"}, {\"req_id\": \"POCD-R006\", \"main_responsibility\": \"Let logged-in users select, customize, and save detection rules and exclusions for classes and database tables.\", \"covered\": 1, \"evidence\": [\"component \\\"Rule & Exclusion Configuration Service\\\" as COMPRULE\", \"COMPGATEWAY --> COMPRULE : HTTPS/REST\", \"COMPDETECTOR --> COMPRULE : REST/RPC\"], \"reason\": \"The configuration service owns rules and exclusions, with connections for gateway access and use by the detection engine.\"}, {\"req_id\": \"POCD-R007\", \"main_responsibility\": \"Retain detection and modification history and let logged-in users review records and export detection reports.\", \"covered\": 1, \"evidence\": [\"component \\\"History & Report Management Service\\\" as COMPREPORT\", \"COMPDETECTOR --> COMPREPORT : REST/Event\", \"COMPREPAIREXEC --> COMPREPORT : REST/Event\"], \"reason\": \"The history and reporting service represents record and report management for both detection and repair execution.\"}, {\"req_id\": \"POCD-R008-A\", \"main_responsibility\": \"Generate and present class-diagram and database repair suggestions based on detection results and selected repair targets.\", \"covered\": 1, \"evidence\": [\"component \\\"Repair Recommendation Service\\\" as COMPREPAIRADVISOR\", \"COMPDETECTOR --> COMPREPAIRADVISOR : REST/RPC\"], \"reason\": \"The recommendation service owns repair suggestion generation and is connected to the detection engine.\"}, {\"req_id\": \"POCD-R008-B\", \"main_responsibility\": \"Execute requested class-diagram and database repairs in dependency order, retain operations and results, and report execution exceptions.\", \"covered\": 1, \"evidence\": [\"component \\\"Repair Execution & Orchestration Engine\\\" as COMPREPAIREXEC\", \"COMPJOBBROKER --> COMPREPAIREXEC : Message Queue Consumer\", \"COMPREPAIREXEC --> COMPREPORT : REST/Event\"], \"reason\": \"The repair engine owns execution and orchestration, receives dispatched tasks, and connects to the history and reporting service.\"}, {\"req_id\": \"POCD-R009\", \"main_responsibility\": \"Provide browsable and searchable help and detection examples, with downloadable sample class-diagram and database files.\", \"covered\": 1, \"evidence\": [\"component \\\"Help Center & Sample Data Service\\\" as COMPHELP\", \"COMPGATEWAY --> COMPHELP : HTTPS/REST\"], \"reason\": \"The dedicated service provides help and sample data through the gateway.\"}, {\"req_id\": \"POCD-R010\", \"main_responsibility\": \"Support independent module development and deployment and accommodate future data types and structures in the data model.\", \"covered\": 0, \"evidence\": [\"COMPPARSER --> COMPMAPPER : gRPC\", \"COMPDETECTOR --> COMPRULE : REST/RPC\"], \"reason\": \"The service boundaries and explicit interfaces support modular independence. The view leaves data-model extensibility unrepresented.\"}, {\"req_id\": \"POCD-R011\", \"main_responsibility\": \"Expose open APIs for third-party integration and extension.\", \"covered\": 0, \"evidence\": [\"component \\\"API Gateway & Security Proxy\\\" as COMPGATEWAY\", \"COMPGATEWAY --> COMPFILE : HTTPS/REST\"], \"reason\": \"The gateway links depict calls to internal services. The view leaves an open interface for third-party applications unidentified.\"}, {\"req_id\": \"POCD-R012\", \"main_responsibility\": \"Protect sensitive data in transit and capture operation logs for security auditing, retrospective review, and monitoring.\", \"covered\": 1, \"evidence\": [\"COMPGATEWAY --> COMPAUTH : gRPC/HTTPS\", \"COMPGATEWAY --> COMPFILE : HTTPS/REST\", \"COMPGATEWAY --> COMPAUDIT : Asynchronous Event Stream\", \"component \\\"Audit Logging & Monitoring Service\\\" as COMPAUDIT\"], \"reason\": \"HTTPS appears on identity and file service links, and the gateway streams events to a dedicated audit logging and monitoring service.\"}, {\"req_id\": \"POCD-R013\", \"main_responsibility\": \"Run detection without blocking users and complete detection on databases with thousands of entities within 30 minutes.\", \"covered\": 1, \"evidence\": [\"component \\\"Asynchronous Message Broker & Task Dispatcher\\\" as COMPJOBBROKER\", \"COMPGATEWAY --> COMPJOBBROKER : AMQP/Message Queue\", \"COMPJOBBROKER --> COMPDETECTOR : Message Queue Consumer\"], \"reason\": \"The queue decouples detection execution from the gateway request path, allowing detection jobs to run while users continue working. The timing target is a runtime criterion.\"}]",
      "l2_requirement_coverage_raw_response": "{\n  \"requirement_assessments\": [\n    {\n      \"req_id\": \"POCD-R001\",\n      \"main_responsibility\": \"Manage account registration, login, and persistent account data, and enforce role-based access to protected resources.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"Identity & Access Management Service\\\" as COMPAUTH\",\n        \"COMPGATEWAY --> COMPAUTH : gRPC/HTTPS\"\n      ],\n      \"reason\": \"The identity service represents account and access management, and the gateway connection places it on the resource access path.\"\n    },\n    {\n      \"req_id\": \"POCD-R002\",\n      \"main_responsibility\": \"Manage class-diagram and database files and their metadata for logged-in users, with persistent storage and an up-to-date file list.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"Design Artifact Storage & File Manager\\\" as COMPFILE\",\n        \"COMPGATEWAY --> COMPFILE : HTTPS/REST\"\n      ],\n      \"reason\": \"The file manager owns design artifact management and storage, and the gateway provides an access path to it.\"\n    },\n    {\n      \"req_id\": \"POCD-R003\",\n      \"main_responsibility\": \"Parse StarUML MDJ and MySQL design inputs, extract their model data, and normalize and retain the parsed models for downstream analysis.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"Multi-Format Parsing Engine\\\" as COMPPARSER\",\n        \"COMPFILE --> COMPPARSER : REST/RPC\",\n        \"COMPPARSER --> COMPMAPPER : gRPC\"\n      ],\n      \"reason\": \"The multi-format parser receives design artifacts and supplies parsed data to the mapping service.\"\n    },\n    {\n      \"req_id\": \"POCD-R004\",\n      \"main_responsibility\": \"Establish and retain correspondences between class-diagram and database entities, attributes, and relationships for later consistency detection.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"Model Alignment & Mapping Service\\\" as COMPMAPPER\",\n        \"COMPPARSER --> COMPMAPPER : gRPC\",\n        \"COMPDETECTOR --> COMPMAPPER : Database/RPC\"\n      ],\n      \"reason\": \"The mapping service receives parsed models and makes model correspondences available to the detection engine.\"\n    },\n    {\n      \"req_id\": \"POCD-R005\",\n      \"main_responsibility\": \"Detect and report structural and relationship inconsistencies between class diagrams and databases.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"Consistency Detection Engine\\\" as COMPDETECTOR\",\n        \"COMPDETECTOR --> COMPMAPPER : Database/RPC\",\n        \"COMPDETECTOR --> COMPREPORT : REST/Event\"\n      ],\n      \"reason\": \"The detection engine uses model mappings and has a direct path to the reporting service.\"\n    },\n    {\n      \"req_id\": \"POCD-R006\",\n      \"main_responsibility\": \"Let logged-in users select, customize, and save detection rules and exclusions for classes and database tables.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"Rule & Exclusion Configuration Service\\\" as COMPRULE\",\n        \"COMPGATEWAY --> COMPRULE : HTTPS/REST\",\n        \"COMPDETECTOR --> COMPRULE : REST/RPC\"\n      ],\n      \"reason\": \"The configuration service owns rules and exclusions, with connections for gateway access and use by the detection engine.\"\n    },\n    {\n      \"req_id\": \"POCD-R007\",\n      \"main_responsibility\": \"Retain detection and modification history and let logged-in users review records and export detection reports.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"History & Report Management Service\\\" as COMPREPORT\",\n        \"COMPDETECTOR --> COMPREPORT : REST/Event\",\n        \"COMPREPAIREXEC --> COMPREPORT : REST/Event\"\n      ],\n      \"reason\": \"The history and reporting service represents record and report management for both detection and repair execution.\"\n    },\n    {\n      \"req_id\": \"POCD-R008-A\",\n      \"main_responsibility\": \"Generate and present class-diagram and database repair suggestions based on detection results and selected repair targets.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"Repair Recommendation Service\\\" as COMPREPAIRADVISOR\",\n        \"COMPDETECTOR --> COMPREPAIRADVISOR : REST/RPC\"\n      ],\n      \"reason\": \"The recommendation service owns repair suggestion generation and is connected to the detection engine.\"\n    },\n    {\n      \"req_id\": \"POCD-R008-B\",\n      \"main_responsibility\": \"Execute requested class-diagram and database repairs in dependency order, retain operations and results, and report execution exceptions.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"Repair Execution & Orchestration Engine\\\" as COMPREPAIREXEC\",\n        \"COMPJOBBROKER --> COMPREPAIREXEC : Message Queue Consumer\",\n        \"COMPREPAIREXEC --> COMPREPORT : REST/Event\"\n      ],\n      \"reason\": \"The repair engine owns execution and orchestration, receives dispatched tasks, and connects to the history and reporting service.\"\n    },\n    {\n      \"req_id\": \"POCD-R009\",\n      \"main_responsibility\": \"Provide browsable and searchable help and detection examples, with downloadable sample class-diagram and database files.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"Help Center & Sample Data Service\\\" as COMPHELP\",\n        \"COMPGATEWAY --> COMPHELP : HTTPS/REST\"\n      ],\n      \"reason\": \"The dedicated service provides help and sample data through the gateway.\"\n    },\n    {\n      \"req_id\": \"POCD-R010\",\n      \"main_responsibility\": \"Support independent module development and deployment and accommodate future data types and structures in the data model.\",\n      \"covered\": 0,\n      \"evidence\": [\n        \"COMPPARSER --> COMPMAPPER : gRPC\",\n        \"COMPDETECTOR --> COMPRULE : REST/RPC\"\n      ],\n      \"reason\": \"The service boundaries and explicit interfaces support modular independence. The view leaves data-model extensibility unrepresented.\"\n    },\n    {\n      \"req_id\": \"POCD-R011\",\n      \"main_responsibility\": \"Expose open APIs for third-party integration and extension.\",\n      \"covered\": 0,\n      \"evidence\": [\n        \"component \\\"API Gateway & Security Proxy\\\" as COMPGATEWAY\",\n        \"COMPGATEWAY --> COMPFILE : HTTPS/REST\"\n      ],\n      \"reason\": \"The gateway links depict calls to internal services. The view leaves an open interface for third-party applications unidentified.\"\n    },\n    {\n      \"req_id\": \"POCD-R012\",\n      \"main_responsibility\": \"Protect sensitive data in transit and capture operation logs for security auditing, retrospective review, and monitoring.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"COMPGATEWAY --> COMPAUTH : gRPC/HTTPS\",\n        \"COMPGATEWAY --> COMPFILE : HTTPS/REST\",\n        \"COMPGATEWAY --> COMPAUDIT : Asynchronous Event Stream\",\n        \"component \\\"Audit Logging & Monitoring Service\\\" as COMPAUDIT\"\n      ],\n      \"reason\": \"HTTPS appears on identity and file service links, and the gateway streams events to a dedicated audit logging and monitoring service.\"\n    },\n    {\n      \"req_id\": \"POCD-R013\",\n      \"main_responsibility\": \"Run detection without blocking users and complete detection on databases with thousands of entities within 30 minutes.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"Asynchronous Message Broker & Task Dispatcher\\\" as COMPJOBBROKER\",\n        \"COMPGATEWAY --> COMPJOBBROKER : AMQP/Message Queue\",\n        \"COMPJOBBROKER --> COMPDETECTOR : Message Queue Consumer\"\n      ],\n      \"reason\": \"The queue decouples detection execution from the gateway request path, allowing detection jobs to run while users continue working. The timing target is a runtime criterion.\"\n    }\n  ]\n}",
      "l2_input_signature": "ed97da86ce7f6b1148b7a9703242ee7590ff3c642446110f2408003a65737b9f",
      "judge_metadata": {
        "transport": "codex-cli",
        "auth": "chatgpt",
        "model": "gpt-6.2-sol",
        "reasoning_effort": "medium"
      }
    }
  },
  "hashes": {
    "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/R2ABench/Dataset/E-R2A/JAVA/POCD/req_final.jsonl": "9d285b5f236f1991863e693448e150c6b506b8e7c6b63eef993c4f6ada7f7e52",
    "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/R2ABench/Dataset/E-R2A/JAVA/POCD/AD/ad.puml": "c76a92e86889b68f3ab47bcf738814e97f7199511252b3c6d96b23c66f9644fc",
    "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/salidas_evaluacion/JAVA/POCD/3_modelo_validado.json": "21c3b68227a118e829e44140f3ed1b62b7e8e8beb13705a0bb08ab999d0d54a9",
    "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/salidas_evaluacion/JAVA/POCD/4_codigo_final.puml": "265cc64b951e39d93b7e768e08165f062b90e54271287dd2ed7b9ecbd26c675d",
    "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/R2ABench/Dataset/E-R2A/JAVA/POCD/checked_srs.md": "f4695a8727c8e0f5ec718a1eb62c721f2e98faa979f9630a6a13a9b0f33978e6"
  }
}
```


## Tabla comparativa

| # | Lenguaje | Proyecto | Estado operativo | \|R\| entrada | \|R_A\| | \|C\| | \|K\| | Cobertura(R_A) | Revisión estructural | Render SVG | Nodos GT | Relaciones GT | \|C\|/Nodos GT | \|K\|/Rel. GT |
|---:|---|---|---|---:|---:|---:|---:|---:|:---:|:---:|---:|---:|---:|---:|
| 1 | JAVA | POCD | F3 aceptado | 14 | 14 | 13 | 15 | 100.0 % | Conforme | — | 33 | 4 | 0.39 | 3.75 |
| | | **Promedio** | | 14 | 14 | 13 | 15 | 100.0 % | | | 33 | 4 | 0.39 | 3.75 |

## Evaluación R2ABench

L1 jerárquico usa proporciones de 0 a 1. Las cinco dimensiones de L2 usan escala de 1 a 5. ReqCov se informa en porcentaje.

| Proyecto | L1 | Precisión | Recall | F1 | L2 | Completitud | Fidelidad al SRS | Racionalidad | Trazabilidad | Legibilidad | ReqCov % |
|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|
| JAVA/POCD | passed | 0.000 | 0.000 | 0.000 | passed | 2 | 2 | 2 | 1 | 3 | 85.7 |

## Estadísticas descriptivas

| Métrica | n | Media | Mediana | Mín. | Máx. |
|---|---:|---:|---:|---:|---:|
| \|R_A\| (requisitos del modelo) | 1 | 14.0 | 14.0 | 14.0 | 14.0 |
| \|C\| (componentes generados) | 1 | 13.0 | 13.0 | 13.0 | 13.0 |
| \|K\| (conectores generados) | 1 | 15.0 | 15.0 | 15.0 | 15.0 |
| Cobertura(R_A) % | 1 | 100.0 | 100.0 | 100.0 | 100.0 |
| Nodos GT | 1 | 33.0 | 33.0 | 33.0 | 33.0 |
| Relaciones GT | 1 | 4.0 | 4.0 | 4.0 | 4.0 |
| \|C\| / Nodos GT | 1 | 0.39 | 0.39 | 0.39 | 0.39 |
| \|K\| / Relaciones GT | 1 | 3.75 | 3.75 | 3.75 | 3.75 |

## Desglose del Ground Truth (`AD/ad.puml`)

| Proyecto | `rectangle` | `component` | `database` | `package` | `node` | `interface` | **Nodos** | `-->` | `..>` | `--` | `..` | **Relaciones** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| POCD | 27 | 0 | 0 | 6 | 0 | 0 | **33** | 4 | 0 | 0 | 0 | **4** |
| **Promedio** | 27.0 | 0.0 | 0.0 | 6.0 | 0.0 | 0.0 | 33.0 | 4.0 | 0.0 | 0.0 | 0.0 | 4.0 |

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
