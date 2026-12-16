# Indoor_Fitness_App

Vista compacta de presentación derivada del JSON validado de la evaluación con GPT-6.2-Sol. La figura conserva 11 componentes en 7 capas y 17 relaciones dirigidas.

![Diagrama compacto de Indoor_Fitness_App](vista-compacta.svg)

## Responsabilidades y trazas declaradas

| Capa | Componente | Responsabilidad declarada | Requisitos curados |
| --- | --- | --- | --- |
| Presentación | Interfaz móvil | Presentar la vista previa del plan de hoy y el plan completo, permitir la selección de videos estándar, recoger los objetivos, la condición física y las restricciones del usuario, mostrar la evaluación y las recomendaciones en tiempo real, y ofrecer acceso al historial, al resumen mensual, a los datos personales y a los resultados del entrenamiento. Permitir guardar o compartir el póster e iniciar y controlar la transmisión de la interfaz de ejercicio. | Indoor_Fitness_App-R001, Indoor_Fitness_App-R002, Indoor_Fitness_App-R003, Indoor_Fitness_App-R004, Indoor_Fitness_App-R005, Indoor_Fitness_App-R008 |
| Dispositivo | Captura de video móvil | Capturar el video del ejercicio con la cámara del móvil y entregar los fotogramas al evaluador durante la sesión. | Indoor_Fitness_App-R002 |
| Negocio | Gestión de planes de ejercicio | Proporcionar el plan vigente y su vista previa para hoy, componer planes personalizados a partir de videos estándar seleccionados y generar el plan inicial según los objetivos, la condición física y las restricciones del usuario. Usar las puntuaciones y el estado de la sesión en tiempo real para recomendar o ajustar el plan de ejercicio, la siguiente serie y el descanso. | Indoor_Fitness_App-R001, Indoor_Fitness_App-R003 |
| Negocio | Evaluación de postura | Extraer el esqueleto corporal de los fotogramas en tiempo real, comparar el movimiento observado con la referencia estándar del ejercicio y emitir puntuaciones de postura. | Indoor_Fitness_App-R002 |
| Negocio | Seguimiento de la sesión | Determinar el inicio, el fin y el grado de cumplimiento del entrenamiento a partir de la evaluación del movimiento. Publicar las puntuaciones y el estado en tiempo real y reunir los resultados de la sesión para el historial y los entregables del entrenamiento. | Indoor_Fitness_App-R002, Indoor_Fitness_App-R003, Indoor_Fitness_App-R004, Indoor_Fitness_App-R005 |
| Negocio | Historial y gestión personal | Registrar los resultados de las sesiones, consultar los registros históricos, calcular el resumen mensual y gestionar la información personal y las preferencias de ejercicio. | Indoor_Fitness_App-R005 |
| Servidor | Generación de resultados de entrenamiento | Recopilar y procesar en el servidor los materiales de entrenamiento para generar un póster que se pueda guardar o compartir y un informe profesional con gráficos y explicaciones textuales. | Indoor_Fitness_App-R004 |
| Datos | Catálogo de ejercicios estándar | Proporcionar los videos estándar que se pueden seleccionar para los planes y las referencias de movimiento utilizadas para evaluar la postura. | Indoor_Fitness_App-R001, Indoor_Fitness_App-R002 |
| Datos | Acceso seguro a datos de usuario | Persistir y consultar datos personales, preferencias y registros de entrenamiento con acceso delimitado a los registros autorizados. Proteger los datos de usuario contra divulgación y usar consultas SQL parametrizadas en el límite de acceso a datos. | Indoor_Fitness_App-R005, Indoor_Fitness_App-R007 |
| Integración | Transmisión a dispositivos Android | Descubrir dispositivos Android de transmisión en la misma red local, establecer la conexión con el dispositivo seleccionado y gestionar los comandos y el flujo de la interfaz de ejercicio en tiempo real con la capacidad de respuesta requerida. | Indoor_Fitness_App-R008 |
| Seguridad | Identidad y autorización | Verificar la identidad del usuario y decidir el acceso a cada función protegida según los permisos del rol de administrador o de usuario ordinario. | Indoor_Fitness_App-R006 |

## Catálogo de requisitos

| Identificador curado | Requisito | Identificadores de origen en el SRS |
| --- | --- | --- |
| Indoor_Fitness_App-R001 | The system shall present today's exercise plan preview and the full exercise plan in the app, and allow users to assemble a custom exercise plan from selected standard videos. | DR-001, FR-001, FR-002 |
| Indoor_Fitness_App-R002 | The system shall capture exercise video through the mobile camera, perform real-time skeleton extraction and comparison with standard movements for posture scoring, display the real-time exercise evaluation interface, and monitor exercise state to determine training start/end and completion. | AD-001, C-001, DR-003, DR-004, FR-003, FR-004, FR-005, FR-006, NFR-002, NFR-003, NFR-004, NFR-005, NFR-006, NFR-007 |
| Indoor_Fitness_App-R003 | The system shall create a training plan from the user's goals, physical condition, and restrictions, and then recommend or adjust the exercise plan, next set plan, and rest plan based on evaluation results and real-time exercise state. | AD-003, DR-005, FR-007, FR-008, NFR-008 |
| Indoor_Fitness_App-R004 | The system shall collect and process training materials on the server to generate a training summary poster that can be saved or shared and a professional training report with charts and textual explanations. | AD-003, DR-006, FR-009, FR-010, NFR-009 |
| Indoor_Fitness_App-R005 | The system shall provide history and personal-management functions for viewing exercise history and monthly overview, maintaining personal information and exercise preferences, and accessing historical training records. | DR-002, DR-007, FR-011, FR-012 |
| Indoor_Fitness_App-R006 | The system shall verify user identity and enforce distinct administrator and ordinary-user permissions for protected functions. | FR-013 |
| Indoor_Fitness_App-R007 | The system shall protect user data against leakage and prevent SQL injection at the data-access boundary. | AD-005, NFR-012, NFR-013 |
| Indoor_Fitness_App-R008 | The system shall discover Android casting devices on the same LAN, establish a connection, and cast the exercise interface in real time, including command and stream handling that meets the required responsiveness. | AD-002, C-002, DR-008, FR-014, FR-015, NFR-010, NFR-011 |

## Relaciones

| Origen | Destino | Etiqueta del modelo |
| --- | --- | --- |
| Interfaz móvil | Gestión de planes de ejercicio | consulta y personalización del plan |
| Interfaz móvil | Captura de video móvil | control de captura |
| Interfaz móvil | Generación de resultados de entrenamiento | obtención del póster y del informe |
| Interfaz móvil | Historial y gestión personal | consulta del historial y gestión de datos personales |
| Interfaz móvil | Identidad y autorización | verificación de identidad |
| Interfaz móvil | Transmisión a dispositivos Android | comandos de transmisión y flujo de la interfaz de ejercicio |
| Gestión de planes de ejercicio | Catálogo de ejercicios estándar | consulta de videos estándar |
| Captura de video móvil | Evaluación de postura | flujo de fotogramas |
| Evaluación de postura | Catálogo de ejercicios estándar | consulta de la referencia de movimiento |
| Evaluación de postura | Seguimiento de la sesión | resultados de evaluación del movimiento |
| Seguimiento de la sesión | Interfaz móvil | actualización de puntuación y estado en tiempo real |
| Seguimiento de la sesión | Gestión de planes de ejercicio | evaluación y estado en tiempo real para ajustar el plan |
| Seguimiento de la sesión | Generación de resultados de entrenamiento | entrega de materiales de entrenamiento |
| Seguimiento de la sesión | Historial y gestión personal | registro de resultados de la sesión |
| Generación de resultados de entrenamiento | Identidad y autorización | verificación de permisos de acceso a los resultados |
| Historial y gestión personal | Identidad y autorización | verificación de permisos para operaciones protegidas |
| Historial y gestión personal | Acceso seguro a datos de usuario | lectura y escritura autorizadas de datos de usuario |
