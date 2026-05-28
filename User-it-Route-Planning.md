# Pianificazione percorso

Trova la giusta sosta di rifornimento per un viaggio pianificato — non solo "la più economica vicino a me", ma "la più economica lungo il tragitto".

## Avvia una ricerca lungo percorso

Tocca il **FAB centrale di ricerca** e cambia la sorgente in **Percorso** nella scheda dei Criteri. Inserisci:

- **Partenza** — la tua posizione GPS attuale, oppure digita una città o codice postale di partenza
- **Destinazione** — città, codice postale o coordinate
- **Tipo carburante** — il carburante che stai cercando
- **Lunghezza segmento** — quanto devono essere distanti tra loro le stazioni candidate (da 50 a 1000 km)
- **Strategia di ricerca** — vedi sotto

Il FAB resta disattivato finché non sono compilati destinazione e tipo carburante; un secondo tocco avvia poi la ricerca. L'app interroga il servizio di routing open-data (OSRM) per calcolare una polilinea, poi campiona stazioni candidate vicino alla polilinea e ne recupera i prezzi.

## Arrivano risultati parziali in streaming

Un percorso può attraversare diversi paesi, e una singola API di paese lenta non dovrebbe farti aspettare il resto. La ricerca lungo percorso ora trasmette **risultati parziali** — man mano che ogni paese risponde, le sue stazioni appaiono nell'elenco e un piccolo banner mostra quali sorgenti sono ancora in attesa. Puoi toccare un risultato economico nel momento in cui arriva senza aspettare che il paese più lento finisca.

## Le strategie

### 🏆 Migliori soste *(predefinito)*

Mette in evidenza le **3–5 stazioni più economiche lungo il percorso** come chip ordinati in cima all'elenco risultati. Le deviazioni sono mantenute piccole, così i chip sono realisticamente raggiungibili. È ciò che la maggior parte dei guidatori vuole: una breve shortlist, ordinata per prezzo, pronta da toccare.

### 🎯 Più economica

Sceglie la singola stazione col prezzo più basso sull'intero percorso.

Adatta a: viaggi lunghi in cui rifornisci solo una volta e vuoi il massimo risparmio.

### ⚖️ Bilanciata

Assegna un punteggio a ogni candidata in base a un mix di prezzo e vicinanza alla polilinea. Una stazione 5 km fuori percorso ma 10 c/L più economica può vincere; una stazione a 50 km fuori percorso deve essere molto più economica per vincere.

Adatta a: viaggi di tutti i giorni in cui una piccola deviazione è accettabile.

### 📏 Uniforme

Divide il percorso in segmenti uguali e suggerisce una sosta per segmento.

Adatta a: tragitti di lunga distanza transfrontalieri in cui sai che rifornirai più volte.

## Risultati

L'elenco risultati mostra:

- **Distanza dalla partenza** — quanto è avanzata lungo il percorso ogni stazione
- **Deviazione** — quanti km in più aggiungi rispetto al percorso diretto
- **Prezzo**
- **Risparmio vs media** — confrontato con la media sul percorso
- **Swipe a destra** — apri la stazione nella tua app di navigazione

Passa a **Tutte le stazioni** se vuoi vedere ogni stazione lungo il percorso, non solo le migliori soste. La mappa mostra la polilinea e tutti gli spilli.

## Suggerimenti

- Imposta **Evita autostrade** nel tuo profilo se vuoi che il router preferisca le strade secondarie.
- Per percorsi molto lunghi (>500 km), concedi alla ricerca qualche secondo in più — campiona molte stazioni per paese.
- Se la partenza è "auto GPS" e vai offline, la ricerca percorso fa fallback sulle ultime coordinate fisse.
- Un percorso che attraversa 3+ paesi si popolerà progressivamente — il banner dei risultati parziali ti dice quali API stanno ancora rispondendo.

## Itinerari salvati

Tocca **Salva percorso** nella schermata risultati per conservare il percorso per dopo. Gli itinerari salvati appaiono in cima al modulo di ricerca Percorso; tocca per rieseguire la ricerca con prezzi freschi.

---

**Vedi anche:** [Trovare stazioni](User-it-Finding-Stations) · [Preferiti e avvisi](User-it-Favorites-And-Alerts)
**Prossimo:** [Ricarica EV →](User-it-EV-Charging)
