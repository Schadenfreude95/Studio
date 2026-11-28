# Formati: design system, archetipi, specifica del deck

Lo script `base/script/genera_pptx.py` disegna le slide a partire da una specifica JSON scritta dall'art director. Questo file definisce i tre formati.

## 1. design-system.json (uno per variante di brand)

```json
{
  "nome": "Brand X – chiaro",
  "slide": {"larghezza_cm": 33.867, "altezza_cm": 19.05},
  "griglia": {
    "colonne": 12, "righe": 12, "gutter_cm": 0.4,
    "margini_cm": {"alto": 1.4, "basso": 1.2, "sinistro": 1.8, "destro": 1.8}
  },
  "colori": {
    "primario": "1F3A5F", "secondario": "F2A541", "accento": "3FA796",
    "testo_scuro": "1A1A1A", "testo_chiaro": "FFFFFF",
    "sfondo_chiaro": "FFFFFF", "sfondo_scuro": "0F1E33", "neutro": "E6E9EE"
  },
  "tema": {"dk1": "testo_scuro", "lt1": "sfondo_chiaro", "dk2": "primario", "lt2": "neutro",
           "accent1": "primario", "accent2": "secondario", "accent3": "accento",
           "accent4": "testo_scuro", "accent5": "neutro", "accent6": "sfondo_scuro"},
  "font": {"titoli": "Nome Font Titoli", "testo": "Nome Font Testo"},
  "stili_testo": {
    "titolo":      {"font": "titoli", "pt": 30, "colore": "testo_scuro", "grassetto": true},
    "sottotitolo": {"font": "testo",  "pt": 18, "colore": "primario"},
    "corpo":       {"font": "testo",  "pt": 16, "colore": "testo_scuro", "interlinea": 1.15},
    "etichetta":   {"font": "testo",  "pt": 12, "colore": "primario", "grassetto": true, "maiuscolo": true},
    "numero":      {"font": "titoli", "pt": 54, "colore": "primario", "grassetto": true},
    "nota":        {"font": "testo",  "pt": 11, "colore": "testo_scuro"}
  },
  "leggibilita": {"pt_minimo": 14, "note": "regole fornite con il design system"},
  "elementi_fissi": [
    {"tipo": "immagine", "asset": "logo_principale_pieno_multi_01.png", "box": [11, 12, 2, 1], "escludi_archetipi": ["copertina"]}
  ]
}
```

- I colori sono hex senza `#`, sempre a 6 cifre. Negli altri file si richiamano per nome (es. `"primario"`).
- `stili_testo` può avere altri stili; `allineamento` accetta `sx`, `centro`, `dx`, `giustificato`; `ancoraggio` accetta `alto`, `centro`, `basso`.
- `elementi_fissi` vengono aggiunti a ogni slide, salvo gli archetipi esclusi.

## 2. Griglia e box

Ogni elemento ha un `box` = `[colonna, riga, larghezza, altezza]` in unità di griglia, dentro i margini. Colonna e riga partono da 1. Sono ammessi decimali (es. 5 elementi in 12 colonne: larghezza 2.24 con spazi calcolati). In alternativa:
- `"box": "pieno"` = tutta la slide, margini esclusi solo se `"dentro_margini": true`;
- `"box_cm": [x, y, larghezza, altezza]` in centimetri dall'angolo in alto a sinistra della slide.

## 3. archetipi.json

```json
{
  "archetipi": [
    {
      "id": "obiettivi",
      "nome": "Obiettivi",
      "gruppo": "Proposta",
      "obiettivo_comunicativo": "Mostrare cosa il cliente otterrà, in modo misurabile",
      "contenuto": {"voci": "2-6", "per_voce": ["icona", "titolo breve", "descrizione max 20 parole"]},
      "varianti": [
        {"id": "colonne-3", "quando": "3 voci", "zone": [
          {"ruolo": "titolo", "tipo": "testo", "stile": "titolo", "box": [1, 1, 12, 2]},
          {"ruolo": "voce", "ripeti": 3, "box_primo": [1, 4, 4, 7], "passo_colonne": 4,
           "contenuto": [
             {"ruolo": "icona", "tipo": "immagine", "box_rel": [0, 0, 1.5, 1.5]},
             {"ruolo": "voce-titolo", "tipo": "testo", "stile": "sottotitolo", "box_rel": [0, 2, 3.6, 1]},
             {"ruolo": "voce-testo", "tipo": "testo", "stile": "corpo", "box_rel": [0, 3.2, 3.6, 3.5]}
           ]}
        ]}
      ],
      "regole": ["Massimo 6 voci; oltre, dividere in due slide", "Icone tutte dello stesso stile"]
    }
  ]
}
```

Le varianti sono indicazioni per l'art director, che le traduce in elementi con box assoluti nella specifica del deck. Per quantità non previste, l'art director distribuisce gli elementi sulla griglia con colonne decimali mantenendo margini, allineamenti e gerarchia della variante più vicina.

## 4. Specifica del deck (scritta dall'art director)

```json
{
  "progetto": {"codice": "PRJ-20261130-rossi", "titolo": "Proposta Rossi Srl"},
  "brand_dir": "appreso/brand/brand-x/chiaro",
  "template": "appreso/brand/brand-x/chiaro/template.pptx",
  "output": "appreso/progetti/20261130_rossi/versioni/v1.pptx",
  "slides": [
    {
      "n": 1, "archetipo": "obiettivi", "variante": "colonne-3",
      "sfondo": {"colore": "sfondo_chiaro"},
      "elementi": [
        {"ruolo": "titolo", "tipo": "testo", "stile": "titolo", "box": [1, 1, 12, 2],
         "testo": "Tre risultati entro sei mesi"},
        {"ruolo": "icona-1", "tipo": "immagine", "asset": "ico_grafico-barre_outline_primario_01.png", "box": [1, 4, 1.5, 1.5]},
        {"ruolo": "voce-1", "tipo": "testo", "stile": "corpo", "box": [1, 6, 3.6, 3],
         "paragrafi": [{"testo": "Costo per lead", "stile": "sottotitolo"}, {"testo": "Dal valore attuale a …"}]},
        {"ruolo": "fondo-card", "tipo": "forma", "forma": "rettangolo_arrotondato", "colore": "neutro", "box": [5, 4, 3.6, 7], "dietro": true}
      ],
      "note": "Traccia del discorso…\n\nDati: …"
    }
  ]
}
```

Tipi di elemento:
- `testo`: `testo` (stringa) oppure `paragrafi` (lista di `{testo, stile?, elenco?, livello?}`); `stile` dal design system; override possibili: `pt`, `colore`, `allineamento`, `ancoraggio`, `grassetto`.
- `immagine`: `asset` (nome file nel catalogo della variante); `adatta`: `contieni` (default, mantiene le proporzioni) o `riempi` (ritaglia).
- `forma`: `forma` tra `rettangolo`, `rettangolo_arrotondato`, `ellisse`, `linea`, `freccia`, `triangolo`; `colore`, `bordo` (`{"colore", "pt"}`), `trasparenza` (0-100).
- `dietro: true` porta l'elemento sotto gli altri.

`sfondo` accetta `{"colore": "nome"}` oppure `{"asset": "sfo_….png"}`. `note` diventa la nota del relatore.
