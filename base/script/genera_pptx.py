"""Genera un .pptx modificabile da una specifica JSON (formato in base/regole/formato-layout.md).

Uso: python base/script/genera_pptx.py <specifica.json>
"""
import copy
import sys
from pathlib import Path

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_CONNECTOR, MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.oxml.ns import qn
from pptx.util import Cm, Emu, Pt

sys.path.insert(0, str(Path(__file__).parent))
from comuni import esci, leggi_json, percorso_relativo_o_assoluto  # noqa: E402

ALLINEA = {"sx": PP_ALIGN.LEFT, "centro": PP_ALIGN.CENTER, "dx": PP_ALIGN.RIGHT, "giustificato": PP_ALIGN.JUSTIFY}
ANCORA = {"alto": MSO_ANCHOR.TOP, "centro": MSO_ANCHOR.MIDDLE, "basso": MSO_ANCHOR.BOTTOM}
FORME = {"rettangolo": MSO_SHAPE.RECTANGLE, "rettangolo_arrotondato": MSO_SHAPE.ROUNDED_RECTANGLE,
         "ellisse": MSO_SHAPE.OVAL, "freccia": MSO_SHAPE.RIGHT_ARROW, "triangolo": MSO_SHAPE.ISOSCELES_TRIANGLE}


class Griglia:
    def __init__(self, ds):
        s, g = ds["slide"], ds["griglia"]
        m = g["margini_cm"]
        self.W, self.H = s["larghezza_cm"], s["altezza_cm"]
        self.ml, self.mr, self.mt, self.mb = m["sinistro"], m["destro"], m["alto"], m["basso"]
        self.col, self.row, self.gut = g["colonne"], g["righe"], g["gutter_cm"]
        cw = self.W - self.ml - self.mr
        ch = self.H - self.mt - self.mb
        self.cw = (cw - self.gut * (self.col - 1)) / self.col
        self.rh = (ch - self.gut * (self.row - 1)) / self.row

    def box(self, el):
        if "box_cm" in el and isinstance(el["box_cm"], list):
            return el["box_cm"]
        b = el.get("box")
        if b == "pieno":
            if el.get("dentro_margini"):
                return [self.ml, self.mt, self.W - self.ml - self.mr, self.H - self.mt - self.mb]
            return [0, 0, self.W, self.H]
        c, r, w, h = b
        x = self.ml + (c - 1) * (self.cw + self.gut)
        y = self.mt + (r - 1) * (self.rh + self.gut)
        return [x, y, w * self.cw + (w - 1) * self.gut, h * self.rh + (h - 1) * self.gut]


class Generatore:
    def __init__(self, spec):
        self.spec = spec
        self.brand = percorso_relativo_o_assoluto(spec["brand_dir"])
        self.ds = leggi_json(self.brand / "design-system.json") or esci("design-system.json non trovato in " + str(self.brand))
        self.g = Griglia(self.ds)
        self.asset_dir = self.brand / "asset"
        tpl = spec.get("template")
        tpl = percorso_relativo_o_assoluto(tpl) if tpl else self.brand / "template.pptx"
        self.prs = Presentation(str(tpl)) if tpl.exists() else Presentation()
        self._svuota()
        self.prs.slide_width = Cm(self.g.W)
        self.prs.slide_height = Cm(self.g.H)
        self.layout = self._layout_vuoto()
        self.avvisi = []

    def _svuota(self):
        lista = self.prs.slides._sldIdLst
        for sld in list(lista):
            self.prs.part.drop_rel(sld.get(qn("r:id")))
            lista.remove(sld)

    def _layout_vuoto(self):
        migliori = sorted(self.prs.slide_layouts, key=lambda l: len(l.placeholders))
        for l in self.prs.slide_layouts:
            if l.name.lower() in ("blank", "vuota", "vuoto", "empty"):
                return l
        return migliori[0]

    def colore(self, nome):
        if nome is None:
            return None
        v = self.ds["colori"].get(nome, nome)
        v = v.lstrip("#")
        if len(v) != 6:
            self.avvisi.append(f"colore non valido: {nome}")
            return RGBColor(0, 0, 0)
        return RGBColor.from_string(v.upper())

    def stile(self, nome, override):
        st = copy.deepcopy(self.ds.get("stili_testo", {}).get(nome or "corpo", {}))
        for k in ("pt", "colore", "allineamento", "ancoraggio", "grassetto", "corsivo", "font", "interlinea", "maiuscolo"):
            if k in override:
                st[k] = override[k]
        fonte = st.get("font", "testo")
        st["font_nome"] = self.ds.get("font", {}).get(fonte, fonte)
        return st

    def _nome(self, n, el, i):
        return f"{self.spec['progetto']['codice']}|s{n}|{el.get('ruolo', el['tipo'])}|{i}"

    def _applica_run(self, run, st):
        f = run.font
        f.name = st.get("font_nome")
        if "pt" in st:
            f.size = Pt(st["pt"])
        f.bold = bool(st.get("grassetto", False))
        f.italic = bool(st.get("corsivo", False))
        c = self.colore(st.get("colore"))
        if c is not None:
            f.color.rgb = c

    def testo(self, slide, el, n, i):
        x, y, w, h = self.g.box(el)
        if el.get("proporzione") == "quadrato":
            x, y, w, h = self._quadrato(x, y, w, h, el.get("centra", False))
        tb = slide.shapes.add_textbox(Cm(x), Cm(y), Cm(w), Cm(h))
        tb.name = self._nome(n, el, i)
        tf = tb.text_frame
        tf.word_wrap = True
        tf.auto_size = None
        for lato in ("margin_left", "margin_right", "margin_top", "margin_bottom"):
            setattr(tf, lato, Emu(0))
        base = self.stile(el.get("stile"), el)
        tf.vertical_anchor = ANCORA.get(base.get("ancoraggio", "alto"), MSO_ANCHOR.TOP)
        paragrafi = el.get("paragrafi") or [{"testo": el.get("testo", "")}]
        for k, par in enumerate(paragrafi):
            p = tf.paragraphs[0] if k == 0 else tf.add_paragraph()
            st = self.stile(par.get("stile", el.get("stile")), {**{kk: el[kk] for kk in el if kk in ("colore", "allineamento")}, **par})
            testo = par.get("testo", "")
            if st.get("maiuscolo"):
                testo = testo.upper()
            if par.get("elenco"):
                testo = "• " + testo
                p.level = int(par.get("livello", 0))
            p.alignment = ALLINEA.get(st.get("allineamento", "sx"), PP_ALIGN.LEFT)
            if st.get("interlinea"):
                p.line_spacing = float(st["interlinea"])
            if k > 0:
                p.space_before = Pt(st.get("spazio_prima_pt", 6))
            run = p.add_run()
            run.text = testo
            self._applica_run(run, st)
            if st.get("pt") and self.ds.get("leggibilita", {}).get("pt_minimo") and st["pt"] < self.ds["leggibilita"]["pt_minimo"] and el.get("stile") not in self.ds.get("leggibilita", {}).get("stili_esclusi", ["nota"]):
                self.avvisi.append(f"slide {n}: testo '{el.get('ruolo')}' a {st['pt']}pt sotto il minimo di leggibilità")
        return tb

    def immagine(self, slide, el, n, i):
        f = self.asset_dir / el["asset"]
        if not f.exists():
            self.avvisi.append(f"slide {n}: asset mancante {el['asset']}")
            return None
        x, y, w, h = self.g.box(el)
        from PIL import Image
        with Image.open(f) as im:
            iw, ih = im.size
        if el.get("adatta", "contieni") == "riempi":
            pic = slide.shapes.add_picture(str(f), Cm(x), Cm(y), Cm(w), Cm(h))
            r_box, r_img = w / h, iw / ih
            if r_img > r_box:
                taglio = (1 - r_box / r_img) / 2
                pic.crop_left = pic.crop_right = taglio
            else:
                taglio = (1 - r_img / r_box) / 2
                pic.crop_top = pic.crop_bottom = taglio
        else:
            s = min(w / iw, h / ih)
            nw, nh = iw * s, ih * s
            allinea = el.get("allineamento", "sx")
            ox = 0 if allinea == "sx" else (w - nw) / 2 if allinea == "centro" else w - nw
            pic = slide.shapes.add_picture(str(f), Cm(x + ox), Cm(y + (h - nh) / 2), Cm(nw), Cm(nh))
        pic.name = self._nome(n, el, i)
        return pic

    @staticmethod
    def _quadrato(x, y, w, h, centra=False):
        """Quadrato inscritto nel box: allineato a sinistra (o centrato) e centrato in verticale."""
        lato = min(w, h)
        return x + ((w - lato) / 2 if centra else 0), y + (h - lato) / 2, lato, lato

    @staticmethod
    def _senza_stile(sh):
        st = sh._element.find(qn("p:style"))
        if st is not None:
            sh._element.remove(st)

    def forma(self, slide, el, n, i):
        x, y, w, h = self.g.box(el)
        tipo = el.get("forma", "rettangolo")
        if el.get("proporzione") == "quadrato" or tipo == "ellisse" and el.get("proporzione") != "libera":
            x, y, w, h = self._quadrato(x, y, w, h, el.get("centra", False))
        if tipo == "linea":
            sh = slide.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, Cm(x), Cm(y), Cm(x + w), Cm(y + (h if h > 0.1 else 0)))
            self._senza_stile(sh)
            sh.line.color.rgb = self.colore(el.get("colore", "primario"))
            sh.line.width = Pt(el.get("bordo", {}).get("pt", 1.5))
        else:
            sh = slide.shapes.add_shape(FORME.get(tipo, MSO_SHAPE.RECTANGLE), Cm(x), Cm(y), Cm(w), Cm(h))
            self._senza_stile(sh)
            if tipo == "rettangolo_arrotondato":
                sh.adjustments[0] = float(el.get("raggio", self.ds.get("raggio_angoli", 0.08)))
            if el.get("colore"):
                sh.fill.solid()
                sh.fill.fore_color.rgb = self.colore(el["colore"])
                if el.get("trasparenza"):
                    alpha = sh.fill._xPr.find(qn("a:solidFill"))[0]
                    a = alpha.makeelement(qn("a:alpha"), {"val": str(int((100 - el["trasparenza"]) * 1000))})
                    alpha.append(a)
            else:
                sh.fill.background()
            if el.get("bordo"):
                sh.line.color.rgb = self.colore(el["bordo"].get("colore", "primario"))
                sh.line.width = Pt(el["bordo"].get("pt", 1))
            else:
                sh.line.fill.background()
            sh.shadow.inherit = False
            if sh.has_text_frame:
                sh.text_frame.text = ""
        sh.name = self._nome(n, el, i)
        return sh

    def sfondo(self, slide, s, n):
        sf = s.get("sfondo")
        if not sf:
            return
        if "colore" in sf:
            fill = slide.background.fill
            fill.solid()
            fill.fore_color.rgb = self.colore(sf["colore"])
        elif "asset" in sf:
            self.immagine(slide, {"tipo": "immagine", "asset": sf["asset"], "box": "pieno", "adatta": "riempi", "ruolo": "sfondo"}, n, 0)

    def slide(self, s):
        n = s.get("n", len(self.prs.slides) + 1)
        sl = self.prs.slides.add_slide(self.layout)
        for ph in list(sl.placeholders):
            ph._element.getparent().remove(ph._element)
        self.sfondo(sl, s, n)
        elementi = [e for e in s.get("elementi", []) if e.get("dietro")] + [e for e in s.get("elementi", []) if not e.get("dietro")]
        for fisso in self.ds.get("elementi_fissi", []):
            if s.get("archetipo") not in fisso.get("escludi_archetipi", []) and not s.get("senza_elementi_fissi"):
                elementi.append({**fisso, "ruolo": fisso.get("ruolo", "fisso")})
        for i, el in enumerate(elementi, 1):
            fn = {"testo": self.testo, "immagine": self.immagine, "forma": self.forma}.get(el["tipo"])
            if not fn:
                self.avvisi.append(f"slide {n}: tipo sconosciuto {el['tipo']}")
                continue
            fn(sl, el, n, i)
        if s.get("note"):
            sl.notes_slide.notes_text_frame.text = s["note"]

    def genera(self):
        for s in self.spec["slides"]:
            self.slide(s)
        cp = self.prs.core_properties
        cp.identifier = self.spec["progetto"]["codice"]
        cp.title = self.spec["progetto"].get("titolo", "")
        cp.keywords = "sistema-presentazioni"
        out = percorso_relativo_o_assoluto(self.spec["output"])
        out.parent.mkdir(parents=True, exist_ok=True)
        self.prs.save(str(out))
        Presentation(str(out))  # verifica che il file si riapra
        return out


def main():
    if len(sys.argv) != 2:
        esci(__doc__)
    spec = leggi_json(sys.argv[1]) or esci("specifica non trovata")
    g = Generatore(spec)
    out = g.genera()
    print(f"OK {out}")
    for a in g.avvisi:
        print(f"AVVISO {a}")


if __name__ == "__main__":
    main()
