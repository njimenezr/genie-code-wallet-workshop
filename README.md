# Genie Code Workshop — Virtual Wallet Operations

Workshop práctico, guiado únicamente por prompts, para construir una solución end-to-end de operación y adopción de una billetera virtual.

## Recorrido

[YOUR WORDS] El participante parte de eventos sintéticos de pagos y termina con una Databricks App que combina KPIs gobernados con conversación en lenguaje natural:

1. Proyecto con Declarative Automation Bundles.
2. Datos sintéticos de usuarios, comercios y transacciones.
3. Lakeflow Spark Declarative Pipeline Bronze, Silver y Gold.
4. Metric View gobernada para TPV, tasa de aprobación, ticket promedio y usuarios/comercios activos.
5. Enriquecimiento semántico para Genie Ontology.
6. Genie Agent, anteriormente Genie Space, administrado como código.
7. Databricks App AppKit con Analytics y Genie.
8. Despliegue, pruebas y evidencia del estado desplegado.

## Principio del workshop

El participante no recibe una solución para copiar. Cada paso contiene un prompt completo para Genie Code, un resultado esperado y verificaciones. Los prompts obligan a Genie Code a inspeccionar la salida anterior antes de avanzar.

## Duración sugerida

| Bloque | Minutos |
|---|---:|
| Acceso, perfiles y Bundle | 40 |
| Datos y Pipeline | 55 |
| Metric View y Ontology | 40 |
| Genie Agent | 30 |
| AppKit App | 45 |
| Promoción CI/CD y cierre | 30 |
| **Total** | **240** |

## Requisitos

- Workspace con Unity Catalog, serverless Lakeflow Pipelines y SQL Warehouse.
- Genie Code habilitado.
- Genie Agent y Genie Ontology disponibles en el workspace.
- Databricks Apps con AppKit.
- Databricks CLI autenticado con un perfil elegido por el facilitador.
- Acceso OAuth a dos workspaces Databricks elegidos por el participante: desarrollo y producción.
- Permisos para crear objetos en un catálogo y esquema propios del workshop.

## Uso local

```bash
cd genie-code-wallet-workshop
python -m pip install -r requirements.txt
uvicorn main:app --reload
```

Abrir `http://localhost:8000`, completar la configuración del workshop y copiar los prompts en orden.

La pantalla inicial también permite descargar una versión Markdown que contiene únicamente los catorce prompts. La misma exportación está disponible en `/api/prompts.md`.

### Workaround sin App

Abrir directamente `frontend/index_static.html` en Chrome, Edge o Safari. Es un archivo autocontenido: incorpora los catorce prompts, configuración local, progreso y descarga Markdown; no requiere FastAPI, servidor local ni acceso a la App de instrucciones.

Después de cambiar `data/tracks.json` o `frontend/index.html`, regenerarlo con:

```bash
python tools/build_static.py
```

## Despliegue como Databricks App

El contenido de instrucciones puede desplegarse como una Databricks App independiente:

```bash
databricks apps deploy <instruction-app-name> \
  --source-code-path <workspace-source-path> \
  --profile <profile>
```

Esta app de instrucciones no es la AppKit App que construyen los participantes. Esa aplicación se genera durante los pasos 11 y 12.

## Estructura

```text
genie-code-wallet-workshop/
├── app.yaml
├── main.py
├── requirements.txt
├── data/tracks.json
├── frontend/index.html
├── frontend/index_static.html
├── tools/build_static.py
├── tests/test_workshop.py
├── DECISIONS.md
└── BUILD_LOG.md
```

## Notas del facilitador

- Los datos son sintéticos y determinísticos; no se utiliza información real de ninguna empresa.
- “Genie Agent” es el nombre actual del producto antes llamado “Genie Space”. Algunas APIs y recursos todavía usan `space` o `genie_spaces`.
- Genie Ontology no se modela como un objeto aislado dentro del workshop. Se operacionaliza mediante semántica de Unity Catalog, relaciones, comentarios, Metric Views e instrucciones validadas.
- La App usa Analytics, no Lakebase, porque el caso principal es analítico: KPIs, filtros, tendencias y conversación sobre datos gobernados.

