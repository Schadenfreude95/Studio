"""Storico delle modifiche al sistema: backup prima di ogni cambiamento, elenco e ripristino.

Uso:
  python base/script/storico.py backup "<motivo>"
  python base/script/storico.py elenco
  python base/script/storico.py ripristina <id-backup>
Il backup copia regole, brand (esclusi i file degli asset), memoria, skill, agenti e configurazione.
Progetti e monitoraggio non vengono toccati.
"""
import datetime as dt
import json
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from comuni import APPRESO, RADICE  # noqa: E402

DIR = APPRESO / "storico"
DA_SALVARE = [".claude", "CLAUDE.md", "appreso/regole", "appreso/brand", "appreso/memoria"]


def ignora(cartella, nomi):
    return [n for n in nomi if n == "asset" and "brand" in str(cartella)]


def backup(motivo):
    ident = dt.datetime.now().strftime("%Y%m%d-%H%M%S")
    k = 1
    while (DIR / "backup" / ident).exists():
        k += 1
        ident = dt.datetime.now().strftime("%Y%m%d-%H%M%S") + f"-{k}"
    dest = DIR / "backup" / ident
    for voce in DA_SALVARE:
        src = RADICE / voce
        if not src.exists():
            continue
        if src.is_dir():
            shutil.copytree(src, dest / voce, ignore=ignora)
        else:
            (dest / voce).parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src, dest / voce)
    (dest / "motivo.txt").write_text(motivo, encoding="utf-8")
    with open(DIR / "changelog.md", "a", encoding="utf-8") as f:
        f.write(f"- {ident} — backup prima di: {motivo}\n")
    print(json.dumps({"backup": ident}))
    return ident


def elenco():
    voci = []
    for d in sorted((DIR / "backup").glob("2*"), reverse=True):
        m = d / "motivo.txt"
        voci.append({"id": d.name, "motivo": m.read_text(encoding="utf-8") if m.exists() else ""})
    print(json.dumps(voci, ensure_ascii=False, indent=1))


def ripristina(ident):
    src = DIR / "backup" / ident
    if not src.exists():
        print(f"backup {ident} non trovato", file=sys.stderr)
        sys.exit(1)
    backup(f"stato prima del ripristino di {ident}")
    for voce in DA_SALVARE:
        b = src / voce
        if not b.exists():
            continue
        target = RADICE / voce
        if b.is_dir():
            for f in b.rglob("*"):
                if f.is_file():
                    t = target / f.relative_to(b)
                    t.parent.mkdir(parents=True, exist_ok=True)
                    shutil.copy2(f, t)
        else:
            shutil.copy2(b, target)
    with open(DIR / "changelog.md", "a", encoding="utf-8") as f:
        f.write(f"- {dt.datetime.now():%Y%m%d-%H%M%S} — ripristinato il backup {ident}\n")
    print(json.dumps({"ripristinato": ident, "nota": "I file creati dopo il backup non sono stati cancellati: verificarli con /storico."}))


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(__doc__, file=sys.stderr)
        sys.exit(1)
    cmd = sys.argv[1]
    if cmd == "backup":
        backup(" ".join(sys.argv[2:]) or "senza motivo")
    elif cmd == "elenco":
        elenco()
    elif cmd == "ripristina" and len(sys.argv) > 2:
        ripristina(sys.argv[2])
    else:
        print(__doc__, file=sys.stderr)
        sys.exit(1)
