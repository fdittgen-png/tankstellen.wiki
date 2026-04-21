# EV-opladning

Tankstellen er ikke kun til brændstof — den integrerer data om ladestationer globalt via [OpenChargeMap](https://openchargemap.org).

## Aktivér EV

Åbn **Indstillinger → Køretøjer** og opret en EV-køretøjsprofil, eller slå **Vis EV på kort**-kontakten til i kortoverlayet.

En EV-køretøjsprofil har:

- **Batterikapacitet** (kWh)
- **Maks. AC-ladeeffekt** (kW)
- **Maks. DC-ladeeffekt** (kW)
- **Understøttede stik** — Type 2, CCS, CHAdeMO, Tesla, Schuko, Type 1, 3-pin

Når du søger, filtrerer appen ladestationer til dem, der er kompatible med dit køretøjs stik.

## OpenChargeMap API-nøgle *(valgfri)*

OpenChargeMap virker uden en nøgle med en langsom rate-grænse. For hurtigere resultater, få en gratis nøgle:

- Opret en konto på [openchargemap.org](https://openchargemap.org).
- **My Profile → My Apps → New API key**.
- Indsæt i **Indstillinger → API-nøgler → OpenChargeMap**.

Nøglen gemmes sikkert på enheden (samme vault som Tyskland-nøglen).

## Søgning

Fra hoved-**Søgning**-fanen vælg brændstoftypen **EV**. Du kan også bruge:

- **Radius-søgning** — samme som brændstof, men returnerer ladestationer
- **Filtre**: stiktyper, minimum kW, kun stationer aktuelt tilgængelige (realtidsstatus når rapporteret)

EV-stationer vises som blå pins på kortet. Farveintensiteten afspejler ladeeffekt (lyseblå = AC langsom, mørkeblå = DC hurtig).

## Tankstationsdetaljer (EV)

En EV-stations detaljeside viser:

- **Stik** — type, antal, maks. effekt pr. stik
- **Tarif** — pris pr. kWh når kendt (ikke alle operatører offentliggør)
- **Netværk** — f.eks. Ionity, Fastned, Tesla
- **Tilgængelighedsstatus** — realtid når rapporteret
- **Faciliteter** — mad, toiletter, shopping
- **Åbningstider** — 24/7 eller operatørspecificeret
- **Anmeldelser** — fra OpenChargeMap-brugere

## Favoritter og varsler

EV-stationer kan tilføjes som favoritter ligesom brændstofstationer. Prisvarsler er mindre nyttige for opladning, fordi de fleste operatører bruger flade pr. kWh-tariffer — men varsler om stiktilgængelighed er på roadmappet.

## Grænseoverskridende

Tidligere versioner filtrerede lydløst tankstationer uden for dit "aktive land" fra. Dette blev bevidst fjernet — hvis du kører fra Tyskland til Frankrig, ser du begge landes ladeinfrastruktur på det samme kort.

---

**Næste:** [Forbrug og OBD2 →](User-da-Consumption-And-OBD2)
