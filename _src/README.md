# Il sito MediaBay

- `_src/build.py` contiene tutti i testi (IT/EN), i prezzi e la struttura. Dopo ogni modifica: `python3 _src/build.py`
- In cima al file: `OWNER` (ragione sociale) e `VAT` (partita IVA). Compilati, compaiono nel piè di pagina e nella privacy.
- `site/world.js` è la città 3D con il gioco, `site/app.js` lingua, menu, punteggio, codici QR e richieste, `site/style.css` lo stile.
- `crea.html` genera il link del gioco. Nome, mestiere e sconto stanno nel link: `gioca.html#n=Nome&k=bar&p=Sconto`. Con `&v=1` diventa la versione per lo schermo in vetrina. `cartello.html` è il foglio A4.
- Mestieri (`k`): negozio, bar, ristorante, bellezza, palestra, casa, artigiano, studio.
- Il sito non ha un server: non conta le partite e non incassa pagamenti.
- Le cartelle `clients/`, `d/`, `lacle/`, `nicole/` sono indipendenti e non vengono toccate.
