# Find tankstationer

Tre måder at søge på, plus kortvisningen.

## Søgetilstande

### I nærheden (GPS)
Bruger din aktuelle lokation. Vælg:
- **Brændstoftype** — Diesel, E5, E10, E98, LPG, CNG eller EV-opladning
- **Radius** — 1 til 50 km
- **Sortering** — efter pris (standard) eller efter afstand

Resultatlisten viser brand, adresse, åbningsstatus, friskhed ("2 min siden") og pris.

### Efter postnummer
Indtast et postnummer, der matcher dit aktive lands format (5 cifre DE, 5 cifre FR osv.). Nyttigt til at tjekke priser før en tur.

### Efter by
Indtast et bynavn. Appen bruger OpenStreetMap Nominatim til geokodning. Resultater caches i 24 timer.

## Filtre

Tryk på filterikonet for at indsnævre:

- **Åben nu** — udeluk lukkede tankstationer
- **Faciliteter** — bilvask, butik, toiletter, luft, højtryksrenser (når rapporteret af datakilden)
- **Accepterede betalingsmidler** — Apple Pay, Google Pay, kontaktløs, brand-apps osv.
- **Ignorerede tankstationer** — tidligere skjulte tankstationer forbliver skjult på tværs af alle søgninger

## Friskhedsindikator

Hvert resultat viser, hvornår prisen sidst blev opdateret. Farver:

- **Grøn** — mindre end 5 minutter gammel
- **Gul** — 5-30 minutter gammel
- **Orange** — op til et par timer gammel (offline eller forældet cache)
- **Rødt omrids** — tydeligt forældet, mere end et døgn gammel

Hvis du ser forældede data, tryk på opdateringsknappen øverst. Appen forsøger live-API'en igen.

## Kortvisning

Skift til fanen **Kort**. Hver tankstation i visningen er en pin:

- **Farven** afspejler prisen i forhold til intervallet i visningen (grøn = billig, rød = dyr)
- **Klyngemarkører** vises, når der zoomes ud; tryk for at zoome ind
- **Tryk på en pin** for at se et kompakt infokort med pris og en handlingsknap

Langtryk på kortet for at placere en brugerdefineret markør og søge fra det punkt.

Kortet bruger OpenStreetMap — gratis, ingen Google-afhængighed, fuldt privatlivsrespekterende.

## Stryg-handlinger på resultatkort

På ethvert tankstationskort på listen:

- **Stryg til højre** — åbn i din standardnavigationsapp (Google Maps, Waze, OsmAnd, Organic Maps)
- **Stryg til venstre** — skjul tankstationen fra resultater (du kan fjerne skjulningen via **Indstillinger → Ignorerede tankstationer**)

## Tankstationsdetaljer

Tryk på en tankstation for at se:

- Fuld adresse + åbningstider
- Alle brændstoftyper + priser (hvis rapporteret)
- Accepterede betalingsmidler (og en genvej til at starte betalingsappen)
- Accepterede brand-loyalitetsprogrammer
- Prishistorik (sidste 30 dage, hvis din telefon har registreret nogen)
- Anbefaling om "bedste tidspunkt at tanke" (efter indlæringsfasen — se [Prishistorik](User-da-Price-History-And-Predictions))
- Bedøm tankstationen (★ 1-5) — privat, privat-med-synkronisering eller delt
- Tilføj til favoritter
- Opret et prisvarsel

---

**Næste:** [Favoritter og prisvarsler →](User-da-Favorites-And-Alerts)
