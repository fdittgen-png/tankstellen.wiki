# Ricarica EV

Tankstellen non è solo per il carburante — integra dati sulle stazioni di ricarica EV in tutto il mondo tramite [OpenChargeMap](https://openchargemap.org).

## Abilita EV

Apri **Impostazioni → Veicoli** e crea un profilo veicolo EV, oppure attiva il toggle **Mostra EV sulla mappa** nell'overlay mappa.

Un profilo veicolo EV include:

- **Capacità batteria** (kWh)
- **Potenza massima di ricarica AC** (kW)
- **Potenza massima di ricarica DC** (kW)
- **Connettori supportati** — Type 2, CCS, CHAdeMO, Tesla, Schuko, Type 1, 3-pin

Quando cerchi, l'app filtra le stazioni mantenendo solo quelle compatibili con i connettori del tuo veicolo.

## OpenChargeMap

Tutti i dati di ricarica EV dell'app provengono da [OpenChargeMap](https://openchargemap.org) (OCM) — il più grande registro aperto di stazioni di ricarica al mondo, mantenuto dalla sua community.

### Come lo usa l'app

L'app interroga l'API POI di OCM in tempo reale per l'area che stai guardando:

- **Overlay mappa** — con **Mostra EV sulla mappa** attivo, le colonnine attorno al centro della mappa vengono recuperate e disegnate come pin blu.
- **Ricerca EV** — scegliendo il tipo **EV** nel foglio Criteri parte una ricerca per raggio su OpenChargeMap.

Le stazioni recuperate vengono salvate in cache sul dispositivo, quindi gli ultimi risultati restano visibili offline. Se OpenChargeMap non è raggiungibile, l'app ripiega su un piccolo **dataset dimostrativo** integrato invece che su una mappa vuota — se vedi ovunque la stessa manciata di stazioni generiche, è il fallback che ti segnala che il recupero live è fallito (controlla la connessione o la chiave API).

### Richiedere la propria chiave API gratuita

L'app include una chiave OpenChargeMap condivisa integrata, quindi **i dati EV funzionano subito, senza configurazione**. Puoi comunque usare una chiave personale: ottieni il tuo rate limit (la chiave condivisa è limitata tra tutti gli utenti) e OpenChargeMap vede l'uso reale dei suoi dati. La chiave è gratuita:

1. Crea un account su [openchargemap.org](https://openchargemap.org) — **Sign In → Register**.
2. Una volta connesso, apri **My Profile → My Apps** ([map.openchargemap.io/#/profile/applications](https://map.openchargemap.io/#/profile/applications)).
3. Scegli **Register an Application**, inserisci una breve descrizione (es. "uso personale") e invia. La tua **chiave API** (una UUID come `123e4567-…`) viene generata all'istante.

### Configurare la chiave nell'app

Copia la chiave e incollala in **Impostazioni → API key → OpenChargeMap**. Viene salvata nello storage sicuro del dispositivo (lo stesso vault della chiave Germania), non lascia mai il tuo dispositivo e viene inviata solo a OpenChargeMap. Svuota il campo per tornare alla chiave condivisa integrata.

### Contribuire

OpenChargeMap è un insieme di dati aperti mantenuti dalla community. Se una colonnina manca o è sbagliata, accedi su [openchargemap.org](https://openchargemap.org) e aggiungila o correggila lì — l'app recepisce la correzione al recupero successivo, come ogni altra app basata su OCM.

## Ricerca

Tocca il **FAB centrale di ricerca**, scegli il tipo carburante **EV** nella scheda dei Criteri ed esegui la ricerca. Puoi anche usare:

- **Ricerca per raggio** — come per il carburante, ma restituisce stazioni di ricarica
- **Filtri**: tipi di connettore, kW minimi, solo stazioni attualmente disponibili (stato in tempo reale quando segnalato)

Le stazioni EV appaiono come spilli blu sulla mappa. L'intensità del colore riflette la potenza di ricarica (blu chiaro = AC lenta, blu scuro = DC veloce).

## Dettaglio stazione (EV)

La pagina di dettaglio di una stazione EV mostra:

- **Connettori** — tipo, quantità, potenza massima per connettore
- **Tariffa** — prezzo per kWh quando noto (non tutti gli operatori la pubblicano)
- **Network** — ad es. Ionity, Fastned, Tesla
- **Stato di disponibilità** — in tempo reale quando segnalato
- **Servizi** — cibo, bagni, shopping
- **Orari di apertura** — 24/7 o specificati dall'operatore
- **Recensioni** — dagli utenti OpenChargeMap

## Preferiti e avvisi

Le stazioni EV possono essere aggiunte ai preferiti come quelle di carburante. Sui telefoni in orizzontale e sui tablet l'elenco preferiti e il pannello avvisi si renderizzano **affiancati** (vedi [Preferiti e avvisi](User-it-Favorites-And-Alerts)). Gli avvisi di prezzo sono meno utili per la ricarica perché la maggior parte degli operatori usa tariffe flat per kWh — ma gli avvisi di disponibilità connettore sono nella roadmap.

## Transfrontaliero

Le versioni precedenti filtravano silenziosamente le stazioni fuori dal "paese attivo". Questo è stato intenzionalmente rimosso — se guidi dalla Germania alla Francia, vedi l'infrastruttura di ricarica di entrambi i paesi sulla stessa mappa. Con 17 paesi supportati e la copertura mondiale di OpenChargeMap, i viaggi su strada transfrontalieri funzionano subito.

---

**Vedi anche:** [Trovare stazioni](User-it-Finding-Stations) · [Pianificazione percorso](User-it-Route-Planning)
**Prossimo:** [Consumi e OBD2 →](User-it-Consumption-And-OBD2)
