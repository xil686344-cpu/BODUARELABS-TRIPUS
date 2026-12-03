**🇬🇧 English** | [🇮🇹 Italiano](README.it.md) | [🇪🇸 Español](README.es.md) | [🇫🇷 Français](README.fr.md) | [🇩🇪 Deutsch](README.de.md)

# Tripus

![Tripus: destination in, full trip out — itinerary, budget, bookings](docs/screenshot-tripus-en.png)

![Tripus demo: destination, interests, itinerary, budget — step by step](docs/demo-tripus-en.gif)

macOS desktop app, your **pocket travel agent**: tell it where you want to go, your interests, party size and budget — it organizes everything: day-by-day itinerary, budget split, booking links, saved trips, export. BoduareLabs ©. Runs on **Catalina (10.15)** and later. **Offline-first**: built-in planner, no account, AI optional.

*Window: trip inputs + interests, generated plan, budget panel, booking buttons, saved trips (mockup faithful to the tkinter code).*

## Features

- 🧳 Destination + days + people + budget + travel style (relaxed/balanced/intense) + 10 interests
- 🗺️ Day-by-day itinerary (morning/afternoon/evening) built from your interests
- 💶 Budget split (flights, hotel, food, activities, transport) + per-day-per-person cost
- 🔗 One-click booking search: Google Flights, Skyscanner, Booking, Airbnb, TripAdvisor, Maps
- 💾 Saved trips (JSON in `lavoro/piani/`), reload with double-click, export to Markdown/TXT
- 🤖 Optional AI (local Ollama or Claude/OpenAI-compatible) for richer itineraries
- 🐍 Stdlib Python 3.8 + tkinter only: zero dependencies, runs on Catalina

## Requirements

- macOS **Catalina (10.15)** or later, Python 3.8+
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

## License

**MIT © 2026 BoduareLabs** — full text in [`LICENSE`](LICENSE).










<p align="center">BoduareLabs ©</p>
