# sistema-presentazioni

Sistema di skill e agenti per Claude Code che genera presentazioni **.pptx modificabili** a partire da un design system, con bozze dei testi su **Notion** e **apprendimento** dalle correzioni dell'utente.

Build `0.1.0` · 19 skill · 15 agenti · 19 archetipi di slide

![Mappa del sistema](docs/mappa-sistema.png)

## Come funziona

**Core**: letto da ogni agente.

| Modulo | Contenuto |
|---|---|
| `design_system` | brand, asset, template |
| `archetipi` | 19 tipi di slide |
| `regole` | regole di base e regole apprese |

**Linea di produzione**

1. **Fonti**: brief, call, Slack
2. **Bozza Notion**: filo narrativo e testi slide per slide, corretti da te
3. **Composizione**: l'art director sceglie archetipi e layout
4. **Deck .pptx**: file modificabile, controllato su testi e resa visiva

**Linea di apprendimento**

1. **Modifiche**: confronto tra il deck consegnato e le tue modifiche al file e su Notion
2. **Ottimizzazione**: ogni giorno
3. **Dibattito**: 5 agenti, lunedì e mercoledì
4. **Proposte**: le approvi tu; quelle approvate tornano nel core

Ogni correzione approvata torna nel core, quindi ogni deck consegnato rende il sistema più preciso.

## Agenti

| Gruppo | Agente | Modello |
|---|---|---|
| Produzione | analista-fonti | sonnet |
| | stratega-narrativo | opus |
| | copywriter | opus |
| | revisore-copy | sonnet |
| | art-director | opus |
| | controllore-visivo | sonnet |
| Apprendimento | osservatore | sonnet |
| | manutentore-regole | sonnet |
| Dibattito | proponente | sonnet |
| | scettico | sonnet |
| | custode-coerenza | sonnet |
| | valutatore-commerciale | opus |
| | anti-ripetizioni | sonnet |
| | moderatore | sonnet |
| Routine | operatore-routine | haiku |

Ogni agente ha anche un modello di riserva, indicato in `base/config/modelli.json`.

## Installazione

1. Copia la cartella `sistema-presentazioni` nella posizione definitiva (sul PC o in una cartella condivisa).
2. Apri un terminale nella cartella e avvia Claude Code: `claude`
3. Scrivi `/starter` e segui l'installazione guidata.

Lo Starter verifica questi requisiti: Python 3.10+, Claude Code, LibreOffice (per le anteprime) e i connettori Notion, Slack e Google Drive in Claude Code.

Dopo l'installazione, `/comandi` mostra tutti i comandi disponibili.

## Comandi principali

| Comando | Cosa fa |
|---|---|
| `/starter` | installazione guidata: dipendenze, connettori, brand, design system |
| `/nuovo-progetto` | avvia un progetto e raccoglie le fonti |
| `/bozza` | scrive la bozza in Notion |
| `/rileggi` | recepisce le tue correzioni in Notion |
| `/genera` | produce il .pptx dalla bozza approvata |
| `/modifica` | modifica un deck già consegnato, conservando le tue modifiche |
| `/progetti` | stato dei progetti |
| `/proposte` | proposte del sistema da approvare |
| `/storico` | storico delle modifiche e ripristino di versioni precedenti |
| `/comandi` | elenco completo dei comandi |

## Struttura

```
.claude/skills/   skill del sistema
.claude/agents/   agenti
base/             parte aggiornabile: regole e archetipi di base, configurazione, script Python
appreso/          ciò che il sistema raccoglie e impara (escluso dal repository, tranne la struttura)
docs/             mappa del sistema e specifica (v0.2)
CLAUDE.md         vincoli letti a ogni sessione
```

`/aggiorna-sistema` può sostituire `base/`. Nessun aggiornamento tocca `appreso/`.

## Documentazione

- [Specifica v0.2 (PDF)](docs/specifica-v0.2.pdf)
- [Idee rimandate](future-implementazioni.md)
