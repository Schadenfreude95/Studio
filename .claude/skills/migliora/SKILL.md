---
name: migliora
description: Auto-miglioramento periodico del sistema - pulizia delle regole, consolidamento di quanto emerso dall'ottimizzazione e dibattito tra agenti avversari fino al voto unanime, con proposte pubblicate in Notion per l'approvazione umana. Usala quando parte l'attività programmata del lunedì e del mercoledì o quando l'utente scrive /migliora.
---

# Auto-miglioramento

In **modalità programmata** nessuno è presente: non fare domande e non applicare nulla. Tutte le proposte passano dall'approvazione umana. Se un agente non è disponibile per limiti di utilizzo, interrompi senza modelli di riserva. Registra tutto in `appreso/storico/log/miglioramento-<data>.md`. Limiti da `config.dibattito`: `giri_massimi` (default 2) e `proposte_per_sessione` (default 5).

## 1. Pulizia delle regole
Affida all'agente `manutentore-regole` l'esame di tutte le regole. Le sue proposte (unione, correzione, rimozione) entrano nel dibattito come le altre, con tipo "Pulizia regole".

## 2. Raccolta dei candidati
Raccogli: proposte del manutentore; voci di `appreso/monitoraggio/modifiche-rilevate.json` non ancora mature ma con segnali ripetuti; indicazioni ricorrenti in `indicazioni-ricevute.md` dei progetti recenti; asset mancanti ricorrenti; problemi ricorrenti nei log di qualità; idee di miglioramento su sistema, gestione di file e dati, memoria, nuove skill. Escludi ciò che è già in attesa in Notion o è stato rifiutato.
Ordina per frequenza e impatto e tieni le prime `proposte_per_sessione`. Le altre slittano alla prossima sessione (annotale nel log).

## 3. Dibattito (per ogni candidato)
Gli agenti non possono richiamarsi tra loro: li coordini tu dalla sessione principale.
1. **Giro 1**: `proponente` costruisce la proposta. Poi, in parallelo, `scettico`, `custode-coerenza`, `valutatore-commerciale`, `anti-ripetizioni` la valutano e votano. Infine `moderatore` sintetizza e verifica l'unanimità.
2. Se non c'è unanimità e i giri non sono finiti: **giro 2** con il proponente che risponde alle obiezioni indicate dal moderatore, nuovi voti, nuova sintesi.
3. Esito:
   - **unanime**: crea la pagina in "Proposte del sistema" con la scheda del moderatore, stato "In attesa";
   - **senza unanimità al limite dei giri**: crea comunque la pagina con esito "Senza unanimità: serve decisione umana" e le posizioni in disaccordo, stato "In attesa".

## 4. Nuove skill proposte
Se la proposta è una nuova skill, includi nella pagina nome, descrizione, quando si attiva e contenuto previsto. Verrà creata da `modifica-sistema` dopo l'approvazione, come skill non di base (fuori da `base/MANIFEST.txt`).

## 5. Esecuzione manuale (/migliora)
Se c'è l'utente, alla fine riepiloga le proposte create e invita a usare `/proposte`.
