# POCD

Vista compacta de presentación derivada del JSON validado de la evaluación con GPT-6.2-Sol. La figura conserva 20 componentes en 6 capas y 32 relaciones dirigidas.

![Diagrama compacto de POCD](vista-compacta.svg)

## Responsabilidades y trazas declaradas

| Capa | Componente | Responsabilidad declarada | Requisitos curados |
| --- | --- | --- | --- |
| Presentación | Interfaz de usuario | Presentar el registro y el inicio de sesión, las operaciones sobre archivos y su lista actualizada, la configuración de detección, el estado de las tareas asíncronas, los hallazgos, el historial y la exportación. Permitir elegir objetivos, mostrar sugerencias, solicitar reparaciones y consultar sus resultados o excepciones. Facilitar la navegación, búsqueda y descarga de material de ayuda. | POCD-R001, POCD-R002, POCD-R005, POCD-R006, POCD-R007, POCD-R008-A, POCD-R008-B, POCD-R009, POCD-R013 |
| Aplicación | Coordinador de detección asíncrona | Aceptar solicitudes de detección y devolver una referencia consultable sin esperar su finalización. Coordinar el análisis de entradas, el establecimiento de correspondencias y la ejecución de la detección en segundo plano. Registrar los resultados, exponer el estado y medir el tiempo total de detección para comprobar el límite de 30 minutos con bases de datos de miles de entidades. | POCD-R003, POCD-R004, POCD-R005, POCD-R007, POCD-R012, POCD-R013 |
| Negocio | Servicio de identidad y autorización | Registrar cuentas, autenticar el inicio de sesión y resolver decisiones de acceso a recursos protegidos según los roles de la cuenta. | POCD-R001 |
| Negocio | Servicio de archivos | Gestionar la carga, edición de metadatos, eliminación y descarga de archivos de diagramas de clases y bases de datos. Devolver el listado actualizado tras cada cambio y registrar las modificaciones en el historial. | POCD-R002, POCD-R007 |
| Negocio | Servicio de análisis de entradas | Interpretar diagramas StarUML MDJ y diseños o scripts MySQL, y analizar esquemas MySQL a partir de datos de conexión. Extraer entidades, atributos, claves, disparadores y relaciones según corresponda, normalizar los resultados y almacenarlos para el análisis posterior. | POCD-R003 |
| Negocio | Servicio de correspondencias | Establecer y conservar correspondencias de entidades, atributos y relaciones entre los modelos de diagramas de clases y de bases de datos para su uso en la detección. | POCD-R004 |
| Negocio | Servicio de configuración de detección | Gestionar la selección y personalización de reglas de detección y de exclusiones para clases y tablas, y suministrar la configuración guardada que se aplicará en cada ejecución. | POCD-R006 |
| Negocio | Motor de detección de inconsistencias | Comparar los modelos y sus correspondencias según las reglas y exclusiones configuradas. Usar índices de entidades, atributos y relaciones para reducir las búsquedas repetidas. Emitir hallazgos sobre nombres de campos, tipos de datos, correspondencias de atributo a columna y de clase a tabla, multiplicidades y tipos de relación, y relaciones faltantes o sobrantes. | POCD-R004, POCD-R005, POCD-R006, POCD-R013 |
| Negocio | Servicio de historial e informes | Conservar los registros de detección y modificación, suministrar sus detalles para consulta y generar informes de detección exportables. | POCD-R005, POCD-R007, POCD-R008-B |
| Negocio | Servicio de sugerencias de reparación | Generar sugerencias para diagramas de clases y bases de datos a partir de los hallazgos de detección y de los objetivos elegidos por el usuario. Entregar las sugerencias para su visualización y selección. | POCD-R008-A |
| Negocio | Servicio de ejecución de reparaciones | Ejecutar reparaciones de diagramas de clases y bases de datos tras la selección del usuario o una solicitud explícita. Ordenar las operaciones según sus dependencias antes de aplicarlas, conservar las operaciones y sus resultados, y comunicar las excepciones de ejecución. | POCD-R007, POCD-R008-B, POCD-R012 |
| Negocio | Catálogo de ayuda y ejemplos | Servir manuales y ejemplos de detección para navegación y búsqueda, y entregar archivos de ejemplo de diagramas de clases y bases de datos para descarga. | POCD-R009 |
| Datos | Repositorio de cuentas | Persistir y recuperar los datos de cuenta y los roles asignados. | POCD-R001 |
| Datos | Repositorio de archivos | Persistir el contenido y los metadatos de los archivos, y mantener el listado disponible para consulta. | POCD-R002 |
| Datos | Repositorio de modelos y correspondencias | Persistir y recuperar modelos normalizados y las correspondencias asociadas. Admitir la evolución del modelo de datos para incorporar nuevos tipos y estructuras. | POCD-R003, POCD-R004, POCD-R010 |
| Datos | Repositorio de configuraciones | Persistir y recuperar la selección y personalización de reglas y las exclusiones de clases y tablas. | POCD-R006 |
| Datos | Repositorio de historial y reparaciones | Persistir los registros de detección y modificación, los hallazgos y las operaciones y resultados de reparación. | POCD-R007, POCD-R008-B |
| Integración | API de aplicación e integración | Exponer contratos abiertos para la integración y extensión por terceros, enrutar solicitudes a módulos desarrollables y desplegables de forma independiente, y verificar el acceso a recursos protegidos. Proteger el tránsito de datos sensibles en los intercambios que gestiona y registrar las operaciones de entrada. | POCD-R001, POCD-R010, POCD-R011, POCD-R012 |
| Integración | Acceso a esquemas MySQL | Consultar metadatos de esquemas MySQL para el análisis a partir de la información de conexión. Aplicar las operaciones de reparación que correspondan cuando el objetivo sea una base de datos conectada y proteger los datos sensibles durante el tránsito. | POCD-R003, POCD-R008-B, POCD-R012 |
| Seguridad | Registro de auditoría | Registrar y conservar los eventos de operación y sus resultados para auditorías de seguridad, revisión retrospectiva y monitoreo. | POCD-R012 |

## Catálogo de requisitos

| Identificador curado | Requisito | Identificadores de origen en el SRS |
| --- | --- | --- |
| POCD-R001 | The system shall support account registration and login, persist account data, and enforce role-based authorization for protected resources. | AD-002, DR-001, FR-001, FR-002, NFR-008 |
| POCD-R002 | The system shall allow logged-in users to upload, modify the metadata of, delete, and download class-diagram and database files, persist the changes, and refresh the file list. | AD-002, DR-002, FR-003, FR-004, FR-005, FR-006 |
| POCD-R003 | The system shall parse StarUML MDJ class diagrams and MySQL database design files, scripts, or connection information, extract entities, attributes, keys, triggers, and relationships as applicable, and normalize and store the parsing results for downstream analysis. | C-003, C-004, C-006, DR-003, DR-004, DR-005, FR-013, FR-014, FR-015 |
| POCD-R004 | The system shall establish and retain matching relationships between class-diagram and database entities, attributes, and relationships for subsequent consistency detection. | AD-003, DR-008, FR-016 |
| POCD-R005 | The system shall detect and report inconsistencies between class diagrams and databases in field names, data types, attribute-to-column and class-to-table correspondences, relationship multiplicities and types, and missing or extra relationships. | AD-003, DR-009, FR-017, FR-018, FR-019, FR-020, FR-021, FR-022, FR-023 |
| POCD-R006 | The system shall allow logged-in users to select or customize inconsistency detection rules and detection exclusions for classes and database tables, and persist these configurations. | AD-002, DR-006, DR-007, FR-007, FR-008 |
| POCD-R007 | The system shall retain historical detection and modification records and allow logged-in users to view record details and export detection reports. | DR-011, FR-009, FR-010 |
| POCD-R008-A | The system shall generate and display class-diagram and database repair suggestions from inconsistency detection results and user-selected repair targets. | DR-010, FR-024, FR-026 |
| POCD-R008-B | The system shall execute class-diagram and database repairs after user selection or an explicit repair request, arrange dependent repair operations in the correct order, store repair operations and results, and report execution exceptions. | AD-004, DR-010, FR-025, FR-027 |
| POCD-R009 | The system shall provide browsable and searchable help manuals and detection examples, and allow users to download example class-diagram and database files. | DR-012, FR-011, FR-012 |
| POCD-R010 | The system shall support independent development and deployment of functional modules and allow its data model to accommodate future data types and structures. | NFR-011, NFR-013 |
| POCD-R011 | The system shall provide open APIs for integration with and extension by third-party applications. | NFR-012 |
| POCD-R012 | The system shall protect sensitive data in transit and record operation logs for security audits, retrospective review, and monitoring. | DR-013, NFR-007, NFR-009, NFR-010 |
| POCD-R013 | The system shall run inconsistency detection asynchronously so users can continue other work, and shall complete detection for a database containing thousands of entities within 30 minutes. | NFR-001, NFR-004 |

## Relaciones

| Origen | Destino | Etiqueta del modelo |
| --- | --- | --- |
| Interfaz de usuario | API de aplicación e integración | solicitudes_de_usuario |
| API de aplicación e integración | Servicio de identidad y autorización | registro_autenticacion_y_autorizacion |
| API de aplicación e integración | Servicio de archivos | gestion_de_archivos |
| API de aplicación e integración | Servicio de configuración de detección | gestion_de_reglas_y_exclusiones |
| API de aplicación e integración | Coordinador de detección asíncrona | solicitud_asincrona_y_consulta_de_estado |
| API de aplicación e integración | Servicio de historial e informes | consulta_de_historial_y_exportacion_de_informes |
| API de aplicación e integración | Servicio de sugerencias de reparación | seleccion_de_objetivos_y_consulta_de_sugerencias |
| API de aplicación e integración | Servicio de ejecución de reparaciones | envio_de_seleccion_o_solicitud_explicita_y_recepcion_de_resultados |
| API de aplicación e integración | Catálogo de ayuda y ejemplos | navegacion_busqueda_y_descarga_de_ejemplos |
| API de aplicación e integración | Registro de auditoría | registro_de_operaciones_de_entrada |
| Servicio de identidad y autorización | Repositorio de cuentas | persistencia_de_cuentas |
| Servicio de archivos | Repositorio de archivos | persistencia_y_consulta_de_archivos |
| Servicio de archivos | Servicio de historial e informes | registro_de_modificaciones_de_archivos |
| Servicio de análisis de entradas | Servicio de archivos | lectura_de_archivos_para_analisis |
| Servicio de análisis de entradas | Repositorio de modelos y correspondencias | persistencia_de_modelos_normalizados |
| Servicio de análisis de entradas | Acceso a esquemas MySQL | consulta_de_metadatos_mysql |
| Servicio de correspondencias | Repositorio de modelos y correspondencias | lectura_de_modelos_y_persistencia_de_correspondencias |
| Servicio de configuración de detección | Repositorio de configuraciones | persistencia_y_consulta_de_configuraciones |
| Coordinador de detección asíncrona | Servicio de análisis de entradas | solicitud_de_analisis_de_entradas |
| Coordinador de detección asíncrona | Servicio de correspondencias | solicitud_de_establecimiento_de_correspondencias |
| Coordinador de detección asíncrona | Motor de detección de inconsistencias | ejecucion_de_deteccion_en_segundo_plano |
| Coordinador de detección asíncrona | Servicio de historial e informes | registro_de_resultados_de_deteccion |
| Coordinador de detección asíncrona | Registro de auditoría | registro_de_ejecuciones_de_deteccion |
| Motor de detección de inconsistencias | Repositorio de modelos y correspondencias | lectura_de_modelos_y_correspondencias |
| Motor de detección de inconsistencias | Servicio de configuración de detección | consulta_de_reglas_y_exclusiones |
| Servicio de historial e informes | Repositorio de historial y reparaciones | persistencia_y_consulta_del_historial |
| Servicio de sugerencias de reparación | Servicio de historial e informes | consulta_de_hallazgos |
| Servicio de ejecución de reparaciones | Servicio de archivos | lectura_y_guardado_de_archivos_reparados |
| Servicio de ejecución de reparaciones | Servicio de historial e informes | registro_de_operaciones_y_resultados_de_reparacion |
| Servicio de ejecución de reparaciones | Servicio de sugerencias de reparación | consulta_de_sugerencias_seleccionadas |
| Servicio de ejecución de reparaciones | Acceso a esquemas MySQL | aplicacion_de_reparaciones_mysql |
| Servicio de ejecución de reparaciones | Registro de auditoría | registro_de_ejecuciones_y_excepciones_de_reparacion |
