# deepcode

Vista compacta de presentación derivada del JSON validado de la evaluación con GPT-6.2-Sol. La figura conserva 21 componentes en 7 capas y 44 relaciones dirigidas.

![Diagrama compacto de deepcode](vista-compacta.svg)

## Responsabilidades y trazas declaradas

| Capa | Componente | Responsabilidad declarada | Requisitos curados |
| --- | --- | --- | --- |
| Presentación | Cliente web | Proporcionar las vistas y acciones de cuenta, problemas, envíos, foro y asistencia LLM en Microsoft Edge, Chrome, Opera, Safari y Firefox compatibles con HTML5. Guardar localmente borradores de comentarios durante interrupciones de red y mostrar los resultados de análisis y explicaciones. Renderizar contenido no confiable como datos para prevenir XSS. | deepcode-R001, deepcode-R002, deepcode-R003, deepcode-R004-A, deepcode-R004-B, deepcode-R005-A, deepcode-R006, deepcode-R007-A, deepcode-R007-B, deepcode-R007-C, deepcode-R012, deepcode-R013 |
| Aplicación | Interfaz de aplicación | Recibir y validar entradas no confiables antes de delegar operaciones. Verificar la identidad para operaciones autenticadas y registrar métricas de errores de interfaz. | deepcode-R001, deepcode-R003, deepcode-R005-A, deepcode-R006, deepcode-R010-A, deepcode-R012 |
| Aplicación | Cola acotada de evaluación | Reservar capacidad de cola durante la admisión, mantener pendientes las tareas cuando falte capacidad de ejecución y despacharlas al evaluador cuando haya capacidad. Rechazar nuevas tareas como ocupado cuando la cola esté llena. | deepcode-R005-A |
| Negocio | Cuentas y permisos | Registrar visitantes, autenticar usuarios, consultar datos personales y estado de actividad, y editar perfiles. Permitir a administradores bloquear y desbloquear cuentas y conceder permisos. Verificar credenciales mediante hashes de contraseña y suministrar decisiones de autorización a los servicios de dominio. | deepcode-R001, deepcode-R002, deepcode-R009-B |
| Negocio | Catálogo y revisión de problemas | Permitir consultar detalles de problemas y entradas de soluciones, con acceso autenticado al contenido de las soluciones. Recibir problemas de usuarios registrados para revisión administrativa. Publicar los aprobados, registrar el motivo y notificar al remitente en los rechazos y finalizar la revisión al retirar el problema. Autorizar ediciones de problemas y soluciones y comprobar si las actividades asociadas impiden el borrado. Si procede, aplicar el borrado lógico y ocultar las soluciones y los registros de envíos relacionados en una misma transacción. | deepcode-R003, deepcode-R004-A, deepcode-R004-B, deepcode-R005-A, deepcode-R009-C |
| Negocio | Gestión de envíos | Aceptar código de usuarios autenticados, validar el problema de destino con el catálogo y coordinar la admisión a la cola con la persistencia del envío. Registrar los resultados de evaluación y mostrar registros visibles a usuarios autenticados. Proporcionar el código para explicaciones y el historial de resolución para recomendaciones. | deepcode-R003, deepcode-R004-B, deepcode-R005-A, deepcode-R007-A, deepcode-R007-B, deepcode-R009-C |
| Negocio | Servicio de evaluación | Obtener casos de prueba, coordinar la compilación y ejecución del código en el entorno aislado, comparar las salidas obtenidas con las esperadas y devolver el resultado al servicio de envíos. | deepcode-R005-A, deepcode-R005-B |
| Negocio | Servicio del foro | Permitir la lectura pública y exigir autenticación para publicar, comentar, dar me gusta, responder o reportar. Aplicar el borrado lógico autorizado por autoría o administración al contenido y sus comentarios, respuestas e interacciones asociados cuando corresponda. Detectar menciones a @AI en comentarios y publicar las respuestas generadas mediante la cuenta de IA. | deepcode-R006, deepcode-R007-D, deepcode-R009-C |
| Negocio | Recomendación de problemas | Consultar el historial del usuario y ofrecer recomendaciones para principiantes cuando haya completado menos de cinco problemas. A partir de cinco problemas completados, solicitar al servicio LLM recomendaciones por dificultad y etiquetas a partir del historial y los puntos de conocimiento. | deepcode-R007-A |
| Negocio | Análisis y explicación de código | Buscar y recuperar resultados históricos de análisis de problemas y explicaciones de código. Cuando no exista un resultado, solicitarlo al LLM, almacenarlo y devolverlo al cliente para su visualización. | deepcode-R007-B |
| Negocio | Asistencia para revisión administrativa | Verificar que el solicitante sea administrador y obtener del LLM sugerencias de revisión para el problema seleccionado. | deepcode-R007-C |
| Negocio | Respuestas de IA en el foro | Procesar menciones a @AI y comprobar de forma atómica que se cumpla un intervalo mínimo de diez minutos. Enviar el contexto de la publicación al LLM cuando corresponda y entregar la respuesta al foro para su publicación mediante la cuenta de IA. | deepcode-R007-D |
| Datos | Persistencia transaccional | Persistir registros de cuentas, problemas, envíos, evaluaciones, foro y resultados históricos. Registrar las relaciones de seguimiento con usuario seguidor, usuario seguido y fecha. Almacenar contraseñas como hashes y proteger otra información sensible en reposo mediante cifrado. Mantener consistentes los registros relacionados y revertir las transacciones ante fallos de base de datos. | deepcode-R001, deepcode-R002, deepcode-R004-A, deepcode-R004-B, deepcode-R005-A, deepcode-R006, deepcode-R007-B, deepcode-R009-A, deepcode-R009-B, deepcode-R009-C, deepcode-R016 |
| Datos | Almacenamiento de archivos | Persistir imágenes, casos de prueba y otros archivos de negocio, y recuperarlos a partir de sus referencias. | deepcode-R004-A, deepcode-R005-A, deepcode-R009-A |
| Datos | Caché de aplicación | Almacenar datos temporales o de acceso frecuente y permitir que los servicios invaliden las entradas afectadas por cambios. | deepcode-R009-A |
| Integración | Integración con el servicio LLM | Enviar al servicio LLM las solicitudes de recomendación, análisis, explicación, revisión y respuesta en el foro, y devolver el resultado al componente solicitante. | deepcode-R007-A, deepcode-R007-B, deepcode-R007-C, deepcode-R007-D |
| Integración | Entrega de correo | Enviar correos desde el backend mediante un servicio SMTP, incluidas las notificaciones de rechazo de problemas. | deepcode-R004-A, deepcode-R021 |
| Infraestructura | Entorno aislado de ejecución | Compilar y ejecutar el código sometido a evaluación dentro del aislamiento del juez. Aplicar límites de tiempo de ejecución, memoria y salida, y restringir las llamadas al sistema prohibidas. | deepcode-R005-A, deepcode-R005-B |
| Operaciones | Monitoreo y alertas | Recopilar métricas de infraestructura, aplicación y base de datos. Emitir alertas cuando el uso de CPU o memoria supere el 80 %, la tasa de errores de interfaz supere el 1 % o la latencia de consultas supere los 15 segundos. | deepcode-R010-A |
| Operaciones | Respaldo de base de datos | Realizar un respaldo diario de la base de datos y guardar copias en una ubicación externa. | deepcode-R010-B |
| Operaciones | Construcción y despliegue | Automatizar la construcción y el despliegue en contenedores, ajustar automáticamente la capacidad y permitir la reversión rápida a una versión desplegable anterior. Configurar la exposición de red para publicar solo los puertos necesarios. | deepcode-R011, deepcode-R012 |

## Catálogo de requisitos

| Identificador curado | Requisito | Identificadores de origen en el SRS |
| --- | --- | --- |
| deepcode-R001 | The system shall provide authenticated user account access, including visitor registration, login, personal information and activity-status retrieval, and profile editing. | AD-002, FR-001, FR-002, FR-003, FR-004, NFR-002, NFR-003 |
| deepcode-R002 | The system shall provide an administrative user-management capability for banning, unbanning, and granting permissions. | AD-002, FR-005, NFR-003 |
| deepcode-R003 | The system shall allow users to browse problem details and solution entries, require login to access solutions, and show submission records to logged-in users. | AD-002, FR-006 |
| deepcode-R004-A | The system shall allow registered users to upload problems for administrator review; approval shall make a problem available to users, rejection shall record a reason and notify the submitter, and withdrawal shall terminate the review. | FR-010, FR-011 |
| deepcode-R004-B | The system shall allow authorized users to edit problems and solutions, and shall allow authorized problem deletion only when associated activities do not prevent it; deletion shall soft-delete the problem and hide its related solutions and submission records. | AD-002, FR-012, FR-013 |
| deepcode-R005-A | The system shall accept code submissions from authenticated users, validate the target problem, persist submission and judging results, and use a judging service to compile and execute the code against test cases and compare actual with expected output; tasks shall wait when execution capacity is unavailable, and new tasks shall be rejected as busy when the queue is full. | DR-006, FR-007, FR-008, NFR-014 |
| deepcode-R005-B | The judging service shall execute submitted code in an isolated environment, enforce execution-time, memory, and output limits, and restrict prohibited system calls. | FR-009, NFR-005, NFR-006 |
| deepcode-R006 | The system shall support public forum browsing and authenticated posting, commenting, liking, replying, and reporting; it shall save comment drafts when the network is interrupted and allow authorized authors or administrators to soft-delete content with its associated comments, replies, and interactions as applicable. | AD-002, FR-014, FR-015, FR-016, FR-017 |
| deepcode-R007-A | The system shall use an LLM service to recommend problems by difficulty and tags based on user history and knowledge points after the user has completed at least five problems, and shall provide beginner recommendations otherwise. | FR-018 |
| deepcode-R007-B | The system shall use an LLM service to analyze problems and explain submitted code, store and display the results, and retrieve an existing historical result when available. | DR-014, FR-019 |
| deepcode-R007-C | The system shall allow administrators to request LLM-generated problem review suggestions. | FR-020 |
| deepcode-R007-D | The system shall respond to forum comments that mention @AI by sending the post context to an LLM service and publishing the generated reply through the AI account, subject to a cooldown of at least 10 minutes. | FR-020 |
| deepcode-R009-A | The system shall persist business records and files such as images and test cases, and cache temporary or frequently accessed data. | DR-013 |
| deepcode-R009-B | The system shall store passwords and other sensitive information in non-plaintext form. | NFR-008 |
| deepcode-R009-C | The system shall maintain consistency among related business records and roll back transactions when database operations fail. | NFR-009, NFR-019 |
| deepcode-R010-A | The system shall collect infrastructure, application, and database metrics and trigger alerts when CPU or memory usage exceeds 80%, interface error rate exceeds 1%, or database query latency exceeds 15 seconds. | DR-015, NFR-015, NFR-016 |
| deepcode-R010-B | The system shall back up the database daily and store backup copies offsite. | NFR-011 |
| deepcode-R011 | The system shall support automated builds, containerized deployment, automatic scaling, and rapid rollback. | NFR-022 |
| deepcode-R012 | The system shall validate untrusted user input and minimize exposed network ports to defend against injection, XSS, and unnecessary external access. | NFR-004, NFR-007 |
| deepcode-R013 | The web client shall support HTML5-compatible mainstream browsers, including Microsoft Edge, Chrome, Opera, Safari, and Firefox. | AD-001, C-006 |
| deepcode-R016 | The system shall persist user-follow relationships, recording the follower, followed user, and follow date. | DR-002 |
| deepcode-R021 | The backend shall provide email delivery through an SMTP service. | Sin identificador de origen |

## Relaciones

| Origen | Destino | Etiqueta del modelo |
| --- | --- | --- |
| Cliente web | Interfaz de aplicación | solicitud de aplicación |
| Interfaz de aplicación | Cuentas y permisos | operación de cuenta y verificación de identidad |
| Interfaz de aplicación | Catálogo y revisión de problemas | operación de catálogo y revisión |
| Interfaz de aplicación | Gestión de envíos | creación y consulta de envíos |
| Interfaz de aplicación | Servicio del foro | consulta e interacción en el foro |
| Interfaz de aplicación | Recomendación de problemas | solicitud de recomendaciones |
| Interfaz de aplicación | Análisis y explicación de código | solicitud y consulta de análisis |
| Interfaz de aplicación | Asistencia para revisión administrativa | solicitud de sugerencias de revisión |
| Cuentas y permisos | Persistencia transaccional | persistencia y consulta de cuentas y permisos |
| Catálogo y revisión de problemas | Cuentas y permisos | verificación de permisos |
| Catálogo y revisión de problemas | Persistencia transaccional | revisión y modificación transaccional del catálogo |
| Catálogo y revisión de problemas | Almacenamiento de archivos | almacenamiento de archivos de problemas |
| Catálogo y revisión de problemas | Caché de aplicación | consulta e invalidación de caché |
| Catálogo y revisión de problemas | Entrega de correo | notificación de rechazo |
| Gestión de envíos | Catálogo y revisión de problemas | validación del problema de destino |
| Gestión de envíos | Cola acotada de evaluación | admisión de tarea |
| Gestión de envíos | Persistencia transaccional | persistencia y consulta de envíos y resultados |
| Cola acotada de evaluación | Servicio de evaluación | despacho según capacidad |
| Servicio de evaluación | Gestión de envíos | entrega del resultado de evaluación |
| Servicio de evaluación | Entorno aislado de ejecución | compilación y ejecución aisladas |
| Servicio de evaluación | Almacenamiento de archivos | lectura de casos de prueba |
| Servicio del foro | Cuentas y permisos | verificación de permisos de administración |
| Servicio del foro | Respuestas de IA en el foro | evento de mención con contexto de la publicación |
| Servicio del foro | Persistencia transaccional | persistencia transaccional de contenido e interacciones |
| Recomendación de problemas | Catálogo y revisión de problemas | consulta de problemas disponibles |
| Recomendación de problemas | Gestión de envíos | consulta del historial de resolución |
| Recomendación de problemas | Integración con el servicio LLM | generación de recomendaciones |
| Análisis y explicación de código | Catálogo y revisión de problemas | consulta de datos del problema |
| Análisis y explicación de código | Gestión de envíos | consulta del código enviado |
| Análisis y explicación de código | Integración con el servicio LLM | generación de análisis y explicaciones |
| Análisis y explicación de código | Persistencia transaccional | consulta y almacenamiento de resultados históricos |
| Asistencia para revisión administrativa | Cuentas y permisos | verificación de permisos de administración |
| Asistencia para revisión administrativa | Catálogo y revisión de problemas | consulta de la propuesta en revisión |
| Asistencia para revisión administrativa | Integración con el servicio LLM | generación de sugerencias de revisión |
| Respuestas de IA en el foro | Servicio del foro | publicación mediante la cuenta de IA |
| Respuestas de IA en el foro | Integración con el servicio LLM | generación de respuesta contextual |
| Respuestas de IA en el foro | Persistencia transaccional | control atómico del intervalo entre respuestas |
| Monitoreo y alertas | Interfaz de aplicación | recolección de métricas de errores de interfaz |
| Monitoreo y alertas | Persistencia transaccional | recolección de métricas de latencia de consultas |
| Monitoreo y alertas | Construcción y despliegue | recolección de métricas de CPU y memoria |
| Respaldo de base de datos | Persistencia transaccional | respaldo diario de base de datos |
| Construcción y despliegue | Cliente web | despliegue y reversión del cliente |
| Construcción y despliegue | Interfaz de aplicación | despliegue, escalado y reversión del backend |
| Construcción y despliegue | Servicio de evaluación | despliegue, escalado y reversión del evaluador |
