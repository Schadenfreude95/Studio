---
name: bozza
description: Scrive in Notion la bozza di una presentazione - filo narrativo in testa, poi per ogni slide obiettivo, testo, note del relatore e fonti - con revisione dei testi da parte di agenti diversi da chi li ha scritti. Usala quando l'utente scrive /bozza o chiede di scrivere i testi di un progetto.
---

# Bozza

Individua il progetto (chiedi se ce n'è più di uno attivo). Leggi `progetto.json`, scheda dei fatti, `indicazioni-ricevute.md`, scaletta.

1. **Filo narrativo**: affida all'agente `stratega-narrativo` filo narrativo e mappa delle slide.
2. **Testi**: affida all'agente `copywriter` testi e note del relatore di tutte le slide, passando mappa, scheda dei fatti, archetipi della variante e regole di scrittura. Se il copywriter segnala informazioni mancanti, chiedile all'utente prima di proseguire.
3. **Revisione**: in parallelo affida i testi a `revisore-copy` e `anti-ripetizioni`. Se ci sono problemi bloccanti, rimanda al copywriter solo le slide coinvolte con le correzioni. Al massimo 2 cicli (`config.qualita.cicli_correzione_massimi`); problemi residui si segnalano all'utente.
4. **Notion**: scrivi nella pagina del progetto (solo quella, creata dal sistema):
   - in testa il **filo narrativo**;
   - eventuale nota dello stratega sull'ordine alternativo suggerito dal core-commerciale;
   - per ogni slide: titolo della sezione con numero e archetipo, obiettivo, testo, note del relatore (traccia del discorso e dati complessi), fonti (riferimenti ai fatti e agli allegati).
5. **Copia locale**: salva lo stesso contenuto in `bozza.md` nella cartella del progetto, con data e numero di versione. È il riferimento per capire cosa l'utente cambierà in Notion.
6. Se è la prima bozza consegnata: salva una copia in `consegna/bozza-consegnata.md`, aggiorna il registro (`stato: revisione`, `prima_consegna_testi`).
7. Se qualche parte è stata prodotta con un modello di riserva, dichiaralo e registralo in `parti_in_riserva`.

Chiudi con il link alla pagina e l'invito a correggere direttamente in Notion e poi usare `/rileggi`, oppure `/genera` se la bozza va già bene.
