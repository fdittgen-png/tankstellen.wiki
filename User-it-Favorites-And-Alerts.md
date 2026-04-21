# Preferiti e avvisi di prezzo

## Preferiti

Aggiungi una stazione ai preferiti toccando l'icona ★ sulla schermata di dettaglio o su una scheda dei risultati.

La scheda **Preferiti** mostra tutte le tue stazioni salvate con prezzi aggiornati. I prezzi si aggiornano automaticamente quando apri la scheda (rispettando la cache API di 5 minuti).

### Cosa viene salvato
Ogni preferito memorizza l'ID della stazione, i suoi dati completi (indirizzo, servizi, metodi di pagamento, ecc.) e i prezzi più recenti. In questo modo i preferiti funzionano **offline** — gli ultimi prezzi noti vengono mostrati anche senza connessione di rete.

### Ordinamento
- Per prezzo (più economico prima, predefinito)
- Per distanza da te
- Alfabetico

### Azioni swipe

Su una scheda dei preferiti:

- **Scorri a destra** — apri nella tua app di navigazione
- **Scorri a sinistra** — rimuovi dai preferiti (con snackbar di annullamento)

### Sincronizzazione multi-dispositivo

Se abiliti **TankSync** (vedi [Privacy, profili e sincronizzazione](User-it-Privacy-Profiles-Sync)), i tuoi preferiti vengono replicati tra i dispositivi. La sincronizzazione è local-first: le modifiche locali vincono sempre in caso di conflitto.

## Avvisi di prezzo

Un avviso è una regola tipo "avvisami quando l'E10 della stazione X scende sotto €1,65/L". Puoi crearne uno da qualsiasi pagina di dettaglio stazione.

### Creare un avviso

1. Tocca **Imposta avviso** nel dettaglio stazione.
2. Scegli il **tipo di carburante**.
3. Imposta il prezzo di **soglia**.
4. Facoltativo: **attivo tra** orari (ad es. solo nei giorni feriali 7-9).
5. Salva.

### Come vengono controllati gli avvisi

L'app esegue un'attività in background:

- Ogni **30 minuti** se il telefono è in carica
- Ogni **1 ora** altrimenti
- Solo quando il telefono ha una connessione di rete

L'attività in background recupera i prezzi live di tutte le stazioni su cui hai avvisi, confronta ciascuno con la soglia e, se un prezzo scende sotto, invia una **notifica locale**. Tocca la notifica per aprire il dettaglio stazione.

### Impatto sulla batteria

Il controllo comporta pochi KB di traffico di rete, viene eseguito in uno slot di background gestito dal sistema operativo e rispetta la modalità Doze. Il costo previsto della batteria è trascurabile (< 0,5% al giorno).

### Smettere di ricevere avvisi

Apri **Impostazioni → Avvisi**, o scorri a sinistra sulla scheda dell'avviso per eliminarlo. Puoi anche mettere in pausa un avviso (toggle) senza eliminarlo.

### Note e consigli

- **Gli avvisi non usano il GPS** — solo le coordinate della stazione in cache.
- Le soglie sono per **tipo di carburante**. Una singola stazione può avere più avvisi (uno per E10, un altro per Diesel).
- Se hai disabilitato le notifiche a livello di sistema, il toggle in-app non si attiverà. Riattivale in **Impostazioni Android → App → Tankstellen → Notifiche**.

---

**Avanti:** [Pianificazione percorso →](User-it-Route-Planning)
