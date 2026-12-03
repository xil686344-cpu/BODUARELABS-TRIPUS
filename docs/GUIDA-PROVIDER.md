# Tripus — guida ai provider

Il pianificatore **offline** (default) non usa rete né chiavi:
suddivide il budget, costruisce l'itinerario giorno per giorno dagli
interessi e salva tutto in `lavoro/`.

Per itinerari più ricchi con l'AI, due strade:

## Locale gratis (Ollama)

```bash
ollama pull qwen2.5:7b
cp config-esempio-ollama.json config.json
python3 tripus.py
```

## Cloud (più ricco, serve chiave)

Copia `config-esempio.json` in `config.json` e cambia:

| `provider` | Cosa | Chiave |
|---|---|---|
| `anthropic` | API Claude | sì (`TRIPUS_LLM_KEY`) |
| `openai` | API OpenAI | sì (`TRIPUS_LLM_KEY`) |
| `custom` | endpoint OpenAI-compatibile (`base_url`) | dipende |

Chiave via variabile d'ambiente o portachiavi (una volta):

```bash
security add-generic-password -s tripus-llm -a api-key -w LA-CHIAVE
```

Il modello deve rispondere in JSON con lo schema del pianificatore
(vedi `core/planner.py`): se la risposta non si capisce, l'app lo dice
e il piano offline resta sempre disponibile.
