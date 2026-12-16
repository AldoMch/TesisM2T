# TextAnnotationSystem

Vista compacta de presentación derivada del JSON validado de la evaluación con GPT-6.2-Sol. La figura conserva 15 componentes en 5 capas y 35 relaciones dirigidas.

![Diagrama compacto de TextAnnotationSystem](vista-compacta.svg)

## Responsabilidades y trazas declaradas

| Capa | Componente | Responsabilidad declarada | Requisitos curados |
| --- | --- | --- | --- |
| Presentación | Cliente web | Presentar páginas de registro, inicio de sesión, gestión del perfil, minería, carga de documentos, visualización de resultados, creación y gestión de proyectos y ejecución de tareas. Enviar solicitudes asíncronas a los servicios y restaurar el estado de la interfaz al retomar un contexto autorizado. | TextAnnotationSystem-R001-B, TextAnnotationSystem-R006, TextAnnotationSystem-R007-B |
| Negocio | Servicio de anotaciones | Permitir que los anotadores creen, visualicen, modifiquen y eliminen marcas. Conservar contenido, observaciones, etiquetas, ubicaciones, desplazamientos, autores y marcas temporales, y devolver o exportar los resultados para flujos de minería. | TextAnnotationSystem-R002-A, TextAnnotationSystem-R004, TextAnnotationSystem-R007-A |
| Negocio | Servicio de documentos de anotación | Cargar, eliminar, visualizar y consultar documentos de anotación por proyecto, mantener sus metadatos y referencias de archivo y servir la descarga de los archivos referenciados. | TextAnnotationSystem-R003-A, TextAnnotationSystem-R007-A |
| Negocio | Servicio de identidad y contexto | Registrar cuentas, autenticar usuarios, iniciar y cerrar sesiones y permitir la consulta de información personal. Validar el acceso como administrador de anotación, anotador o investigador, y guardar y recuperar el estado pertinente al cambiar entre contextos autorizados de rol y tarea. | TextAnnotationSystem-R001-A, TextAnnotationSystem-R001-B, TextAnnotationSystem-R007-A |
| Negocio | Servicio de minería de texto | Permitir que los investigadores seleccionen modelos preestablecidos, modelos compartidos por la comunidad o interfaces de terceros. Coordinar la preparación del documento, invocar el flujo seleccionado y devolver párrafos localizados, entidades reconocidas y la demás información clave solicitada. | TextAnnotationSystem-R002-A, TextAnnotationSystem-R004, TextAnnotationSystem-R005-A, TextAnnotationSystem-R005-B, TextAnnotationSystem-R010 |
| Negocio | Servicio de configuración de anotación y extracción | Permitir que los administradores definan y mantengan preajustes, reglas y plantillas para anotar y extraer párrafos y entidades, y entregar la configuración aplicable a cada flujo. | TextAnnotationSystem-R002-A |
| Negocio | Servicio de proyectos | Permitir que los administradores creen, actualicen, listen y consulten proyectos de anotación, y que incorporen, retiren y consulten a los anotadores asignados a cada proyecto. | TextAnnotationSystem-R002-B, TextAnnotationSystem-R007-A |
| Negocio | Servicio de etiquetas | Crear, editar, eliminar y consultar etiquetas de anotación, y resolver las consultas de etiquetas asociadas con tareas o documentos. | TextAnnotationSystem-R003-B |
| Negocio | Servicio de tareas | Permitir que los administradores asignen tareas, mostrar listas y detalles de tareas incluidas las propias, permitir que los anotadores marquen sus tareas asignadas como completadas y proporcionar estadísticas por tarea. | TextAnnotationSystem-R003-C, TextAnnotationSystem-R007-A |
| Procesamiento | Servicio de conversión de documentos | Aceptar documentos cargados para minería, programar y ejecutar de forma asíncrona las conversiones necesarias a representaciones compatibles y conservar las referencias PDF, HTML y TXT cuando se realice la conversión. | TextAnnotationSystem-R005-A, TextAnnotationSystem-R007-A |
| Procesamiento | Integración y ejecución de modelos | Resolver e invocar modelos preestablecidos, modelos compartidos por la comunidad e interfaces de terceros mediante un contrato extensible. Ejecutar la extracción con aprendizaje de pocos ejemplos cuando escaseen las anotaciones y devolver los resultados al servicio de minería. | TextAnnotationSystem-R005-B, TextAnnotationSystem-R007-C, TextAnnotationSystem-R010 |
| Datos | Caché de consultas | Reutilizar resultados de consultas frecuentes para agilizar el acceso, distinguir los contextos de acceso pertinentes e invalidar las entradas cuando cambien los datos de origen. | TextAnnotationSystem-R007-B |
| Datos | Almacén de archivos | Guardar y recuperar el contenido no estructurado de los documentos y sus representaciones convertidas mediante referencias que los vinculen con los registros indexados. Eliminar los archivos de anotación cuando corresponda. | TextAnnotationSystem-R003-A, TextAnnotationSystem-R005-A, TextAnnotationSystem-R007-A |
| Datos | Repositorio de registros e índices | Persistir registros estructurados de usuarios, proyectos, tareas y anotaciones, junto con configuraciones, etiquetas, metadatos de documentos y referencias de conversión. Mantener los índices que relacionan los registros con sus archivos. | TextAnnotationSystem-R002-A, TextAnnotationSystem-R003-A, TextAnnotationSystem-R003-B, TextAnnotationSystem-R004, TextAnnotationSystem-R005-A, TextAnnotationSystem-R007-A |
| Operaciones | Configuración de ejecución y despliegue | Definir dependencias, parámetros y condiciones de ejecución reproducibles para los servicios. Mantener configuraciones portables entre entornos y permitir el despliegue y escalado independiente de los servicios de minería y conversión. | TextAnnotationSystem-R007-C |

## Catálogo de requisitos

| Identificador curado | Requisito | Identificadores de origen en el SRS |
| --- | --- | --- |
| TextAnnotationSystem-R001-A | The system shall support account registration, authentication, login, logout, and personal information viewing. | FR-003, FR-004 |
| TextAnnotationSystem-R001-B | The system shall support system annotation administrators, data annotators, and researchers, and allow users to switch among authorized role and task contexts without losing the relevant workflow context. | DR-002, FR-001, FR-002, NFR-005 |
| TextAnnotationSystem-R002-A | The system shall allow administrators to define and maintain configurable presets, rules, and templates for paragraph and entity annotation and extraction. | DR-010, FR-005, NFR-001 |
| TextAnnotationSystem-R002-B | The system shall allow administrators to create, update, list, and query annotation projects and add, remove, or query annotators assigned to each project. | DR-003, DR-006, FR-006, FR-007 |
| TextAnnotationSystem-R003-A | The system shall support uploading, deleting, viewing, and querying annotation documents by project, retain document metadata and file references, and allow users to download referenced files. | DIF-003, DR-004, DR-005, FR-008, FR-009 |
| TextAnnotationSystem-R003-B | The system shall support creating, editing, deleting, and querying annotation tags and querying tags associated with tasks or documents. | DR-007, FR-010 |
| TextAnnotationSystem-R003-C | The system shall allow administrators to assign annotation tasks, allow users to view task lists and details including their own tasks, allow annotators to mark assigned tasks as complete, and provide task-level statistics. | DR-008, FR-011, FR-012, FR-013 |
| TextAnnotationSystem-R004 | The system shall allow annotators to create, view, modify, and delete annotation marks, persist results with content, remarks, tags, locations, offsets, creators, and timestamps, and return or export the results for downstream mining workflows. | AD-001, DIO-003, DR-009, FR-014, FR-015, FR-016 |
| TextAnnotationSystem-R005-A | The mining subsystem shall accept uploaded documents, convert them automatically into supported representations as needed, retain PDF, HTML, and TXT references where conversion is performed, and process conversion tasks asynchronously. | DIF-001, DIO-001, DIO-002, FR-017, FR-018, NFR-009 |
| TextAnnotationSystem-R005-B | The mining subsystem shall allow researchers to select preset models, community-shared models, or third-party model interfaces, invoke the selected model workflow, and return located paragraphs, recognized entities, and other requested key information from documents. | API-002, API-003, DIO-004, FR-019, FR-020, FR-021 |
| TextAnnotationSystem-R006 | The system shall provide web pages for registration/login, profile management, mining, upload, result display, project creation/management, and task execution. | FR-023, NFR-007, UI-001, UI-002, UI-003, UI-004 |
| TextAnnotationSystem-R007-A | The system shall persist structured user, project, task, and annotation records and unstructured document contents, and maintain indexes and references linking records to their stored files. | AD-003, DIF-003, DSR-001, DSR-002 |
| TextAnnotationSystem-R007-B | The web client shall interact asynchronously with backend services, and the system shall cache data to improve access responsiveness. | COM-001, DSR-003, NFR-003 |
| TextAnnotationSystem-R007-C | The system shall support service extension and deployment scaling and preserve runtime environment consistency and deployment portability. | NFR-004, NFR-006 |
| TextAnnotationSystem-R010 | The mining workflow shall support few-shot learning for information extraction when annotated examples are scarce. | FR-022 |

## Relaciones

| Origen | Destino | Etiqueta del modelo |
| --- | --- | --- |
| Servicio de anotaciones | Servicio de identidad y contexto | validacion_de_rol_y_contexto_de_tarea |
| Servicio de anotaciones | Servicio de configuración de anotación y extracción | consulta_de_reglas_y_plantillas_de_anotacion |
| Servicio de anotaciones | Repositorio de registros e índices | persistencia_de_marcas_y_ubicaciones |
| Servicio de anotaciones | Servicio de etiquetas | consulta_de_etiquetas_aplicables |
| Servicio de conversión de documentos | Almacén de archivos | lectura_de_originales_y_escritura_de_representaciones |
| Servicio de conversión de documentos | Repositorio de registros e índices | persistencia_de_referencias_de_conversion |
| Configuración de ejecución y despliegue | Servicio de conversión de documentos | configuracion_de_ejecucion_y_escalado |
| Configuración de ejecución y despliegue | Servicio de minería de texto | configuracion_de_ejecucion_y_escalado |
| Servicio de documentos de anotación | Almacén de archivos | almacenamiento_y_recuperacion_de_documentos |
| Servicio de documentos de anotación | Servicio de proyectos | consulta_de_proyecto |
| Servicio de documentos de anotación | Repositorio de registros e índices | persistencia_de_metadatos_y_referencias |
| Servicio de identidad y contexto | Repositorio de registros e índices | persistencia_de_cuentas_y_contextos |
| Servicio de minería de texto | Servicio de anotaciones | recuperacion_de_resultados_anotados_y_ejemplos |
| Servicio de minería de texto | Servicio de conversión de documentos | solicitud_asincrona_de_conversion_y_consulta_de_referencias |
| Servicio de minería de texto | Servicio de identidad y contexto | validacion_de_rol_investigador |
| Servicio de minería de texto | Integración y ejecución de modelos | seleccion_e_invocacion_de_modelo |
| Servicio de minería de texto | Servicio de configuración de anotación y extracción | consulta_de_preajustes_y_reglas_de_extraccion |
| Integración y ejecución de modelos | Almacén de archivos | lectura_de_representacion_para_extraccion |
| Servicio de configuración de anotación y extracción | Servicio de identidad y contexto | validacion_de_rol_administrador |
| Servicio de configuración de anotación y extracción | Repositorio de registros e índices | persistencia_de_configuracion |
| Servicio de proyectos | Servicio de identidad y contexto | validacion_de_rol_administrador |
| Servicio de proyectos | Repositorio de registros e índices | persistencia_de_proyectos_y_asignaciones |
| Repositorio de registros e índices | Caché de consultas | lectura_en_cache_e_invalidacion_por_actualizacion |
| Servicio de etiquetas | Repositorio de registros e índices | persistencia_de_etiquetas_y_consulta_de_asociaciones |
| Servicio de tareas | Servicio de identidad y contexto | validacion_de_rol_y_contexto_de_tarea |
| Servicio de tareas | Servicio de proyectos | consulta_de_anotadores_del_proyecto |
| Servicio de tareas | Repositorio de registros e índices | persistencia_de_tareas_y_consulta_de_estadisticas |
| Cliente web | Servicio de anotaciones | solicitud_asincrona_de_anotaciones |
| Cliente web | Servicio de documentos de anotación | solicitud_asincrona_de_documentos |
| Cliente web | Servicio de identidad y contexto | solicitud_asincrona_de_cuenta_y_contexto |
| Cliente web | Servicio de minería de texto | solicitud_asincrona_de_carga_extraccion_y_resultados |
| Cliente web | Servicio de configuración de anotación y extracción | solicitud_asincrona_de_configuracion |
| Cliente web | Servicio de proyectos | solicitud_asincrona_de_proyectos |
| Cliente web | Servicio de etiquetas | solicitud_asincrona_de_etiquetas |
| Cliente web | Servicio de tareas | solicitud_asincrona_de_tareas |
