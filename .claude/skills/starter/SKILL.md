---
name: starter
description: Installazione guidata del sistema presentazioni - verifica sistema e dipendenze, connettori, modalità personale o aziendale, raccolta di brand, design system, asset, archetipi, tono di voce, configurazione Notion, pianificazione e progetto di prova. Usala al primo avvio, quando l'utente scrive /starter, quando config.json manca o quando uno Starter interrotto va ripreso.
---

# Starter

Lo Starter è l'installazione guidata. Tutto ciò che raccoglie diventa regola prioritaria e file persistente: per questo ogni risposta e ogni materiale va salvato subito nel file indicato, non solo ricordato nella conversazione.

## Regole di conduzione

- **Progressi**: dopo ogni passo completato aggiorna `appreso/memoria/starter-progressi.json` (`{"passi_completati": [...], "in_corso": "...", "mancanti": [...], "aggiornato": "..."}`). All'avvio, se il file esiste, mostra cosa è fatto e cosa manca e riparti dal primo passo non completato.
- **Obiettivo una sessione**: all'inizio mostra la lista completa del materiale (sotto) e invita l'utente a prepararlo tutto prima di cominciare.
- Fai una domanda alla volta quando le risposte cambiano i passi successivi; raggruppa solo domande brevi e indipendenti.
- Chiedi i permessi prima di creare o modificare file fuori dalla cartella del sistema e prima di installare qualcosa.
- Per ogni materiale ricevuto, conferma in una riga dove l'hai salvato.

## Lista del materiale da preparare (mostrala all'inizio)

1. Per ogni brand e variante: elementi grafici (PNG, icone, loghi, sfondi), palette colori, font (file .ttf/.otf), eventuale template PowerPoint, esempi di layout (immagini o .pptx), combinazioni di elementi, regole di leggibilità.
2. Obiettivi comunicativi delle slide e ordine (scalette), con le regole di scrittura per tipo di slide.
3. Contesto aziendale, tono di voce, do e don't, linee guida.
4. Posizione del database Notion dei progetti e una posizione per il nuovo database "Proposte del sistema".
5. Cartella di destinazione dei .pptx e cartelle dove l'utente lavora sui file.
6. Origine degli aggiornamenti del sistema (repository GitHub o cartella Google Drive).
7. Nome e ID Slack di chi riceve gli avvisi (utente, ed eventuali amministratori).

## Passi

### 1. Modalità
Chiedi se l'uso è **personale** o **aziendale**. In modalità aziendale chiedi chi sono gli amministratori (nome e ID Slack): approvano le proposte di livello aziendale e ricevono gli avvisi. Spiega che ottimizzazione e auto-miglioramento girano su ogni PC e che le regole sono su due livelli (personale e aziendale). Crea `appreso/memoria/config.json` partendo da `base/config/config.esempio.json`.

### 2. Sistema e dipendenze
Esegui `python base/script/check_dipendenze.py`. Se mancano pacchetti Python, chiedi il permesso e lancia con `--installa`. Se manca LibreOffice, spiega che serve per le anteprime e indica come installarlo (Mac: libreoffice.org o `brew install --cask libreoffice`; Windows: libreoffice.org). Se manca Git e l'utente sceglierà GitHub per gli aggiornamenti, segnalalo. Salva sistema operativo e percorsi nel config.

### 3. Dove vivono i file
Chiedi dove resterà la cartella del sistema (PC, cartella condivisa sincronizzata, repository). In modalità aziendale il livello aziendale (`appreso/regole/aziendali/`, `appreso/brand/`) deve stare in una posizione condivisa: concorda come (cartella sincronizzata o repository) e annotalo nel config. Salva `percorsi.radice_sistema`.

### 4. Connettori
Verifica con l'utente (comando `/mcp` di Claude Code) che siano attivi Notion, Slack e Google Drive. Se mancano, proponi di aggiungerli e, con il suo permesso, esegui ad esempio:
- `claude mcp add --transport http notion https://mcp.notion.com/mcp`
- `claude mcp add --transport http slack https://mcp.slack.com/mcp`
- `claude mcp add --transport http google-drive https://drivemcp.googleapis.com/mcp/v1`
Poi chiedi all'utente di autenticarli da `/mcp`. Registra lo stato in `config.connettori`.

### 5. Aggiornamenti del sistema
Chiedi se le nuove versioni arriveranno da un repository GitHub o da una cartella Google Drive, e l'indirizzo. Salva in `config.aggiornamenti`.

### 6. Brand e varianti
Fai domande per capire la struttura: quanti brand, quante varianti per brand, in cosa differiscono (chiara/scura, per tipo di presentazione, per cliente), quale usare di default. Per ogni variante crea `appreso/brand/<brand>/<variante>/` con le sottocartelle `asset/`, `combinazioni/`, `esempi-layout/`, `archetipi/`, `scalette/`, `font/`.

### 7. Materiali di ogni variante
Per ogni variante raccogli e salva:
- font in `font/`, poi `python base/script/font.py installa appreso/brand/<brand>/<variante>/font`;
- eventuale template fornito come `template-fornito.pptx` (o `.potx`);
- esempi di layout in `esempi-layout/`, combinazioni in `combinazioni/` (immagini e una descrizione testuale in `combinazioni/descrizione.md`);
- obiettivi comunicativi e ordine delle slide in `scalette/` (un file per tipo di presentazione);
- regole di scrittura per tipo di slide in `appreso/regole/scrittura/per-slide/<archetipo>.md`.
Poi esegui in ordine le skill `catalogo-asset` (con la cartella degli asset grezzi), `design-system` e `archetipi` per quella variante.

### 8. Contesto e tono di voce
Raccogli contesto aziendale (chi è l'azienda, servizi, numeri pubblicabili, case study utilizzabili) in `appreso/brand/<brand>/contesto.md` e tono di voce in `appreso/brand/<brand>/tono-di-voce.md` (una sezione per variante se differiscono). Copia `base/regole/scrittura-generale-base.md` in `appreso/regole/scrittura/generale.md` e chiedi se ci sono do e don't da aggiungere o togliere.

### 9. Notion – database dei progetti
Chiedi: "In quale sezione di Notion dovrò creare i file di progetto?". Con il connettore Notion, in sola lettura: individua il database, leggi le proprietà e almeno 3-5 pagine esistenti. Ricava ordine e convenzioni (formato del titolo, proprietà compilate e come, struttura del corpo delle pagine, sezioni ricorrenti). Mostra all'utente cosa hai capito e la struttura che userai per le nuove pagine (filo narrativo, una sezione per slide con obiettivo, testo, note del relatore e fonti, sezione "Indicazioni ricevute", fonti allegate), adattata alle convenzioni trovate. Dopo la conferma salva tutto in `appreso/memoria/notion.json`:
```json
{"database_progetti": {"id": "", "url": "", "proprieta_usate": {"titolo": "", "altre": {}}, "convenzioni": {"titolo": "", "ordinamento": "", "struttura_pagina": []}},
 "database_proposte": {"id": "", "url": ""}, "pagine_create": []}
```
Non modificare nulla di ciò che esiste: niente nuove proprietà, niente modifiche a pagine o viste.

### 10. Notion – database "Proposte del sistema"
Chiedi la posizione e crea il database con le proprietà: Titolo, Tipo (Regola, Modifica regola, Archetipo, Skill, Pulizia regole, Aggiornamento sistema, Altro), Livello (Personale, Aziendale), Utente, Motivazione, Esito dibattito, Dati cliente (casella), Stato (In attesa, Approvata, Rifiutata), Data. Salva id e url in `notion.json`.

### 11. File .pptx
Chiedi la cartella di destinazione dei .pptx e le cartelle dove l'utente lavora sui file (per ritrovarli anche se copiati o spostati). Salva in `config.percorsi`.

### 12. Pianificazione
Spiega che ottimizzazione (ogni giorno) e auto-miglioramento (lunedì e mercoledì) girano in automatico sul PC, con recupero alla prima accensione utile se il PC era spento. Conferma o cambia gli orari (`config.pianificazione`) e salva in `config.pianificazione.claude_path` il percorso del comando `claude`. Con il permesso dell'utente installa:
- Mac: `bash base/script/pianificazione/installa_mac.sh`
- Windows: `powershell -ExecutionPolicy Bypass -File base\script\pianificazione\installa_windows.ps1`
Informa che le attività programmate girano con autorizzazione totale e che ogni loro azione viene registrata in `appreso/storico/log/`. Raccogli gli ID Slack per gli avvisi (`config.utente.slack_id`, amministratori).

### 13. Modelli e limiti
Copia `base/config/modelli.json` in `appreso/memoria/modelli.json`. Mostra l'assegnazione modello per ruolo e i limiti del dibattito (2 giri, 5 proposte per sessione) e chiedi se cambiarli.

### 14. Progetto di prova
Esegui un progetto completo su un caso fittizio (o su un progetto passato, se l'utente lo fornisce) usando `nuovo-progetto`, `bozza` e `genera`, con una slide per ogni archetipo disponibile nella variante predefinita. Segna il progetto con stato `prova` nel registro (escluso dal monitoraggio) e la pagina Notion con "[TEST]" nel titolo. Chiedi all'utente di correggere testi e grafica: ogni correzione diventa una regola (salvala con `modifica-sistema`, già approvata). Alla fine chiedi se eliminare la pagina di prova.

### 15. Chiusura
Imposta `config.versione_sistema` dal file `base/VERSION`, esegui `python base/script/storico.py backup "fine Starter"`, segna lo Starter come completato e mostra `/comandi`.
