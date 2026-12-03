# Tripus — © 2026 BoduareLabs — Licenza MIT (vedi LICENSE)
"""Pianificatore di viaggio: offline integrato + AI opzionale.

Offline: suddivisione budget per stile viaggio + itinerario giorno per
giorno costruito dagli interessi (mattina/pomeriggio/sera a rotazione).
AI (ollama/anthropic/openai/custom): stesso schema JSON ma testi piu ricchi.
"""
import json
import urllib.request

PROVIDERS = {
    "offline": {"kind": "offline", "url": None, "timeout": 0},
    "ollama": {"kind": "ollama", "url": "http://127.0.0.1:11434/api/chat",
               "timeout": 600},
    "anthropic": {"kind": "anthropic",
                  "url": "https://api.anthropic.com/v1/messages",
                  "timeout": 180},
    "openai": {"kind": "openai",
               "url": "https://api.openai.com/v1/chat/completions",
               "timeout": 180},
    "custom": {"kind": "openai", "url": None, "timeout": 180},
}

# (mattina, pomeriggio, sera) per interesse
ATT = {
    "mare": ("mattina in spiaggia o caletta poco affollata",
             "bagno + pranzo vista mare in un chiosco locale",
             "passeggiata sul lungomare e cena di pesce"),
    "montagna": ("escursione panoramica al mattino presto",
                 "rifugio per pranzo + sentiero nel pomeriggio",
                 "cena tipica di montagna in paese"),
    "cultura": ("museo o centro storico con audioguida",
               "chiese, piazze e mercati coperti",
               "spettacolo serale o quartiere storico illuminato"),
    "cibo": ("colazione tipica + mercato alimentare",
             "tour street-food e botteghe locali",
             "cena nel ristorante piu consigliato dalla zona"),
    "nightlife": ("mattina libera, brunch tardivo",
                  "aperitivo panoramico al tramonto",
                  "serata tra locali e musica dal vivo"),
    "natura": ("parco o riserva naturale all'alba",
               "trekking leggero + picnic",
               "tramonto in un punto panoramico"),
    "shopping": ("vie dello shopping + artigianato locale",
                "mercati e outlet della zona",
                "serata libera in centro"),
    "sport": ("attivita sportiva al mattino (bici, surf, corsa)",
              "esperienza attiva guidata del posto",
              "cena proteica e riposo"),
    "relax": ("mattina lenta: colazione + terme o spa",
              "pennichella + giardini o caffetteria",
              "cena tranquilla e passeggiata"),
    "famiglia": ("attrazione per tutte le eta al mattino",
                 "parco o attivita per bambini",
                 "cena presto in posto family-friendly"),
}
DEFAULT_MIX = ["cultura", "cibo", "relax"]

STILI_SPLIT = {
    "rilassato": (("voli", 0.30), ("hotel", 0.38), ("cibo", 0.16),
                  ("attivita", 0.08), ("trasporti", 0.08)),
    "bilanciato": (("voli", 0.32), ("hotel", 0.34), ("cibo", 0.16),
                   ("attivita", 0.12), ("trasporti", 0.06)),
    "intenso": (("voli", 0.32), ("hotel", 0.29), ("cibo", 0.16),
                ("attivita", 0.17), ("trasporti", 0.06)),
}
VOCI_IT = {"voli": "Voli", "hotel": "Hotel", "cibo": "Cibo",
           "attivita": "Attivita", "trasporti": "Trasporti"}


def euro(v):
    try:
        return ("%s" % format(float(v), ",.0f")).replace(",", ".")
    except (TypeError, ValueError):
        return "?"


def build_offline(inp):
    dest = inp.get("destinazione", "Ovunque") or "Ovunque"
    giorni = max(1, int(inp.get("giorni", 7)))
    persone = max(1, int(inp.get("persone", 2)))
    budget = max(100.0, float(inp.get("budget", 2000)))
    stile = inp.get("stile", "bilanciato")
    interessi = [k for k in inp.get("interessi", []) if k in ATT]
    if not interessi:
        interessi = list(DEFAULT_MIX)

    split = dict(STILI_SPLIT.get(stile, STILI_SPLIT["bilanciato"]))
    voci = {v: round(budget * q, 2) for v, q in split.items()}
    al_giorno_persona = round(budget / giorni / persone, 2)

    itinerario = []
    for d in range(1, giorni + 1):
        k = interessi[(d - 1) % len(interessi)]
        m, p, s = ATT[k]
        itinerario.append({"giorno": d, "tema": k,
                           "mattina": m, "pomeriggio": p, "sera": s})

    consigli = [
        "Prenota i voli 6-8 settimane prima: e la voce che oscilla di piu.",
        "Hotel: confronta cancellazione gratuita vs tariffa scontata.",
        "Tieni un margine imprevisti del 10% fuori dal budget attivita.",
        "Controlla documenti, assicurazione viaggio e pass trasporti locali.",
    ]
    return {"destinazione": dest, "giorni": giorni, "persone": persone,
            "budget": round(budget, 2), "stile": stile,
            "interessi": interessi, "voci": voci,
            "al_giorno_persona": al_giorno_persona,
            "itinerario": itinerario, "consigli": consigli,
            "motore": "offline"}


PROMPT = (
    "Sei un agente di viaggi. Con questi dati: DESTINAZIONE={dest}, "
    "GIORNI={giorni}, PERSONE={persone}, BUDGET_EUR={budget}, "
    "STILE={stile}, INTERESSI={interessi}, crea un piano di viaggio. "
    "Rispondi SOLO con un oggetto JSON valido, senza testo attorno, "
    "con queste chiavi: "
    '{"voci": {"voli": euro, "hotel": euro, "cibo": euro, '
    '"attivita": euro, "trasporti": euro}, '
    '"itinerario": [{"giorno": 1, "tema": "...", "mattina": "...", '
    '"pomeriggio": "...", "sera": "..."}] (uno per giorno), '
    '"consigli": ["4 consigli pratici"]}. '
    "Le voci devono sommare circa al budget."
)


def _post(url, body, headers, timeout=180):
    req = urllib.request.Request(
        url, data=json.dumps(body).encode("utf-8"),
        headers={"Content-Type": "application/json", **headers},
        method="POST")
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.load(r)


def _ai_text(cfg, prompt):
    provider = cfg.get("provider", "offline")
    m = PROVIDERS[provider]
    base = m["url"] or cfg.get("base_url", "")
    if not base:
        raise RuntimeError("provider custom senza base_url in config")
    model = cfg.get("model", "")
    maxt = cfg.get("max_tokens_risposta", 1500)
    if m["kind"] == "ollama":
        j = _post(base, {"model": model, "stream": False,
                         "options": {"num_predict": maxt},
                         "messages": [{"role": "user",
                                       "content": prompt}]}, {},
                  timeout=m["timeout"])
        return (j.get("message") or {}).get("content", "")
    key = cfg.get("_llm_key", "")
    if not key:
        raise RuntimeError("manca TRIPUS_LLM_KEY per il provider %s"
                           % provider)
    if m["kind"] == "anthropic":
        j = _post(base, {"model": model, "max_tokens": maxt,
                         "messages": [{"role": "user",
                                       "content": prompt}]},
                  {"x-api-key": key, "anthropic-version": "2023-06-01"},
                  timeout=m["timeout"])
        return "".join(b.get("text", "") for b in j.get("content", [])
                       if b.get("type") == "text")
    j = _post(base.rstrip("/") + "/chat/completions",
              {"model": model, "max_tokens": maxt,
               "messages": [{"role": "user", "content": prompt}]},
              {"Authorization": "Bearer " + key}, timeout=m["timeout"])
    ch = (j.get("choices") or [{}])[0].get("message", {})
    return ch.get("content", "")


def parse_plan(text, inp):
    i = text.find("{")
    if i < 0:
        raise ValueError("il modello non ha risposto in JSON")
    obj, _ = json.JSONDecoder().raw_decode(text[i:])
    if not isinstance(obj, dict) or "itinerario" not in obj:
        raise ValueError("JSON senza campo 'itinerario'")
    piano = build_offline(inp)
    voci = obj.get("voci") or {}
    for v in ("voli", "hotel", "cibo", "attivita", "trasporti"):
        try:
            piano["voci"][v] = round(float(voci[v]), 2)
        except (TypeError, ValueError, KeyError):
            pass
    itin = [g for g in (obj.get("itinerario") or [])
            if isinstance(g, dict)]
    if itin:
        piano["itinerario"] = itin[:piano["giorni"]]
    cons = [str(c) for c in (obj.get("consigli") or [])][:6]
    if cons:
        piano["consigli"] = cons
    piano["motore"] = "ai"
    return piano


def plan(cfg, inp):
    provider = cfg.get("provider", "offline")
    if provider not in PROVIDERS:
        raise ValueError("provider sconosciuto: %s (usa: %s)"
                         % (provider, ", ".join(PROVIDERS)))
    if provider == "offline":
        return build_offline(inp), ""
    prompt = PROMPT.format(
        dest=inp.get("destinazione", "?"), giorni=inp.get("giorni", 7),
        persone=inp.get("persone", 2), budget=inp.get("budget", 2000),
        stile=inp.get("stile", "bilanciato"),
        interessi=", ".join(inp.get("interessi", [])) or "mix")
    raw = _ai_text(cfg, prompt)
    return parse_plan(raw, inp), raw


def format_budget(piano):
    righe = ["Budget \u20ac%s (%d pers. x %d gg)" % (
        euro(piano.get("budget", 0)), piano.get("persone", 0),
        piano.get("giorni", 0))]
    for v in ("voli", "hotel", "cibo", "attivita", "trasporti"):
        righe.append("%s: \u20ac%s" % (
            VOCI_IT[v], euro((piano.get("voci") or {}).get(v, 0))))
    righe.append("Al giorno/persona: \u20ac%s" % euro(
        piano.get("al_giorno_persona", 0)))
    return "\n".join(righe)


def format_testo(piano):
    r = ["%s \u2014 %d giorni, %d persone, budget \u20ac%s (%s)" % (
        piano.get("destinazione", "?"), piano.get("giorni", 0),
        piano.get("persone", 0), euro(piano.get("budget", 0)),
        piano.get("stile", ""))]
    r.append("")
    r.append(format_budget(piano))
    r.append("")
    for g in piano.get("itinerario", []):
        r.append("Giorno %s (%s): %s / %s / %s" % (
            g.get("giorno", "?"), g.get("tema", ""),
            g.get("mattina", ""), g.get("pomeriggio", ""),
            g.get("sera", "")))
    r.append("")
    r.append("Consigli:")
    for c in piano.get("consigli", []):
        r.append("- " + c)
    return "\n".join(r)


def format_markdown(piano):
    r = ["# %s \u2014 piano di viaggio" % piano.get("destinazione",
                                                     "?"),
         "",
         "%d giorni \u00b7 %d persone \u00b7 budget \u20ac%s (%s)" % (
             piano.get("giorni", 0), piano.get("persone", 0),
             euro(piano.get("budget", 0)), piano.get("stile", "")),
         "",
         "## Budget",
         ""]
    for v in ("voli", "hotel", "cibo", "attivita", "trasporti"):
        r.append("- **%s**: \u20ac%s" % (
            VOCI_IT[v], euro((piano.get("voci") or {}).get(v, 0))))
    r += ["", "## Itinerario", ""]
    for g in piano.get("itinerario", []):
        r.append("### Giorno %s (%s)" % (g.get("giorno", "?"),
                                         g.get("tema", "")))
        r.append("- Mattina: %s" % g.get("mattina", ""))
        r.append("- Pomeriggio: %s" % g.get("pomeriggio", ""))
        r.append("- Sera: %s" % g.get("sera", ""))
        r.append("")
    r += ["## Consigli", ""]
    for c in piano.get("consigli", []):
        r.append("- " + c)
    return "\n".join(r) + "\n";
