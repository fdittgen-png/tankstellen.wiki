# Risoluzione problemi e FAQ

## "Nessun prezzo trovato"

1. **Controlla il tuo paese.** Impostazioni → Paese. Un profilo salvato per la Germania chiamerà l'API tedesca; se stai viaggiando in Francia, cambia paese.
2. **Controlla la connettività.** Offline → niente prezzi live. L'app ripiega sugli ultimi prezzi noti in cache (segnati come obsoleti in rosso).
3. **Interruzione API del paese.** Le API governative a volte vanno giù. Riprova tra qualche minuto. Controlla [downdetector](https://downdetector.com) o la pagina [GitHub Issues](https://github.com/fdittgen-png/tankstellen/issues).
4. **Cache obsoleta.** Pull-to-refresh o tocca il pulsante di aggiornamento. L'app riproverà l'API.

## Germania: "Chiave API mancante" o "Chiave API non valida"

- Ti serve una chiave API **gratuita** da [creativecommons.tankerkoenig.de](https://creativecommons.tankerkoenig.de/).
- Il formato della chiave è un UUID: `00000000-0000-0000-0000-000000000002`.
- Incollala in **Impostazioni → Chiavi API → Germania**.
- Se continua a fallire, la chiave potrebbe essere stata limitata da un uso intenso. Il servizio applica limiti per chiave — non condividere le chiavi pubblicamente.

## La localizzazione è "sconosciuta" o il GPS non si aggancia mai

- Apri Impostazioni Android → Localizzazione → attiva. Concedi all'app il permesso **Durante l'uso**.
- Sei al chiuso? Il GPS non si aggancia al chiuso. Esci all'aperto o usa la ricerca per codice postale.
- Se l'app dice *"Solo localizzazione approssimata"* — abilita la localizzazione precisa nelle impostazioni di sistema.

## Il routing è lento o fallisce

- Il servizio di routing (OSRM) è pubblico e a volte lento.
- Riprova. L'app memorizza la polilinea in cache quindi il secondo tentativo è solitamente istantaneo.
- Se vedi timeout costanti, apri una issue con l'inizio/fine del percorso usato.

## L'adattatore OBD2 non si connette

**Nulla trovato durante la scansione:**

- L'accensione dell'auto deve essere **on** (accessorio o run, non off). Motore acceso va bene.
- Il LED dell'adattatore deve essere acceso e fisso (blu per la maggior parte dei modelli). Se lampeggia o è spento, reinseriscilo.
- Il Bluetooth deve essere abilitato sul telefono.
- Android 12+: hai concesso **Bluetooth Scan** e **Bluetooth Connect**? Apri Impostazioni Android → App → Tankstellen → Permessi.
- Android 11-: l'app ha bisogno del permesso **Localizzazione** per enumerare i dispositivi BLE (una stranezza del sistema operativo — l'app non registra mai la tua posizione per questo).

**Adattatore visibile ma la connessione fallisce:**

- Errore *"Non risponde"* — clone economico. Attendi 30 s, riprova. Prova ad avviare completamente il motore brevemente.
- Errore *"Init protocollo fallita"* — chip ELM327 contraffatto. Prova un modello di adattatore diverso; vLinker FS è un'opzione economica affidabile.
- Errore *"Permesso negato"* — riconcedi nelle impostazioni di sistema; alcuni Android dimenticano i permessi Bluetooth dopo il riavvio.

**Si connette ma il contachilometri legge 0 o valori errati:**

- La tua auto potrebbe non esporre il PID A6. L'app riprova con PID 31 e Mode 22 del costruttore (basato sul VIN).
- Alcune auto europee più vecchie (pre-2008) non espongono affatto il contachilometri via OBD2. Dovrai digitarlo.

## Le notifiche non si attivano per gli avvisi di prezzo

- Notifiche di sistema abilitate? Impostazioni Android → App → Tankstellen → Notifiche → **Consenti**.
- Telefono in ultra-risparmio energetico? Il risparmio energetico aggressivo di Android uccide WorkManager. Metti l'app nella whitelist: Impostazioni → Batteria → *non limitata*.
- Il telefono era offline all'orario di controllo programmato. Il controllo viene eseguito alla successiva finestra di rete.
- Il prezzo non è ancora effettivamente sceso sotto la soglia.

## Il widget della schermata iniziale non si aggiorna

- Android limita gli aggiornamenti dei widget a una volta ogni 30 minuti minimo. È una policy di sistema.
- Il widget usa la stessa cache dell'app. Apri l'app e fai pull-to-refresh per forzare un aggiornamento.

## L'app si blocca all'avvio

- Controlla **Impostazioni → Svuota cache** (tramite le impostazioni di sistema Android).
- Se il crash persiste, apri una issue con: versione Android, modello telefono, versione app (da Impostazioni → Informazioni) e l'ultimo report di crash (l'app offre **Segnala** al prossimo avvio).

## Come faccio il backup dei dati?

**Impostazioni → Dati → Esporta tutti i dati** → file JSON. Conservalo al sicuro. Alla reinstallazione, *Importa* dalla stessa schermata.

Gli utenti TankSync non devono farlo — i dati risiedono sulla tua istanza Supabase.

## La mappa mostra tasselli grigi / vuoti

- Succede sporadicamente con connessioni deboli.
- Scorri verso il basso per aggiornare la mappa.
- Se persiste dopo aver chiuso e riaperto l'app, i server dei tasselli OpenStreetMap potrebbero limitare la velocità; riprova tra qualche minuto.

## Come elimino tutti i miei dati?

**Impostazioni → Dati → Reset app**. Cancella ogni box Hive locale e lo storage sicuro. Irreversibile. Se usi TankSync, elimina prima il tuo account server: **Impostazioni → TankSync → Elimina account**.

## Posso usare l'app offline?

Parzialmente. I preferiti funzionano offline (ultimi prezzi noti mostrati). Le ricerche richiedono una chiamata di rete — non puoi scoprire nuove stazioni senza di essa. Le mappe mettono in cache i tasselli visualizzati di recente, quindi le aree che hai già visitato si caricano.

---

## Altri aiuti

- **Segnala un bug:** [github.com/fdittgen-png/tankstellen/issues](https://github.com/fdittgen-png/tankstellen/issues) — usa il template Bug Report.
- **Richiedi una funzionalità:** template Feature Request, o discuti prima in [Discussions](https://github.com/fdittgen-png/tankstellen/discussions).
- **Domande sulla privacy:** vedi [PRIVACY.md](https://github.com/fdittgen-png/tankstellen/blob/master/PRIVACY.md).
