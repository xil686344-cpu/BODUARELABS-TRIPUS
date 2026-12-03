[🇬🇧 English](README.md) | [🇮🇹 Italiano](README.it.md) | **🇪🇸 Español** | [🇫🇷 Français](README.fr.md) | [🇩🇪 Deutsch](README.de.md)

# Tripus

![Tripus: destino dentro, viaje completo fuera — itinerario, presupuesto, reservas](docs/screenshot-tripus-es.png)

![Demo Tripus: destino, intereses, itinerario, presupuesto — paso a paso](docs/demo-tripus-es.gif)

App macOS, tu **agente de viajes de bolsillo**: dile a dónde quieres ir, tus intereses, cuántas personas sois y el presupuesto — lo organiza todo: itinerario día a día, reparto del presupuesto, enlaces de reserva, viajes guardados, exportación. BoduareLabs ©. Funciona en **Catalina (10.15)** y posteriores. **Primero sin conexión**: planificador integrado, sin cuenta, IA opcional.

*Ventana: datos del viaje + intereses, plan generado, panel de presupuesto, botones de reserva, viajes guardados (maqueta fiel al código tkinter).*

## Funciones

- 🧳 Destino + días + personas + presupuesto + estilo (relajado/equilibrado/intenso) + 10 intereses
- 🗺️ Itinerario día a día (mañana/tarde/noche) construido con tus intereses
- 💶 Presupuesto repartido (vuelos, hotel, comida, actividades, transporte) + coste por día y persona
- 🔗 Búsqueda de reservas en un clic: Vuelos Google, Skyscanner, Booking, Airbnb, TripAdvisor, Mapas
- 💾 Viajes guardados (JSON en `lavoro/piani/`), recarga con doble clic, exporta a Markdown/TXT
- 🤖 IA opcional (Ollama local o Claude/OpenAI-compatible) para itinerarios más ricos
- 🐍 Solo stdlib Python 3.8 + tkinter: cero dependencias, funciona en Catalina

## Requisitos

- macOS **Catalina (10.15)** o posterior, Python 3.8+
- Nada más para el planificador integrado. Para itinerarios con IA (elige uno):
  - **Local (gratis, sin conexión)**: [Ollama](https://ollama.com) + `ollama pull qwen2.5:7b`
  - **Nube (más rico)**: clave API de Anthropic u OpenAI-compatible

## Inicio rápido

```bash
git clone https://github.com/xil686344-cpu/BoduareLabs-Tripus.git
cd BoduareLabs-Tripus
cp config-esempio.json config.json   # planificador sin conexión (sin clave)
# …o: cp config-esempio-ollama.json config.json   # IA local
python3 tripus.py
```

1. Escribe el **destino**, días, personas, presupuesto, estilo, marca tus intereses
2. **Organiza el viaje** — itinerario + presupuesto en segundos
3. Pulsa un botón de reserva (o exporta el plan a Markdown/TXT)
4. Cada viaje queda en el Historial (`lavoro/viaggi.json` + `lavoro/piani/`)

## Proveedores

| `provider` en config | Qué | Clave | Notas |
|---|---|---|---|
| `offline` | Planificador integrado | no | **por defecto**: gratis, sin conexión, instantáneo |
| `ollama` | Ollama en 11434 (modelo de texto) | no | gratis, sin conexión, lento en CPU Intel |
| `anthropic` | API Claude | sí (`TRIPUS_LLM_KEY`) | itinerarios más ricos, ver `docs/GUIDA-PROVIDER.md` |
| `openai` | API OpenAI | sí (`TRIPUS_LLM_KEY`) | cualquier modelo de texto |
| `custom` | cualquier endpoint OpenAI-compatible (`base_url`) | depende | ej. otros servidores en tu red |

Clave por variable de entorno o llavero (una vez):

```bash
security add-generic-password -s tripus-llm -a api-key -w LA-CLAVE
```

## Reservas

| Botón | Sitio |
|---|---|
| Vuelos Google | google.com/travel/flights |
| Skyscanner | skyscanner.it |
| Booking hotel | booking.com |
| Airbnb | airbnb.it |
| TripAdvisor | tripadvisor.it |
| Google Maps | google.com/maps |

En el navegador solo se abren URL de búsqueda públicas — sin cuentas vinculadas, sin rastreo por la app.

## Privacidad

El modo sin conexión no envía nada a ningún sitio. Con IA/nube, solo los datos del viaje (destino, intereses, presupuesto) van al proveedor elegido. La documentación interna está en italiano (ver `docs/GUIDA-PROVIDER.md`).

## Licencia

**MIT © 2026 BoduareLabs** — texto completo en [`LICENSE`](LICENSE).










<p align="center">BoduareLabs ©</p>
