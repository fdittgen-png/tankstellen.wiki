# Privatliv, data og synkronisering

Sparkilos privatlivsløfter kan efterprøves, og det er på denne side, du efterprøver dem.

---

## Privatliv som standard

<img src="guide/privacy-dashboard-1.jpg" width="340" alt="Privatlivsoversigtens hoved: dine data tilhører dig, profil, API-nøgler, synkroniseringsstatus">

*Indstillinger → Privatliv og data → **Privatlivsoversigt**. Alt hvad appen har, på én læsbar skærm.*

Konkret:

- **Ingen Google Play Services. Ingen Firebase. Ingen Google Analytics. Ingen reklame-id'er.**
- **Ingen tredjeparts-sporings-SDK'er** — den offentlige `pubspec.yaml` har nul analytics-afhængigheder.
- **Ingen konto påkrævet.** Appen er fuldt funktionsdygtig uden.
- **Local-first.** Alt bliver på telefonen, indtil du slår noget til.
- **Samtykke før behandling**, plus en forklaring i klart sprog *før* hver systemanmodning.
- **Open source, MIT.** Projektets egne test fejler, hvis privatlivspolitikken og koden driver fra hinanden.

### Hvad der faktisk forlader telefonen

| Data | Til hvem | Hvornår | Kan undgås? |
|---|---|---|---|
| Søgekoordinater eller en regionskode | Dit lands officielle prisleverandør | Ved hver live-søgning | Søg på postnummer i stedet for GPS |
| Kortudsnit + IP | Udviklerens EU-fliseproxy, som henter fra OpenStreetMap | Brug af kortet | Slå proxyen fra — så ser OpenStreetMap din IP direkte |
| Din IP | logo.clearbit.com | Kun hvis du slår internetlogoer til | Lad den være slået fra (standard) |
| Rensede nedbrudsspor | Sentry | Kun med *Fejlrapportering* slået til | Fra som standard |
| Dine synkroniserede rækker | Den TankSync-database du har valgt | Kun med TankSync slået til | Fra som standard |

**Din identitet indgår aldrig i en prisforespørgsel**, og udvikleren driver ingen server, der gemmer dine søgninger.

---

## Hvem er dataansvarlig

Det afhænger fuldstændig af, hvordan du bruger TankSync:

| Tilstand | Dataansvarlig |
|---|---|
| **Uden TankSync** *(standard)* | **Kun dig.** Intet ligger på nogen server, udvikleren driver |
| **Dit eget Supabase-projekt** | **Dig** — udvikleren ser det aldrig |
| **En gruppes database** | **Gruppens ejer**, som driver det projekt |
| **Sparkilo Community** | **Udvikleren, Florian DITTGEN** ([fdittgen@gmail.com](mailto:fdittgen@gmail.com)); Supabase, Inc. er databehandler; hostet i EU (AWS eu-central-1, Frankfurt) |

Appen oplyser det gældende tilfælde **før** du forbinder, og igen i oversigten.

---

## Hvad der er gemt på din telefon

<img src="guide/privacy-dashboard-2.jpg" width="340" alt="Data på denne enhed: favoritter, noter, søgeprofiler, cachede poster, API-nøgle, anslået lagerplads">

*Tællere, ikke vage forsikringer. « Vis 5 tomme rækker » folder de kategorier ud, der lige nu er tomme.*

Alt ligger i **krypterede Hive-databaser**; nøglen ligger i Android Keystore / iOS Keychain.

| Boks | Indhold |
|---|---|
| `settings` | Konfiguration, land, sprog, enheder |
| `profiles` | Dine søgeprofiler |
| `favorites` | Gemte stationer med alle deres data |
| `cache` | Cachede API-svar og ruter |
| `priceHistory` | De lokale 30-dages prisregistreringer |
| `price_snapshots` | Snapshots til offline-brug og widgetten |
| `alerts` | Dine advarselsregler |
| `service_reminders` | Servicepåmindelser |
| `obd2Baselines` | Forbrugsbasislinjer pr. køretøj |
| `obd2TripHistory` | Ture: rute, hastighed, sensorer |
| `obd2_supported_pids` / `obd2_negotiated_protocol` | Caches over adapterens kapaciteter |

API-nøgler, GitHub-tokenet og TankSync-sessionen ligger i det hardwarebaserede pengeskab, ikke i Hive.

<img src="guide/privacy-dashboard-3.jpg" width="340" alt="Fortsatte tællere: advarsler, fulgte stationer, ruter, cachede poster, nøgleindikatorer">

*Fortsat — herunder om et nøglefelt er udfyldt, uden nogensinde at vise nøglen.*

---

## Tilladelser

| Tilladelse | Hvorfor | Kan afvises? |
|---|---|---|
| **Placering** *(under brug)* | Søgning i nærheden, rutestart, turoptagelse | Ja — brug et postnummer |
| **Placering** *(« Tillad altid »)* | **Kun** OBD2-automatoptagelse, så ruten fortsætter med skærmen slukket | Ja — start ture manuelt |
| **Bluetooth-søgning + -forbindelse** | Parring af adapteren | Ja — OBD2 er valgfrit |
| **Notifikationer** | Prisadvarsler | Ja — advarsler udløses ikke |
| **Kamera** | OCR på enheden af standere, kvitteringer og QR | Ja — tast i hånden |
| **Internet** | Pris- og kortkald | Påkrævet |

Til og med Android 11 kræver systemet **placering** for enhver Bluetooth-scanning — en platformsregel, ikke et valg om sporing. Enhver tilladelse kan siden tilbagekaldes i systemindstillingerne; den tilhørende funktion holder blot op.

---

## Samtykker

<img src="guide/sync-and-account.jpg" width="340" alt="Synkronisering og konto med punktet Samtykker, der forklarer hvor ture gemmes">

*Samtykker vises med **datoen du gav dem** og den **politikversion du så** — det revisionsspor, GDPR beder om.*

At trække ét tilbage standser den behandling med det samme; tidligere behandling forbliver lovlig. Samtykker til cloud-synkronisering og turdata ligger sammen med de øvrige, så hele billedet er ét sted.

---

## Blokerede brugere

<img src="guide/privacy-dashboard-4.jpg" width="340" alt="Afsnittet blokerede brugere og cloud-synkroniseringsblokken med kontakten for lærte profiler">

*Indhold delt af en blokeret konto skjules på denne enhed. Blokering er lokal — den anmelder ikke kontoen.*

---

## TankSync (valgfri cloud-synkronisering)

Kræver tilvalg. Slået fra betyder, at intet gemmes på nogen server, noget sted.

### Tre opsætningsformer

1. **Sparkilo Community** — den delte database, udvikleren driver (Supabase, EU/Frankfurt). Din konto er en tilfældig UUID; du kan knytte en e-mail til, så du kan nå den fra en anden enhed. Fællesskabets prisrapporter og offentligt delte bedømmelser kan læses af enhver indlogget bruger.
2. **Dit eget Supabase-projekt** — SQL-skemaet og Edge Functions ligger i arkivet. Du er dataansvarlig og beholder fuldt ejerskab.
3. **En gruppes database** — forbind til et projekt drevet af familie eller venner. Den person er dataansvarlig.

### Opsætning

**Indstillinger → Synkronisering & konto → Slå til.** For Community: scan QR-koden fra wikien, eller indsæt URL og anon-nøgle; for eget eller gruppens projekt: indsæt projekt-URL og anon-nøgle. Begge ligger i det hardwarebaserede pengeskab, og endpoints over ren HTTP afvises blankt.

> **Selvhostere:** efter en appopdatering kan skærmen advare om, at dit **skema er forældet**. Kør den tilbudte opsætnings-SQL igen — ellers fejler synkroniseringen af de nyere tabeller **stiltiende**, hvilket er langt værre end en synlig fejl.

### Hvad der synkroniseres

Favoritter · prisadvarsler · ignorerede stationer · bedømmelser (med et privatlivsflag pr. bedømmelse: lokal / privat synkroniseret / offentligt delt) · ruter · køretøjer inklusive stelnummer og adapter-id · tankninger og ladelogger · forbrugsbasislinjer · fællesskabs- og indholdsrapporter du indsender.

**Ture er noget for sig.** Tursynkronisering er tilvalg *selv efter* TankSync er slået til. Slår du den til, synkroniseres kun fremtidige ture, indtil du også trykker **Hent bagud**. På serveren bliver turresuméer, indtil du sletter dem; de detaljerede GPS-prøver ryddes efter 90 dage.

Hver tabel er beskyttet af row-level security: en konto kan kun læse eller slette sine egne rækker. Delte bedømmelser og fællesskabets prisrapporter er de eneste rækker, andre indloggede brugere kan se.

### Konflikter

**Lokalt vinder altid.** Synkronisering tilføjer og opdaterer, men sletter aldrig stiltiende — kun din udtrykkelige sletning udløser en serversletning, som derefter forplanter sig til dine andre enheder.

---

## Eksport, sikkerhedskopi og sletning

<img src="guide/privacy-dashboard-5.jpg" width="340" alt="Eksportér alle data som ZIP, JSON, CSV, gem fejllog og slet alt">

*Fire eksporter og én uigenkaldelig rød knap, alt sammen ét sted.*

| Handling | Hvad du får |
|---|---|
| **Eksportér alle mine data (ZIP)** | Én maskinlæsbar JSON pr. kategori — favoritter, advarsler, profiler, ruter, prishistorik, køretøjer, tankninger, ture med GPS-prøver plus én GPX pr. tur, basislinjer, servicepåmindelser, ladelogger og din samtykkeregistrering — plus hver servertabel, når TankSync er forbundet |
| **Eksportér som JSON / CSV** | Samme indhold i én flad fil |
| **Gem fejllog** | Rensede spor — ingen e-mails, koordinater, nøgler eller tokens — skrevet til Downloads til en fejlrapport. Intet uploades nogensinde automatisk |
| **Slet alt** | Rydder enheden og sætter appen tilbage til førstegangstilstanden. Uigenkaldeligt |

Alle eksporter lander i din **offentlige Downloads**-mappe, så enhver filhåndtering kan finde dem; en besked bekræfter filnavnet.

Vil du have et gendannelsesbart øjebliksbillede frem for en dataeksport, så brug **Indstillinger → Sikkerhedskopi & gendannelse** — se [Indstillingsoversigt](User-da-Settings-Reference#sikkerhedskopi--gendannelse).

---

## Dine rettigheder efter GDPR

Hver rettighed i artikel 15–22 har en knap. Ingen supporthenvendelse nødvendig.

- **Indsigt** — oversigten viser hver kategori på enheden og, når forbundet, hver række i din TankSync-database.
- **Dataportabilitet** — *Eksportér alle mine data*.
- **Berigtigelse** — redigér enhver post på stedet; ændringen synkroniseres, hvis TankSync er slået til.
- **Sletning**
  - *Enhed:* **Slet alt**.
  - *Server:* **Synkronisering & konto → Datatransparens → Slet konto** sletter hver række, du ejer, **i én transaktion** — favoritter, advarsler, ignorerede stationer, pris- og indholdsrapporter, køretøjer, tankninger, ruter, basislinjer, bedømmelser, ture, turdelinger du har givet og modtaget, synkroniseringsindstillinger, sletteregistreringer og din brugerrække — og derefter selve kontoidentiteten, inklusive en tilknyttet e-mail. Kunne en tabel ikke slettes, **siger appen hvilken** i stedet for at påstå succes.
  - *Enkeltposter:* alt kan slettes hver for sig; **Glem alle synkroniserede ture** rydder kun turrækkerne.
- **Tilbagekald samtykke** — Indstillinger → Privatliv og data; behandlingen standser med det samme.
- **Begrænsning / indsigelse** — slå TankSync, tursynkronisering, fliseproxyen eller diagnostik fra; tilbagekald tilladelser i systemindstillingerne.
- **Klage** — til en tilsynsmyndighed, navnlig i dit bopælsland, arbejdsland eller landet for den påståede overtrædelse. Udvikleren vil gerne have chancen for at rette op først: [fdittgen@gmail.com](mailto:fdittgen@gmail.com).

Kan du ikke længere åbne appen, så bed om sletning pr. e-mail fra den adresse, der er knyttet til kontoen. **En anonym konto, der aldrig blev knyttet til en e-mail, kan ikke identificeres af nogen — heller ikke udvikleren — uden den enhed, der oprettede den.** Det er prisen for ikke at bede dig registrere dig.

Fuld tekst: **[Privatlivspolitik v3, 29. august 2026](https://fdittgen-png.github.io/tankstellen/privacy-policy/)**, tilgængelig på alle 23 appsprog. Appen noterer, hvilken version du samtykkede til, og viser politikken igen, hver gang den ændres.

---

<details>
<summary>Helskærmsopslag — privatlivsoversigten, hele siden</summary>

<img src="guide/full/privacy-dashboard.jpg" width="420" alt="Fuld privatlivsoversigt sammensat af fem optagelser">

</details>

---

**Se også:** [Indstillingsoversigt](User-da-Settings-Reference) · [Sådan fungerer Sparkilo → Hvor dine data bor](User-da-How-It-Works#hvor-dine-data-bor)
**Videre:** [Fejlfinding og FAQ →](User-da-Troubleshooting-FAQ)
