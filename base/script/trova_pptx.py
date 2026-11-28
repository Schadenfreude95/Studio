"""Cerca nelle cartelle indicate i .pptx con un certo codice di progetto (proprietà nascosta 'identifier').

Trova il file anche se rinominato, spostato o copiato. Stampa JSON con tutte le copie,
dalla più recente alla meno recente.
Uso: python base/script/trova_pptx.py <codice> [cartella ...]
Senza cartelle usa percorsi.cartelle_monitorate e percorsi.destinazione_pptx della configurazione.
"""
import json
import sys
from pathlib import Path

from pptx import Presentation

sys.path.insert(0, str(Path(__file__).parent))
from comuni import config  # noqa: E402


def main():
    if len(sys.argv) < 2:
        print(__doc__, file=sys.stderr)
        sys.exit(1)
    codice = sys.argv[1]
    cartelle = sys.argv[2:]
    if not cartelle:
        p = config().get("percorsi", {})
        cartelle = list(p.get("cartelle_monitorate", [])) + ([p["destinazione_pptx"]] if p.get("destinazione_pptx") else [])
    trovati = []
    for c in dict.fromkeys(cartelle):
        base = Path(c).expanduser()
        if not base.exists():
            continue
        for f in base.rglob("*.pptx"):
            if f.name.startswith("~$"):
                continue
            try:
                if Presentation(str(f)).core_properties.identifier == codice:
                    trovati.append({"file": str(f.resolve()), "mtime": f.stat().st_mtime})
            except Exception:
                continue
    trovati.sort(key=lambda x: x["mtime"], reverse=True)
    print(json.dumps({"codice": codice, "copie": trovati}, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
