# Tracciamento consumi e OBD2

La metà "Guida intelligente" dello slogan. Ogni litro che non bruci è denaro risparmiato e CO₂ evitata.

## Registro rifornimenti

Nella scheda **Consumi** (abilitala in **Impostazioni → Mostra consumi**), tocca **➕ Aggiungi rifornimento**. Inserisci:

- **Data** (auto = adesso)
- **Veicolo** — a combustione o EV, dal tuo profilo veicolo
- **Tipo di carburante**
- **Litri / kWh**
- **Costo totale**
- **Lettura contachilometri**
- Facoltativi: **stazione**, **note**

L'app calcola:

- **L/100 km** (o MPG, a seconda delle tue unità)
- **€/L**
- **€/100 km**
- **CO₂ per viaggio** (usando il fattore di combustione ufficiale per il tuo carburante)

## Eco-score per rifornimento

A partire da v5.0, ogni rifornimento riceve un badge che confronta i tuoi **L/100 km** con una media mobile degli ultimi tre rifornimenti dello stesso carburante:

| Delta | Badge | Significato |
|---|---|---|
| ≥ 3 % **migliore** | 🟢 In miglioramento | Hai consumato sensibilmente meno rispetto alla tua base |
| entro ±3 % | ⚪ Stabile | Più o meno come al solito |
| ≥ 3 % **peggiore** | 🟠 In peggioramento | Hai consumato di più — controlla pressione pneumatici, stile di guida, clima freddo, portabagagli sul tetto |

**Fase di apprendimento**: il badge compare solo dopo aver registrato almeno 4 rifornimenti dello stesso tipo di carburante, così la media mobile è significativa.

## OCR display della pompa

Invece di digitare, tocca il pulsante **📷 Scansiona** e inquadra il display della pompa con la fotocamera. L'app legge le cifre a 7 segmenti e precompila:

- Litri erogati
- Costo totale
- Prezzo al litro
- Numero pompa (se mostrato)

Funziona meglio con telefono stabile, illuminazione chiara e inquadratura orizzontale. Se un valore sembra sbagliato, tocca per modificarlo — la scansione è una scorciatoia, non un vincolo.

## Adattatore OBD2

Un **adattatore OBD2** è un piccolo dispositivo che si collega alla porta diagnostica della tua auto (di solito sotto il cruscotto) ed espone via Bluetooth dati motore in tempo reale: RPM, velocità, flusso carburante, MAF, carico motore, e il **contachilometri** accurato.

### Adattatori supportati

Tankstellen riconosce automaticamente questi adattatori:

- **vLinker FS** (Bluetooth Classic SPP) — consigliato, economico, affidabile
- **vLinker FD/MC** (BLE)
- **OBDLink MX+** (BLE, il gold standard, più costoso)
- **Carista OBD2** (BLE)
- **Veepeak BLE+**
- **ELM327 generico** (BLE o Classic) — cloni economici

Qualunque adattatore compatibile ELM327 dovrebbe funzionare; i modelli specifici vengono rilevati automaticamente così l'app può applicare i giusti ritardi di inizializzazione.

### Abbinare un adattatore

1. Porta l'accensione dell'auto in posizione "on" (motore acceso o chiave in posizione run).
2. Inserisci l'adattatore nella porta OBD2.
3. In Tankstellen, vai su **Consumi → Aggiungi rifornimento → Contachilometri via OBD2** (o **Impostazioni → OBD2 → Abbina**).
4. Concedi i permessi **Bluetooth Scan** e **Bluetooth Connect** quando richiesto (Android 12+). Su versioni Android precedenti concedi **Localizzazione** — è un requisito del sistema operativo, non una scelta di tracciamento.
5. Attendi ~8 secondi per la scansione. L'elenco mostra tutti gli adattatori compatibili trovati.
6. Tocca il tuo adattatore per connetterti. L'app esegue l'handshake di inizializzazione ELM327 (ATZ, ATE0, ATL0, ATH0, ATSP0) e conferma.

### Cosa legge l'app

Una volta connessa l'app può interrogare:

- **Contachilometri** — prova il PID standard A6, ripiega su PID 31 e Mode 22 del costruttore (basato sul VIN) se la tua auto non espone A6
- **Velocità** (km/h), **RPM**, **carico motore %**, **acceleratore %**
- **Flusso carburante istantaneo** (L/h) — via PID 5E, o derivato dal MAF (flusso aria massico) se non disponibile
- **Livello carburante %**

### Quando usarlo

- **Registrare un rifornimento** — tocca **Leggi contachilometri** così non devi guardare il cruscotto
- **Registrazione viaggio** *(pianificata)* — una sessione live che registra velocità/RPM/flusso carburante per costruire un riepilogo dettagliato del viaggio

### Problemi di connessione

Se la scansione non mostra nulla:

- Accensione dell'auto spenta → accendila.
- Adattatore non alimentato → il LED blu dovrebbe essere fisso. Reinseriscilo.
- Bluetooth spento sul telefono → accendilo.
- Vecchio clone ELM327 richiede un ritardo di inizializzazione più lungo → attendi 30 s, riprova.

Se la scansione trova l'adattatore ma la connessione fallisce con "**Non risponde**": prova una porta di alimentazione diversa (alcune auto ne hanno due), o porta brevemente l'accensione completamente in posizione di "avvio motore".

Vedi [Risoluzione problemi](User-it-Troubleshooting-FAQ) per altre soluzioni.

---

**Avanti:** [Storico prezzi e previsioni →](User-it-Price-History-And-Predictions)
