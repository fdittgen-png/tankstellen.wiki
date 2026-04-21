# Ricarica EV

Tankstellen non è solo per il carburante — integra dati sulle stazioni di ricarica EV in tutto il mondo tramite [OpenChargeMap](https://openchargemap.org).

## Abilita EV

Apri **Impostazioni → Veicoli** e crea un profilo veicolo EV, oppure attiva il toggle **Mostra EV sulla mappa** nell'overlay della mappa.

Un profilo veicolo EV ha:

- **Capacità batteria** (kWh)
- **Potenza massima di ricarica AC** (kW)
- **Potenza massima di ricarica DC** (kW)
- **Connettori supportati** — Type 2, CCS, CHAdeMO, Tesla, Schuko, Type 1, 3 pin

Quando cerchi, l'app filtra le stazioni limitandole a quelle compatibili con i connettori del tuo veicolo.

## Chiave API OpenChargeMap *(facoltativa)*

OpenChargeMap funziona senza chiave con un limite di utilizzo lento. Per risultati più rapidi ottieni una chiave gratuita:

- Crea un account su [openchargemap.org](https://openchargemap.org).
- **My Profile → My Apps → New API key**.
- Incollala in **Impostazioni → Chiavi API → OpenChargeMap**.

La chiave viene conservata in modo sicuro sul dispositivo (stesso vault della chiave Germania).

## Ricerca

Dalla scheda **Ricerca** principale, scegli il tipo di carburante **EV**. Puoi anche usare:

- **Ricerca per raggio** — come per il carburante, ma restituisce stazioni di ricarica
- **Filtri**: tipi di connettore, kW minimi, solo stazioni attualmente disponibili (stato in tempo reale quando riportato)

Le stazioni EV appaiono come pin blu sulla mappa. L'intensità del colore riflette la potenza di ricarica (azzurro chiaro = AC lenta, blu scuro = DC veloce).

## Dettaglio stazione (EV)

Una pagina di dettaglio di una stazione EV mostra:

- **Connettori** — tipo, quantità, potenza massima per connettore
- **Tariffa** — prezzo per kWh quando noto (non tutti gli operatori lo pubblicano)
- **Rete** — ad es. Ionity, Fastned, Tesla
- **Stato disponibilità** — in tempo reale quando riportato
- **Servizi** — cibo, bagni, shopping
- **Orari di apertura** — 24/7 o specificati dall'operatore
- **Recensioni** — dagli utenti di OpenChargeMap

## Preferiti e avvisi

Le stazioni EV possono essere aggiunte ai preferiti proprio come le stazioni carburante. Gli avvisi di prezzo sono meno utili per la ricarica perché la maggior parte degli operatori usa tariffe forfettarie per kWh — ma gli avvisi di disponibilità dei connettori sono nella roadmap.

## Transfrontaliero

Le versioni precedenti filtravano silenziosamente le stazioni al di fuori del tuo "paese attivo". Questa logica è stata rimossa intenzionalmente — se guidi dalla Germania alla Francia vedi l'infrastruttura di ricarica di entrambi i paesi sulla stessa mappa.

---

**Avanti:** [Consumi e OBD2 →](User-it-Consumption-And-OBD2)
