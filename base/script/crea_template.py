"""Crea template.pptx per una variante di brand a partire dal suo design-system.json.

Imposta dimensioni della slide, colori e font del tema, così il file resta coerente
anche quando l'utente aggiunge testi o forme a mano in PowerPoint.
Se la variante ha già un template fornito dall'utente (template-fornito.pptx/.potx),
lo usa come base e ne aggiorna solo le dimensioni se mancano.

Uso: python base/script/crea_template.py <cartella-variante>
"""
import sys
from pathlib import Path

from lxml import etree
from pptx import Presentation
from pptx.opc.constants import RELATIONSHIP_TYPE as RT
from pptx.util import Cm

sys.path.insert(0, str(Path(__file__).parent))
from comuni import esci, leggi_json, percorso_relativo_o_assoluto  # noqa: E402

A = "http://schemas.openxmlformats.org/drawingml/2006/main"


def main():
    if len(sys.argv) != 2:
        esci(__doc__)
    var = percorso_relativo_o_assoluto(sys.argv[1])
    ds = leggi_json(var / "design-system.json") or esci("design-system.json mancante")
    fornito = next((p for p in (var / "template-fornito.pptx", var / "template-fornito.potx") if p.exists()), None)
    prs = Presentation(str(fornito)) if fornito else Presentation()
    prs.slide_width = Cm(ds["slide"]["larghezza_cm"])
    prs.slide_height = Cm(ds["slide"]["altezza_cm"])

    if not fornito:
        tema = prs.slide_master.part.part_related_by(RT.THEME)
        root = etree.fromstring(tema.blob)
        ns = {"a": A}
        schema = root.find(".//a:clrScheme", ns)
        mappa = ds.get("tema", {})
        for nome_slot, token in mappa.items():
            slot = schema.find(f"a:{nome_slot}", ns)
            if slot is None:
                continue
            hexv = ds["colori"].get(token, token).lstrip("#").upper()
            for c in list(slot):
                slot.remove(c)
            etree.SubElement(slot, f"{{{A}}}srgbClr", val=hexv)
        schema.set("name", ds.get("nome", "Brand"))
        fonts = root.find(".//a:fontScheme", ns)
        for tag, chiave in (("majorFont", "titoli"), ("minorFont", "testo")):
            latin = fonts.find(f"a:{tag}/a:latin", ns)
            if latin is not None and ds.get("font", {}).get(chiave):
                latin.set("typeface", ds["font"][chiave])
        tema._blob = etree.tostring(root, xml_declaration=True, encoding="UTF-8", standalone=True)

    out = var / "template.pptx"
    prs.save(str(out))
    Presentation(str(out))
    print(f"OK {out}" + (" (da template fornito)" if fornito else ""))


if __name__ == "__main__":
    main()
