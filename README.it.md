[🇬🇧 English](README.md) | **🇮🇹 Italiano** | [🇪🇸 Español](README.es.md) | [🇫🇷 Français](README.fr.md) | [🇩🇪 Deutsch](README.de.md)

# Tripus

![Tripus: destinazione dentro, viaggio completo fuori — itinerario, budget, prenotazioni](docs/screenshot-tripus-it.png)

![Demo Tripus: destinazione, interessi, itinerario, budget — passo passo](docs/demo-tripus-it.gif)

App macOS, il tuo **agente di viaggi in tasca**: digli dove vuoi andare, i tuoi interessi, quante persone siete e il budget — organizza tutto lui: itinerario giorno per giorno, suddivisione budget, link prenotazioni, viaggi salvati, export. BoduareLabs ©. Gira su **Catalina (10.15)** in poi. **Prima offline**: pianificatore integrato, niente account, AI opzionale.

*Finestra: dati viaggio + interessi, piano generato, pannello budget, bottoni prenotazione, viaggi salvati (mockup fedele al codice tkinter).*

## Funzioni

- 🧳 Destinazione + giorni + persone + budget + stile (rilassato/bilanciato/intenso) + 10 interessi
- 🗺️ Itinerario giorno per giorno (mattina/pomeriggio/sera) costruito dai tuoi interessi
- 💶 Budget suddiviso (voli, hotel, cibo, attività, trasporti) + costo al giorno per persona
- 🔗 Ricerca prenotazioni one-click: Voli Google, Skyscanner, Booking, Airbnb, TripAdvisor, Mappe
- 💾 Viaggi salvati (JSON in `lavoro/piani/`), ricarica con doppio click, export in Markdown/TXT
- 🤖 AI opzionale (Ollama locale o Claude/OpenAI-compatibile) per itinerari più ricchi
- 🐍 Solo stdlib Python 3.8 + tkinter: zero dipendenze, gira su Catalina

## Requisiti

- macOS **Catalina (10.15)** o superiore, Python 3.8+
- Nient'altro per il pianificatore integrato. Per itinerari AI (scegline uno):
  - **Locale (gratis, offline)**: [Ollama](https://ollama.com) + `ollama pull qwen2.5:7b`
  - **Cloud (più ricco)**: chiave API Anthropic o OpenAI-compatibile

## Avvio rapido

```bash
git clone https://github.com/xil686344-cpu/BoduareLabs-Tripus.git
cd BoduareLabs-Tripus
cp config-esempio.json config.json   # pianificatore offline (niente chiave)
# …oppure: cp config-esempio-ollama.json config.json   # AI locale
python3 tripus.py
```

1. Scrivi la **destinazione**, giorni, persone, budget, stile, spunta gli interessi
2. **Organizza il viaggio** — itinerario + budget in pochi secondi
3. Clicca un bottone prenotazione (o esporta il piano in Markdown/TXT)
4. Ogni viaggio finisce nello Storico (`lavoro/viaggi.json` + `lavoro/piani/`)

## Gestori

| `provider` in config | Cosa | Chiave | Note |
|---|---|---|---|
| `offline` | Pianificatore integrato | no | **default**: gratis, offline, istantaneo |
| `ollama` | Ollama su 11434 (modello testo) | no | gratis, offline, lento su CPU Intel |
| `anthropic` | API Claude | sì (`TRIPUS_LLM_KEY`) | itinerari più ricchi, vedi `docs/GUIDA-PROVIDER.md` |
| `openai` | API OpenAI | sì (`TRIPUS_LLM_KEY`) | qualsiasi modello testo |
| `custom` | qualsiasi endpoint OpenAI-compatibile (`base_url`) | dipende | es. altri server in rete locale |

Chiave via variabile d'ambiente o portachiavi (una volta):

```bash
security add-generic-password -s tripus-llm -a api-key -w LA-CHIAVE
```

## Prenotazioni

| Bottone | Sito |
|---|---|
| Voli Google | google.com/travel/flights |
| Skyscanner | skyscanner.it |
| Booking hotel | booking.com |
| Airbnb | airbnb.it |
| TripAdvisor | tripadvisor.it |
| Google Maps | google.com/maps |

Nel browser si aprono solo URL di ricerca pubblici — niente account collegati, niente tracciamento dall'app.

## Privacy

La modalità offline non invia niente da nessuna parte. Con AI/cloud, solo i dati del viaggio (destinazione, interessi, budget) vanno al gestore scelto.

## Licenza

**MIT © 2026 BoduareLabs** — testo completo in [`LICENSE`](LICENSE).










<p align="center">BoduareLabs ©</p>
