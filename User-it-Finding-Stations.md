# Trovare stazioni

Tre modalità di ricerca, più la vista mappa.

## Modalità di ricerca

### Nelle vicinanze (GPS)
Usa la tua posizione attuale. Scegli:
- **Tipo di carburante** — Diesel, E5, E10, E98, GPL, metano, o ricarica EV
- **Raggio** — da 1 a 50 km
- **Ordinamento** — per prezzo (predefinito) o per distanza

L'elenco dei risultati mostra marchio, indirizzo, stato di apertura, freschezza ("2 min fa") e prezzo.

### Per codice postale
Digita un codice postale nel formato del paese attivo (5 cifre DE, 5 cifre FR, ecc.). Utile per controllare i prezzi prima di un viaggio.

### Per città
Digita il nome di una città. L'app usa OpenStreetMap Nominatim per il geocoding. I risultati vengono messi in cache per 24 ore.

## Filtri

Tocca l'icona del filtro per restringere:

- **Aperte ora** — escludi le stazioni chiuse
- **Servizi** — autolavaggio, negozio, bagni, aria, idropulitrice (quando riportati dalla fonte dati)
- **Metodi di pagamento accettati** — Apple Pay, Google Pay, contactless, app dei marchi, ecc.
- **Stazioni ignorate** — le stazioni nascoste in precedenza restano nascoste in tutte le ricerche

## Indicatore di freschezza

Ogni risultato mostra quando il prezzo è stato aggiornato l'ultima volta. Colori:

- **Verde** — meno di 5 minuti
- **Giallo** — da 5 a 30 minuti
- **Arancione** — fino a qualche ora (offline o cache obsoleta)
- **Bordo rosso** — chiaramente obsoleto, più di un giorno

Se vedi dati obsoleti, tocca il pulsante di aggiornamento in alto. L'app riproverà l'API live.

## Vista mappa

Passa alla scheda **Mappa**. Ogni stazione visibile è un pin:

- Il **colore** riflette il prezzo rispetto all'intervallo in vista (verde = economico, rosso = caro)
- I **marker a cluster** appaiono quando si fa zoom out; tocca per fare zoom
- **Tocca un pin** per vedere una scheda compatta con prezzo e pulsante di azione

Tieni premuto sulla mappa per posizionare un marker personalizzato e cercare da quel punto.

La mappa usa OpenStreetMap — gratis, senza dipendenza da Google, totalmente rispettosa della privacy.

## Azioni swipe sulle schede dei risultati

Su qualsiasi scheda stazione nell'elenco:

- **Scorri a destra** — apri nella tua app di navigazione predefinita (Google Maps, Waze, OsmAnd, Organic Maps)
- **Scorri a sinistra** — nascondi la stazione dai risultati (puoi ripristinarla da **Impostazioni → Stazioni ignorate**)

## Dettaglio stazione

Tocca una stazione per vedere:

- Indirizzo completo + orari di apertura
- Tutti i tipi di carburante + prezzi (se riportati)
- Metodi di pagamento accettati (e una scorciatoia per avviare l'app di pagamento)
- Programmi fedeltà del marchio accettati
- Storico prezzi (ultimi 30 giorni, se il tuo telefono ne ha registrato qualcuno)
- Consiglio "miglior momento per fare rifornimento" (dopo la fase di apprendimento — vedi [Storico prezzi](User-it-Price-History-And-Predictions))
- Valuta la stazione (★ 1-5) — privato, privato-con-sync, o condiviso
- Aggiungi ai preferiti
- Imposta un avviso di prezzo

---

**Avanti:** [Preferiti e avvisi →](User-it-Favorites-And-Alerts)
