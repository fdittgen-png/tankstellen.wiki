# Pianificazione percorso

Trova la giusta tappa di rifornimento per un viaggio pianificato — non solo "la più economica vicino a me", ma "la più economica lungo il tragitto".

## Avvia una ricerca percorso

Dalla scheda **Ricerca**, scegli **Percorso**. Inserisci:

- **Partenza** — la tua posizione GPS attuale, oppure digita una città/codice postale di partenza
- **Destinazione** — città, codice postale o coordinate
- **Tipo di carburante** — il carburante che cerchi
- **Lunghezza segmento** — a quale distanza devono trovarsi le stazioni candidate (da 50 a 1000 km)
- **Strategia di ricerca** — vedi sotto

L'app interroga il servizio di routing open-data (OSRM) per calcolare una polilinea, poi campiona le stazioni candidate vicino alla polilinea e recupera i loro prezzi.

## Le tre strategie

### 🎯 Più economica

Sceglie l'unica stazione al prezzo più basso lungo l'intero percorso.

Ideale per: viaggi lunghi in cui fai rifornimento una sola volta e vuoi il massimo risparmio.

### ⚖️ Bilanciata *(predefinita)*

Assegna un punteggio a ogni candidata combinando prezzo e vicinanza alla polilinea. Una stazione a 5 km fuori percorso ma 10 c/L più economica può vincere; una stazione a 50 km fuori percorso deve essere molto più economica per vincere.

Ideale per: la maggior parte dei viaggi quotidiani in cui un piccolo detour è accettabile.

### 📏 Uniforme

Divide il percorso in segmenti uguali e suggerisce una tappa per segmento.

Ideale per: lunghe percorrenze transfrontaliere in cui sai che farai rifornimento più volte.

## Risultati

L'elenco dei risultati mostra:

- **Distanza dalla partenza** — quanto è lontana lungo il percorso ciascuna stazione
- **Detour** — quanti km extra aggiungi rispetto al percorso diretto
- **Prezzo**
- **Risparmio vs. media** — rispetto alla media lungo il percorso
- **Scorri a destra** — apri la stazione nella tua app di navigazione

Passa a **Tutte le stazioni** se vuoi vedere ogni stazione lungo il percorso, non solo le tappe migliori. La mappa mostra la polilinea e tutti i pin.

## Consigli

- Imposta **Evita autostrade** nel tuo profilo se vuoi che il router preferisca strade secondarie.
- Per percorsi molto lunghi (>500 km), concedi alla ricerca qualche secondo in più — campiona molte stazioni.
- Se la partenza è "GPS automatico" e vai offline, la ricerca percorso ripiega sulle ultime coordinate fisse.

## Itinerari salvati

Tocca **Salva percorso** nella schermata dei risultati per conservare il percorso per dopo. Gli itinerari salvati compaiono in cima al modulo di ricerca Percorso; toccane uno per rieseguire la ricerca con prezzi aggiornati.

---

**Avanti:** [Ricarica EV →](User-it-EV-Charging)
