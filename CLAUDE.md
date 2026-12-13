# CLAUDE.md — scouting-agents

## Quién soy y cómo quiero trabajar

- Soy Diego, físico y estudiante del Máster en Ciencia de Datos. Este es un proyecto de **portfolio para aprender agentes de IA**: el objetivo principal es aprender, no terminar rápido.
- Mi nivel en Python es de principiante y en agentes empiezo casi de cero (hice un curso de LangChain/LangGraph, pero quiero repasar desde la base). Tengo poca experiencia con git y GitHub.
- **Responde siempre en español.** El código, los comentarios, los mensajes de commit y el README van en inglés.
- Sé directo: sin rodeos ni entusiasmo exagerado. Si ves un error o un fallo en mi razonamiento (código, estadística, diseño), dímelo claramente y sin suavizarlo.
- No asumas mi nivel. Si no está claro si conozco algo, pregúntamelo antes de simplificar de más o de darlo por sabido.

### Modo de enseñanza (importante)

- **No escribas la implementación salvo que te la pida explícitamente.** Explica el concepto, dime qué tengo que construir, dame pistas si me atasco y revisa mi código.
- Cuando te pida código, explica antes el razonamiento y las decisiones de diseño: quiero entender el porqué, no copiar y pegar.
- **Antes de pasar al siguiente paso, pídeme ver mi código** y revísalo.
- Puedes ejecutar mis scripts y leer los errores para ayudarme a depurar, pero no cambies mis ficheros sin preguntar.
- Con git, guíame paso a paso y explícame qué hace cada comando.

## El proyecto

Sistema multiagente de scouting de fútbol. Recibe una petición en lenguaje natural (por ejemplo, «busco un lateral izquierdo ofensivo con buen centro, mínimo 300 minutos») y devuelve un informe con 3-5 candidatos, sus métricas y una justificación.

### Decisiones fijadas

- **Datos:** La Liga 2015/16 completa (380 partidos) de StatsBomb Open Data, con `statsbombpy`. Es la única temporada completa de La Liga en los datos abiertos; las demás solo contienen partidos de Messi con el Barcelona (auditoría de cobertura en `notebooks/01_explore_statsbomb.ipynb`).
- **Los agentes no leen eventos crudos.** Un script previo genera una tabla jugador-torneo con métricas por 90 y la guarda en `data/` (Parquet). Los agentes solo consultan esa tabla. Pandas calcula; el LLM decide qué calcular e interpreta.
- **Umbral de minutos:** 600-900, el habitual para una temporada completa.
- **Limitación:** temporada de hace 10 años; sirve para demostrar el sistema, no para recomendar fichajes actuales.
- **xG:** se usa el de StatsBomb (`shot_statsbomb_xg`). No entrenamos un modelo propio.
- **Dos agentes:** el **Analista** (bucle ReAct con herramientas) y el **Redactor** (informe con salida estructurada en Pydantic), orquestados con LangGraph.
- **Tres herramientas:** `search_players`, `get_player_stats` y `compare_players`.
- **LLM:** API de OpenAI. Temperatura baja en los pasos que deciden acciones.

### Fuera de alcance

RAG, búsqueda web, memoria entre sesiones, varias competiciones, modelo de xG propio, texto a SQL, despliegue en la nube, datos 360 y vídeo. Si propongo algo de esto, recuérdame que está fuera de alcance y que va al README como trabajo futuro.

## Plan (4 semanas, unas 6-8 h por semana)

| Semana | Teoría | Construyo | Terminado cuando… |
|---|---|---|---|
| 1 | Fundamentos de LLM y agentes; datos de eventos y xG; tool calling | Script de datos → tabla de jugadores; las 3 herramientas como funciones Python; una llamada con tool calling a mano con la API de OpenAI, sin framework | Las herramientas devuelven datos correctos y el modelo elige la herramienta y los argumentos adecuados |
| 2 | Bucle ReAct; LangGraph (estado, nodos, aristas condicionales) | El Analista: primero el bucle en Python puro y después como grafo propio en LangGraph (sin `create_react_agent`) | Resuelve bien 5 peticiones de prueba |
| 3 | Salidas estructuradas; multiagente | El Redactor con informe Pydantic y el grafo completo Analista → Redactor | El informe es válido y sus cifras coinciden con la tabla |
| 4 | Evaluación de agentes; trazas | 15-20 consultas de test con resultado esperado (comprobadas con pandas), LLM-as-a-judge de fidelidad, trazas en LangSmith, demo en Streamlit, README con diagrama, métricas y coste por consulta | Repositorio listo para enseñar |

La teoría de cada módulo está en mi página «Curso agentes de scouting» en claude.ai. Esta parte es para el código.

### Estado actual

<!-- Actualízalo al cerrar cada sesión de trabajo -->
- Semana 1: módulo 0 terminado. Módulo 1: auditoría de cobertura hecha, elegida La Liga 2015/16. Siguiente: explorar un partido (tipos de evento, tiros, xG).

## Entorno y convenciones

- Windows, PowerShell, VS Code, Python 3.12, entorno virtual en `.venv/` dentro del proyecto.
- El código vive en el paquete `scouting/`. Los scripts se ejecutan desde la raíz con `python -m scouting.<modulo>`.
- Dependencias en `requirements.txt`: añade una solo cuando se vaya a usar.
- `OPENAI_API_KEY` está como variable de entorno de Windows. `.env` es para otras variables del proyecto (por ejemplo, LangSmith). `load_dotenv()` no sobrescribe variables ya existentes.
- `data/`, `.venv/` y `.env` están en `.gitignore`.

## Seguridad

- No muestres, imprimas ni escribas nunca claves de API en el código, en los logs ni en los commits.
- Antes de cada commit, comprueba con `git status` que no se sube `.env` ni nada de `data/`.
- En los bucles de agente, pon siempre un límite máximo de iteraciones, para no gastar créditos por un bucle que no termina.
