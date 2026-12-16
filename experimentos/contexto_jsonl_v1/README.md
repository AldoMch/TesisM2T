# Variante de Fase 1 con los metadatos del JSONL

El cambio consiste en entregar al generador información que ya estaba en `req_final.jsonl` y que el script anterior descartaba. El catálogo de requisitos conserva sus identificadores y sus textos. No se incorpora el contenido del SRS completo ni se lee el diagrama de referencia.

## Qué cambia en palabras sencillas

Antes, el modelo recibía una línea como esta:

```text
SmartRecipe-R001-B: The system shall allow authenticated administrators to manage user accounts in batches and reject unauthorized access to management functions.
```

Ahora recibe también su categoría y procedencia, como un registro del mismo requisito:

```json
{
  "req_id": "SmartRecipe-R001-B",
  "requirement": "The system shall allow authenticated administrators to manage user accounts in batches and reject unauthorized access to management functions.",
  "source": {
    "file": "checked_srs.md",
    "ids": ["FR-002", "NFR-007"],
    "lines": [105, 131]
  },
  "category": "Identity and security"
}
```

`source` dice de dónde proviene el requisito; no aporta el contenido completo de ese documento. `category` identifica su preocupación principal; no es una prioridad ni una puntuación de relevancia. Los metadatos adicionales, como `additional_sources` y las listas de IDs vacías, se conservan. El prompt prohíbe inventar el texto de una referencia o completar IDs ausentes.

También se pide de forma explícita que cada componente tenga nombre, capa, responsabilidad y trazas, y que los conectores tengan un tipo no vacío. Los textos de requisitos deben conservarse exactamente. Fase 3 puede comprobar esas condiciones antes de aprobar un candidato; esa revisión formal no acredita que la arquitectura satisfaga los requisitos.

## Qué se ha preparado

Se prepararon SmartRecipe y ModelSharePlatform, con 21 y 20 requisitos respectivamente. No se consultó al generador ni se produjeron candidatos o métricas nuevas. Las pruebas usan respuestas simuladas, guardadas únicamente en carpetas temporales.

```text
experimentos/contexto_jsonl_v1/
├── README.md
├── entradas/
│   └── JAVA/
│       ├── SmartRecipe/
│       └── ModelSharePlatform/
│           ├── req_final.jsonl       Copia exacta del catálogo utilizado
│           ├── instrucciones.txt    Reglas enviadas al generador
│           ├── entrada_modelo.txt   Mensaje con los requisitos y metadatos
│           └── configuracion.json  Modo, modelo solicitado y hashes
└── salidas/                        Se crea al generar candidatos reales
    └── JAVA/<Proyecto>/
        └── 1_respuesta_llm_candidata.txt
```

Los archivos de `entradas/` son registros de control, no otras respuestas del modelo. Sigue habiendo un solo candidato por proyecto. Puedes ver directamente las entradas de [SmartRecipe](entradas/JAVA/SmartRecipe/entrada_modelo.txt) y [ModelSharePlatform](entradas/JAVA/ModelSharePlatform/entrada_modelo.txt).

La configuración registra el modelo solicitado y la temperatura. El alias del modelo no demuestra qué versión concreta responderá en una ejecución futura. Esta preparación tampoco constituye un resultado experimental de mejora.

## Comandos

Desde la raíz del repositorio, este comando prepara los mensajes sin usar API y se puede repetir sin alterar una preparación idéntica:

```bash
python3 fase1_generacion.py --proveedor gemini \
  --proyecto JAVA/SmartRecipe --proyecto JAVA/ModelSharePlatform
```

Esta carpeta corresponde a la variante Gemini, que ahora se selecciona explícitamente con `--proveedor gemini`. El proveedor predeterminado del script es Codex y tiene su [propia guía](../contexto_jsonl_codex_v1/README.md). Cuando se quiera solicitar los candidatos reales, el comando es el siguiente y necesita las credenciales y dependencias de generación configuradas:

```bash
.venv/bin/python fase1_generacion.py --proveedor gemini --generar \
  --proyecto JAVA/SmartRecipe --proyecto JAVA/ModelSharePlatform
```

`--generar` hace consultas al proveedor y puede consumir cuota o generar cargos según su configuración. Sin esa opción no se carga el cliente Gemini ni se lee `.env`. El cliente y `GenerateContentConfig` mantienen la interfaz del [SDK oficial de Google](https://googleapis.github.io/python-genai/).

Una vez existan candidatos reales, el resto del recorrido se ejecuta sobre esta carpeta, separada de los resultados anteriores:

```bash
python3 fase2_parseo.py --root experimentos/contexto_jsonl_v1/salidas

python3 fase3_validacion.py \
  --root experimentos/contexto_jsonl_v1/salidas \
  --requisitos-root experimentos/contexto_jsonl_v1/entradas

python3 fase4_m2t.py \
  --root experimentos/contexto_jsonl_v1/salidas \
  --requisitos-root experimentos/contexto_jsonl_v1/entradas

python3 -m fase5 \
  --salidas experimentos/contexto_jsonl_v1/salidas --formato enriquecido \
  --proyecto JAVA/SmartRecipe --proyecto JAVA/ModelSharePlatform \
  --reporte fase5/resultados/contexto_jsonl_v1/general/REVISION_LOCAL.md
```

En Fase 3, `--requisitos-root` activa la comparación con el catálogo congelado y la exigencia de campos arquitectónicos. En Fase 4, esa misma opción activa la representación enriquecida. Sin ella se conserva el funcionamiento anterior de cada fase. La revisión local de Fase 5 del ejemplo no solicita L1 ni L2; esas consultas se habilitan por separado.

La preparación no reemplaza entradas ni resultados existentes. Si cambia el catálogo, las instrucciones, el modelo o el destino de un candidato ya preparado, el programa pide utilizar otra carpeta mediante `--salidas`, por ejemplo `experimentos/contexto_jsonl_v2/salidas`. La revalidación de un candidato ya procesado en Fase 3 requiere además `--revalidar`.

## Cómo comparar el efecto del contexto

Se conserva `--contexto basico`, que solo envía ID y texto, en una carpeta distinta: `experimentos/contexto_basico_v1/`. El modo básico nuevo y el modo de metadatos comparten las mismas instrucciones arquitectónicas y el mismo catálogo; cambia la representación de los datos de entrada. Esto permite comparar ambos sin mezclar el efecto de añadir metadatos con un cambio de prompt entre esos dos modos.

La línea base histórica utilizó el prompt anterior, menos explícito. Compararla directamente con esta variante incluiría tanto el cambio de contexto como el de instrucciones; no permitiría atribuir toda diferencia únicamente a los metadatos.

Para preparar el control básico de los dos proyectos sin consultar al modelo:

```bash
python3 fase1_generacion.py --proveedor gemini --contexto basico \
  --proyecto JAVA/SmartRecipe --proyecto JAVA/ModelSharePlatform
```

El SRS completo permanece fuera de ambos mensajes. Añadirlo sería otra variante, con otra carpeta y una comparación independiente.
