# EV-opladning

Tankstellen er ikke kun til brændstof — den integrerer data om ladestationer på verdensplan via [OpenChargeMap](https://openchargemap.org).

## Aktivér EV

Åbn **Indstillinger → Køretøjer**, og opret en EV-køretøjsprofil, eller slå **Vis EV på kort**-kontakten til i kort-overlayet.

En EV-køretøjsprofil har:

- **Batterikapacitet** (kWh)
- **Maks. AC-ladeeffekt** (kW)
- **Maks. DC-ladeeffekt** (kW)
- **Understøttede stik** — Type 2, CCS, CHAdeMO, Tesla, Schuko, Type 1, 3-bens

Når du søger, filtrerer appen tankstationerne ned til dem, der er kompatible med dit køretøjs stik.

## OpenChargeMap

Alle EV-ladedata i appen kommer fra [OpenChargeMap](https://openchargemap.org) (OCM) — verdens største åbne, community-vedligeholdte register over ladestationer.

### Sådan bruger appen OCM

Appen forespørger OCM's POI-API live for det område, du kigger på:

- **Kort-overlay** — med **Vis EV på kort** slået til hentes ladere omkring kortets centrum og tegnes som blå nåle.
- **EV-søgning** — vælger du typen **EV** i kriterie-arket, køres en radius-søgning mod OpenChargeMap.

Hentede stationer caches på enheden, så de seneste resultater forbliver synlige offline. Kan OpenChargeMap ikke nås, falder appen tilbage på et lille indbygget **demo-datasæt** i stedet for et tomt kort — ser du den samme håndfuld generiske stationer overalt, er det fallback'en, der fortæller dig, at live-hentningen fejlede (tjek forbindelsen eller API-nøglen).

### Anmod om din egen gratis API-nøgle

Appen leveres med en indbygget, delt OpenChargeMap-nøgle, så **EV-data virker fra start — ingen opsætning nødvendig**. Du kan alligevel bruge en personlig nøgle: Du får dit eget rate limit (den delte nøgle drosles på tværs af alle brugere), og OpenChargeMap ser den reelle brug af sine data. Nøglen er gratis:

1. Opret en konto på [openchargemap.org](https://openchargemap.org) — **Sign In → Register**.
2. Åbn som logget ind **My Profile → My Apps** ([map.openchargemap.io/#/profile/applications](https://map.openchargemap.io/#/profile/applications)).
3. Vælg **Register an Application**, skriv en kort beskrivelse (f.eks. "personlig brug") og indsend. Din **API-nøgle** (en UUID som `123e4567-…`) genereres med det samme.

### Indtast nøglen i appen

Kopiér nøglen og indsæt den under **Indstillinger → API-nøgler → OpenChargeMap**. Den gemmes i enhedens sikre lager (samme vault som Tysklands-nøglen), forlader aldrig din enhed og sendes kun til OpenChargeMap selv. Ryd feltet for at vende tilbage til den indbyggede delte nøgle.

### Giv tilbage

OpenChargeMap er åbne data vedligeholdt af fællesskabet. Mangler en lader, eller er noget forkert, så log ind på [openchargemap.org](https://openchargemap.org) og tilføj eller ret den dér — appen henter rettelsen ved næste opdatering, og det gør alle andre OCM-baserede apps også.

## Søgning

Tryk på den centrale **søge-FAB**, vælg **EV**-brændstoftypen i Kriterier-arket, og kør søgningen. Du kan også bruge:

- **Radiussøgning** — samme som brændstof, men returnerer ladestationer
- **Filtre**: stiktyper, minimum kW, kun tankstationer der p.t. er tilgængelige (status i realtid når rapporteret)

EV-tankstationer vises som blå pins på kortet. Farveintensiteten afspejler ladeeffekten (lyseblå = AC langsom, mørkeblå = DC hurtig).

## Stationsdetaljer (EV)

En EV-stationdetaljeside viser:

- **Stik** — type, antal, maks. effekt pr. stik
- **Tarif** — pris pr. kWh når kendt (ikke alle operatører publicerer)
- **Netværk** — f.eks. Ionity, Fastned, Tesla
- **Tilgængelighedsstatus** — i realtid når rapporteret
- **Faciliteter** — mad, toilet, indkøb
- **Åbningstider** — 24/7 eller operatør-angivet
- **Anmeldelser** — fra OpenChargeMap-brugere

## Favoritter og alarmer

EV-tankstationer kan markeres som favorit præcis som brændstoftankstationer. På liggende telefoner og tablets gengives favoritlisten og alarm-ruden **side om side** (se [Favoritter og alarmer](User-da-Favorites-And-Alerts)). Prisalarmer er mindre nyttige for opladning, fordi de fleste operatører bruger flade tariffer pr. kWh — men alarmer for stik-tilgængelighed er på roadmappen.

## Grænseoverskridende

Tidligere versioner filtrerede stiltiende tankstationer uden for dit "aktive land" fra. Det blev bevidst fjernet — hvis du kører fra Tyskland til Frankrig, ser du begge landes ladeinfrastruktur på samme kort. Med 17 understøttede lande og OpenChargeMaps globale dækning virker grænseoverskridende turisme uden videre.

---

**Se også:** [Find tankstationer](User-da-Finding-Stations) · [Ruteplanlægning](User-da-Route-Planning)
**Næste:** [Forbrug og OBD2 →](User-da-Consumption-And-OBD2)
