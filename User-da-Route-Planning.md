# Ruteplanlægning

Find det rigtige tankstop til en planlagt tur — ikke blot "billigst i nærheden", men "billigst undervejs".

## Start en rutesøgning

Fra fanen **Søgning** vælg **Rute**. Indtast:

- **Start** — din aktuelle GPS-lokation, eller indtast en startby/postnummer
- **Destination** — by, postnummer eller koordinater
- **Brændstoftype** — det brændstof, du leder efter
- **Segmentlængde** — hvor langt fra hinanden kandidatstationer skal ligge (50 til 1000 km)
- **Søgestrategi** — se nedenfor

Appen forespørger den offentlige rutetjeneste (OSRM) for at beregne en polyline, sampler derefter kandidat-tankstationer nær polylinen og henter priser for dem.

## De tre strategier

### 🎯 Billigste

Vælger den enkelt tankstation med lavest pris på hele ruten.

Bedst til: lange ture, hvor du kun tanker én gang og ønsker maksimal besparelse.

### ⚖️ Balanceret *(standard)*

Giver hver kandidat en score baseret på en blanding af pris og nærhed til polylinen. En tankstation 5 km uden for ruten, men 10 øre/L billigere, kan vinde; en tankstation 50 km uden for ruten skal være meget billigere for at vinde.

Bedst til: de fleste dagligdagsture, hvor en lille omvej er acceptabel.

### 📏 Uniform

Opdeler ruten i lige lange segmenter og foreslår ét stop pr. segment.

Bedst til: lange grænseoverskridende kørsler, hvor du ved, du skal tanke flere gange.

## Resultater

Resultatlisten viser:

- **Afstand fra start** — hvor langt langs ruten hver tankstation ligger
- **Omvej** — hvor mange ekstra km du tilføjer i forhold til den direkte rute
- **Pris**
- **Besparelse vs. gennemsnit** — sammenlignet med gennemsnittet på ruten
- **Stryg til højre** — åbn tankstationen i din navigationsapp

Skift til **Alle tankstationer**, hvis du vil se hver tankstation langs ruten, ikke kun de bedste stop. Kortet viser polylinen og alle pins.

## Tips

- Sæt **Undgå motorveje** i din profil, hvis du vil have ruten til at foretrække sekundære veje.
- For meget lange ruter (>500 km), giv søgningen et par ekstra sekunder — den sampler mange tankstationer.
- Hvis starten er "auto-GPS" og du går offline, falder rutesøgningen tilbage til de sidst fastlagte koordinater.

## Gemte ruter

Tryk på **Gem rute** på resultatskærmen for at beholde ruten til senere. Gemte ruter vises øverst i rutesøgeformularen; tryk for at køre søgningen igen med friske priser.

---

**Næste:** [EV-opladning →](User-da-EV-Charging)
