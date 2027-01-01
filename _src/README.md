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
- `_src/hall/`: sorgenti Blender. `build.py` e `big.py` costruiscono le stanze, `bake.py` e `bake2.py` calcolano la luce, `shots*.py` le immagini di prodotto, `pack2.py` prepara i file, `pack3.py` li comprime. `isle.py`, `dusklight.py` e `bake6.py` sono l’esterno (stanza 8: isola, palme, tramonto), calcolato due volte: luci accese e spente (file `-n`), `pack8.py` lo porta nel sito, `day.py` dà alle stanze la luce del giorno, `ar3.py` la sedia in realtà aumentata.
- `site/ar/`: la sedia Nora in USDZ (iPhone) e GLB (Android), una per ogni finitura.
- La bozza scritta dall'AI compare solo dove è collegato un modello: su mediabay.it resta nascosta finché non c'è un server che lo chiama.
- Hall e consulenti: `_src/hall/hallroom.py` e `bake4.py` (stanza 9). I consulenti sono figure in ceramica disegnate da noi: nascono in `site/people.js` senza file da scaricare (elenco `CAST`). `site/talk.js` contiene il dialogo: domande, risposte e passaggio a WhatsApp.
- Le risposte dei consulenti si cambiano in `site/talk.js`. L'AI risponde alle domande libere solo dove è collegata (nell'anteprima); su mediabay.it valgono le risposte preparate.
- Voce: ogni frase preparata è registrata in `site/voice/` (una voce per consulente, italiano e inglese), creata con `_src/voice/` e il modello Kokoro v1.0 (licenza Apache 2.0). `pack.py` le raccoglie in un file per consulente e lingua. Se cambi una frase dei consulenti va registrata di nuovo, altrimenti resta solo scritta.
- Il tasto Entra si accende quando la visita è caricata del tutto.
- Apertura: è un’immagine di architettura calcolata con Blender (`_src/home/`), con luci accese (`home-*-on`), spente (`-off`) e mappa di distanza e acqua (`-z`), in versione larga e per telefono. `site/hall.js` ci aggiunge movimento, onde e accensione delle luci mentre la pagina carica. Rocce, piante, arredi, materiali e cielo vengono da Poly Haven (licenza CC0). `mk.py` e `pst.py` portano i risultati nel sito.
