# Favoritter og prisalarmer

## Favoritter

Markér en hvilken som helst tankstation som favorit ved at trykke på ★-ikonet på stationdetaljerne eller på et søgeresultatkort.

Fanen **Favoritter** viser alle dine gemte tankstationer med live-priser. Priserne opdateres automatisk, når du åbner fanen (under hensyntagen til 5-minutters API-cachen).

### Hvad gemmes
Hver favorit gemmer stationens ID, dens fulde data (adresse, faciliteter, accepterede betalingsformer osv.) og de seneste priser. Sådan virker favoritter **offline** — de senest kendte priser vises også uden netværksforbindelse.

### Sorteringsrækkefølge
- Efter pris (billigst først, standard)
- Efter afstand fra dig
- Alfabetisk

### Strygehandlinger

På et favoritkort:

- **Stryg til højre** — åbn i din navigationsapp
- **Stryg til venstre** — fjern fra favoritter (med fortryd-snackbar)

### Liggende layout og tablet-opdeling

På portræt-telefoner ligger Favoritter og prisalarmer bag et fane-skift øverst på skærmen. På **liggende telefoner** og på **enhver enhed bredere end 600 dp** (de fleste tablets) gengives de to ruder **side om side** med en lodret skillelinje — favoritter til venstre, alarmer til højre. Ingen fane-skift nødvendigt.

Dette gælder både for tankstations- og EV-opladningsfavoritter; den højre rude er alarmlisten under alle omstændigheder.

### Synkronisering mellem enheder

Hvis du aktiverer **TankSync** (se [Privatliv, profiler og synkronisering](User-da-Privacy-Profiles-Sync)), spejles dine favoritter mellem enheder. Synkronisering er local-first: dine lokale ændringer vinder altid ved konflikt. TankSync er **tilvalg**; intet uploades, før du slår kontakten til.

## Prisalarmer

En alarm er en regel som "giv mig besked, når E10 hos tankstation X falder under 1,65 €/L". Du kan oprette en fra en hvilken som helst stationdetaljeside.

### Oprettelse af en alarm

1. Tryk på **Opret alarm** på stationdetaljerne.
2. Vælg **brændstoftype**.
3. Sæt **grænsepris**.
4. Valgfrit: **aktiv mellem** kl. (f.eks. kun hverdage 7-9).
5. Gem.

### Sådan tjekkes alarmer

Appen kører en baggrundsopgave:

- Hver **30. minut**, hvis din telefon er under opladning
- Hver **time** ellers
- Kun når telefonen har netværksforbindelse

Baggrundsopgaven henter live-priser for alle tankstationer, du har alarmer på, sammenligner hver med grænsen, og hvis en pris falder under, udløses en **lokal notifikation**. Tryk på notifikationen for at springe til stationdetaljerne.

### Batteripåvirkning

Tjekket er nogle få KB netværkstrafik, kører i et OS-styret baggrundsslot og respekterer Doze-tilstand. Forventet batteriomkostning er ubetydelig (< 0,5 % pr. dag).

### Stop alarmer

Åbn **Indstillinger → Alarmer**, eller stryg til venstre på alarmkortet for at slette den. Du kan også pause en alarm (kontakt) uden at slette den.

### Noter og tips

- **Alarmer bruger ikke GPS** — kun tankstationens cachelagrede koordinater.
- Grænser er pr. **brændstoftype**. En enkelt tankstation kan have flere alarmer (en for E10, en anden for Diesel).
- Hvis du har slået notifikationer fra på systemniveau, vil knappen i appen ikke udløse noget. Slå til igen i **Android Indstillinger → Apps → Tankstellen → Notifikationer**.

---

**Se også:** [Find tankstationer](User-da-Finding-Stations) · [Prishistorik og forudsigelser](User-da-Price-History-And-Predictions)
**Næste:** [Ruteplanlægning →](User-da-Route-Planning)
