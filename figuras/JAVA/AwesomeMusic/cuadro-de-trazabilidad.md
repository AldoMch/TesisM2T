# AwesomeMusic

Vista compacta de presentación derivada del JSON validado de la evaluación con GPT-6.2-Sol. La figura conserva 16 componentes en 5 capas y 32 relaciones dirigidas.

![Diagrama compacto de AwesomeMusic](vista-compacta.svg)

## Responsabilidades y trazas declaradas

| Capa | Componente | Responsabilidad declarada | Requisitos curados |
| --- | --- | --- | --- |
| Presentación | Interfaz web | Presentar flujos sencillos con instrucciones, avisos y orientación para principiantes. Permitir elegir un modelo y música de origen, solicitar la generación y cargar la partitura resultante. Mostrar la respuesta de las operaciones y mantener accesibles las funciones disponibles durante fallos parciales. | AwesomeMusic-R001, AwesomeMusic-R002, AwesomeMusic-R003, AwesomeMusic-R004, AwesomeMusic-R005, AwesomeMusic-R010, AwesomeMusic-R014, AwesomeMusic-R015 |
| Aplicación | Planificador de tareas | Encolar tareas diarias y solicitadas por usuarios. Despachar trabajos de entrenamiento, clasificación, recomendación y generación, consultar periódicamente su estado, registrar su ejecución y gestionar reintentos. Recibir avisos de conversión fallida durante el entrenamiento y reflejar el fallo en el estado del trabajo. | AwesomeMusic-R003, AwesomeMusic-R006, AwesomeMusic-R007, AwesomeMusic-R008, AwesomeMusic-R010 |
| Negocio | Servicio de cuentas e identidad | Registrar cuentas e iniciar sesión. Validar la identidad, comprobar si la cuenta ya existe y devolver información sobre los fallos de registro o inicio de sesión. | AwesomeMusic-R001 |
| Negocio | Servicio de partituras | Recibir cargas de partituras generadas y guardarlas de forma persistente. Buscar por nombre de canción, proporcionar las listas de popularidad de partituras y entregar las partituras solicitadas para su descarga. | AwesomeMusic-R003, AwesomeMusic-R004 |
| Negocio | Servicio de listas de popularidad | Calcular y actualizar las listas de popularidad de partituras y usuarios mediante las reglas de atención y popularidad. | AwesomeMusic-R004, AwesomeMusic-R009 |
| Negocio | Servicio de favoritos, seguimientos y listas | Añadir y quitar partituras de favoritos, seguir y dejar de seguir a usuarios, marcar modelos como favoritos y gestionar listas personales de modelos. Guardar los cambios y proporcionar las preferencias para recomendaciones personalizadas. | AwesomeMusic-R002, AwesomeMusic-R005 |
| Negocio | Servicio de recomendaciones | Generar y proporcionar listas personalizadas a partir de favoritos, seguimientos e información de similitud. Usar una selección aleatoria cuando el usuario carezca de lista de reproducción. | AwesomeMusic-R005, AwesomeMusic-R010 |
| Negocio | Servicio de resultados y recuperación | Recibir avisos de conversión fallida de generación y clasificación. Restaurar los parámetros del modelo afectado cuando la generación informa dos intentos fallidos de conversión y registrar la incidencia de clasificación. | AwesomeMusic-R007, AwesomeMusic-R008, AwesomeMusic-R010 |
| Algoritmos | Servicio de clasificación de partituras | Generar representaciones para todas las partituras, clasificarlas mediante esas representaciones, guardar sus etiquetas y avisar al backend si falla una conversión MIDI. | AwesomeMusic-R008, AwesomeMusic-R010 |
| Algoritmos | Servicio de entrenamiento de modelos | Ejecutar el entrenamiento diario y actualizar los modelos de generación por usuario a partir de sus listas de reproducción. Convertir MIDI a ABC como preprocesamiento, guardar los parámetros del modelo y avisar al planificador si falla la conversión. | AwesomeMusic-R006, AwesomeMusic-R010 |
| Algoritmos | Módulo de generación de partituras | Convertir la partitura semilla, extraer una semilla por pista y usar el modelo seleccionado para generar una partitura MIDI. Reintentar una conversión fallida y avisar al backend para restaurar los parámetros del modelo si fallan ambos intentos. | AwesomeMusic-R003, AwesomeMusic-R007, AwesomeMusic-R010 |
| Datos | Repositorio de cuentas y preferencias | Persistir y consultar cuentas, favoritos, seguimientos y listas personales de modelos. Proporcionar acceso a las listas de reproducción de los usuarios. | AwesomeMusic-R001, AwesomeMusic-R002, AwesomeMusic-R005, AwesomeMusic-R006, AwesomeMusic-R014 |
| Datos | Repositorio de parámetros de modelos | Guardar los parámetros de los modelos de generación por usuario, proporcionar los parámetros del modelo seleccionado para generar partituras y conservar los parámetros previos necesarios para su restauración. | AwesomeMusic-R003, AwesomeMusic-R006, AwesomeMusic-R007, AwesomeMusic-R014 |
| Datos | Repositorio de partituras y popularidad | Persistir archivos de partituras y metadatos de búsqueda, guardar etiquetas de clasificación y listas de popularidad de partituras y usuarios, y proporcionar acceso a la información de similitud entre partituras. | AwesomeMusic-R003, AwesomeMusic-R004, AwesomeMusic-R005, AwesomeMusic-R008, AwesomeMusic-R009, AwesomeMusic-R014 |
| Datos | Almacenamiento replicado | Mantener réplicas de los datos persistentes y atender operaciones mediante las réplicas disponibles durante fallos parciales. | AwesomeMusic-R014 |
| Datos | Almacén de tareas | Mantener la cola de trabajos y conservar sus estados, intentos y registros de ejecución. | AwesomeMusic-R010, AwesomeMusic-R014 |

## Catálogo de requisitos

| Identificador curado | Requisito | Identificadores de origen en el SRS |
| --- | --- | --- |
| AwesomeMusic-R001 | The system shall support user account registration and login with identity validation, duplicate-account checks, and failure feedback. | DR-001, FR-001, FR-002, NFR-001, NFR-002 |
| AwesomeMusic-R002 | The system shall support favoriting and unfavoriting scores, following and unfollowing users, and favoriting models and managing personal model lists, and shall persist the corresponding favorite and follow records. | DR-002, DR-003, DR-005, FR-003, FR-004, FR-007 |
| AwesomeMusic-R003 | The system shall support web-based score generation from a selected model and source music, and support uploading generated scores for persistent storage. | DR-004, FR-005, FR-006 |
| AwesomeMusic-R004 | The system shall support score search by song name, hot-chart browsing, and score download as content discovery and retrieval functions. | DR-007, FR-009, FR-010, FR-011 |
| AwesomeMusic-R005 | The system shall support retrieving personalized recommendation lists based on user favorites, follows, and similarity information, with random fallback when no playlist exists. | DR-006, DR-012, FR-008, FR-015 |
| AwesomeMusic-R006 | The algorithm service shall support daily training and update of per-user generation models from user playlists, including midi-to-abc preprocessing, model-parameter persistence, and exception notification to the scheduler when midi conversion fails. | C-004, DR-008, DR-009, DR-010, DR-011, FR-012, NFR-012 |
| AwesomeMusic-R007 | The algorithm module shall generate a MIDI score from a seed score through conversion, track-seed extraction, and generation, retry failed conversion, and notify the backend to restore model parameters after two failed attempts. | C-007, DR-008, DR-009, DR-010, DR-011, FR-013, NFR-007, NFR-013 |
| AwesomeMusic-R008 | The algorithm service shall support classifying all scores using generated score representations, persisting classification labels, and notifying the backend when midi conversion fails. | DR-012, DR-013, FR-014, NFR-014 |
| AwesomeMusic-R009 | The system shall update score hot charts and user hot charts based on attention and popularity rules. | DR-016, FR-018 |
| AwesomeMusic-R010 | The scheduling module shall orchestrate daily and user-triggered tasks through queue submission, status polling, logging, and retry handling for training, classification, recommendation, and generation jobs. | C-013, C-014, DR-014, DR-015, FR-016, FR-017 |
| AwesomeMusic-R014 | The system shall use replicated storage and remain usable during partial failures. | NFR-021, NFR-022 |
| AwesomeMusic-R015 | The system shall present simple, beginner-friendly interactions with instructions, prompts, and guidance. | C-008, NFR-018, NFR-019 |

## Relaciones

| Origen | Destino | Etiqueta del modelo |
| --- | --- | --- |
| Servicio de clasificación de partituras | Repositorio de partituras y popularidad | lectura_de_partituras_y_persistencia_de_etiquetas |
| Servicio de clasificación de partituras | Servicio de resultados y recuperación | aviso_de_fallo_de_conversion |
| Repositorio de cuentas y preferencias | Almacenamiento replicado | persistencia_replicada |
| Servicio de entrenamiento de modelos | Repositorio de cuentas y preferencias | lectura_de_listas_de_reproduccion_para_entrenamiento |
| Servicio de entrenamiento de modelos | Repositorio de parámetros de modelos | persistencia_de_parametros_entrenados |
| Servicio de entrenamiento de modelos | Repositorio de partituras y popularidad | lectura_de_partituras_para_entrenamiento |
| Servicio de entrenamiento de modelos | Planificador de tareas | aviso_de_fallo_de_conversion |
| Módulo de generación de partituras | Repositorio de parámetros de modelos | lectura_de_parametros_del_modelo_seleccionado |
| Módulo de generación de partituras | Servicio de resultados y recuperación | aviso_para_restaurar_parametros_tras_dos_intentos |
| Servicio de cuentas e identidad | Repositorio de cuentas y preferencias | consulta_y_persistencia_de_cuentas |
| Repositorio de parámetros de modelos | Almacenamiento replicado | persistencia_replicada |
| Servicio de partituras | Repositorio de partituras y popularidad | almacenamiento_y_recuperacion_de_partituras_y_listas |
| Repositorio de partituras y popularidad | Almacenamiento replicado | persistencia_replicada |
| Planificador de tareas | Servicio de clasificación de partituras | despacho_y_consulta_de_estado_de_clasificacion |
| Planificador de tareas | Servicio de entrenamiento de modelos | despacho_y_consulta_de_estado_de_entrenamiento |
| Planificador de tareas | Módulo de generación de partituras | despacho_y_consulta_de_estado_de_generacion |
| Planificador de tareas | Servicio de recomendaciones | despacho_y_consulta_de_estado_de_recomendacion |
| Planificador de tareas | Almacén de tareas | gestion_de_cola_estados_intentos_y_registros |
| Servicio de listas de popularidad | Repositorio de cuentas y preferencias | consulta_de_favoritos_y_seguimientos_para_las_listas |
| Servicio de listas de popularidad | Repositorio de partituras y popularidad | consulta_de_partituras_y_actualizacion_de_listas_de_popularidad |
| Servicio de favoritos, seguimientos y listas | Repositorio de cuentas y preferencias | consulta_y_persistencia_de_preferencias |
| Servicio de recomendaciones | Repositorio de cuentas y preferencias | consulta_de_listas_de_reproduccion |
| Servicio de recomendaciones | Repositorio de partituras y popularidad | consulta_de_similitud_y_seleccion_aleatoria |
| Servicio de recomendaciones | Servicio de favoritos, seguimientos y listas | consulta_de_favoritos_y_seguimientos |
| Servicio de resultados y recuperación | Repositorio de parámetros de modelos | restauracion_de_parametros_anteriores |
| Servicio de resultados y recuperación | Almacén de tareas | registro_de_incidencias_de_conversion |
| Almacén de tareas | Almacenamiento replicado | persistencia_replicada |
| Interfaz web | Servicio de cuentas e identidad | registro_e_inicio_de_sesion |
| Interfaz web | Servicio de partituras | carga_busqueda_consulta_y_descarga |
| Interfaz web | Planificador de tareas | solicitud_y_consulta_de_trabajos |
| Interfaz web | Servicio de favoritos, seguimientos y listas | gestion_de_favoritos_seguimientos_y_listas |
| Interfaz web | Servicio de recomendaciones | consulta_de_recomendaciones |
