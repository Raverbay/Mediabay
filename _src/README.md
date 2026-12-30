# Il sito MediaBay

Una pagina: la baia, una frase, due campi. Quello che si scrive diventa un messaggio WhatsApp o un'email.

- `_src/build.py` contiene i testi (IT/EN) e la struttura. Dopo ogni modifica: `python3 _src/build.py`
- In cima al file: `OWNER` (ragione sociale) e `VAT` (partita IVA). Compilati, compaiono nel piè di pagina e nella privacy.
- `site/bay.js` disegna la baia in tempo reale, senza librerie. `site/app.js` gestisce lingua e messaggio. `site/style.css` lo stile.
- `site/bay.jpg` e `site/bay-tall.jpg` sono le immagini fisse per chi non può vedere la baia animata.
- I vecchi indirizzi rimandano alla pagina iniziale.
- Le cartelle `clients/`, `d/`, `lacle/`, `nicole/` sono indipendenti e non vengono toccate.

## Come è fatto il sito
Un'unica ripresa dentro un edificio sulla baia: ristorante, bar, negozio, bottega, studio di design, laboratorio, casa, terrazza. Testi e sezioni sono in `_src/build.py`.
- `site/hall.js`: telecamera (elenco `K`), ritmo dello scorrimento (`pace`), cielo, acqua, riflessi e schermi delle stanze, in tempo reale con three.js.
- `site/hall/`: geometrie (`.bin`) e luce calcolata (`.webp`, `-s` per i telefoni).
- `_src/hall/`: sorgenti Blender. `build.py` e `big.py` costruiscono le stanze, `bake.py` e `bake2.py` calcolano la luce, `shots*.py` le immagini di prodotto, `pack2.py` prepara i file, `pack3.py` li comprime. `ext.py` e `bake3.py` sono l’esterno (stanza 8), `pack8.py` lo porta nel sito, `ar3.py` la sedia in realtà aumentata.
- `site/ar/`: la sedia Nora in USDZ (iPhone) e GLB (Android), una per ogni finitura.
- La bozza scritta dall'AI compare solo dove è collegato un modello: su mediabay.it resta nascosta finché non c'è un server che lo chiama.
- Hall e consulenti: `_src/hall/hallroom.py` e `bake4.py` (stanza 9). Le persone vengono da Microsoft Rocketbox (licenza MIT, `site/hall/people/LICENSE.txt`), convertite con `_src/people/`. `site/people.js` le anima, `site/talk.js` contiene il dialogo: domande, risposte e passaggio a WhatsApp.
- Le risposte dei consulenti si cambiano in `site/talk.js`. L'AI risponde alle domande libere solo dove è collegata (nell'anteprima); su mediabay.it valgono le risposte preparate.
