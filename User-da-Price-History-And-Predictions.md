# Prishistorik og forudsigelser

## Hvad appen registrerer

Hver gang du søger en tankstation, registrerer appen den aktuelle pris lokalt på din telefon. Med tiden bygger det en **30-dages prishistorik** pr. tankstation op.

Ingen prisdata sendes nogen steder hen. Registrering sker kun på din enhed.

**Dedup:** kun én registrering pr. tankstation pr. time. Hvis du søger den samme tankstation fem gange på 10 minutter, får historikken kun én post.

**Bevaring:** registreringer ældre end 30 dage slettes automatisk.

## Visning af historik

Åbn en stationdetaljeside. Under den aktuelle prisblok vil du se:

- **Time-diagram** — gennemsnitspris for hver time på døgnet, baseret på de seneste 30 dage
- **Ugedags-diagram** — gennemsnitspris for hver ugedag
- **Min / Maks / Gns / Tendens** — opsummerende statistikker

Den **billigste** time/dag fremhæves med grønt, den dyreste med rødt.

## Anbefaling om "bedste tid at tanke"

Hvis appen har set nok prisændringer, viser den et banner som:

> 💡 **Priserne falder typisk tirsdag 18:00-20:00** — spar ~3,2 c/L

Dette er en enkel, ærlig anbefaling baseret på mønsteret i din historik, ikke en forudsigelse af fremtiden.

## Indlæringsfasen

For ikke at give støjende eller misvisende råd vises anbefalingen kun, når appen har set **mindst 10 prisregistreringer** for den tankstation i de seneste 30 dage. Under den tærskel forbliver banneret skjult.

Hvor længe varer det, før banneret dukker op?

- Hvis du søger denne tankstation **ofte** (dagligt eller fra favoritter), så regn med ~10 dage.
- Hvis tankstationen også er del af en **prisalarm**, registrerer baggrundsopgaven priser hver 30.-60. minut — indlæringsfasen er overstået på få timer.
- Hvis tankstationen hverken er en favorit eller en alarm, sker registreringer kun, når du søger den manuelt — kan tage uger.

**Tip:** føj en tankstation til dine favoritter, eller opret en alarm for at fremskynde indlæringsfasen.

## Hvorfor er der ikke et banner for min favorit?

De mest almindelige årsager:

1. **Endnu ikke nok historik** — vent på, at baggrundsopgaven har kørt flere gange.
2. **Priserne har ikke varieret meningsfuldt** — hvis spændet fra maks til min over de 30 dage er under 0,1 c/L, vises ingen anbefaling (det ville ikke være værd at handle på).
3. **Tankstationen har kun én registreret brændstoftype** — banneret pr. brændstoftype kræver mindst 10 prøver af det brændstof.

## Hvad algoritmen *ikke* gør

Ærlig oplysning:

- Det er **ikke en prognose**. Den forudsiger ikke morgendagens pris; den opsummerer, hvad der er sket de seneste 30 dage.
- Den er **ikke vejr- eller oliemarkedsbevidst**.
- Den bruger **ikke** andre brugeres data. Din telefon, din historik.

Hvis du vil have en ægte markedsprognose, så følg dit lands brændstofprisnyheder. Appens job her er at spotte mønstre **i dine lokale data** — f.eks. dit regionale mandag-morgentillæg.

## Eksport

Gå til **Indstillinger → Data → Eksportér prishistorik** for at få en CSV-fil med hver registrering: tankstation, brændstof, pris, tidsstempel. Filen gemmes i din enheds offentlige **Downloads**-mappe, så en hvilken som helst filhåndtering kan hente den.

---

**Se også:** [Find tankstationer](User-da-Finding-Stations) · [Favoritter og alarmer](User-da-Favorites-And-Alerts)
**Næste:** [Privatliv, profiler og synkronisering →](User-da-Privacy-Profiles-Sync)
