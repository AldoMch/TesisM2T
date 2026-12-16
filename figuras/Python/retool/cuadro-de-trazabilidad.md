# retool

Vista compacta de presentación derivada del JSON validado de la evaluación con GPT-6.2-Sol. La figura conserva 7 componentes en 5 capas y 10 relaciones dirigidas.

![Diagrama compacto de retool](vista-compacta.svg)

## Responsabilidades y trazas declaradas

| Capa | Componente | Responsabilidad declarada | Requisitos curados |
| --- | --- | --- | --- |
| Presentación | Interfaz web | Presentar las operaciones de cuenta, administración de usuarios, proyectos y membresías. Mostrar líneas base, árboles y detalles de requisitos, resultados de análisis y trazas hacia adelante. Enviar documentos Word para importación y mostrar fallos de carga o de descomposición en ítems. | retool-R001, retool-R002, retool-R003, retool-R004, retool-R005, retool-R006, retool-R007, retool-R008, retool-R009 |
| Negocio | Servicio local de usuarios | Gestionar el registro, el inicio y cierre de sesión, el cambio de contraseña y la consulta del perfil. Autorizar las operaciones administrativas de listado, alta y eliminación de usuarios, restablecimiento de contraseñas y cambio de roles y permisos del sistema. Persistir los datos de cuenta, proteger la información personal y validar las sesiones y los permisos del sistema consultados por otros componentes. | retool-R001, retool-R002, retool-R009, retool-R010 |
| Negocio | Servicio local de proyectos | Crear, consultar, listar, modificar y eliminar proyectos. Gestionar las relaciones de membresía y los roles y permisos de cada proyecto. Validar los permisos de proyecto para operaciones de desarrolladores y comandos sensibles, y verificar las cuentas asociadas a las membresías. | retool-R003, retool-R009, retool-R010 |
| Negocio | Servicio local de requisitos | Crear, editar individualmente, mover, consultar y eliminar ítems del árbol de requisitos, con protección de la raíz y validación de entradas contra inyección. Crear y mostrar líneas base versionadas por proyecto, archivando los ítems vigentes y conservando copias inmutables. Gestionar la recepción segura de documentos Word, solicitar su descomposición en ítems, incorporar los ítems resultantes y comunicar fallos de carga o análisis. Solicitar los análisis de requisitos, persistir los resultados estructurados y almacenar o presentar los demás resultados según corresponda. Guardar y mostrar las trazas de código, casos de prueba y personal. Comprobar los permisos aplicables antes de ejecutar operaciones protegidas. | retool-R004, retool-R005, retool-R006, retool-R007, retool-R008, retool-R009, retool-R010 |
| Procesamiento | Servicio de algoritmos | Ejecutar en un despliegue separado por motivos de rendimiento la descomposición y el análisis de documentos Word, la estructuración de requisitos, la identificación de requisitos comunes, la detección de conflictos y el análisis de asociaciones. Devolver los resultados o los fallos de procesamiento al servicio de requisitos mediante una interfaz de red protegida. | retool-R006, retool-R007, retool-R009, retool-R010 |
| Datos | Base de datos MongoDB | Proporcionar persistencia CRUD para cuentas, roles y permisos del sistema, proyectos y membresías, permisos por proyecto, ítems del árbol, líneas base versionadas, resultados de análisis que deban almacenarse y trazas hacia adelante. | retool-R001, retool-R002, retool-R003, retool-R004, retool-R005, retool-R007, retool-R008, retool-R009 |
| Pasarela | Pasarela web | Recibir las solicitudes del frontal y encaminarlas por red a los microservicios locales. Controlar el acceso web mediante la validación de sesiones, proteger las interfaces expuestas y las transferencias de archivos, y detectar entradas inválidas y comportamientos maliciosos. | retool-R009, retool-R010 |

## Catálogo de requisitos

| Identificador curado | Requisito | Identificadores de origen en el SRS |
| --- | --- | --- |
| retool-R001 | The system shall provide end-user account lifecycle support for registration, login, logout, password change, and viewing personal profile information, with persisted user account data. | DR-001, FR-001, FR-002, FR-003, FR-005, FR-007 |
| retool-R002 | The system shall support administrative user management for listing, adding, and deleting users, resetting passwords, and changing system roles and permissions. | DR-002, FR-004, FR-006, FR-008, FR-009, FR-010 |
| retool-R003 | The system shall manage projects and project membership, including project creation, deletion, modification, viewing, project lists, project-member relationships, and project-specific roles and permissions that may vary by project. | AD-005, DR-003, DR-004, DR-005, FR-011, FR-012, FR-013, FR-014, FR-015, FR-018, FR-019, FR-020, FR-021, FR-022, FR-023, FR-024 |
| retool-R004 | The system shall support project baseline nodes as versioned snapshots that can be created and viewed, and baseline creation shall archive current requirement items and freeze the items contained in that baseline. | DR-006, FR-016, FR-017 |
| retool-R005 | The system shall manage requirement items as a tree-structured lifecycle, including creation, single-item editing, deletion with root-item protection, content modification, position movement, and viewing the requirement tree and item details. | DR-007, DR-009, FR-025, FR-026, FR-029, FR-030, FR-031, FR-032, FR-039, FR-040 |
| retool-R006 | The system shall support importing requirement items from Word documents by uploading the document to the server, performing itemization/analysis, and reporting failure when upload or itemization does not succeed. | DR-008, FR-027, FR-028 |
| retool-R007 | The system shall provide requirement structuring, common-requirement identification, conflict detection, and association analysis, persist structured results, and store or display the other analysis results as specified. | DR-010, DR-011, DR-012, DR-013, FR-034, FR-035, FR-036, FR-037, FR-038 |
| retool-R008 | The system shall support forward tracing for requirements by storing and displaying trace code, trace test cases, and trace personnel information. | DR-014, FR-033, FR-041 |
| retool-R009 | The system shall use a front-end/back-end separated web architecture with a microservice-based server side, networked service communication, a gateway plus local user/project/requirements services, a separately deployed algorithm service for performance reasons, and MongoDB as the CRUD database. | AD-001, AD-003, AD-004, C-002, C-004, C-006, C-007, C-008, C-014 |
| retool-R010 | The system shall enforce security boundaries for login/web access, privacy protection, illegal-input and malicious-behavior detection, injection prevention for requirement inputs, secure network/file/open-interface handling, and permission checks for developers and sensitive commands. | DR-016, NFR-010, NFR-011, NFR-012, NFR-013, NFR-015, NFR-016 |

## Relaciones

| Origen | Destino | Etiqueta del modelo |
| --- | --- | --- |
| Interfaz web | Pasarela web | solicitud web y carga de documentos |
| Pasarela web | Servicio local de usuarios | invocación por red para operaciones de cuenta, administración y validación de sesión |
| Pasarela web | Servicio local de proyectos | invocación por red para operaciones de proyectos y membresías |
| Pasarela web | Servicio local de requisitos | invocación por red para operaciones de requisitos, líneas base, importaciones, análisis y trazas |
| Servicio local de usuarios | Base de datos MongoDB | persistencia CRUD de cuentas, roles y permisos del sistema |
| Servicio local de proyectos | Servicio local de usuarios | consulta por red de cuentas y permisos del sistema |
| Servicio local de proyectos | Base de datos MongoDB | persistencia CRUD de proyectos, membresías y permisos por proyecto |
| Servicio local de requisitos | Servicio local de proyectos | consulta por red de proyectos y autorización por proyecto |
| Servicio local de requisitos | Servicio de algoritmos | invocación por red para descomposición de documentos y análisis de requisitos |
| Servicio local de requisitos | Base de datos MongoDB | persistencia de ítems, líneas base, resultados de análisis y trazas |
