---
name: storico
description: Mostra lo storico delle modifiche al sistema e permette di tornare a una versione precedente di regole, brand, memoria, skill e agenti. Usala quando l'utente scrive /storico, chiede cosa è cambiato o vuole annullare una modifica al sistema.
---

1. Mostra le ultime voci di `appreso/storico/changelog.md` e l'elenco dei backup (`python base/script/storico.py elenco`).
2. Se l'utente vuole tornare indietro: mostra cosa è cambiato dopo il backup scelto (confronta i file del backup con quelli attuali e riassumi le differenze), chiedi conferma, poi `python base/script/storico.py ripristina <id>`. Il ripristino crea prima un backup dello stato attuale, quindi è a sua volta annullabile.
3. Segnala che il ripristino non cancella i file creati dopo il backup (ad esempio nuove regole o skill): elencali e chiedi se rimuoverli.
