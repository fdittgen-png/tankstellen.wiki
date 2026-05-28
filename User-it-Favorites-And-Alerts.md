# Preferiti e avvisi di prezzo

## Preferiti

Aggiungi una stazione ai preferiti toccando l'icona ★ sulla schermata di dettaglio o su una scheda dei risultati di ricerca.

La scheda **Preferiti** mostra tutte le tue stazioni salvate con prezzi in tempo reale. I prezzi si aggiornano automaticamente quando apri la scheda (rispettando la cache API di 5 minuti).

### Cosa viene salvato
Ogni preferito memorizza l'ID della stazione, i suoi dati completi (indirizzo, servizi, pagamenti accettati, ecc.) e i prezzi più recenti. In questo modo i preferiti funzionano **offline** — gli ultimi prezzi conosciuti sono mostrati anche senza connessione.

### Ordinamento
- Per prezzo (più economici prima, predefinito)
- Per distanza da te
- Alfabetico

### Azioni swipe

Su una scheda preferito:

- **Swipe a destra** — apri nella tua app di navigazione
- **Swipe a sinistra** — rimuovi dai preferiti (con snackbar di annulla)

### Layout split per orizzontale e tablet

Sui telefoni in verticale, Preferiti e Avvisi di prezzo vivono dietro uno switcher di schede in cima allo schermo. Sui **telefoni in orizzontale** e su **qualsiasi dispositivo più largo di 600 dp** (la maggior parte dei tablet), i due pannelli si renderizzano **affiancati** con un divisore verticale — preferiti a sinistra, avvisi a destra. Nessuno switcher di schede necessario.

Vale sia per i preferiti delle stazioni di carburante che per quelli della ricarica EV; il pannello destro resta sempre l'elenco degli avvisi.

### Sincronizzazione tra dispositivi

Se abiliti **TankSync** (vedi [Privacy, profili e sync](User-it-Privacy-Profiles-Sync)), i tuoi preferiti vengono replicati tra i dispositivi. La sincronizzazione è local-first: le modifiche locali vincono sempre in caso di conflitto. TankSync è **opt-in**; non viene caricato nulla finché non attivi il toggle.

## Avvisi di prezzo

Un avviso è una regola del tipo "avvisami quando E10 alla stazione X scende sotto €1,65/L". Puoi crearne uno da qualsiasi pagina di dettaglio stazione.

### Creare un avviso

1. Tocca **Imposta avviso** nel dettaglio stazione.
2. Scegli il **tipo carburante**.
3. Imposta il prezzo di **soglia**.
4. Opzionale: ore **attive tra** (ad es. solo giorni feriali 7–9).
5. Salva.

### Come vengono controllati gli avvisi

L'app esegue un task in background:

- Ogni **30 minuti** se il telefono è in carica
- Ogni **1 ora** altrimenti
- Solo quando il telefono ha una connessione di rete

Il task in background recupera i prezzi live di tutte le stazioni per cui hai avvisi, li confronta con la soglia e, se un prezzo scende sotto, lancia una **notifica locale**. Tocca la notifica per saltare al dettaglio stazione.

### Impatto sulla batteria

Il controllo è di pochi KB di traffico, gira in uno slot di background gestito dall'OS e rispetta la modalità Doze. Il costo batteria atteso è trascurabile (< 0,5 % al giorno).

### Smettere di ricevere avvisi

Apri **Impostazioni → Avvisi**, o fai swipe a sinistra sulla scheda dell'avviso per eliminarlo. Puoi anche mettere in pausa un avviso (toggle) senza eliminarlo.

### Note e suggerimenti

- **Gli avvisi non usano il GPS** — solo le coordinate in cache della stazione.
- Le soglie sono per **tipo carburante**. Una singola stazione può avere più avvisi (uno per E10, un altro per Diesel).
- Se hai disabilitato le notifiche a livello di sistema, il toggle in-app non si attiverà. Riattivale in **Impostazioni Android → App → Tankstellen → Notifiche**.

---

**Vedi anche:** [Trovare stazioni](User-it-Finding-Stations) · [Storico prezzi e previsioni](User-it-Price-History-And-Predictions)
**Prossimo:** [Pianificazione percorso →](User-it-Route-Planning)
