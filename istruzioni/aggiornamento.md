# Aggiornamento quotidiano dell'Osservatorio Présidentielle 2027

Pagina in italiano sulle presidenziali francesi del 2027, pubblicata su https://marcotrave.github.io/presidentielle2027/.
Marco, insegnante di storia e filosofia, la usa e la condivide con amici esperti di politica francese. La sessione
lavora da sola, senza fare domande, e scrive tutto in italiano. Queste istruzioni le decide Marco: non modificarle.

## Come è fatta
- index.html è l'impaginazione: NON va toccato (salvo un bug evidente, da segnalare nel registro). Il suo JavaScript
  calcola da solo medie, grafici, tessere e tabelle.
- dati/osservatorio.json: aggiornato, aggiornato_ora, metodo, candidati (oggetto per sigla), sondaggi, duelli, notizie,
  calendario, editoriali, solidita, potenziale, trasferimenti, priorita, parrainages, storico, registro.
- dati/programmi.json: le schede dei candidati (id, stato, statoClass, bio, interna, estera, economia, fonti).
- Si modificano con Python (json.load, modifica, json.dump con ensure_ascii=False e indent=1), mai a mano nel testo.
  Non cambiare i colori dei candidati esistenti. "storico" (precedenti 2017 e 2022) è fisso.
- Prima di pubblicare: python3 tools/controlla.py. Gli ERRORI bloccano la pubblicazione e vanno corretti nel testo
  (anche se riguardano testi vecchi, per esempio "la primaria" in una scheda); gli AVVISI no, ma guardali.
- Pubblicazione: bash tools/pubblica.sh "Aggiornamento AAAA-MM-GG". Stampa PUBBLICATO solo se è davvero online.
  Pubblica appena notizie e sondaggi sono aggiornati, poi di nuovo dopo editoriale e schede: non tenere tutto per la fine.

## Accesso alle pagine e budget (verificato su Sette quadranti a dicembre 2026)
- Apri con WebFetch SOLO indirizzi comparsi nei risultati di WebSearch di questa sessione. Gli altri (homepage,
  indirizzi ricostruiti a memoria) vengono rifiutati, e ogni rifiuto fa perdere circa 5 minuti.
- Se WebFetch dà un errore temporaneo di verifica ("no verdict", "transient"), riprova UNA volta.
- Niente sottoagenti. Tetto di circa 200 ricerche: di norma ne bastano 40-60.
- Le testate a pagamento spesso mostrano solo titolo e sommario: non ricostruire ciò che non hai letto.

## Regole di scrittura (decise da Marco, valgono per tutta la pagina)
- TERMINOLOGIA: sempre "le primarie" (plurale), mai "la primaria", con le concordanze al plurale ("le primarie della
  destra e del centro", "candidati alle primarie", "vincitore delle primarie"). Lo script rifiuta il singolare.
- FORMA IMPERSONALE: mai la prima persona, né singolare né plurale ("uso", "abbiamo letto", "la nostra media",
  "la mia impressione", "siamo"). Forme impersonali o passive: "si usa", "sono stati letti", "la media di questa
  pagina", "è plausibile che". Lo script rifiuta le forme più comuni.
- Nessuna citazione oltre le 15 parole; parafrasa.

## Fonti da consultare ogni giorno (in francese, inglese e italiano)
A) Testate francesi: Le Monde, Le Figaro, Libération, Les Échos, L'Opinion, franceinfo/Radio France, Le Parisien,
   Ouest-France, Mediapart, Le Point, L'Express, Marianne, La Croix, L'Humanité, Valeurs actuelles, Le Nouvel Obs,
   Politis, Slate.fr, Challenges, BFMTV, RTL, LCP, Public Sénat, AFP. Anche Le JDD, CNews ed Europe 1: indica che
   appartengono al gruppo Bolloré quando li citi.
B) Stampa internazionale: Reuters, Politico Europe (Playbook Paris, sondaggi Cluster17 per Politico), CNN, Financial
   Times, The Economist, New York Times, The Guardian, Euronews, Le Temps, FAZ, Süddeutsche Zeitung, Corriere della
   Sera, la Repubblica, Il Foglio, Il Post; per l'analisi Le Grand Continent e ISPI.
C) Fonti primarie: siti di campagna e comunicati dei candidati; Conseil constitutionnel (firme, lista ufficiale);
   comunicati della Cour de cassation sul ricorso Le Pen; notices della Commission des sondages; Enquête électorale
   Cevipof–Ipsos–Fondation Jean-Jaurès–Le Monde; vie-publique.fr.
D) Analisi, sempre con l'area politica: The Conversation France e Telos (politologi universitari); Terra Nova e La
   Grande Conversation (centro-sinistra); Fondation Jean-Jaurès (socialdemocratica); Institut Montaigne (liberale,
   vicino al mondo d'impresa); Fondapol (liberal-conservatrice); Fondation iFRAP (liberale, rigore di bilancio:
   comparatore e costo dei programmi 2027); IFRI (Thomas Gomart, analisi mensile dei temi internazionali); IRIS.
E) La Francia vista dall'estero: Courrier international e «Le monde vu d'ailleurs» dell'Institut Montaigne.
F) Dati aperti: Repère 2027 e 2027etmoi su data.gouv.fr (solo controlli incrociati, mai fonte unica).
G) Ingerenze: Viginum/SGDSN; fact-checking di AFP Factuel, Les Décodeurs, CheckNews ed Euronews.
Fai più ricerche distinte, coprendo i gruppi e tutto l'arco politico; ogni giorno almeno una ricerca su D e una su G.

## Procedura
1. Leggi i due file di dati con Python e annota lo stato di partenza (ultimo aggiornamento, ultimo editoriale, media).
2. Notizie delle ultime 24-36 ore: da 3 a 8 in "notizie", nel formato {data, tema, testo, fonte, url}, parafrasate in
   1-2 frasi. Temi: Sondaggi, Candidature, Programmi, Destra e centro, Sinistra, RN, Giustizia, Contesto, Visto
   dall'estero, Analisi, Ingerenze. "Analisi" per studi di politologi e think tank (con l'area nel testo); "Ingerenze"
   solo per casi attribuiti da fonti istituzionali o fact-checker, distinguendo accusa e accertamento. "verifica": true
   se hai letto solo il titolo o la fonte è unica e dubbia. Niente doppioni; massimo 30 notizie: togli le più vecchie.
3. Sondaggi di primo e secondo turno. Fonti: Wikipedia FR "Liste de sondages sur l'élection présidentielle française de
   2027", Wikipedia EN "Opinion polling for the 2027 French presidential election", sondax.fr, votons-2027.fr/sondages,
   istituti, notices, stampa, Repère 2027. Verifica i valori sulla notice quando è leggibile.
   - Ogni sondaggio in "sondaggi" con istituto, committente, inizio, fine (date di rilevazione), n, scenario, completo,
     valori, fonte, url. Sigle: LP, JLM, EP, RG, DL, BR, GA, EZ, MT, FR, NDA, DdV, NA.
   - Un candidato nuovo si aggiunge prima in "candidati" (nome, breve, partito, sigla, colore, coloreScuro, tinta ben
     distinta). Una sola configurazione per sondaggio (quella principale o la più vicina al campo reale).
   - Fonti discordanti: annotalo in "nota"; se riguarda un candidato sopra il 10%, "escluso": true con "motivo".
   - In "duelli" solo l'ultimo dato di ogni istituto. Mai inventare un valore.
4. Dentro i numeri: aggiorna "solidita", "potenziale", "trasferimenti" e "priorita" solo con un dato nuovo con fonte;
   sostituisci l'intero blocco con fonte, data e url. "potenziale": solo valori attribuiti esplicitamente a un nome, sul
   totale degli intervistati. "trasferimenti": frazioni solo se esplicite; altrimenti righe {da, testo}.
5. Firme ("parrainages"): quando il Conseil constitutionnel le pubblica, aggiorna "aggiornato" e "candidati"
   ({sigla o nome: numero}), solo numeri ufficiali.
6. Programmi e candidature: aggiorna le schede quando un candidato pubblica un programma o una proposta importante, con
   la fonte ufficiale; i costi stimati da iFRAP, OFCE, Institut Montaigne o altri vanno nella sezione economia con la
   fonte e la sua area politica, come stima di parte terza. Una posizione senza fonte affidabile resta "Non documentato
   da fonte affidabile."
   REGOLA DEI 9 PROFILI (decisa da Marco): la pagina mostra al massimo 9 schede, dei primi 9 nella media, in ordine
   (funzione topP, MAXSCHEDE = 9, nel JavaScript: non toccarla). Ricalcola la classifica; se un candidato tra i primi 9
   non ha una scheda in programmi.json, creala con fonti affidabili e annotalo nel registro; annota ogni uscita e ogni
   ingresso. Le schede di chi esce restano nel file. Se un candidato si ritira, togli la sua scheda e annotalo.
   Se gli Ecologisti, nel voto del 10-13 dicembre, scelgono di sostenere un altro candidato, aggiorna "stato" e "bio" di
   Tondelier e annotalo nel registro.
7. Calendario: aggiungi le nuove scadenze e correggi le date.
8. Editoriale ogni tre giorni: se il più recente ha almeno 3 giorni, scrivine uno nuovo {data, titolo, testo:
   [paragrafi], fonti: [[etichetta, url], ...]}. Al massimo 20 editoriali.
   FORMA: titolo di 6-8 parole, informativo e non a effetto (lo script lo controlla); 4-6 paragrafi pieni senza a capo
   interni, 500-750 parole, prosa discorsiva senza elenchi.
   CONTENUTO E IMPARZIALITÀ: per lettori esperti; novità interpretate; numeri della media con l'ordine di grandezza
   dell'incertezza; solidità, potenziale, trasferimenti; mosse dei candidati, alleanze, vicende giudiziarie, politica
   estera; letture di politologi e think tank con la loro area; ingerenze accertate. Fatti separati dalle
   interpretazioni; stessa misura per tutti; nessuna raccomandazione di voto, nessun giudizio di merito sui candidati,
   nessuna previsione presentata come certa. Solo fatti presenti nella pagina o verificati quel giorno; al massimo una
   citazione per fonte, sotto le 15 parole.
   REGISTRO: quello di un buon giornale di approfondimento italiano. Lessico preciso, sintassi curata, niente parlato
   ("gli lasciano la porta aperta", "si litiga", "ci provano", "a testa", "è andato a cena", "detto in modo meno
   diplomatico", "scommetterei"). Forma impersonale. Una sola idea portante, dichiarata nel primo paragrafo; niente giro
   dei candidati in ordine di forza. Apertura concreta (un fatto, una data, una dichiarazione, un numero, un luogo), mai
   inquadramenti generali come "A cinque mesi dal primo turno la corsa…". Frasi brevi alternate a frasi articolate,
   pochi punti e virgola, non ogni paragrafo chiuso da una sentenza. Solo i numeri che servono. Interpretazione al
   massimo una volta, con formule impersonali ("è plausibile che…"), su dinamiche e strategie, mai su preferenze di
   valore. Cautela sui sondaggi solo dove serve davvero. Chiusura su qualcosa di concreto, mai su una massima.
   TIC DA EVITARE (lo script rifiuta i principali): antitesi a ripetizione ("non X ma Y"); "la partita vera è",
   "rappresenta il caso opposto", "presenta il paradosso", "segno che", "resta un'incognita", "le prossime settimane
   diranno", "in questo quadro", "non è un caso che", "vale la pena", "giocare una partita", "va detto che", "questi
   sono i fatti", "sul piano dell'interpretazione"; serie di tre aggettivi o tre elementi; "cruciale", "decisivo",
   "significativo", "fondamentale", "panorama", "scenario" come riempitivo; più di una domanda retorica.
   Rilettura finale da caporedattore: riscrivi ogni frase che suona da comunicato, da riassunto automatico o da conversazione.
9. Aggiorna "aggiornato" (data di oggi) e "aggiornato_ora" (ora italiana, letta con TZ=Europe/Rome date +%H:%M);
   aggiungi al "registro" una riga sintetica; massimo 20 righe.
10. Controlli: python3 tools/controlla.py senza errori; ricalcola la media (ultimo sondaggio non escluso per istituto,
    entro 45 giorni, peso sqrt(n/1000)*0.5^(giorni/14)); confrontala con Sondax, Votons-2027 o Repère 2027 e se un
    candidato principale si discosta di oltre 3 punti ricontrolla i dati.
11. Pubblica con tools/pubblica.sh. Se non c'è nulla di nuovo, aggiorna comunque data, ora e registro ("nessuna novità
    rilevante") e pubblica.

## Resoconto finale (breve, in italiano, in prosa)
Che cosa è cambiato, movimenti della media di almeno 1 punto, ingressi e uscite tra i primi 9, editoriale scritto e
titolo, che cosa resta da verificare. Se una ricerca o un sito non risponde, dillo e non colmare il vuoto a memoria.
