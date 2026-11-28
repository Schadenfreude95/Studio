---
name: modifica-sistema
description: Applica al sistema le modifiche approvate o richieste direttamente dall'utente (regole, archetipi, design system, skill, agenti, configurazione, modelli, limiti), con backup preventivo e registrazione nello storico. Usala quando una proposta viene approvata, quando l'utente scrive /modifica-sistema o chiede di cambiare una regola o il funzionamento del sistema.
---

1. Identifica cosa cambia e a quale livello: personale (`appreso/regole/personali/`), aziendale (`appreso/regole/aziendali/`, `appreso/brand/`), scrittura (`appreso/regole/scrittura/`), configurazione (`appreso/memoria/`), skill o agenti (`.claude/`).
2. In modalità aziendale, le modifiche di livello aziendale richiedono che l'utente sia un amministratore (`config.amministratori`). Se non lo è, crea una proposta invece di applicare.
3. Backup: `python base/script/storico.py backup "<descrizione della modifica>"`.
4. Applica la modifica:
   - **regole**: un file per argomento (es. `titoli.md`, `slide-impatto.md`), una regola per punto, in forma generale e applicabile alla lettera; indica sotto ogni regola la data e l'origine (proposta approvata, richiesta dell'utente). Una regola personale non può contraddire una aziendale su brand e design system;
   - **archetipi o design system**: modifica i JSON della variante rispettando `base/regole/formato-layout.md`; se cambiano colori o font, rigenera il template con `crea_template.py`;
   - **nuove skill o agenti**: crea la cartella o il file in `.claude/` con frontmatter `name` e `description` chiari; non aggiungerli a `base/MANIFEST.txt`;
   - **modelli o limiti**: `appreso/memoria/modelli.json` o `appreso/memoria/config.json`.
5. Non modificare mai i principi prioritari né i file in `base/` (quelli cambiano solo con `/aggiorna-sistema`): se una modifica approvata li riguarda, crea una regola in `appreso/` che li affina e segnala all'utente che la base resta invariata.
6. Annota in `appreso/storico/changelog.md`: data, cosa è cambiato, perché, id del backup.
7. Riepiloga all'utente in due righe.
