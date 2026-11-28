---
name: aggiorna-sistema
description: Installa una nuova versione della base del sistema presentazioni da GitHub o Google Drive, sostituendo solo i file di base e preservando tutto ciò che è stato appreso, con domande in caso di conflitto. Usala quando l'utente scrive /aggiorna-sistema o approva una proposta di aggiornamento.
---

1. Leggi `config.aggiornamenti` (tipo e sorgente) e `base/VERSION`.
2. Scarica la nuova versione in una cartella temporanea fuori dal sistema (GitHub: `git clone --depth 1` o download dell'archivio; Google Drive: connettore). Confronta i VERSION: se non è più recente, fermati.
3. Mostra all'utente le novità (changelog della nuova versione, se presente) e chiedi conferma.
4. Backup: `python base/script/storico.py backup "prima dell'aggiornamento a <versione>"`.
5. Sostituisci solo:
   - la cartella `base/`;
   - `CLAUDE.md`, `README.md`;
   - le skill e gli agenti elencati nel `base/MANIFEST.txt` della nuova versione.
   Non toccare mai `appreso/`, `future-implementazioni.md`, né skill e agenti non presenti nel manifest (sono stati creati dal sistema).
6. **Conflitti**: se una skill o un agente di base era stato modificato localmente (differisce dalla versione installata in origine), mostra le differenze e chiedi se tenere la versione locale, la nuova o unirle. Se la nuova versione cambia formati di file (es. `formato-layout.md`), verifica che i file in `appreso/` siano compatibili e proponi le conversioni necessarie.
7. Se cambiano dipendenze o script di pianificazione: rilancia `check_dipendenze.py` e gli installatori di pianificazione.
8. Aggiorna `config.versione_sistema`, annota nel changelog, riepiloga.
