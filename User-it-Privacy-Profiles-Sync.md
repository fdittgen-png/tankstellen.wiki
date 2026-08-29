# Privacy, profili e sincronizzazione

## Privacy per impostazione predefinita

Sparkilo è privacy-first e costruita **local-first**. In concreto significa:

- **Niente Google Play Services.** Niente Firebase. Niente Google Analytics. Nessun identificatore pubblicitario.
- **Nessun SDK di tracciamento di terze parti.** Controlla `pubspec.yaml` nel sorgente — zero dipendenze di analytics.
- **Nessun account richiesto.** L'app funziona completamente senza registrazione.
- **Local-first.** Tutto ciò che l'app sa di te resta sul tuo telefono. Escono solo i dati di cui una ricerca o una mappa ha bisogno, più ciò che attivi esplicitamente:
  - **La ricerca** invia le tue coordinate di ricerca (o la regione) alla fonte ufficiale dei prezzi del paese in cui ti trovi — mai la tua identità. Non vengono memorizzate su alcun server gestito dallo sviluppatore.
  - **La mappa** carica le tile tramite un **proxy tile** gestito dallo sviluppatore (Supabase, ospitato nell'UE). Il proxy riceve l'area visualizzata e il tuo indirizzo IP, recupera le tile da OpenStreetMap e non conserva nulla oltre i normali log del server (7 giorni). Disattivalo in **Impostazioni → Privacy** (la build F-Droid non lo usa mai): le tile arrivano allora direttamente da tile.openstreetmap.org.
  - **I loghi dei marchi** sono inclusi nell'app. Il caricamento da internet (logo.clearbit.com, che vedrebbe il tuo indirizzo IP) è **disattivato** finché non lo abiliti in **Impostazioni → Privacy**.
  - **La diagnostica** è **opt-in**. Crash report e tracce di performance vanno a Sentry solo se attivi l'interruttore *Segnalazione errori*; le tracce vengono prima ripulite da email, coordinate e token.
  - **TankSync** (sincronizzazione cloud) è opt-in — vedi sotto.
- **Consenso GDPR al primo avvio**, più una spiegazione in linguaggio semplice **prima** della richiesta di sistema per fotocamera, Bluetooth e notifiche.
- **Open source.** Licenza MIT. Verifica tu stesso ogni affermazione — i test dell'app falliscono se la privacy policy e il codice divergono.

## Chi è responsabile (titolare del trattamento GDPR)

Chi sia il "titolare del trattamento" dei tuoi dati ai sensi del GDPR dipende da come usi TankSync:

| Modalità | Titolare del trattamento |
|---|---|
| **Senza TankSync** (predefinito) | **Solo tu.** Nulla è memorizzato su server gestiti dallo sviluppatore. |
| **Database privato** | **Tu** — colleghi il tuo progetto Supabase; lo sviluppatore non vede mai quei dati. |
| **Unisciti a un gruppo** | **Il proprietario del gruppo** — la persona (famiglia, amici) che gestisce il progetto Supabase condiviso a cui ti unisci. |
| **Sparkilo Community** | **Lo sviluppatore, Florian DITTGEN** ([fdittgen@gmail.com](mailto:fdittgen@gmail.com)). Supabase, Inc. è il responsabile del trattamento; il database è ospitato nell'UE (AWS eu-central-1, Francoforte). |

L'app ti dice quale caso si applica prima della connessione e lo mostra di nuovo in **Impostazioni → Dashboard Privacy**.

## Quali dati sono sul tuo telefono

Tutto ciò che l'app usa è memorizzato localmente in database Hive crittografati (la chiave vive nel Keystore Android / nella Keychain iOS):

| Box | Contenuti | Crittografato? |
|---|---|---|
| `settings` | Configurazione app, paese, lingua, unità | Sì (AES) |
| `profiles` | I tuoi profili di ricerca | Sì |
| `favorites` | Stazioni salvate + i loro dati | Sì |
| `cache` | Risposte API in cache, itinerari | Sì |
| `priceHistory` | Record di prezzo locali a 30 giorni | Sì |
| `price_snapshots` | Snapshot dei prezzi in cache per l'offline e il widget | Sì |
| `alerts` | Le tue regole di avviso prezzo | Sì |
| `service_reminders` | I tuoi promemoria di manutenzione | Sì |
| `obd2Baselines` | Baseline di consumo per veicolo | Sì (AES) |
| `obd2TripHistory` | Log dei viaggi OBD2 + GPS (percorso, velocità, sensori) | Sì (AES) |
| `obd2_supported_pids` | Quali dati OBD2 risponde la tua auto (cache adattatore) | Sì |
| `obd2_negotiated_protocol` | Il protocollo OBD2 negoziato con il tuo adattatore | Sì |

Le API key (Germania, OpenChargeMap, Supabase), il tuo token GitHub e la sessione TankSync sono salvati nel Keystore Android (hardware-backed) o nella Keychain iOS, non in Hive.

## Permessi spiegati

| Permesso | Perché | Posso rifiutare? |
|---|---|---|
| **Posizione** (durante l'uso) | Ricerca nei dintorni, partenza percorso, registrazione tragitti | Sì — usa il codice postale |
| **Posizione** (in background, "Consenti sempre") | Solo per la **registrazione automatica** OBD2, concessa separatamente per veicolo, così il percorso continua a essere registrato a schermo spento | Sì — avvia i tragitti manualmente |
| **Bluetooth Scan + Connect** | Associazione adattatore OBD2 | Sì — OBD2 è opzionale |
| **Notifiche** | Avvisi di prezzo | Sì — gli avvisi non si attiveranno |
| **Fotocamera** | OCR di display pompa / scontrino (sul dispositivo) | Sì — digita manualmente |
| **Internet** | Chiamate API per i prezzi | Richiesto |

Prima della richiesta di sistema per **fotocamera**, **Bluetooth** e **notifiche**, l'app mostra una propria breve spiegazione: perché ha bisogno del permesso e cosa succede se rifiuti — la decisione spetta sempre a te nella finestra di sistema. Puoi revocare qualsiasi permesso in seguito nelle impostazioni del dispositivo; la funzione corrispondente semplicemente si ferma.

## Profili

Un **profilo** è un pacchetto di preferenze: paese, tipo carburante predefinito, raggio, schermata iniziale, unità, servizi preferiti, veicolo, raggio di avvicinamento. Usa i profili se cambi contesto spesso:

- "Casa" — Germania, E10, raggio 10 km, preferiti come schermata iniziale
- "Tragitto lavoro" — Francia, Diesel, raggio 25 km, più economici come schermata iniziale
- "Vacanza" — Spagna, E10, schermata iniziale mappa, filtro Apple Pay attivo

Cambia profilo da **Impostazioni → Profili** o tramite il chip profilo in alto a destra.

Hai sempre almeno un profilo — l'app ne crea uno predefinito al primo avvio.

I profili portano anche le preferenze dell'**overlay di avvicinamento** (raggio in km + più vicina vs più economica nel raggio). Vedi [Consumi e OBD2 → Overlay di avvicinamento](User-it-Consumption-And-OBD2#overlay-di-avvicinamento).

## Dashboard Privacy

**Impostazioni → Dashboard Privacy** è l'unico posto dove vedi tutto ciò che l'app conserva su di te — ogni categoria salvata sul dispositivo e, se TankSync è connesso, ogni riga del tuo database TankSync — e dove vivono esportazione, eliminazione e le superfici di diagnostica.

### Salva error log

Il pulsante dell'error-log è etichettato **Salva** (prima diceva "Copia"). Quando lo tocchi, l'app scrive le tracce di errore recenti — ripulite, senza email, senza coordinate GPS, senza API key o token — in un singolo file nella tua cartella pubblica **Download** tramite il foglio di sistema condividi / salva. Da lì puoi allegarlo a un'issue GitHub quando segnali un bug. Nulla viene caricato automaticamente.

Un fallback su clipboard viene usato sulle piattaforme dove il salvataggio fallisce, così l'azione non resta mai silenziosamente senza effetto.

### Prova overlay di avvicinamento

Un pulsante etichettato **Prova overlay di avvicinamento** spinge uno stato sintetico in-radius per **30 secondi**. Se un tragitto è in registrazione (o ne avvii uno), il riquadro PiP passa al layout prezzo per quella stazione di test, ti lascia verificare che si renderizzi e si pulisce automaticamente.

Usalo per confermare che l'overlay di avvicinamento funzioni sul tuo dispositivo — senza dover passare davvero davanti a una stazione reale per testarlo.

### Le esportazioni vanno in Download

Oltre al pulsante Salva, tutte le esportazioni di dati (lo ZIP di esportazione completo, il CSV dello storico prezzi, il GPX dei tragitti) scrivono nella cartella Download pubblica così qualsiasi file manager può recuperarli. Lo snackbar a schermo conferma il salvataggio e mostra il nome del file.

## TankSync (sync cloud opzionale)

TankSync è un backend Supabase **opzionale** che replica dati selezionati tra i tuoi dispositivi. È **opt-in**. Disabilitato = nulla viene memorizzato su alcun server. L'intera UI è tradotta in tutti i 23 locali supportati.

### Tre modi per usarlo

1. **Sparkilo Community** — il database condiviso gestito dallo sviluppatore (Supabase, UE / Francoforte). Autenticazione anonima: il tuo account è un UUID casuale; puoi facoltativamente collegare un indirizzo email per ritrovare l'account da un altro dispositivo. Le segnalazioni di prezzo della community e le valutazioni condivise pubblicamente sono leggibili da ogni utente connesso.
2. **Database privato** — distribuisci il tuo progetto Supabase (schema SQL + Edge Functions sono nel repo). Sei tu il titolare e mantieni la **piena proprietà dei dati**; lo sviluppatore non li vede mai.
3. **Unisciti a un gruppo** — collega il progetto Supabase di una persona che conosci (famiglia, amici). Quella persona è il titolare del database condiviso.

### Setup

**Impostazioni → TankSync → Abilita**. Poi:

- **Sparkilo Community:** scansiona il QR code dalla wiki o incolla URL + anon key manualmente.
- **Database privato / gruppo:** incolla URL del progetto + anon key.

L'anon key e la sessione sono salvate nel Keystore Android / nella Keychain iOS. Gli endpoint HTTP non cifrati vengono rifiutati.

### Cosa viene sincronizzato

- Preferiti (stazioni)
- Avvisi di prezzo
- Stazioni ignorate
- Valutazioni (con flag privacy per valutazione: locale / privata-sincronizzata / condivisa pubblicamente)
- Itinerari
- Veicoli — incluso il VIN e l'identificativo dell'adattatore OBD2
- Rifornimenti (data, stazione, litri, costo, chilometraggio) e log di ricarica
- Baseline di consumo OBD2
- **Tragitti** — viaggi OBD2 + GPS **con i loro campioni GPS**. **La sincronizzazione dei tragitti è opt-in anche dopo aver abilitato TankSync** — attiva il toggle in **Impostazioni → TankSync → Sincronizza tragitti** se vuoi che siano replicati. Disattivato per impostazione predefinita; se lo attivi più tardi, solo i viaggi futuri si sincronizzano finché non tocchi anche **Backfill**. Il server conserva i riepiloghi dei viaggi finché non li elimini; i campioni GPS dettagliati vengono eliminati 90 giorni dopo il viaggio.
- Segnalazioni di prezzo della community e segnalazioni di contenuto che invii (memorizzate sotto il tuo ID pseudonimo)

Ogni tabella è protetta da row-level security: un account può leggere o eliminare solo le proprie righe. Le valutazioni condivise e le segnalazioni di prezzo della community sono le uniche righe visibili agli altri utenti connessi.

### Risoluzione conflitti

**Il locale vince sempre.** Se modifichi un preferito su due telefoni simultaneamente, l'ultima scrittura su ogni telefono è canonica per quel telefono. La sincronizzazione aggiunge/modifica ma non cancella mai silenziosamente — solo la tua azione esplicita di eliminazione attiva una eliminazione server, e le eliminazioni si propagano agli altri tuoi dispositivi.

## Esportazione ed eliminazione dei dati

**Impostazioni → Dashboard Privacy**:

- **Esporta tutti i miei dati** → un unico ZIP con un JSON leggibile da macchina per categoria — preferiti, avvisi, profili, itinerari, storico prezzi, veicoli, rifornimenti, viaggi con i loro campioni GPS più un GPX per viaggio, baseline, promemoria di manutenzione, log di ricarica e il tuo registro dei consensi — più un'esportazione JSON di ogni tabella server se TankSync è connesso. Salvato in Download.
- **Esporta storico prezzi** → CSV salvato in Download.
- **Elimina tutti i dati** → cancella **tutto** sul dispositivo — profili, preferiti, avvisi, storico prezzi, prezzi in cache, veicoli, rifornimenti, viaggi registrati e i loro campioni GPS, baseline OBD2 e cache dell'adattatore, promemoria di manutenzione, traguardi, tracce di errore, API key, token e i dati del widget della home — e riporta l'app allo stato del primo avvio. Irreversibile.

## I tuoi diritti sotto il GDPR

Ogni diritto degli articoli 15–22 GDPR ha un pulsante nell'app — nessuna richiesta al supporto necessaria:

- **Accesso** — **Impostazioni → Dashboard Privacy** mostra ogni categoria salvata sul dispositivo e, se connesso, ogni riga del tuo database TankSync.
- **Esportazione (portabilità)** — **Dashboard Privacy → Esporta tutti i miei dati** (lo ZIP descritto sopra).
- **Rettifica** — modifica qualsiasi voce direttamente nell'app; la modifica si sincronizza se TankSync è attivo.
- **Cancellazione**
  - *Sul dispositivo:* **Dashboard Privacy → Elimina tutti i dati** (vedi sopra).
  - *Sul server:* **TankSync → Trasparenza dati → Elimina account** cancella ogni riga che ti appartiene in **un'unica transazione** — preferiti, avvisi, stazioni ignorate, segnalazioni di prezzo, segnalazioni di contenuto, veicoli, rifornimenti, itinerari, baseline, valutazioni, viaggi, condivisioni di viaggio date o ricevute, ping dei tempi di attesa, impostazioni di sync, registri di eliminazione e la tua riga utente — poi elimina l'identità dell'account stessa, incluso qualsiasi indirizzo email collegato. Se una tabella non può essere cancellata, l'app ti dice **quale** invece di dichiarare il successo. Non può essere annullato.
  - *Elementi singoli:* ogni preferito, avviso, veicolo, rifornimento, tragitto, segnalazione di prezzo e di contenuto può essere eliminato singolarmente; **Dimentica tutti i tragitti sincronizzati** ripulisce solo le righe dei tragitti lasciando intatto il resto.
- **Revoca del consenso** — **Impostazioni → Privacy e dati** elenca ogni consenso che hai dato (posizione, TankSync, sync tragitti, diagnostica, decodifica VIN online, …) con la data e la versione della policy che hai visto. Disattivane uno e l'app interrompe immediatamente il trattamento corrispondente; il trattamento precedente resta lecito.
- **Limitazione / opposizione** — disattiva TankSync, la sync dei tragitti, il proxy tile o la diagnostica nelle Impostazioni; revoca il permesso di posizione, Bluetooth, fotocamera o notifiche nelle impostazioni del dispositivo.
- **Reclamo** — puoi presentare reclamo a un'autorità di controllo, in particolare nello Stato membro UE della tua residenza abituale, del tuo luogo di lavoro o del luogo della presunta violazione. Lo sviluppatore apprezzerebbe la possibilità di affrontare prima la tua preoccupazione: [fdittgen@gmail.com](mailto:fdittgen@gmail.com).

Se non riesci più ad accedere all'app, richiedi la cancellazione via email dall'indirizzo collegato al tuo account. Un account anonimo mai collegato a un'email non può essere identificato da nessuno — sviluppatore incluso — senza il dispositivo su cui è stato creato.

Il testo completo è la **[Privacy policy v3, 29 agosto 2026](https://fdittgen-png.github.io/tankstellen/privacy-policy/it/)** (in italiano; [originale inglese](https://fdittgen-png.github.io/tankstellen/privacy-policy/) e tutte le 23 lingue dell'app). L'app registra la versione a cui hai acconsentito e mostra di nuovo la policy quando cambia.

---

**Vedi anche:** [Primi passi](User-it-Getting-Started) (consenso GDPR al primo avvio) · [Consumi e OBD2](User-it-Consumption-And-OBD2) (overlay di avvicinamento)
**Prossimo:** [Risoluzione problemi e FAQ →](User-it-Troubleshooting-FAQ)
