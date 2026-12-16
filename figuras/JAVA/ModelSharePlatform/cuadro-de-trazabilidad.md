# ModelSharePlatform

Vista compacta de presentación derivada del JSON validado de la evaluación con GPT-6.2-Sol. La figura conserva 22 componentes en 5 capas y 42 relaciones dirigidas.

![Diagrama compacto de ModelSharePlatform](vista-compacta.svg)

## Responsabilidades y trazas declaradas

| Capa | Componente | Responsabilidad declarada | Requisitos curados |
| --- | --- | --- | --- |
| Presentación | Interfaz web | Presentar las operaciones con un diseño minimalista y consistente, accesos directos a operaciones frecuentes y navegación agrupada. Permitir cambiar entre chino e inglés y funcionar en los navegadores modernos compatibles. Preguntar si se guardan los cambios pendientes al salir del editor de preguntas o respuestas, confirmar acciones administrativas, mostrar perfiles abreviados y estados de seguimiento, presentar resultados de ejecución y aplicar las actualizaciones de datos en pantalla. | ModelSharePlatform-R002, ModelSharePlatform-R003-B, ModelSharePlatform-R004-C, ModelSharePlatform-R006, ModelSharePlatform-R007-A, ModelSharePlatform-R007-B, ModelSharePlatform-R009-A, ModelSharePlatform-R009-B, ModelSharePlatform-R010, ModelSharePlatform-R013 |
| Aplicación | Interfaz de aplicación | Exponer contratos extensibles para las operaciones de negocio y dirigir cada petición al módulo responsable. Validar las entradas y aplicar los controles de acceso correspondientes antes de invocar las operaciones protegidas. | ModelSharePlatform-R008, ModelSharePlatform-R012-A |
| Aplicación | Servicio de administración | Verificar la identidad y el rol del administrador y exigir confirmación vinculada a la acción y al elemento seleccionado. Coordinar la cancelación de cuentas y la eliminación de contenido ilegal con los servicios responsables y devolver el listado o los datos afectados tras confirmar los cambios. | ModelSharePlatform-R007-A, ModelSharePlatform-R007-B, ModelSharePlatform-R008 |
| Aplicación | Servicio de sincronización | Recibir cambios confirmados en el servidor y coordinar con la interfaz web la actualización o recarga de las vistas afectadas dentro de tres segundos desde la confirmación del cambio, incluida la sección de comentarios y las vistas administrativas. | ModelSharePlatform-R003-B, ModelSharePlatform-R007-A, ModelSharePlatform-R007-B, ModelSharePlatform-R010 |
| Negocio | Servicio de cuentas | Gestionar el registro, el inicio y cierre de sesión, las solicitudes de recuperación de contraseña por correo electrónico y la actualización de información personal por el titular autenticado. Proporcionar identidad, roles, perfiles abreviados y datos de registro para los módulos autorizados. Gestionar el listado y la cancelación de cuentas solicitada por administración. | ModelSharePlatform-R001, ModelSharePlatform-R004-D, ModelSharePlatform-R006, ModelSharePlatform-R007-A, ModelSharePlatform-R008 |
| Negocio | Servicio de preguntas y respuestas | Permitir a usuarios autenticados publicar preguntas y respuestas y editar o eliminar las propias. Coordinar la persistencia y procesar las eliminaciones confirmadas solicitadas por administración. | ModelSharePlatform-R002, ModelSharePlatform-R007-B |
| Negocio | Servicio de blogs | Permitir a usuarios autenticados publicar artículos y modificar o eliminar los propios. Validar que los comentarios tengan contenido y respeten la longitud permitida. Permitir la edición al autor del comentario y su eliminación al autor del comentario, al autor del artículo asociado o a un administrador. Persistir las modificaciones y procesar las eliminaciones administrativas confirmadas de artículos y comentarios. | ModelSharePlatform-R003-A, ModelSharePlatform-R003-B, ModelSharePlatform-R007-B |
| Negocio | Servicio de catálogo de modelos | Validar las cargas de usuarios autenticados, incluidos los datos básicos, las instrucciones de uso, los archivos obligatorios, la configuración de venta y el precio. Colocar cargas válidas en revisión y gestionar el listado, la edición y la eliminación de modelos propios. Proporcionar datos de venta y archivos a los módulos autorizados y procesar las eliminaciones administrativas confirmadas. | ModelSharePlatform-R004-A, ModelSharePlatform-R004-B, ModelSharePlatform-R004-C, ModelSharePlatform-R004-D, ModelSharePlatform-R007-B |
| Negocio | Servicio de compra de modelos | Gestionar la compra y el pago de modelos para usuarios autenticados. Registrar la adquisición en la lista del comprador solo tras confirmar el éxito del pago. Verificar la adquisición antes de habilitar la descarga de archivos y proporcionar el listado y la comprobación de compras al servicio de ejecución. | ModelSharePlatform-R004-B, ModelSharePlatform-R004-C |
| Negocio | Servicio de ejecución de modelos | Verificar que el modelo seleccionado pertenece al usuario autenticado o figura entre sus compras. Ejecutarlo en línea con el conjunto de datos seleccionado de la plataforma o con el archivo cargado para la ejecución, aplicar controles de aislamiento y devolver el resultado a la interfaz. | ModelSharePlatform-R004-C, ModelSharePlatform-R008 |
| Negocio | Servicio de recomendaciones | Registrar y recuperar el historial de navegación por cuenta y combinarlo con la información de registro para seleccionar modelos del catálogo y recomendarlos a usuarios autenticados. | ModelSharePlatform-R004-D |
| Negocio | Servicio de conjuntos de datos | Gestionar las cargas y descargas de conjuntos de datos gratuitos. Comprobar la existencia del conjunto solicitado y la titularidad antes de permitir ediciones o eliminaciones de usuarios. Proporcionar los conjuntos de la plataforma para ejecución autorizada y procesar las eliminaciones administrativas confirmadas. | ModelSharePlatform-R004-C, ModelSharePlatform-R005, ModelSharePlatform-R007-B |
| Negocio | Servicio de seguimiento | Gestionar altas y bajas de seguimiento, consultar y mantener las listas y combinar el estado de seguimiento con los perfiles abreviados. | ModelSharePlatform-R006 |
| Datos | Repositorio de cuentas | Persistir y consultar los datos de registro, perfil, autenticación y estado de las cuentas mediante operaciones de acceso parametrizadas. | ModelSharePlatform-R001, ModelSharePlatform-R004-D, ModelSharePlatform-R007-A, ModelSharePlatform-R008 |
| Datos | Repositorio de publicaciones | Persistir y consultar preguntas, respuestas, artículos y comentarios con sus asociaciones y autorías mediante operaciones parametrizadas. | ModelSharePlatform-R002, ModelSharePlatform-R003-A, ModelSharePlatform-R003-B, ModelSharePlatform-R007-B, ModelSharePlatform-R008 |
| Datos | Repositorio de modelos | Persistir y recuperar metadatos, archivos, titularidad, condiciones de venta y estado de revisión de los modelos mediante operaciones parametrizadas para las consultas de datos. | ModelSharePlatform-R004-A, ModelSharePlatform-R004-B, ModelSharePlatform-R004-C, ModelSharePlatform-R008 |
| Datos | Repositorio de compras | Registrar compras exitosas y consultar el listado y las adquisiciones de cada cuenta mediante operaciones parametrizadas. | ModelSharePlatform-R004-B, ModelSharePlatform-R004-C, ModelSharePlatform-R008 |
| Datos | Repositorio de historial de navegación | Almacenar y consultar las interacciones de navegación asociadas a cada cuenta para generar recomendaciones. | ModelSharePlatform-R004-D |
| Datos | Repositorio de conjuntos de datos | Persistir nombres, rutas, contenidos, titularidad y disponibilidad para descarga gratuita, y consultar la existencia de los conjuntos mediante operaciones de acceso parametrizadas. | ModelSharePlatform-R004-C, ModelSharePlatform-R005, ModelSharePlatform-R007-B, ModelSharePlatform-R008 |
| Datos | Repositorio de seguimiento | Persistir y consultar relaciones entre seguidores y usuarios seguidos mediante operaciones parametrizadas. | ModelSharePlatform-R006, ModelSharePlatform-R008 |
| Operaciones | Supervisión operativa | Comprobar el estado de los módulos y la disponibilidad de las funciones, identificar fallos automáticamente y señalar caídas asociadas a sobrecarga para activar la recuperación. | ModelSharePlatform-R011, ModelSharePlatform-R012-B |
| Operaciones | Recuperación operativa | Activar la recuperación de los módulos afectados según el fallo detectado y verificar el restablecimiento de la plataforma dentro de una hora tras una caída por sobrecarga. | ModelSharePlatform-R011, ModelSharePlatform-R012-B |

## Catálogo de requisitos

| Identificador curado | Requisito | Identificadores de origen en el SRS |
| --- | --- | --- |
| ModelSharePlatform-R001 | The platform shall support account registration, login, email-based password recovery, and persistent account data, and allow logged-in users to update personal information and log out. | AD-001, DR-001, FR-001, FR-002, FR-003, FR-004, FR-005 |
| ModelSharePlatform-R002 | The platform shall allow logged-in users to publish questions and answers, modify and delete their own questions and answers, persist the content, and ask whether to save when users leave before submitting new or modified content. | DR-002, DR-003, FR-006, FR-007, FR-008, FR-009, FR-010, FR-011 |
| ModelSharePlatform-R003-A | The platform shall allow logged-in users to publish blog articles and modify or delete their own articles, and shall persist the article content. | DR-004, FR-012, FR-013, FR-014 |
| ModelSharePlatform-R003-B | The platform shall allow logged-in users to publish non-empty blog comments within the permitted length and edit their own comments; comment authors, blog authors, and administrators shall be allowed to delete associated comments, and the platform shall persist changes and refresh the comment area. | DR-005, FR-015, FR-016, FR-017 |
| ModelSharePlatform-R004-A | The platform shall allow logged-in users to upload models with basic information, usage instructions, required files, sale settings, and price, place valid uploads into a review stage, and allow users to modify or delete their own uploaded models; it shall persist model metadata, files, and review state. | DR-006, FR-018, FR-020, FR-021 |
| ModelSharePlatform-R004-B | The platform shall allow logged-in users to purchase models through a purchase and payment flow, record successful purchases in their purchased-model list, and download purchased model files. | AD-001, DR-006, FR-019, FR-024 |
| ModelSharePlatform-R004-C | The platform shall allow logged-in users to run models from their own or purchased-model lists online using a platform dataset or an uploaded dataset, and shall display the execution results. | AD-001, DR-006, FR-022 |
| ModelSharePlatform-R004-D | The platform shall recommend models to logged-in users based on their browsing history and registration information. | AD-003, DR-009, FR-023 |
| ModelSharePlatform-R005 | The platform shall support dataset upload, download of free datasets, and authorized modification and deletion of users' own datasets, persisting dataset names, paths, file contents, and ownership and checking that target datasets exist. | AD-004, DR-007, FR-025, FR-026, FR-027, FR-028 |
| ModelSharePlatform-R006 | The platform shall provide follow and unfollow relationship management, including abbreviated profile and follow-status display, follow-list maintenance, and persisted follower/followed-user relationships. | DR-008, FR-029, FR-030 |
| ModelSharePlatform-R007-A | The platform shall allow authenticated administrators to cancel user accounts after confirmation and update the account list. | AD-002, DR-010, FR-031 |
| ModelSharePlatform-R007-B | The platform shall allow authenticated administrators to delete illegal questions, answers, datasets, models, blog articles, and blog comments after confirmation, and update the affected data. | AD-002, DR-010, FR-032 |
| ModelSharePlatform-R008 | The platform shall apply security mechanisms that protect core functions and data from malicious operations and common injection attacks. | NFR-001, NFR-002 |
| ModelSharePlatform-R009-A | The platform shall use a consistent minimalist interface, make frequently used operations easy to access, and provide navigation grouping or quick search when needed to locate functions. | NFR-005, NFR-006 |
| ModelSharePlatform-R009-B | The platform shall allow users to switch the interface between Chinese and English. | NFR-012 |
| ModelSharePlatform-R010 | The platform shall keep server-side and front-end data consistent within three seconds. | NFR-004 |
| ModelSharePlatform-R011 | The platform shall be restored to operation within 1 hour after an overload-induced crash. | NFR-011 |
| ModelSharePlatform-R012-A | The platform shall provide modular components and extensible interfaces that support later additions to business capabilities. | NFR-014 |
| ModelSharePlatform-R012-B | The platform shall provide automatic fault identification or partial fault handling without manual intervention. | NFR-013 |
| ModelSharePlatform-R013 | The platform shall support modern web browsers; Internet Explorer is outside the supported browser set. | C-005, C-006 |

## Relaciones

| Origen | Destino | Etiqueta del modelo |
| --- | --- | --- |
| Interfaz web | Interfaz de aplicación | solicitud de operación |
| Interfaz de aplicación | Servicio de cuentas | operación de cuenta y verificación de identidad |
| Interfaz de aplicación | Servicio de preguntas y respuestas | operación de preguntas y respuestas |
| Interfaz de aplicación | Servicio de blogs | operación de artículos y comentarios |
| Interfaz de aplicación | Servicio de catálogo de modelos | operación de catálogo |
| Interfaz de aplicación | Servicio de compra de modelos | compra y descarga de modelos |
| Interfaz de aplicación | Servicio de ejecución de modelos | solicitud de ejecución y consulta de resultados |
| Interfaz de aplicación | Servicio de recomendaciones | registro de navegación y solicitud de recomendaciones |
| Interfaz de aplicación | Servicio de conjuntos de datos | operación de conjuntos de datos |
| Interfaz de aplicación | Servicio de seguimiento | operación de seguimiento |
| Interfaz de aplicación | Servicio de administración | solicitud administrativa confirmada |
| Servicio de cuentas | Repositorio de cuentas | persistencia de cuentas |
| Servicio de cuentas | Servicio de sincronización | notificación de cambios confirmados en cuentas |
| Servicio de preguntas y respuestas | Repositorio de publicaciones | persistencia de preguntas y respuestas |
| Servicio de preguntas y respuestas | Servicio de sincronización | notificación de cambios confirmados en preguntas y respuestas |
| Servicio de blogs | Repositorio de publicaciones | persistencia de artículos y comentarios |
| Servicio de blogs | Servicio de sincronización | notificación de cambios confirmados en blogs |
| Servicio de catálogo de modelos | Repositorio de modelos | persistencia de archivos, metadatos y revisión |
| Servicio de catálogo de modelos | Servicio de sincronización | notificación de cambios confirmados en modelos |
| Servicio de compra de modelos | Servicio de catálogo de modelos | consulta de condiciones de venta y acceso a archivos de compra autorizada |
| Servicio de compra de modelos | Repositorio de compras | registro y consulta de adquisiciones |
| Servicio de compra de modelos | Servicio de sincronización | notificación de compras registradas |
| Servicio de ejecución de modelos | Servicio de catálogo de modelos | consulta de titularidad y acceso al modelo autorizado |
| Servicio de ejecución de modelos | Servicio de compra de modelos | consulta de modelos comprados |
| Servicio de ejecución de modelos | Servicio de conjuntos de datos | acceso a conjuntos de datos de la plataforma |
| Servicio de recomendaciones | Servicio de cuentas | consulta de datos de registro |
| Servicio de recomendaciones | Servicio de catálogo de modelos | consulta de catálogo para recomendaciones |
| Servicio de recomendaciones | Repositorio de historial de navegación | registro y consulta de historial de navegación |
| Servicio de conjuntos de datos | Repositorio de conjuntos de datos | persistencia y consulta de conjuntos de datos |
| Servicio de conjuntos de datos | Servicio de sincronización | notificación de cambios confirmados en conjuntos de datos |
| Servicio de seguimiento | Servicio de cuentas | consulta de perfiles abreviados |
| Servicio de seguimiento | Repositorio de seguimiento | persistencia y consulta de relaciones |
| Servicio de seguimiento | Servicio de sincronización | notificación de cambios confirmados en seguimiento |
| Servicio de administración | Servicio de cuentas | verificación de rol, cancelación de cuenta y consulta de listado |
| Servicio de administración | Servicio de preguntas y respuestas | eliminación administrativa de preguntas y respuestas |
| Servicio de administración | Servicio de blogs | eliminación administrativa de artículos y comentarios |
| Servicio de administración | Servicio de catálogo de modelos | eliminación administrativa de modelos |
| Servicio de administración | Servicio de conjuntos de datos | eliminación administrativa de conjuntos de datos |
| Servicio de sincronización | Interfaz web | actualización de vistas afectadas |
| Supervisión operativa | Interfaz de aplicación | comprobación de disponibilidad de funciones |
| Supervisión operativa | Recuperación operativa | aviso de fallo detectado |
| Recuperación operativa | Interfaz de aplicación | restablecimiento y verificación de operaciones |
