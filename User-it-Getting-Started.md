# Primi passi

## 1. Installa

Installa Tankstellen dal [Google Play Store](https://play.google.com/store/apps/) o scarica un APK di release da [GitHub Releases](https://github.com/fdittgen-png/tankstellen/releases). La build per iPhone è in **beta TestFlight** — richiedi un invito tramite [GitHub Issues](https://github.com/fdittgen-png/tankstellen/issues) finché la scheda App Store non sarà online.

**Android minimo:** 7.0 (API 24). **Target:** Android 15.
**iOS minimo:** 15.5. **Target:** iOS 18.

## 2. Primo avvio — consenso GDPR

Al primissimo avvio l'app mostra una **schermata di consenso GDPR** dedicata, prima di qualsiasi altra UI. Spiega ogni permesso e procede solo quando tocchi **Accetta**.

- **Permesso di posizione** — necessario per trovare stazioni vicino a te. Scegli *Mentre uso l'app*. Puoi usare un codice postale invece, se preferisci non condividere mai il GPS.
- **Notifiche** — servono solo se vuoi gli avvisi di prezzo.
- **Diagnostica** — opzionale. Non viene inviato nulla se non tocchi esplicitamente *Segnala problema*.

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

In **Impostazioni → Unità** puoi scegliere come mostrare distanze, volumi e prezzi. I valori predefiniti dipendono dal paese: metrico (km, L, €/L) nell'Europa continentale; imperiale-style (mi per i cartelli stradali nel Regno Unito, c/L per AU, ecc.) dove appropriato.

---

**Prossimo:** [Trovare stazioni →](User-it-Finding-Stations)
