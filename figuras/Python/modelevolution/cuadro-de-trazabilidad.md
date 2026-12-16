# modelevolution

Vista compacta de presentación derivada del JSON validado de la evaluación con GPT-6.2-Sol. La figura conserva 9 componentes en 5 capas y 17 relaciones dirigidas.

![Diagrama compacto de modelevolution](vista-compacta.svg)

## Responsabilidades y trazas declaradas

| Capa | Componente | Responsabilidad declarada | Requisitos curados |
| --- | --- | --- | --- |
| Presentación | Interfaz web | Ofrecer en el navegador las funciones de cuenta y administración, la búsqueda y consulta de modelos, la visualización de topologías y cambios estructurales, la carga de ONNX y PyTorch, y la edición en línea de código PyTorch, perfiles y relaciones. | modelevolution-R001, modelevolution-R002, modelevolution-R005, modelevolution-R006, modelevolution-R007, modelevolution-R008, modelevolution-R013 |
| Negocio | Servicio de cuentas y permisos | Registrar cuentas, gestionar cambios de contraseña y conservar los roles de estudiante, colaborador y administrador. Recibir solicitudes de cambio de permisos y permitir que los administradores autorizados gestionen y eliminen usuarios, revisen solicitudes y ajusten permisos. | modelevolution-R002, modelevolution-R008 |
| Negocio | Servicio de modelos | Buscar modelos y recuperar sus artefactos, atributos básicos y métricas de rendimiento. Tras verificar los permisos del colaborador, aceptar cargas de ONNX y código fuente PyTorch, guardar las ediciones en línea del código y actualizar los perfiles. | modelevolution-R004, modelevolution-R005, modelevolution-R006, modelevolution-R009 |
| Negocio | Servicio de evolución de modelos | Crear, modificar y eliminar relaciones de evolución y de reutilización de capas internas previa validación de sesión, permisos e integridad de la solicitud. Registrar los conjuntos de datos asociados, la información de los modelos entrenados y los cambios estructurales, y obtener la topología y los detalles para su visualización. | modelevolution-R004, modelevolution-R005, modelevolution-R007 |
| Algoritmos | Módulo de soporte algorítmico | Preparar la topología a partir de las relaciones de evolución y de reutilización de capas, incorporando los detalles de cambios estructurales registrados para su visualización en el navegador. | modelevolution-R001, modelevolution-R005, modelevolution-R007 |
| Datos | Repositorio de cuentas y modelos en MySQL | Persistir y recuperar cuentas, roles, solicitudes de permisos, artefactos de modelos, atributos básicos y métricas de rendimiento. Cifrar los modelos almacenados y proteger los demás datos sensibles en reposo. | modelevolution-R001, modelevolution-R002, modelevolution-R006, modelevolution-R008, modelevolution-R009, modelevolution-R013 |
| Datos | Repositorio de evolución en Neo4j | Persistir y consultar el grafo de modelos, las relaciones de evolución y reutilización de capas y sus detalles asociados, incluidos conjuntos de datos, información de modelos entrenados y cambios estructurales. Proteger los datos sensibles del grafo en reposo. | modelevolution-R001, modelevolution-R005, modelevolution-R007, modelevolution-R013 |
| Seguridad | Autenticación y control de acceso | Gestionar el inicio y cierre de sesión con OAuth 2.0 y autenticación de dos factores en el inicio. Validar la autenticidad e integridad de los datos de sesión y el rol vigente antes de autorizar escrituras o eliminaciones de modelos y relaciones, y verificar el rol de administrador para las operaciones sobre usuarios y permisos. | modelevolution-R002, modelevolution-R003, modelevolution-R004, modelevolution-R008 |
| Seguridad | Protección de datos en tránsito | Proteger la confidencialidad e integridad de los datos sensibles durante los intercambios entre el navegador y el back end, entre los módulos y en las comunicaciones con los repositorios. | modelevolution-R004, modelevolution-R013 |

## Catálogo de requisitos

| Identificador curado | Requisito | Identificadores de origen en el SRS |
| --- | --- | --- |
| modelevolution-R001 | Provide a browser-accessed web platform with collaborating front-end, back-end, and algorithm-support modules, using Neo4j and MySQL for model, evolution-relationship, and user data. | AD-003, AD-004, C-001, C-006 |
| modelevolution-R002 | The system shall manage account lifecycle and role state for learners, contributors, and administrators, including registration, login, logout, password modification, and permission-change application submission. | DR-001, DR-002, FR-001, FR-002, FR-003, FR-004, FR-005 |
| modelevolution-R003 | User login shall use two-factor authentication and OAuth 2.0 or a similar security protocol. | C-009, FR-002, NFR-010 |
| modelevolution-R004 | The system shall enforce login-gated and role-based authorization for model and evolution-data modification, including rejection of unauthorized deletions, modification attempts, forged login data, and tampering. | FR-015, FR-017, FR-018, NFR-013, NFR-014, NFR-015, NFR-016 |
| modelevolution-R005 | The system shall support model search and viewing, including textual display of model basic attributes and performance metrics, and topology-based visualization of model evolution relationships and detailed structural changes. | DR-006, DR-007, FR-006, FR-007, FR-008, FR-009, FR-010 |
| modelevolution-R006 | Contributors shall be able to upload ONNX files, upload and edit PyTorch source code online, and modify model profiles. | DR-004, DR-005, FR-011, FR-012, FR-013, FR-014 |
| modelevolution-R007 | The system shall support adding, deleting, and modifying model evolution relationships and internal layer-reuse relationships, while recording associated datasets, trained-model information, and structural-change details for later visualization. | DR-008, DR-009, DR-010, DR-011, FR-016, FR-017, FR-018, FR-019 |
| modelevolution-R008 | Administrators shall be able to manage users, delete users, and review and adjust user permission changes. | FR-020, FR-021, FR-022 |
| modelevolution-R009 | The back end shall persist machine-learning model artifacts, model basic attributes, and model performance metrics as retrievable domain data. | DR-003, DR-006, DR-007 |
| modelevolution-R013 | The system shall protect sensitive data in transit and at rest and encrypt stored models. | C-010, C-011, NFR-011, NFR-012 |

## Relaciones

| Origen | Destino | Etiqueta del modelo |
| --- | --- | --- |
| Interfaz web | Servicio de cuentas y permisos | gestión de cuentas y permisos |
| Interfaz web | Autenticación y control de acceso | autenticación y cierre de sesión |
| Interfaz web | Servicio de modelos | consulta y contribución de modelos |
| Interfaz web | Servicio de evolución de modelos | consulta y edición de relaciones |
| Interfaz web | Protección de datos en tránsito | protección de intercambios web sensibles |
| Servicio de cuentas y permisos | Autenticación y control de acceso | autorización administrativa |
| Servicio de cuentas y permisos | Repositorio de cuentas y modelos en MySQL | persistencia de cuentas y permisos |
| Servicio de cuentas y permisos | Protección de datos en tránsito | protección de datos de cuenta en tránsito |
| Autenticación y control de acceso | Repositorio de cuentas y modelos en MySQL | consulta de credenciales y roles vigentes |
| Autenticación y control de acceso | Protección de datos en tránsito | protección de datos de autenticación en tránsito |
| Servicio de modelos | Autenticación y control de acceso | autorización de escritura de modelos |
| Servicio de modelos | Repositorio de cuentas y modelos en MySQL | persistencia y consulta de modelos |
| Servicio de modelos | Protección de datos en tránsito | protección de datos sensibles de modelos en tránsito |
| Servicio de evolución de modelos | Autenticación y control de acceso | autorización de escritura y eliminación de relaciones |
| Servicio de evolución de modelos | Módulo de soporte algorítmico | preparación de topología para visualización |
| Servicio de evolución de modelos | Repositorio de evolución en Neo4j | persistencia y consulta del grafo |
| Servicio de evolución de modelos | Protección de datos en tránsito | protección de datos sensibles de evolución en tránsito |
