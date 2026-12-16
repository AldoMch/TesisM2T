# AI-DrivenTextAdventureGame

Vista compacta de presentación basada en el modelo JSON validado de la evaluación ampliada. La figura conserva los 18 componentes, sus siete agrupaciones y las 45 relaciones dirigidas. El cuadro traslada fuera del diagrama las responsabilidades y las trazas declaradas. Las etiquetas de las relaciones se enumeran al final para mantener legible la figura.

![Diagrama compacto de AI-DrivenTextAdventureGame](vista-compacta.svg)

## Responsabilidades y trazas

| Capa | Componente | Responsabilidad declarada | Requisitos curados |
|---|---|---|---|
| Presentación | Cliente de comunidad y juego | Presentar las funciones comunitarias, administrativas y de juego en los dispositivos y versiones de sistema operativo compatibles. Adaptar la interfaz al tamaño y a la resolución de pantalla e informar oportunamente del progreso, resultado o fallo de cada operación. | AI-DrivenTextAdventureGame-R001, AI-DrivenTextAdventureGame-R004-A, AI-DrivenTextAdventureGame-R004-B, AI-DrivenTextAdventureGame-R009, AI-DrivenTextAdventureGame-R012, AI-DrivenTextAdventureGame-R013 |
| Aplicación | Administración de cuentas | Permitir a administradores autorizados consultar la lista de usuarios, suspender cuentas por infracciones y restablecer cuentas suspendidas. Aplicar los cambios de estado a través del módulo de identidad. | AI-DrivenTextAdventureGame-R004-A, AI-DrivenTextAdventureGame-R011 |
| Aplicación | Gestión de partidas guardadas | Crear, consultar, eliminar y compartir partidas guardadas, y recuperar el estado para continuar una partida. Verificar la integridad de los datos al recuperarlos y antes de reanudar o compartir una partida. Dar prioridad a la nube y usar el almacenamiento temporal local cuando la nube no esté disponible. | AI-DrivenTextAdventureGame-R008, AI-DrivenTextAdventureGame-R010 |
| Aplicación | Historial de navegación | Registrar las visitas a contenido comunitario en el historial personal y permitir que cada usuario consulte y vea su propio historial. | AI-DrivenTextAdventureGame-R002-B |
| Aplicación | Identidad y sesiones | Registrar cuentas comunitarias, gestionar cambios y recuperación de contraseña, iniciar y cerrar sesiones de usuarios y administradores, verificar la identidad administrativa durante el inicio de sesión y comprobar la vigencia de la sesión, el rol y el estado de la cuenta al autorizar operaciones. | AI-DrivenTextAdventureGame-R001, AI-DrivenTextAdventureGame-R003, AI-DrivenTextAdventureGame-R004-A, AI-DrivenTextAdventureGame-R011, AI-DrivenTextAdventureGame-R012 |
| Aplicación | Interacciones con publicaciones | Agregar, consultar y quitar favoritos, crear comentarios y respuestas, verificar su autoría al permitir que los usuarios los eliminen y aplicar las acciones de moderación autorizadas sobre comentarios y respuestas. | AI-DrivenTextAdventureGame-R004-B, AI-DrivenTextAdventureGame-R006, AI-DrivenTextAdventureGame-R007 |
| Aplicación | Moderación de contenido | Permitir a administradores autorizados consultar y revisar publicaciones, moderar comentarios y respuestas, y tramitar reportes y comentarios de los usuarios sobre el servicio. | AI-DrivenTextAdventureGame-R004-B, AI-DrivenTextAdventureGame-R007, AI-DrivenTextAdventureGame-R011 |
| Aplicación | Notificaciones y preferencias | Generar notificaciones inicialmente no leídas por comentarios, respuestas y revisiones de publicaciones según las preferencias guardadas de cada usuario. Permitir consultarlas, marcarlas como leídas y eliminarlas. | AI-DrivenTextAdventureGame-R007 |
| Aplicación | Perfiles de usuario | Gestionar la persistencia de perfiles, mostrar la página personal del usuario y las de otros usuarios, y permitir al titular cambiar su avatar y nombre de usuario. | AI-DrivenTextAdventureGame-R002-A |
| Aplicación | Publicaciones de la comunidad | Publicar, editar y eliminar entradas, mostrar sus detalles y el estado de revisión, buscar por tema, usuario o contenido y generar recomendaciones para la página de inicio. Exponer la consulta de publicaciones y la actualización de su estado de revisión a los módulos que las necesitan. | AI-DrivenTextAdventureGame-R004-B, AI-DrivenTextAdventureGame-R005, AI-DrivenTextAdventureGame-R006 |
| Dominio | Generación narrativa con IA | Generar la continuación de la aventura y proponer opciones y cambios de estado a partir del trasfondo, el estado vigente y la decisión del jugador para que el motor evalúe su coherencia. | AI-DrivenTextAdventureGame-R009 |
| Dominio | Motor de aventura | Gestionar la entrada y salida del juego, establecer el trasfondo del jugador, procesar sus decisiones y aplicar cambios al estado de la partida tras comprobar su coherencia con el trasfondo y la narración. Entregar el estado para guardarlo y reanudar sesiones desde partidas verificadas. | AI-DrivenTextAdventureGame-R008, AI-DrivenTextAdventureGame-R009, AI-DrivenTextAdventureGame-R012 |
| Datos | Repositorio de partidas en la nube | Conservar las partidas guardadas y sus datos de integridad como almacenamiento prioritario e informar cuando la operación no pueda completarse por indisponibilidad. | AI-DrivenTextAdventureGame-R008, AI-DrivenTextAdventureGame-R010 |
| Datos | Repositorio temporal local de partidas | Conservar y recuperar temporalmente en el dispositivo las partidas y sus datos de integridad cuando el almacenamiento en la nube no esté disponible. | AI-DrivenTextAdventureGame-R008, AI-DrivenTextAdventureGame-R010 |
| Datos | Repositorios de identidad y comunidad | Persistir cuentas, roles, estados de cuenta, estado de inicio de sesión, perfiles, historiales, publicaciones, estados de revisión, favoritos, comentarios, respuestas, reportes, comentarios sobre el servicio, notificaciones y preferencias mediante interfaces por dominio. Aplicar las políticas de cifrado a los datos sensibles. | AI-DrivenTextAdventureGame-R001, AI-DrivenTextAdventureGame-R002-A, AI-DrivenTextAdventureGame-R002-B, AI-DrivenTextAdventureGame-R003, AI-DrivenTextAdventureGame-R004-A, AI-DrivenTextAdventureGame-R004-B, AI-DrivenTextAdventureGame-R005, AI-DrivenTextAdventureGame-R006, AI-DrivenTextAdventureGame-R007, AI-DrivenTextAdventureGame-R011, AI-DrivenTextAdventureGame-R014 |
| Seguridad | Protección y auditoría | Proveer controles de cifrado para datos sensibles en tránsito y en reposo, registrar y supervisar operaciones sensibles y eventos del sistema, y coordinar la revisión periódica y el seguimiento de vulnerabilidades. | AI-DrivenTextAdventureGame-R011 |
| Operaciones | Control de ejecución y recuperación | Controlar y medir la frecuencia de excepciones inesperadas, detectar fallos de red o de servidor y aplicar recuperaciones básicas o modos degradados cuando corresponda. Regular la concurrencia y el consumo de recursos y supervisar los tiempos de respuesta de las operaciones principales. | AI-DrivenTextAdventureGame-R010, AI-DrivenTextAdventureGame-R012 |
| Verificación | Pruebas automatizadas | Verificar los módulos en aislamiento y sus interacciones mediante contratos explícitos entre el cliente, los servicios de aplicación, el dominio y la persistencia. Sustituir dependencias en pruebas para comprobar cambios de módulo sin acoplar las pruebas a su implementación interna. | AI-DrivenTextAdventureGame-R014 |

## Catálogo de requisitos y procedencia

| Requisito curado | Texto | Identificadores de origen |
|---|---|---|
| AI-DrivenTextAdventureGame-R001 | The system shall support community users' registration, login, logout, password recovery, and password changes, persist login-state data, and support administrator login and logout. | DR-001, FR-001, FR-002, FR-003, FR-004, FR-008, FR-011, FR-012 |
| AI-DrivenTextAdventureGame-R002-A | The system shall store user profiles, support viewing one's own and other users' homepages, and allow users to change their avatars and usernames. | DR-002, FR-005, FR-006, FR-009, FR-010 |
| AI-DrivenTextAdventureGame-R002-B | The system shall store personal browsing history and allow users to query and view their own browsing history. | DR-002, FR-007 |
| AI-DrivenTextAdventureGame-R003 | The system shall distinguish ordinary users from administrators and verify administrator identity during administrator login. | FR-011 |
| AI-DrivenTextAdventureGame-R004-A | The system shall support administrator user management, including viewing user lists, banning violating users, and restoring banned accounts. | C-005, DR-003, DR-017, FR-013, FR-043 |
| AI-DrivenTextAdventureGame-R004-B | The system shall support administrator content management, including viewing and reviewing posts, managing comments and replies, and handling user reports and feedback. | C-005, DR-003, DR-017, FR-014, FR-015, FR-042 |
| AI-DrivenTextAdventureGame-R005 | The system shall support community content and post retrieval and lifecycle management, including searches by topic, user, and post content, as well as post publication, editing, deletion, detail viewing, review-status queries, and homepage recommendations. | DR-004, DR-005, DR-015, FR-016, FR-017, FR-018, FR-019, FR-025, FR-026, FR-027 |
| AI-DrivenTextAdventureGame-R006 | The system shall support user-post interactions, including favoriting posts, viewing and removing favorites, commenting, replying to comments, and deleting users' own comments or replies. | AD-005, DR-006, DR-007, DR-008, FR-020, FR-021, FR-022, FR-023, FR-024, FR-028, FR-029, FR-030 |
| AI-DrivenTextAdventureGame-R007 | The system shall support notification management and notification settings, including generating unread notifications for comments, replies, or post reviews, marking notifications as read, deleting notifications, and storing users' notification preferences. | DR-009, FR-031, FR-032, FR-033, FR-041 |
| AI-DrivenTextAdventureGame-R008 | The system shall support game-save management, including creating, viewing, deleting, continuing, and sharing saves; prioritize cloud saves with local temporary-save fallback when unavailable; and verify save integrity. | DR-010, DR-011, DR-012, FR-034, FR-035, FR-036, FR-037, FR-038, NFR-005, NFR-007 |
| AI-DrivenTextAdventureGame-R009 | The system shall support an AI-driven text-adventure game flow in which players set background information and advance the plot through choices, while generated content and game state remain consistent with that background. | AD-004, C-013, DR-011, DR-012, DR-013, FR-039, FR-040, NFR-001, NFR-029, NFR-030 |
| AI-DrivenTextAdventureGame-R010 | The system shall provide reliability and fault-recovery capabilities, including controlling unexpected-exception frequency, detecting and performing basic fault repair, maintaining service continuity during network or server failures, and providing fault tolerance. | NFR-006, NFR-008, NFR-009, NFR-016 |
| AI-DrivenTextAdventureGame-R011 | The system shall protect sensitive data and privileged operations by encrypting sensitive data in transit and at rest, restricting sensitive functions to authorized administrators, managing vulnerabilities regularly, and logging and monitoring sensitive operations and system events. | C-003, DR-016, NFR-010, NFR-011, NFR-012, NFR-013 |
| AI-DrivenTextAdventureGame-R012 | The system shall provide responsive runtime performance for core interactions, including timely login, logout, and game entry or exit, support concurrent users, control service resource usage, and provide timely client feedback. | NFR-002, NFR-003, NFR-004, NFR-019 |
| AI-DrivenTextAdventureGame-R013 | The system shall run compatibly across different client device types and operating-system versions and adapt to different resolutions and screen sizes. | C-011, NFR-026 |
| AI-DrivenTextAdventureGame-R014 | The system shall use a modular, loosely coupled implementation that is easy to maintain and extend, and shall support automated testing. | NFR-014, NFR-017 |

## Relaciones

| Origen | Destino | Etiqueta del modelo |
|---|---|---|
| Administración de cuentas | Identidad y sesiones | autorización administrativa, consulta y cambio de estado de cuentas |
| Administración de cuentas | Protección y auditoría | auditoría de operaciones administrativas sobre cuentas |
| Motor de aventura | Generación narrativa con IA | generación narrativa contextual |
| Motor de aventura | Gestión de partidas guardadas | guardado y recuperación verificada del estado de juego |
| Cliente de comunidad y juego | Administración de cuentas | administración de usuarios |
| Cliente de comunidad y juego | Motor de aventura | control de sesión de juego y envío de decisiones |
| Cliente de comunidad y juego | Historial de navegación | consulta de historial propio |
| Cliente de comunidad y juego | Identidad y sesiones | gestión de cuenta y sesión |
| Cliente de comunidad y juego | Interacciones con publicaciones | gestión de favoritos, comentarios y respuestas |
| Cliente de comunidad y juego | Moderación de contenido | moderación de contenido y gestión de reportes |
| Cliente de comunidad y juego | Notificaciones y preferencias | gestión de notificaciones y preferencias |
| Cliente de comunidad y juego | Publicaciones de la comunidad | búsqueda y gestión de publicaciones |
| Cliente de comunidad y juego | Perfiles de usuario | consulta y edición de perfiles |
| Cliente de comunidad y juego | Gestión de partidas guardadas | gestión de partidas guardadas |
| Cliente de comunidad y juego | Protección y auditoría | cifrado de datos sensibles en tránsito |
| Repositorios de identidad y comunidad | Protección y auditoría | cifrado de datos sensibles en reposo |
| Historial de navegación | Repositorios de identidad y comunidad | persistencia de historial personal |
| Historial de navegación | Identidad y sesiones | validación de identidad para consultar el historial propio |
| Identidad y sesiones | Repositorios de identidad y comunidad | persistencia de cuentas, roles y sesiones |
| Identidad y sesiones | Protección y auditoría | registro de eventos de autenticación y sesión |
| Interacciones con publicaciones | Repositorios de identidad y comunidad | persistencia de favoritos, comentarios y respuestas |
| Interacciones con publicaciones | Identidad y sesiones | validación de identidad para comprobar autoría |
| Interacciones con publicaciones | Notificaciones y preferencias | aviso de comentario o respuesta |
| Interacciones con publicaciones | Publicaciones de la comunidad | consulta de publicaciones asociadas |
| Moderación de contenido | Repositorios de identidad y comunidad | persistencia de reportes y comentarios sobre el servicio |
| Moderación de contenido | Identidad y sesiones | autorización administrativa |
| Moderación de contenido | Interacciones con publicaciones | gestión administrativa de comentarios y respuestas |
| Moderación de contenido | Notificaciones y preferencias | aviso de revisión de publicación |
| Moderación de contenido | Publicaciones de la comunidad | consulta y actualización del estado de revisión |
| Moderación de contenido | Protección y auditoría | auditoría de operaciones administrativas sobre contenido |
| Notificaciones y preferencias | Repositorios de identidad y comunidad | persistencia de notificaciones y preferencias |
| Publicaciones de la comunidad | Repositorios de identidad y comunidad | persistencia y consulta de publicaciones |
| Publicaciones de la comunidad | Historial de navegación | registro de visitas a publicaciones |
| Perfiles de usuario | Repositorios de identidad y comunidad | persistencia de perfiles |
| Control de ejecución y recuperación | Motor de aventura | supervisión de tiempos y fallos de las sesiones de juego |
| Control de ejecución y recuperación | Identidad y sesiones | supervisión de latencia, concurrencia y fallos de acceso |
| Control de ejecución y recuperación | Gestión de partidas guardadas | supervisión de disponibilidad y recuperación del guardado |
| Control de ejecución y recuperación | Protección y auditoría | registro y supervisión de fallos y recuperaciones |
| Gestión de partidas guardadas | Repositorio de partidas en la nube | persistencia prioritaria en la nube |
| Gestión de partidas guardadas | Repositorio temporal local de partidas | persistencia temporal por indisponibilidad de la nube |
| Pruebas automatizadas | Motor de aventura | pruebas automatizadas de generación y coherencia narrativa |
| Pruebas automatizadas | Cliente de comunidad y juego | pruebas automatizadas de flujos de usuario |
| Pruebas automatizadas | Identidad y sesiones | pruebas automatizadas de identidad y sesiones |
| Pruebas automatizadas | Publicaciones de la comunidad | pruebas automatizadas de publicación y consulta |
| Pruebas automatizadas | Gestión de partidas guardadas | pruebas automatizadas de integridad y respaldo local |
