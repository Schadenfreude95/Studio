---
name: genera
description: Genera il .pptx di un progetto dalla bozza approvata - composizione con l'art director, generazione via script, controllo qualità visivo e dei testi, correzioni e consegna diretta con codice nascosto e fotografia di riferimento per il monitoraggio. Usala quando l'utente scrive /genera o chiede di creare la presentazione.
---

# Generazione e consegna

## 1. Preparazione
Rileggi la pagina Notion (se è cambiata rispetto a `bozza.md`, esegui prima i passi della skill `rileggi`). Determina il numero di versione (`versioni/vN.pptx`).

## 2. Composizione
Affida all'agente `art-director` la specifica del deck in `lavoro/specifica-vN.json`, passando: bozza, design system, catalogo, archetipi, combinazioni, indicazioni ricevute. Percorso di uscita: `versioni/vN.pptx`. Codice progetto: quello di `progetto.json`. Le note del relatore della bozza vanno nel campo `note`.

Asset mancanti segnalati: registra in `appreso/monitoraggio/asset-mancanti.json` (asset cercato, progetto, slide, sostituto usato) e avvisa l'utente nel riepilogo finale. Dubbi di leggibilità: chiedi all'utente prima di generare.

## 3. Generazione
`python base/script/genera_pptx.py appreso/progetti/<cartella>/lavoro/specifica-vN.json`
Correggi la specifica per ogni AVVISO rilevante (asset mancante, testo sotto il minimo di leggibilità) e rigenera.

## 4. Controllo qualità
1. `python base/script/anteprime.py <pptx> appreso/progetti/<cartella>/lavoro/anteprime-vN`
2. In parallelo: `controllore-visivo` sulle anteprime; `anti-ripetizioni` sui testi del deck.
3. Problemi grafici: rimanda all'art director solo le slide coinvolte. Problemi di testo: copywriter e poi revisore. Rigenera.
4. Al massimo 2 cicli; ciò che resta si segnala all'utente.
Se LibreOffice non è disponibile, salta le anteprime e dichiaralo.

## 5. Consegna (diretta, senza anteprima intermedia)
1. Copia il file nella destinazione (`config.percorsi.destinazione_pptx`) con il nome `<Cliente> - <Titolo>.pptx` (se esiste già, aggiungi la versione). Il codice di progetto è già nelle proprietà nascoste del file.
2. Se è la **prima consegna del .pptx**:
   - `python base/script/istantanea.py <file consegnato> appreso/progetti/<cartella>/consegna/istantanea.json`
   - copia la specifica in `consegna/specifica.json`
   - aggiorna il registro: `stato: consegnato`, `prima_consegna_pptx`, `file_consegnato`, `monitorato: true`, `ultima_modifica_rilevata` = adesso.
   Da qui parte il monitoraggio giornaliero. Progetti con stato `prova` non vanno monitorati.
3. Se è una consegna successiva, aggiorna solo `file_consegnato` e la data.
4. Se la pagina Notion ha una proprietà esistente adatta allo stato o al file, aggiornala; altrimenti non toccare le proprietà.

Riepilogo all'utente: percorso del file, slide prodotte, asset mancanti e sostituti usati, eventuali problemi residui, parti prodotte con modello di riserva. Ricorda che il PDF lo genera l'utente da PowerPoint.
