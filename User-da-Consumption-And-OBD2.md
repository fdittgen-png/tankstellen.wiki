# Forbrugsregistrering og OBD2

"Smartere kørsel"-halvdelen af sloganet. Hver liter du ikke brænder af, er sparede penge og undgået CO₂.

## Tankningslog

Under fanen **Forbrug** (aktivér den i **Indstillinger → Vis forbrug**), tryk på **➕ Tilføj tankning**. Indtast:

- **Dato** (auto = nu)
- **Køretøj** — forbrændingsmotor eller EV, fra din køretøjsprofil
- **Brændstoftype**
- **Liter / kWh**
- **Samlet omkostning**
- **Kilometertællerstand**
- Valgfrit: **tankstation**, **noter**

Appen beregner:

- **L/100 km** (eller MPG, afhængig af dine enheder)
- **€/L**
- **€/100 km**
- **CO₂ pr. tur** (med den officielle forbrændingsfaktor for dit brændstof)

## Eko-score pr. tankning

Fra og med v5.0 får hver tankning et badge, der sammenligner dine **L/100 km** med et rullende gennemsnit af dine sidste tre tankninger af samme brændstof:

| Delta | Badge | Betydning |
|---|---|---|
| ≥ 3 % **bedre** | 🟢 Forbedres | Du brændte mærkbart mindre af end din baseline |
| inden for ±3 % | ⚪ Stabil | Omtrent det samme som sædvanligt |
| ≥ 3 % **værre** | 🟠 Forværres | Du brugte mere — tjek dæktryk, kørestil, koldt vejr, tagboks |

**Indlæringsfase**: badget vises kun, når du har mindst 4 tankninger af samme brændstoftype, så det rullende gennemsnit er meningsfuldt.

## OCR-pumpedisplay

I stedet for at indtaste, tryk på knappen **📷 Scan** og peg kameraet mod pumpedisplayet. Appen læser de 7-segments cifre og udfylder:

- Dispenseret liter
- Samlet omkostning
- Pris pr. liter
- Pumpenummer (hvis vist)

Virker bedst med en stabil telefon, klar belysning og vandret beskæring. Hvis en værdi ser forkert ud, tryk for at redigere — scanningen er en genvej, ikke en låsning.

## OBD2-adapter

En **OBD2-adapter** er en lille enhed, der sættes i din bils diagnoseport (normalt under instrumentbrættet) og eksponerer realtids-motordata via Bluetooth: omdrejninger, hastighed, brændstofflow, MAF, motorbelastning og den nøjagtige **kilometertæller**.

### Understøttede adaptere

Tankstellen genkender disse adaptere automatisk:

- **vLinker FS** (Bluetooth Classic SPP) — anbefalet, billig, pålidelig
- **vLinker FD/MC** (BLE)
- **OBDLink MX+** (BLE, guldstandarden, dyrere)
- **Carista OBD2** (BLE)
- **Veepeak BLE+**
- **Generisk ELM327** (BLE eller Classic) — billige kloner

Enhver ELM327-kompatibel adapter bør virke; specifikke modeller registreres automatisk, så appen kan anvende de rigtige init-forsinkelser.

### Parring af en adapter

1. Drej bilens tænding til "on"-positionen (motor kørende eller nøgle i kørestilling).
2. Sæt adapteren i OBD2-porten.
3. I Tankstellen, gå til **Forbrug → Tilføj tankning → Kilometertæller via OBD2** (eller **Indstillinger → OBD2 → Par**).
4. Giv **Bluetooth Scan**- og **Bluetooth Connect**-tilladelser, når der spørges (Android 12+). På ældre Android giver du **Lokation** i stedet — dette er OS-kravet, ikke et sporingsvalg.
5. Vent ~8 sekunder på scanningen. Listen viser alle kompatible adaptere, den finder.
6. Tryk på din adapter for at forbinde. Appen kører ELM327 init-handshaken (ATZ, ATE0, ATL0, ATH0, ATSP0) og bekræfter.

### Hvad appen læser

Når den er forbundet, kan appen forespørge:

- **Kilometertæller** — prøver standard PID A6, falder tilbage til PID 31 og producent-Mode 22 (VIN-baseret), hvis din bil ikke eksponerer A6
- **Hastighed** (km/t), **omdrejninger**, **motorbelastning %**, **spjæld %**
- **Øjeblikkeligt brændstofflow** (L/t) — via PID 5E, eller afledt fra MAF (masseluftstrøm), hvis utilgængeligt
- **Brændstofniveau %**

### Hvornår bruges den

- **Logning af en tankning** — tryk på **Læs kilometertæller**, så du ikke behøver at se på instrumentbrættet
- **Turregistrering** *(planlagt)* — en live-session, der logger hastighed/omdrejninger/brændstofflow for at bygge en detaljeret turoversigt

### Problemer med at forbinde

Hvis scanningen ikke viser noget:

- Bilens tænding er slukket → tænd den.
- Adapteren har ikke strøm → den blå LED bør lyse konstant. Sæt den i igen.
- Bluetooth er slået fra på telefonen → slå til.
- Gammel klon-ELM327 kræver længere init-forsinkelse → vent 30 s, prøv igen.

Hvis scanningen finder adapteren, men forbindelsen mislykkes med "**Unresponsive**": prøv en anden brændstofport (nogle biler har to), eller drej tændingen helt til "engine start" et øjeblik.

Se [Fejlfinding](User-da-Troubleshooting-FAQ) for flere løsninger.

---

**Næste:** [Prishistorik og forudsigelser →](User-da-Price-History-And-Predictions)
