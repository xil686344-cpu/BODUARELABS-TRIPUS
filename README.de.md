[🇬🇧 English](README.md) | [🇮🇹 Italiano](README.it.md) | [🇪🇸 Español](README.es.md) | [🇫🇷 Français](README.fr.md) | **🇩🇪 Deutsch**

# Tripus

![Tripus: Ziel rein, komplette Reise raus — Route, Budget, Buchungen](docs/screenshot-tripus-de.png)

![Tripus-Demo: Ziel, Interessen, Route, Budget — Schritt für Schritt](docs/demo-tripus-de.gif)

macOS-Desktop-App, dein **Reiseagent für die Tasche**: sag ihm, wohin du willst, deine Interessen, wie viele ihr seid und das Budget — er organisiert alles: Tages-Route, Budget-Aufteilung, Buchungslinks, gespeicherte Reisen, Export. BoduareLabs ©. Läuft auf **Catalina (10.15)** und neuer. **Zuerst offline**: eingebauter Planer, kein Konto, KI optional.

*Fenster: Reisedaten + Interessen, erzeugter Plan, Budget-Panel, Buchungsbuttons, gespeicherte Reisen (originalgetreues Mockup des tkinter-Codes).*

## Funktionen

- 🧳 Ziel + Tage + Personen + Budget + Stil (entspannt/ausgewogen/intensiv) + 10 Interessen
- 🗺️ Tages-Route (morgens/nachmittags/abends) aus deinen Interessen gebaut
- 💶 Budget aufgeteilt (Flüge, Hotel, Essen, Aktivitäten, Transport) + Kosten pro Tag und Person
- 🔗 Buchungssuche per Klick: Google Flüge, Skyscanner, Booking, Airbnb, TripAdvisor, Maps
- 💾 Gespeicherte Reisen (JSON in `lavoro/piani/`), per Doppelklick laden, Export nach Markdown/TXT
- 🤖 Optionale KI (lokales Ollama oder Claude/OpenAI-kompatibel) für reichere Routen
- 🐍 Nur Stdlib Python 3.8 + tkinter: null Abhängigkeiten, läuft auf Catalina

## Voraussetzungen

- macOS **Catalina (10.15)** oder neuer, Python 3.8+
- Sonst nichts für den eingebauten Planer. Für KI-Routen (eins wählen):
  - **Lokal (gratis, offline)**: [Ollama](https://ollama.com) + `ollama pull qwen2.5:7b`
  - **Cloud (reicher)**: Anthropic- oder OpenAI-kompatibler API-Schlüssel

## Schnellstart

```bash
git clone https://github.com/xil686344-cpu/BoduareLabs-Tripus.git
cd BoduareLabs-Tripus
cp config-esempio.json config.json   # Offline-Planer (kein Schlüssel)
# …oder: cp config-esempio-ollama.json config.json   # lokale KI
python3 tripus.py
```

1. **Ziel**, Tage, Personen, Budget, Stil tippen, Interessen ankreuzen
2. **Reise organisieren** — Route + Budget in Sekunden
3. Buchungsbutton klicken (oder Plan nach Markdown/TXT exportieren)
4. Jede Reise landet im Verlauf (`lavoro/viaggi.json` + `lavoro/piani/`)

## Anbieter

| `provider` in config | Was | Schlüssel | Hinweise |
|---|---|---|---|
| `offline` | Eingebauter Planer | nein | **Standard**: gratis, offline, sofort |
| `ollama` | Ollama auf 11434 (Textmodell) | nein | gratis, offline, langsam auf Intel-CPU |
| `anthropic` | Claude API | ja (`TRIPUS_LLM_KEY`) | reichere Routen, siehe `docs/GUIDA-PROVIDER.md` |
| `openai` | OpenAI API | ja (`TRIPUS_LLM_KEY`) | beliebiges Textmodell |
| `custom` | beliebiger OpenAI-kompatibler Endpunkt (`base_url`) | je nach | z. B. andere Server im Netzwerk |

Schlüssel per Umgebungsvariable oder Schlüsselbund (einmalig):

```bash
security add-generic-password -s tripus-llm -a api-key -w DER-SCHLÜSSEL
```

## Buchungen

| Button | Seite |
|---|---|
| Google Flüge | google.com/travel/flights |
| Skyscanner | skyscanner.it |
| Booking Hotel | booking.com |
| Airbnb | airbnb.it |
| TripAdvisor | tripadvisor.it |
| Google Maps | google.com/maps |

Im Browser öffnen sich nur öffentliche Such-URLs — keine verknüpften Konten, kein Tracking durch die App.

## Datenschutz

Der Offline-Modus sendet nichts irgendwohin. Mit KI/Cloud gehen nur die Reisedaten (Ziel, Interessen, Budget) an den gewählten Anbieter. Interne Docs sind auf Italienisch (siehe `docs/GUIDA-PROVIDER.md`).

## Lizenz

**MIT © 2026 BoduareLabs** — Volltext in [`LICENSE`](LICENSE).










<p align="center">BoduareLabs ©</p>
