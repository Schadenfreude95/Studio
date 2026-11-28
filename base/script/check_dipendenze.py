"""Verifica le dipendenze del sistema e, con --installa, installa i pacchetti Python mancanti.

Uso: python base/script/check_dipendenze.py [--installa]
Stampa un JSON con l'esito di ogni controllo.
"""
import importlib
import json
import platform
import shutil
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from anteprime import trova_soffice  # noqa: E402

PACCHETTI = {"pptx": "python-pptx", "PIL": "Pillow", "lxml": "lxml", "pymupdf": "PyMuPDF"}


def main():
    installa = "--installa" in sys.argv
    esito = {"sistema_operativo": {"Darwin": "mac", "Windows": "windows"}.get(platform.system(), platform.system().lower()),
             "python": platform.python_version(), "python_ok": sys.version_info >= (3, 10), "pacchetti": {}}
    mancanti = []
    for mod, pip_nome in PACCHETTI.items():
        try:
            importlib.import_module(mod)
            esito["pacchetti"][pip_nome] = True
        except ImportError:
            esito["pacchetti"][pip_nome] = False
            mancanti.append(pip_nome)
    if installa and mancanti:
        r = subprocess.run([sys.executable, "-m", "pip", "install", "--user", *mancanti], capture_output=True, text=True)
        esito["installazione"] = "ok" if r.returncode == 0 else r.stderr[-800:]
        for mod, pip_nome in PACCHETTI.items():
            try:
                importlib.import_module(mod)
                esito["pacchetti"][pip_nome] = True
            except ImportError:
                pass
    esito["libreoffice"] = trova_soffice()
    esito["claude_cli"] = shutil.which("claude")
    esito["git"] = shutil.which("git")
    esito["tutto_ok"] = esito["python_ok"] and all(esito["pacchetti"].values()) and bool(esito["libreoffice"]) and bool(esito["claude_cli"])
    print(json.dumps(esito, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
