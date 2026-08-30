# Primi passi

## 1. Installa

### Google Play (Android)

Installa Sparkilo dal **[Google Play Store](https://play.google.com/store/apps/details?id=de.tankstellen.fuelprices)** — la release pubblica di produzione.

> **Vieni dalla beta?** Se ti sei iscritto al programma Open Testing (beta), Google Play continua a fornirti le build beta — la scheda mostra il nome dell'app con l'etichetta *(beta)* e la nota "Sei un beta tester". Per passare alla versione **pubblica di produzione**:
>
> 1. Apri la [scheda su Play](https://play.google.com/store/apps/details?id=de.tankstellen.fuelprices) → sotto **"Sei un beta tester"**, tocca **Abbandona il programma**.
> 2. **Disinstalla** la build beta, poi reinstallala da Play.
>
> **Vuoi le nuove funzionalità per primo?** Rimani invece nel programma beta — le nuove build vengono distribuite al **canale beta prima della produzione**, così i tester ricevono ogni aggiornamento in anticipo.

### F-Droid (Android, senza Google)

Sparkilo offre anche una build completamente **senza GMS** tramite il suo repository F-Droid dedicato (mappe OpenStreetMap, nessun servizio Google, nessun tracciamento). Nell'app F-Droid apri **Impostazioni → Repository → +** e aggiungi:

```
https://fdittgen-png.github.io/tankstellen/fdroid/repo
```

Poi cerca **Sparkilo** e installalo. (Se hai già installato la build di Play, disinstallala prima — la build F-Droid è firmata con una chiave diversa, quindi non può aggiornare la versione di Play.)

### Altri modi per ottenerlo

- **APK** — scarica un APK di release da [GitHub Releases](https://github.com/fdittgen-png/tankstellen/releases).
- **iPhone** — la build per iOS è in **beta TestFlight**; richiedi un invito tramite [GitHub Issues](https://github.com/fdittgen-png/tankstellen/issues) finché la scheda App Store non sarà online.

Nessun account, nessuna registrazione, nessuna email — l'app funziona pienamente nel momento in cui è installata.

**Android minimo:** 7.0 (API 24). **Target:** Android 15.
**iOS minimo:** 15.5. **Target:** iOS 18.

## 2. Primo avvio — consenso GDPR

Al primissimo avvio l'app mostra una **schermata di consenso GDPR** dedicata, prima di qualsiasi altra UI. Spiega ogni permesso e procede solo quando tocchi **Accetta**.

- **Permesso di posizione** — necessario per trovare stazioni vicino a te. Scegli *Mentre uso l'app*. Puoi usare un codice postale invece, se preferisci non condividere mai il GPS.
- **Notifiche** — servono solo se vuoi gli avvisi di prezzo.
- **Diagnostica** — opzionale e **disattivata per impostazione predefinita**. I crash report vanno a Sentry solo se attivi *Segnalazione errori*; altrimenti non viene inviato nulla, e puoi comunque *salvare* l'error log tu stesso e allegarlo a un'issue GitHub.

L'app mostra inoltre una propria breve spiegazione **prima** della richiesta di sistema per fotocamera, Bluetooth e notifiche, così sai perché viene chiesto ogni permesso. Ogni consenso è poi elencato in **Impostazioni → Privacy e dati**, dove puoi revocarlo in qualsiasi momento. Policy completa: [Privacy policy v3, 29 agosto 2026](https://fdittgen-png.github.io/tankstellen/privacy-policy/it/).

Se neghi la posizione, puoi comunque cercare per codice postale o scegliendo una città sulla mappa.

## 3. Scegli paese e lingua

L'app rileva automaticamente entrambi dal locale di sistema. Se il rilevamento è sbagliato:

- **Impostazioni → Paese** — scegli tra i 17 paesi supportati.
- **Impostazioni → Lingua** — scegli tra 23 locali tradotti (bg, cs, da, de, el, en, es, et, fi, fr, hr, hu, it, lt, lv, nb, nl, pl, pt, ro, sk, sl, sv). L'intera UI si aggiorna immediatamente.

Cambiare paese svuota i dati delle stazioni in cache così ottieni risultati freschi per il nuovo paese.

## 4. Scegli un profilo (Base / Medio / Completo)

In **Impostazioni → Profilo**, scegli uno dei tre preset — raggruppano le funzionalità così non devi attivarle una per una:

- **Base** — ricerca prezzi, preferiti, avvisi, pianificazione percorso, ricarica EV. Nessun tracciamento consumi.
- **Medio** — Base più la scheda **Consumi**. Rifornimenti manuali *e* registrazione tragitti solo GPS (nessun hardware OBD2 richiesto). Il valore stimato di L/100 km converge dopo 3–8 rifornimenti tramite la matrice di calibrazione per veicolo.
- **Completo** — Medio più registrazione OBD2 dei tragitti (adattatore richiesto), registrazione automatica, gamification, fidelity card e gli eco-coach aptici/glide.

Puoi cambiare profilo in qualsiasi momento, oppure attivare singole funzionalità in **Impostazioni → Funzionalità** per un mix personalizzato.

## 5. API key (solo Germania)

La maggior parte dei paesi funziona subito. La **Germania** richiede una API key gratuita perché il servizio Tankerkoenig è rate-limited per utente.

- Apri [creativecommons.tankerkoenig.de](https://creativecommons.tankerkoenig.de/)
- Clicca *Get an API key* e compila il (breve) modulo
- Copia la chiave — è simile a `00000000-0000-0000-0000-000000000002`
- Nell'app: **Impostazioni → API key → Germania** → incolla → *Salva*

La chiave è salvata nel Keystore Android (crittografia hardware-backed) su Android, o nella Keychain iOS su iPhone, e non viene mai inviata altrove se non all'API Tankerkoenig.

## 6. La tua prima ricerca

Tocca il **FAB centrale** nella barra di navigazione in basso — è l'unico pulsante di ricerca in tutte le schede e sa cosa fare in base a dove ti trovi:

- Nella scheda **Risultati di ricerca** o **Mappa** → apre la scheda dei **Criteri** così puoi scegliere tipo di carburante, raggio e posizione di partenza.
- Dentro la scheda dei **Criteri** → un nuovo tocco **avvia** la ricerca.
- In qualsiasi altra scheda → salta al ramo Ricerca.

Ottieni un elenco di stazioni ordinato per prezzo (più economiche prima). Tocca una stazione per vedere dettagli, orari di apertura, metodi di pagamento accettati e ricevere indicazioni stradali. Vedi [Trovare stazioni](User-it-Finding-Stations) per il quadro completo.

## 7. Personalizza la schermata iniziale

Vai in **Impostazioni → Schermata iniziale**. Puoi scegliere cosa si apre quando tocchi l'icona dell'app:

- **Le più economiche vicine** (predefinito) — ricerca istantanea con i tuoi ultimi criteri
- **Stazione più vicina** — risultato singolo, percorso più rapido
- **Preferiti** — direttamente alle tue stazioni salvate
- **Mappa** — mappa completa con marker a cluster

## 8. Unità

In **Impostazioni → Unità** puoi scegliere come mostrare distanze, volumi e prezzi. I valori predefiniti dipendono dal paese: metrico (km, L, €/L) nell'Europa continentale; imperiale-style (mi per i cartelli stradali nel Regno Unito, c/L per AU, ecc.) dove appropriato. L'unità di consumo (L/100 km, km/L, mpg) è un'impostazione a sé in **Unità e visualizzazione**.

## 9. Le impostazioni in breve

Le impostazioni sono un **albero a due livelli**: una radice di riquadri per argomento — **Profili e regione · Veicoli e OBD2 · Guida e consumo · Prezzi e avvisi · Unità e visualizzazione · Funzioni e modalità d'uso · Fonti dati e posizione · Sincronizzazione e account · Privacy e dati · Backup e ripristino · Avanzate e sviluppatore · Informazioni** — e una schermata per argomento. Un **campo di ricerca** in alto filtra i riquadri per parola chiave (prova «raggio», «OBD2», «tema»). Ogni parametro ha esattamente **una sola casa**, e ogni riquadro porta un'etichetta di ambito — *questo profilo*, *tutti i profili* o *questo veicolo* — così sai cosa influenza una modifica.

Due impostazioni da conoscere fin dal primo giorno: **Unità e visualizzazione → Unità di consumo** (automatica per paese — mpg in Regno Unito/USA, L/100 km altrove — o a tua scelta: L/100 km, km/L, mpg) e **Guida e consumo → Finestra del consumo in tempo reale** (il valore «Ultimi 5 s» nella schermata di registrazione; 3, 5, 10 o 30 s).
---

**Prossimo:** [Trovare stazioni →](User-it-Finding-Stations)
