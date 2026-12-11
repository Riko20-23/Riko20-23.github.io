# IvanMoi: il sito

Il sito è in due lingue: italiano alla radice, inglese sotto `/en/`.

## Pubblicarlo (una volta sola)
1. Su GitHub crea un repository **pubblico** chiamato `TUOUSERNAME.github.io`.
2. Carica il *contenuto* di questa cartella (non la cartella stessa).
3. Settings > Pages: "Deploy from a branch", branch `main`, cartella `/ (root)`.
4. Dopo qualche minuto il sito è su `https://TUOUSERNAME.github.io`.
Nome e link social si cambiano in `_config.yml`.

## Un racconto al mese
Per ogni racconto servono **due file** in `_posts/`, uno per lingua, chiamati `AAAA-MM-GG-titolo.md`.
Copia i due di esempio e cambia testi, `permalink` e `alternate` (il link alla traduzione).
Se un racconto esiste in una sola lingua, togli la riga `alternate`.

## Foto
`python strumenti/prepara_foto.py CARTELLA` ridimensiona le foto e toglie la posizione GPS.
Poi aggiungi una voce in `_data/foto.yml` (didascalia `it` e `en`).
Carica sempre le copie preparate, non gli originali.

## Video
Non si caricano qui: pubblica su YouTube o Instagram e nel racconto togli il `#` da `youtube:` o `instagram:`.

Il repository è pubblico: tutto quello che ci carichi, bozze comprese, è visibile a chiunque.
