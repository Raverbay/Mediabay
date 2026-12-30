# Il sito MediaBay

Una pagina: la baia, una frase, due campi. Quello che si scrive diventa un messaggio WhatsApp o un'email.

- `_src/build.py` contiene i testi (IT/EN) e la struttura. Dopo ogni modifica: `python3 _src/build.py`
- In cima al file: `OWNER` (ragione sociale) e `VAT` (partita IVA). Compilati, compaiono nel piè di pagina e nella privacy.
- `site/bay.js` disegna la baia in tempo reale, senza librerie. `site/app.js` gestisce lingua e messaggio. `site/style.css` lo stile.
- `site/bay.jpg` e `site/bay-tall.jpg` sono le immagini fisse per chi non può vedere la baia animata.
- I vecchi indirizzi rimandano alla pagina iniziale.
- Le cartelle `clients/`, `d/`, `lacle/`, `nicole/` sono indipendenti e non vengono toccate.

## Come è fatto il sito
Un racconto a scorrimento: una lampada inventata, Faro, attraversa i servizi di MediaBay. Testi e sezioni sono in `_src/build.py`.
- `site/film.js`: ogni sezione con `data-pin` ha un avanzamento da 0 a 1; `data-beat="inizio,fine"` mostra un testo in quell'intervallo, `data-in` accende un elemento.
- `site/img/`: immagini calcolate in 3D con Blender (Cycles). `seq/` sono i 28 fotogrammi della lampada che si smonta. I sorgenti delle scene sono in `_src/render/`.
- `site/ai/`: MediaPipe Selfie Segmentation (Google, Apache 2.0), gira nel dispositivo di chi visita e prepara il ritratto.
- `site/ar/`: la lampada in USDZ (iPhone) e GLB (Android).
- La bozza scritta dall'AI compare solo dove è collegato un modello: su mediabay.it resta nascosta finché non c'è un server che lo chiama.
