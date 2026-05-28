# Forbrugsregistrering og OBD2

"Smartere kørsel"-halvdelen af sloganet. Hver liter du ikke brænder af, er sparede penge og undgået CO₂.

Denne side dækker fanen Forbrug — manuelle tankninger, GPS-baserede ture, OBD2-turoptagelse, Picture-in-Picture-overlay, automatisk optagelse og tilnærmelsesoverlay. Aktivér fanen under **Indstillinger → Profil** (Medium eller Fuld), eller via de enkelte funktionskontakter.

## Tankningslog

Under fanen **Forbrug** trykker du på **➕ Tilføj tankning**. Indtast:

- **Dato** (auto = nu)
- **Køretøj** — forbrændingsmotor eller EV, fra din køretøjsprofil
- **Brændstoftype**
- **Liter / kWh**
- **Samlet pris**
- **Kilometerstand**
- Valgfrit: **tankstation**, **noter**

Appen beregner:

- **L/100 km** (eller MPG afhængigt af dine enheder)
- **€/L**
- **€/100 km**
- **CO₂ pr. tur** (ved hjælp af den officielle forbrændingsfaktor for dit brændstof)

## Økoscore pr. tankning

Hver tankning får et badge, der sammenligner dit **L/100 km** med et rullende gennemsnit af dine seneste tre tankninger med samme brændstof:

| Forskel | Badge | Betydning |
|---|---|---|
| ≥ 3 % **bedre** | 🟢 Forbedres | Du brændte mærkbart mindre end din baseline |
| inden for ±3 % | ⚪ Stabil | Omtrent det samme som sædvanligt |
| ≥ 3 % **værre** | 🟠 Forværres | Du brugte mere — tjek dæktryk, kørestil, koldt vejr, tagboks |

**Indlæringsfase:** badget vises først, efter at du har mindst 4 tankninger af samme brændstoftype, så det rullende gennemsnit er meningsfuldt.

## OCR af pumpedisplay

I stedet for at skrive trykker du på **📷 Skan**-knappen og peger kameraet mod pumpedisplayet. Appen læser 7-segments-cifrene og udfylder på forhånd:

- Tankede liter
- Samlet pris
- Pris pr. liter
- Pumpenummer (hvis vist)

Virker bedst med en stabil telefon, god belysning og vandret billedudsnit. Hvis en værdi ser forkert ud, så tryk for at redigere — skanningen er en genvej, ikke en lås.

## Ture — optagelse af en tur

OBD2 er **valgfrit**, ikke påkrævet. Der er to optagelsesveje:

### Kun GPS (profilen Medium)

På profilen Medium optager appen ture med blot telefonens GPS — ingen adapter, ingen Bluetooth-parring, ingen ekstra hardware. Fanen Ture viser live-distance, forløbet tid og et rutekort efter turen, som du kan eksportere som GPX.

L/100 km-tallet er **estimeret**: appen kalibrerer en matrix pr. køretøj ud fra dine seneste tankninger + GPS-baseret turafstand. Efter **3-8 tankninger** konvergerer estimatet til inden for nogle få procent af dit reelle forbrug. Indtil da vises turen, men L/100 km markeres som foreløbig.

### OBD2-drevet (profilen Fuld)

På profilen Fuld parrer du en ELM327-kompatibel OBD2-adapter én gang og starter derefter ture direkte fra fanen Ture. Live-PID-streams (omdr./min, hastighed, brændstofrate, motorbelastning, gas) fodrer coaching undervejs og en langt mere nøjagtig L/100 km — ingen kalibreringsfase nødvendig.

## Automatisk optagelse

Når du har parret en adapter med et køretøj, kan appen overtage optagelsen helt håndfri:

- **Automatisk parring** — den første manuelle parring husker tilknytningen adapter ↔ køretøj.
- **Automatisk forbindelse via BLE-nærhed** — når OS'et ser den parrede adapter annoncere, genforbinder appen i baggrunden.
- **Automatisk start ved bevægelse** — når den er forbundet og i bevægelse, starter turen af sig selv.
- **Automatisk lagring ved frakobling** — når du slukker motoren, og adapteren mister strøm, færdiggøres og gemmes turen.

> **Platformsnote:** Automatisk optagelse er **verificeret på Android**. På iOS er den baggrundsopvågning på OS-niveau, der kræves for "automatisk forbindelse, når adapteren tændes", stadig i gang (sporet af issue #1542). Indtil det er sendt, starter iOS-brugere ture manuelt.

## Picture-in-Picture-overlay

Mens en tur optages, kan du krympe appen til en lille flydende flise (Android Picture-in-Picture). Flisen er **kontekstadaptiv** — den viser det mest brugbare tal for den aktuelle tilstand, stort nok til at læse med et blik:

| Situation | Stort tal | Sekundær række |
|---|---|---|
| **OBD2 forbundet** | Live **L/100 km** (eller L/t i tomgang) | distance · forløbet |
| **Kun GPS, midt i tur** (distance ≥ 0,1 km) | **Distance** indtil videre | forløbet |
| **Forløb** (GPS varmer op, distance ≈ 0) | **Forløbet tid** | — |

Den statiske "L/100 km"-header fra ældre versioner er væk. Hvert layout vælger den mest brugbare værdi for det, der rent faktisk streamer, så flisen aldrig spilder plads på en pladsholder.

### Tilnærmelsesoverlay

Når en tur optages, og du krydser inden for **`profile.approachRadiusKm`** (standard 1 km) af en tankstation, skifter PiP-flisen til et stort **brændstofpris**-layout for den tankstation. Du ser prisen for din aktive brændstoftype, brandet og afstanden, alle store nok til at læse med et blik.

Hvilken tankstation der vælges, afhænger af **Indstillinger → Profil → Tilnærmelsesoverlay**:

- **Nærmeste** (standard) — den første tankstation, hvis radius du krydsede.
- **Billigste i radius** — den billigste tankstation, der i øjeblikket er inden for din radius.

Når du forlader radius, bliver prislayoutet hængende i en **5-sekunders henstandsperiode**, før det skifter tilbage til standardflisen — korte omveje gennem radius flimrer ikke.

### Prøv tilnærmelsesoverlayet uden at køre

Du behøver ikke faktisk at køre forbi en tankstation for at se overlayet virke. Åbn **Indstillinger → Privatlivsoversigt → Test af tilnærmelsesoverlay**. Knappen skubber en **syntetisk in-radius-tilstand** i 30 sekunder — PiP-flisen skifter straks til prislayoutet, så du kan bekræfte, at det gengives, og rydder derefter automatisk.

## OBD2-adapter

En OBD2-adapter er en lille enhed, der sættes i bilens diagnoseport (normalt under instrumentbrættet) og eksponerer realtidsmotordata over Bluetooth: omdr./min, hastighed, brændstofflow, MAP, motorbelastning og den nøjagtige kilometertæller.

### Understøttede adaptere

Tankstellen genkender **16 adaptermodeller** ud fra Bluetooth-annonceringsnavn. Hver række har et kompatibilitetsniveau, så du ved, hvad du kan forvente, før du køber:

- ✅ **Testet** — vedligeholderen har bekræftet, at den parrer og streamer live PID-data på rigtigt hardware. Sikreste valg, hvis du ikke allerede ejer en.
- 👤 **Bruger-verificeret** — mindst én bruger har rapporteret, at den virker.
- ⚠️ **Teoretisk** — profilnavn og Bluetooth-transport er korrekte, men endnu ingen end-to-end-verifikation. De fleste burde stadig virke; hvis din gør (eller ikke gør), så [opret et issue](https://github.com/fdittgen-png/tankstellen/issues), så vi kan opgradere den.

| Adapter | Transport | Noter | Kompatibilitet |
|---|---|---|---|
| vLinker FS | Classic BT | Dominerende Amazon-EU-model; anbefalet | ✅ Testet |
| vLinker BM-Android | Classic BT | Classic SPP-søster til vLinker BM+ | ✅ Testet |
| SmartOBD (BLE) | BLE | Generisk ELM327 v1.5-klon | 👤 Bruger-verificeret |
| SmartOBD (Classic) | Classic BT | Samme brand, Classic SPP-variant | 👤 Bruger-verificeret |
| vLinker FD / MC | BLE | Nordic UART FFF0-familie | ⚠️ Teoretisk |
| OBDLink MX+ | BLE | Scantool premium-adapter | ⚠️ Teoretisk |
| Carista OBD2 | BLE | Nordic UART FFF0-familie | ⚠️ Teoretisk |
| Veepeak BLE+ | BLE | Nordic UART FFF0-familie | ⚠️ Teoretisk |
| ieGeek Scanner | BLE | ELM327 v2.1 BLE-klon | ⚠️ Teoretisk |
| vLinker BM+ | BLE | BLE-only-søster til vLinker BM | ⚠️ Teoretisk |
| Konnwei KW902 | Classic BT | ELM327 v1.5 Classic-klon | ⚠️ Teoretisk |
| Vgate iCar Pro | BLE | BLE-variant (WiFi-varianten understøttes ikke her) | ⚠️ Teoretisk |
| Panlong WiFi | — | Kun WiFi; medtaget så vælgeren mærker fejlparrede poster | ⚠️ Teoretisk |
| BAFX 34t5 | Classic BT | Ældre ELM327 v1.5, mest solgt i USA | ⚠️ Teoretisk |
| Generisk ELM327 (BLE) | BLE | Catch-all for ukendte BLE FFF0-kloner | ⚠️ Teoretisk |
| Generisk ELM327 (Classic) | Classic BT | Catch-all for ukendte Classic-SPP-kloner | ⚠️ Teoretisk |

Hvis din adapter ikke er på listen, opfanger den generiske ELM327-profil den automatisk. De fleste ELM327 v1.5 / v2.1-kloner virker; ældre eller eksotiske chips kan have brug for en længere init-forsinkelse (se *Problemer med forbindelse* i [Fejlfinding](User-da-Troubleshooting-FAQ#obd2-adapter-vil-ikke-forbinde)).

### Parring af en adapter

1. Drej bilens tænding til positionen "on" (motor kørende eller nøgle i run).
2. Sæt adapteren i OBD2-porten.
3. I Tankstellen gå til **Forbrug → Ture → Start** eller **Indstillinger → OBD2 → Parring**.
4. Giv tilladelser til **Bluetooth Scan** og **Bluetooth Connect** ved forespørgsel (Android 12+). På ældre Android giver du i stedet **Lokation** — det er OS-kravet, ikke et sporingsvalg.
5. Vent ~8 sekunder på scanningen. Listen viser hver kompatibel adapter, den finder.
6. Tryk på din adapter for at forbinde. Appen kører ELM327-init-handshaket (ATZ, ATE0, ATL0, ATH0, ATSP0) og bekræfter.

### Hvad appen læser

Når forbundet kan appen forespørge:

- **Kilometertæller** — prøver standard-PID A6, falder tilbage til PID 31 og producent Mode 22 (VIN-baseret), hvis din bil ikke eksponerer A6
- **Hastighed** (km/t), **omdr./min**, **motorbelastning %**, **gas %**
- **Øjeblikkeligt brændstofflow** (L/t) — via PID 5E eller udledt fra MAP (massiv luftstrøm), hvis utilgængelig
- **Brændstofniveau %**

---

**Se også:** [Privatliv, profiler og synkronisering](User-da-Privacy-Profiles-Sync) (samtykke til automatisk optagelse + testflade for tilnærmelse) · [Fejlfinding](User-da-Troubleshooting-FAQ)
**Næste:** [Prishistorik og forudsigelser →](User-da-Price-History-And-Predictions)
