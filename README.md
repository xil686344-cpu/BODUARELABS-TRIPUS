**🇬🇧 English** | [🇮🇹 Italiano](README.it.md) | [🇪🇸 Español](README.es.md) | [🇫🇷 Français](README.fr.md) | [🇩🇪 Deutsch](README.de.md)

# Tripus

![Tripus: destination in, full trip out — itinerary, budget, bookings](docs/screenshot-tripus-en.png)

![Tripus demo: destination, interests, itinerary, budget — step by step](docs/demo-tripus-en.gif)

macOS desktop app, your **pocket travel agent**: tell it where you want to go, your interests, party size and budget — it organizes everything: day-by-day itinerary, budget split, booking links, saved trips, export. BoduareLabs ©. Runs on **Catalina (10.15)** and later — including **Monterey (12)** on Mac Pro 2013 (Trashcan). **Offline-first**: built-in planner, no account, AI optional.

*Window: trip inputs + interests, generated plan, budget panel, booking buttons, saved trips (mockup faithful to the tkinter code).*

## Features

- 🧳 Destination + days + people + budget + travel style (relaxed/balanced/intense) + 10 interests
- 🗺️ Day-by-day itinerary (morning/afternoon/evening) built from your interests
- 💶 Budget split (flights, hotel, food, activities, transport) + per-day-per-person cost
- 🔗 One-click booking search: Google Flights, Skyscanner, Booking, Airbnb, TripAdvisor, Maps
- 💾 Saved trips (JSON in `lavoro/piani/`), reload with double-click, export to Markdown/TXT
- 🤖 Optional AI (local Ollama or Claude/OpenAI-compatible) for richer itineraries
- 🐍 Stdlib Python 3.8 + tkinter only: zero dependencies, runs on Catalina and Monterey (Mac Pro 2013 included)

## Requirements

- macOS **Catalina (10.15)** or later (**Monterey (12)** on Mac Pro 2013 included), Python 3.8+
- Nothing else for the built-in planner. For AI itineraries (pick one):
  - **Local (free, offline)**: [Ollama](https://ollama.com) + `ollama pull qwen2.5:7b`
  - **Cloud (richer)**: Anthropic or OpenAI-compatible API key

## Quick start

```bash
git clone https://github.com/xil686344-cpu/BoduareLabs-Tripus.git
cd BoduareLabs-Tripus
cp config-esempio.json config.json   # offline planner (no key)
# …or: cp config-esempio-ollama.json config.json   # local AI
python3 tripus.py
```

1. Type the **destination**, days, people, budget, style, tick your interests
2. **Organize the trip** — itinerary + budget appear in seconds
3. Click a booking button (or export the plan to Markdown/TXT)
4. Every trip is saved in History (`lavoro/viaggi.json` + `lavoro/piani/`)

## Providers

| `provider` in config | What | Key | Notes |
|---|---|---|---|
| `offline` | Built-in planner | no | **default**: free, offline, instant |
| `ollama` | Ollama on 11434 (text model) | no | free, offline, slow on Intel CPU |
| `anthropic` | Claude API | yes (`TRIPUS_LLM_KEY`) | richest itineraries, see `docs/GUIDA-PROVIDER.md` |
| `openai` | OpenAI API | yes (`TRIPUS_LLM_KEY`) | any text model |
| `custom` | any OpenAI-compatible endpoint (`base_url`) | depends | e.g. other servers on your network |

Key via env var or macOS keychain (one time):

```bash
security add-generic-password -s tripus-llm -a api-key -w THE-KEY
```

## Booking links

| Button | Site |
|---|---|
| Google Flights | google.com/travel/flights |
| Skyscanner | skyscanner.it |
| Booking hotel | booking.com |
| Airbnb | airbnb.it |
| TripAdvisor | tripadvisor.it |
| Google Maps | google.com/maps |

Only public search URLs are opened in your browser — no accounts linked, no tracking by the app.

## Privacy

Offline mode sends nothing anywhere. With AI/cloud providers, only your trip inputs (destination, interests, budget) are sent to the chosen provider. Internal docs are in Italian (see `docs/GUIDA-PROVIDER.md`).

## Monterey on Mac Pro 2013 (Trashcan): TIPS and WORKAROUNDS

Written for this Mac: **Mac Pro 2013 (MacPro6,1, Trashcan) — 6-core Xeon, 64 GB RAM, dual AMD FirePro D500 — running macOS Monterey (12.x)**, the last official macOS for this machine. Catalina is still supported: below are extra notes for Monterey.

- **Right Python**: install 64-bit Intel Python 3.11/3.12 from python.org (NOT system Python, NOT ARM builds). Test: `python3 -c "import tkinter; print('ok')"`.
- **Launch**: `python3 tripus.py` from Terminal. If the window stays blank, relaunch from Terminal to read the error.
- **Local AI on CPU**: the D500s don't accelerate models — everything runs on the 6-core CPU. With 64 GB keep browser + model open: use 7B models (`ollama pull qwen2.5:7b`); the first answer is slow, that's normal.
- **Permissions**: on first launch allow Microphone/Full Disk Access in System Settings → Privacy & Security if requested.
- **WORKAROUND for `.command` files**: files from GitHub lose the exec bit → `chmod +x *.command` before double-clicking.

## License

**MIT © 2026 BoduareLabs** — full text in [`LICENSE`](LICENSE).










<p align="center">BoduareLabs ©</p>

## Linea base di pensiero — metodo "Ruoli, non contenitori" (2026-12-26)
Vedi `METODO-LINEA-BASE.md` nella root di questa repo (testo completo, 8 fasi).
Attivala con: "applica la linea base" / "brainstorming vero" / "non e' il massimo".
Regola: classifica prima i vincoli (H hard / E engineering / C convenzionale / I ignoto), separa i ruoli dai contenitori, prototipo minimo con soglia scritta prima. Ogni "impossibile" va datato: "impossibile con [strumenti] al [data]".
