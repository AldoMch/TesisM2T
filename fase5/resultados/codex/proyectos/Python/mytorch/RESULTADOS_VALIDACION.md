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
| Python/mytorch | passed | passed | passed | passed | not_run | not_run | passed | passed | passed |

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

#### Python/mytorch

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
      "comp-backend-service": "compbackendservice",
      "comp-dataset-manager": "compdatasetmanager",
      "comp-gpu-acceleration": "compgpuacceleration",
      "comp-inference-engine": "compinferenceengine",
      "comp-model-registry": "compmodelregistry",
      "comp-monitoring-fault-handler": "compmonitoringfaulthandler",
      "comp-persistence-manager": "comppersistencemanager",
      "comp-security-privacy": "compsecurityprivacy",
      "comp-training-engine": "comptrainingengine",
      "comp-visual-frontend": "compvisualfrontend"
    },
    "status": "passed"
  },
  "requirements": {
    "status": "passed",
    "missing_requirements": [],
    "unexpected_requirements": [],
    "modified_requirements": [],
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
      "l1_reference_node_count": 37,
      "l1_predicted_node_count": 10,
      "l1_reference_edge_count": 4,
      "l1_predicted_edge_count": 14,
      "l1_node_coverage": 0.594595,
      "l1_gen_precision": 1.0,
      "l1_edge_precision": 0.142857,
      "l1_edge_recall": 0.25,
      "l1_edge_f1": 0.181818,
      "l1_boundary_accuracy": 0.9,
      "l1_matched_group_count": 10,
      "l1_structural_similarity": 56.0,
      "l1_structural_discrepancy": 33,
      "l1_structural_denominator": 75,
      "l1_unmatched_reference_node_count": 17,
      "l1_unmatched_predicted_node_count": 0,
      "l1_matched_node_count": 10,
      "l1_layer_disagreement_count": 1,
      "l1_unmatched_reference_edge_count": 3,
      "l1_unmatched_predicted_edge_count": 12,
      "l1_comparable_reference_edge_count": 4,
      "l1_comparable_predicted_edge_count": 14,
      "l1_covered_reference_edge_count": 1,
      "l1_supported_predicted_edge_count": 2,
      "l1_excluded_internal_reference_edge_count": 0,
      "l1_excluded_internal_predicted_edge_count": 0,
      "l1_reference_grouping_node_count": 16,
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
      "l1_reference_graph_node_count": 53,
      "l1_reference_unanchored_edge_count": 0,
      "l1_reference_included_container_edge_count": 4,
      "l1_predicted_graph_node_count": 10,
      "l1_predicted_unanchored_edge_count": 0,
      "l1_predicted_included_container_edge_count": 0,
      "l1_god_ratio": 0.1
    },
    "edge_audit": {
      "precision": 0.14285714285714285,
      "recall": 0.25,
      "f1": 0.18181818181818182,
      "reference_edges": [
        [
          "Global::Application Layer",
          "Global::Service Layer"
        ],
        [
          "Global::MyTorch Framework Layer",
          "Global::Storage / Data Layer"
        ],
        [
          "Global::Presentation Layer",
          "Global::Application Layer"
        ],
        [
          "Global::Service Layer",
          "Global::MyTorch Framework Layer"
        ]
      ],
      "predicted_edges": [
        [
          "Global::Backend Service & NNE Extension Layer",
          "Global::Dataset & Preprocessing Pipeline"
        ],
        [
          "Global::Backend Service & NNE Extension Layer",
          "Global::Inference Execution Engine"
        ],
        [
          "Global::Backend Service & NNE Extension Layer",
          "Global::Model Registry & Initializer"
        ],
        [
          "Global::Backend Service & NNE Extension Layer",
          "Global::SQLite Persistence & Backup Manager"
        ],
        [
          "Global::Backend Service & NNE Extension Layer",
          "Global::Training & Evaluation Engine"
        ],
        [
          "Global::Inference Execution Engine",
          "Global::GPU Acceleration & Hardware Abstraction"
        ],
        [
          "Global::Inference Execution Engine",
          "Global::SQLite Persistence & Backup Manager"
        ],
        [
          "Global::Runtime Monitor & Fault Handler",
          "Global::GPU Acceleration & Hardware Abstraction"
        ],
        [
          "Global::Runtime Monitor & Fault Handler",
          "Global::Training & Evaluation Engine"
        ],
        [
          "Global::Runtime Monitor & Fault Handler",
          "Global::Visual Front-End Interface"
        ],
        [
          "Global::Security & Data Protection Guard",
          "Global::SQLite Persistence & Backup Manager"
        ],
        [
          "Global::Training & Evaluation Engine",
          "Global::GPU Acceleration & Hardware Abstraction"
        ],
        [
          "Global::Training & Evaluation Engine",
          "Global::SQLite Persistence & Backup Manager"
        ],
        [
          "Global::Visual Front-End Interface",
          "Global::Backend Service & NNE Extension Layer"
        ]
      ],
      "covered_reference_edges": [
        [
          "Global::Service Layer",
          "Global::MyTorch Framework Layer"
        ]
      ],
      "supported_predicted_edges": [
        [
          "Global::Backend Service & NNE Extension Layer",
          "Global::Dataset & Preprocessing Pipeline"
        ],
        [
          "Global::Runtime Monitor & Fault Handler",
          "Global::GPU Acceleration & Hardware Abstraction"
        ]
      ],
      "unmatched_reference_edges": [
        [
          "Global::Application Layer",
          "Global::Service Layer"
        ],
        [
          "Global::MyTorch Framework Layer",
          "Global::Storage / Data Layer"
        ],
        [
          "Global::Presentation Layer",
          "Global::Application Layer"
        ]
      ],
      "unmatched_predicted_edges": [
        [
          "Global::Backend Service & NNE Extension Layer",
          "Global::Inference Execution Engine"
        ],
        [
          "Global::Backend Service & NNE Extension Layer",
          "Global::Model Registry & Initializer"
        ],
        [
          "Global::Backend Service & NNE Extension Layer",
          "Global::SQLite Persistence & Backup Manager"
        ],
        [
          "Global::Backend Service & NNE Extension Layer",
          "Global::Training & Evaluation Engine"
        ],
        [
          "Global::Inference Execution Engine",
          "Global::GPU Acceleration & Hardware Abstraction"
        ],
        [
          "Global::Inference Execution Engine",
          "Global::SQLite Persistence & Backup Manager"
        ],
        [
          "Global::Runtime Monitor & Fault Handler",
          "Global::Training & Evaluation Engine"
        ],
        [
          "Global::Runtime Monitor & Fault Handler",
          "Global::Visual Front-End Interface"
        ],
        [
          "Global::Security & Data Protection Guard",
          "Global::SQLite Persistence & Backup Manager"
        ],
        [
          "Global::Training & Evaluation Engine",
          "Global::GPU Acceleration & Hardware Abstraction"
        ],
        [
          "Global::Training & Evaluation Engine",
          "Global::SQLite Persistence & Backup Manager"
        ],
        [
          "Global::Visual Front-End Interface",
          "Global::Backend Service & NNE Extension Layer"
        ]
      ],
      "internal_reference_edges": [],
      "internal_predicted_edges": [],
      "reference_witnesses": [
        {
          "edge_index": 3,
          "counterpart_index": 0,
          "source_group": 6,
          "target_group": 3
        }
      ],
      "predicted_witnesses": [
        {
          "edge_index": 0,
          "counterpart_index": 3,
          "source_group": 6,
          "target_group": 3
        },
        {
          "edge_index": 7,
          "counterpart_index": 3,
          "source_group": 7,
          "target_group": 4
        }
      ],
      "reference_endpoint_anchors": {
        "Application Layer::Model Initialization": [
          0
        ],
        "Application Layer::Model Management": [
          0
        ],
        "Application Layer::Model Training": [
          1
        ],
        "Application Layer::Task Inference": [
          2
        ],
        "Global::Application Layer": [
          0,
          1,
          2
        ],
        "Global::MyTorch Framework Layer": [
          3,
          4
        ],
        "Global::Presentation Layer": [
          5
        ],
        "Global::Service Layer": [
          0,
          6,
          7,
          8
        ],
        "Global::Storage / Data Layer": [
          9
        ],
        "MyTorch Framework Layer::High-Level Components": [
          3
        ],
        "MyTorch Framework Layer::High-Level Components::Data Related": [
          3
        ],
        "MyTorch Framework Layer::High-Level Components::Data Related::Data Loader": [
          3
        ],
        "MyTorch Framework Layer::High-Level Components::Data Related::Datasets": [
          3
        ],
        "MyTorch Framework Layer::High-Level Components::Neural Network": [],
        "MyTorch Framework Layer::High-Level Components::Neural Network::Activation Functions": [],
        "MyTorch Framework Layer::High-Level Components::Neural Network::Loss Functions": [],
        "MyTorch Framework Layer::High-Level Components::Neural Network::Neural Network Tools": [],
        "MyTorch Framework Layer::High-Level Components::Optimization": [],
        "MyTorch Framework Layer::High-Level Components::Optimization::LR Scheduler": [],
        "MyTorch Framework Layer::High-Level Components::Optimization::Optimizers": [],
        "MyTorch Framework Layer::Low-Level Operations": [
          4
        ],
        "MyTorch Framework Layer::Low-Level Operations::Gradient Computation": [],
        "MyTorch Framework Layer::Low-Level Operations::Mathematical Interfaces": [
          4
        ],
        "MyTorch Framework Layer::Low-Level Operations::Tensor Operations": [
          4
        ],
        "Presentation Layer::Configuration Interface": [
          5
        ],
        "Presentation Layer::Inference Interface": [
          5
        ],
        "Presentation Layer::Main Interface": [
          5
        ],
        "Presentation Layer::Training Interface": [
          5
        ],
        "Service Layer::Core Functional Modules": [],
        "Service Layer::Core Functional Modules::Inference": [],
        "Service Layer::Core Functional Modules::Inference::Inference Visualization": [],
        "Service Layer::Core Functional Modules::Inference::Model Selection": [],
        "Service Layer::Core Functional Modules::Inference::Task Settings": [],
        "Service Layer::Core Functional Modules::Initialization": [],
        "Service Layer::Core Functional Modules::Initialization::Backbone Selection": [],
        "Service Layer::Core Functional Modules::Initialization::Initialization Visualization": [],
        "Service Layer::Core Functional Modules::Initialization::Parameter Settings": [],
        "Service Layer::Core Functional Modules::Training": [],
        "Service Layer::Core Functional Modules::Training::Model Selection": [],
        "Service Layer::Core Functional Modules::Training::Training Hyperparams": [],
        "Service Layer::Core Functional Modules::Training::Training Visualization": [],
        "Service Layer::Infrastructure & Interfaces": [
          6
        ],
        "Service Layer::Infrastructure & Interfaces::Business System": [
          6
        ],
        "Service Layer::Infrastructure & Interfaces::Public Interface": [
          6
        ],
        "Service Layer::Infrastructure & Interfaces::Service Interface": [
          6
        ],
        "Service Layer::Neural Network Model Management": [
          0
        ],
        "Service Layer::Software Construction & Middleware": [],
        "Service Layer::System Management": [
          7,
          8
        ],
        "Service Layer::System Management::Logging System": [
          7
        ],
        "Service Layer::System Management::Permission Management": [
          8
        ],
        "Service Layer::System Management::Security Audit": [],
        "Storage / Data Layer::NN Model Data": [
          9
        ],
        "Storage / Data Layer::Train/Inference History": [
          9
        ]
      },
      "predicted_endpoint_anchors": {
        "Global::Backend Service & NNE Extension Layer": [
          6
        ],
        "Global::Dataset & Preprocessing Pipeline": [
          3
        ],
        "Global::GPU Acceleration & Hardware Abstraction": [
          4
        ],
        "Global::Inference Execution Engine": [
          2
        ],
        "Global::Model Registry & Initializer": [
          0
        ],
        "Global::Runtime Monitor & Fault Handler": [
          7
        ],
        "Global::SQLite Persistence & Backup Manager": [
          9
        ],
        "Global::Security & Data Protection Guard": [
          8
        ],
        "Global::Training & Evaluation Engine": [
          1
        ],
        "Global::Visual Front-End Interface": [
          5
        ]
      },
      "reference_unanchored_edges": [],
      "predicted_unanchored_edges": []
    },
    "alignment_source": "judge",
    "alignment_file": "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/fase5/resultados/codex/proyectos/Python/mytorch/evidencias_benchmark/l1-85b875f14dbb18ca6c93547d04e78db150ae37eb7b56a6d39d8e4a498e08020d.json",
    "alignment_provenance": {
      "fingerprint": "bec7b61146bd92c192082c3c4e76abbd678e3d6799c6b3150bf540791d38edd0",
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
    "alignment_data_sha256": "60c3cd0a21a84b9c9867df807181482d9a7de02794071dd9323415d1885315ca"
  },
  "l2": {
    "status": "passed",
    "model": "gpt-6.2-sol",
    "source": "judge",
    "evidence_file": "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/fase5/resultados/codex/proyectos/Python/mytorch/evidencias_benchmark/l2-5fbe3987fc7ae74699e50008f851ee08c16deac005d1a43b07542238fb6067eb.json",
    "metrics": {
      "l2_status": "completed",
      "l2_completeness_score": 3,
      "l2_completeness_reasoning": "El diagrama omite la inicialización de ambos cargadores y el manejo de direcciones inválidas (FR-007–FR-008), así como la recuperación automática y manual de SQLite (FR-021, C-009). Tampoco muestra los umbrales de respuesta (NFR-003–NFR-004), la precisión numérica y temporal (NFR-001–NFR-002) ni la recuperación de modelos tras fallos de hardware (NFR-014). Sí representa las funciones principales de configuración, carga de datos, entrenamiento, inferencia, aceleración GPU y persistencia SQLite.",
      "l2_faithfulness_score": 2,
      "l2_faithfulness_reasoning": "La sección de interfaces de comunicación deja abiertos los protocolos, pero el enlace del front end afirma que usa REST y WebSocket. FR-010–FR-014 respaldan la aceleración matricial y su integración con el framework, pero el diagrama añade optimizaciones de tensores y una dependencia directa de inferencia hacia la GPU. FR-005, FR-020 y DR-009 respaldan el guardado de modelos, resultados e historiales, pero no especifican checkpoints ni registros de acceso. NFR-016–NFR-018 exigen protección de datos sin establecer cifrado ni un mecanismo concreto de verificación de integridad.",
      "l2_architectural_rationality_score": 3,
      "l2_architectural_rationality_reasoning": "«Backend Service & NNE Extension Layer» fusiona el servicio con el framework que debe invocar según FR-019 y C-001. El motor de inferencia carece de dependencias hacia los cargadores requeridos por FR-007, pese a tener una dependencia directa hacia GPU. El monitor observa el entrenamiento, pero carece de una relación con inferencia y de una ruta explícita de terminación automática (NFR-011, NFR-013). Separar entrenamiento, inferencia y persistencia ayuda a identificar responsabilidades, aunque las relaciones dejan sin resolver escenarios importantes de fallo y recuperación.",
      "l2_traceability_score": 2,
      "l2_traceability_reasoning": "Ningún componente ni relación incluye IDs de requisitos o referencias a secciones. Se puede reconstruir el vínculo entre entrenamiento y persistencia mediante FR-005, y entre SQLite y respaldo mediante FR-021. La fusión de back end y NNE dificulta verificar FR-019, y los enlaces que afirman REST/WebSocket, checkpoints y registros de acceso carecen de evidencia concreta en el SRS.",
      "l2_readability_score": 3,
      "l2_readability_reasoning": "Los nombres y las flechas permiten seguir los flujos principales. La estructura plana y el componente combinado del back end y NNE ocultan la separación descrita en la perspectiva del producto. Las etiquetas largas agrupan operaciones distintas bajo una sola flecha. Por ejemplo, «Reads and writes model configurations, dataset metadata, and backup snapshots» mezcla persistencia de configuración y gestión de respaldos, lo que dificulta auditar FR-020 y FR-021 por separado.",
      "l2_asr_coverage": 0.3077,
      "l2_unsupported_inference_rate": 0.4583,
      "l2_raw_json": "{\"scores\": {\"completeness\": {\"score\": 3, \"reasoning\": \"El diagrama omite la inicialización de ambos cargadores y el manejo de direcciones inválidas (FR-007–FR-008), así como la recuperación automática y manual de SQLite (FR-021, C-009). Tampoco muestra los umbrales de respuesta (NFR-003–NFR-004), la precisión numérica y temporal (NFR-001–NFR-002) ni la recuperación de modelos tras fallos de hardware (NFR-014). Sí representa las funciones principales de configuración, carga de datos, entrenamiento, inferencia, aceleración GPU y persistencia SQLite.\"}, \"faithfulness\": {\"score\": 2, \"reasoning\": \"La sección de interfaces de comunicación deja abiertos los protocolos, pero el enlace del front end afirma que usa REST y WebSocket. FR-010–FR-014 respaldan la aceleración matricial y su integración con el framework, pero el diagrama añade optimizaciones de tensores y una dependencia directa de inferencia hacia la GPU. FR-005, FR-020 y DR-009 respaldan el guardado de modelos, resultados e historiales, pero no especifican checkpoints ni registros de acceso. NFR-016–NFR-018 exigen protección de datos sin establecer cifrado ni un mecanismo concreto de verificación de integridad.\"}, \"architectural_rationality\": {\"score\": 3, \"reasoning\": \"«Backend Service & NNE Extension Layer» fusiona el servicio con el framework que debe invocar según FR-019 y C-001. El motor de inferencia carece de dependencias hacia los cargadores requeridos por FR-007, pese a tener una dependencia directa hacia GPU. El monitor observa el entrenamiento, pero carece de una relación con inferencia y de una ruta explícita de terminación automática (NFR-011, NFR-013). Separar entrenamiento, inferencia y persistencia ayuda a identificar responsabilidades, aunque las relaciones dejan sin resolver escenarios importantes de fallo y recuperación.\"}, \"traceability\": {\"score\": 2, \"reasoning\": \"Ningún componente ni relación incluye IDs de requisitos o referencias a secciones. Se puede reconstruir el vínculo entre entrenamiento y persistencia mediante FR-005, y entre SQLite y respaldo mediante FR-021. La fusión de back end y NNE dificulta verificar FR-019, y los enlaces que afirman REST/WebSocket, checkpoints y registros de acceso carecen de evidencia concreta en el SRS.\"}, \"readability\": {\"score\": 3, \"reasoning\": \"Los nombres y las flechas permiten seguir los flujos principales. La estructura plana y el componente combinado del back end y NNE ocultan la separación descrita en la perspectiva del producto. Las etiquetas largas agrupan operaciones distintas bajo una sola flecha. Por ejemplo, «Reads and writes model configurations, dataset metadata, and backup snapshots» mezcla persistencia de configuración y gestión de respaldos, lo que dificulta auditar FR-020 y FR-021 por separado.\"}}, \"metrics\": {\"asr_coverage\": 0.3077, \"unsupported_inference_rate\": 0.4583}}",
      "l2_raw_response": "{\n  \"scores\": {\n    \"completeness\": {\n      \"score\": 3,\n      \"reasoning\": \"El diagrama omite la inicialización de ambos cargadores y el manejo de direcciones inválidas (FR-007–FR-008), así como la recuperación automática y manual de SQLite (FR-021, C-009). Tampoco muestra los umbrales de respuesta (NFR-003–NFR-004), la precisión numérica y temporal (NFR-001–NFR-002) ni la recuperación de modelos tras fallos de hardware (NFR-014). Sí representa las funciones principales de configuración, carga de datos, entrenamiento, inferencia, aceleración GPU y persistencia SQLite.\"\n    },\n    \"faithfulness\": {\n      \"score\": 2,\n      \"reasoning\": \"La sección de interfaces de comunicación deja abiertos los protocolos, pero el enlace del front end afirma que usa REST y WebSocket. FR-010–FR-014 respaldan la aceleración matricial y su integración con el framework, pero el diagrama añade optimizaciones de tensores y una dependencia directa de inferencia hacia la GPU. FR-005, FR-020 y DR-009 respaldan el guardado de modelos, resultados e historiales, pero no especifican checkpoints ni registros de acceso. NFR-016–NFR-018 exigen protección de datos sin establecer cifrado ni un mecanismo concreto de verificación de integridad.\"\n    },\n    \"architectural_rationality\": {\n      \"score\": 3,\n      \"reasoning\": \"«Backend Service & NNE Extension Layer» fusiona el servicio con el framework que debe invocar según FR-019 y C-001. El motor de inferencia carece de dependencias hacia los cargadores requeridos por FR-007, pese a tener una dependencia directa hacia GPU. El monitor observa el entrenamiento, pero carece de una relación con inferencia y de una ruta explícita de terminación automática (NFR-011, NFR-013). Separar entrenamiento, inferencia y persistencia ayuda a identificar responsabilidades, aunque las relaciones dejan sin resolver escenarios importantes de fallo y recuperación.\"\n    },\n    \"traceability\": {\n      \"score\": 2,\n      \"reasoning\": \"Ningún componente ni relación incluye IDs de requisitos o referencias a secciones. Se puede reconstruir el vínculo entre entrenamiento y persistencia mediante FR-005, y entre SQLite y respaldo mediante FR-021. La fusión de back end y NNE dificulta verificar FR-019, y los enlaces que afirman REST/WebSocket, checkpoints y registros de acceso carecen de evidencia concreta en el SRS.\"\n    },\n    \"readability\": {\n      \"score\": 3,\n      \"reasoning\": \"Los nombres y las flechas permiten seguir los flujos principales. La estructura plana y el componente combinado del back end y NNE ocultan la separación descrita en la perspectiva del producto. Las etiquetas largas agrupan operaciones distintas bajo una sola flecha. Por ejemplo, «Reads and writes model configurations, dataset metadata, and backup snapshots» mezcla persistencia de configuración y gestión de respaldos, lo que dificulta auditar FR-020 y FR-021 por separado.\"\n    }\n  },\n  \"metrics\": {\n    \"asr_coverage\": 0.3077,\n    \"unsupported_inference_rate\": 0.4583\n  }\n}",
      "l2_normalized_json": "{\"scores\": {\"completeness\": {\"score\": 3, \"reasoning\": \"El diagrama omite la inicialización de ambos cargadores y el manejo de direcciones inválidas (FR-007–FR-008), así como la recuperación automática y manual de SQLite (FR-021, C-009). Tampoco muestra los umbrales de respuesta (NFR-003–NFR-004), la precisión numérica y temporal (NFR-001–NFR-002) ni la recuperación de modelos tras fallos de hardware (NFR-014). Sí representa las funciones principales de configuración, carga de datos, entrenamiento, inferencia, aceleración GPU y persistencia SQLite.\"}, \"faithfulness\": {\"score\": 2, \"reasoning\": \"La sección de interfaces de comunicación deja abiertos los protocolos, pero el enlace del front end afirma que usa REST y WebSocket. FR-010–FR-014 respaldan la aceleración matricial y su integración con el framework, pero el diagrama añade optimizaciones de tensores y una dependencia directa de inferencia hacia la GPU. FR-005, FR-020 y DR-009 respaldan el guardado de modelos, resultados e historiales, pero no especifican checkpoints ni registros de acceso. NFR-016–NFR-018 exigen protección de datos sin establecer cifrado ni un mecanismo concreto de verificación de integridad.\"}, \"architectural_rationality\": {\"score\": 3, \"reasoning\": \"«Backend Service & NNE Extension Layer» fusiona el servicio con el framework que debe invocar según FR-019 y C-001. El motor de inferencia carece de dependencias hacia los cargadores requeridos por FR-007, pese a tener una dependencia directa hacia GPU. El monitor observa el entrenamiento, pero carece de una relación con inferencia y de una ruta explícita de terminación automática (NFR-011, NFR-013). Separar entrenamiento, inferencia y persistencia ayuda a identificar responsabilidades, aunque las relaciones dejan sin resolver escenarios importantes de fallo y recuperación.\"}, \"traceability\": {\"score\": 2, \"reasoning\": \"Ningún componente ni relación incluye IDs de requisitos o referencias a secciones. Se puede reconstruir el vínculo entre entrenamiento y persistencia mediante FR-005, y entre SQLite y respaldo mediante FR-021. La fusión de back end y NNE dificulta verificar FR-019, y los enlaces que afirman REST/WebSocket, checkpoints y registros de acceso carecen de evidencia concreta en el SRS.\"}, \"readability\": {\"score\": 3, \"reasoning\": \"Los nombres y las flechas permiten seguir los flujos principales. La estructura plana y el componente combinado del back end y NNE ocultan la separación descrita en la perspectiva del producto. Las etiquetas largas agrupan operaciones distintas bajo una sola flecha. Por ejemplo, «Reads and writes model configurations, dataset metadata, and backup snapshots» mezcla persistencia de configuración y gestión de respaldos, lo que dificulta auditar FR-020 y FR-021 por separado.\"}}, \"metrics\": {\"asr_coverage\": 0.3077, \"unsupported_inference_rate\": 0.4583}}",
      "l2_format_repaired": false,
      "l2_error": null,
      "l2_requirement_coverage": 1.0,
      "l2_requirement_coverage_percent": 100.0,
      "l2_requirement_coverage_status": "completed",
      "l2_requirement_coverage_error": null,
      "l2_requirement_coverage_version": "reqcov-main-responsibility-v1",
      "l2_requirement_count": 11,
      "l2_covered_requirement_count": 11,
      "l2_requirement_assessments_json": "[{\"req_id\": \"mytorch-R001\", \"main_responsibility\": \"Visual configuration of model structure and parameters, with persistence of the resulting configuration\", \"covered\": 1, \"evidence\": [\"compvisualfrontend --> compbackendservice : Transfers user configuration, execution commands, and visualization data requests via REST/WebSocket APIs.\", \"compbackendservice --> compmodelregistry : Requests model template retrieval, structure instantiation, and parameter initialization.\", \"compbackendservice --> comppersistencemanager : Reads and writes model configurations, dataset metadata, and backup snapshots.\"], \"reason\": \"The front end submits user configuration, and the back end connects model structure and parameter setup to configuration storage.\"}, {\"req_id\": \"mytorch-R002\", \"main_responsibility\": \"Dataset loading and configurable preparation for model workflows\", \"covered\": 1, \"evidence\": [\"component \\\"Dataset & Preprocessing Pipeline\\\" as compdatasetmanager\", \"compbackendservice --> compdatasetmanager : Invokes dataset loading, preprocessing, and batch pipeline creation.\"], \"reason\": \"The dedicated pipeline explicitly handles dataset loading and preparation. Preset selection, augmentation, and splitting remain unspecified.\"}, {\"req_id\": \"mytorch-R003\", \"main_responsibility\": \"Orchestrate configurable model training, termination, evaluation, and storage of outputs\", \"covered\": 1, \"evidence\": [\"component \\\"Training & Evaluation Engine\\\" as comptrainingengine\", \"compvisualfrontend --> compbackendservice : Transfers user configuration, execution commands, and visualization data requests via REST/WebSocket APIs.\", \"compbackendservice --> comptrainingengine : Triggers training jobs, sends termination signals, and queries training status.\", \"comptrainingengine --> comppersistencemanager : Saves trained weights, checkpoints, metrics, and execution history.\"], \"reason\": \"The front end supplies configuration and commands, the back end controls training jobs, and the training and evaluation engine stores model artifacts and metrics.\"}, {\"req_id\": \"mytorch-R004\", \"main_responsibility\": \"Execute model inference workflows and return predictions or failures\", \"covered\": 1, \"evidence\": [\"component \\\"Inference Execution Engine\\\" as compinferenceengine\", \"compbackendservice --> compinferenceengine : Dispatches inference workflows and receives forward prediction outputs or failure reports.\"], \"reason\": \"The inference engine receives workflows from the back end and returns forward prediction outputs or failure reports. Loader setup and address-based model loading remain unspecified.\"}, {\"req_id\": \"mytorch-R005\", \"main_responsibility\": \"Integrate GPU resource abstraction and accelerated matrix computation into model execution\", \"covered\": 1, \"evidence\": [\"component \\\"GPU Acceleration & Hardware Abstraction\\\" as compgpuacceleration\", \"comptrainingengine --> compgpuacceleration : Offloads matrix calculations and tensor optimizations to detected GPU resources.\", \"compinferenceengine --> compgpuacceleration : Leverages accelerated forward-pass computation on available GPU hardware.\"], \"reason\": \"The hardware abstraction gives the execution engines an integration point for GPU acceleration, and the training engine offloads matrix calculations to detected GPU resources.\"}, {\"req_id\": \"mytorch-R006\", \"main_responsibility\": \"Provide reusable classic model definitions and selectable weight initialization through the framework\", \"covered\": 1, \"evidence\": [\"component \\\"Model Registry & Initializer\\\" as compmodelregistry\", \"compbackendservice --> compmodelregistry : Requests model template retrieval, structure instantiation, and parameter initialization.\", \"component \\\"Backend Service & NNE Extension Layer\\\" as compbackendservice\"], \"reason\": \"The NNE extension layer uses the registry and initializer to retrieve reusable model templates, instantiate structures, and initialize parameters. Specific classic models and initialization choices remain unspecified.\"}, {\"req_id\": \"mytorch-R007\", \"main_responsibility\": \"Expose model initialization, training, inference, and management services to the visual front end through the MyTorch/NNE extension\", \"covered\": 1, \"evidence\": [\"component \\\"Backend Service & NNE Extension Layer\\\" as compbackendservice\", \"compvisualfrontend --> compbackendservice : Transfers user configuration, execution commands, and visualization data requests via REST/WebSocket APIs.\", \"compbackendservice --> compmodelregistry : Requests model template retrieval, structure instantiation, and parameter initialization.\", \"compbackendservice --> comptrainingengine : Triggers training jobs, sends termination signals, and queries training status.\", \"compbackendservice --> compinferenceengine : Dispatches inference workflows and receives forward prediction outputs or failure reports.\"], \"reason\": \"The back-end NNE extension exposes a front-end API and routes model registry, initialization, training, and inference requests to the responsible components.\"}, {\"req_id\": \"mytorch-R008\", \"main_responsibility\": \"Manage local SQLite persistence, backup, and recovery for model, dataset, and execution records\", \"covered\": 1, \"evidence\": [\"component \\\"SQLite Persistence & Backup Manager\\\" as comppersistencemanager\", \"compbackendservice --> comppersistencemanager : Reads and writes model configurations, dataset metadata, and backup snapshots.\", \"comptrainingengine --> comppersistencemanager : Saves trained weights, checkpoints, metrics, and execution history.\", \"compinferenceengine --> comppersistencemanager : Stores inference execution records and access logs.\"], \"reason\": \"The SQLite manager handles application records and provides readable backup snapshots that can support recovery. Automatic backup and restore workflows remain unspecified.\"}, {\"req_id\": \"mytorch-R009\", \"main_responsibility\": \"Provide interactive training and inference visualization with timely feedback and user guidance\", \"covered\": 1, \"evidence\": [\"compvisualfrontend --> compbackendservice : Transfers user configuration, execution commands, and visualization data requests via REST/WebSocket APIs.\", \"compbackendservice --> comptrainingengine : Triggers training jobs, sends termination signals, and queries training status.\", \"compbackendservice --> compinferenceengine : Dispatches inference workflows and receives forward prediction outputs or failure reports.\", \"compmonitoringfaulthandler --> compvisualfrontend : Sends troubleshooting guidelines, runtime alerts, and error summaries to the UI.\"], \"reason\": \"The front-end interface requests visualization data from a back end that obtains training status and inference outputs. Runtime alerts and troubleshooting guidance also reach the UI.\"}, {\"req_id\": \"mytorch-R010\", \"main_responsibility\": \"Monitor and handle runtime faults, capture diagnostic information, and guide troubleshooting\", \"covered\": 1, \"evidence\": [\"component \\\"Runtime Monitor & Fault Handler\\\" as compmonitoringfaulthandler\", \"compmonitoringfaulthandler --> compgpuacceleration : Tracks GPU health, memory utilization, and hardware-level failures.\", \"compmonitoringfaulthandler --> comptrainingengine : Monitors training execution states and captures runtime exceptions.\", \"compbackendservice --> compinferenceengine : Dispatches inference workflows and receives forward prediction outputs or failure reports.\", \"compmonitoringfaulthandler --> compvisualfrontend : Sends troubleshooting guidelines, runtime alerts, and error summaries to the UI.\"], \"reason\": \"A dedicated fault handler monitors GPU and training conditions and reports diagnostics to the UI. The back end receives inference failures, while specific handling strategies remain unspecified.\"}, {\"req_id\": \"mytorch-R011\", \"main_responsibility\": \"Protect the confidentiality and integrity of user and model data and support privacy compliance\", \"covered\": 1, \"evidence\": [\"component \\\"Security & Data Protection Guard\\\" as compsecurityprivacy\", \"compsecurityprivacy --> comppersistencemanager : Applies integrity verification and encryption mechanisms to persisted models and database records.\"], \"reason\": \"Encryption and integrity verification directly address confidentiality and integrity for stored data. Specific regulatory controls remain unspecified.\"}]",
      "l2_requirement_coverage_raw_response": "{\n  \"requirement_assessments\": [\n    {\n      \"req_id\": \"mytorch-R001\",\n      \"main_responsibility\": \"Visual configuration of model structure and parameters, with persistence of the resulting configuration\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"compvisualfrontend --> compbackendservice : Transfers user configuration, execution commands, and visualization data requests via REST/WebSocket APIs.\",\n        \"compbackendservice --> compmodelregistry : Requests model template retrieval, structure instantiation, and parameter initialization.\",\n        \"compbackendservice --> comppersistencemanager : Reads and writes model configurations, dataset metadata, and backup snapshots.\"\n      ],\n      \"reason\": \"The front end submits user configuration, and the back end connects model structure and parameter setup to configuration storage.\"\n    },\n    {\n      \"req_id\": \"mytorch-R002\",\n      \"main_responsibility\": \"Dataset loading and configurable preparation for model workflows\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"Dataset & Preprocessing Pipeline\\\" as compdatasetmanager\",\n        \"compbackendservice --> compdatasetmanager : Invokes dataset loading, preprocessing, and batch pipeline creation.\"\n      ],\n      \"reason\": \"The dedicated pipeline explicitly handles dataset loading and preparation. Preset selection, augmentation, and splitting remain unspecified.\"\n    },\n    {\n      \"req_id\": \"mytorch-R003\",\n      \"main_responsibility\": \"Orchestrate configurable model training, termination, evaluation, and storage of outputs\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"Training & Evaluation Engine\\\" as comptrainingengine\",\n        \"compvisualfrontend --> compbackendservice : Transfers user configuration, execution commands, and visualization data requests via REST/WebSocket APIs.\",\n        \"compbackendservice --> comptrainingengine : Triggers training jobs, sends termination signals, and queries training status.\",\n        \"comptrainingengine --> comppersistencemanager : Saves trained weights, checkpoints, metrics, and execution history.\"\n      ],\n      \"reason\": \"The front end supplies configuration and commands, the back end controls training jobs, and the training and evaluation engine stores model artifacts and metrics.\"\n    },\n    {\n      \"req_id\": \"mytorch-R004\",\n      \"main_responsibility\": \"Execute model inference workflows and return predictions or failures\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"Inference Execution Engine\\\" as compinferenceengine\",\n        \"compbackendservice --> compinferenceengine : Dispatches inference workflows and receives forward prediction outputs or failure reports.\"\n      ],\n      \"reason\": \"The inference engine receives workflows from the back end and returns forward prediction outputs or failure reports. Loader setup and address-based model loading remain unspecified.\"\n    },\n    {\n      \"req_id\": \"mytorch-R005\",\n      \"main_responsibility\": \"Integrate GPU resource abstraction and accelerated matrix computation into model execution\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"GPU Acceleration & Hardware Abstraction\\\" as compgpuacceleration\",\n        \"comptrainingengine --> compgpuacceleration : Offloads matrix calculations and tensor optimizations to detected GPU resources.\",\n        \"compinferenceengine --> compgpuacceleration : Leverages accelerated forward-pass computation on available GPU hardware.\"\n      ],\n      \"reason\": \"The hardware abstraction gives the execution engines an integration point for GPU acceleration, and the training engine offloads matrix calculations to detected GPU resources.\"\n    },\n    {\n      \"req_id\": \"mytorch-R006\",\n      \"main_responsibility\": \"Provide reusable classic model definitions and selectable weight initialization through the framework\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"Model Registry & Initializer\\\" as compmodelregistry\",\n        \"compbackendservice --> compmodelregistry : Requests model template retrieval, structure instantiation, and parameter initialization.\",\n        \"component \\\"Backend Service & NNE Extension Layer\\\" as compbackendservice\"\n      ],\n      \"reason\": \"The NNE extension layer uses the registry and initializer to retrieve reusable model templates, instantiate structures, and initialize parameters. Specific classic models and initialization choices remain unspecified.\"\n    },\n    {\n      \"req_id\": \"mytorch-R007\",\n      \"main_responsibility\": \"Expose model initialization, training, inference, and management services to the visual front end through the MyTorch/NNE extension\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"Backend Service & NNE Extension Layer\\\" as compbackendservice\",\n        \"compvisualfrontend --> compbackendservice : Transfers user configuration, execution commands, and visualization data requests via REST/WebSocket APIs.\",\n        \"compbackendservice --> compmodelregistry : Requests model template retrieval, structure instantiation, and parameter initialization.\",\n        \"compbackendservice --> comptrainingengine : Triggers training jobs, sends termination signals, and queries training status.\",\n        \"compbackendservice --> compinferenceengine : Dispatches inference workflows and receives forward prediction outputs or failure reports.\"\n      ],\n      \"reason\": \"The back-end NNE extension exposes a front-end API and routes model registry, initialization, training, and inference requests to the responsible components.\"\n    },\n    {\n      \"req_id\": \"mytorch-R008\",\n      \"main_responsibility\": \"Manage local SQLite persistence, backup, and recovery for model, dataset, and execution records\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"SQLite Persistence & Backup Manager\\\" as comppersistencemanager\",\n        \"compbackendservice --> comppersistencemanager : Reads and writes model configurations, dataset metadata, and backup snapshots.\",\n        \"comptrainingengine --> comppersistencemanager : Saves trained weights, checkpoints, metrics, and execution history.\",\n        \"compinferenceengine --> comppersistencemanager : Stores inference execution records and access logs.\"\n      ],\n      \"reason\": \"The SQLite manager handles application records and provides readable backup snapshots that can support recovery. Automatic backup and restore workflows remain unspecified.\"\n    },\n    {\n      \"req_id\": \"mytorch-R009\",\n      \"main_responsibility\": \"Provide interactive training and inference visualization with timely feedback and user guidance\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"compvisualfrontend --> compbackendservice : Transfers user configuration, execution commands, and visualization data requests via REST/WebSocket APIs.\",\n        \"compbackendservice --> comptrainingengine : Triggers training jobs, sends termination signals, and queries training status.\",\n        \"compbackendservice --> compinferenceengine : Dispatches inference workflows and receives forward prediction outputs or failure reports.\",\n        \"compmonitoringfaulthandler --> compvisualfrontend : Sends troubleshooting guidelines, runtime alerts, and error summaries to the UI.\"\n      ],\n      \"reason\": \"The front-end interface requests visualization data from a back end that obtains training status and inference outputs. Runtime alerts and troubleshooting guidance also reach the UI.\"\n    },\n    {\n      \"req_id\": \"mytorch-R010\",\n      \"main_responsibility\": \"Monitor and handle runtime faults, capture diagnostic information, and guide troubleshooting\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"Runtime Monitor & Fault Handler\\\" as compmonitoringfaulthandler\",\n        \"compmonitoringfaulthandler --> compgpuacceleration : Tracks GPU health, memory utilization, and hardware-level failures.\",\n        \"compmonitoringfaulthandler --> comptrainingengine : Monitors training execution states and captures runtime exceptions.\",\n        \"compbackendservice --> compinferenceengine : Dispatches inference workflows and receives forward prediction outputs or failure reports.\",\n        \"compmonitoringfaulthandler --> compvisualfrontend : Sends troubleshooting guidelines, runtime alerts, and error summaries to the UI.\"\n      ],\n      \"reason\": \"A dedicated fault handler monitors GPU and training conditions and reports diagnostics to the UI. The back end receives inference failures, while specific handling strategies remain unspecified.\"\n    },\n    {\n      \"req_id\": \"mytorch-R011\",\n      \"main_responsibility\": \"Protect the confidentiality and integrity of user and model data and support privacy compliance\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"Security & Data Protection Guard\\\" as compsecurityprivacy\",\n        \"compsecurityprivacy --> comppersistencemanager : Applies integrity verification and encryption mechanisms to persisted models and database records.\"\n      ],\n      \"reason\": \"Encryption and integrity verification directly address confidentiality and integrity for stored data. Specific regulatory controls remain unspecified.\"\n    }\n  ]\n}",
      "l2_input_signature": "f0998000166b684e592b100932b668e5a5b302b80bb37855279719e8553c8341",
      "judge_metadata": {
        "transport": "codex-cli",
        "auth": "chatgpt",
        "model": "gpt-6.2-sol",
        "reasoning_effort": "medium"
      }
    }
  },
  "hashes": {
    "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/R2ABench/Dataset/E-R2A/Python/mytorch/req_final.jsonl": "d46eecb74198f164b3bc1bc55aba402dc6ca78e8516ad7c1936b51cef6682cd6",
    "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/R2ABench/Dataset/E-R2A/Python/mytorch/AD/ad.puml": "7286c6bf6d404a7a8906a92d8bb5413eee38d774ba0a6e2d466d9810d4e9b513",
    "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/salidas_evaluacion/Python/mytorch/3_modelo_validado.json": "d13f111147289c7a193014edc0f161616950040f7735ce59be768618181025cb",
    "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/salidas_evaluacion/Python/mytorch/4_codigo_final.puml": "967d56e4c626f061e294bd18f1a6c29d637f3ede5e73258771801f28231ab594",
    "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/R2ABench/Dataset/E-R2A/Python/mytorch/checked_srs.md": "b482d7893db2a787c576ec928480ef6a2a4158d9c7f5c3550b9b733d496fc2a6"
  }
}
```


## Tabla comparativa

| # | Lenguaje | Proyecto | Estado operativo | \|R\| entrada | \|R_A\| | \|C\| | \|K\| | Cobertura(R_A) | Revisión estructural | Render SVG | Nodos GT | Relaciones GT | \|C\|/Nodos GT | \|K\|/Rel. GT |
|---:|---|---|---|---:|---:|---:|---:|---:|:---:|:---:|---:|---:|---:|---:|
| 1 | Python | mytorch | F3 aceptado | 11 | 11 | 10 | 14 | 100.0 % | Conforme | — | 53 | 4 | 0.19 | 3.50 |
| | | **Promedio** | | 11 | 11 | 10 | 14 | 100.0 % | | | 53 | 4 | 0.19 | 3.50 |

## Evaluación R2ABench

L1 jerárquico usa proporciones de 0 a 1. Las cinco dimensiones de L2 usan escala de 1 a 5. ReqCov se informa en porcentaje.

| Proyecto | L1 | Precisión | Recall | F1 | L2 | Completitud | Fidelidad al SRS | Racionalidad | Trazabilidad | Legibilidad | ReqCov % |
|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|
| Python/mytorch | passed | 0.143 | 0.250 | 0.182 | passed | 3 | 2 | 3 | 2 | 3 | 100.0 |

## Estadísticas descriptivas

| Métrica | n | Media | Mediana | Mín. | Máx. |
|---|---:|---:|---:|---:|---:|
| \|R_A\| (requisitos del modelo) | 1 | 11.0 | 11.0 | 11.0 | 11.0 |
| \|C\| (componentes generados) | 1 | 10.0 | 10.0 | 10.0 | 10.0 |
| \|K\| (conectores generados) | 1 | 14.0 | 14.0 | 14.0 | 14.0 |
| Cobertura(R_A) % | 1 | 100.0 | 100.0 | 100.0 | 100.0 |
| Nodos GT | 1 | 53.0 | 53.0 | 53.0 | 53.0 |
| Relaciones GT | 1 | 4.0 | 4.0 | 4.0 | 4.0 |
| \|C\| / Nodos GT | 1 | 0.19 | 0.19 | 0.19 | 0.19 |
| \|K\| / Relaciones GT | 1 | 3.50 | 3.50 | 3.50 | 3.50 |

## Desglose del Ground Truth (`AD/ad.puml`)

| Proyecto | `rectangle` | `component` | `database` | `package` | `node` | `interface` | **Nodos** | `-->` | `..>` | `--` | `..` | **Relaciones** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| mytorch | 35 | 0 | 2 | 16 | 0 | 0 | **53** | 4 | 0 | 0 | 0 | **4** |
| **Promedio** | 35.0 | 0.0 | 2.0 | 16.0 | 0.0 | 0.0 | 53.0 | 4.0 | 0.0 | 0.0 | 0.0 | 4.0 |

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
