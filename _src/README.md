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
- `site/hall.js`: la visita. Ogni passo è un’immagine di architettura con la sua mappa di distanza (`site/walk/`): il browser le mette nello spazio, passa da una all’altra mentre si scorre e disegna gli schermi sopra.
- `site/hall/`: copertina (`home-*`), immagini degli schermi, sedia del configuratore (`5-chair*`). `site/walk/walk.json`: percorso (`K`), immagini (`F`), schermi e consulenti.
- `_src/home/`: sorgenti Blender della casa. `scene2.py` esterno e hall, `rooms.py` le sette stanze, `person.py` i consulenti, `track.py` il percorso, `decor.py` e `art.py` piante, tappeti, stampe e lampade, `slim.py` alleggerisce gli alberi, `walk3.py` e `run3.py` calcolano le due serie di immagini (verticale per telefono, larga per computer), `faces.py` bocca e occhi, `kitchen.py` le quattro cucine, `pack.py` e `mkfaces.py` preparano i file. `_src/hall/` contiene la versione precedente, non più usata salvo la sedia.
- `site/ar/`: la sedia Nora in USDZ (iPhone) e GLB (Android), una per ogni finitura.
- La bozza scritta dall'AI compare solo dove è collegato un modello: su mediabay.it resta nascosta finché non c'è un server che lo chiama.
- Consulenti: persone della libreria Microsoft Rocketbox (licenza MIT), fotografate nelle stanze. Le labbra seguono il testo con quattro forme e un battito di ciglia, ritagliati in `site/walk/*-f.webp`.
- Le risposte dei consulenti si cambiano in `site/talk.js`. L'AI risponde alle domande libere solo dove è collegata (nell'anteprima); su mediabay.it valgono le risposte preparate.
- Voce: ogni frase preparata è registrata in `site/voice/` (una voce per consulente, italiano e inglese), creata con `_src/voice/` e il modello Kokoro v1.0 (licenza Apache 2.0). `pack.py` le raccoglie in un file per consulente e lingua. Se cambi una frase dei consulenti va registrata di nuovo, altrimenti resta solo scritta.
- Il tasto Entra si accende quando la visita è caricata del tutto.
- Apertura: è un’immagine di architettura calcolata con Blender (`_src/home/`), con luci accese (`home-*-on`), spente (`-off`) e mappa di distanza e acqua (`-z`), in versione larga e per telefono. `site/hall.js` ci aggiunge movimento, onde e accensione delle luci mentre la pagina carica. Rocce, piante, arredi, materiali e cielo vengono da Poly Haven (licenza CC0). `mk.py` e `pst.py` portano i risultati nel sito.
