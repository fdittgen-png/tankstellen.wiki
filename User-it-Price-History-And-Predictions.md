# Storico prezzi e previsioni

## Cosa registra l'app

Ogni volta che cerchi una stazione, l'app registra il prezzo attuale localmente sul telefono. Nel tempo si costruisce uno **storico prezzi a 30 giorni** per stazione.

Nessun dato di prezzo viene inviato altrove. La registrazione avviene solo sul tuo dispositivo.

**Deduplica:** solo un record per stazione per ora. Se cerchi la stessa stazione cinque volte in 10 minuti, lo storico ottiene una sola voce.

**Conservazione:** i record più vecchi di 30 giorni vengono cancellati automaticamente.

## Visualizzare lo storico

Apri una pagina di dettaglio stazione. Sotto il blocco prezzo attuale vedrai:

- **Grafico orario** — prezzo medio per ogni ora del giorno, basato sugli ultimi 30 giorni
- **Grafico giorno-della-settimana** — prezzo medio per ogni giorno della settimana
- **Min / Max / Media / Trend** — statistiche di sintesi

L'ora/giorno **più economici** sono evidenziati in verde, i più costosi in rosso.

## Consiglio "miglior momento per rifornire"

Se l'app ha visto abbastanza variazioni di prezzo, mostrerà un banner del tipo:

> 💡 **I prezzi calano tipicamente martedì 18:00–20:00** — risparmi ~3,2 c/L

È un consiglio semplice e onesto basato sul pattern nel tuo storico, non una previsione del futuro.

## La fase di apprendimento

Per evitare consigli rumorosi o fuorvianti, il suggerimento appare solo quando l'app ha visto **almeno 10 record di prezzo** per quella stazione negli ultimi 30 giorni. Sotto quella soglia il banner resta nascosto.

Quanto tempo prima che appaia il banner?

- Se cerchi questa stazione **spesso** (ogni giorno o dai preferiti), aspettati ~10 giorni.
- Se la stazione è anche parte di un **avviso di prezzo**, il task in background registra prezzi ogni 30–60 minuti — la fase di apprendimento si completa in poche ore.
- Se la stazione non è né preferita né avviso, le registrazioni avvengono solo quando la cerchi manualmente — potrebbe richiedere settimane.

**Suggerimento:** aggiungi una stazione ai preferiti o imposta un avviso per accelerare la fase di apprendimento.

## Perché non c'è il banner per il mio preferito?

Cause più comuni:

1. **Storico ancora insufficiente** — aspetta che il task in background completi diverse esecuzioni.
2. **I prezzi non sono variati in modo significativo** — se il divario max-min sui 30 giorni è inferiore a 0,1 c/L, nessun consiglio è mostrato (non varrebbe la pena agire).
3. **La stazione ha registrato un solo tipo carburante** — il banner per tipo carburante richiede almeno 10 campioni di quel carburante.

## Cosa l'algoritmo *non* fa

Dichiarazione onesta:

- **Non è una previsione**. Non predice il prezzo di domani; riassume cosa è successo negli ultimi 30 giorni.
- **Non considera meteo o mercato petrolifero**.
- **Non** usa dati di altri utenti. Il tuo telefono, il tuo storico.

Se vuoi una vera previsione di mercato, segui le notizie sui prezzi del carburante del tuo paese. Il compito dell'app qui è individuare pattern **nei tuoi dati locali** — ad es. il rincaro regionale del lunedì mattina.

## Esportazione

Vai in **Impostazioni → Dati → Esporta storico prezzi** per ottenere un CSV di ogni record: stazione, carburante, prezzo, timestamp. Il file viene salvato nella cartella pubblica **Download** del dispositivo, così qualsiasi file manager può recuperarlo.

---

**Vedi anche:** [Trovare stazioni](User-it-Finding-Stations) · [Preferiti e avvisi](User-it-Favorites-And-Alerts)
**Prossimo:** [Privacy, profili e sync →](User-it-Privacy-Profiles-Sync)
