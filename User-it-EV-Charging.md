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

## API key OpenChargeMap *(opzionale)*

OpenChargeMap funziona senza chiave con un rate limit lento. Per risultati più veloci ottieni una chiave gratuita:

- Crea un account su [openchargemap.org](https://openchargemap.org).
- **My Profile → My Apps → New API key**.
- Incolla in **Impostazioni → API key → OpenChargeMap**.

La chiave è salvata in modo sicuro sul dispositivo (stesso vault della chiave Germania).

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
