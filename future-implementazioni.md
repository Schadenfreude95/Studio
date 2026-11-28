# Future implementazioni

Idee rimandate. Non implementarle senza una richiesta esplicita dell'utente.

## 1. Scheda cliente
Memoria locale per ogni cliente: settore, referenti, termini interni, cose da evitare, progetti già fatti con link a Notion e .pptx, numeri e impegni già presentati, preferenze emerse. `/nuovo-progetto` per un cliente già presente parte dalla scheda e chiede solo cosa è cambiato, segnalando eventuali contraddizioni con presentazioni precedenti.

## 2. Apprendimento dall'esito commerciale
Alla chiusura di un progetto chiedere se la trattativa è vinta, persa o aperta, con il motivo in una frase; se aperta, richiedere più avanti. Con abbastanza progetti, il valutatore commerciale confronta deck vinti e persi (ordine delle slide, archetipi, enfasi sui numeri) e propone regole basate sui risultati.

## 3. Script al posto dell'IA dove possibile
Principio: l'IA decide, gli script eseguono.
- Controlli geometrici di sovrapposizioni, margini, font e colori fuori dal design system.
- Limiti di caratteri per ogni area di testo degli archetipi, ricavati da prove reali e passati al copywriter prima della scrittura.
- Anteprime generate con PowerPoint (Windows e Mac) invece che con LibreOffice.
- Confronto tra versioni del .pptx basato su etichette nascoste per ogni elemento, con abbinamenti incerti marcati come tali e non contati come ricorrenze.
- Conteggio di frequenze e frasi ricorrenti per l'anti-ripetizioni.
- Catalogazione tecnica degli asset (dimensioni, colori dominanti, duplicati percettivi) interamente da script.
- Avvisi Slack inviati da script, funzionanti anche quando Claude non è disponibile.
- Test automatici di ogni script, eseguiti dallo Starter e da `/aggiorna-sistema`.
