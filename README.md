# voice-ai-testkit

> Open-source Python toolkit for stress testing and quality evaluation of Voice AI agents.

**ES** — Toolkit en Python para pruebas de carga y evaluación automatizada de agentes de Voice AI (ElevenLabs, OpenAI Realtime, Whisper). Diseñado para QA Engineers que necesitan validar latencia, calidad conversacional y comportamiento bajo carga sostenida.

![Python](https://img.shields.io/badge/python-3.10+-blue.svg)
![License](https://img.shields.io/badge/license-MIT-yellow.svg)
![Status](https://img.shields.io/badge/status-alpha-orange.svg)

## Demo

![voice-ai-testkit stress test in mock mode](docs/demo.png)

*Output of `voicetest stress --provider mock --concurrent 5 --requests 20` � 20 simulated calls completed in 0.92s with full latency breakdown.*

## Why this exists

Voice AI is exploding (ElevenLabs, OpenAI Realtime, Vapi, Retell, Hume) but QA tooling for these systems is virtually non-existent. Most teams improvise with JMeter or curl scripts. This toolkit gives you:

- **Stress testing** — simulate concurrent voice conversations against any provider
- **Latency metrics** — TTFB, total response time, p50 / p90 / p99
- **Quality evaluation** *(planned)* — LLM-as-Judge scoring for conversational coherence
- **Multi-provider abstraction** — swap providers without rewriting tests
- **Mock mode** — try the toolkit without an API key

## Quick start

```bash
git clone https://github.com/E-Gregorio/voice-ai-testkit.git
cd voice-ai-testkit
python -m venv .venv
source .venv/bin/activate          # Linux / macOS
# source .venv/Scripts/activate    # Windows (Git Bash)
pip install -e .
```

Run a stress test against the built-in mock provider (no API key required):

```bash
voicetest stress --provider mock --concurrent 10 --requests 50
```

Run against ElevenLabs Conversational AI:

```bash
export ELEVENLABS_API_KEY=your_key_here
voicetest stress --provider elevenlabs --agent-id YOUR_AGENT_ID \
    --concurrent 5 --requests 25
```

## Sample output

```
voice-ai-testkit · stress test · provider=mock

[████████████████████████] 50/50 requests · 5.3s elapsed

Latency
  p50    142 ms
  p90    287 ms
  p99    421 ms
  max    498 ms

Errors    0 / 50  (0.0 %)
Success  50 / 50  (100.0 %)
```

## Roadmap

- [x] Mock provider for offline demos
- [x] ElevenLabs Conversational AI provider
- [x] CLI with stress mode + latency metrics
- [ ] OpenAI Realtime provider
- [ ] Vapi provider
- [ ] Audio quality scoring (MOS, signal-to-noise ratio)
- [ ] LLM-as-Judge scoring for conversational responses
- [ ] YAML test scenarios
- [ ] HTML report generator
- [ ] Grafana / InfluxDB integration

## Architecture

```
voice-ai-testkit/
├── src/voice_ai_testkit/
│   ├── cli.py          # Click CLI entry point
│   ├── runner.py       # Async runner with concurrency control
│   ├── metrics.py      # Latency aggregation, percentiles
│   └── providers.py    # Base abstraction + Mock + ElevenLabs
├── examples/           # Usage examples
└── tests/              # Unit tests
```

## Author

Built by **Elyer Gregorio Maldonado** — QA Tech Lead specialized in Voice AI and LLM testing. Born from real-world experience stress-testing Voice AI agents in production for enterprise public-sector clients.

- Portfolio: [e-gregorio.github.io/mi-portafolio](https://e-gregorio.github.io/mi-portafolio)
- LinkedIn: [linkedin.com/in/elyergregorio](https://linkedin.com/in/elyergregorio)
- GitHub: [github.com/E-Gregorio](https://github.com/E-Gregorio)

## License

MIT — see [LICENSE](LICENSE).
