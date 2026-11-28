"""Genera un'immagine PNG per ogni slide di un .pptx (via LibreOffice + PyMuPDF).

Uso: python base/script/anteprime.py <file.pptx> <cartella-uscita> [dpi]
Stampa i percorsi delle immagini create, una per riga.
"""
import os
import platform
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path


def trova_soffice():
    for nome in ("soffice", "libreoffice"):
        p = shutil.which(nome)
        if p:
            return p
    candidati = {
        "Darwin": ["/Applications/LibreOffice.app/Contents/MacOS/soffice"],
        "Windows": [r"C:\Program Files\LibreOffice\program\soffice.exe",
                    r"C:\Program Files (x86)\LibreOffice\program\soffice.exe"],
    }.get(platform.system(), [])
    return next((c for c in candidati if os.path.exists(c)), None)


def main():
    if len(sys.argv) < 3:
        print(__doc__, file=sys.stderr)
        sys.exit(1)
    pptx, out = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
    dpi = int(sys.argv[3]) if len(sys.argv) > 3 else 110
    soffice = trova_soffice()
    if not soffice:
        print("ERRORE LibreOffice non trovato", file=sys.stderr)
        sys.exit(2)
    try:
        import pymupdf as fitz
    except ImportError:
        import fitz  # versioni vecchie di PyMuPDF
    out.mkdir(parents=True, exist_ok=True)
    for vecchio in out.glob("slide-*.png"):
        vecchio.unlink()
    with tempfile.TemporaryDirectory() as tmp:
        profilo = Path(tmp) / "profilo"
        subprocess.run([soffice, f"-env:UserInstallation=file:///{profilo.as_posix().lstrip('/')}",
                        "--headless", "--convert-to", "pdf", "--outdir", tmp, str(pptx)],
                       check=True, timeout=300, capture_output=True)
        pdf = Path(tmp) / (pptx.stem + ".pdf")
        doc = fitz.open(str(pdf))
        for i, pagina in enumerate(doc, 1):
            img = out / f"slide-{i:02d}.png"
            pagina.get_pixmap(dpi=dpi).save(str(img))
            print(img)


if __name__ == "__main__":
    main()
