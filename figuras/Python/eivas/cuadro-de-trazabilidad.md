# eivas

Vista compacta de presentación derivada del JSON validado de la evaluación con GPT-6.2-Sol. La figura conserva 12 componentes en 5 capas y 16 relaciones dirigidas.

![Diagrama compacto de eivas](vista-compacta.svg)

## Responsabilidades y trazas declaradas

| Capa | Componente | Responsabilidad declarada | Requisitos curados |
| --- | --- | --- | --- |
| Presentación | Interfaz web de investigación epidemiológica | Capturar los datos de los informes y presentar los registros, su estado de completitud, las sugerencias de investigación, los grafos de asociaciones y agrupamientos, las estadísticas y los mensajes de error o gestión. | eivas-R001, eivas-R002, eivas-R003, eivas-R004, eivas-R005, eivas-R006, eivas-R007, eivas-R009 |
| Presentación | Visualizador geográfico | Representar ubicaciones, recorridos de casos, flujos regionales y mapas de calor, y permitir confirmar en el mapa las ubicaciones correspondientes a direcciones ambiguas. | eivas-R001, eivas-R004, eivas-R006, eivas-R007 |
| Aplicación | Control de solicitudes | Aplicar manejo cifrado a las consultas de información personal, limitar la frecuencia de consultas por IP y validar la estructura de las solicitudes antes de derivarlas. Responder de forma controlada ante entradas anómalas o fuera de especificación. | eivas-R008, eivas-R009 |
| Negocio | Servicio de informes | Formatear y procesar el envío de los informes de investigación con datos básicos del caso, información de la enfermedad, trayectorias y datos opcionales de casos importados. Guardar los registros y sus itinerarios para su consulta y análisis. | eivas-R002 |
| Negocio | Servicio de gestión de casos | Consultar, buscar, ordenar y filtrar registros de casos, aplicar correcciones y adiciones a los registros existentes y devolver su estado de completitud. | eivas-R003 |
| Negocio | Servicio de investigación de itinerarios | Consultar el historial de itinerarios, sugerir ubicaciones detalladas de actividad cuando falten datos por dificultades de recuerdo, preparar las direcciones ambiguas para su confirmación y proporcionar los recorridos de los casos para su visualización. | eivas-R004 |
| Negocio | Servicio de análisis de asociaciones | Filtrar los casos asociados mediante umbrales espaciales y temporales y preparar el grafo de relaciones centrado en el caso confirmado. | eivas-R005 |
| Negocio | Servicio de análisis de brotes | Comprobar la suficiencia y consistencia de los datos de casos para el análisis, devolver errores e indicaciones para gestionar los datos problemáticos y solicitar al módulo de algoritmos los resultados de flujo regional y agrupamiento cuando los datos sean suficientes. | eivas-R006 |
| Negocio | Servicio de estadísticas epidemiológicas | Preparar los datos de mapas de calor, tendencias de temperatura y humedad, distribuciones por edad y ocupación y estadísticas de transporte a partir de los datos pertinentes de casos, paradas y clima. | eivas-R007 |
| Análisis | Módulo de algoritmos | Calcular flujos regionales y agrupamientos a partir de los datos de casos e itinerarios recibidos y devolver los resultados necesarios para representar los mapas y grafos. | eivas-R001, eivas-R006 |
| Datos | Base de datos epidemiológica | Persistir los registros de investigación y los datos de casos, itinerarios, paradas y asociaciones. Proporcionar los datos almacenados para gestión, investigación y análisis. | eivas-R001, eivas-R002, eivas-R003, eivas-R004, eivas-R005, eivas-R006, eivas-R007 |
| Datos | Acceso a datos climáticos | Proporcionar los datos pertinentes de temperatura y humedad para calcular y presentar sus tendencias. | eivas-R007 |

## Catálogo de requisitos

| Identificador curado | Requisito | Identificadores de origen en el SRS |
| --- | --- | --- |
| eivas-R001 | Provide a web application supported by a back-end database for case, itinerary, and association data, an algorithm module for regional flow and clustering analysis, and geographic visualization for locations and paths. | AD-001, AD-002, AD-003, C-001 |
| eivas-R002 | The system shall provide a reporting pipeline that captures, formats, submits, stores, and makes available for analysis epidemiological investigation records including basic case information, disease-related information, itinerary trajectory information, and optional imported-case information. | DR-001, DR-002, DR-003, DR-004, FR-001 |
| eivas-R003 | The system shall support case management by displaying case records, searching, sorting, and filtering them, and by allowing existing case information to be completed or corrected, including the completion-status view. | DR-005, FR-004, FR-005, FR-006, FR-007, FR-008 |
| eivas-R004 | The system shall support itinerary investigation assistance by querying historical itinerary data, prompting detailed activity locations when a case cannot recall them, displaying ambiguous addresses on a map for confirmation, and visualizing case itineraries. | FR-002, FR-003, FR-009 |
| eivas-R005 | The system shall support individual case association analysis by filtering associated cases using spatial and temporal thresholds and by presenting a confirmed-case-centered relationship graph. | DR-006, FR-010, FR-011 |
| eivas-R006 | The system shall support outbreak-level analysis by checking whether case data is sufficient, returning errors and management prompts when data is problematic, and generating regional flow maps and case clustering graphs through the algorithm module. | AD-002, DR-008, FR-012, FR-013 |
| eivas-R007 | Display outbreak heat maps, temperature and humidity trends, age and occupation distributions, and transportation statistics using the relevant case, stopover, and climate data. | DR-007, FR-014, FR-015, FR-016, FR-017, FR-018 |
| eivas-R008 | The system shall protect personal-information queries through encrypted handling and throttle frequent query IPs to reduce resource abuse and protect normal reporting and analysis. | C-004, NFR-004, NFR-005 |
| eivas-R009 | The system shall tolerate abnormal or out-of-spec input without crashing. | NFR-001 |

## Relaciones

| Origen | Destino | Etiqueta del modelo |
| --- | --- | --- |
| Interfaz web de investigación epidemiológica | Visualizador geográfico | composición de vistas geográficas |
| Interfaz web de investigación epidemiológica | Control de solicitudes | envío de solicitudes web |
| Control de solicitudes | Servicio de informes | tramitación de informes |
| Control de solicitudes | Servicio de gestión de casos | consulta y actualización de casos |
| Control de solicitudes | Servicio de investigación de itinerarios | consulta de itinerarios y ubicaciones |
| Control de solicitudes | Servicio de análisis de asociaciones | solicitud de análisis de asociaciones |
| Control de solicitudes | Servicio de análisis de brotes | solicitud de análisis de brotes |
| Control de solicitudes | Servicio de estadísticas epidemiológicas | consulta de estadísticas epidemiológicas |
| Servicio de informes | Base de datos epidemiológica | persistencia de informes e itinerarios |
| Servicio de gestión de casos | Base de datos epidemiológica | lectura y actualización de registros |
| Servicio de investigación de itinerarios | Base de datos epidemiológica | lectura de historial de itinerarios |
| Servicio de análisis de asociaciones | Base de datos epidemiológica | lectura de casos, itinerarios y asociaciones |
| Servicio de análisis de brotes | Módulo de algoritmos | solicitud de cálculo de flujos y agrupamientos |
| Servicio de análisis de brotes | Base de datos epidemiológica | lectura de datos para análisis de brotes |
| Servicio de estadísticas epidemiológicas | Base de datos epidemiológica | lectura de casos y paradas para estadísticas |
| Servicio de estadísticas epidemiológicas | Acceso a datos climáticos | consulta de temperatura y humedad |
