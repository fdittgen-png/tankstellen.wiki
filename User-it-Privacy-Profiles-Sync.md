# Privacy, profili e sincronizzazione

## Privacy per impostazione predefinita

Tankstellen è privacy-first. In concreto:

- **Niente Google Play Services.** Niente Firebase. Niente Google Analytics.
- **Niente SDK di tracciamento di terze parti.** Controlla `pubspec.yaml` nel sorgente — zero dipendenze di analytics.
- **Nessun account richiesto.** L'app funziona completamente senza registrazione.
- **Nessuna raccolta dati.** Nulla lascia il tuo telefono a meno che tu non abiliti esplicitamente la sincronizzazione o tocchi "Segnala problema".
- **Open source.** Licenza MIT. Verifica tu stesso l'affermazione sulla privacy.

## Quali dati sono sul tuo telefono

Tutto ciò che l'app usa è memorizzato localmente in database Hive crittografati:

| Box | Contenuti | Crittografato? |
|---|---|---|
| `settings` | Configurazione app, paese, lingua, unità | Sì (AES) |
| `profiles` | I tuoi profili di ricerca | Sì |
| `favorites` | Stazioni salvate + loro dati | Sì |
| `cache` | Risposte API in cache, itinerari | Sì |
| `priceHistory` | Record locali dei prezzi a 30 giorni | Sì |
| `alerts` | Le tue regole di avviso prezzo | Sì |
| `obd2Baselines` | Basi di consumo per veicolo | No (non PII) |
| `obd2TripHistory` | Log dei viaggi OBD2 | No (non PII) |

Le chiavi API (Germania, OpenChargeMap, Supabase) sono memorizzate nell'Android Keystore (supporto hardware), non in Hive.

## Permessi spiegati

| Permesso | Perché | Posso rifiutare? |
|---|---|---|
| **Localizzazione** (durante l'uso) | Ricerca nelle vicinanze, partenza percorso | Sì — usa invece il codice postale |
| **Bluetooth Scan + Connect** | Abbinamento adattatore OBD2 | Sì — OBD2 è opzionale |
| **Notifiche** | Avvisi di prezzo | Sì — gli avvisi non si attiveranno |
| **Fotocamera** | Scansione OCR del display pompa | Sì — digita manualmente |
| **Internet** | Chiamate API per i prezzi | Richiesto |

L'app **non** richiede mai la localizzazione in background.

## Profili

Un **profilo** è un pacchetto di preferenze: paese, tipo di carburante predefinito, raggio, schermata iniziale, unità, servizi preferiti, veicolo. Usa i profili se cambi contesto spesso:

- "Casa" — Germania, E10, raggio 10 km, preferiti come schermata iniziale
- "Pendolarismo" — Francia, Diesel, raggio 25 km, più economica come schermata iniziale
- "Vacanza" — Spagna, E95, mappa come schermata iniziale, filtro Apple Pay attivo

Cambia profilo da **Impostazioni → Profili** o tramite il chip profilo in alto a destra.

Hai sempre almeno un profilo — l'app ne crea uno predefinito al primo avvio.

## TankSync (sincronizzazione cloud opzionale)

TankSync è un backend Supabase **opzionale** che replica i tuoi preferiti, avvisi, stazioni ignorate e valutazioni tra i dispositivi. È opt-in. Disattivato = nulla lascia il tuo telefono.

### Due modi per usarlo

1. **Istanza della community** — un progetto Supabase condiviso mantenuto dalla community. Autenticazione anonima. Configurazione semplice.
2. **Self-hosted** — esegui il deploy della tua istanza Supabase (lo schema SQL + le Edge Functions sono nel repo). Mantieni la **piena proprietà dei dati** e non c'è nessuna terza parte.

### Configurazione

**Impostazioni → TankSync → Abilita**. Poi:

- **Community:** scansiona il QR code dalla wiki o incolla URL + anon key manualmente.
- **Self-hosted:** incolla URL del tuo progetto + anon key.

L'anon key viene memorizzata nell'Android Keystore.

### Cosa viene sincronizzato

- Preferiti (stazioni)
- Avvisi di prezzo
- Stazioni ignorate
- Valutazioni (con flag di privacy per valutazione: locale / privata-sincronizzata / condivisa pubblicamente)

### Risoluzione conflitti

**Il locale vince sempre.** Se modifichi un preferito su due telefoni contemporaneamente, l'ultima scrittura su ciascun telefono è canonica per quel telefono. La sincronizzazione aggiunge/modifica ma non elimina mai silenziosamente — solo la tua azione esplicita di eliminazione scatena una cancellazione sul server.

## Esportazione e reset dei dati

**Impostazioni → Dati**:

- **Esporta tutti i dati** → singolo JSON archiviabile
- **Esporta storico prezzi** → CSV
- **Reset app** → cancella ogni box locale e lo storage sicuro. Irreversibile.

## Diritti secondo il GDPR

Poiché per impostazione predefinita nessun dato personale lascia l'app, il diritto all'oblio GDPR è soddisfatto disinstallando o tramite **Reset app**. Se usi TankSync, vai su **Impostazioni → TankSync → Elimina account** per cancellare i dati lato server prima di disinstallare.

Consulta [PRIVACY.md](https://github.com/fdittgen-png/tankstellen/blob/master/PRIVACY.md) per la policy privacy completa.

---

**Avanti:** [Risoluzione problemi e FAQ →](User-it-Troubleshooting-FAQ)
