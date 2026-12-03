# Osservatorio Présidentielle 2027

Osservatorio sulle elezioni presidenziali francesi del 2027: media dei sondaggi, notizie quotidiane, programmi dei candidati ed editoriali. Curato da Marco Trave.

Sito: https://marcotrave.github.io/presidentielle2027/

**Avvertenza.** Notizie, dati, schede ed editoriali sono raccolti e redatti ogni mattina da un sistema di intelligenza artificiale (Claude, di Anthropic) e pubblicati senza revisione umana preventiva: sono possibili errori di trascrizione e in caso di dubbio fa fede la fonte citata.

## Struttura
- `index.html`: la pagina (impaginazione e calcoli: medie, grafici, tabelle).
- `dati/osservatorio.json`: sondaggi, notizie, calendario, editoriali, registro; `dati/programmi.json`: schede dei candidati.
- `istruzioni/aggiornamento.md`: le regole dell'aggiornamento quotidiano.
- `tools/controlla.py`: controlli automatici (struttura dei dati e regole di stile); `tools/pubblica.sh`: pubblicazione.
