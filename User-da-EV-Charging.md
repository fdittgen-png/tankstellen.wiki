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

## OpenChargeMap API-nøgle *(valgfri)*

OpenChargeMap virker uden nøgle ved en langsom rate limit. For hurtigere resultater kan du få en gratis nøgle:

- Opret en konto på [openchargemap.org](https://openchargemap.org).
- **Min profil → Mine apps → Ny API-nøgle**.
- Indsæt under **Indstillinger → API-nøgler → OpenChargeMap**.

Nøglen gemmes sikkert på enheden (samme vault som Tysklands-nøglen).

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
