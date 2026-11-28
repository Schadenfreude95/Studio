---
name: design-system
description: Trasforma palette, font, margini, griglia, stili di testo e regole di leggibilità di una variante di brand nel file design-system.json e genera il template .pptx con colori e font del tema. Usala dallo Starter, da /aggiorna-brand e quando cambiano colori, font o regole grafiche.
---

# Design system

Il design system è la fonte unica dello stile: ogni slide generata lo legge, e il template fa sì che anche ciò che l'utente aggiunge a mano in PowerPoint resti coerente.

1. Leggi il formato in `base/regole/formato-layout.md`, sezione 1.
2. Raccogli dai materiali della variante: colori (hex), font di titoli e testo, formato della slide (default 16:9, 33,867 × 19,05 cm), margini, griglia, stili di testo, raggio degli angoli, elementi fissi (logo, piè di pagina), regole di leggibilità (`leggibilita.pt_minimo`, eventuali `stili_esclusi`). Se manca qualcosa, chiedilo; se l'utente non ha preferenze, proponi un valore e fallo confermare.
3. Ricava gli stili di testo dagli esempi di layout quando non sono dichiarati, e mostrali all'utente per conferma.
4. Scrivi `design-system.json` nella cartella della variante.
5. Esegui `python base/script/crea_template.py appreso/brand/<brand>/<variante>`.
6. Verifica i font con `python base/script/font.py verifica "<font titoli>" "<font testo>"`; se non risultano installati, segnalalo.
7. Controlla la leggibilità degli abbinamenti testo-sfondo previsti dalla palette. Se un abbinamento ti sembra a rischio in videochiamata (contrasto debole, testo piccolo), non decidere: chiedi un confronto all'utente e registra la decisione nel design system.
