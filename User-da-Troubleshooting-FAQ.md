# Fejlfinding og FAQ

## "Ingen priser fundet"

1. **Tjek dit land.** Indstillinger → Land. En profil gemt for Tyskland kalder det tyske API; hvis du rejser til Frankrig, skift land.
2. **Tjek forbindelse.** Offline → ingen live-priser. Appen falder tilbage til de cachede sidst kendte priser (markeret forældet i rødt).
3. **Lands-API nedbrud.** Statslige API'er går nogle gange ned. Prøv igen om et par minutter. Tjek [downdetector](https://downdetector.com) eller siden [GitHub Issues](https://github.com/fdittgen-png/tankstellen/issues).
4. **Cache-forældelse.** Træk-ned-for-at-opdatere eller tryk på opdateringsknappen. Appen forsøger API'en igen.

## Tyskland: "API-nøgle mangler" eller "Ugyldig API-nøgle"

- Du skal bruge en **gratis** API-nøgle fra [creativecommons.tankerkoenig.de](https://creativecommons.tankerkoenig.de/).
- Nøgleformatet er en UUID: `00000000-0000-0000-0000-000000000002`.
- Indsæt den i **Indstillinger → API-nøgler → Tyskland**.
- Hvis det stadig fejler, kan nøglen være blevet rate-limiteret af tung brug. Tjenesten rate-limiterer pr. nøgle — del ikke nøgler offentligt.

## Lokation er "ukendt", eller GPS fastlåser aldrig

- Åbn Android Indstillinger → Lokation → slå til. Giv appen **Mens i brug**-tilladelse.
- Indendørs? GPS kan ikke fastlåse indendørs. Gå udenfor eller brug postnummer-søgning i stedet.
- Hvis appen siger *"Kun grov lokation"* — aktivér præcis lokation i systemindstillinger.

## Ruteplanlægning er langsom eller fejler

- Rutetjenesten (OSRM) er offentlig og nogle gange langsom.
- Prøv igen. Appen cacher polylinen, så andet forsøg er normalt øjeblikkeligt.
- Hvis du konsekvent ser timeouts, indsend et issue med det rute-start/-slut, du brugte.

## OBD2-adapter vil ikke forbinde

**Intet fundet under scanning:**

- Bilens tænding skal være **tændt** (tilbehør eller kørestilling, ikke slukket). Motor kørende er fint.
- Adapterens LED skal lyse konstant (blå for de fleste modeller). Hvis den blinker eller er slukket, sæt den i igen.
- Bluetooth skal være aktiveret på telefonen.
- Android 12+: har du givet **Bluetooth Scan** og **Bluetooth Connect**? Åbn Android Indstillinger → Apps → Tankstellen → Tilladelser.
- Android 11-: appen kræver **Lokation**-tilladelse for at opregne BLE-enheder (en OS-særhed — appen registrerer aldrig din lokation til dette).

**Adapter synlig, men forbindelse fejler:**

- Fejl *"Unresponsive"* — billig klon. Vent 30 s, prøv igen. Prøv at starte motoren helt kortvarigt.
- Fejl *"Protocol init failed"* — forfalsket ELM327-chip. Prøv en anden adaptermodel; vLinker FS er en pålidelig billig mulighed.
- Fejl *"Permission denied"* — giv igen i systemindstillinger; nogle Androids glemmer Bluetooth-tilladelser efter genstart.

**Forbinder, men kilometertælleren viser 0 eller forkert:**

- Din bil eksponerer måske ikke PID A6. Appen forsøger igen med PID 31 og producent-Mode 22 (VIN-baseret).
- Nogle ældre europæiske biler (før 2008) eksponerer slet ikke kilometertæller over OBD2. Du bliver nødt til at indtaste den.

## Notifikationer udløses ikke for prisvarsler

- Systemnotifikationer aktiveret? Android Indstillinger → Apps → Tankstellen → Notifikationer → **Tillad**.
- Telefon på ultra-batterisparefunktion? Androids aggressive strømbesparere dræber WorkManager. Whitelist appen: Indstillinger → Batteri → *ikke begrænset*.
- Telefonen var offline på det planlagte tjektidspunkt. Tjekket kører ved næste netværksvindue.
- Prisen er endnu ikke faktisk faldet under tærsklen.

## Startskærm-widget opdateres ikke

- Android begrænser widget-opdateringer til minimum hver 30. minut. Dette er en systempolitik.
- Widgetten bruger samme cache som appen. Åbn appen og træk-ned-for-at-opdatere for at tvinge en opdatering.

## App crasher ved start

- Tjek **Indstillinger → Ryd cache** (via Android-systemindstillinger).
- Hvis crashet fortsætter, indsend et issue med: Android-version, telefonmodel, app-version (fra Indstillinger → Om) og den seneste crash-rapport (appen tilbyder **Rapportér** ved næste start).

## Hvordan sikkerhedskopierer jeg mine data?

**Indstillinger → Data → Eksportér alle data** → JSON-fil. Opbevar den et sikkert sted. Ved geninstallation, *Importér* på samme skærm.

TankSync-brugere behøver ikke gøre dette — data lever på din Supabase-instans.

## Kortet viser grå / tomme fliser

- Sker sporadisk ved svage forbindelser.
- Stryg ned for at opdatere kortet.
- Hvis det fortsætter efter at have lukket og genåbnet appen, kan OpenStreetMap-flise-serverne rate-limitere; prøv igen om et par minutter.

## Hvordan sletter jeg alle mine data?

**Indstillinger → Data → Nulstil app**. Sletter hver lokal Hive-box og rydder sikker lagring. Uigenkaldelig. Hvis du bruger TankSync, slet din serverkonto først: **Indstillinger → TankSync → Slet konto**.

## Kan jeg bruge appen offline?

Delvist. Favoritter virker offline (sidst kendte priser vises). Søgninger kræver et netværkskald — du kan ikke opdage nye tankstationer uden et. Kort cacher fliser, du for nylig har set, så områder, du tidligere har besøgt, indlæses.

---

## Mere hjælp

- **Rapportér en fejl:** [github.com/fdittgen-png/tankstellen/issues](https://github.com/fdittgen-png/tankstellen/issues) — brug Bug Report-skabelonen.
- **Anmod om en funktion:** Feature Request-skabelon, eller diskutér først i [Discussions](https://github.com/fdittgen-png/tankstellen/discussions).
- **Privatlivsspørgsmål:** se [PRIVACY.md](https://github.com/fdittgen-png/tankstellen/blob/master/PRIVACY.md).
