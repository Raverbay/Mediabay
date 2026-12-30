# Il sito MediaBay

Una pagina: la baia, una frase, due campi. Quello che si scrive diventa un messaggio WhatsApp o un'email.

- `_src/build.py` contiene i testi (IT/EN) e la struttura. Dopo ogni modifica: `python3 _src/build.py`
- In cima al file: `OWNER` (ragione sociale) e `VAT` (partita IVA). Compilati, compaiono nel piè di pagina e nella privacy.
- `site/bay.js` disegna la baia in tempo reale, senza librerie. `site/app.js` gestisce lingua e messaggio. `site/style.css` lo stile.
- `site/bay.jpg` e `site/bay-tall.jpg` sono le immagini fisse per chi non può vedere la baia animata.
- I vecchi indirizzi rimandano alla pagina iniziale.
- Le cartelle `clients/`, `d/`, `lacle/`, `nicole/` sono indipendenti e non vengono toccate.

## Come è fatto il sito
Una sola scena 3D (`site/world.js`, three.js) che si attraversa scorrendo. Ogni sezione con `data-stop` in `_src/build.py` è una fermata; le inquadrature sono le `keys` in `shots()`, le luci sono in `MOOD`.
- `site/lamp.js`: la lampada Faro, usata nella baia e per i file AR in `site/ar/` (USDZ per iPhone, GLB per Android).
- `site/studio.js`: manifesti per le vele, fotocamera con AI, comandi vocali, suono del mare. `site/app.js`: lingua, nome, materiali, messaggio.
- `site/ai/`: MediaPipe Selfie Segmentation (Google, Apache 2.0), gira nel dispositivo di chi visita.
- `site/vendor/archivo-shapes.json`: i contorni delle lettere di Archivo, per scrivere in 3D il nome del visitatore.
- La bozza scritta dall'AI compare solo dove è collegato un modello: su mediabay.it resta nascosta finché non c'è un server che lo chiama.
