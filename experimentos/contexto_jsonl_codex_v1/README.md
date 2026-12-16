# Generación de candidatos con Codex CLI

Fase 1 puede usar la misma sesión de ChatGPT de Codex que ya utiliza el evaluador. Codex es ahora el proveedor predeterminado del script. Esta variante conserva los requisitos y su contexto de categorías y fuentes; el cambio de proveedor queda registrado y separado de la preparación anterior de Gemini.

## Qué se ha preparado

La ejecución real de SmartRecipe y ModelSharePlatform está completada, con los mismos 21 y 20 requisitos. Ambos candidatos pasaron Fases 2 y 3, se transformaron en diagramas enriquecidos, compilaron con PlantUML y obtuvieron evaluaciones L1, L2 y ReqCov válidas. Puedes revisar los mensajes de [SmartRecipe](entradas/JAVA/SmartRecipe/entrada_modelo.txt) y [ModelSharePlatform](entradas/JAVA/ModelSharePlatform/entrada_modelo.txt).

El [resumen de resultados](../../fase5/resultados/contexto_jsonl_codex_v1/RESUMEN.md) reúne las métricas y los enlaces a los candidatos y SVG. ReqCov fue 100 % en ambos; F1 de relaciones fue 0,486 en SmartRecipe y 0,269 en ModelSharePlatform. El [registro de la ejecución](ejecucion/resultado_ejecucion.json) conserva estados y hashes; las entradas y resultados anteriores se mantuvieron intactos.

Cada carpeta de entrada contiene la copia de `req_final.jsonl`, las instrucciones, el mensaje del modelo, el esquema JSON esperado y `configuracion.json`. La configuración identifica `provider: codex`, `transport: codex-cli`, autenticación ChatGPT, modelo solicitado y esfuerzo de razonamiento. No se configura temperatura para el CLI.

La salida sigue siendo un único archivo por proyecto:

```text
experimentos/contexto_jsonl_codex_v1/
├── entradas/JAVA/<Proyecto>/
│   ├── req_final.jsonl
│   ├── instrucciones.txt
│   ├── entrada_modelo.txt
│   ├── esquema_respuesta.json
│   └── configuracion.json
├── ejecucion/                       Registro de la ejecución y sus hashes
└── salidas/JAVA/<Proyecto>/
    └── 1_respuesta_llm_candidata.txt   Se crea cuando se genera realmente
```

El generador reutiliza el transporte de Codex del evaluador, con una tarea de generación y un esquema de candidato propios. No abre un servidor HTTP para generar. Solicita el JSON mediante `codex exec --output-schema`, en un directorio temporal y con sandbox de solo lectura. No carga `.env`, no utiliza la API de Gemini ni solicita una clave de API de OpenAI. Exige una sesión activa de ChatGPT y excluye del proceso hijo las variables de claves de API conocidas. [Modo no interactivo oficial](https://learn.chatgpt.com/docs/non-interactive-mode) · [Autenticación de Codex](https://learn.chatgpt.com/docs/auth).

El uso consume el cupo disponible de Codex y está sujeto a sus límites. Si se detecta un límite de uso, se suspende el lote; no se cambia a Gemini ni se repite automáticamente la invocación completa del CLI. Una ejecución posterior conserva los candidatos que ya estén guardados. [Uso y límites](https://learn.chatgpt.com/docs/pricing).

## Cómo ejecutar

Desde la raíz del repositorio, puedes comprobar la sesión sin generar:

```bash
/usr/lib/chatgpt/resources/codex login status
```

Debe indicar `Logged in using ChatGPT`. Para preparar los mensajes sin consultas:

```bash
python3 fase1_generacion.py --proveedor codex \
  --proyecto JAVA/SmartRecipe --proyecto JAVA/ModelSharePlatform
```

Para generar los candidatos reales de esos dos proyectos:

```bash
python3 fase1_generacion.py --proveedor codex --generar \
  --codex-bin /usr/lib/chatgpt/resources/codex \
  --modelo gpt-6.2-sol --esfuerzo medium \
  --proyecto JAVA/SmartRecipe --proyecto JAVA/ModelSharePlatform
```

Si el CLI ya está en el PATH, puedes omitir `--codex-bin`. La preparación no requiere Gemini, su SDK ni credenciales de Google. Si cambias de modelo o esfuerzo, utiliza otra carpeta mediante `--salidas`, por ejemplo `experimentos/contexto_jsonl_codex_v2/salidas`.

Cuando existan los candidatos, el resto del pipeline es el mismo, usando la carpeta nueva:

```bash
python3 fase2_parseo.py --root experimentos/contexto_jsonl_codex_v1/salidas

python3 fase3_validacion.py \
  --root experimentos/contexto_jsonl_codex_v1/salidas \
  --requisitos-root experimentos/contexto_jsonl_codex_v1/entradas

python3 fase4_m2t.py \
  --root experimentos/contexto_jsonl_codex_v1/salidas \
  --requisitos-root experimentos/contexto_jsonl_codex_v1/entradas

python3 -m fase5 \
  --salidas experimentos/contexto_jsonl_codex_v1/salidas --formato enriquecido \
  --proyecto JAVA/SmartRecipe --proyecto JAVA/ModelSharePlatform \
  --reporte fase5/resultados/contexto_jsonl_codex_v1/general/REVISION_LOCAL.md
```

Este comando de Fase 5 realiza una revisión local. L1 y L2 se habilitan por separado con sus opciones de juez y también consumirían consultas nuevas si no existe evidencia válida.

## Cómo interpretar una comparación

La [variante Gemini](../contexto_jsonl_v1/README.md) permanece disponible mediante `--proveedor gemini`, con sus entradas y resultados separados. No se sobrescribe al usar Codex. Las respuestas conservan la misma estructura de requisitos, componentes y conectores, por lo que Fases 2 y 3 mantienen la materialización y la validación.

Cambiar de Gemini a Codex cambia el modelo generador y el transporte. Una diferencia respecto a la línea base histórica no debe atribuirse solo a los metadatos. Para aislar el contexto con Codex, se puede comparar `--contexto basico` y `--contexto metadatos`, manteniendo el mismo modelo, esfuerzo e instrucciones; el control básico se prepara en `experimentos/contexto_basico_codex_v1/`.

El esquema JSON exige la forma de la respuesta; no garantiza requisitos conservados ni una arquitectura adecuada. Esas comprobaciones siguen correspondiendo a Fases 3 y 5. Si Codex también actúa como juez, esa configuración debe quedar declarada en el experimento.

## Ampliación a E-R2A

La opción `--todos` prepara los 17 proyectos y, junto con `--generar`, consulta al generador para los que aún no tienen candidato. La ampliación conserva la configuración de SmartRecipe y ModelSharePlatform y escribe sus reportes en `fase5/resultados/contexto_jsonl_codex_e_r2a/`, junto con las evidencias compatibles reutilizadas.

En las trazas de la vista enriquecida, una lista de identificadores de origen explícitamente vacía se muestra como «sin identificador de origen en el catálogo». El identificador curado sigue apareciendo en la nota y se verifica su correspondencia con el modelo. Esta regla permite representar los catálogos de `asp` y `deepcode` en el mismo formato que el resto de los proyectos.
