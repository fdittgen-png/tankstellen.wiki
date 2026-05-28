# Find tankstationer

## Den centrale søge-FAB

Hver fane i bundlinjen omslutter én stor **søge-FAB** i midten. Det er det eneste tryk-mål til at finde tankstationer overalt i appen:

- **Fra en hvilken som helst fane** → åbner Søgning-grenen.
- **På søgeresultater eller kortvisningen** → åbner **Kriterier**-arket (brændstoftype, radius, udgangspunkt, rutetilstand).
- **Inde i Kriterier-arket** → endnu et tryk **kører** søgningen.

Knappen er kontekstbevidst: dens ikon og værktøjstip ændrer sig, så de matcher det, den vil gøre, og i rutetilstand er den nedtonet, indtil du har indtastet en destination. De gamle indlejrede "Søg i nærheden" og "Søg langs rute"-knapper er væk — FAB'en ejer det hele.

## Søgemetoder

I Kriterier-arket vælger du, hvordan appen leder efter tankstationer:

### I nærheden (GPS)
Bruger din aktuelle lokation. Vælg:
- **Brændstoftype** — Diesel, E5, E10, Super 98, LPG, CNG eller EV-opladning (listen tilpasses dit land)
- **Radius** — 1 til 50 km
- **Sortér** — efter pris (standard) eller efter afstand

Resultatlisten viser brand, adresse, åbningstatus, friskhed ("2 min siden") og pris.

### Efter postnummer
Skriv et postnummer i dit aktive lands format (5 cifre DE, 5 cifre FR, 4 cifre AT osv.). Nyttigt til at tjekke priser inden en tur.

### Efter by
Skriv et bynavn. Appen bruger OpenStreetMap Nominatim til geokodning. Resultaterne cachelagres i 24 timer.

### Langs en rute
Skift udgangspunktet til **Rute**, og indtast en destination — se [Ruteplanlægning](User-da-Route-Planning) for hele flowet, inklusive "Bedste stop"-tilstand.

## Filtre

Inde i Kriterier-arket trykker du på filterrækken for at indsnævre:

- **Åben nu** — udelad lukkede tankstationer
- **Faciliteter** — bilvask, butik, toilet, luft, jetvask (når datakilden rapporterer det)
- **Accepterede betalingsmetoder** — Apple Pay, Google Pay, kontaktløst, brandapps osv.
- **Ignorerede tankstationer** — tidligere skjulte tankstationer bliver skjult i alle søgninger

## Friskhedsindikator

Hvert resultat viser, hvornår prisen sidst blev opdateret. Farver:

- **Grøn** — under 5 minutter gammel
- **Gul** — 5-30 minutter gammel
- **Orange** — op til nogle få timer gammel (offline eller forældet cache)
- **Rød kontur** — tydeligt forældet, mere end en dag gammel

Hvis du ser forældede data, så tryk på opdateringsknappen øverst. Appen prøver det live API igen.

## Kortvisning

Skift til fanen **Kort**. Hver tankstation i synsfeltet er en pin:

- **Farven** afspejler prisen i forhold til intervallet i synsfeltet (grøn = billig, rød = dyr)
- **Klyngemarkører** vises, når du zoomer ud; tryk for at zoome ind
- **Tryk på en pin** for at se et kompakt infokort med pris og en handlingsknap

Tryk længe på kortet for at sætte en brugerdefineret markør og søge fra det punkt.

Kortet bruger OpenStreetMap — gratis, ingen Google-afhængighed, fuldt privatlivsrespekterende.

## Strygehandlinger på resultatkort

På et hvilket som helst stationkort i listen:

- **Stryg til højre** — åbn i din standard-navigationsapp (Google Maps, Waze, OsmAnd, Organic Maps)
- **Stryg til venstre** — skjul tankstationen fra resultaterne (du kan ophæve under **Indstillinger → Ignorerede tankstationer**)

## Stationsdetaljer

Tryk på en tankstation for at se:

- En fremtrædende **brand-overskrift** øverst — falder tilbage gennem brand → navn → gade, så et Intermarché med et tomt brandfelt stadig viser "Intermarché" stort i stedet for gadeadressen.
- Fuld adresse + åbningstider
- Alle brændstoftyper + priser (hvis rapporteret) i et dedikeret prisafsnit
- Accepterede betalingsmetoder (og en genvej til at starte betalingsappen)
- Accepterede brand-loyalitetsprogrammer
- Prishistorik (sidste 30 dage, hvis din telefon har optaget noget)
- Anbefaling om "bedste tid at tanke" (efter indlæringsfasen — se [Prishistorik](User-da-Price-History-And-Predictions))
- Bedøm tankstationen (★ 1-5) — privat, privat med synkronisering eller delt
- Føj til favoritter
- Opret en prisalarm

AppBar'en øverst er bevidst minimal — tilbage-pil + handlinger. Tankstationens navn og chippen med den billigste pris lå tidligere deroppe, men de duplikerede brand-overskriften i indholdet, så de er fjernet. Heller ingen indflyvningsanimation længere; siden lander rent.

## Widget til startskærmen

Tilføj Tankstellen-widgetten til din Android-startskærm for at få priser med et blik uden at åbne appen.

- Widgetten viser din billigste favorit (eller den nærmeste tankstation) og den aktuelle pris.
- Tryk på widgetten — åbner stationdetaljerne direkte. Ruten er korrekt, uanset om appen var koldstartet eller allerede varm i hukommelsen.
- Tryk på **opdateringsikonet** — henter live-priser i baggrunden uden at åbne appen overhovedet.
- Baggrundspriser opdateres automatisk hver 30. min (under opladning) eller hver time (ellers) under hensyntagen til Doze.

Hvis widgetten viser forældede data, og opdateringsikonet ikke hjælper, så se [Fejlfinding](User-da-Troubleshooting-FAQ#widget-på-startskærmen-opdateres-ikke).

---

**Se også:** [Favoritter og alarmer](User-da-Favorites-And-Alerts) · [Ruteplanlægning](User-da-Route-Planning)
**Næste:** [Favoritter og alarmer →](User-da-Favorites-And-Alerts)
