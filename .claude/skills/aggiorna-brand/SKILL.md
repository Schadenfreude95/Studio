---
name: aggiorna-brand
description: Aggiunge nuovi asset grafici, una nuova variante o un nuovo brand al sistema, oppure aggiorna colori, font, esempi di layout o regole di un brand esistente. Usala quando l'utente scrive /aggiorna-brand o fornisce nuovo materiale grafico o di brand.
---

1. Chiedi cosa si aggiunge: asset a una variante esistente, nuova variante, nuovo brand, oppure modifica di design system, tono, scalette o regole per tipo di slide.
2. Prima di toccare file esistenti: `python base/script/storico.py backup "aggiorna-brand: <cosa>"`.
3. Esegui i passi 6-8 della skill `starter` limitati a ciò che serve:
   - nuovi asset → `catalogo-asset`;
   - colori, font, griglia, leggibilità → `design-system`;
   - esempi di layout, combinazioni, nuovi obiettivi → `archetipi`;
   - tono, contesto, regole per slide → aggiorna i file corrispondenti.
4. In modalità aziendale le modifiche al livello aziendale (brand, design system, archetipi) richiedono un amministratore: se l'utente non lo è, crea una proposta in "Proposte del sistema" invece di applicare.
5. Riepiloga cosa è cambiato e annotalo in `appreso/storico/changelog.md`.
