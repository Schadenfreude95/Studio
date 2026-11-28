---
name: comandi
description: Mostra la legenda di tutti i comandi del sistema presentazioni con una riga di spiegazione ciascuno. Usala quando l'utente scrive /comandi, chiede cosa può fare il sistema, quali comandi esistono o come si usa.
---

Mostra questa legenda così com'è, poi aggiungi una riga sui comandi creati dal sistema: elenca le cartelle in `.claude/skills/` che non compaiono in `base/MANIFEST.txt`, con la loro descrizione.

| Comando | Cosa fa |
|---|---|
| `/comandi` | Questa legenda |
| `/starter` | Installazione guidata del sistema (si riprende dal punto in cui ci si è fermati) |
| `/nuovo-progetto` | Avvia un progetto: cartella, pagina Notion, fonti, domande sulle informazioni mancanti |
| `/bozza` | Scrive in Notion filo narrativo, testi e note del relatore |
| `/rileggi` | Rilegge le correzioni fatte in Notion e aggiorna la bozza |
| `/genera` | Genera il .pptx, lo controlla e lo consegna |
| `/modifica` | Modifica il .pptx consegnato secondo le richieste in chat |
| `/progetti` | Stato dei progetti |
| `/aggiorna-brand` | Aggiunge asset, una variante o un nuovo brand |
| `/proposte` | Proposte di regole in attesa: approva o rifiuta |
| `/ottimizza` | Avvia subito l'ottimizzazione (di norma ogni giorno in automatico) |
| `/migliora` | Avvia subito l'auto-miglioramento (di norma lunedì e mercoledì) |
| `/modifica-sistema` | Modifica direttamente regole, archetipi o configurazione |
| `/storico` | Modifiche al sistema e ripristino di una versione precedente |
| `/aggiorna-sistema` | Installa una nuova versione del sistema senza perdere ciò che è stato appreso |

Flusso tipico di un progetto: `/nuovo-progetto` → `/bozza` → correzioni in Notion → `/rileggi` → `/genera` → eventuali `/modifica`.
