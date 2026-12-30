# Il sito MediaBay

Una pagina: la baia, una frase, due campi. Quello che si scrive diventa un messaggio WhatsApp o un'email.

- `_src/build.py` contiene i testi (IT/EN) e la struttura. Dopo ogni modifica: `python3 _src/build.py`
- In cima al file: `OWNER` (ragione sociale) e `VAT` (partita IVA). Compilati, compaiono nel piè di pagina e nella privacy.
- `site/bay.js` disegna la baia in tempo reale, senza librerie. `site/app.js` gestisce lingua e messaggio. `site/style.css` lo stile.
- `site/bay.jpg` e `site/bay-tall.jpg` sono le immagini fisse per chi non può vedere la baia animata.
- I vecchi indirizzi rimandano alla pagina iniziale.
- Le cartelle `clients/`, `d/`, `lacle/`, `nicole/` sono indipendenti e non vengono toccate.

## Come è fatto il sito
Un'unica ripresa dentro un padiglione sulla baia: ristorante, negozio, laboratorio, casa, terrazza. Testi e sezioni sono in `_src/build.py`.
- `site/hall.js`: telecamera (elenco `K`), cielo, acqua, riflessi e schermi delle stanze, in tempo reale con three.js.
- `site/hall/`: geometrie (`.bin`) e luce calcolata (`.webp`, `-s` per i telefoni).
- `_src/hall/`: sorgenti Blender. `build.py` costruisce le stanze, `bake.py` calcola la luce, `shots.py` le immagini di prodotto, `pack.py` prepara i file per il sito, `ar3.py` la sedia in realtà aumentata.
- `site/ar/`: la sedia Nora in USDZ (iPhone) e GLB (Android), una per ogni finitura.
- La bozza scritta dall'AI compare solo dove è collegato un modello: su mediabay.it resta nascosta finché non c'è un server che lo chiama.
