# Storico prezzi e previsioni

## Cosa registra l'app

Ogni volta che cerchi una stazione, l'app registra il prezzo attuale localmente sul telefono. Nel tempo, si costruisce uno **storico prezzi a 30 giorni** per stazione.

Nessun dato di prezzo viene inviato da nessuna parte. La registrazione avviene solo sul tuo dispositivo.

**Dedup:** un solo record per stazione all'ora. Se cerchi la stessa stazione cinque volte in 10 minuti, lo storico ottiene una sola voce.

**Conservazione:** i record più vecchi di 30 giorni vengono eliminati automaticamente.

## Visualizzare lo storico

Apri una pagina di dettaglio stazione. Sotto il blocco del prezzo attuale vedrai:

- **Grafico orario** — prezzo medio per ogni ora del giorno, in base agli ultimi 30 giorni
- **Grafico per giorno della settimana** — prezzo medio per ogni giorno feriale
- **Min / Max / Media / Trend** — statistiche riepilogative

L'ora/giorno **più economico** è evidenziato in verde, il più costoso in rosso.

## Consiglio "miglior momento per fare rifornimento"

Se l'app ha visto abbastanza variazioni di prezzo, mostrerà un banner tipo:

> 💡 **I prezzi di solito scendono martedì 18:00-20:00** — risparmi ~3,2 c/L

È un consiglio semplice e onesto basato sul pattern del tuo storico, non una previsione del futuro.

## La fase di apprendimento

Per evitare di dare consigli rumorosi o fuorvianti, il consiglio appare solo quando l'app ha visto **almeno 10 record di prezzo** per quella stazione negli ultimi 30 giorni. Sotto questa soglia il banner resta nascosto.

Quanto tempo prima che il banner appaia?

- Se cerchi questa stazione **spesso** (quotidianamente o dai preferiti), aspettati ~10 giorni.
- Se la stazione fa anche parte di un **avviso di prezzo**, l'attività in background registra i prezzi ogni 30-60 minuti — la fase di apprendimento si completa in poche ore.
- Se la stazione non è né un preferito né un avviso, le registrazioni avvengono solo quando la cerchi manualmente — potrebbero volerci settimane.

**Consiglio:** aggiungi una stazione ai preferiti o imposta un avviso per velocizzare la fase di apprendimento.

## Perché non c'è un banner per il mio preferito?

Motivi più comuni:

1. **Storico ancora insufficiente** — attendi che l'attività in background completi diverse esecuzioni.
2. **I prezzi non sono variati in modo significativo** — se il divario max-min nei 30 giorni è inferiore a 0,1 c/L, non viene mostrato alcun consiglio (non varrebbe la pena agire).
3. **La stazione ha un solo tipo di carburante registrato** — il banner per tipo di carburante richiede almeno 10 campioni di quel carburante.

## Cosa l'algoritmo *non* fa

Disclosure onesta:

- **Non è una previsione.** Non predice il prezzo di domani; riassume cosa è successo negli ultimi 30 giorni.
- **Non conosce meteo o mercato petrolifero.**
- **Non** usa dati di altri utenti. Il tuo telefono, il tuo storico.

Se vuoi una vera previsione di mercato, segui le notizie sui prezzi del carburante del tuo paese. Il compito dell'app qui è individuare pattern **nei tuoi dati locali** — ad es. il ricarico del lunedì mattina nella tua regione.

## Esportare

Vai su **Impostazioni → Dati → Esporta storico prezzi** per ottenere un CSV di ogni record: stazione, carburante, prezzo, timestamp. Utile se vuoi costruire la tua analisi.

---

**Avanti:** [Privacy, profili e sincronizzazione →](User-it-Privacy-Profiles-Sync)
