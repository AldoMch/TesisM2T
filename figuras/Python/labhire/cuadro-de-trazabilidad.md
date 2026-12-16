# labhire

Vista compacta de presentación derivada del JSON validado de la evaluación con GPT-6.2-Sol. La figura conserva 10 componentes en 2 capas y 17 relaciones dirigidas.

![Diagrama compacto de labhire](vista-compacta.svg)

## Responsabilidades y trazas declaradas

| Capa | Componente | Responsabilidad declarada | Requisitos curados |
| --- | --- | --- | --- |
| Negocio | Descubrimiento de Proyectos | Ofrecer recomendaciones personalizadas, búsqueda basada en reglas, consulta de detalles y gestión de proyectos favoritos a partir del catálogo de proyectos publicados. | labhire-R001 |
| Negocio | Gestión de Proyectos y Postulaciones | Gestionar la publicación y el mantenimiento del catálogo de proyectos, las postulaciones y las evaluaciones mutuas. Proporcionar el contexto de la postulación para la selección bilateral y el acceso del mentor al chat, y comunicar eventos de proyectos y postulaciones para generar recordatorios. | labhire-R001, labhire-R002, labhire-R004, labhire-R006 |
| Negocio | Verificación y Certificación | Verificar el correo empresarial y gestionar las solicitudes de revisión de identidad y certificación empresarial, con validación automática de campos, aprobación o rechazo manual por administradores autorizados, seguimiento del estado, retroalimentación y reenvío de solicitudes. Proporcionar el estado de certificación empresarial para las decisiones de acceso. | labhire-R003, labhire-R007 |
| Negocio | Perfiles y Currículos | Gestionar la cumplimentación de datos personales, la carga de currículos de estudiantes, la búsqueda de mentores y los mentores favoritos. Aplicar permisos a la consulta de currículos y mostrar solo la información autorizada según la postulación en la selección bilateral. | labhire-R004, labhire-R008 |
| Negocio | Comunidad y Moderación | Mostrar, publicar, modificar y eliminar publicaciones, y gestionar comentarios, favoritos y ordenación por popularidad. Distinguir publicaciones ordinarias de publicaciones de referidos a prácticas y exigir autorización de estudiante con certificación empresarial para publicar estas últimas. Permitir a administradores autorizados eliminar publicaciones y comentarios infractores. | labhire-R003, labhire-R005, labhire-R007, labhire-R008 |
| Negocio | Chat de Mentores y Postulantes | Gestionar el chat entre mentores y postulantes vinculados por una postulación y conservar el historial cifrado con acceso limitado a los participantes autorizados. Comunicar eventos de mensajería para generar recordatorios. | labhire-R002, labhire-R006, labhire-R008 |
| Negocio | Notificaciones | Generar recordatorios ante eventos de proyectos e interacciones de usuarios, entregarlos mediante notificaciones internas o correo electrónico y conservar los registros de notificaciones. | labhire-R006 |
| Seguridad | Identidad y Autenticación | Gestionar el registro y el inicio de sesión de usuarios con verificación del correo universitario, autenticar cuentas administrativas previamente habilitadas y cifrar los datos de registro e inicio de sesión. Aplicar las restricciones de riesgo al inicio de sesión y proporcionar la identidad y el rol autenticados. | labhire-R003, labhire-R008 |
| Seguridad | Control de Acceso | Evaluar permisos según la identidad y el rol autenticados, el recurso solicitado y el contexto de la operación. Exigir el rol administrativo para revisión y moderación, y el rol de estudiante y una certificación empresarial aprobada para publicar referidos a prácticas. | labhire-R003, labhire-R004, labhire-R005, labhire-R007, labhire-R008 |
| Seguridad | Control de Riesgos y Auditoría | Detectar comportamientos anómalos en intentos de inicio de sesión y operaciones, determinar las restricciones aplicables y conservar registros de control de riesgos y de actividad para auditoría. | labhire-R008 |

## Catálogo de requisitos

| Identificador curado | Requisito | Identificadores de origen en el SRS |
| --- | --- | --- |
| labhire-R001 | The system shall provide personalized research internship project discovery, including recommendation, project detail viewing, rule-based search, and project favorites. | AD-004, DR-001, DR-007, FR-001, FR-002, FR-004, FR-006 |
| labhire-R002 | The system shall support the lifecycle of publishing, managing, applying to, and mutually evaluating research internship projects, including mentor-side applicant chat. | DR-001, DR-008, DR-013, FR-003, FR-005, FR-008, FR-009 |
| labhire-R003 | The system shall support user registration and login with university-email verification, enterprise certification with enterprise-email verification, and administrator login without an administrator self-registration entry; enterprise certification shall gate internship referral post publication permission. | AD-001, AD-002, C-002, C-003, C-004, DR-002, DR-006, FR-010, FR-012, FR-021 |
| labhire-R004 | The system shall support user personal information completion, student resume upload and permission-controlled viewing, mentor search and favorites, and authorized information display during two-way selection. | C-006, DR-003, DR-004, DR-005, FR-011, FR-013, FR-014, FR-015 |
| labhire-R005 | The system shall support community post display, publication, modification, deletion, comments, favorites, and popularity sorting, and shall distinguish ordinary posts from internship referral posts so that only enterprise-certified students can publish referral posts. | C-003, C-007, C-011, DR-006, DR-010, DR-011, DR-012, FR-012, FR-016, FR-017, FR-018, FR-019, FR-020 |
| labhire-R006 | The system shall generate reminders for project and user-interaction events through in-site notifications, email push, or equivalent mechanisms, and maintain mentor-applicant chat and notification records. | AD-003, DR-009, FR-007 |
| labhire-R007 | The system shall support administrator review workflows for identity and enterprise certification, including automatic field validation, manual approval or rejection, state tracking, feedback, resubmission, and deletion of violating posts and comments. | C-005, DR-014, FR-022, FR-023, FR-024, FR-025, NFR-006, NFR-014 |
| labhire-R008 | The system shall enforce access permissions, encrypt login, registration, and chat data, restrict abnormal login and operation behavior, and provide risk-control logs and behavior audits. | DR-002, DR-003, DR-005, DR-009, DR-010, DR-011, FR-015, NFR-003, NFR-004, NFR-005, NFR-006 |

## Relaciones

| Origen | Destino | Etiqueta del modelo |
| --- | --- | --- |
| Descubrimiento de Proyectos | Gestión de Proyectos y Postulaciones | consulta de proyectos publicados |
| Descubrimiento de Proyectos | Control de Acceso | autorización de operaciones sobre favoritos |
| Gestión de Proyectos y Postulaciones | Chat de Mentores y Postulantes | apertura del chat con el contexto de la postulación |
| Gestión de Proyectos y Postulaciones | Notificaciones | notificación de eventos de proyectos y postulaciones |
| Gestión de Proyectos y Postulaciones | Control de Acceso | autorización de operaciones sobre proyectos y postulaciones |
| Identidad y Autenticación | Control de Riesgos y Auditoría | evaluación y registro de intentos de inicio de sesión |
| Verificación y Certificación | Control de Acceso | autorización de solicitudes y revisiones administrativas |
| Perfiles y Currículos | Gestión de Proyectos y Postulaciones | consulta del vínculo de postulación para la selección bilateral |
| Perfiles y Currículos | Control de Acceso | autorización de acceso a perfiles y currículos |
| Comunidad y Moderación | Notificaciones | notificación de eventos de interacción comunitaria |
| Comunidad y Moderación | Control de Acceso | autorización de operaciones comunitarias, publicación de referidos y moderación |
| Chat de Mentores y Postulantes | Notificaciones | notificación de eventos de mensajería |
| Chat de Mentores y Postulantes | Control de Acceso | autorización de acceso al chat y su historial |
| Notificaciones | Control de Acceso | autorización de acceso a notificaciones internas |
| Control de Acceso | Identidad y Autenticación | consulta de identidad y rol autenticados |
| Control de Acceso | Verificación y Certificación | consulta del estado de certificación empresarial |
| Control de Acceso | Control de Riesgos y Auditoría | evaluación de restricciones y registro de operaciones para auditoría |
