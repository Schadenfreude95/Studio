---
name: modifica
description: Applica modifiche al .pptx di un progetto già consegnato secondo le richieste in chat, lavorando sul file più recente dell'utente e conservando le sue modifiche manuali, con allineamento dei testi in Notion. Usala quando l'utente scrive /modifica o chiede di cambiare una presentazione già generata.
---

# Modifiche dopo la consegna

1. **Trova il file**: `python base/script/trova_pptx.py <codice>`. Lavora sulla copia più recente (anche se rinominata o spostata). Se ci sono più copie recenti diverse, chiedi su quale lavorare.
2. **Registra l'indicazione**: aggiungi la richiesta, con data, a `indicazioni-ricevute.md` e alla sezione "Indicazioni ricevute" della pagina Notion.
3. **Leggi lo stato attuale**: `python base/script/istantanea.py <file>` e confronta con `consegna/istantanea.json` per sapere quali modifiche manuali ha fatto l'utente.
4. **Applica la richiesta sul file dell'utente**, con uno script python-pptx scritto per l'occasione in `lavoro/`, che tocca solo gli elementi necessari e lascia intatto tutto il resto. Per nuove slide o ricomposizioni usa l'art director e i formati di `base/regole/formato-layout.md`; per nuovi testi copywriter e revisore. Salva come nuova versione (`versioni/vN.pptx`) e nella destinazione, mantenendo il codice di progetto nelle proprietà.
5. **Modifiche manuali che violano il design system** (font o colori fuori palette, elementi fuori margine): segnalale e chiedi se correggerle. Non correggerle di tua iniziativa.
6. **Allineamento con Notion**: se l'utente ha riscritto testi nel .pptx, riportali nella pagina Notion e in `bozza.md`. Se lo stesso testo è stato cambiato in modo diverso nel .pptx e in Notion, chiedi quale tenere.
7. **Rigenerazione completa**: solo su richiesta esplicita o per modifiche strutturali (cambio di variante, riordino di gran parte del deck). Prima elenca le modifiche manuali che puoi riportare e quelle che andrebbero perse, e procedi solo dopo l'ok.
8. Controllo qualità sulle slide toccate (anteprime e `controllore-visivo`), poi riepilogo di cosa è cambiato. Aggiorna `ultima_modifica_rilevata` nel registro.
