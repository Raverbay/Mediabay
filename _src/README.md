# Il sito MediaBay

- `_src/build.py` contiene testi (IT/EN), prezzi e struttura; `_src/ideas.py` le idee della "macchina delle idee". Dopo ogni modifica: `python3 _src/build.py`
- In cima a `build.py`: `OWNER` (ragione sociale) e `VAT` (partita IVA). Compilati, compaiono nel piè di pagina e nella privacy.
- `site/world.js` è la città 3D con gioco ed effetti, `site/app.js` lingua, idee, realtà aumentata, codici QR e richieste, `site/style.css` lo stile.
- `site/ar/` contiene gli oggetti per la realtà aumentata: `usdz` per iPhone, `glb` per Android, `png` per le anteprime.
- Le idee sono scritte a mano e scelte dal browser: non c'è un'AI collegata. La voce di prova è quella del dispositivo.
- `crea.html` genera il link del gioco: `gioca.html#n=Nome&k=bar&p=Sconto`, con `&v=1` per uno schermo. `cartello.html` è il foglio A4.
- Il sito non ha un server: non conta le partite e non incassa pagamenti.
- Le cartelle `clients/`, `d/`, `lacle/`, `nicole/` sono indipendenti e non vengono toccate.
