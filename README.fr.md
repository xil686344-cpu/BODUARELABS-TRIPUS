[🇬🇧 English](README.md) | [🇮🇹 Italiano](README.it.md) | [🇪🇸 Español](README.es.md) | **🇫🇷 Français** | [🇩🇪 Deutsch](README.de.md)

# Tripus

![Tripus : destination dedans, voyage complet dehors — itinéraire, budget, réservations](docs/screenshot-tripus-fr.png)

![Démo Tripus : destination, intérêts, itinéraire, budget — pas à pas](docs/demo-tripus-fr.gif)

App macOS, ton **agent de voyage de poche** : dis-lui où tu veux aller, tes centres d'intérêt, combien vous êtes et ton budget — il organise tout : itinéraire jour par jour, répartition du budget, liens de réservation, voyages enregistrés, export. BoduareLabs ©. Fonctionne sur **Catalina (10.15)** et versions suivantes. **D'abord hors-ligne** : planificateur intégré, sans compte, IA en option.

*Fenêtre : données du voyage + centres d'intérêt, plan généré, panneau budget, boutons de réservation, voyages enregistrés (maquette fidèle au code tkinter).*

## Fonctionnalités

- 🧳 Destination + jours + personnes + budget + style (détente/équilibré/intense) + 10 centres d'intérêt
- 🗺️ Itinéraire jour par jour (matin/après-midi/soir) construit avec tes centres d'intérêt
- 💶 Budget réparti (vols, hôtel, nourriture, activités, transports) + coût par jour et par personne
- 🔗 Recherche de réservations en un clic : Vols Google, Skyscanner, Booking, Airbnb, TripAdvisor, Maps
- 💾 Voyages enregistrés (JSON dans `lavoro/piani/`), recharge au double-clic, export Markdown/TXT
- 🤖 IA en option (Ollama local ou Claude/OpenAI-compatible) pour des itinéraires plus riches
- 🐍 Stdlib Python 3.8 + tkinter uniquement : zéro dépendance, fonctionne sur Catalina

## Prérequis

- macOS **Catalina (10.15)** ou version ultérieure, Python 3.8+
- Rien d'autre pour le planificateur intégré. Pour des itinéraires IA (choisis-en un) :
  - **Local (gratuit, hors-ligne)** : [Ollama](https://ollama.com) + `ollama pull qwen2.5:7b`
  - **Cloud (plus riche)** : clé API Anthropic ou OpenAI-compatible

## Démarrage rapide

```bash
git clone https://github.com/xil686344-cpu/BoduareLabs-Tripus.git
cd BoduareLabs-Tripus
cp config-esempio.json config.json   # planificateur hors-ligne (sans clé)
# …ou : cp config-esempio-ollama.json config.json   # IA locale
python3 tripus.py
```

1. Tape la **destination**, jours, personnes, budget, style, coche tes centres d'intérêt
2. **Organise le voyage** — itinéraire + budget en quelques secondes
3. Clique un bouton de réservation (ou exporte le plan en Markdown/TXT)
4. Chaque voyage finit dans l'Historique (`lavoro/viaggi.json` + `lavoro/piani/`)

## Fournisseurs

| `provider` dans config | Quoi | Clé | Notes |
|---|---|---|---|
| `offline` | Planificateur intégré | non | **par défaut** : gratuit, hors-ligne, instantané |
| `ollama` | Ollama sur 11434 (modèle texte) | non | gratuit, hors-ligne, lent sur CPU Intel |
| `anthropic` | API Claude | oui (`TRIPUS_LLM_KEY`) | itinéraires plus riches, voir `docs/GUIDA-PROVIDER.md` |
| `openai` | API OpenAI | oui (`TRIPUS_LLM_KEY`) | tout modèle texte |
| `custom` | tout endpoint OpenAI-compatible (`base_url`) | dépend | ex. autres serveurs sur ton réseau |

Clé par variable d'environnement ou trousseau (une fois) :

```bash
security add-generic-password -s tripus-llm -a api-key -w LA-CLÉ
```

## Réservations

| Bouton | Site |
|---|---|
| Vols Google | google.com/travel/flights |
| Skyscanner | skyscanner.it |
| Booking hôtel | booking.com |
| Airbnb | airbnb.it |
| TripAdvisor | tripadvisor.it |
| Google Maps | google.com/maps |

Seules des URL de recherche publiques s'ouvrent dans ton navigateur — aucun compte lié, aucun suivi par l'app.

## Confidentialité

Le mode hors-ligne n'envoie rien nulle part. Avec IA/cloud, seules les données du voyage (destination, centres d'intérêt, budget) vont au fournisseur choisi. La doc interne est en italien (voir `docs/GUIDA-PROVIDER.md`).

## Licence

**MIT © 2026 BoduareLabs** — texte complet dans [`LICENSE`](LICENSE).










<p align="center">BoduareLabs ©</p>
