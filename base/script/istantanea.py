"""Estrae la struttura di un .pptx in JSON: slide, forme (nome, tipo, posizione, testo, font), note.

Serve a fotografare la versione consegnata e a confrontarla con quella attuale.
Uso: python base/script/istantanea.py <file.pptx> [uscita.json]
"""
import hashlib
import json
import sys
from pathlib import Path

from pptx import Presentation
from pptx.util import Emu


def cm(v):
    return round(Emu(v).cm, 2) if v is not None else None


def forma(sh):
    d = {"nome": sh.name, "tipo": str(sh.shape_type).split(".")[-1].split(" ")[0] if sh.shape_type else "altro",
         "x": cm(sh.left), "y": cm(sh.top), "l": cm(sh.width), "h": cm(sh.height)}
    if sh.has_text_frame and sh.text_frame.text.strip():
        d["testo"] = sh.text_frame.text
        fonts = set()
        for p in sh.text_frame.paragraphs:
            for r in p.runs:
                f = r.font
                col = None
                try:
                    col = str(f.color.rgb) if f.color and f.color.type is not None else None
                except Exception:
                    pass
                fonts.add((f.name, f.size.pt if f.size else None, col))
        d["font"] = [list(x) for x in fonts]
    if sh.shape_type is not None and "PICTURE" in str(sh.shape_type):
        try:
            d["immagine_hash"] = hashlib.sha1(sh.image.blob).hexdigest()[:12]
        except Exception:
            pass
    return d


def main():
    if len(sys.argv) < 2:
        print(__doc__, file=sys.stderr)
        sys.exit(1)
    f = Path(sys.argv[1])
    prs = Presentation(str(f))
    dati = {"file": str(f.resolve()), "codice": prs.core_properties.identifier,
            "modificato_il": prs.core_properties.modified.isoformat() if prs.core_properties.modified else None,
            "hash_file": hashlib.sha1(f.read_bytes()).hexdigest()[:16], "slides": []}
    for i, s in enumerate(prs.slides, 1):
        note = s.notes_slide.notes_text_frame.text if s.has_notes_slide else ""
        dati["slides"].append({"n": i, "forme": [forma(sh) for sh in s.shapes], "note": note})
    testo = json.dumps(dati, ensure_ascii=False, indent=1)
    if len(sys.argv) > 2:
        Path(sys.argv[2]).parent.mkdir(parents=True, exist_ok=True)
        Path(sys.argv[2]).write_text(testo, encoding="utf-8")
        print(f"OK {sys.argv[2]}")
    else:
        print(testo)


if __name__ == "__main__":
    main()
