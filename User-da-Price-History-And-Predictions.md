# Prishistorik og forudsigelser

## Hvad appen registrerer

Hver gang du søger en tankstation, registrerer appen den aktuelle pris lokalt på din telefon. Over tid opbygger dette en **30-dages prishistorik** pr. tankstation.

Ingen prisdata sendes nogen steder hen. Registrering sker kun på din enhed.

**Dedup:** kun én registrering pr. tankstation pr. time. Hvis du søger den samme tankstation fem gange på 10 minutter, får historikken kun én post.

**Opbevaring:** registreringer ældre end 30 dage slettes automatisk.

## Visning af historik

Åbn en tankstationsdetaljeside. Under aktuel-pris-blokken ser du:

- **Timediagram** — gennemsnitspris for hver time på dagen, baseret på de sidste 30 dage
- **Ugedagsdiagram** — gennemsnitspris for hver ugedag
- **Min / Maks / Gns. / Tendens** — oversigtsstatistik

Den **billigste** time/dag er fremhævet i grønt, den dyreste i rødt.

## Anbefaling om "bedste tidspunkt at tanke"

Hvis appen har set nok prisændringer, vil den vise et banner som:

> 💡 **Priser falder typisk tirsdag 18:00-20:00** — spar ~24 øre/L

Dette er en simpel, ærlig anbefaling baseret på mønsteret i din historik, ikke en forudsigelse af fremtiden.

## Indlæringsfasen

For at undgå at give støjende eller vildledende råd vises anbefalingen først, når appen har set **mindst 10 prisregistreringer** for den tankstation i de sidste 30 dage. Under den tærskel forbliver banneret skjult.

Hvor lang tid tager det, før banneret vises?

- Hvis du søger denne tankstation **ofte** (dagligt eller fra favoritter), forvent ~10 dage.
- Hvis tankstationen også er del af et **prisvarsel**, registrerer baggrundsopgaven priser hver 30.-60. minut — indlæringsfasen fuldføres på få timer.
- Hvis tankstationen hverken er favorit eller varsel, sker registreringer kun, når du søger den manuelt — det kan tage uger.

**Tip:** tilføj en tankstation til dine favoritter eller opret et varsel for at fremskynde indlæringsfasen.

## Hvorfor er der intet banner for min favorit?

Mest almindelige årsager:

1. **Ikke nok historik endnu** — vent på at baggrundsopgaven fuldfører flere kørsler.
2. **Priser har ikke varieret meningsfuldt** — hvis maks-til-min-gabet over de 30 dage er under 0,1 øre/L, vises ingen anbefaling (det ville ikke være værd at handle på).
3. **Tankstation har kun én brændstoftype registreret** — banneret pr. brændstoftype kræver mindst 10 prøver af det brændstof.

## Hvad algoritmen *ikke* gør

Ærlig oplysning:

- Det er **ikke en prognose**. Den forudsiger ikke morgendagens pris; den opsummerer, hvad der er sket i de sidste 30 dage.
- Den er **ikke vejr- eller oliemarkedsbevidst**.
- Den bruger **ikke** andre brugeres data. Din telefon, din historik.

Hvis du vil have en ægte markedsprognose, følg dit lands brændstofprisnyheder. Appens opgave her er at spotte mønstre **i dine lokale data** — f.eks. dit regionale mandagmorgens-påslag.

## Eksport

Gå til **Indstillinger → Data → Eksportér prishistorik** for at få en CSV med hver registrering: tankstation, brændstof, pris, tidsstempel. Nyttigt, hvis du vil bygge din egen analyse.

---

**Næste:** [Privatliv, profiler og synkronisering →](User-da-Privacy-Profiles-Sync)
