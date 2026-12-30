# Il sito MediaBay

Una pagina: la baia, una frase, due campi. Quello che si scrive diventa un messaggio WhatsApp o un'email.

- `_src/build.py` contiene i testi (IT/EN) e la struttura. Dopo ogni modifica: `python3 _src/build.py`
- In cima al file: `OWNER` (ragione sociale) e `VAT` (partita IVA). Compilati, compaiono nel piè di pagina e nella privacy.
- `site/bay.js` disegna la baia in tempo reale, senza librerie. `site/app.js` gestisce lingua e messaggio. `site/style.css` lo stile.
- `site/bay.jpg` e `site/bay-tall.jpg` sono le immagini fisse per chi non può vedere la baia animata.
- I vecchi indirizzi rimandano alla pagina iniziale.
- Le cartelle `clients/`, `d/`, `lacle/`, `nicole/` sono indipendenti e non vengono toccate.

## Gli strumenti dal vivo
- `site/bay.js`: la baia (WebGL). `site/lamp.js`: la lampada Faro (three.js). `site/studio.js`: manifesti, fotocamera con AI, comandi vocali, suono del mare. `site/app.js`: lingua, nome, luce delle sezioni, messaggio.
- `site/ai/`: MediaPipe Selfie Segmentation (Google, Apache 2.0), gira nel dispositivo di chi visita.
- `site/ar/`: la lampada in USDZ (iPhone) e GLB (Android), una per ogni combinazione di materiali, esportata dalla funzione `build` di `lamp.js`.
- La bozza scritta dall'AI compare solo dove è collegato un modello: su mediabay.it resta nascosta finché non c'è un server che lo chiama.
