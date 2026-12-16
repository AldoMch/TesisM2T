# mytorch

Vista compacta de presentación derivada del JSON validado de la evaluación con GPT-6.2-Sol. La figura conserva 12 componentes en 7 capas y 29 relaciones dirigidas.

![Diagrama compacto de mytorch](vista-compacta.svg)

## Responsabilidades y trazas declaradas

| Capa | Componente | Responsabilidad declarada | Requisitos curados |
| --- | --- | --- | --- |
| Presentación | Interfaz visual | Permitir configurar la estructura y los parámetros del modelo, iniciar el entrenamiento y la inferencia y solicitar la detención del entrenamiento. Mostrar el progreso y los resultados con retroalimentación en tiempo real, ayuda contextual y orientación para resolver fallos. | mytorch-R001, mytorch-R003, mytorch-R007, mytorch-R009, mytorch-R010 |
| Aplicación | Servicios NNE para la interfaz visual | Extender el código NNE existente para exponer operaciones de inicialización, configuración y gestión de modelos, entrenamiento e inferencia. Coordinar su ejecución y transmitir a la interfaz visual el progreso, los resultados y los errores. Aplicar los controles de protección de datos en las operaciones expuestas. | mytorch-R001, mytorch-R003, mytorch-R004, mytorch-R006, mytorch-R007, mytorch-R009, mytorch-R010, mytorch-R011 |
| Dominio | Configuración e inicialización de modelos | Validar y guardar la estructura y los parámetros de los modelos. Crear e inicializar modelos con el método de inicialización de pesos seleccionado y gestionar las definiciones clásicas integradas para que puedan registrarse en la API NNE, configurarse y entrenarse. | mytorch-R001, mytorch-R006, mytorch-R007 |
| Dominio | Preparación de conjuntos de datos | Cargar conjuntos de datos predefinidos e inicializar los cargadores para entrenamiento e inferencia. Aplicar las opciones de preprocesamiento, aumento de datos y división según la configuración. | mytorch-R002, mytorch-R003, mytorch-R004 |
| Dominio | Flujo de entrenamiento y evaluación | Entrenar el modelo en MyTorch con la configuración del usuario y comprobar las solicitudes de detención durante la ejecución. Al completar el entrenamiento, evaluar el modelo y guardar el modelo entrenado y los resultados de evaluación. Emitir el progreso y registrar el historial de ejecución. | mytorch-R003, mytorch-R007, mytorch-R008, mytorch-R009, mytorch-R010 |
| Dominio | Flujo de inferencia | Crear el flujo de inferencia, inicializar los cargadores, cargar el modelo por su dirección y ejecutar en MyTorch la propagación hacia adelante sobre el conjunto objetivo. Devolver los resultados o los errores de carga, emitir el progreso y registrar la ejecución. | mytorch-R004, mytorch-R007, mytorch-R008, mytorch-R009, mytorch-R010 |
| Ejecución | Integración con MyTorch | Invocar el framework MyTorch desde el back end para construir e inicializar modelos y ejecutar entrenamiento, evaluación e inferencia. Integrar las operaciones matriciales aceleradas de forma compatible con el framework existente. | mytorch-R003, mytorch-R004, mytorch-R005, mytorch-R006, mytorch-R007 |
| Ejecución | Cómputo matricial en GPU | Detectar y configurar automáticamente los recursos GPU y exponer una API sencilla y compatible para ejecutar operaciones matriciales aceleradas. Mejorar la eficiencia del entrenamiento cuando se use la GPU y reportar sus excepciones y métricas de ejecución. | mytorch-R005, mytorch-R010 |
| Datos | Repositorio local SQLite | Conservar en SQLite local las configuraciones, los modelos, los conjuntos de datos, los resultados de evaluación, los registros de entrenamiento e inferencia y el historial. Aplicar controles de confidencialidad e integridad a los datos de usuarios y modelos durante el almacenamiento y la recuperación. | mytorch-R001, mytorch-R003, mytorch-R008, mytorch-R010, mytorch-R011 |
| Datos | Respaldo y recuperación | Generar respaldos automáticos de la base local y coordinar su restauración automática o a solicitud manual. Verificar la integridad de los respaldos y preservar la confidencialidad de los datos respaldados. | mytorch-R008, mytorch-R011 |
| Seguridad | Protección de datos de usuarios y modelos | Proporcionar controles de confidencialidad e integridad para el acceso, el intercambio, la persistencia y el respaldo de los datos de usuarios y modelos. Aplicar las obligaciones pertinentes de privacidad y los estándares aplicables al tratamiento de esos datos. | mytorch-R011 |
| Operaciones | Monitoreo y manejo de fallos | Supervisar las excepciones de entrenamiento, inferencia y GPU, registrar errores y métricas de rendimiento, aplicar las estrategias de manejo de fallos definidas y proporcionar orientación de resolución a la interfaz visual. | mytorch-R008, mytorch-R009, mytorch-R010 |

## Catálogo de requisitos

| Identificador curado | Requisito | Identificadores de origen en el SRS |
| --- | --- | --- |
| mytorch-R001 | The system shall let users configure model structure and parameters through the visual front end and persist the resulting configuration data. | DR-001, FR-001 |
| mytorch-R002 | The system shall support preset dataset loading and configurable data-loading preparation, including preprocessing, augmentation, and dataset splitting. | C-003, DR-002, DR-003, FR-002, FR-003, FR-018 |
| mytorch-R003 | The system shall execute model training according to user configuration, support manual termination during training, and evaluate and save the trained model and evaluation results when training completes. | DR-004, FR-004, FR-005, FR-006, NFR-004 |
| mytorch-R004 | The system shall create the inferencer workflow, initialize loaders, load a model by address, execute forward inference on the target dataset, and return results or load errors. | DR-005, FR-007, FR-008, FR-009 |
| mytorch-R005 | The system shall provide GPU-accelerated matrix computation, automatic GPU resource detection and configuration, easy-to-use GPU APIs, compatibility with the existing framework, and improved training efficiency when GPU acceleration is used. | DR-006, FR-010, FR-011, FR-012, FR-013, FR-014, NFR-005 |
| mytorch-R006 | The system shall support selectable weight initialization methods and provide integrated classic model definitions that can be created, configured, trained, and added to the NNE API. | DR-007, DR-008, FR-016, FR-017 |
| mytorch-R007 | The back end shall call the MyTorch deep learning framework and extend the existing NNE code to provide service interfaces for model initialization, training, inference, and model management to the visual system. | AD-002, C-001, FR-019 |
| mytorch-R008 | The system shall persist models, datasets, training logs, inference logs, and history in a local SQLite database, and provide automatic backup and automatic/manual recovery. | C-008, C-009, DR-009, DR-010, FR-020, FR-021, NFR-014 |
| mytorch-R009 | The front end shall provide a simple and intuitive interactive experience with training and inference visualization, real-time feedback, and guidance/help for users. | FR-022, NFR-003, NFR-007, NFR-008, NFR-009 |
| mytorch-R010 | The system shall monitor training, inference, and GPU runtime exceptions, record error and performance information, apply defined fault-handling strategies, and present troubleshooting guidance. | DR-011, FR-015, NFR-011, NFR-012, NFR-013, NFR-015 |
| mytorch-R011 | The system shall protect user and model data with confidentiality and integrity controls and comply with relevant privacy regulations and standards. | C-012, DR-012, NFR-016, NFR-017, NFR-018 |

## Relaciones

| Origen | Destino | Etiqueta del modelo |
| --- | --- | --- |
| Interfaz visual | Servicios NNE para la interfaz visual | solicitud de operaciones NNE |
| Servicios NNE para la interfaz visual | Interfaz visual | entrega de progreso, resultados y orientación |
| Servicios NNE para la interfaz visual | Configuración e inicialización de modelos | configuración e inicialización de modelos |
| Servicios NNE para la interfaz visual | Flujo de entrenamiento y evaluación | inicio y detención del entrenamiento |
| Servicios NNE para la interfaz visual | Flujo de inferencia | solicitud de inferencia |
| Servicios NNE para la interfaz visual | Repositorio local SQLite | consulta y gestión de modelos persistidos |
| Servicios NNE para la interfaz visual | Protección de datos de usuarios y modelos | aplicación de controles sobre el acceso y el intercambio de datos |
| Configuración e inicialización de modelos | Servicios NNE para la interfaz visual | registro de definiciones clásicas en la API NNE |
| Configuración e inicialización de modelos | Integración con MyTorch | construcción del modelo e inicialización de pesos |
| Configuración e inicialización de modelos | Repositorio local SQLite | lectura y escritura de configuraciones |
| Preparación de conjuntos de datos | Repositorio local SQLite | lectura y persistencia de conjuntos de datos |
| Flujo de entrenamiento y evaluación | Servicios NNE para la interfaz visual | notificación de progreso y resultados de entrenamiento |
| Flujo de entrenamiento y evaluación | Configuración e inicialización de modelos | obtención del modelo inicializado con la configuración del usuario |
| Flujo de entrenamiento y evaluación | Preparación de conjuntos de datos | preparación de cargadores para entrenamiento y evaluación |
| Flujo de entrenamiento y evaluación | Integración con MyTorch | ejecución de entrenamiento y evaluación |
| Flujo de entrenamiento y evaluación | Repositorio local SQLite | persistencia del modelo entrenado, la evaluación y los registros |
| Flujo de entrenamiento y evaluación | Monitoreo y manejo de fallos | reporte de excepciones y rendimiento de entrenamiento |
| Flujo de inferencia | Servicios NNE para la interfaz visual | entrega de progreso, resultados o errores de carga |
| Flujo de inferencia | Preparación de conjuntos de datos | inicialización de cargadores del conjunto objetivo |
| Flujo de inferencia | Integración con MyTorch | ejecución de propagación hacia adelante |
| Flujo de inferencia | Repositorio local SQLite | consulta del modelo por dirección y persistencia de registros de inferencia |
| Flujo de inferencia | Monitoreo y manejo de fallos | reporte de excepciones y rendimiento de inferencia |
| Integración con MyTorch | Cómputo matricial en GPU | ejecución de operaciones matriciales aceleradas |
| Cómputo matricial en GPU | Monitoreo y manejo de fallos | reporte de excepciones y rendimiento de GPU |
| Repositorio local SQLite | Protección de datos de usuarios y modelos | aplicación de controles sobre datos persistidos |
| Respaldo y recuperación | Repositorio local SQLite | respaldo y restauración de la base de datos |
| Respaldo y recuperación | Protección de datos de usuarios y modelos | aplicación de controles sobre respaldos y restauraciones |
| Monitoreo y manejo de fallos | Servicios NNE para la interfaz visual | entrega de diagnóstico y orientación de resolución |
| Monitoreo y manejo de fallos | Repositorio local SQLite | persistencia de errores y métricas de rendimiento |
