---
name: ottimizza
description: Ottimizzazione giornaliera del sistema - confronta i progetti consegnati con il loro stato attuale (.pptx e Notion), registra le modifiche dell'utente, individua quelle ricorrenti e le propone come regole, gestisce le chiusure per inattività e controlla nuove versioni del sistema. Usala quando parte l'attività programmata giornaliera o quando l'utente scrive /ottimizza.
---

# Ottimizzazione

In **modalità programmata** nessuno è presente: non fare domande, scrivi tutto nei file previsti e nel database Notion "Proposte del sistema". Se un agente non è disponibile per limiti di utilizzo, interrompi senza usare modelli di riserva: l'esecuzione verrà rimandata. Registra l'avanzamento in `appreso/storico/log/ottimizzazione-<data>.md`.

## 1. Progetti da analizzare
Da `appreso/memoria/registro-progetti.json` prendi i progetti con `monitorato: true` e stato diverso da `chiuso` e `prova`.

## 2. Per ogni progetto
1. `python base/script/trova_pptx.py <codice>` → copia più recente. Se non viene trovata nessuna copia, annotalo nel log e passa oltre.
2. `python base/script/istantanea.py <file> appreso/progetti/<cartella>/lavoro/istantanea-<data>.json`
3. Se l'hash del file è uguale all'ultima istantanea analizzata e la pagina Notion non è cambiata, non c'è nulla di nuovo: vai al punto 5.
4. Affida all'agente `osservatore`: istantanea di consegna (`consegna/istantanea.json`), ultima istantanea analizzata, istantanea attuale, `consegna/bozza-consegnata.md` e testo attuale della pagina Notion, `indicazioni-ricevute.md`. L'osservatore aggiorna `appreso/monitoraggio/modifiche-rilevate.json`. Aggiorna `ultima_modifica_rilevata` nel registro se ci sono modifiche nuove, e salva il riferimento all'ultima istantanea analizzata in `progetto.json`.
5. **Chiusura**: se da `ultima_modifica_rilevata` sono passati almeno `config.monitoraggio.giorni_inattivita_per_chiusura` giorni (default 2) e il progetto non è già in `appreso/memoria/da-chiedere.json`, aggiungilo con `{"codice", "da_quando"}`. La domanda all'utente la pone la prossima sessione interattiva (vedi CLAUDE.md). Se l'utente risponde sì: stato `chiuso`, `monitorato: false`. Se risponde no: rimuovi la voce e aggiorna `ultima_modifica_rilevata` ad adesso, così la domanda torna dopo altri due giorni di inattività.

## 3. Proposte di regole
Per ogni voce che l'osservatore ha segnato come matura e non rifiutata in passato: crea una pagina nel database "Proposte del sistema" con tipo "Regola", livello (aziendale se tocca brand o design system, o se emerge su più utenti; altrimenti personale), utente, testo della regola proposta, motivazione con progetti e ricorrenze, esito "Da ottimizzazione giornaliera", Dati cliente se contiene nomi o numeri di un cliente, stato "In attesa". Segna la voce come proposta in `modifiche-rilevate.json`. Le proposte vengono approvate dall'utente: non applicarle.

## 4. Asset mancanti ricorrenti
Se in `appreso/monitoraggio/asset-mancanti.json` lo stesso tipo di asset manca in più progetti, crea una proposta (tipo "Altro") per aggiungerlo al design system.

## 5. Nuova versione del sistema
Confronta `base/VERSION` con la versione disponibile alla sorgente in `config.aggiornamenti` (GitHub: file VERSION del repository; Google Drive: file VERSION nella cartella). Se è più recente e non è già stata proposta, crea una proposta di tipo "Aggiornamento sistema" con le novità se disponibili.

## 6. Esecuzione manuale (/ottimizza)
Se c'è l'utente, alla fine riepiloga: progetti analizzati, modifiche rilevate, proposte create, progetti in attesa di conferma di chiusura (e chiedi subito per questi).
