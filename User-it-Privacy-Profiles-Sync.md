# Privacy, dati e sincronizzazione

Le promesse di privacy di Sparkilo sono verificabili, e questa è la pagina in cui le verifichi.

---

## La privacy per impostazione predefinita

<img src="guide/privacy-dashboard-1.jpg" width="340" alt="Intestazione del cruscotto privacy: i tuoi dati ti appartengono, profilo, chiavi API, stato di sincronizzazione">

*Impostazioni → Privacy e dati → **Cruscotto privacy**. Tutto ciò che l'app detiene, in una schermata leggibile.*

Concretamente:

- **Nessun Google Play Services. Nessun Firebase. Nessun Google Analytics. Nessun identificatore pubblicitario.**
- **Nessun SDK di tracciamento di terzi** — il `pubspec.yaml` pubblico non ha dipendenze di analitica.
- **Nessun account richiesto.** L'app è pienamente funzionale senza.
- **Local-first.** Tutto resta sul telefono finché non attivi qualcosa.
- **Consenso prima del trattamento**, più una spiegazione in linguaggio chiaro *prima* di ogni richiesta di sistema.
- **Open source, MIT.** I test del progetto falliscono se l'informativa e il codice divergono.

### Cosa lascia davvero il telefono

| Dato | A chi | Quando | Evitabile? |
|---|---|---|---|
| Coordinate di ricerca o codice di regione | Il fornitore ufficiale del tuo paese | A ogni ricerca in tempo reale | Cercare per CAP anziché col GPS |
| Area di mappa + IP | Il proxy UE delle tessere dello sviluppatore, che recupera da OpenStreetMap | Uso della mappa | Disattivare il proxy — allora OpenStreetMap vede il tuo IP direttamente |
| Il tuo IP | logo.clearbit.com | Solo se attivi i loghi online | Lasciarlo spento (predefinito) |
| Tracce di crash depurate | Sentry | Solo con *Segnalazione errori* attiva | Spenta di default |
| Le tue righe sincronizzate | Il database TankSync che hai scelto | Solo con TankSync attivo | Spento di default |

**La tua identità non fa mai parte di una richiesta di prezzo**, e lo sviluppatore non gestisce alcun server che memorizzi le tue ricerche.

---

## Chi è il titolare del trattamento

Dipende interamente da come usi TankSync:

| Modalità | Titolare |
|---|---|
| **Senza TankSync** *(predefinito)* | **Solo tu.** Nulla risiede su un server gestito dallo sviluppatore |
| **Il tuo progetto Supabase** | **Tu** — lo sviluppatore non lo vede mai |
| **Il database di un gruppo** | **Il proprietario del gruppo** che gestisce quel progetto |
| **Sparkilo Community** | **Lo sviluppatore, Florian DITTGEN** ([fdittgen@gmail.com](mailto:fdittgen@gmail.com)); Supabase, Inc. è responsabile del trattamento; ospitato nell'UE (AWS eu-central-1, Francoforte) |

L'app indica il caso applicabile **prima** della connessione, e di nuovo nel cruscotto.

---

## Cosa è memorizzato sul telefono

<img src="guide/privacy-dashboard-2.jpg" width="340" alt="Dati su questo dispositivo: preferiti, note, profili di ricerca, voci in cache, chiave API, spazio stimato">

*Contatori, non rassicurazioni vaghe. « Mostra 5 righe vuote » apre le categorie attualmente vuote.*

Tutto risiede in **database Hive cifrati**; la chiave sta nell'Android Keystore / Portachiavi iOS.

| Contenitore | Contenuto |
|---|---|
| `settings` | Configurazione, paese, lingua, unità |
| `profiles` | I tuoi profili di ricerca |
| `favorites` | Stazioni salvate con tutti i loro dati |
| `cache` | Risposte API e itinerari in cache |
| `priceHistory` | I rilevamenti di prezzo locali a 30 giorni |
| `price_snapshots` | Istantanee per l'uso offline e il widget |
| `alerts` | Le tue regole di avviso |
| `service_reminders` | Promemoria di manutenzione |
| `obd2Baselines` | Riferimenti di consumo per veicolo |
| `obd2TripHistory` | Viaggi: percorso, velocità, sensori |
| `obd2_supported_pids` / `obd2_negotiated_protocol` | Cache delle capacità dell'adattatore |

Chiavi API, token GitHub e sessione TankSync vivono nella cassaforte hardware, non in Hive.

<img src="guide/privacy-dashboard-3.jpg" width="340" alt="Segue i contatori: avvisi, stazioni monitorate, itinerari, voci in cache, indicatori delle chiavi">

*Segue — incluso se un campo chiave sia compilato, senza mai mostrare la chiave.*

---

## Autorizzazioni

| Autorizzazione | Perché | Rifiutabile? |
|---|---|---|
| **Posizione** *(durante l'uso)* | Ricerca vicina, partenza itinerario, registrazione | Sì — usare un CAP |
| **Posizione** *(« Consenti sempre »)* | **Solo** la registrazione automatica OBD2, perché il percorso continui a schermo spento | Sì — avviare i viaggi a mano |
| **Ricerca + connessione Bluetooth** | Accoppiamento dell'adattatore | Sì — l'OBD2 è facoltativo |
| **Notifiche** | Avvisi di prezzo | Sì — gli avvisi non scatteranno |
| **Fotocamera** | OCR sul dispositivo di pompe, scontrini e QR | Sì — digitare a mano |
| **Internet** | Chiamate di prezzo e mappa | Necessaria |

Fino ad Android 11 il sistema richiede la **posizione** per qualsiasi scansione Bluetooth — regola di piattaforma, non una scelta di tracciamento. Ogni autorizzazione si revoca poi nelle impostazioni di sistema; la funzione corrispondente semplicemente si ferma.

---

## Consensi

<img src="guide/sync-and-account.jpg" width="340" alt="Sincronizzazione e account con la voce Consensi che spiega dove sono conservati i viaggi">

*I consensi sono elencati con la **data in cui li hai dati** e la **versione dell'informativa** che hai visto — la traccia di controllo richiesta dal GDPR.*

Ritirarne uno ferma immediatamente quel trattamento; i trattamenti precedenti restano leciti. I consensi di sincronizzazione cloud e dei viaggi stanno con gli altri, perché il quadro completo sia nello stesso posto.

---

## Utenti bloccati

<img src="guide/privacy-dashboard-4.jpg" width="340" alt="Sezione utenti bloccati e blocco di sincronizzazione cloud con l'interruttore dei profili appresi">

*I contenuti condivisi da un account bloccato sono nascosti su questo dispositivo. Il blocco è locale — non segnala l'account.*

---

## TankSync (sincronizzazione cloud facoltativa)

Su attivazione. Disattivato significa che nulla è memorizzato su alcun server, da nessuna parte.

### Tre forme di distribuzione

1. **Sparkilo Community** — il database condiviso gestito dallo sviluppatore (Supabase, UE/Francoforte). Il tuo account è un UUID casuale; puoi collegare un'e-mail per raggiungerlo da un altro dispositivo. Le segnalazioni della comunità e le valutazioni condivise pubblicamente sono leggibili da ogni utente connesso.
2. **Il tuo progetto Supabase** — schema SQL ed Edge Function sono nel repository. Sei tu il titolare e mantieni la piena proprietà.
3. **Il database di un gruppo** — collegati al progetto di familiari o amici. Quella persona è il titolare.

### Configurazione

**Impostazioni → Sincronizzazione e account → Attiva.** Per Community, scansiona il QR del wiki o incolla URL e chiave anon; per un progetto proprio o di gruppo, incolla URL del progetto e chiave anon. Entrambi stanno nella cassaforte hardware, e gli endpoint in HTTP semplice sono rifiutati.

> **Auto-ospitanti:** dopo un aggiornamento la schermata può avvisare che lo **schema è obsoleto**. Riesegui il SQL di installazione proposto — altrimenti la sincronizzazione delle nuove tabelle fallisce **in silenzio**, che è ben peggio di un errore visibile.

### Cosa si sincronizza

Preferiti · avvisi di prezzo · stazioni ignorate · valutazioni (con indicatore di privacy per valutazione: locale / privata sincronizzata / condivisa pubblicamente) · itinerari · veicoli compresi VIN e identificativo dell'adattatore · rifornimenti e registri di ricarica · riferimenti di consumo · segnalazioni di comunità e di contenuto che invii.

**I viaggi sono a parte.** La loro sincronizzazione resta facoltativa *anche dopo* aver attivato TankSync. Una volta attivata, si sincronizzano solo i viaggi futuri finché non tocchi anche **Recupera**. Sul server i riepiloghi restano fino alla cancellazione; i campioni GPS dettagliati sono eliminati dopo 90 giorni.

Ogni tabella è protetta da sicurezza a livello di riga: un account può leggere o eliminare solo le proprie righe. Le valutazioni condivise e le segnalazioni della comunità sono le uniche righe visibili agli altri utenti connessi.

### Conflitti

**Il locale vince sempre.** La sincronizzazione aggiunge e aggiorna, ma non elimina mai in silenzio — solo la tua eliminazione esplicita provoca una cancellazione sul server, che si propaga poi agli altri tuoi dispositivi.

---

## Esportazione, backup ed eliminazione

<img src="guide/privacy-dashboard-5.jpg" width="340" alt="Esporta tutti i dati in ZIP, JSON, CSV, salva il registro errori ed elimina tutto">

*Quattro esportazioni e un pulsante rosso irreversibile, nello stesso posto.*

| Azione | Cosa ottieni |
|---|---|
| **Esporta tutti i miei dati (ZIP)** | Un JSON leggibile da macchina per categoria — preferiti, avvisi, profili, itinerari, storico prezzi, veicoli, rifornimenti, viaggi con campioni GPS e un GPX per viaggio, riferimenti, promemoria, registri di ricarica e la tua traccia di consenso — più ogni tabella server se TankSync è collegato |
| **Esporta in JSON / CSV** | Lo stesso contenuto in un file piatto |
| **Salva il registro errori** | Tracce depurate — senza e-mail, coordinate, chiavi o token — scritte nei Download per una segnalazione. Nulla viene mai inviato automaticamente |
| **Elimina tutto** | Ripulisce il dispositivo e riporta l'app allo stato di primo avvio. Irreversibile |

Tutte le esportazioni finiscono nella cartella **Download pubblica**, perché qualsiasi gestore di file le trovi; un messaggio conferma il nome del file.

Per un'istantanea ripristinabile invece di un'esportazione di dati, usa **Impostazioni → Backup e ripristino** — vedi [Riferimento impostazioni](User-it-Settings-Reference#backup-e-ripristino).

---

## I tuoi diritti secondo il GDPR

Ogni diritto degli articoli 15–22 ha un pulsante. Nessuna richiesta di assistenza necessaria.

- **Accesso** — il cruscotto elenca ogni categoria sul dispositivo e, se collegato, ogni riga del tuo database TankSync.
- **Portabilità** — *Esporta tutti i miei dati*.
- **Rettifica** — modifica qualsiasi voce sul posto; la modifica si sincronizza se TankSync è attivo.
- **Cancellazione**
  - *Dispositivo:* **Elimina tutto**.
  - *Server:* **Sincronizzazione e account → Trasparenza dei dati → Elimina account** cancella ogni riga di tua proprietà **in una transazione** — preferiti, avvisi, stazioni ignorate, segnalazioni di prezzo e contenuto, veicoli, rifornimenti, itinerari, riferimenti, valutazioni, viaggi, condivisioni di viaggio date e ricevute, impostazioni di sincronizzazione, tracce di cancellazione e la tua riga utente — poi l'identità dell'account stessa, e-mail collegata compresa. Se una tabella non è stata cancellata, l'app **ti dice quale** invece di proclamare il successo.
  - *Singoli elementi:* tutto è eliminabile singolarmente; **Dimentica tutti i viaggi sincronizzati** ripulisce solo le righe dei viaggi.
- **Revoca del consenso** — Impostazioni → Privacy e dati; il trattamento cessa subito.
- **Limitazione / opposizione** — disattiva TankSync, la sincronizzazione dei viaggi, il proxy delle tessere o la diagnostica; revoca le autorizzazioni nelle impostazioni di sistema.
- **Reclamo** — a un'autorità di controllo, in particolare quella della tua residenza, del luogo di lavoro o della presunta violazione. Lo sviluppatore gradirebbe poter rimediare prima: [fdittgen@gmail.com](mailto:fdittgen@gmail.com).

Se non riesci più ad aprire l'app, chiedi la cancellazione via e-mail dall'indirizzo collegato all'account. **Un account anonimo mai collegato a un'e-mail non può essere identificato da nessuno — sviluppatore incluso — senza il dispositivo che l'ha creato.** È il prezzo di non chiederti di registrarti.

Testo integrale: **[Informativa sulla privacy v3, 29 agosto 2026](https://fdittgen-png.github.io/tankstellen/privacy-policy/)**, disponibile in tutte le 23 lingue dell'app. L'app ricorda a quale versione hai acconsentito e la ripropone a ogni modifica.

---

<details>
<summary>Vista d'insieme — cruscotto privacy, pagina intera</summary>

<img src="guide/full/privacy-dashboard.jpg" width="420" alt="Cruscotto privacy completo assemblato da cinque catture">

</details>

---

**Vedi anche:** [Riferimento impostazioni](User-it-Settings-Reference) · [Come funziona Sparkilo → Dove vivono i tuoi dati](User-it-How-It-Works#dove-vivono-i-tuoi-dati)
**Avanti:** [Risoluzione problemi e FAQ →](User-it-Troubleshooting-FAQ)
