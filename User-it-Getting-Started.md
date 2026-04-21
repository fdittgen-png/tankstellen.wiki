# Per iniziare

## 1. Installazione

Installa Tankstellen dal [Google Play Store](https://play.google.com/store/apps/) o scarica un APK di release dalle [GitHub Releases](https://github.com/fdittgen-png/tankstellen/releases).

**Android minimo:** 7.0 (API 24). **Target:** Android 15.

iOS è previsto ma non ancora disponibile.

## 2. Primo avvio — consenso

Al primo avvio vedi una schermata di consenso:

- **Permesso di localizzazione** — necessario per trovare stazioni vicino a te. Scegli *Mentre usi l'app*. Puoi invece usare un codice postale se preferisci non condividere mai il GPS.
- **Notifiche** — necessarie solo se vuoi ricevere avvisi di prezzo.
- **Diagnostica** — facoltativa. Nulla viene inviato a meno che tu non tocchi esplicitamente *Segnala problema*.

Se neghi la localizzazione, puoi comunque cercare per codice postale o scegliendo una città sulla mappa.

## 3. Scegli il tuo paese

L'app rileva automaticamente il tuo paese dalla lingua di sistema. Se il rilevamento è errato, vai su **Impostazioni → Paese** e scegli quello giusto. L'elenco mostra solo i paesi con un'API prezzi funzionante.

Cambiare paese svuota la cache dei dati delle stazioni in modo da ottenere risultati aggiornati per il nuovo paese.

## 4. Chiavi API (solo Germania)

La maggior parte dei paesi funziona subito. La **Germania** richiede una chiave API gratuita perché il servizio Tankerkoenig ha un limite di utilizzo per utente.

- Apri [creativecommons.tankerkoenig.de](https://creativecommons.tankerkoenig.de/)
- Clicca *Get an API key* e compila il (breve) modulo
- Copia la chiave — ha un formato tipo `00000000-0000-0000-0000-000000000002`
- Nell'app: **Impostazioni → Chiavi API → Germania** → incolla → *Salva*

La chiave viene memorizzata nell'Android Keystore (crittografia supportata dall'hardware) e non viene mai inviata da nessuna parte tranne che all'API Tankerkoenig.

## 5. La tua prima ricerca

Apri la scheda **Ricerca**. Hai tre modalità:

- **Nelle vicinanze** — usa il GPS, mostra le stazioni entro il raggio scelto
- **Per codice postale** — digita un CAP, scegli il tipo di carburante, imposta il raggio
- **Per città** — digita il nome di una città, scegli tra i suggerimenti

Tocca *Ricerca*. Ottieni un elenco di stazioni ordinato per prezzo (prima le più economiche). Tocca una stazione per vedere dettagli, orari di apertura, metodi di pagamento accettati e ottenere le indicazioni stradali.

## 6. Personalizza la schermata principale

Vai su **Impostazioni → Schermata iniziale**. Puoi scegliere cosa si apre quando tocchi l'icona dell'app:

- **Più economica nelle vicinanze** (predefinita) — ricerca istantanea con gli ultimi criteri
- **Stazione più vicina** — risultato singolo, percorso più rapido
- **Preferiti** — direttamente alle tue stazioni salvate
- **Mappa** — mappa completa con marker a cluster

## 7. Unità di misura

Sotto **Impostazioni → Unità** puoi scegliere come visualizzare distanze, volumi e prezzi. I valori predefiniti dipendono dal paese: metrico (km, L, €/L) nell'Europa continentale; imperiale (mi, gal) dove appropriato.

---

**Avanti:** [Trovare stazioni →](User-it-Finding-Stations)
