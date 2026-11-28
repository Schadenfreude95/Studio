---
name: archetipi
description: Costruisce la libreria degli archetipi di slide per una variante di brand, partendo dalla libreria di base e adattandola a esempi di layout, combinazioni e obiettivi comunicativi forniti. Usala dallo Starter, da /aggiorna-brand e quando servono nuovi tipi di slide o nuove varianti.
---

# Archetipi

Ogni slide nasce da un obiettivo comunicativo con una struttura ricorrente. Gli archetipi fissano quella struttura e le varianti per quantità di contenuto; la libertà compositiva resta all'art director, dentro questi binari.

1. Leggi `base/regole/formato-layout.md` (sezioni 2 e 3), `base/archetipi/archetipi-base.json`, il design system della variante, gli esempi in `esempi-layout/`, le combinazioni, le scalette.
2. Per ogni obiettivo comunicativo fornito dall'utente:
   - se corrisponde a un archetipo di base, adattalo agli esempi (posizioni, proporzioni, elementi ricorrenti, uso delle combinazioni);
   - se non corrisponde a nessuno, crea un archetipo nuovo con lo stesso formato.
3. Gli archetipi di base senza esempi restano disponibili così come sono, vestiti con il design system.
4. Per ogni archetipo definisci varianti per le quantità di contenuto previste e regole (massimi, minimi, cosa non fare).
5. Scrivi `archetipi/archetipi.json` nella cartella della variante.
6. Mostra all'utente, in una tabella sintetica, come hai interpretato ogni esempio (archetipo, varianti, elementi chiave) e chiedi conferma sulle interpretazioni dubbie. Il progetto di prova dello Starter servirà a verificarle sul campo.
