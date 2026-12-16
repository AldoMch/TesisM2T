# asp

Vista compacta de presentación derivada del JSON validado de la evaluación con GPT-6.2-Sol. La figura conserva 16 componentes en 3 capas y 30 relaciones dirigidas.

![Diagrama compacto de asp](vista-compacta.svg)

## Responsabilidades y trazas declaradas

| Capa | Componente | Responsabilidad declarada | Requisitos curados |
| --- | --- | --- | --- |
| Aplicación | Cuentas y perfiles académicos | Gestionar el registro con información personal básica, el inicio de sesión con credenciales, el trámite de certificación y la edición del apodo, correo y afiliación institucional de los académicos. Mostrar sus datos básicos, logros académicos y redes de colaboración. | asp-R001, asp-R011 |
| Aplicación | Consulta y descubrimiento de literatura | Gestionar las búsquedas y sus turnos de conversación, exponer filtros y ordenamientos, registrar el comportamiento de búsqueda y presentar resultados, traducciones y recomendaciones personalizadas. | asp-R002, asp-R007, asp-R009, asp-R011 |
| Aplicación | Interacción académica | Gestionar comentarios en páginas de logros y publicarlos tras su revisión y aprobación. Permitir preguntas de usuarios regulares y académicos a los autores en páginas de literatura, seguimiento de académicos, anotaciones colaborativas y uso compartido de informes de análisis. Habilitar mensajes privados punto a punto tras verificar la identidad de ambos participantes y usar un canal cifrado. | asp-R003, asp-R008, asp-R011 |
| Aplicación | Gestión de logros académicos | Construir y actualizar clasificaciones multinivel de campos académicos. Verificar la asociación entre la identidad del solicitante y el logro reclamado, vincular los logros confirmados al académico y gestionar apelaciones con revisión preliminar del sistema, revisión de expertos y revisión final de la dirección. | asp-R004, asp-R011 |
| Aplicación | Gestión de instituciones de investigación | Gestionar las solicitudes de incorporación y creación de instituciones, su revisión por administradores institucionales o del sistema y la actualización del árbol de tres niveles de universidades, institutos y laboratorios. | asp-R005, asp-R011 |
| Aplicación | Revisión de integridad académica | Recibir borradores para su revisión y presentar los resultados de las comprobaciones de plagio y del filtrado mediante listas de bloqueo. | asp-R010, asp-R011 |
| Infraestructura | Adquisición y preparación de datos académicos | Recolectar periódicamente perfiles de académicos y literatura de bases de datos públicas mediante rastreadores web y API. Estandarizar, deduplicar y estructurar los datos recolectados y sincronizar a diario las actualizaciones incrementales de logros académicos. | asp-R006, asp-R011 |
| Infraestructura | Persistencia híbrida y respaldos | Persistir datos relacionales y no estructurados, incluidas las entradas bibliográficas y los registros de comportamiento de usuarios. Cifrar con AES-256 los datos sensibles de usuarios y logros académicos. Realizar respaldos completos diarios e incrementales cada hora y conservarlos durante 30 días. | asp-R008, asp-R009, asp-R011 |
| Infraestructura | Canal de mensajería privada | Transportar mensajes privados punto a punto por un canal de comunicación cifrado para las conversaciones habilitadas por la aplicación. | asp-R003, asp-R008, asp-R011 |
| Infraestructura | Ejecución de procesos periódicos | Proporcionar ejecución programada para la recolección periódica, la sincronización incremental diaria de logros, la generación periódica de análisis y los respaldos completos diarios e incrementales por hora. | asp-R006, asp-R009, asp-R011 |
| Soporte | Identidad y permisos | Validar credenciales, gestionar la verificación de identidad de ambos participantes en la mensajería y conceder permisos de académico solo tras la aprobación de la certificación por un administrador. | asp-R001, asp-R003, asp-R004, asp-R011 |
| Soporte | Búsqueda multilingüe de literatura | Recuperar literatura por palabras clave, disciplinas, instituciones y autores. Interpretar consultas en lenguaje natural con contexto de varios turnos, corrección semántica y correspondencia de términos entre idiomas. Devolver resultados multilingües y ofrecer traducción para literatura en chino, inglés, japonés y alemán. Filtrar y ordenar resultados por relevancia, número de citas o fecha de publicación. | asp-R002, asp-R011 |
| Soporte | Personalización y diversidad | Personalizar las recomendaciones de contenido y la presentación de literatura con datos del perfil de usuario. Detectar búsquedas repetidas en un mismo campo y recomendar investigadores prometedores de otras disciplinas cuando se activen las reglas de diversidad. | asp-R007, asp-R011 |
| Soporte | Control de acceso y divulgación académica | Evaluar solicitudes de acceso a logros inéditos según la autorización del administrador institucional y diferir durante tres meses la divulgación de información sensible, incluidas las clasificaciones de influencia. | asp-R008, asp-R011 |
| Soporte | Análisis de actividad e influencia académica | Generar periódicamente informes sobre temas de investigación emergentes y perfiles de influencia a partir de los datos académicos recopilados. Proporcionar los informes que se pueden compartir y aplicar las restricciones de divulgación al entregar resultados sensibles. | asp-R003, asp-R006, asp-R008, asp-R011 |
| Soporte | Detección de conductas académicas indebidas | Comprobar indicios de plagio en borradores mediante comparación con literatura de referencia y aplicar filtros basados en listas de bloqueo. | asp-R010, asp-R011 |

## Catálogo de requisitos

| Identificador curado | Requisito | Identificadores de origen en el SRS |
| --- | --- | --- |
| asp-R001 | The system shall allow users to register accounts with basic personal information and log in using account credentials; allow logged-in regular users to submit scholar certification information for administrator approval before receiving scholar permissions; allow scholars to edit their nickname, email address, and institutional affiliation; and display scholars' basic information, academic achievements, and cooperation networks. | Sin identificador de origen |
| asp-R002 | The system shall retrieve literature across dimensions including keywords, disciplines, institutions, and authors; support natural-language and multi-turn conversational search using semantic error correction and cross-language term mapping, with multilingual results and translation support for Chinese, English, Japanese, and German literature; and allow users to filter results and sort them by relevance, citation count, and publication time. | Sin identificador de origen |
| asp-R003 | The system shall support academic interaction through user comments on achievement pages that are publicly displayed after review and approval, questions from regular users and scholars to authors on literature detail pages, point-to-point private messaging after both participants pass two-way identity verification, following scholars, collaborative annotations, and sharing analysis reports. | Sin identificador de origen |
| asp-R004 | The system shall manage academic achievements through dynamically constructed multi-level academic field classifications, scholar claims with verification of the association between claimant identity and achievement and binding of confirmed achievements to scholars, and claim appeals handled through system preliminary review, expert review, and management final review. | Sin identificador de origen |
| asp-R005 | The system shall support applications to join or create research institutions, review by institutional or system administrators, and dynamic management of a three-level university, institute, and laboratory relationship tree. | Sin identificador de origen |
| asp-R006 | The system shall periodically collect scholar profiles and literature from public databases through web crawlers and APIs, standardize, deduplicate, and structure the collected data, synchronize incremental academic achievement updates daily, and periodically generate research hotspot analysis reports and influence profiles from the collected academic data. | Sin identificador de origen |
| asp-R007 | The system shall use user profiles to personalize content recommendations and literature presentation and recommend promising researchers from other disciplines when repeated same-field searches trigger diversity rules. | Sin identificador de origen |
| asp-R008 | The system shall protect access to and disclosure of academic data by requiring institutional administrator authorization to view unpublished achievements, delaying disclosure of sensitive information such as influence rankings for three months, protecting private messaging through an encrypted communication channel, and protecting sensitive user and academic achievement data using AES-256 encryption. | Sin identificador de origen |
| asp-R009 | The system shall provide persistent hybrid storage for relational and unstructured data, including literature entries and user behavior logs, with daily full backups and hourly incremental backups retained for 30 days. | Sin identificador de origen |
| asp-R010 | The system shall provide academic misconduct detection mechanisms including draft plagiarism checking and blacklist filtering. | Sin identificador de origen |
| asp-R011 | The system shall separate user-facing business logic in an application layer, shared academic services in a support layer called by the application layer, and underlying computing, data acquisition, and persistence in an infrastructure layer. | Sin identificador de origen |

## Relaciones

| Origen | Destino | Etiqueta del modelo |
| --- | --- | --- |
| Cuentas y perfiles académicos | Identidad y permisos | authentication_and_scholar_permissions |
| Cuentas y perfiles académicos | Control de acceso y divulgación académica | achievement_disclosure_check |
| Cuentas y perfiles académicos | Persistencia híbrida y respaldos | account_and_profile_repository |
| Consulta y descubrimiento de literatura | Búsqueda multilingüe de literatura | literature_search |
| Consulta y descubrimiento de literatura | Personalización y diversidad | personalization_request |
| Consulta y descubrimiento de literatura | Persistencia híbrida y respaldos | search_behavior_logging |
| Interacción académica | Identidad y permisos | participant_identity_verification |
| Interacción académica | Control de acceso y divulgación académica | academic_data_disclosure_check |
| Interacción académica | Análisis de actividad e influencia académica | shareable_report_retrieval |
| Interacción académica | Persistencia híbrida y respaldos | academic_interaction_repository |
| Interacción académica | Canal de mensajería privada | encrypted_private_message_delivery |
| Gestión de logros académicos | Identidad y permisos | claimant_identity_lookup |
| Gestión de logros académicos | Control de acceso y divulgación académica | unpublished_achievement_access_check |
| Gestión de logros académicos | Persistencia híbrida y respaldos | achievement_classification_claim_and_appeal_repository |
| Gestión de instituciones de investigación | Identidad y permisos | administrator_role_check |
| Gestión de instituciones de investigación | Persistencia híbrida y respaldos | institution_hierarchy_and_application_repository |
| Revisión de integridad académica | Detección de conductas académicas indebidas | misconduct_check |
| Identidad y permisos | Persistencia híbrida y respaldos | identity_and_permissions_repository |
| Búsqueda multilingüe de literatura | Control de acceso y divulgación académica | search_result_disclosure_check |
| Búsqueda multilingüe de literatura | Persistencia híbrida y respaldos | literature_and_classification_query |
| Personalización y diversidad | Control de acceso y divulgación académica | recommendation_disclosure_check |
| Personalización y diversidad | Persistencia híbrida y respaldos | profile_search_history_and_candidate_query |
| Control de acceso y divulgación académica | Persistencia híbrida y respaldos | authorization_and_disclosure_data_lookup |
| Análisis de actividad e influencia académica | Control de acceso y divulgación académica | analysis_disclosure_check |
| Análisis de actividad e influencia académica | Persistencia híbrida y respaldos | academic_data_read_and_analysis_storage |
| Detección de conductas académicas indebidas | Persistencia híbrida y respaldos | reference_literature_and_blacklist_lookup |
| Adquisición y preparación de datos académicos | Persistencia híbrida y respaldos | normalized_academic_data_write |
| Ejecución de procesos periódicos | Análisis de actividad e influencia académica | scheduled_analysis_trigger |
| Ejecución de procesos periódicos | Adquisición y preparación de datos académicos | scheduled_collection_and_sync_trigger |
| Ejecución de procesos periódicos | Persistencia híbrida y respaldos | scheduled_backup_trigger |
