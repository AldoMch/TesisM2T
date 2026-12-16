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
| Python/Indoor_Fitness_App | passed | passed | passed | passed | not_run | not_run | passed | passed | passed |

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

#### Python/Indoor_Fitness_App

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
      "comp-adaptive-plan": "compadaptiveplan",
      "comp-auth-rbac": "compauthrbac",
      "comp-mobile-ui": "compmobileui",
      "comp-pose-tracker": "compposetracker",
      "comp-reporting-service": "compreportingservice",
      "comp-screen-cast": "compscreencast",
      "comp-secure-data-access": "compsecuredataaccess",
      "comp-user-profile-history": "compuserprofilehistory"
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
      "l1_reference_node_count": 25,
      "l1_predicted_node_count": 8,
      "l1_reference_edge_count": 5,
      "l1_predicted_edge_count": 12,
      "l1_node_coverage": 0.12,
      "l1_gen_precision": 0.375,
      "l1_edge_precision": 0.0,
      "l1_edge_recall": 0.0,
      "l1_edge_f1": 0.0,
      "l1_boundary_accuracy": 1.0,
      "l1_matched_group_count": 3,
      "l1_structural_similarity": 18.867925,
      "l1_structural_discrepancy": 43,
      "l1_structural_denominator": 53,
      "l1_unmatched_reference_node_count": 21,
      "l1_unmatched_predicted_node_count": 5,
      "l1_matched_node_count": 3,
      "l1_layer_disagreement_count": 0,
      "l1_unmatched_reference_edge_count": 5,
      "l1_unmatched_predicted_edge_count": 12,
      "l1_comparable_reference_edge_count": 5,
      "l1_comparable_predicted_edge_count": 12,
      "l1_covered_reference_edge_count": 0,
      "l1_supported_predicted_edge_count": 0,
      "l1_excluded_internal_reference_edge_count": 0,
      "l1_excluded_internal_predicted_edge_count": 0,
      "l1_reference_grouping_node_count": 4,
      "l1_reference_container_edge_count": 5,
      "l1_reference_undirected_edge_count": 6,
      "l1_reference_duplicate_edge_count": 0,
      "l1_reference_layout_edge_count": 0,
      "l1_predicted_grouping_node_count": 0,
      "l1_predicted_container_edge_count": 0,
      "l1_predicted_undirected_edge_count": 0,
      "l1_predicted_duplicate_edge_count": 0,
      "l1_predicted_layout_edge_count": 0,
      "l1_alignment_metric_version": "l1-correspondence-v2",
      "l1_reference_graph_node_count": 29,
      "l1_reference_unanchored_edge_count": 5,
      "l1_reference_included_container_edge_count": 5,
      "l1_predicted_graph_node_count": 8,
      "l1_predicted_unanchored_edge_count": 9,
      "l1_predicted_included_container_edge_count": 0,
      "l1_god_ratio": 0.125
    },
    "edge_audit": {
      "precision": 0.0,
      "recall": 0.0,
      "f1": 0.0,
      "reference_edges": [
        [
          "Global::Client / Platforms",
          "Global::Native Modules"
        ],
        [
          "Global::Native Modules",
          "Global::Infrastructure & Support"
        ],
        [
          "Global::Native Modules",
          "React Native Framework::Native Module Bridge"
        ],
        [
          "Global::React Native Framework",
          "Global::Infrastructure & Support"
        ],
        [
          "React Native Framework::Native Module Bridge",
          "Global::Native Modules"
        ]
      ],
      "predicted_edges": [
        [
          "Global::Adaptive Training & Recommendation Engine",
          "Global::Secure Data Access & Persistence Boundary"
        ],
        [
          "Global::Adaptive Training & Recommendation Engine",
          "Global::Server-Side Reporting & Media Generation Service"
        ],
        [
          "Global::Authentication & Authorization Service",
          "Global::Secure Data Access & Persistence Boundary"
        ],
        [
          "Global::Mobile Application Presentation Component",
          "Global::Adaptive Training & Recommendation Engine"
        ],
        [
          "Global::Mobile Application Presentation Component",
          "Global::Authentication & Authorization Service"
        ],
        [
          "Global::Mobile Application Presentation Component",
          "Global::LAN Discovery & Low-Latency Casting Service"
        ],
        [
          "Global::Mobile Application Presentation Component",
          "Global::Real-Time Computer Vision & Posture Scoring Engine"
        ],
        [
          "Global::Mobile Application Presentation Component",
          "Global::Server-Side Reporting & Media Generation Service"
        ],
        [
          "Global::Mobile Application Presentation Component",
          "Global::User Profile & Historical Records Service"
        ],
        [
          "Global::Real-Time Computer Vision & Posture Scoring Engine",
          "Global::Adaptive Training & Recommendation Engine"
        ],
        [
          "Global::Real-Time Computer Vision & Posture Scoring Engine",
          "Global::LAN Discovery & Low-Latency Casting Service"
        ],
        [
          "Global::User Profile & Historical Records Service",
          "Global::Secure Data Access & Persistence Boundary"
        ]
      ],
      "covered_reference_edges": [],
      "supported_predicted_edges": [],
      "unmatched_reference_edges": [
        [
          "Global::Client / Platforms",
          "Global::Native Modules"
        ],
        [
          "Global::Native Modules",
          "Global::Infrastructure & Support"
        ],
        [
          "Global::Native Modules",
          "React Native Framework::Native Module Bridge"
        ],
        [
          "Global::React Native Framework",
          "Global::Infrastructure & Support"
        ],
        [
          "React Native Framework::Native Module Bridge",
          "Global::Native Modules"
        ]
      ],
      "unmatched_predicted_edges": [
        [
          "Global::Adaptive Training & Recommendation Engine",
          "Global::Secure Data Access & Persistence Boundary"
        ],
        [
          "Global::Adaptive Training & Recommendation Engine",
          "Global::Server-Side Reporting & Media Generation Service"
        ],
        [
          "Global::Authentication & Authorization Service",
          "Global::Secure Data Access & Persistence Boundary"
        ],
        [
          "Global::Mobile Application Presentation Component",
          "Global::Adaptive Training & Recommendation Engine"
        ],
        [
          "Global::Mobile Application Presentation Component",
          "Global::Authentication & Authorization Service"
        ],
        [
          "Global::Mobile Application Presentation Component",
          "Global::LAN Discovery & Low-Latency Casting Service"
        ],
        [
          "Global::Mobile Application Presentation Component",
          "Global::Real-Time Computer Vision & Posture Scoring Engine"
        ],
        [
          "Global::Mobile Application Presentation Component",
          "Global::Server-Side Reporting & Media Generation Service"
        ],
        [
          "Global::Mobile Application Presentation Component",
          "Global::User Profile & Historical Records Service"
        ],
        [
          "Global::Real-Time Computer Vision & Posture Scoring Engine",
          "Global::Adaptive Training & Recommendation Engine"
        ],
        [
          "Global::Real-Time Computer Vision & Posture Scoring Engine",
          "Global::LAN Discovery & Low-Latency Casting Service"
        ],
        [
          "Global::User Profile & Historical Records Service",
          "Global::Secure Data Access & Persistence Boundary"
        ]
      ],
      "internal_reference_edges": [],
      "internal_predicted_edges": [],
      "reference_witnesses": [],
      "predicted_witnesses": [],
      "reference_endpoint_anchors": {
        "Client / Platforms::Android OS": [],
        "Client / Platforms::Desktop PC": [],
        "Client / Platforms::Mobile Device": [],
        "Client / Platforms::Smart Watch / Wearables": [],
        "Client / Platforms::Web Browser": [],
        "Client / Platforms::iOS / Apple": [],
        "Global::Client / Platforms": [],
        "Global::Infrastructure & Support": [],
        "Global::Native Modules": [
          0,
          1
        ],
        "Global::React Native Framework": [
          2
        ],
        "Infrastructure & Support::Data Exchange": [],
        "Infrastructure & Support::Performance Optimization": [],
        "Infrastructure & Support::Stability Construction": [],
        "Native Modules::Camera Call": [],
        "Native Modules::Data Processing": [
          0
        ],
        "Native Modules::GPU Computing": [],
        "Native Modules::Linear Algebra Library": [],
        "Native Modules::Model Loading / TensorFlow": [],
        "Native Modules::Permission Requests": [],
        "Native Modules::Screen Recording": [
          1
        ],
        "Native Modules::Socket Communication": [
          1
        ],
        "Native Modules::Voice Library Call": [],
        "React Native Framework::Data Caching": [],
        "React Native Framework::Data Interception": [],
        "React Native Framework::End-to-End Communication": [],
        "React Native Framework::Interface Packaging": [
          2
        ],
        "React Native Framework::Native Module Bridge": [],
        "React Native Framework::Redux State Management": [],
        "React Native Framework::Server Access": []
      },
      "predicted_endpoint_anchors": {
        "Global::Adaptive Training & Recommendation Engine": [],
        "Global::Authentication & Authorization Service": [],
        "Global::LAN Discovery & Low-Latency Casting Service": [
          1
        ],
        "Global::Mobile Application Presentation Component": [
          2
        ],
        "Global::Real-Time Computer Vision & Posture Scoring Engine": [
          0
        ],
        "Global::Secure Data Access & Persistence Boundary": [],
        "Global::Server-Side Reporting & Media Generation Service": [],
        "Global::User Profile & Historical Records Service": []
      },
      "reference_unanchored_edges": [
        [
          "Global::Client / Platforms",
          "Global::Native Modules"
        ],
        [
          "Global::Native Modules",
          "Global::Infrastructure & Support"
        ],
        [
          "Global::Native Modules",
          "React Native Framework::Native Module Bridge"
        ],
        [
          "Global::React Native Framework",
          "Global::Infrastructure & Support"
        ],
        [
          "React Native Framework::Native Module Bridge",
          "Global::Native Modules"
        ]
      ],
      "predicted_unanchored_edges": [
        [
          "Global::Adaptive Training & Recommendation Engine",
          "Global::Secure Data Access & Persistence Boundary"
        ],
        [
          "Global::Adaptive Training & Recommendation Engine",
          "Global::Server-Side Reporting & Media Generation Service"
        ],
        [
          "Global::Authentication & Authorization Service",
          "Global::Secure Data Access & Persistence Boundary"
        ],
        [
          "Global::Mobile Application Presentation Component",
          "Global::Adaptive Training & Recommendation Engine"
        ],
        [
          "Global::Mobile Application Presentation Component",
          "Global::Authentication & Authorization Service"
        ],
        [
          "Global::Mobile Application Presentation Component",
          "Global::Server-Side Reporting & Media Generation Service"
        ],
        [
          "Global::Mobile Application Presentation Component",
          "Global::User Profile & Historical Records Service"
        ],
        [
          "Global::Real-Time Computer Vision & Posture Scoring Engine",
          "Global::Adaptive Training & Recommendation Engine"
        ],
        [
          "Global::User Profile & Historical Records Service",
          "Global::Secure Data Access & Persistence Boundary"
        ]
      ]
    },
    "alignment_source": "judge",
    "alignment_file": "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/fase5/resultados/codex/proyectos/Python/Indoor_Fitness_App/evidencias_benchmark/l1-abb948e0fdcb7749a7eaf1a9983936e3222c4e1c11b08463aec48d6b6ad7f4d3.json",
    "alignment_provenance": {
      "fingerprint": "59e7c138c7dbf45df8453fc5cc4d23e6abc0cd4653105b2e8e9670cab44a7fbc",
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
    "alignment_data_sha256": "01d14e585c0eed1d0df9c5cf7a0afb2aaa0f3ed80b1730bc2c25e4996aa26a17"
  },
  "l2": {
    "status": "passed",
    "model": "gpt-6.2-sol",
    "source": "judge",
    "evidence_file": "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/fase5/resultados/codex/proyectos/Python/Indoor_Fitness_App/evidencias_benchmark/l2-f7bafcc9af8a9786f08b41261d48288969399ef4ebb2f160ca7e4eee19ddf81f.json",
    "metrics": {
      "l2_status": "completed",
      "l2_completeness_score": 2,
      "l2_completeness_reasoning": "Faltan el Android receptor y los flujos entre dispositivos de FR-014 y FR-015, la frontera móvil-servidor que permita verificar AD-003, las plataformas de C-007 y los mínimos de despliegue de C-003 a C-006. El diagrama omite los objetivos de precisión, robustez y latencia de NFR-002 a NFR-011, así como los controles contra fugas de NFR-012. También quedan sin representar la vista previa del plan diario de FR-001, la fuente de esqueletos de referencia de FR-004 y DR-001, y el flujo completo de visualización de FR-005. Los ocho componentes sí identifican las principales capacidades funcionales.",
      "l2_faithfulness_score": 3,
      "l2_faithfulness_reasoning": "La aplicación obtiene tokens y definiciones de roles, aunque FR-013 solo exige verificar la identidad y distinguir permisos. La dependencia de autenticación hacia persistencia atribuye a esa frontera el almacenamiento de credenciales y permisos sin evidencia específica. La recomendación recibe señales de fatiga que FR-008 no identifica y envía registros de métricas directamente al servicio de reportes, aunque FR-009, FR-010 y DR-006 no establecen ese flujo directo. La conexión del motor de postura al servicio de casting presenta cuadros y puntuaciones como fuente de la transmisión, pese a que FR-015 exige capturar la interfaz completa. Los módulos de evaluación, recomendación, reportes, historial y acceso SQL tienen respaldo funcional.",
      "l2_architectural_rationality_score": 3,
      "l2_architectural_rationality_reasoning": "El servicio de casting recibe cuadros del motor de postura sin un flujo de captura desde la interfaz de ejercicio, por lo que el diseño no explica cómo se transmite toda la vista exigida por FR-005 y FR-015. Tampoco delimita el procesamiento en el terminal de FR-004 frente a la participación del servidor de AD-003, ni separa los canales de video y control para evaluar los presupuestos de NFR-010 y NFR-011. La separación entre presentación, evaluación, recomendación, reportes y acceso a datos es razonable, y la parametrización de consultas aborda parte de NFR-013.",
      "l2_traceability_score": 2,
      "l2_traceability_reasoning": "Ninguno de los ocho componentes ni de las doce relaciones cita un ID de requisito. Se pueden reconstruir vínculos semánticos entre la composición de planes y FR-002, entre el historial mensual y FR-011, y entre las consultas parametrizadas y NFR-013. En cambio, el lector no puede verificar contra FR-013 los tokens ni la persistencia de credenciales y roles, ni vincular a FR-008 las señales de fatiga. La etiqueta de casting de baja latencia carece de vínculos diferenciados a los criterios medibles de NFR-010 y NFR-011.",
      "l2_readability_score": 4,
      "l2_readability_reasoning": "La agrupación plana dificulta distinguir qué se ejecuta en el móvil, qué participa en el servidor según AD-003 y dónde termina la conexión con el Android receptor de C-002. Las etiquetas extensas y las flechas uniformes obligan a leer cada relación para distinguir una solicitud, una consulta o un flujo continuo. Los ocho nombres de componente son descriptivos y las direcciones de las dependencias se leen con claridad.",
      "l2_asr_coverage": 0.1818,
      "l2_unsupported_inference_rate": 0.25,
      "l2_raw_json": "{\"scores\": {\"completeness\": {\"score\": 2, \"reasoning\": \"Faltan el Android receptor y los flujos entre dispositivos de FR-014 y FR-015, la frontera móvil-servidor que permita verificar AD-003, las plataformas de C-007 y los mínimos de despliegue de C-003 a C-006. El diagrama omite los objetivos de precisión, robustez y latencia de NFR-002 a NFR-011, así como los controles contra fugas de NFR-012. También quedan sin representar la vista previa del plan diario de FR-001, la fuente de esqueletos de referencia de FR-004 y DR-001, y el flujo completo de visualización de FR-005. Los ocho componentes sí identifican las principales capacidades funcionales.\"}, \"faithfulness\": {\"score\": 3, \"reasoning\": \"La aplicación obtiene tokens y definiciones de roles, aunque FR-013 solo exige verificar la identidad y distinguir permisos. La dependencia de autenticación hacia persistencia atribuye a esa frontera el almacenamiento de credenciales y permisos sin evidencia específica. La recomendación recibe señales de fatiga que FR-008 no identifica y envía registros de métricas directamente al servicio de reportes, aunque FR-009, FR-010 y DR-006 no establecen ese flujo directo. La conexión del motor de postura al servicio de casting presenta cuadros y puntuaciones como fuente de la transmisión, pese a que FR-015 exige capturar la interfaz completa. Los módulos de evaluación, recomendación, reportes, historial y acceso SQL tienen respaldo funcional.\"}, \"architectural_rationality\": {\"score\": 3, \"reasoning\": \"El servicio de casting recibe cuadros del motor de postura sin un flujo de captura desde la interfaz de ejercicio, por lo que el diseño no explica cómo se transmite toda la vista exigida por FR-005 y FR-015. Tampoco delimita el procesamiento en el terminal de FR-004 frente a la participación del servidor de AD-003, ni separa los canales de video y control para evaluar los presupuestos de NFR-010 y NFR-011. La separación entre presentación, evaluación, recomendación, reportes y acceso a datos es razonable, y la parametrización de consultas aborda parte de NFR-013.\"}, \"traceability\": {\"score\": 2, \"reasoning\": \"Ninguno de los ocho componentes ni de las doce relaciones cita un ID de requisito. Se pueden reconstruir vínculos semánticos entre la composición de planes y FR-002, entre el historial mensual y FR-011, y entre las consultas parametrizadas y NFR-013. En cambio, el lector no puede verificar contra FR-013 los tokens ni la persistencia de credenciales y roles, ni vincular a FR-008 las señales de fatiga. La etiqueta de casting de baja latencia carece de vínculos diferenciados a los criterios medibles de NFR-010 y NFR-011.\"}, \"readability\": {\"score\": 4, \"reasoning\": \"La agrupación plana dificulta distinguir qué se ejecuta en el móvil, qué participa en el servidor según AD-003 y dónde termina la conexión con el Android receptor de C-002. Las etiquetas extensas y las flechas uniformes obligan a leer cada relación para distinguir una solicitud, una consulta o un flujo continuo. Los ocho nombres de componente son descriptivos y las direcciones de las dependencias se leen con claridad.\"}}, \"metrics\": {\"asr_coverage\": 0.1818, \"unsupported_inference_rate\": 0.25}}",
      "l2_raw_response": "{\n  \"scores\": {\n    \"completeness\": {\n      \"score\": 2,\n      \"reasoning\": \"Faltan el Android receptor y los flujos entre dispositivos de FR-014 y FR-015, la frontera móvil-servidor que permita verificar AD-003, las plataformas de C-007 y los mínimos de despliegue de C-003 a C-006. El diagrama omite los objetivos de precisión, robustez y latencia de NFR-002 a NFR-011, así como los controles contra fugas de NFR-012. También quedan sin representar la vista previa del plan diario de FR-001, la fuente de esqueletos de referencia de FR-004 y DR-001, y el flujo completo de visualización de FR-005. Los ocho componentes sí identifican las principales capacidades funcionales.\"\n    },\n    \"faithfulness\": {\n      \"score\": 3,\n      \"reasoning\": \"La aplicación obtiene tokens y definiciones de roles, aunque FR-013 solo exige verificar la identidad y distinguir permisos. La dependencia de autenticación hacia persistencia atribuye a esa frontera el almacenamiento de credenciales y permisos sin evidencia específica. La recomendación recibe señales de fatiga que FR-008 no identifica y envía registros de métricas directamente al servicio de reportes, aunque FR-009, FR-010 y DR-006 no establecen ese flujo directo. La conexión del motor de postura al servicio de casting presenta cuadros y puntuaciones como fuente de la transmisión, pese a que FR-015 exige capturar la interfaz completa. Los módulos de evaluación, recomendación, reportes, historial y acceso SQL tienen respaldo funcional.\"\n    },\n    \"architectural_rationality\": {\n      \"score\": 3,\n      \"reasoning\": \"El servicio de casting recibe cuadros del motor de postura sin un flujo de captura desde la interfaz de ejercicio, por lo que el diseño no explica cómo se transmite toda la vista exigida por FR-005 y FR-015. Tampoco delimita el procesamiento en el terminal de FR-004 frente a la participación del servidor de AD-003, ni separa los canales de video y control para evaluar los presupuestos de NFR-010 y NFR-011. La separación entre presentación, evaluación, recomendación, reportes y acceso a datos es razonable, y la parametrización de consultas aborda parte de NFR-013.\"\n    },\n    \"traceability\": {\n      \"score\": 2,\n      \"reasoning\": \"Ninguno de los ocho componentes ni de las doce relaciones cita un ID de requisito. Se pueden reconstruir vínculos semánticos entre la composición de planes y FR-002, entre el historial mensual y FR-011, y entre las consultas parametrizadas y NFR-013. En cambio, el lector no puede verificar contra FR-013 los tokens ni la persistencia de credenciales y roles, ni vincular a FR-008 las señales de fatiga. La etiqueta de casting de baja latencia carece de vínculos diferenciados a los criterios medibles de NFR-010 y NFR-011.\"\n    },\n    \"readability\": {\n      \"score\": 4,\n      \"reasoning\": \"La agrupación plana dificulta distinguir qué se ejecuta en el móvil, qué participa en el servidor según AD-003 y dónde termina la conexión con el Android receptor de C-002. Las etiquetas extensas y las flechas uniformes obligan a leer cada relación para distinguir una solicitud, una consulta o un flujo continuo. Los ocho nombres de componente son descriptivos y las direcciones de las dependencias se leen con claridad.\"\n    }\n  },\n  \"metrics\": {\n    \"asr_coverage\": 0.1818,\n    \"unsupported_inference_rate\": 0.25\n  }\n}",
      "l2_normalized_json": "{\"scores\": {\"completeness\": {\"score\": 2, \"reasoning\": \"Faltan el Android receptor y los flujos entre dispositivos de FR-014 y FR-015, la frontera móvil-servidor que permita verificar AD-003, las plataformas de C-007 y los mínimos de despliegue de C-003 a C-006. El diagrama omite los objetivos de precisión, robustez y latencia de NFR-002 a NFR-011, así como los controles contra fugas de NFR-012. También quedan sin representar la vista previa del plan diario de FR-001, la fuente de esqueletos de referencia de FR-004 y DR-001, y el flujo completo de visualización de FR-005. Los ocho componentes sí identifican las principales capacidades funcionales.\"}, \"faithfulness\": {\"score\": 3, \"reasoning\": \"La aplicación obtiene tokens y definiciones de roles, aunque FR-013 solo exige verificar la identidad y distinguir permisos. La dependencia de autenticación hacia persistencia atribuye a esa frontera el almacenamiento de credenciales y permisos sin evidencia específica. La recomendación recibe señales de fatiga que FR-008 no identifica y envía registros de métricas directamente al servicio de reportes, aunque FR-009, FR-010 y DR-006 no establecen ese flujo directo. La conexión del motor de postura al servicio de casting presenta cuadros y puntuaciones como fuente de la transmisión, pese a que FR-015 exige capturar la interfaz completa. Los módulos de evaluación, recomendación, reportes, historial y acceso SQL tienen respaldo funcional.\"}, \"architectural_rationality\": {\"score\": 3, \"reasoning\": \"El servicio de casting recibe cuadros del motor de postura sin un flujo de captura desde la interfaz de ejercicio, por lo que el diseño no explica cómo se transmite toda la vista exigida por FR-005 y FR-015. Tampoco delimita el procesamiento en el terminal de FR-004 frente a la participación del servidor de AD-003, ni separa los canales de video y control para evaluar los presupuestos de NFR-010 y NFR-011. La separación entre presentación, evaluación, recomendación, reportes y acceso a datos es razonable, y la parametrización de consultas aborda parte de NFR-013.\"}, \"traceability\": {\"score\": 2, \"reasoning\": \"Ninguno de los ocho componentes ni de las doce relaciones cita un ID de requisito. Se pueden reconstruir vínculos semánticos entre la composición de planes y FR-002, entre el historial mensual y FR-011, y entre las consultas parametrizadas y NFR-013. En cambio, el lector no puede verificar contra FR-013 los tokens ni la persistencia de credenciales y roles, ni vincular a FR-008 las señales de fatiga. La etiqueta de casting de baja latencia carece de vínculos diferenciados a los criterios medibles de NFR-010 y NFR-011.\"}, \"readability\": {\"score\": 4, \"reasoning\": \"La agrupación plana dificulta distinguir qué se ejecuta en el móvil, qué participa en el servidor según AD-003 y dónde termina la conexión con el Android receptor de C-002. Las etiquetas extensas y las flechas uniformes obligan a leer cada relación para distinguir una solicitud, una consulta o un flujo continuo. Los ocho nombres de componente son descriptivos y las direcciones de las dependencias se leen con claridad.\"}}, \"metrics\": {\"asr_coverage\": 0.1818, \"unsupported_inference_rate\": 0.25}}",
      "l2_format_repaired": false,
      "l2_error": null,
      "l2_requirement_coverage": 0.875,
      "l2_requirement_coverage_percent": 87.5,
      "l2_requirement_coverage_status": "completed",
      "l2_requirement_coverage_error": null,
      "l2_requirement_coverage_version": "reqcov-main-responsibility-v1",
      "l2_requirement_count": 8,
      "l2_covered_requirement_count": 7,
      "l2_requirement_assessments_json": "[{\"req_id\": \"Indoor_Fitness_App-R001\", \"main_responsibility\": \"Present exercise plans in the app and let users assemble custom plans from standard videos.\", \"covered\": 1, \"evidence\": [\"compmobileui --> compadaptiveplan : Requests full plans, custom plan composition, and dynamic schedule updates.\", \"compadaptiveplan --> compsecuredataaccess : Persists and queries training plans and standard video exercise catalogs.\"], \"reason\": \"The mobile app requests plan views and custom plan composition, and the planning engine accesses the standard video catalog.\"}, {\"req_id\": \"Indoor_Fitness_App-R002\", \"main_responsibility\": \"Use mobile camera video for live skeleton-based posture scoring against standard movements, display the evaluation, and track training state and completion.\", \"covered\": 1, \"evidence\": [\"component \\\"Real-Time Computer Vision & Posture Scoring Engine\\\" as compposetracker\", \"compmobileui --> compposetracker : Initiates camera sessions and binds live workout evaluation visualization.\", \"compposetracker --> compadaptiveplan : Streams posture scores, fatigue signals, and completion states for dynamic set and rest adjustments.\"], \"reason\": \"The vision engine handles live posture scoring, the mobile app starts camera sessions and displays the evaluation, and the engine emits exercise state and completion signals.\"}, {\"req_id\": \"Indoor_Fitness_App-R003\", \"main_responsibility\": \"Create personalized training plans from user goals, condition, and restrictions, and adapt exercise, set, and rest plans using evaluation results and live exercise state.\", \"covered\": 1, \"evidence\": [\"component \\\"Adaptive Training & Recommendation Engine\\\" as compadaptiveplan\", \"compposetracker --> compadaptiveplan : Streams posture scores, fatigue signals, and completion states for dynamic set and rest adjustments.\", \"compmobileui --> compadaptiveplan : Requests full plans, custom plan composition, and dynamic schedule updates.\"], \"reason\": \"The recommendation engine owns training planning and receives live evaluation and exercise state signals for set and rest adjustments.\"}, {\"req_id\": \"Indoor_Fitness_App-R004\", \"main_responsibility\": \"Process training materials on the server to generate a shareable summary poster and a professional report with charts and explanations.\", \"covered\": 1, \"evidence\": [\"component \\\"Server-Side Reporting & Media Generation Service\\\" as compreportingservice\", \"compadaptiveplan --> compreportingservice : Transfers completed workout summaries and metric logs for server report and poster generation.\", \"compmobileui --> compreportingservice : Fetches generated posters and professional training charts for user viewing and sharing.\"], \"reason\": \"The server-side service receives workout materials and generates reports and posters that the app retrieves for viewing and sharing.\"}, {\"req_id\": \"Indoor_Fitness_App-R005\", \"main_responsibility\": \"Provide exercise history and monthly overviews, access to past training records, and management of personal information and exercise preferences.\", \"covered\": 1, \"evidence\": [\"component \\\"User Profile & Historical Records Service\\\" as compuserprofilehistory\", \"compmobileui --> compuserprofilehistory : Requests history views, monthly overviews, and updates to user preferences.\", \"compuserprofilehistory --> compsecuredataaccess : Performs parameterized database transactions for history logs and personal profile data.\"], \"reason\": \"The profile and records service supports history views, monthly overviews, and preference updates, with persistence for historical and personal profile data.\"}, {\"req_id\": \"Indoor_Fitness_App-R006\", \"main_responsibility\": \"Verify user identity and enforce distinct administrator and ordinary-user permissions for protected functions.\", \"covered\": 1, \"evidence\": [\"component \\\"Authentication & Authorization Service\\\" as compauthrbac\", \"compmobileui --> compauthrbac : Transfers user credentials and retrieves authorization tokens and role definitions.\", \"compauthrbac --> compsecuredataaccess : Queries credential records and role permissions securely without SQL injection vulnerability.\"], \"reason\": \"The authentication and authorization service handles credentials, authorization tokens, and role-specific permissions.\"}, {\"req_id\": \"Indoor_Fitness_App-R007\", \"main_responsibility\": \"Protect user data from leakage and prevent SQL injection at the data-access boundary.\", \"covered\": 0, \"evidence\": [\"component \\\"Secure Data Access & Persistence Boundary\\\" as compsecuredataaccess\", \"compuserprofilehistory --> compsecuredataaccess : Performs parameterized database transactions for history logs and personal profile data.\"], \"reason\": \"Parameterized transactions support SQL injection prevention. Protection against user data leakage has no identifiable mechanism or assigned responsibility in the view.\"}, {\"req_id\": \"Indoor_Fitness_App-R008\", \"main_responsibility\": \"Discover and connect to Android casting devices on the same LAN and cast the exercise interface in real time with responsive command and stream handling.\", \"covered\": 1, \"evidence\": [\"component \\\"LAN Discovery & Low-Latency Casting Service\\\" as compscreencast\", \"compmobileui --> compscreencast : Manages device discovery queries, connection handshakes, and casting control commands.\", \"compposetracker --> compscreencast : Streams real-time visual frames and score overlays to the network casting pipeline.\"], \"reason\": \"The casting service handles LAN discovery, connection handshakes, and control commands, and receives live exercise frames and score overlays.\"}]",
      "l2_requirement_coverage_raw_response": "{\n  \"requirement_assessments\": [\n    {\n      \"req_id\": \"Indoor_Fitness_App-R001\",\n      \"main_responsibility\": \"Present exercise plans in the app and let users assemble custom plans from standard videos.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"compmobileui --> compadaptiveplan : Requests full plans, custom plan composition, and dynamic schedule updates.\",\n        \"compadaptiveplan --> compsecuredataaccess : Persists and queries training plans and standard video exercise catalogs.\"\n      ],\n      \"reason\": \"The mobile app requests plan views and custom plan composition, and the planning engine accesses the standard video catalog.\"\n    },\n    {\n      \"req_id\": \"Indoor_Fitness_App-R002\",\n      \"main_responsibility\": \"Use mobile camera video for live skeleton-based posture scoring against standard movements, display the evaluation, and track training state and completion.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"Real-Time Computer Vision & Posture Scoring Engine\\\" as compposetracker\",\n        \"compmobileui --> compposetracker : Initiates camera sessions and binds live workout evaluation visualization.\",\n        \"compposetracker --> compadaptiveplan : Streams posture scores, fatigue signals, and completion states for dynamic set and rest adjustments.\"\n      ],\n      \"reason\": \"The vision engine handles live posture scoring, the mobile app starts camera sessions and displays the evaluation, and the engine emits exercise state and completion signals.\"\n    },\n    {\n      \"req_id\": \"Indoor_Fitness_App-R003\",\n      \"main_responsibility\": \"Create personalized training plans from user goals, condition, and restrictions, and adapt exercise, set, and rest plans using evaluation results and live exercise state.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"Adaptive Training & Recommendation Engine\\\" as compadaptiveplan\",\n        \"compposetracker --> compadaptiveplan : Streams posture scores, fatigue signals, and completion states for dynamic set and rest adjustments.\",\n        \"compmobileui --> compadaptiveplan : Requests full plans, custom plan composition, and dynamic schedule updates.\"\n      ],\n      \"reason\": \"The recommendation engine owns training planning and receives live evaluation and exercise state signals for set and rest adjustments.\"\n    },\n    {\n      \"req_id\": \"Indoor_Fitness_App-R004\",\n      \"main_responsibility\": \"Process training materials on the server to generate a shareable summary poster and a professional report with charts and explanations.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"Server-Side Reporting & Media Generation Service\\\" as compreportingservice\",\n        \"compadaptiveplan --> compreportingservice : Transfers completed workout summaries and metric logs for server report and poster generation.\",\n        \"compmobileui --> compreportingservice : Fetches generated posters and professional training charts for user viewing and sharing.\"\n      ],\n      \"reason\": \"The server-side service receives workout materials and generates reports and posters that the app retrieves for viewing and sharing.\"\n    },\n    {\n      \"req_id\": \"Indoor_Fitness_App-R005\",\n      \"main_responsibility\": \"Provide exercise history and monthly overviews, access to past training records, and management of personal information and exercise preferences.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"User Profile & Historical Records Service\\\" as compuserprofilehistory\",\n        \"compmobileui --> compuserprofilehistory : Requests history views, monthly overviews, and updates to user preferences.\",\n        \"compuserprofilehistory --> compsecuredataaccess : Performs parameterized database transactions for history logs and personal profile data.\"\n      ],\n      \"reason\": \"The profile and records service supports history views, monthly overviews, and preference updates, with persistence for historical and personal profile data.\"\n    },\n    {\n      \"req_id\": \"Indoor_Fitness_App-R006\",\n      \"main_responsibility\": \"Verify user identity and enforce distinct administrator and ordinary-user permissions for protected functions.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"Authentication & Authorization Service\\\" as compauthrbac\",\n        \"compmobileui --> compauthrbac : Transfers user credentials and retrieves authorization tokens and role definitions.\",\n        \"compauthrbac --> compsecuredataaccess : Queries credential records and role permissions securely without SQL injection vulnerability.\"\n      ],\n      \"reason\": \"The authentication and authorization service handles credentials, authorization tokens, and role-specific permissions.\"\n    },\n    {\n      \"req_id\": \"Indoor_Fitness_App-R007\",\n      \"main_responsibility\": \"Protect user data from leakage and prevent SQL injection at the data-access boundary.\",\n      \"covered\": 0,\n      \"evidence\": [\n        \"component \\\"Secure Data Access & Persistence Boundary\\\" as compsecuredataaccess\",\n        \"compuserprofilehistory --> compsecuredataaccess : Performs parameterized database transactions for history logs and personal profile data.\"\n      ],\n      \"reason\": \"Parameterized transactions support SQL injection prevention. Protection against user data leakage has no identifiable mechanism or assigned responsibility in the view.\"\n    },\n    {\n      \"req_id\": \"Indoor_Fitness_App-R008\",\n      \"main_responsibility\": \"Discover and connect to Android casting devices on the same LAN and cast the exercise interface in real time with responsive command and stream handling.\",\n      \"covered\": 1,\n      \"evidence\": [\n        \"component \\\"LAN Discovery & Low-Latency Casting Service\\\" as compscreencast\",\n        \"compmobileui --> compscreencast : Manages device discovery queries, connection handshakes, and casting control commands.\",\n        \"compposetracker --> compscreencast : Streams real-time visual frames and score overlays to the network casting pipeline.\"\n      ],\n      \"reason\": \"The casting service handles LAN discovery, connection handshakes, and control commands, and receives live exercise frames and score overlays.\"\n    }\n  ]\n}",
      "l2_input_signature": "63c490f754478c2d68a05da1664d5112105eb24bc9e8343d9f808644b6f6adf2",
      "judge_metadata": {
        "transport": "codex-cli",
        "auth": "chatgpt",
        "model": "gpt-6.2-sol",
        "reasoning_effort": "medium"
      }
    }
  },
  "hashes": {
    "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/R2ABench/Dataset/E-R2A/Python/Indoor_Fitness_App/req_final.jsonl": "ac99e68c8f77c134781009060e9b2a9b3c8baa173ce7cff8bce29da584589761",
    "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/R2ABench/Dataset/E-R2A/Python/Indoor_Fitness_App/AD/ad.puml": "526c2f74ce0ffa7759757f425290931450530cd1dce1e33647fd77d02371f717",
    "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/salidas_evaluacion/Python/Indoor_Fitness_App/3_modelo_validado.json": "5417c7d03e5eb62f624943b6ea93dd180135b8f2098b311a2300b52fe502e502",
    "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/salidas_evaluacion/Python/Indoor_Fitness_App/4_codigo_final.puml": "666ef595fb395d812ec3439e0ce2595644510674b179a9cc3f6fc741f1bf6f9a",
    "/home/aldo-pop/Documentos/Investigacion/TESIS/codigo/TesisM2T/R2ABench/Dataset/E-R2A/Python/Indoor_Fitness_App/checked_srs.md": "c4ab1bba5e0064c12c1151f3030953fb5f669e79ed37056f074690e5d48a584f"
  }
}
```


## Tabla comparativa

| # | Lenguaje | Proyecto | Estado operativo | \|R\| entrada | \|R_A\| | \|C\| | \|K\| | Cobertura(R_A) | Revisión estructural | Render SVG | Nodos GT | Relaciones GT | \|C\|/Nodos GT | \|K\|/Rel. GT |
|---:|---|---|---|---:|---:|---:|---:|---:|:---:|:---:|---:|---:|---:|---:|
| 1 | Python | Indoor_Fitness_App | F3 aceptado | 8 | 8 | 8 | 12 | 100.0 % | Conforme | — | 29 | 10 | 0.28 | 1.20 |
| | | **Promedio** | | 8 | 8 | 8 | 12 | 100.0 % | | | 29 | 10 | 0.28 | 1.20 |

## Evaluación R2ABench

L1 jerárquico usa proporciones de 0 a 1. Las cinco dimensiones de L2 usan escala de 1 a 5. ReqCov se informa en porcentaje.

| Proyecto | L1 | Precisión | Recall | F1 | L2 | Completitud | Fidelidad al SRS | Racionalidad | Trazabilidad | Legibilidad | ReqCov % |
|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|
| Python/Indoor_Fitness_App | passed | 0.000 | 0.000 | 0.000 | passed | 2 | 3 | 3 | 2 | 4 | 87.5 |

## Estadísticas descriptivas

| Métrica | n | Media | Mediana | Mín. | Máx. |
|---|---:|---:|---:|---:|---:|
| \|R_A\| (requisitos del modelo) | 1 | 8.0 | 8.0 | 8.0 | 8.0 |
| \|C\| (componentes generados) | 1 | 8.0 | 8.0 | 8.0 | 8.0 |
| \|K\| (conectores generados) | 1 | 12.0 | 12.0 | 12.0 | 12.0 |
| Cobertura(R_A) % | 1 | 100.0 | 100.0 | 100.0 | 100.0 |
| Nodos GT | 1 | 29.0 | 29.0 | 29.0 | 29.0 |
| Relaciones GT | 1 | 10.0 | 10.0 | 10.0 | 10.0 |
| \|C\| / Nodos GT | 1 | 0.28 | 0.28 | 0.28 | 0.28 |
| \|K\| / Relaciones GT | 1 | 1.20 | 1.20 | 1.20 | 1.20 |

## Desglose del Ground Truth (`AD/ad.puml`)

| Proyecto | `rectangle` | `component` | `database` | `package` | `node` | `interface` | **Nodos** | `-->` | `..>` | `--` | `..` | **Relaciones** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Indoor_Fitness_App | 25 | 0 | 0 | 4 | 0 | 0 | **29** | 2 | 2 | 6 | 0 | **10** |
| **Promedio** | 25.0 | 0.0 | 0.0 | 4.0 | 0.0 | 0.0 | 29.0 | 2.0 | 2.0 | 6.0 | 0.0 | 10.0 |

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
