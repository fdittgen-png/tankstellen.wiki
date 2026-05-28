# Ruteplanlægning

Find det rigtige tankstop til en planlagt tur — ikke blot "billigst i nærheden", men "billigst undervejs".

## Start en rutesøgning

Tryk på den **centrale søge-FAB**, og skift udgangspunktet til **Rute** i Kriterier-arket. Indtast:

- **Start** — din aktuelle GPS-position, eller skriv en startby/postnummer
- **Destination** — by, postnummer eller koordinater
- **Brændstoftype** — det brændstof, du leder efter
- **Segmentlængde** — hvor langt fra hinanden kandidatstationerne skal være (50 til 1000 km)
- **Søgestrategi** — se nedenfor

FAB'en forbliver nedtonet, indtil både destinationen og en brændstoftype er udfyldt; endnu et tryk kører så søgningen. Appen forespørger den åbne rutetjeneste (OSRM) for at beregne en polylinje, sampler derefter kandidatstationer nær polylinjen og henter priser for dem.

## Delresultater streames ind

En rute kan krydse flere lande, og ét langsomt lande-API bør ikke få dig til at vente på resten. Rutesøgningen streamer nu **delresultater** — efterhånden som hvert land svarer, dukker dets tankstationer op på listen, og et lille banner viser, hvilke kilder der stadig afventes. Du kan trykke på et billigt resultat, så snart det ankommer, uden at vente på, at det langsomste land bliver færdigt.

## Strategierne

### 🏆 Bedste stop *(standard)*

Bringer **de 3-5 billigste tankstationer langs ruten** frem som rangerede chips øverst i resultatlisten. Omveje holdes små, så chipsene realistisk kan nås. Det er, hvad de fleste bilister vil have: en kort shortliste, ordnet efter pris, klar til at trykke.

### 🎯 Billigste

Vælger den eneste tankstation med den laveste pris på hele ruten.

Bedst til: lange ture, hvor du kun tanker én gang og vil have maksimal besparelse.

### ⚖️ Balanceret

Scorer hver kandidat ud fra en blanding af pris og nærhed til polylinjen. En tankstation 5 km uden for ruten, men 10 c/L billigere, kan vinde; en tankstation 50 km uden for ruten skal være meget billigere for at vinde.

Bedst til: hverdagsture, hvor en lille omvej er acceptabel.

### 📏 Ensartet

Deler ruten i lige store segmenter og foreslår ét stop pr. segment.

Bedst til: langdistance-grænseoverskridende ture, hvor du ved, du vil tanke flere gange.

## Resultater

Resultatlisten viser:

- **Afstand fra start** — hvor langt henne på ruten hver tankstation ligger
- **Omvej** — hvor mange ekstra km du lægger til vs. den lige rute
- **Pris**
- **Besparelse vs. gennemsnit** — sammenlignet med gennemsnittet på ruten
- **Stryg til højre** — åbn tankstationen i din navigationsapp

Skift til **Alle tankstationer**, hvis du vil se hver tankstation langs ruten, ikke kun de bedste stop. Kortet viser polylinjen og alle pins.

## Tips

- Sæt **Undgå motorveje** i din profil, hvis du vil have ruteplanlæggeren til at foretrække sekundære veje.
- Til meget lange ruter (>500 km) skal du give søgningen et par ekstra sekunder — den sampler mange tankstationer pr. land.
- Hvis start er "auto-GPS", og du går offline, falder rutesøgningen tilbage til de senest faste koordinater.
- En rute, der krydser 3+ lande, vil fyldes gradvist op — banneret med delresultater fortæller dig, hvilke API'er der stadig svarer.

## Gemte ruter

Tryk på **Gem rute** på resultatskærmen for at beholde ruten til senere. Gemte ruter vises øverst på rutesøgningsformularen; tryk for at køre søgningen igen med friske priser.

---

**Se også:** [Find tankstationer](User-da-Finding-Stations) · [Favoritter og alarmer](User-da-Favorites-And-Alerts)
**Næste:** [EV-opladning →](User-da-EV-Charging)
