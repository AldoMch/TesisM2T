# prompthub

Vista compacta de presentación derivada del JSON validado de la evaluación con GPT-6.2-Sol. La figura conserva 12 componentes en 3 capas y 15 relaciones dirigidas.

![Diagrama compacto de prompthub](vista-compacta.svg)

## Responsabilidades y trazas declaradas

| Capa | Componente | Responsabilidad declarada | Requisitos curados |
| --- | --- | --- | --- |
| Aplicación | Administración | Presentar las listas de usuarios y obras a administradores autenticados y canalizar sus operaciones de revisión de obras y moderación de comentarios y respuestas. | prompthub-R002, prompthub-R004, prompthub-R008 |
| Negocio | Cuentas y sesiones | Gestionar el registro, el inicio y cierre de sesión y el cambio y la recuperación de contraseña. Validar las transiciones del ciclo de credenciales, gestionar las sesiones de administradores y proporcionar la lista de cuentas a la administración. | prompthub-R001, prompthub-R002, prompthub-R010 |
| Negocio | Perfiles y actividad | Gestionar las páginas de perfil, el avatar, el nombre de usuario, las relaciones de seguimiento y el historial de navegación. Consultar las obras subidas para mostrarlas en el perfil correspondiente. | prompthub-R003 |
| Negocio | Obras y revisión | Gestionar el envío, la edición y la eliminación de obras, mantener su estado de revisión, registrar la aprobación o el rechazo por un administrador y emitir eventos de cambio de progreso. | prompthub-R002, prompthub-R003, prompthub-R004, prompthub-R008 |
| Negocio | Catálogo de obras | Permitir a visitantes y usuarios explorar las obras disponibles, buscar por palabras clave o etiquetas, ordenar y filtrar los resultados y consultar el detalle de cada obra. | prompthub-R005 |
| Negocio | Recomendaciones | Generar recomendaciones populares y personalizadas, gestionar la preferencia de personalización de cada usuario y respetarla al generar recomendaciones. | prompthub-R006 |
| Negocio | Favoritos y categorías | Agregar, listar, consultar y quitar favoritos. Crear, eliminar y renombrar categorías, modificar su visibilidad y aplicar esa visibilidad a las consultas de favoritos de otros usuarios. | prompthub-R007 |
| Negocio | Comentarios y respuestas | Gestionar comentarios y respuestas de usuarios, permitir que los administradores los consulten y eliminen y emitir eventos cuando se publiquen. | prompthub-R008 |
| Negocio | Notificaciones | Crear notificaciones a partir de eventos de comentarios, respuestas y cambios en el progreso de revisión. Proporcionar a la interfaz operaciones para consultar las notificaciones no leídas, marcarlas como leídas y eliminarlas. | prompthub-R008, prompthub-R009 |
| Seguridad | Control de acceso web | Exigir solicitudes web seguras, aplicar controles contra abusos en el servidor y verificar la identidad y el rol exigidos por cada operación protegida. | prompthub-R002, prompthub-R005, prompthub-R010 |
| Seguridad | Protección de datos sensibles | Aplicar el cifrado y la revalidación requeridos al gestionar datos sensibles de usuarios. | prompthub-R010 |
| Seguridad | Verificación de dependencias | Comprobar si las dependencias utilizadas por el sistema presentan vulnerabilidades conocidas. | prompthub-R010 |

## Catálogo de requisitos

| Identificador curado | Requisito | Identificadores de origen en el SRS |
| --- | --- | --- |
| prompthub-R001 | The system shall manage user account registration, login, logout, password change, and password recovery as one account-credential lifecycle with validation and state transitions. | DR-001, FR-001, FR-002, FR-003, FR-004, FR-005 |
| prompthub-R002 | The system shall support administrator login and logout and allow authenticated administrators to view user and artwork lists. | DR-002, FR-018, FR-019, FR-020, FR-021 |
| prompthub-R003 | The system shall support user profile pages, uploaded-work views, browsing history, and follow relationships, together with avatar and username maintenance. | DR-010, DR-011, FR-006, FR-007, FR-008, FR-011, FR-012, FR-013, FR-014, FR-015, FR-016, FR-017 |
| prompthub-R004 | The system shall manage user artwork submission, editing, deletion, review-progress tracking, and the administrator approval/rejection workflow for uploaded artworks. | DR-003, DR-004, FR-022, FR-027, FR-028, FR-029, FR-032 |
| prompthub-R005 | The system shall provide artwork browsing, keyword/tag search, sorting/filtering, and detail retrieval for visitors and users. | DR-005, FR-030, FR-031 |
| prompthub-R006 | The system shall provide popular recommendation, personalized recommendation, and a user-controlled switch to disable personalized recommendation. | DR-012, FR-047, FR-048, FR-049 |
| prompthub-R007 | The system shall manage favorites and favorite categories, including adding, viewing, querying, canceling favorites, creating public or private categories, deleting, renaming, changing visibility, and viewing another user's visible favorites. | DR-008, DR-009, FR-009, FR-010, FR-033, FR-034, FR-035, FR-036, FR-037, FR-038, FR-039, FR-040, FR-041, FR-042 |
| prompthub-R008 | The system shall support user comments and replies, administrator viewing and deletion of comments and replies, and event-driven notification creation when comments, replies, or review-progress changes occur. | DR-006, DR-007, DR-013, FR-023, FR-024, FR-025, FR-026, FR-043, FR-044, FR-045, FR-046, FR-050 |
| prompthub-R009 | The system shall support reading unread notifications, marking notifications as read, and deleting notifications in the notification interface. | DR-013, FR-051, FR-052 |
| prompthub-R010 | The system shall enforce secure web requests, authenticated operations, server-side anti-abuse protections, vulnerability checks for dependencies, and encryption/revalidation of sensitive user data. | DR-015, NFR-009, NFR-010, NFR-011, NFR-012, NFR-013 |

## Relaciones

| Origen | Destino | Etiqueta del modelo |
| --- | --- | --- |
| Control de acceso web | Cuentas y sesiones | validacion_de_sesion_y_rol |
| Control de acceso web | Administración | acceso_administrativo_autorizado |
| Control de acceso web | Catálogo de obras | acceso_al_catalogo |
| Cuentas y sesiones | Protección de datos sensibles | proteccion_de_datos_sensibles_de_cuenta |
| Administración | Cuentas y sesiones | consulta_administrativa_de_usuarios |
| Administración | Obras y revisión | consulta_y_revision_administrativa_de_obras |
| Administración | Comentarios y respuestas | consulta_y_moderacion_administrativa |
| Perfiles y actividad | Obras y revisión | consulta_de_obras_subidas_por_usuario |
| Obras y revisión | Notificaciones | evento_de_cambio_de_progreso_de_revision |
| Catálogo de obras | Perfiles y actividad | registro_de_navegacion_del_usuario |
| Catálogo de obras | Obras y revisión | consulta_de_obras_disponibles |
| Recomendaciones | Perfiles y actividad | consulta_de_historial_con_personalizacion_habilitada |
| Recomendaciones | Catálogo de obras | consulta_de_obras_recomendables |
| Favoritos y categorías | Catálogo de obras | consulta_de_obras_favoritas |
| Comentarios y respuestas | Notificaciones | evento_de_publicacion_de_comentario_o_respuesta |
