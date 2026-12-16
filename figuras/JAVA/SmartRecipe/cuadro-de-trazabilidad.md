# SmartRecipe

Vista compacta de presentación derivada del JSON validado de la evaluación con GPT-6.2-Sol. La figura conserva 25 componentes en 5 capas y 49 relaciones dirigidas.

![Diagrama compacto de SmartRecipe](vista-compacta.svg)

## Responsabilidades y trazas declaradas

| Capa | Componente | Responsabilidad declarada | Requisitos curados |
| --- | --- | --- | --- |
| Presentación | Cliente móvil | Ofrecer una interfaz para Android e iOS con un flujo claro de selección y envío de fotos, consulta de recetas y presentación de ingredientes, pasos y mensajes de rechazo. Mostrar las ubicaciones de comercios en un mapa al consultar contenido comunitario o comercial y mantener la disposición visual desacoplada de las interfaces del backend. | SmartRecipe-R002, SmartRecipe-R009, SmartRecipe-R011, SmartRecipe-R012-A, SmartRecipe-R014-C |
| Presentación | Procesador local de imágenes | Preprocesar y validar en el dispositivo las fotos destinadas al reconocimiento antes de enviarlas al backend, y comunicar al cliente las causas de rechazo local. | SmartRecipe-R002, SmartRecipe-R012-A |
| Aplicación | Interfaz de aplicación del backend | Exponer contratos extensibles para el cliente móvil, asociar las solicitudes protegidas con la identidad validada, comprobar la estructura de las entradas y limitar las respuestas a datos autorizados. | SmartRecipe-R001-A, SmartRecipe-R011, SmartRecipe-R013-A, SmartRecipe-R013-B, SmartRecipe-R014-C |
| Negocio | Servicio de identidad y acceso | Registrar usuarios, verificar cuenta, contraseña y código en el inicio de sesión, y validar la identidad seleccionada, el estado de sesión y los permisos requeridos para cada operación protegida. | SmartRecipe-R001-A, SmartRecipe-R001-B, SmartRecipe-R005, SmartRecipe-R008, SmartRecipe-R013-A |
| Negocio | Servicio de administración de cuentas | Exigir identidad administrativa autenticada antes de ejecutar operaciones por lotes sobre cuentas de usuario y rechazar solicitudes sin los permisos requeridos. | SmartRecipe-R001-B |
| Negocio | Servicio de reconocimiento de alimentos | Atender solicitudes de usuarios autenticados, validar la imagen recibida, ejecutar la inferencia, devolver un motivo de rechazo cuando la imagen no contiene comida y combinar el resultado válido con recetas que incluyan ingredientes y pasos. | SmartRecipe-R002, SmartRecipe-R007, SmartRecipe-R013-B |
| Negocio | Motor de inferencia de alimentos | Ejecutar el modelo en el backend y devolver una clasificación de alimento o un resultado que permita rechazar la imagen como ajena al dominio alimentario. | SmartRecipe-R002 |
| Negocio | Servicio de búsqueda de recetas | Buscar recetas por palabras clave para usuarios autenticados, ordenar las coincidencias por relevancia, informar cuando no existan resultados y registrar la actividad de búsqueda. | SmartRecipe-R003, SmartRecipe-R007 |
| Negocio | Servicio de análisis nutricional | Calcular el aporte nutricional y calórico de las recetas reconocidas, evaluar sus pares de ingredientes según las reglas almacenadas y devolver las advertencias aplicables. | SmartRecipe-R004-A, SmartRecipe-R004-B, SmartRecipe-R007 |
| Negocio | Servicio de planificación y seguimiento dietético | Combinar datos de recetas, nutrición y salud personal para generar consejos y planes con metas calóricas por comida según las necesidades y condiciones del usuario. Registrar el seguimiento diario y, al cerrar el ciclo, usarlo para evaluar la dieta, analizar las calorías y generar consejos posteriores. | SmartRecipe-R004-C, SmartRecipe-R004-D, SmartRecipe-R013-A |
| Negocio | Servicio de envíos y moderación | Validar los envíos de texto e imágenes de usuarios autenticados, gestionar la aprobación o el rechazo por administradores autorizados, comunicar el resultado al autor y habilitar la distribución comunitaria del contenido aprobado. | SmartRecipe-R005, SmartRecipe-R007, SmartRecipe-R013-A, SmartRecipe-R013-B |
| Negocio | Servicio de comunidad | Distribuir y listar recetas compartidas aprobadas, aceptar y registrar reacciones y comentarios sobre ellas y asociar la información comercial pertinente al contenido comunitario. | SmartRecipe-R005, SmartRecipe-R006, SmartRecipe-R009 |
| Negocio | Servicio de recomendaciones | Generar recomendaciones de recetas o usuarios a partir de características de recomendación, el historial de consultas, búsquedas, análisis y comparticiones, y las relaciones de seguimiento. Guardar las recomendaciones generadas. | SmartRecipe-R007 |
| Negocio | Servicio de administración de contenido | Verificar los permisos administrativos y gestionar el alta de recetas en el catálogo, la carga de conjuntos de datos y la atención de comentarios de usuarios. | SmartRecipe-R008, SmartRecipe-R013-B |
| Datos | Repositorio de identidad | Persistir perfiles, roles y estados de sesión, restringir el acceso a datos de cuenta y aplicar las modificaciones autorizadas de cuentas. | SmartRecipe-R001-A, SmartRecipe-R001-B, SmartRecipe-R013-A |
| Datos | Repositorio de recetas | Persistir el catálogo de recetas con sus ingredientes y pasos, proporcionar consultas de candidatos por palabras clave o por resultado de reconocimiento y aceptar altas administrativas validadas. | SmartRecipe-R002, SmartRecipe-R003, SmartRecipe-R004-A, SmartRecipe-R004-B, SmartRecipe-R004-C, SmartRecipe-R008, SmartRecipe-R014-A |
| Datos | Repositorio de nutrición y restricciones | Conservar y consultar los datos nutricionales y calóricos por ingrediente y las reglas de restricción por pares de ingredientes. | SmartRecipe-R004-A, SmartRecipe-R004-B, SmartRecipe-R004-C |
| Datos | Repositorio de salud y seguimiento | Conservar perfiles de salud, registros de análisis, planes y seguimientos diarios vinculados al usuario, con acceso limitado a las operaciones autorizadas. | SmartRecipe-R004-C, SmartRecipe-R004-D, SmartRecipe-R013-A |
| Datos | Repositorio de comunidad | Guardar de forma atómica el texto, las imágenes y el estado inicial de revisión de cada envío validado. Persistir las decisiones, permitir el acceso privado al expediente del envío y exponer a la comunidad el contenido aprobado con sus reacciones y comentarios. | SmartRecipe-R005, SmartRecipe-R006, SmartRecipe-R013-A, SmartRecipe-R013-B |
| Datos | Repositorio de actividad y recomendaciones | Conservar las características de recomendación, los historiales requeridos, las relaciones de seguimiento y las recomendaciones generadas, con acceso restringido a los datos asociados a usuarios. | SmartRecipe-R007, SmartRecipe-R013-A |
| Datos | Repositorio de comercios | Conservar la información de los comercios y sus coordenadas geográficas y devolverlas para las vistas comunitarias o comerciales que muestran ubicaciones. | SmartRecipe-R009 |
| Datos | Caché del backend | Reutilizar datos de lectura frecuente del catálogo para acelerar su procesamiento e invalidar las entradas afectadas por cambios confirmados. | SmartRecipe-R014-A |
| Datos | Adaptador de persistencia | Proporcionar almacenamiento duradero, validar escrituras y confirmar de forma atómica las actualizaciones compuestas. Aislar las representaciones persistentes de los contratos de aplicación y limitar el acceso a datos personales y fotografías a operaciones autorizadas. | SmartRecipe-R012-B, SmartRecipe-R013-A, SmartRecipe-R013-B, SmartRecipe-R014-C |
| Datos | Repositorio de operaciones administrativas | Guardar los conjuntos de datos cargados y conservar los comentarios de usuarios junto con el estado de su atención administrativa. | SmartRecipe-R008 |
| Operaciones | Arranque y recuperación del backend | Iniciar el backend en sistemas operativos de uso común mediante una configuración portable y permitir su reinicio inmediato tras fallos no físicos, reabriendo el estado persistente confirmado y reconstruyendo la caché según se consulte el catálogo. | SmartRecipe-R012-B, SmartRecipe-R014-A, SmartRecipe-R014-B |

## Catálogo de requisitos

| Identificador curado | Requisito | Identificadores de origen en el SRS |
| --- | --- | --- |
| SmartRecipe-R001-A | The system shall support user registration and user or administrator login using account, password, and verification code, validate the selected identity and permissions, and persist user profiles, role information, and login-state data. | DR-001, DR-002, FR-001, FR-002 |
| SmartRecipe-R001-B | The system shall allow authenticated administrators to manage user accounts in batches and reject unauthorized access to management functions. | FR-002, NFR-007 |
| SmartRecipe-R002 | The system shall allow logged-in users to submit food photos, preprocess and validate images locally, run backend model inference, and combine the results with recipe data to return recipes including ingredients and cooking steps; non-food images shall be rejected with explanatory feedback. | AD-001, AD-002, FR-003 |
| SmartRecipe-R003 | The system shall allow logged-in users to search recipes by keywords, return matching recipes ranked by relevance, and indicate when no matching recipe is found. | AD-001, FR-004 |
| SmartRecipe-R004-A | The system shall analyze recognized recipes using recipe and nutrition data to provide nutritional information and calorie assessment, and shall retain ingredient calorie data used in the analysis. | AD-003, DR-012, FR-005 |
| SmartRecipe-R004-B | The system shall store ingredient-pair food-combination restriction rules and use them to provide food-combination warnings for recipes. | DR-013 |
| SmartRecipe-R004-C | The system shall retain users' health profiles and health-analysis records, combine recipe, nutrition, and personal health data to generate personalized nutrition advice, and create diet plans with calorie targets for each meal based on user needs and physical conditions. | AD-003, DR-005, DR-006, DR-007, FR-006, FR-007 |
| SmartRecipe-R004-D | The system shall record daily diet-plan check-ins and provide an overall diet evaluation, calorie analysis, and subsequent advice based on the check-in records after the plan cycle. | FR-008 |
| SmartRecipe-R005 | The system shall allow logged-in users to submit recipe text and images for administrator approval or rejection, persist the content and review status, publish and distribute approved content to the community, and return the review outcome to the submitter. | AD-005, DR-003, DR-004, FR-009, FR-013 |
| SmartRecipe-R006 | The system shall allow users to browse shared recipe content, like and comment on it, and persist the resulting interaction records. | DR-011, FR-010 |
| SmartRecipe-R007 | The system shall retain recommendation features and user query, search, recipe-analysis, and sharing history, and use these records together with user follows to generate and retain recipe or user recommendations. | AD-004, DR-008, DR-009, DR-014, FR-011 |
| SmartRecipe-R008 | The system shall allow authenticated administrators to add recipes to the recipe database, upload datasets, and handle user feedback. | FR-012, FR-014 |
| SmartRecipe-R009 | The system shall retain merchant information and geographic coordinates and display merchant locations on a map when users access community sharing or merchant-related content. | DR-010, FR-015 |
| SmartRecipe-R011 | The system shall provide a mobile client interface that communicates with backend services and is usable on common Android and iOS terminals. | C-002, C-003, NFR-012 |
| SmartRecipe-R012-A | The mobile interface shall provide clear, simple, and smooth workflows for uploading photos and obtaining recipe information. | NFR-001, NFR-002 |
| SmartRecipe-R012-B | The system shall be immediately restartable after non-hardware faults and preserve persistent data across the restart. | NFR-005, NFR-009 |
| SmartRecipe-R013-A | The system shall protect user personal information and uploaded photos from disclosure to third parties. | NFR-006 |
| SmartRecipe-R013-B | The system shall reject improper operations and invalid data writes, and perform image and recipe uploads atomically so incomplete recipe entries are not created. | NFR-008, NFR-010 |
| SmartRecipe-R014-A | The backend shall cache data to improve processing performance. | NFR-004 |
| SmartRecipe-R014-B | The backend shall be deployable on mainstream operating systems. | NFR-011 |
| SmartRecipe-R014-C | The system shall allow its data representations, backend interfaces, and frontend layout to be modified and extended for future business growth. | NFR-013, NFR-014 |

## Relaciones

| Origen | Destino | Etiqueta del modelo |
| --- | --- | --- |
| Cliente móvil | Procesador local de imágenes | local_image_preprocessing |
| Cliente móvil | Interfaz de aplicación del backend | backend_service_request |
| Interfaz de aplicación del backend | Servicio de identidad y acceso | identity_and_permission_validation |
| Interfaz de aplicación del backend | Servicio de administración de cuentas | batch_account_management |
| Interfaz de aplicación del backend | Servicio de reconocimiento de alimentos | photo_recognition_request |
| Interfaz de aplicación del backend | Servicio de búsqueda de recetas | keyword_search_request |
| Interfaz de aplicación del backend | Servicio de análisis nutricional | recipe_analysis_request |
| Interfaz de aplicación del backend | Servicio de planificación y seguimiento dietético | diet_planning_and_check_in |
| Interfaz de aplicación del backend | Servicio de envíos y moderación | submission_and_review |
| Interfaz de aplicación del backend | Servicio de comunidad | community_browsing_and_interaction |
| Interfaz de aplicación del backend | Servicio de recomendaciones | recommendation_request |
| Interfaz de aplicación del backend | Servicio de administración de contenido | content_administration |
| Interfaz de aplicación del backend | Repositorio de comercios | merchant_location_lookup |
| Servicio de identidad y acceso | Repositorio de identidad | repository |
| Servicio de administración de cuentas | Servicio de identidad y acceso | administrator_authorization |
| Servicio de administración de cuentas | Repositorio de identidad | batch_account_update |
| Repositorio de identidad | Adaptador de persistencia | durable_storage |
| Servicio de reconocimiento de alimentos | Motor de inferencia de alimentos | model_inference |
| Servicio de reconocimiento de alimentos | Repositorio de recetas | recognized_recipe_lookup |
| Servicio de reconocimiento de alimentos | Repositorio de actividad y recomendaciones | query_history_recording |
| Servicio de búsqueda de recetas | Repositorio de recetas | keyword_recipe_lookup |
| Servicio de búsqueda de recetas | Repositorio de actividad y recomendaciones | search_history_recording |
| Repositorio de recetas | Caché del backend | catalog_cache_lookup_and_invalidation |
| Repositorio de recetas | Adaptador de persistencia | durable_storage |
| Servicio de análisis nutricional | Repositorio de recetas | recipe_ingredient_lookup |
| Servicio de análisis nutricional | Repositorio de nutrición y restricciones | nutrition_and_restriction_lookup |
| Servicio de análisis nutricional | Repositorio de actividad y recomendaciones | analysis_history_recording |
| Repositorio de nutrición y restricciones | Adaptador de persistencia | durable_storage |
| Servicio de planificación y seguimiento dietético | Repositorio de recetas | diet_recipe_lookup |
| Servicio de planificación y seguimiento dietético | Repositorio de nutrición y restricciones | ingredient_nutrition_lookup |
| Servicio de planificación y seguimiento dietético | Repositorio de salud y seguimiento | repository |
| Repositorio de salud y seguimiento | Adaptador de persistencia | durable_storage |
| Servicio de envíos y moderación | Servicio de identidad y acceso | submission_and_review_authorization |
| Servicio de envíos y moderación | Servicio de comunidad | approved_content_distribution |
| Servicio de envíos y moderación | Repositorio de comunidad | atomic_submission_and_review_persistence |
| Servicio de envíos y moderación | Repositorio de actividad y recomendaciones | sharing_history_recording |
| Servicio de comunidad | Repositorio de comunidad | approved_content_lookup_and_interaction_persistence |
| Servicio de comunidad | Repositorio de comercios | community_merchant_location_lookup |
| Repositorio de comunidad | Adaptador de persistencia | atomic_durable_storage |
| Servicio de recomendaciones | Repositorio de actividad y recomendaciones | recommendation_inputs_and_results |
| Repositorio de actividad y recomendaciones | Adaptador de persistencia | durable_storage |
| Servicio de administración de contenido | Servicio de identidad y acceso | administrator_authorization |
| Servicio de administración de contenido | Repositorio de recetas | recipe_creation |
| Servicio de administración de contenido | Repositorio de operaciones administrativas | dataset_and_feedback_persistence |
| Repositorio de comercios | Adaptador de persistencia | durable_storage |
| Arranque y recuperación del backend | Interfaz de aplicación del backend | backend_interface_startup |
| Arranque y recuperación del backend | Caché del backend | cache_initialization |
| Arranque y recuperación del backend | Adaptador de persistencia | persistent_state_reopening |
| Repositorio de operaciones administrativas | Adaptador de persistencia | durable_storage |
