# Tripus — © 2026 BoduareLabs — Licenza MIT (vedi LICENSE)
"""Viaggi salvati in locale (JSON nel workspace)."""
import datetime
import json
import os
import re

FILENAME = "viaggi.json"


def _path(workspace):
    return os.path.join(workspace, FILENAME)


def load(workspace):
    p = _path(workspace)
    if not os.path.exists(p):
        return []
    try:
        with open(p, encoding="utf-8") as f:
            data = json.load(f)
        return data if isinstance(data, list) else []
    except (OSError, ValueError):
        return []


def add(workspace, entry):
    items = load(workspace)
    entry = dict(entry)
    entry["quando"] = datetime.datetime.now().isoformat(timespec="seconds")
    items.insert(0, entry)
    items = items[:200]
    with open(_path(workspace), "w", encoding="utf-8") as f:
        json.dump(items, f, ensure_ascii=False, indent=1)
    return items


def save_plan(workspace, piano):
    """Salva il piano completo in piani/ e ritorna il nome file."""
    dest = re.sub(r"[^a-zA-Z0-9]+", "-", piano.get("destinazione",
                                                   "viaggio"))
    nome = "%s-%s.json" % (datetime.datetime.now().strftime("%Y%m%d-%H%M%S"),
                           dest.strip("-").lower() or "viaggio")
    p = os.path.join(workspace, "piani", nome)
    with open(p, "w", encoding="utf-8") as f:
        json.dump(piano, f, ensure_ascii=False, indent=1)
    return nome


def load_plan(workspace, nome):
    if not nome:
        return None
    p = os.path.join(workspace, "piani", os.path.basename(nome))
    if not os.path.exists(p):
        return None
    try:
        with open(p, encoding="utf-8") as f:
            return json.load(f)
    except (OSError, ValueError):
        return None
