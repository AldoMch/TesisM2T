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
| Python/modelevolution | passed | passed | passed | passed | not_run | not_run | passed | passed | passed |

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

#### Python/modelevolution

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
      "comp-algorithm-support": "compalgorithmsupport",
      "comp-api-gateway": "compapigateway",
      "comp-auth-user-service": "compauthuserservice",
      "comp-encrypted-storage": "compencryptedstorage",
      "comp-evolution-service": "compevolutionservice",
      "comp-model-service": "compmodelservice",
      "comp-mysql-db": "compmysqldb",
      "comp-neo4j-db": "compneo4jdb",
      "comp-web-frontend": "compwebfrontend"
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
      "l1_reference_node_count": 10,
      "l1_predicted_node_count": 9,
      "l1_reference_edge_count": 10,
      "l1_predicted_edge_count": 10,
      "l1_node_coverage": 0.7,
      "l1_gen_precision": 0.666667,
      "l1_edge_precision": 0.1,
      "l1_edge_recall": 0.111111,
      "l1_edge_f1": 0.105263,
      "l1_boundary_accuracy": 1.0,
      "l1_matched_group_count": 6,
      "l1_structural_similarity": 47.727273,
      "l1_structural_discrepancy": 23,
      "l1_structural_denominator": 44,
      "l1_unmatched_reference_node_count": 3,
      "l1_unmatched_predicted_node_count": 3,
      "l1_matched_node_count": 6,
      "l1_layer_disagreement_count": 0,
      "l1_unmatched_reference_edge_count": 8,
      "l1_unmatched_predicted_edge_count": 9,
      "l1_comparable_reference_edge_count": 9,
      "l1_comparable_predicted_edge_count": 10,
      "l1_covered_reference_edge_count": 1,
      "l1_supported_predicted_edge_count": 1,
      "l1_excluded_internal_reference_edge_count": 1,
      "l1_excluded_internal_predicted_edge_count": 0,
      "l1_reference_grouping_node_count": 4,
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
      "l1_reference_graph_node_count": 14,
      "l1_reference_unanchored_edge_count": 7,
      "l1_reference_included_container_edge_count": 0,
      "l1_predicted_graph_node_count": 9,
      "l1_predicted_unanchored_edge_count": 7,
      "l1_predicted_included_container_edge_count": 0,
      "l1_god_ratio": 0.0
    },
    "edge_audit": {
      "precision": 0.1,
      "recall": 0.1111111111111111,
      "f1": 0.10526315789473685,
      "reference_edges": [
        [
          "Backend Layer::Flask: Backend Framework",
          "Backend Layer::Netron: Model Conversion & Parsing"
        ],
        [
          "Backend Layer::Flask: Backend Framework",
          "Backend Layer::SQLAlchemy: ORM Framework"
        ],
        [
          "Backend Layer::Flask: Backend Framework",
          "Storage / Database Layer::Neo4j: Graph Database"
        ],
        [
          "Backend Layer::SQLAlchemy: ORM Framework",
          "Storage / Database Layer::MySQL: Relational Database"
        ],
        [
          "Data Presentation Layer::Netron: Graph Representation Language",
          "Backend Layer::Flask: Backend Framework"
        ],
        [
          "Data Presentation Layer::RESTful API Design",
          "Backend Layer::Flask: Backend Framework"
        ],
        [
          "Frontend Layer::Netron: Node Drawing Features",
          "Data Presentation Layer::Netron: Graph Representation Language"
        ],
        [
          "Frontend Layer::React Framework",
          "Data Presentation Layer::RESTful API Design"
        ],
        [
          "Frontend Layer::React Framework",
          "Frontend Layer::React-Router: Page Navigation"
        ]
      ],
      "predicted_edges": [
        [
          "Global::API Gateway & Security Enforcer",
          "Global::Evolution & Topology Graph Service"
        ],
        [
          "Global::API Gateway & Security Enforcer",
          "Global::Model Management Service"
        ],
        [
          "Global::API Gateway & Security Enforcer",
          "Global::User & Identity Management Service"
        ],
        [
          "Global::Evolution & Topology Graph Service",
          "Global::Model Management Service"
        ],
        [
          "Global::Evolution & Topology Graph Service",
          "Global::Neo4j Graph Database"
        ],
        [
          "Global::Model Management Service",
          "Global::Algorithm Support & Model Processing Module"
        ],
        [
          "Global::Model Management Service",
          "Global::Encrypted Model Artifact Storage"
        ],
        [
          "Global::Model Management Service",
          "Global::MySQL Database"
        ],
        [
          "Global::User & Identity Management Service",
          "Global::MySQL Database"
        ],
        [
          "Global::Web Front-End Module",
          "Global::API Gateway & Security Enforcer"
        ]
      ],
      "covered_reference_edges": [
        [
          "Frontend Layer::React Framework",
          "Data Presentation Layer::RESTful API Design"
        ]
      ],
      "supported_predicted_edges": [
        [
          "Global::Web Front-End Module",
          "Global::API Gateway & Security Enforcer"
        ]
      ],
      "unmatched_reference_edges": [
        [
          "Backend Layer::Flask: Backend Framework",
          "Backend Layer::Netron: Model Conversion & Parsing"
        ],
        [
          "Backend Layer::Flask: Backend Framework",
          "Backend Layer::SQLAlchemy: ORM Framework"
        ],
        [
          "Backend Layer::Flask: Backend Framework",
          "Storage / Database Layer::Neo4j: Graph Database"
        ],
        [
          "Backend Layer::SQLAlchemy: ORM Framework",
          "Storage / Database Layer::MySQL: Relational Database"
        ],
        [
          "Data Presentation Layer::Netron: Graph Representation Language",
          "Backend Layer::Flask: Backend Framework"
        ],
        [
          "Data Presentation Layer::RESTful API Design",
          "Backend Layer::Flask: Backend Framework"
        ],
        [
          "Frontend Layer::Netron: Node Drawing Features",
          "Data Presentation Layer::Netron: Graph Representation Language"
        ],
        [
          "Frontend Layer::React Framework",
          "Frontend Layer::React-Router: Page Navigation"
        ]
      ],
      "unmatched_predicted_edges": [
        [
          "Global::API Gateway & Security Enforcer",
          "Global::Evolution & Topology Graph Service"
        ],
        [
          "Global::API Gateway & Security Enforcer",
          "Global::Model Management Service"
        ],
        [
          "Global::API Gateway & Security Enforcer",
          "Global::User & Identity Management Service"
        ],
        [
          "Global::Evolution & Topology Graph Service",
          "Global::Model Management Service"
        ],
        [
          "Global::Evolution & Topology Graph Service",
          "Global::Neo4j Graph Database"
        ],
        [
          "Global::Model Management Service",
          "Global::Algorithm Support & Model Processing Module"
        ],
        [
          "Global::Model Management Service",
          "Global::Encrypted Model Artifact Storage"
        ],
        [
          "Global::Model Management Service",
          "Global::MySQL Database"
        ],
        [
          "Global::User & Identity Management Service",
          "Global::MySQL Database"
        ]
      ],
      "internal_reference_edges": [
        [
          "Frontend Layer::React Framework",
          "Frontend Layer::Netron: Node Drawing Features"
        ]
      ],
      "internal_predicted_edges": [],
      "reference_witnesses": [
        {
          "edge_index": 7,
          "counterpart_index": 9,
          "source_group": 3,
          "target_group": 2
        }
      ],
      "predicted_witnesses": [
        {
          "edge_index": 9,
          "counterpart_index": 7,
          "source_group": 3,
          "target_group": 2
        }
      ],
      "reference_endpoint_anchors": {
        "Backend Layer::Flask: Backend Framework": [],
        "Backend Layer::Netron: Model Conversion & Parsing": [
          0
        ],
        "Backend Layer::SQLAlchemy: ORM Framework": [],
        "Data Presentation Layer::Netron: Graph Representation Language": [
          1
        ],
        "Data Presentation Layer::RESTful API Design": [
          2
        ],
        "Frontend Layer::Netron: Node Drawing Features": [
          3
        ],
        "Frontend Layer::React Framework": [
          3
        ],
        "Frontend Layer::React-Router: Page Navigation": [],
        "Global::Backend Layer": [
          0
        ],
        "Global::Data Presentation Layer": [
          1,
          2
        ],
        "Global::Frontend Layer": [
          3
        ],
        "Global::Storage / Database Layer": [
          4,
          5
        ],
        "Storage / Database Layer::MySQL: Relational Database": [
          4
        ],
        "Storage / Database Layer::Neo4j: Graph Database": [
          5
        ]
      },
      "predicted_endpoint_anchors": {
        "Global::API Gateway & Security Enforcer": [
          2
        ],
        "Global::Algorithm Support & Model Processing Module": [
          0
        ],
        "Global::Encrypted Model Artifact Storage": [],
        "Global::Evolution & Topology Graph Service": [
          1
        ],
        "Global::Model Management Service": [],
        "Global::MySQL Database": [
          4
        ],
        "Global::Neo4j Graph Database": [
          5
        ],
        "Global::User & Identity Management Service": [],
        "Global::Web Front-End Module": [
          3
        ]
      },
      "reference_unanchored_edges": [
        [
          "Backend Layer::Flask: Backend Framework",
          "Backend Layer::Netron: Model Conversion & Parsing"
        ],
        [
          "Backend Layer::Flask: Backend Framework",
          "Backend Layer::SQLAlchemy: ORM Framework"
        ],
        [
          "Backend Layer::Flask: Backend Framework",
          "Storage / Database Layer::Neo4j: Graph Database"
        ],
        [
          "Backend Layer::SQLAlchemy: ORM Framework",
          "Storage / Database Layer::MySQL: Relational Database"
        ],
        [
          "Data Presentation Layer::Netron: Graph Representation Language",
          "Backend Layer::Flask: Backend Framework"
        ],
        [
          "Data Presentation Layer::RESTful API Design",
          "Backend Layer::Flask: Backend Framework"
        ],
        [
          "Frontend Layer::React Framework",
          "Frontend Layer::React-Router: Page Navigation"
        ]
      ],
      "predicted_unanchored_edges": [
        [
          "Global::API Gateway & Security Enforcer",
          "Global::Model Management Service"
        ],
        [
          "Global::API Gateway & Security Enforcer",
          "Global::User & Identity Management Service"
        ],
        [
          "Global::Evolution & Topology Graph Service",
          "Global::Model Management Service"
        ],
        [
          "Global::Model Management Service",
          "Global::Algorithm Support & Model Processing Module"
        ],
        [
          "Global::Model Management Service",
          "Global::Encrypted Model Artifact Storage"
        ],
        [
          "Global::Model Management Service",
          "Global::MySQL Database"
        ],
        [
          "Global::User & Identity Management Service",
          "Global::MySQL Database"
        ]
      ]
    },
    "alignment_source": "judge",
    "alignment_file": "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/fase5/resultados/codex/proyectos/Python/modelevolution/evidencias_benchmark/l1-a51985f9b02fce096f1c6410887b2ed16f5d153a6651ba0d3089fccaff013577.json",
    "alignment_provenance": {
      "fingerprint": "4065a4ba398d8a55686048c8f0111851cb5459ba2b450b4cc73c6b52a61f724c",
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
    "alignment_data_sha256": "27118b441e3931fc159b70c295ac90cfa406188fe07676624785321348b6ed40"
  },
  "l2": {
    "status": "passed",
    "model": "gpt-6.2-sol",
    "source": "judge",
    "evidence_file": "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/fase5/resultados/codex/proyectos/Python/modelevolution/evidencias_benchmark/l2-b8c89cdc478a7ad4b7b7c1741505e276c1751168cb109576efc0e8f0588f7483.json",
    "metrics": {
      "l2_status": "completed",
      "l2_completeness_score": 2,
      "l2_completeness_reasoning": "Faltan la autenticación de dos factores (FR-002, NFR-010), la protección de modelos aprobados (NFR-014), la edición en línea de PyTorch (FR-013), la edición de relaciones de reúso de capas (FR-018) y los registros de conjuntos de datos y modelos entrenados (FR-019). Tampoco se representan la conmutación a una máquina de reserva, la consistencia de escrituras concurrentes ni los objetivos de rendimiento (NFR-001 a NFR-008). El diagrama sí muestra el acceso web, el módulo algorítmico, las dos bases de datos y responsabilidades generales de usuarios, modelos y evolución.",
      "l2_faithfulness_score": 2,
      "l2_faithfulness_reasoning": "El SRS no especifica un API Gateway, un almacén de artefactos separado, una API de blobs, gRPC, REST, RPC interno, Bolt ni controladores SQL concretos. La conexión exclusiva del almacén de artefactos con el servicio de modelos deja sin respaldo la ubicación de los modelos cifrados en la base de datos exigida por NFR-012 y C-011. El acceso web por HTTPS/TLS y el uso de MySQL y Neo4j sí tienen respaldo en C-001, C-007, C-008 y C-010.",
      "l2_architectural_rationality_score": 3,
      "l2_architectural_rationality_reasoning": "El gateway concentra la seguridad, pero el diagrama no muestra dónde se comprueban los permisos sobre modelos aprobados ni cómo se restringen las modificaciones y eliminaciones de relaciones (FR-015, FR-017, NFR-013 a NFR-016). La dependencia del servicio de evolución hacia el de modelos carece de un contrato o propósito visible. Tampoco se ve cómo se coordinan las actualizaciones que afectan a modelos y relaciones para satisfacer NFR-008. La separación lógica entre interfaz web, gestión de modelos, procesamiento algorítmico y persistencia de grafos es coherente con AD-003, AD-004 y FR-009.",
      "l2_traceability_score": 2,
      "l2_traceability_reasoning": "El diagrama carece de IDs de requisitos y enlaces de evidencia. Por nombre se pueden verificar el front-end frente a C-001, las bases de datos frente a DR-012 y el servicio de topología frente a FR-009 y FR-010. El gateway, la API de blobs y los protocolos internos carecen de evidencia específica, y las etiquetas de cifrado no permiten rastrear cómo se satisfacen NFR-011 y NFR-012.",
      "l2_readability_score": 4,
      "l2_readability_reasoning": "La vista plana dificulta identificar la frontera del back-end y distinguir sus responsabilidades lógicas de posibles servicios desplegables. La etiqueta «Internal gRPC/REST» deja ambiguo el protocolo de tres conexiones y «SQL Driver (Encrypted)» no indica qué se cifra. Los nueve componentes, sus nombres y las flechas dirigidas permiten seguir el recorrido desde el front-end hasta los servicios y las bases de datos.",
      "l2_asr_coverage": 0.225,
      "l2_unsupported_inference_rate": 0.579,
      "l2_raw_json": "{\"scores\": {\"completeness\": {\"score\": 2, \"reasoning\": \"Faltan la autenticación de dos factores (FR-002, NFR-010), la protección de modelos aprobados (NFR-014), la edición en línea de PyTorch (FR-013), la edición de relaciones de reúso de capas (FR-018) y los registros de conjuntos de datos y modelos entrenados (FR-019). Tampoco se representan la conmutación a una máquina de reserva, la consistencia de escrituras concurrentes ni los objetivos de rendimiento (NFR-001 a NFR-008). El diagrama sí muestra el acceso web, el módulo algorítmico, las dos bases de datos y responsabilidades generales de usuarios, modelos y evolución.\"}, \"faithfulness\": {\"score\": 2, \"reasoning\": \"El SRS no especifica un API Gateway, un almacén de artefactos separado, una API de blobs, gRPC, REST, RPC interno, Bolt ni controladores SQL concretos. La conexión exclusiva del almacén de artefactos con el servicio de modelos deja sin respaldo la ubicación de los modelos cifrados en la base de datos exigida por NFR-012 y C-011. El acceso web por HTTPS/TLS y el uso de MySQL y Neo4j sí tienen respaldo en C-001, C-007, C-008 y C-010.\"}, \"architectural_rationality\": {\"score\": 3, \"reasoning\": \"El gateway concentra la seguridad, pero el diagrama no muestra dónde se comprueban los permisos sobre modelos aprobados ni cómo se restringen las modificaciones y eliminaciones de relaciones (FR-015, FR-017, NFR-013 a NFR-016). La dependencia del servicio de evolución hacia el de modelos carece de un contrato o propósito visible. Tampoco se ve cómo se coordinan las actualizaciones que afectan a modelos y relaciones para satisfacer NFR-008. La separación lógica entre interfaz web, gestión de modelos, procesamiento algorítmico y persistencia de grafos es coherente con AD-003, AD-004 y FR-009.\"}, \"traceability\": {\"score\": 2, \"reasoning\": \"El diagrama carece de IDs de requisitos y enlaces de evidencia. Por nombre se pueden verificar el front-end frente a C-001, las bases de datos frente a DR-012 y el servicio de topología frente a FR-009 y FR-010. El gateway, la API de blobs y los protocolos internos carecen de evidencia específica, y las etiquetas de cifrado no permiten rastrear cómo se satisfacen NFR-011 y NFR-012.\"}, \"readability\": {\"score\": 4, \"reasoning\": \"La vista plana dificulta identificar la frontera del back-end y distinguir sus responsabilidades lógicas de posibles servicios desplegables. La etiqueta «Internal gRPC/REST» deja ambiguo el protocolo de tres conexiones y «SQL Driver (Encrypted)» no indica qué se cifra. Los nueve componentes, sus nombres y las flechas dirigidas permiten seguir el recorrido desde el front-end hasta los servicios y las bases de datos.\"}}, \"metrics\": {\"asr_coverage\": 0.225, \"unsupported_inference_rate\": 0.579}}",
      "l2_raw_response": "{\n  \"scores\": {\n    \"completeness\": {\n      \"score\": 2,\n      \"reasoning\": \"Faltan la autenticación de dos factores (FR-002, NFR-010), la protección de modelos aprobados (NFR-014), la edición en línea de PyTorch (FR-013), la edición de relaciones de reúso de capas (FR-018) y los registros de conjuntos de datos y modelos entrenados (FR-019). Tampoco se representan la conmutación a una máquina de reserva, la consistencia de escrituras concurrentes ni los objetivos de rendimiento (NFR-001 a NFR-008). El diagrama sí muestra el acceso web, el módulo algorítmico, las dos bases de datos y responsabilidades generales de usuarios, modelos y evolución.\"\n    },\n    \"faithfulness\": {\n      \"score\": 2,\n      \"reasoning\": \"El SRS no especifica un API Gateway, un almacén de artefactos separado, una API de blobs, gRPC, REST, RPC interno, Bolt ni controladores SQL concretos. La conexión exclusiva del almacén de artefactos con el servicio de modelos deja sin respaldo la ubicación de los modelos cifrados en la base de datos exigida por NFR-012 y C-011. El acceso web por HTTPS/TLS y el uso de MySQL y Neo4j sí tienen respaldo en C-001, C-007, C-008 y C-010.\"\n    },\n    \"architectural_rationality\": {\n      \"score\": 3,\n      \"reasoning\": \"El gateway concentra la seguridad, pero el diagrama no muestra dónde se comprueban los permisos sobre modelos aprobados ni cómo se restringen las modificaciones y eliminaciones de relaciones (FR-015, FR-017, NFR-013 a NFR-016). La dependencia del servicio de evolución hacia el de modelos carece de un contrato o propósito visible. Tampoco se ve cómo se coordinan las actualizaciones que afectan a modelos y relaciones para satisfacer NFR-008. La separación lógica entre interfaz web, gestión de modelos, procesamiento algorítmico y persistencia de grafos es coherente con AD-003, AD-004 y FR-009.\"\n    },\n    \"traceability\": {\n      \"score\": 2,\n      \"reasoning\": \"El diagrama carece de IDs de requisitos y enlaces de evidencia. Por nombre se pueden verificar el front-end frente a C-001, las bases de datos frente a DR-012 y el servicio de topología frente a FR-009 y FR-010. El gateway, la API de blobs y los protocolos internos carecen de evidencia específica, y las etiquetas de cifrado no permiten rastrear cómo se satisfacen NFR-011 y NFR-012.\"\n    },\n    \"readability\": {\n      \"score\": 4,\n      \"reasoning\": \"La vista plana dificulta identificar la frontera del back-end y distinguir sus responsabilidades lógicas de posibles servicios desplegables. La etiqueta «Internal gRPC/REST» deja ambiguo el protocolo de tres conexiones y «SQL Driver (Encrypted)» no indica qué se cifra. Los nueve componentes, sus nombres y las flechas dirigidas permiten seguir el recorrido desde el front-end hasta los servicios y las bases de datos.\"\n    }\n  },\n  \"metrics\": {\n    \"asr_coverage\": 0.225,\n    \"unsupported_inference_rate\": 0.579\n  }\n}",
      "l2_normalized_json": "{\"scores\": {\"completeness\": {\"score\": 2, \"reasoning\": \"Faltan la autenticación de dos factores (FR-002, NFR-010), la protección de modelos aprobados (NFR-014), la edición en línea de PyTorch (FR-013), la edición de relaciones de reúso de capas (FR-018) y los registros de conjuntos de datos y modelos entrenados (FR-019). Tampoco se representan la conmutación a una máquina de reserva, la consistencia de escrituras concurrentes ni los objetivos de rendimiento (NFR-001 a NFR-008). El diagrama sí muestra el acceso web, el módulo algorítmico, las dos bases de datos y responsabilidades generales de usuarios, modelos y evolución.\"}, \"faithfulness\": {\"score\": 2, \"reasoning\": \"El SRS no especifica un API Gateway, un almacén de artefactos separado, una API de blobs, gRPC, REST, RPC interno, Bolt ni controladores SQL concretos. La conexión exclusiva del almacén de artefactos con el servicio de modelos deja sin respaldo la ubicación de los modelos cifrados en la base de datos exigida por NFR-012 y C-011. El acceso web por HTTPS/TLS y el uso de MySQL y Neo4j sí tienen respaldo en C-001, C-007, C-008 y C-010.\"}, \"architectural_rationality\": {\"score\": 3, \"reasoning\": \"El gateway concentra la seguridad, pero el diagrama no muestra dónde se comprueban los permisos sobre modelos aprobados ni cómo se restringen las modificaciones y eliminaciones de relaciones (FR-015, FR-017, NFR-013 a NFR-016). La dependencia del servicio de evolución hacia el de modelos carece de un contrato o propósito visible. Tampoco se ve cómo se coordinan las actualizaciones que afectan a modelos y relaciones para satisfacer NFR-008. La separación lógica entre interfaz web, gestión de modelos, procesamiento algorítmico y persistencia de grafos es coherente con AD-003, AD-004 y FR-009.\"}, \"traceability\": {\"score\": 2, \"reasoning\": \"El diagrama carece de IDs de requisitos y enlaces de evidencia. Por nombre se pueden verificar el front-end frente a C-001, las bases de datos frente a DR-012 y el servicio de topología frente a FR-009 y FR-010. El gateway, la API de blobs y los protocolos internos carecen de evidencia específica, y las etiquetas de cifrado no permiten rastrear cómo se satisfacen NFR-011 y NFR-012.\"}, \"readability\": {\"score\": 4, \"reasoning\": \"La vista plana dificulta identificar la frontera del back-end y distinguir sus responsabilidades lógicas de posibles servicios desplegables. La etiqueta «Internal gRPC/REST» deja ambiguo el protocolo de tres conexiones y «SQL Driver (Encrypted)» no indica qué se cifra. Los nueve componentes, sus nombres y las flechas dirigidas permiten seguir el recorrido desde el front-end hasta los servicios y las bases de datos.\"}}, \"metrics\": {\"asr_coverage\": 0.225, \"unsupported_inference_rate\": 0.579}}",
      "l2_format_repaired": false,
      "l2_error": null,
      "l2_requirement_coverage": 0.9,
      "l2_requirement_coverage_percent": 90.0,
      "l2_requirement_coverage_status": "completed",
      "l2_requirement_coverage_error": null,
      "l2_requirement_coverage_version": "reqcov-main-responsibility-v1",
      "l2_requirement_count": 10,
      "l2_covered_requirement_count": 9,
      "l2_requirement_assessments_json": "[{\"req_id\": \"modelevolution-R001\", \"main_responsibility\": \"Browser-accessed web platform with collaborating front-end, back-end, and algorithm modules backed by Neo4j and MySQL\", \"covered\": 1, \"evidence\": [\"component \\\"Web Front-End Module\\\" as compwebfrontend\", \"compwebfrontend --> compapigateway : HTTPS/TLS\", \"compapigateway --> compmodelservice : Internal gRPC/REST\", \"compmodelservice --> compalgorithmsupport : Internal RPC\", \"component \\\"Neo4j Graph Database\\\" as compneo4jdb\", \"component \\\"MySQL Database\\\" as compmysqldb\", \"compevolutionservice --> compneo4jdb : Bolt Protocol (Encrypted)\", \"compauthuserservice --> compmysqldb : SQL Driver (Encrypted)\", \"compmodelservice --> compmysqldb : SQL Driver (Encrypted)\"], \"reason\": \"The web front end reaches back-end services through the gateway. The model service calls the algorithm module, and the domain services connect to the designated databases.\"}, {\"req_id\": \"modelevolution-R002\", \"main_responsibility\": \"Manage the account lifecycle and role state of learners, contributors, and administrators\", \"covered\": 1, \"evidence\": [\"component \\\"User & Identity Management Service\\\" as compauthuserservice\", \"compauthuserservice --> compmysqldb : SQL Driver (Encrypted)\"], \"reason\": \"The dedicated user and identity service represents account and identity management and has a persistence connection for user state.\"}, {\"req_id\": \"modelevolution-R003\", \"main_responsibility\": \"Protect login with two-factor authentication and OAuth 2.0 or an equivalent protocol\", \"covered\": 0, \"evidence\": [\"component \\\"User & Identity Management Service\\\" as compauthuserservice\", \"compwebfrontend --> compapigateway : HTTPS/TLS\"], \"reason\": \"The view shows an identity service and transport encryption. Two-factor verification and a qualifying login protocol are unspecified.\"}, {\"req_id\": \"modelevolution-R004\", \"main_responsibility\": \"Enforce authenticated, role-based access to model and evolution-data modifications\", \"covered\": 1, \"evidence\": [\"component \\\"API Gateway & Security Enforcer\\\" as compapigateway\", \"component \\\"User & Identity Management Service\\\" as compauthuserservice\", \"compapigateway --> compauthuserservice : Internal gRPC/REST\", \"compapigateway --> compevolutionservice : Internal gRPC/REST\", \"compapigateway --> compmodelservice : Internal gRPC/REST\"], \"reason\": \"The gateway is assigned security enforcement, connects to identity management, and mediates access to both domain services. This arrangement supports identity-based authorization for modifications.\"}, {\"req_id\": \"modelevolution-R005\", \"main_responsibility\": \"Find and view models, their attributes and metrics, and topology views of evolution relationships and structural changes\", \"covered\": 1, \"evidence\": [\"component \\\"Web Front-End Module\\\" as compwebfrontend\", \"component \\\"Model Management Service\\\" as compmodelservice\", \"component \\\"Evolution & Topology Graph Service\\\" as compevolutionservice\", \"compapigateway --> compmodelservice : Internal gRPC/REST\", \"compapigateway --> compevolutionservice : Internal gRPC/REST\"], \"reason\": \"The web architecture exposes model management and evolution topology services through the gateway, supporting model browsing and graph-based exploration.\"}, {\"req_id\": \"modelevolution-R006\", \"main_responsibility\": \"Enable contributors to upload model artifacts and edit model source code and profiles\", \"covered\": 1, \"evidence\": [\"component \\\"Model Management Service\\\" as compmodelservice\", \"component \\\"Algorithm Support & Model Processing Module\\\" as compalgorithmsupport\", \"compapigateway --> compmodelservice : Internal gRPC/REST\", \"compmodelservice --> compalgorithmsupport : Internal RPC\", \"compmodelservice --> compencryptedstorage : Secure Blob Storage API\", \"compmodelservice --> compmysqldb : SQL Driver (Encrypted)\"], \"reason\": \"The web-facing model service combines model processing with persistence paths for artifacts and model records, representing the grouped contribution and modification responsibility.\"}, {\"req_id\": \"modelevolution-R007\", \"main_responsibility\": \"Manage model evolution and internal layer-reuse relationships and record associated data for visualization\", \"covered\": 1, \"evidence\": [\"component \\\"Evolution & Topology Graph Service\\\" as compevolutionservice\", \"compevolutionservice --> compmodelservice : Internal RPC\", \"compevolutionservice --> compneo4jdb : Bolt Protocol (Encrypted)\"], \"reason\": \"The dedicated evolution service connects model information to graph persistence and represents the management of evolution relationships for topology views.\"}, {\"req_id\": \"modelevolution-R008\", \"main_responsibility\": \"Enable administrators to manage user accounts and review and adjust permissions\", \"covered\": 1, \"evidence\": [\"component \\\"User & Identity Management Service\\\" as compauthuserservice\", \"compapigateway --> compauthuserservice : Internal gRPC/REST\", \"compauthuserservice --> compmysqldb : SQL Driver (Encrypted)\"], \"reason\": \"The user and identity service provides an identifiable back-end responsibility for account and identity administration, with gateway access and persistent user data.\"}, {\"req_id\": \"modelevolution-R009\", \"main_responsibility\": \"Persist retrievable model artifacts, attributes, and performance metrics\", \"covered\": 1, \"evidence\": [\"component \\\"Model Management Service\\\" as compmodelservice\", \"component \\\"Encrypted Model Artifact Storage\\\" as compencryptedstorage\", \"compmodelservice --> compencryptedstorage : Secure Blob Storage API\", \"compmodelservice --> compmysqldb : SQL Driver (Encrypted)\"], \"reason\": \"The model service has dedicated artifact storage and a separate relational persistence path for structured model data.\"}, {\"req_id\": \"modelevolution-R013\", \"main_responsibility\": \"Protect sensitive data in transit and at rest, including encryption of stored models\", \"covered\": 1, \"evidence\": [\"compwebfrontend --> compapigateway : HTTPS/TLS\", \"compauthuserservice --> compmysqldb : SQL Driver (Encrypted)\", \"compevolutionservice --> compneo4jdb : Bolt Protocol (Encrypted)\", \"compmodelservice --> compmysqldb : SQL Driver (Encrypted)\", \"component \\\"Encrypted Model Artifact Storage\\\" as compencryptedstorage\"], \"reason\": \"TLS and encrypted database connections represent protection in transit, and dedicated encrypted artifact storage represents model protection at rest. At-rest protection for other sensitive data is unspecified.\"}]",
      "l2_requirement_coverage_raw_response": "{\n  \"requirement_assessments\": [\n    {\n      \"req_id\": \"modelevolution-R001\",\n      \"main_responsibility\": \"Browser-accessed web platform with collaborating front-end, back-end, and algorithm modules backed by Neo4j and MySQL\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"Web Front-End Module\\\" as compwebfrontend\",\n        \"compwebfrontend --> compapigateway : HTTPS/TLS\",\n        \"compapigateway --> compmodelservice : Internal gRPC/REST\",\n        \"compmodelservice --> compalgorithmsupport : Internal RPC\",\n        \"component \\\"Neo4j Graph Database\\\" as compneo4jdb\",\n        \"component \\\"MySQL Database\\\" as compmysqldb\",\n        \"compevolutionservice --> compneo4jdb : Bolt Protocol (Encrypted)\",\n        \"compauthuserservice --> compmysqldb : SQL Driver (Encrypted)\",\n        \"compmodelservice --> compmysqldb : SQL Driver (Encrypted)\"\n      ],\n      \"reason\": \"The web front end reaches back-end services through the gateway. The model service calls the algorithm module, and the domain services connect to the designated databases.\"\n    },\n    {\n      \"req_id\": \"modelevolution-R002\",\n      \"main_responsibility\": \"Manage the account lifecycle and role state of learners, contributors, and administrators\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"User & Identity Management Service\\\" as compauthuserservice\",\n        \"compauthuserservice --> compmysqldb : SQL Driver (Encrypted)\"\n      ],\n      \"reason\": \"The dedicated user and identity service represents account and identity management and has a persistence connection for user state.\"\n    },\n    {\n      \"req_id\": \"modelevolution-R003\",\n      \"main_responsibility\": \"Protect login with two-factor authentication and OAuth 2.0 or an equivalent protocol\",\n      \"covered\": 0,\n      \"evidence\": [\n        \"component \\\"User & Identity Management Service\\\" as compauthuserservice\",\n        \"compwebfrontend --> compapigateway : HTTPS/TLS\"\n      ],\n      \"reason\": \"The view shows an identity service and transport encryption. Two-factor verification and a qualifying login protocol are unspecified.\"\n    },\n    {\n      \"req_id\": \"modelevolution-R004\",\n      \"main_responsibility\": \"Enforce authenticated, role-based access to model and evolution-data modifications\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"API Gateway & Security Enforcer\\\" as compapigateway\",\n        \"component \\\"User & Identity Management Service\\\" as compauthuserservice\",\n        \"compapigateway --> compauthuserservice : Internal gRPC/REST\",\n        \"compapigateway --> compevolutionservice : Internal gRPC/REST\",\n        \"compapigateway --> compmodelservice : Internal gRPC/REST\"\n      ],\n      \"reason\": \"The gateway is assigned security enforcement, connects to identity management, and mediates access to both domain services. This arrangement supports identity-based authorization for modifications.\"\n    },\n    {\n      \"req_id\": \"modelevolution-R005\",\n      \"main_responsibility\": \"Find and view models, their attributes and metrics, and topology views of evolution relationships and structural changes\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"Web Front-End Module\\\" as compwebfrontend\",\n        \"component \\\"Model Management Service\\\" as compmodelservice\",\n        \"component \\\"Evolution & Topology Graph Service\\\" as compevolutionservice\",\n        \"compapigateway --> compmodelservice : Internal gRPC/REST\",\n        \"compapigateway --> compevolutionservice : Internal gRPC/REST\"\n      ],\n      \"reason\": \"The web architecture exposes model management and evolution topology services through the gateway, supporting model browsing and graph-based exploration.\"\n    },\n    {\n      \"req_id\": \"modelevolution-R006\",\n      \"main_responsibility\": \"Enable contributors to upload model artifacts and edit model source code and profiles\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"Model Management Service\\\" as compmodelservice\",\n        \"component \\\"Algorithm Support & Model Processing Module\\\" as compalgorithmsupport\",\n        \"compapigateway --> compmodelservice : Internal gRPC/REST\",\n        \"compmodelservice --> compalgorithmsupport : Internal RPC\",\n        \"compmodelservice --> compencryptedstorage : Secure Blob Storage API\",\n        \"compmodelservice --> compmysqldb : SQL Driver (Encrypted)\"\n      ],\n      \"reason\": \"The web-facing model service combines model processing with persistence paths for artifacts and model records, representing the grouped contribution and modification responsibility.\"\n    },\n    {\n      \"req_id\": \"modelevolution-R007\",\n      \"main_responsibility\": \"Manage model evolution and internal layer-reuse relationships and record associated data for visualization\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"Evolution & Topology Graph Service\\\" as compevolutionservice\",\n        \"compevolutionservice --> compmodelservice : Internal RPC\",\n        \"compevolutionservice --> compneo4jdb : Bolt Protocol (Encrypted)\"\n      ],\n      \"reason\": \"The dedicated evolution service connects model information to graph persistence and represents the management of evolution relationships for topology views.\"\n    },\n    {\n      \"req_id\": \"modelevolution-R008\",\n      \"main_responsibility\": \"Enable administrators to manage user accounts and review and adjust permissions\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"User & Identity Management Service\\\" as compauthuserservice\",\n        \"compapigateway --> compauthuserservice : Internal gRPC/REST\",\n        \"compauthuserservice --> compmysqldb : SQL Driver (Encrypted)\"\n      ],\n      \"reason\": \"The user and identity service provides an identifiable back-end responsibility for account and identity administration, with gateway access and persistent user data.\"\n    },\n    {\n      \"req_id\": \"modelevolution-R009\",\n      \"main_responsibility\": \"Persist retrievable model artifacts, attributes, and performance metrics\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"Model Management Service\\\" as compmodelservice\",\n        \"component \\\"Encrypted Model Artifact Storage\\\" as compencryptedstorage\",\n        \"compmodelservice --> compencryptedstorage : Secure Blob Storage API\",\n        \"compmodelservice --> compmysqldb : SQL Driver (Encrypted)\"\n      ],\n      \"reason\": \"The model service has dedicated artifact storage and a separate relational persistence path for structured model data.\"\n    },\n    {\n      \"req_id\": \"modelevolution-R013\",\n      \"main_responsibility\": \"Protect sensitive data in transit and at rest, including encryption of stored models\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"compwebfrontend --> compapigateway : HTTPS/TLS\",\n        \"compauthuserservice --> compmysqldb : SQL Driver (Encrypted)\",\n        \"compevolutionservice --> compneo4jdb : Bolt Protocol (Encrypted)\",\n        \"compmodelservice --> compmysqldb : SQL Driver (Encrypted)\",\n        \"component \\\"Encrypted Model Artifact Storage\\\" as compencryptedstorage\"\n      ],\n      \"reason\": \"TLS and encrypted database connections represent protection in transit, and dedicated encrypted artifact storage represents model protection at rest. At-rest protection for other sensitive data is unspecified.\"\n    }\n  ]\n}",
      "l2_input_signature": "568a5c2e5cfa6ff34f1d8e57fb608572360108aa0e220b0931595a5dcdf4826e",
      "judge_metadata": {
        "transport": "codex-cli",
        "auth": "chatgpt",
        "model": "gpt-6.2-sol",
        "reasoning_effort": "medium"
      }
    }
  },
  "hashes": {
    "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/R2ABench/Dataset/E-R2A/Python/modelevolution/req_final.jsonl": "10c90b3d2177d2f3aaac40872233463ad85d5cf20190b92c857a4f979e4eba67",
    "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/R2ABench/Dataset/E-R2A/Python/modelevolution/AD/ad.puml": "5348f451a266b6169762623e836ca32fafd216e467cb45f95620b001a51890a6",
    "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/salidas_evaluacion/Python/modelevolution/3_modelo_validado.json": "c2f8e097559d8d755ef2c6f75a7961cad57bf8ae26a7c83def2ccfd228a159ac",
    "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/salidas_evaluacion/Python/modelevolution/4_codigo_final.puml": "18331e339f07d6f6a622d68f406ca6e405bdca1c06dbe2832286c20980771fbd",
    "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/R2ABench/Dataset/E-R2A/Python/modelevolution/checked_srs.md": "9eff35443349730fce23f6ab58561f05adccbb8ca7d47452f5ecd7cd20b5208d"
  }
}
```


## Tabla comparativa

| # | Lenguaje | Proyecto | Estado operativo | \|R\| entrada | \|R_A\| | \|C\| | \|K\| | Cobertura(R_A) | Revisión estructural | Render SVG | Nodos GT | Relaciones GT | \|C\|/Nodos GT | \|K\|/Rel. GT |
|---:|---|---|---|---:|---:|---:|---:|---:|:---:|:---:|---:|---:|---:|---:|
| 1 | Python | modelevolution | F3 aceptado | 10 | 10 | 9 | 10 | 100.0 % | Conforme | — | 14 | 10 | 0.64 | 1.00 |
| | | **Promedio** | | 10 | 10 | 9 | 10 | 100.0 % | | | 14 | 10 | 0.64 | 1.00 |

## Evaluación R2ABench

L1 jerárquico usa proporciones de 0 a 1. Las cinco dimensiones de L2 usan escala de 1 a 5. ReqCov se informa en porcentaje.

| Proyecto | L1 | Precisión | Recall | F1 | L2 | Completitud | Fidelidad al SRS | Racionalidad | Trazabilidad | Legibilidad | ReqCov % |
|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|
| Python/modelevolution | passed | 0.100 | 0.111 | 0.105 | passed | 2 | 2 | 3 | 2 | 4 | 90.0 |

## Estadísticas descriptivas

| Métrica | n | Media | Mediana | Mín. | Máx. |
|---|---:|---:|---:|---:|---:|
| \|R_A\| (requisitos del modelo) | 1 | 10.0 | 10.0 | 10.0 | 10.0 |
| \|C\| (componentes generados) | 1 | 9.0 | 9.0 | 9.0 | 9.0 |
| \|K\| (conectores generados) | 1 | 10.0 | 10.0 | 10.0 | 10.0 |
| Cobertura(R_A) % | 1 | 100.0 | 100.0 | 100.0 | 100.0 |
| Nodos GT | 1 | 14.0 | 14.0 | 14.0 | 14.0 |
| Relaciones GT | 1 | 10.0 | 10.0 | 10.0 | 10.0 |
| \|C\| / Nodos GT | 1 | 0.64 | 0.64 | 0.64 | 0.64 |
| \|K\| / Relaciones GT | 1 | 1.00 | 1.00 | 1.00 | 1.00 |

## Desglose del Ground Truth (`AD/ad.puml`)

| Proyecto | `rectangle` | `component` | `database` | `package` | `node` | `interface` | **Nodos** | `-->` | `..>` | `--` | `..` | **Relaciones** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| modelevolution | 8 | 0 | 2 | 4 | 0 | 0 | **14** | 10 | 0 | 0 | 0 | **10** |
| **Promedio** | 8.0 | 0.0 | 2.0 | 4.0 | 0.0 | 0.0 | 14.0 | 10.0 | 0.0 | 0.0 | 0.0 | 10.0 |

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
