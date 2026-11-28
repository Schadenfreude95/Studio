"""Funzioni condivise dagli script del sistema."""
import json
import os
import sys
from pathlib import Path

RADICE = Path(__file__).resolve().parents[2]
APPRESO = RADICE / "appreso"
MEMORIA = APPRESO / "memoria"
BASE = RADICE / "base"


def leggi_json(percorso, predefinito=None):
    p = Path(percorso)
    if not p.exists():
        return predefinito
    with open(p, encoding="utf-8") as f:
        return json.load(f)


def scrivi_json(percorso, dati):
    p = Path(percorso)
    p.parent.mkdir(parents=True, exist_ok=True)
    tmp = p.with_suffix(p.suffix + ".tmp")
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(dati, f, ensure_ascii=False, indent=2)
    os.replace(tmp, p)


def config():
    """Configurazione effettiva: default di base sovrascritti da appreso/memoria/config.json."""
    cfg = leggi_json(BASE / "config" / "default.json", {})
    utente = leggi_json(MEMORIA / "config.json", {})
    def unisci(a, b):
        for k, v in b.items():
            if isinstance(v, dict) and isinstance(a.get(k), dict):
                unisci(a[k], v)
            else:
                a[k] = v
        return a
    return unisci(cfg, utente)


def percorso_relativo_o_assoluto(p):
    p = Path(p)
    return p if p.is_absolute() else RADICE / p


def esci(msg, codice=1):
    print(msg, file=sys.stderr)
    sys.exit(codice)
