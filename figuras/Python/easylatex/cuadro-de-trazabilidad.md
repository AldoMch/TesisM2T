# easylatex

Vista compacta de presentación derivada del JSON validado de la evaluación con GPT-6.2-Sol. La figura conserva 11 componentes en 4 capas y 18 relaciones dirigidas.

![Diagrama compacto de easylatex](vista-compacta.svg)

## Responsabilidades y trazas declaradas

| Capa | Componente | Responsabilidad declarada | Requisitos curados |
| --- | --- | --- | --- |
| Presentación | Interfaz web | Ofrecer en navegadores modernos los flujos de cuentas, proyectos, colaboración, importación, edición, vista previa, exportación e historial. Mostrar contenido de usuario con codificación segura y actualizar la vista previa en tiempo real. | easylatex-R001, easylatex-R002, easylatex-R003, easylatex-R004, easylatex-R005, easylatex-R007, easylatex-R009 |
| Interfaz | API HTTP/REST | Exponer operaciones de usuarios, proyectos, archivos, colaboración, vista previa, versiones y comentarios. Validar las entradas web, aplicar protección contra CSRF donde corresponda, verificar la identidad en operaciones protegidas y delegar cada operación al servicio correspondiente. | easylatex-R002, easylatex-R008, easylatex-R009 |
| Interfaz | Canal web en tiempo real | Aceptar conexiones WebSocket de clientes autenticados y autorizados, validar las solicitudes de vista previa y devolver las actualizaciones de renderizado al navegador. | easylatex-R005, easylatex-R007, easylatex-R009 |
| Negocio | Identidad y cuentas | Gestionar el registro, la autenticación, la recuperación de contraseñas y la información de cuenta. Validar credenciales, informar de intentos de inicio de sesión inválidos, proteger las contraseñas mediante hashes y exponer una interfaz interna de verificación de identidad. | easylatex-R002, easylatex-R008, easylatex-R009 |
| Negocio | Proyectos y colaboración | Gestionar la creación y exploración de proyectos y grupos, la incorporación de usuarios, los miembros y los recursos compartidos. Verificar los permisos de propietarios y colaboradores mediante la interfaz interna de colaboración. | easylatex-R003, easylatex-R008 |
| Negocio | Control de versiones | Exponer la interfaz interna de control de versiones y gestionar el árbol de versiones de cada proyecto, la consulta del historial, la creación de versiones hijas, la edición de archivos, la restauración, la descarga y los comentarios. | easylatex-R003, easylatex-R004, easylatex-R008 |
| Negocio | Importación y reconocimiento | Ingerir entradas manuscritas, imágenes, hojas de cálculo y archivos PDF. Analizar automáticamente los formatos admitidos, exponer la interfaz interna de reconocimiento de fórmulas y tablas y solicitar su conversión a LaTeX. | easylatex-R001, easylatex-R006, easylatex-R008 |
| Negocio | Generación de LaTeX | Exponer la interfaz interna de generación y convertir las fórmulas y tablas reconocidas en código LaTeX normalizado y compatible con los flujos habituales de LaTeX. | easylatex-R001, easylatex-R005, easylatex-R008 |
| Negocio | Edición y salida de documentos | Aplicar cambios al código LaTeX en el espacio de trabajo, coordinar la vista previa en tiempo real y gestionar la exportación como código fuente LaTeX, PDF, PNG o JPEG. | easylatex-R003, easylatex-R005, easylatex-R006, easylatex-R008 |
| Negocio | Renderizado de LaTeX | Exponer la interfaz interna de renderizado y transformar el código LaTeX en una representación para la vista previa o en artefactos PDF, PNG y JPEG. Generar representaciones seguras para su presentación en el navegador. | easylatex-R005, easylatex-R008, easylatex-R009 |
| Datos | Persistencia | Exponer la interfaz interna de almacenamiento y persistir y recuperar usuarios, grupos, proyectos, versiones, rutas de archivos, contenido analizado, espacios de trabajo, tiempos de edición y comentarios conforme a las restricciones del esquema. Usar consultas parametrizadas y proteger mediante cifrado los datos sensibles que lo requieran. | easylatex-R006, easylatex-R008, easylatex-R009 |

## Catálogo de requisitos

| Identificador curado | Requisito | Identificadores de origen en el SRS |
| --- | --- | --- |
| easylatex-R001 | The system shall ingest handwritten, image, spreadsheet, and PDF inputs, automatically parse supported files, and convert recognized formulas or tables into normalized LaTeX code. | FR-001, FR-002, FR-003, FR-004, FR-011, NFR-006 |
| easylatex-R002 | The system shall support user registration, login/authentication, password recovery, and user account information management, including credential validation and failure feedback for invalid login attempts. | C-004, FR-005, FR-006, FR-007 |
| easylatex-R003 | The system shall manage projects and collaboration groups, including creation, browsing, joining, member management, shared resources, and role-based access for owners and collaborators. | FR-008, FR-009, NFR-009 |
| easylatex-R004 | The system shall manage a version tree for project history, including historical version lookup, child-version creation, file editing, restoration, download, and version comments. | DR-003, FR-010 |
| easylatex-R005 | The system shall allow users to edit generated LaTeX content, render a real-time preview, and export outputs as PDF, LaTeX source, PNG, or JPEG artifacts, with compatibility to mainstream LaTeX workflows. | DR-005, FR-012, FR-013, FR-014, NFR-007 |
| easylatex-R006 | The system shall persist and retrieve user, group, project, version, file-path, parsed-content, workspace, edit-time, and comment data according to the database schema constraints. | FR-015 |
| easylatex-R007 | The system shall provide browser-based user interfaces for the main workflows and support modern browsers, including WebSocket-capable clients for real-time web interaction. | C-001, NFR-005 |
| easylatex-R008 | The system shall expose external HTTP/REST APIs for user, project, file, collaboration, preview, version, and comment operations, and define internal service interfaces for verification, storage, recognition, LaTeX generation, rendering, collaboration, and version control. | C-011 |
| easylatex-R009 | The system shall protect sensitive data and defend relevant web inputs against common attacks, including encryption-related privacy handling and protections against SQL injection, XSS, and CSRF. | C-012, NFR-008, NFR-010 |

## Relaciones

| Origen | Destino | Etiqueta del modelo |
| --- | --- | --- |
| Interfaz web | API HTTP/REST | solicitudes HTTP/REST de los flujos web |
| Interfaz web | Canal web en tiempo real | intercambio de solicitudes y actualizaciones de vista previa por WebSocket |
| API HTTP/REST | Identidad y cuentas | operaciones de cuenta y verificación de identidad |
| API HTTP/REST | Proyectos y colaboración | operaciones de proyectos, grupos y recursos compartidos |
| API HTTP/REST | Control de versiones | operaciones de historial, archivos versionados y comentarios |
| API HTTP/REST | Importación y reconocimiento | solicitud de importación y reconocimiento de entradas |
| API HTTP/REST | Edición y salida de documentos | operaciones de edición, vista previa y exportación |
| Canal web en tiempo real | Identidad y cuentas | verificación de identidad de clientes WebSocket |
| Canal web en tiempo real | Edición y salida de documentos | solicitud de vista previa actualizada |
| Identidad y cuentas | Persistencia | persistencia y consulta de datos de cuenta |
| Proyectos y colaboración | Persistencia | persistencia y consulta de proyectos, grupos y membresías |
| Control de versiones | Proyectos y colaboración | verificación de permisos para versiones y comentarios del proyecto |
| Control de versiones | Persistencia | persistencia y consulta del árbol de versiones, rutas de archivos y comentarios |
| Importación y reconocimiento | Generación de LaTeX | conversión de fórmulas y tablas reconocidas a LaTeX normalizado |
| Importación y reconocimiento | Persistencia | persistencia de rutas de entrada y contenido analizado |
| Edición y salida de documentos | Proyectos y colaboración | verificación de permisos sobre el contenido compartido |
| Edición y salida de documentos | Renderizado de LaTeX | renderizado de vista previa y artefactos de exportación |
| Edición y salida de documentos | Persistencia | persistencia y consulta del contenido del espacio de trabajo y sus tiempos de edición |
