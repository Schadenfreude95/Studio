# Convenzione dei nomi degli asset

Formato: `categoria_soggetto_stile_colore_NN.estensione`, tutto minuscolo, parole separate da trattino.

| Parte | Valori | Esempio |
|---|---|---|
| categoria | logo, ico (icona), sfo (sfondo), dec (decorativo), pat (pattern), ill (illustrazione), fot (foto), cmb (combinazione già composta) | ico |
| soggetto | cosa rappresenta, 1-3 parole | grafico-barre |
| stile | outline, pieno, duotono, piatto, 3d, foto, linea… | outline |
| colore | nome del token di colore del design system più vicino, oppure multi, chiaro, scuro | primario |
| NN | numero progressivo a due cifre per nomi altrimenti uguali | 01 |

Esempi: `ico_grafico-barre_outline_primario_01.png`, `sfo_copertina_pieno_scuro_02.png`, `logo_principale_pieno_multi_01.png`.

Il catalogo (`catalogo.json` nella cartella della variante) aggiunge per ogni file: nome originale, descrizione, dimensioni in pixel, trasparenza, colori dominanti, uso consigliato, tag di ricerca, archetipi in cui è adatto.
