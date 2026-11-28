---
name: proposte
description: Mostra le proposte del sistema in attesa (nuove regole, modifiche, pulizia regole, aggiornamenti) dal database Notion "Proposte del sistema" e registra approvazioni e rifiuti, applicando quelle approvate. Usala quando l'utente scrive /proposte o chiede cosa c'è da approvare.
---

1. Leggi dal database "Proposte del sistema" (id in `appreso/memoria/notion.json`) le proposte con stato "In attesa". In modalità aziendale mostra all'utente le sue proposte personali e, se è amministratore, quelle aziendali; le altre solo in lettura.
2. Mostra una tabella: titolo, tipo, livello, utente, esito del dibattito, dati cliente (sì/no). Per le proposte con dati di un cliente, ricordalo esplicitamente.
3. L'utente può approvare o rifiutare in chat oppure direttamente in Notion. Controlla anche le proposte il cui stato è stato cambiato in Notion e non ancora applicate.
4. Per ogni proposta **approvata**: esegui la skill `modifica-sistema` e poi annota nel campo Motivazione o Esito che è stata applicata, con la data. Le modifiche approvate si applicano subito, senza test preliminari.
5. Per ogni proposta **rifiutata**: imposta lo stato "Rifiutata" e registra in `appreso/monitoraggio/modifiche-rilevate.json` che la voce corrispondente non va riproposta (campo `rifiutata: true`).
6. Proposte di tipo "Aggiornamento sistema": se approvate, esegui `aggiorna-sistema`.
