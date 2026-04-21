# Favoritter og prisvarsler

## Favoritter

Markér enhver tankstation som favorit ved at trykke på ★-ikonet på tankstationens detaljeskærm eller på et søgeresultatkort.

Fanen **Favoritter** viser alle dine gemte tankstationer med live-priser. Priser opdateres automatisk, når du åbner fanen (under hensyntagen til den 5-minutters API-cache).

### Hvad gemmes
Hver favorit gemmer tankstationens ID, dens fulde data (adresse, faciliteter, accepterede betalinger osv.) og de seneste priser. På den måde virker favoritter **offline** — de sidst kendte priser vises selv uden netværksforbindelse.

### Sorteringsrækkefølge
- Efter pris (billigste først, standard)
- Efter afstand fra dig
- Alfabetisk

### Stryg-handlinger

På et favoritkort:

- **Stryg til højre** — åbn i din navigationsapp
- **Stryg til venstre** — fjern fra favoritter (med fortryd-snackbar)

### Synkronisering på tværs af enheder

Hvis du aktiverer **TankSync** (se [Privatliv, profiler og synkronisering](User-da-Privacy-Profiles-Sync)), spejles dine favoritter mellem enheder. Synkronisering er local-first: dine lokale ændringer vinder altid ved konflikt.

## Prisvarsler

Et varsel er en regel som "giv mig besked, når E10 på tankstation X falder under 12,30 kr./L". Du kan oprette et fra enhver tankstationsdetaljeside.

### Opret et varsel

1. Tryk på **Opret varsel** på tankstationsdetaljerne.
2. Vælg **brændstoftype**.
3. Sæt **tærskelpris**.
4. Valgfrit: **aktiv mellem** timer (f.eks. kun hverdage 7-9).
5. Gem.

### Hvordan varsler tjekkes

Appen kører en baggrundsopgave:

- Hver **30. minut** hvis din telefon oplades
- Hver **1. time** ellers
- Kun når telefonen har en netværksforbindelse

Baggrundsopgaven henter live-priser for alle tankstationer, du har varsler på, sammenligner hver med tærsklen, og hvis en pris falder under, udløser en **lokal notifikation**. Tryk på notifikationen for at hoppe til tankstationsdetaljerne.

### Batteripåvirkning

Tjekket er et par KB netværkstrafik, kører i en OS-styret baggrundsslot og respekterer Doze-mode. Forventet batteriomkostning er ubetydelig (< 0,5 % pr. dag).

### Stop med at modtage varsler

Åbn **Indstillinger → Varsler**, eller stryg til venstre på varselskortet for at slette det. Du kan også sætte et varsel på pause (kontakt) uden at slette det.

### Bemærkninger og tips

- **Varsler bruger ikke GPS** — kun tankstationens cachede koordinater.
- Tærskler er pr. **brændstoftype**. En enkelt tankstation kan have flere varsler (et for E10, et andet for Diesel).
- Hvis du har deaktiveret notifikationer på systemniveau, vil kontakten i appen ikke udløse. Genaktivér i **Android Indstillinger → Apps → Tankstellen → Notifikationer**.

---

**Næste:** [Ruteplanlægning →](User-da-Route-Planning)
