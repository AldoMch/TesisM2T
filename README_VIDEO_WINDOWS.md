# Evidencia de ejecución en Windows

Esta guía usa SmartRecipe para repetir en pantalla los controles técnicos
de la propuesta. Al final se abre la comparación Direct archivada de los 17
proyectos. Para esta demostración basta con Git, Python, Java y PlantUML.
Las etapas que se muestran en vivo se ejecutan localmente con la respuesta
guardada del modelo.

## 1. Preparar el equipo antes de grabar

Instala Git, Python 3.12 y Java, y descarga el archivo JAR desde
[PlantUML](https://plantuml.com/download). Guarda el JAR, por ejemplo, como
`C:\Herramientas\plantuml.jar`. En PowerShell ejecuta:

```powershell
git clone -c core.autocrlf=false https://github.com/AldoMch/TesisM2T.git
Set-Location TesisM2T
py -3.12 -m pip install tzdata
$env:PLANTUML_JAR = "C:\Herramientas\plantuml.jar"
java -jar "$env:PLANTUML_JAR" -testdot
```

Cambia la ruta del JAR si lo guardaste en otra carpeta. Si ya descargaste el
repositorio, abre PowerShell en la raíz de esa copia. Define
`PLANTUML_JAR` de nuevo cuando abras otra sesión de PowerShell. Si PlantUML
no encuentra `dot`, sigue su [guía de Graphviz](https://plantuml.com/graphviz-dot).

## 2. Mostrar la entrada y la salida de SmartRecipe

Abre el [catálogo de entrada](experimentos/contexto_jsonl_codex_v1/entradas/JAVA/SmartRecipe/req_final.jsonl).
Busca `SmartRecipe-R001-A`. Después muestra cómo se conserva el requisito
en el [modelo validado](experimentos/contexto_jsonl_codex_v1/salidas/JAVA/SmartRecipe/3_modelo_validado.json)
y en las notas del [PlantUML de la propuesta](experimentos/contexto_jsonl_codex_v1/salidas/JAVA/SmartRecipe/4_codigo_final.puml).
Puedes abrir también la [respuesta original de Codex](experimentos/contexto_jsonl_codex_v1/salidas/JAVA/SmartRecipe/1_respuesta_llm_candidata.txt)
para mostrar qué produjo la fase de generación.

## 3. Repetir en pantalla la verificación técnica

Pega estas líneas en la misma sesión de PowerShell:

```powershell
$demo = Join-Path $env:TEMP ("tesis-m2t-video-" + (Get-Date -Format "yyyyMMdd-HHmmss"))

py -3.12 -m fase5 `
  --salidas experimentos/contexto_jsonl_codex_v1/salidas `
  --formato enriquecido `
  --proyecto JAVA/SmartRecipe `
  --reporte "$demo/general/REVISION_LOCAL.md"

Get-Content "$demo/general/REVISION_LOCAL.md" -Encoding UTF8 -TotalCount 24
$svg = Get-ChildItem "$demo/proyectos/JAVA/SmartRecipe/evidencias_fase5" -Filter *.svg |
  Select-Object -First 1
if ($svg) { Start-Process $svg.FullName }
```

En el reporte señala los estados de conservación, fidelidad, sintaxis y
renderizado. Abre el SVG para enseñar el diagrama obtenido. En esta corrida
L1 y L2 figuran como `not_run` porque el comando verifica el artefacto sin
activar el juez.

## 4. Mostrar cómo se obtuvieron los resultados de Direct

Enseña la [consulta Direct de SmartRecipe](experimentos/direct_codex_e_r2a/proyectos/JAVA/SmartRecipe/consulta.txt)
y el [PlantUML generado directamente](experimentos/direct_codex_e_r2a/proyectos/JAVA/SmartRecipe/direct.puml).
A continuación, abre el [reporte individual de Direct](experimentos/direct_codex_e_r2a/proyectos/JAVA/SmartRecipe/evaluacion.json)
y el [CSV pareado](experimentos/direct_codex_e_r2a/COMPARACION_PAREADA.csv).
Puedes mostrar los valores de F1 de SmartRecipe desde PowerShell:

```powershell
Import-Csv .\experimentos\direct_codex_e_r2a\COMPARACION_PAREADA.csv |
  Where-Object proyecto -eq 'JAVA/SmartRecipe' |
  Select-Object proyecto, l1_edge_f1_propuesta, l1_edge_f1_direct, l1_edge_f1_delta |
  Format-List
```

En SmartRecipe, el F1 fue aproximadamente 0,486 para la propuesta y 0,291
para Direct. En el conjunto completo, la propuesta renderizó 17 diagramas y
Direct renderizó 15. Los promedios pareados de L1, L2 y ReqCov se calcularon
sobre los 15 proyectos con métricas en ambos métodos.

Para narrarlo durante el video, puedes decir:

> Acabo de repetir la verificación técnica del diagrama de SmartRecipe con
> el candidato que ya estaba guardado. Ahora abro el reporte de la evaluación
> original para mostrar cómo se compararon ambas salidas y dónde quedan las
> métricas de los 17 proyectos.

Si también necesitas repetir la corrida con juez, sigue la sección
[Ejecutar en Windows](README.md#ejecutar-en-windows) del README principal.
