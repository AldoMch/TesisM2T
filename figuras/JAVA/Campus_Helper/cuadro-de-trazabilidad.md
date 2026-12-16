# Campus_Helper

Vista compacta de presentación derivada del JSON validado de la evaluación con GPT-6.2-Sol. La figura conserva 13 componentes en 6 capas y 24 relaciones dirigidas.

![Diagrama compacto de Campus_Helper](vista-compacta.svg)

## Responsabilidades y trazas declaradas

| Capa | Componente | Responsabilidad declarada | Requisitos curados |
| --- | --- | --- | --- |
| Presentación | Miniprograma de WeChat | Presentar las funciones del catálogo, pedidos, centro personal y administración mediante un estilo visual uniforme, accesos fáciles de encontrar, navegación y ayuda contextual. Operar en Android 5.0 o posterior con WeChat 8.0 o posterior. | Campus_Helper-R001, Campus_Helper-R002, Campus_Helper-R003, Campus_Helper-R004, Campus_Helper-R005, Campus_Helper-R006, Campus_Helper-R014, Campus_Helper-R015 |
| Aplicación | Entrada y despacho de solicitudes | Validar parámetros en el servidor, distinguir actividad humana y automatizada, detectar comportamiento malicioso y exigir la autorización correspondiente antes de despachar las solicitudes. Mantener contratos y puntos de extensión para el despacho, acotar los tiempos de espera por módulo y contener sus fallos para que las rutas independientes sigan disponibles. | Campus_Helper-R008, Campus_Helper-R009, Campus_Helper-R010, Campus_Helper-R011, Campus_Helper-R012-A, Campus_Helper-R013, Campus_Helper-R015 |
| Negocio | Catálogo de productos | Servir a invitados y usuarios registrados la exploración de productos por popularidad y categoría y la vista de detalle. | Campus_Helper-R001 |
| Negocio | Servicio de pedidos | Crear pedidos de usuarios autenticados, validar entradas y estados, permitir modificar observaciones antes de la entrega o finalización, confirmar pedidos recibidos que permanezcan incompletos y cancelar pedidos antes de la entrega. Solicitar la persistencia de cada pedido y de sus cambios de estado de forma consistente. | Campus_Helper-R002, Campus_Helper-R008, Campus_Helper-R012-A |
| Negocio | Centro personal | Consultar los productos favoritos y el historial de pedidos y limitar ambas consultas al usuario autenticado. | Campus_Helper-R003, Campus_Helper-R008, Campus_Helper-R010 |
| Negocio | Gestión administrativa de productos | Ofrecer a administradores la vista del estado general de los productos, la inspección de detalles, la búsqueda, la modificación y la eliminación. Registrar las operaciones mediante el servicio de auditoría. | Campus_Helper-R004, Campus_Helper-R007, Campus_Helper-R011 |
| Negocio | Gestión administrativa de pedidos | Ofrecer a administradores el listado, la consulta de detalle y la modificación de pedidos. Registrar las operaciones mediante el servicio de auditoría. | Campus_Helper-R005, Campus_Helper-R007 |
| Negocio | Gestión administrativa de usuarios | Ofrecer a administradores el listado, la consulta de detalle y la modificación de usuarios con acceso restringido a su información. Registrar las operaciones mediante el servicio de auditoría. | Campus_Helper-R006, Campus_Helper-R007, Campus_Helper-R010 |
| Negocio | Auditoría administrativa | Recibir y conservar registros de las operaciones administrativas del servidor y recuperar los registros mediante consultas que combinan múltiples condiciones de búsqueda. | Campus_Helper-R007 |
| Datos | Acceso y persistencia de datos | Proporcionar interfaces de acceso y almacenamiento para productos, favoritos, pedidos, usuarios y registros de auditoría. Restringir las lecturas y escrituras al alcance autorizado, revisar los datos antes o durante la persistencia, usar consultas parametrizadas para proteger contra la inyección SQL y optimizar la búsqueda por número o nombre mediante índices adecuados. | Campus_Helper-R001, Campus_Helper-R002, Campus_Helper-R003, Campus_Helper-R004, Campus_Helper-R005, Campus_Helper-R006, Campus_Helper-R007, Campus_Helper-R008, Campus_Helper-R009, Campus_Helper-R010, Campus_Helper-R011, Campus_Helper-R013 |
| Seguridad | Identidad y permisos | Autenticar usuarios y resolver permisos para invitados, usuarios registrados que participan como compradores o vendedores y administradores. Comprobar los permisos de administración y establecer la identidad con la que se acota el acceso a datos personales. | Campus_Helper-R004, Campus_Helper-R005, Campus_Helper-R006, Campus_Helper-R008, Campus_Helper-R010 |
| Operaciones | Observabilidad operativa | Recopilar y correlacionar métricas y registros de recursos del servidor, tiempos de respuesta, tasas de solicitudes, códigos de error, actividad de base de datos, middleware y almacenamiento para localizar fallos. Medir el cumplimiento del 95 % dentro de 1,5 segundos en periodos normales y 4 segundos en periodos de alta demanda, y verificar el límite de 3 segundos para búsquedas por número o nombre fuera de picos. | Campus_Helper-R011, Campus_Helper-R012-B |
| Operaciones | Recuperación de servicios | Usar diagnósticos de ejecución para localizar módulos afectados y coordinar su reinicio, reversión o actualización de emergencia, manteniendo disponibles los módulos independientes. | Campus_Helper-R012-A, Campus_Helper-R012-B, Campus_Helper-R013 |

## Catálogo de requisitos

| Identificador curado | Requisito | Identificadores de origen en el SRS |
| --- | --- | --- |
| Campus_Helper-R001 | The system shall support product discovery through popularity-ranked browsing, category browsing, and access to product detail pages for guests and registered users. | AD-002, AD-003, DR-002, DR-003, FR-001, FR-002 |
| Campus_Helper-R002 | The system shall allow logged-in users to create orders, modify remarks before delivery or completion, confirm received but incomplete orders, and cancel orders before delivery, validating input and persisting order records and status changes. | DR-004, FR-003, FR-004, FR-005, FR-006 |
| Campus_Helper-R003 | The system shall provide a personal center where logged-in users can view their favorited products and their own order history. | DR-005, FR-007, FR-008 |
| Campus_Helper-R004 | The system shall provide administrator-only product management for overall product status viewing, product detail inspection, search, modification, and deletion. | AD-004, DR-002, DR-003, FR-009, FR-010, FR-011, FR-012 |
| Campus_Helper-R005 | The system shall provide administrator-only order management, including list, detail, and modification operations for orders. | AD-004, DR-004, FR-013, FR-014, FR-015 |
| Campus_Helper-R006 | The system shall provide administrator-only user management, including list, detail, and modification operations for users. | AD-004, DR-001, FR-016, FR-017, FR-018 |
| Campus_Helper-R007 | The system shall record administrator backend management operations and support retrieving the operation logs using multiple search conditions. | DR-006 |
| Campus_Helper-R008 | The system shall authenticate users and enforce permissions that distinguish guests, registered users, and administrators, with registered users participating as customers or sellers. | AD-004, DR-001, NFR-003 |
| Campus_Helper-R009 | The system shall distinguish human and automated activity, identify malicious behavior, validate input parameters on the server side, and provide protection against SQL injection. | NFR-001, NFR-002 |
| Campus_Helper-R010 | The system shall protect user privacy and personalized information and ensure data stored in the database is reviewed before or during persistence, with unauthorized access blocked. | DR-008, NFR-004 |
| Campus_Helper-R011 | The system shall respond within 1.5 seconds during normal periods and within 4 seconds during peak periods in at least 95% of cases, and shall return off-peak searches by specific number or name within 3 seconds. | NFR-006, NFR-007 |
| Campus_Helper-R012-A | The system shall detect invalid input, keep unaffected modules available when a module fails, and support service restart, rollback, and emergency updates for fault recovery. | NFR-013, NFR-020 |
| Campus_Helper-R012-B | The system shall collect runtime metrics and logs for fault localization, covering server resources, service response times, request rates, error codes, database activity, middleware, and storage. | DR-007, NFR-019 |
| Campus_Helper-R013 | The system shall maintain decoupled module boundaries and provide extension points for future upgrades. | NFR-014, NFR-016 |
| Campus_Helper-R014 | The system shall provide a coherent and discoverable user interaction structure, including a unified visual style, easy-to-find function entry points, and help or navigation mechanisms that support user self-learning and efficient operation. | NFR-009, NFR-010, NFR-011, NFR-012 |
| Campus_Helper-R015 | The platform shall provide its services as a WeChat Mini Program and support the specified client environment of Android 5.0 or later with WeChat 8.0 or later. | AD-001, C-001, C-002, C-003 |

## Relaciones

| Origen | Destino | Etiqueta del modelo |
| --- | --- | --- |
| Miniprograma de WeChat | Entrada y despacho de solicitudes | service_request |
| Entrada y despacho de solicitudes | Identidad y permisos | authentication_and_authorization |
| Entrada y despacho de solicitudes | Catálogo de productos | product_discovery_request |
| Entrada y despacho de solicitudes | Servicio de pedidos | authenticated_order_request |
| Entrada y despacho de solicitudes | Centro personal | authenticated_personal_center_request |
| Entrada y despacho de solicitudes | Gestión administrativa de productos | authorized_product_management_request |
| Entrada y despacho de solicitudes | Gestión administrativa de pedidos | authorized_order_management_request |
| Entrada y despacho de solicitudes | Gestión administrativa de usuarios | authorized_user_management_request |
| Entrada y despacho de solicitudes | Auditoría administrativa | authorized_audit_search |
| Entrada y despacho de solicitudes | Observabilidad operativa | request_metrics_and_error_logs |
| Identidad y permisos | Acceso y persistencia de datos | identity_and_permission_lookup |
| Catálogo de productos | Acceso y persistencia de datos | product_catalog_query |
| Servicio de pedidos | Acceso y persistencia de datos | order_persistence |
| Centro personal | Acceso y persistencia de datos | user_scoped_favorites_and_order_query |
| Gestión administrativa de productos | Auditoría administrativa | admin_operation_recording |
| Gestión administrativa de productos | Acceso y persistencia de datos | product_administration_data_access |
| Gestión administrativa de pedidos | Auditoría administrativa | admin_operation_recording |
| Gestión administrativa de pedidos | Acceso y persistencia de datos | order_administration_data_access |
| Gestión administrativa de usuarios | Auditoría administrativa | admin_operation_recording |
| Gestión administrativa de usuarios | Acceso y persistencia de datos | user_administration_data_access |
| Auditoría administrativa | Acceso y persistencia de datos | audit_log_persistence_and_search |
| Acceso y persistencia de datos | Observabilidad operativa | database_and_storage_telemetry |
| Recuperación de servicios | Entrada y despacho de solicitudes | module_availability_coordination |
| Recuperación de servicios | Observabilidad operativa | fault_diagnostics_query |
