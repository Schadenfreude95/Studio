---
name: catalogo-asset
description: Analizza i file grafici forniti (PNG, icone, loghi, sfondi), li rinomina con la convenzione del sistema e aggiorna il catalogo della variante di brand. Usala dallo Starter, da /aggiorna-brand e ogni volta che arrivano nuovi elementi grafici da etichettare.
---

# Catalogazione degli asset

Il catalogo permette alle altre skill di scegliere gli elementi giusti senza riaprire ogni immagine. Nomi chiari e descrizioni precise valgono più della velocità.

Input: cartella degli asset grezzi, cartella della variante (`appreso/brand/<brand>/<variante>/`).

1. Leggi `base/regole/convenzione-asset.md` e, se esiste, il `design-system.json` della variante (per i nomi dei token di colore).
2. Per ogni file immagine (png, jpg, svg, webp):
   - leggi dimensioni e trasparenza: `python -c "from PIL import Image; im=Image.open(r'<file>'); print(im.size, im.mode)"`;
   - guarda l'immagine e decidi categoria, soggetto, stile, colore. Per molti file affida la descrizione all'agente `operatore-routine` a gruppi di 10-20, poi controlla tu i nomi proposti;
   - scegli il nome secondo la convenzione, aggiungendo il progressivo se serve;
   - copia il file in `asset/` con il nuovo nome (l'originale resta dov'era).
3. Aggiorna `catalogo.json` (lista sotto la chiave `asset`) con, per ogni file: `file`, `originale`, `categoria`, `soggetto`, `stile`, `colore`, `dimensioni_px`, `trasparenza`, `colori_dominanti`, `descrizione`, `uso_consigliato`, `tag`, `archetipi_adatti`.
4. Segnala all'utente: file non riconosciuti, possibili duplicati, gruppi di icone con stili diversi tra loro, immagini troppo piccole per l'uso in slide (sotto 256 px per le icone, sotto 1600 px di lato per sfondi e foto).

Le combinazioni di elementi già composte vanno in categoria `cmb` e descritte anche in `combinazioni/descrizione.md`.
