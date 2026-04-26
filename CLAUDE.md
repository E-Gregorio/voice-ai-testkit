# voice-ai-testkit — Contexto del proyecto

Proyecto de Elyer Gregorio Maldonado (E-Gregorio) — QA Tech Lead.
Buenos Aires, Argentina. Idioma: espanol con jerga tecnica en ingles.

## Vision

Toolkit open-source en Python para **stress testing y evaluacion de calidad de agentes de Voice AI**.
El espacio (ElevenLabs, OpenAI Realtime, Vapi, Retell, Hume) explotó y no hay tooling de QA decente.
Este repo cubre ese hueco.

Es ademas el **proyecto vidriera** del autor para portfolio/CV. Tiene que verse profesional, ser
clonable y correr sin friccion (de ahi el modo mock sin API key).

## Origen

El autor implemento este tipo de pruebas en produccion para un cliente enterprise del sector
publico (bajo NDA). Esa experiencia es el motor del proyecto, pero el codigo es 100% reescrito
desde cero para open-source — no hay nada del cliente.

## Stack

- Python 3.10+
- Click + Rich para la CLI (output bonito en consola)
- httpx para HTTP async
- elevenlabs SDK oficial (opcional, para el provider real)
- pytest para tests
- pyproject.toml con hatchling para packaging moderno

## Estructura

```
voice-ai-testkit/
├── pyproject.toml
├── requirements.txt
├── README.md
├── CLAUDE.md
├── LICENSE
├── .gitignore
├── src/voice_ai_testkit/
│   ├── __init__.py     # version
│   ├── cli.py          # entry point: voicetest
│   ├── runner.py       # async runner con asyncio.Semaphore
│   ├── metrics.py      # percentiles p50/p90/p99
│   └── providers.py    # Provider (abstract) + MockProvider + ElevenLabsProvider
├── examples/
│   └── basic.py        # uso programatico
└── tests/              # unit tests (pendiente)
```

## Estado actual

### Hecho
- Estructura del repo + packaging (pyproject.toml)
- CLI funcional con comando `stress` (Click)
- Runner async con concurrency control (Semaphore)
- Metrics con percentiles
- MockProvider funcional (latencias gaussianas simuladas)
- ElevenLabsProvider con SDK oficial (Conversational AI)
- README en ingles con badges, quick start y roadmap
- CLAUDE.md (este archivo)

### Pendiente / proximos pasos
1. **OpenAI Realtime provider** — analogo al de ElevenLabs.
2. **Vapi y Retell providers**.
3. **Audio quality scoring** — MOS (Mean Opinion Score) automatico, SNR.
4. **LLM-as-Judge** — usar Claude/GPT para evaluar coherencia conversacional. Output: relevance,
   accuracy, hallucination_score por turno.
5. **YAML test scenarios** — definir conversaciones esperadas en YAML.
6. **HTML report** — reportes con graficos (matplotlib o plotly), one-pager por corrida.
7. **Grafana / InfluxDB integration** — opcion para empujar metricas a un dashboard.
8. **Tests unitarios** y CI (GitHub Actions).
9. **Publicar en PyPI** cuando este maduro: `pip install voice-ai-testkit`.

## Convenciones

- Todo el codigo de la libreria en `src/voice_ai_testkit/`.
- CLI entry: `voicetest`. Subcomandos: `stress`, `info`, futuros: `judge`, `report`.
- Cada provider expone una funcion async `send_message(text: str) -> ProviderResponse`.
- `ProviderResponse` tiene: `text` (respuesta), `latency_ms`, `success`, `error` (str opcional).
- Concurrencia se controla con `asyncio.Semaphore(concurrent)` en el Runner.
- Output por consola se hace con Rich (Progress, Table) — no print directo.
- Strings de print sin tildes para evitar problemas de encoding en consolas Windows.

## Como correrlo (rapido)

```bash
source .venv/Scripts/activate     # Windows Git Bash
pip install -e .
voicetest stress --provider mock --concurrent 10 --requests 50
```

Para el provider real:

```bash
export ELEVENLABS_API_KEY=sk_xxx
voicetest stress --provider elevenlabs --agent-id agt_xxx --concurrent 5 --requests 20
```

## Estilo de colaboracion preferido

- **MVP primero**, capas despues. No prematuras optimizaciones.
- Si falta algo claro, preguntar antes de tirar codigo.
- Antes de un refactor grande, alinear que se va a tocar.
- Codigo en ingles, comentarios en espanol cuando aclaran intencion.
- Nada de emojis en codigo ni docs salvo que se pidan.
- Nombres de funciones y variables en ingles (estandar Python).
