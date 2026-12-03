# Tripus — © 2026 BoduareLabs — Licenza MIT (vedi LICENSE)
"""Configurazione: file JSON + variabili d'ambiente + portachiavi macOS."""
import json
import os
import subprocess

DEFAULTS = {
    "provider": "offline",  # offline | ollama | anthropic | openai | custom
    "base_url": "http://127.0.0.1:11434/v1",  # usato solo da custom
    "model": "qwen2.5:7b",  # modello testo (locale o cloud)
    "max_tokens_risposta": 1500,
    "valuta": "EUR",
    "stile": "bilanciato",
    "sites": ["voli", "skyscanner", "booking", "airbnb", "tripadvisor",
              "mappe"],
    "workspace": "./lavoro",
}


def load(path):
    cfg = dict(DEFAULTS)
    if path and os.path.exists(path):
        with open(path, encoding="utf-8") as f:
            cfg.update(json.load(f))
    ws = os.path.abspath(cfg["workspace"])
    os.makedirs(ws, exist_ok=True)
    os.makedirs(os.path.join(ws, "piani"), exist_ok=True)
    os.makedirs("logs", exist_ok=True)
    cfg["workspace"] = ws
    return cfg


def _keychain(service, account):
    try:
        out = subprocess.run(
            ["security", "find-generic-password", "-s", service,
             "-a", account, "-w"],
            capture_output=True, text=True, timeout=10)
        if out.returncode == 0:
            return out.stdout.strip()
    except Exception:
        pass
    return None


def llm_key(cfg):
    return (os.environ.get("TRIPUS_LLM_KEY")
            or _keychain("tripus-llm", "api-key"))
