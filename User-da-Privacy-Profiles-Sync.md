# Privatliv, profiler og synkronisering

## Privatliv som standard

Sparkilo er privacy-first og bygget **local-first**. Konkret betydning:

- **Ingen Google Play Services.** Ingen Firebase. Ingen Google Analytics. Ingen reklame-id'er.
- **Ingen tredjeparts sporings-SDK'er.** Tjek `pubspec.yaml` i kildekoden — nul analyse-afhængigheder.
- **Ingen konto krævet.** Appen virker fuldt ud uden tilmelding.
- **Local-first.** Alt, hvad appen ved om dig, ligger på din telefon. Det eneste, der forlader den, er det, en søgning eller et kort har brug for — plus det, du udtrykkeligt slår til:
  - **Søgning** sender dine søgekoordinater (eller region) til den officielle prisdatakilde for det land, du befinder dig i — aldrig din identitet. De gemmes ikke på nogen server, som udvikleren driver.
  - **Kortet** henter sine fliser via en **flise-proxy**, som udvikleren driver (Supabase, hostet i EU). Proxyen modtager kortudsnittet og din IP-adresse, henter fliserne fra OpenStreetMap og beholder intet ud over almindelige serverlogs (7 dage). Slå den fra under **Indstillinger → Privatliv** (F-Droid-builden bruger den aldrig), så kommer fliserne direkte fra tile.openstreetmap.org i stedet.
  - **Mærkelogoer** er pakket med i appen. Indlæsning fra internettet (logo.clearbit.com, som ville se din IP-adresse) er **slået fra**, medmindre du aktiverer det under **Indstillinger → Privatliv**.
  - **Diagnostik** er **tilvalg**. Nedbrudsrapporter og ydelsesspor sendes kun til Sentry, hvis du slår kontakten *Fejlrapportering* til; sporene renses først for e-mails, koordinater og tokens.
  - **TankSync** (cloudsynkronisering) er tilvalg — se nedenfor.
- **GDPR-samtykke ved første start**, plus en forklaring i klart sprog **før** systemets tilladelsesdialog for kamera, Bluetooth og notifikationer.
- **Open source.** MIT-licens. Verificér hver påstand selv — appens egne tests fejler, hvis privatlivspolitikken og koden glider fra hinanden.

## Hvem er ansvarlig (dataansvarlig efter GDPR)

Hvem der er den "dataansvarlige" for dine data efter GDPR, afhænger af, hvordan du bruger TankSync:

| Tilstand | Dataansvarlig |
|---|---|
| **Ingen TankSync** (standard) | **Kun dig.** Intet gemmes på nogen server, som udvikleren driver. |
| **Privat database** | **Dig** — du forbinder dit eget Supabase-projekt; udvikleren ser aldrig de data. |
| **Deltag i en gruppe** | **Gruppeejeren** — den person (familie, venner), der driver det delte Supabase-projekt, du deltager i. |
| **Sparkilo Community** | **Udvikleren, Florian DITTGEN** ([fdittgen@gmail.com](mailto:fdittgen@gmail.com)). Supabase, Inc. er databehandler; databasen er hostet i EU (AWS eu-central-1, Frankfurt). |

Appen fortæller dig, hvilket tilfælde der gælder, før du forbinder, og viser det igen under **Indstillinger → Privatlivsoversigt**.

## Hvilke data der ligger på din telefon

Alt, hvad appen bruger, gemmes lokalt i krypterede Hive-databaser (nøglen ligger i Android Keystore / iOS Keychain):

| Box | Indhold | Krypteret? |
|---|---|---|
| `settings` | Appkonfiguration, land, sprog, enheder | Ja (AES) |
| `profiles` | Dine søgeprofiler | Ja |
| `favorites` | Gemte tankstationer + deres data | Ja |
| `cache` | Cachelagrede API-svar, ruter | Ja |
| `priceHistory` | 30-dages lokale prisregistreringer | Ja |
| `price_snapshots` | Cachelagrede pris-snapshots til offline-brug og widgetten | Ja |
| `alerts` | Dine prisalarmregler | Ja |
| `service_reminders` | Dine servicepåmindelser | Ja |
| `obd2Baselines` | Forbrugsbaselines pr. køretøj | Ja (AES) |
| `obd2TripHistory` | OBD2 + GPS-turlogs (rute, hastighed, sensorer) | Ja (AES) |
| `obd2_supported_pids` | Hvilke OBD2-datapunkter din bil svarer på (adaptercache) | Ja |
| `obd2_negotiated_protocol` | Den OBD2-protokol, der er forhandlet med din adapter | Ja |

API-nøgler (Tyskland, OpenChargeMap, Supabase), dit GitHub-token og TankSync-sessionen gemmes i Android Keystore (hardware-bagsikret) eller iOS Keychain, ikke i Hive.

## Tilladelser forklaret

| Tilladelse | Hvorfor | Kan jeg afvise? |
|---|---|---|
| **Lokation** (mens i brug) | Søgning i nærheden, rutestart, turoptagelse | Ja — brug postnummer i stedet |
| **Lokation** (baggrund, "Tillad altid") | Kun til OBD2-**automatisk optagelse**, givet separat pr. køretøj, så ruten fortsat optages med slukket skærm | Ja — start ture manuelt i stedet |
| **Bluetooth Scan + Connect** | OBD2-adapterparring | Ja — OBD2 er valgfrit |
| **Notifikationer** | Prisalarmer | Ja — alarmer udløses ikke |
| **Kamera** | OCR-skanning af pumpedisplay / kvittering (på enheden) | Ja — skriv manuelt |
| **Internet** | API-kald for priser | Påkrævet |

Før systemets dialog for **kamera**, **Bluetooth** og **notifikationer** viser appen sin egen korte forklaring: hvorfor den har brug for tilladelsen, og hvad der sker, hvis du afviser — du bestemmer altid selv i systemdialogen. Du kan tilbagekalde enhver tilladelse senere i enhedens indstillinger; den tilhørende funktion stopper blot.

## Profiler

En **profil** er en bundt af præferencer: land, standard-brændstoftype, radius, landingsskærm, enheder, foretrukne faciliteter, køretøj, tilnærmelsesradius. Brug profiler, hvis du ofte skifter kontekst:

- "Hjemme" — Tyskland, E10, 10 km radius, favoritter som landing
- "Pendling" — Frankrig, Diesel, 25 km radius, billigste som landing
- "Ferie" — Spanien, E10, kortlanding, Apple Pay-filter til

Skift profil under **Indstillinger → Profiler** eller via profil-chippen i øverste højre hjørne.

Du har altid mindst én profil — appen opretter en standardprofil ved første start.

Profiler bærer også præferencerne for **tilnærmelsesoverlayet** (radius i km + nærmeste vs. billigste i radius). Se [Forbrug og OBD2 → Tilnærmelsesoverlay](User-da-Consumption-And-OBD2#tilnærmelsesoverlay).

## Privatlivsoversigt

**Indstillinger → Privatlivsoversigt** er det ene sted, hvor du ser alt, appen indeholder om dig — hver kategori gemt på enheden og, når TankSync er forbundet, hver række i din TankSync-database — og hvor eksport, sletning og diagnostik-fladerne ligger.

### Gem fejllog

Knappen til fejlloggen er mærket **Gem** (den hed tidligere "Kopiér"). Når der trykkes, skriver appen de seneste fejlspor — saneret, ingen e-mails, ingen GPS-koordinater, ingen API-nøgler eller tokens — til en enkelt fil i din offentlige **Downloads**-mappe via systemets del-/gemme-ark. Derfra kan du vedhæfte den til et GitHub-issue, når du rapporterer en fejl. Intet uploades automatisk.

Et clipboard-fallback bruges på platforme, hvor gemningen mislykkes, så handlingen aldrig stiltiende gør intet.

### Test af tilnærmelsesoverlay

En knap mærket **Test af tilnærmelsesoverlay** skubber en syntetisk in-radius-tilstand i **30 sekunder**. Hvis en tur optages (eller du starter en), skifter PiP-flisen til prislayoutet for den teststation, lader dig bekræfte, at den gengives, og rydder automatisk.

Brug dette til at bekræfte, at tilnærmelsesoverlayet virker på din enhed — uden faktisk at skulle køre forbi en rigtig tankstation for at teste det.

### Eksporter havner i Downloads

Ud over Gem-knappen skriver alle dataeksporter (den fulde eksport-ZIP, prishistorik-CSV, tur-GPX) til den offentlige Downloads-mappe, så enhver filhåndtering kan hente dem. Snackbaren på skærmen bekræfter gemningen og viser filnavnet.

## TankSync (valgfri cloudsynkronisering)

TankSync er en **valgfri** Supabase-backend, der spejler udvalgte data mellem dine enheder. Det er **tilvalg**. Deaktiveret = intet gemmes på nogen server. Hele brugerfladen er oversat på tværs af alle 23 understøttede sprog.

### Tre måder at bruge det på

1. **Sparkilo Community** — den delte database, som udvikleren driver (Supabase, EU / Frankfurt). Anonym autentificering: din konto er et tilfældigt UUID; du kan valgfrit knytte en e-mailadresse til, så du kan finde kontoen igen fra en anden enhed. Community-prisrapporter og offentligt delte bedømmelser kan læses af alle indloggede brugere.
2. **Privat database** — udrul dit eget Supabase-projekt (SQL-skemaet + Edge Functions ligger i repoet). Du er dataansvarlig og beholder **fuldt ejerskab af data**; udvikleren ser dem aldrig.
3. **Deltag i en gruppe** — forbind Supabase-projektet hos en, du kender (familie, venner). Den person er dataansvarlig for den delte database.

### Opsætning

**Indstillinger → TankSync → Aktivér**. Derefter:

- **Sparkilo Community:** scan QR-koden fra wikien, eller indsæt URL + anon-nøgle manuelt.
- **Privat database / gruppe:** indsæt projekt-URL + anon-nøgle.

Anon-nøglen og din session gemmes i Android Keystore / iOS Keychain. Ukrypterede HTTP-endepunkter afvises.

### Hvad der synkroniseres

- Favoritter (tankstationer)
- Prisalarmer
- Ignorerede tankstationer
- Bedømmelser (med privatlivsflag pr. bedømmelse: lokal / privat-synkroniseret / delt offentligt)
- Ruter
- Køretøjer — inklusive stelnummer (VIN) og OBD2-adapterens id
- Tankninger (dato, station, liter, pris, kilometerstand) og opladningslogs
- OBD2-forbrugsbaselines
- **Ture** — OBD2 + GPS-ture **med deres GPS-samples**. **Tursynkronisering er tilvalg, selv efter at TankSync er aktiveret** — slå kontakten til under **Indstillinger → TankSync → Synk. ture**, hvis du vil have dem spejlet. Slået fra som standard; hvis du senere slår den til, synkroniseres kun fremtidige ture, indtil du også trykker på **Bagudfyld**. Serveren beholder tur-resuméer, indtil du sletter dem; de detaljerede GPS-samples fjernes 90 dage efter turen.
- Community-prisrapporter og indholdsanmeldelser, du indsender (gemt under dit pseudonyme id)

Hver tabel er beskyttet af rækkeniveau-sikkerhed: en konto kan kun læse eller slette sine egne rækker. Delte bedømmelser og community-prisrapporter er de eneste rækker, andre indloggede brugere kan se.

### Konfliktløsning

**Lokal vinder altid.** Hvis du ændrer en favorit på to telefoner samtidigt, er den seneste skrivning til hver telefon kanonisk for den telefon. Synkronisering tilføjer/ændrer, men sletter aldrig stiltiende — kun din eksplicitte slette-handling udløser en serverside-sletning, og sletninger spredes til dine andre enheder.

## Dataeksport og sletning

**Indstillinger → Privatlivsoversigt**:

- **Eksportér alle mine data** → én ZIP med en maskinlæsbar JSON pr. kategori — favoritter, alarmer, profiler, ruter, prishistorik, køretøjer, tankninger, ture med deres GPS-samples plus én GPX pr. tur, baselines, servicepåmindelser, opladningslogs og din samtykkehistorik — plus en JSON-eksport af hver servertabel, når TankSync er forbundet. Gemt i Downloads.
- **Eksportér prishistorik** → CSV gemt i Downloads.
- **Slet alle data** → sletter **alt** på enheden — profiler, favoritter, alarmer, prishistorik, cachelagrede priser, køretøjer, tankninger, optagede ture og deres GPS-samples, OBD2-baselines og adaptercaches, servicepåmindelser, præstationer, fejlspor, API-nøgler, tokens og startskærm-widgettens data — og sætter appen tilbage til førstestart-tilstanden. Uigenkaldelig.

## Dine rettigheder under GDPR

Hver rettighed efter GDPR artikel 15–22 har en knap i appen — ingen supporthenvendelse nødvendig:

- **Indsigt** — **Indstillinger → Privatlivsoversigt** viser hver kategori gemt på enheden og, når forbundet, hver række i din TankSync-database.
- **Eksport (dataportabilitet)** — **Privatlivsoversigt → Eksportér alle mine data** (ZIP'en beskrevet ovenfor).
- **Berigtigelse** — redigér enhver post direkte i appen; ændringen synkroniseres, hvis TankSync er slået til.
- **Sletning**
  - *På enheden:* **Privatlivsoversigt → Slet alle data** (se ovenfor).
  - *På serveren:* **TankSync → Datagennemsigtighed → Slet konto** sletter hver række, du ejer, i **én transaktion** — favoritter, alarmer, ignorerede tankstationer, prisrapporter, indholdsanmeldelser, køretøjer, tankninger, ruter, baselines, bedømmelser, ture, turdelinger, du har givet eller modtaget, ventetids-pings, synkroniseringsindstillinger, sletningsregistreringer og din brugerrække — og sletter derefter selve kontoidentiteten, inklusive enhver tilknyttet e-mailadresse. Hvis en tabel ikke kunne slettes, fortæller appen dig **hvilken** i stedet for at påstå succes. Kan ikke fortrydes.
  - *Enkelte poster:* hver favorit, alarm, hvert køretøj, hver tankning, tur, prisrapport og indholdsanmeldelse kan slettes for sig; **Glem alle synkroniserede ture** skrubber kun tur-rækkerne og lader resten være intakt.
- **Tilbagekald samtykke** — **Indstillinger → Privatliv og data** lister hvert samtykke, du har givet (lokation, TankSync, tursynkronisering, diagnostik, online VIN-afkodning, …), med datoen og den politikversion, du så. Slå ét fra, og appen stopper den tilhørende behandling med det samme; tidligere behandling forbliver lovlig.
- **Begrænsning / indsigelse** — slå TankSync, tursynkronisering, flise-proxyen eller diagnostik fra under Indstillinger; tilbagekald tilladelsen til lokation, Bluetooth, kamera eller notifikationer i enhedens indstillinger.
- **Klage** — du kan indgive en klage til en tilsynsmyndighed, især i det EU-medlemsland, hvor du har dit sædvanlige opholdssted, dit arbejdssted eller hvor den påståede overtrædelse fandt sted. Udvikleren ville sætte pris på muligheden for at håndtere din bekymring først: [fdittgen@gmail.com](mailto:fdittgen@gmail.com).

Hvis du ikke længere har adgang til appen, kan du anmode om sletning pr. e-mail fra den adresse, der er knyttet til din konto. En anonym konto, der aldrig blev knyttet til en e-mail, kan ikke identificeres af nogen — heller ikke udvikleren — uden den enhed, den blev oprettet på.

Den fulde tekst er **[Privatlivspolitik v3, 29. august 2026](https://fdittgen-png.github.io/tankstellen/privacy-policy/da/)** (på dansk; [engelsk original](https://fdittgen-png.github.io/tankstellen/privacy-policy/) og alle 23 app-sprog). Appen registrerer den version, du samtykkede til, og viser politikken igen, når den ændres.

---

**Se også:** [Kom godt i gang](User-da-Getting-Started) (GDPR-samtykke ved første start) · [Forbrug og OBD2](User-da-Consumption-And-OBD2) (tilnærmelsesoverlay)
**Næste:** [Fejlfinding og FAQ →](User-da-Troubleshooting-FAQ)
