"""Installa i font di una cartella per l'utente corrente (Windows, Mac, Linux) e verifica quelli presenti.

Uso:
  python base/script/font.py installa <cartella-font>
  python base/script/font.py verifica "Nome Font" ["Altro Font" ...]
Su Windows l'installazione è per l'utente corrente: non servono diritti di amministratore.
"""
import json
import os
import platform
import shutil
import sys
from pathlib import Path

ESTENSIONI = {".ttf", ".otf", ".ttc"}


def cartella_font_utente():
    s = platform.system()
    if s == "Darwin":
        return Path.home() / "Library" / "Fonts"
    if s == "Windows":
        return Path(os.environ["LOCALAPPDATA"]) / "Microsoft" / "Windows" / "Fonts"
    return Path.home() / ".local" / "share" / "fonts"


def cartelle_font_sistema():
    s = platform.system()
    if s == "Darwin":
        return [Path("/Library/Fonts"), Path("/System/Library/Fonts"), cartella_font_utente()]
    if s == "Windows":
        return [Path(os.environ.get("WINDIR", r"C:\Windows")) / "Fonts", cartella_font_utente()]
    return [Path("/usr/share/fonts"), Path("/usr/local/share/fonts"), cartella_font_utente()]


def installa(cartella):
    dest = cartella_font_utente()
    dest.mkdir(parents=True, exist_ok=True)
    installati = []
    for f in Path(cartella).rglob("*"):
        if f.suffix.lower() not in ESTENSIONI:
            continue
        target = dest / f.name
        shutil.copy2(f, target)
        if platform.system() == "Windows":
            import winreg
            with winreg.OpenKey(winreg.HKEY_CURRENT_USER, r"Software\Microsoft\Windows NT\CurrentVersion\Fonts", 0, winreg.KEY_SET_VALUE) as k:
                tipo = "OpenType" if f.suffix.lower() == ".otf" else "TrueType"
                winreg.SetValueEx(k, f"{f.stem} ({tipo})", 0, winreg.REG_SZ, str(target))
        installati.append(f.name)
    if platform.system() == "Linux":
        os.system("fc-cache -f >/dev/null 2>&1")
    print(json.dumps({"installati": installati, "cartella": str(dest),
                      "nota": "Riavvia PowerPoint per vedere i nuovi font."}, ensure_ascii=False, indent=1))


def verifica(nomi):
    file_presenti = [p.stem.lower().replace(" ", "").replace("-", "") for c in cartelle_font_sistema() if c.exists() for p in c.rglob("*") if p.suffix.lower() in ESTENSIONI]
    esito = {}
    for n in nomi:
        chiave = n.lower().replace(" ", "").replace("-", "")
        esito[n] = any(chiave in f for f in file_presenti)
    print(json.dumps(esito, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    if len(sys.argv) < 3 or sys.argv[1] not in ("installa", "verifica"):
        print(__doc__, file=sys.stderr)
        sys.exit(1)
    installa(sys.argv[2]) if sys.argv[1] == "installa" else verifica(sys.argv[2:])
