# Privatliv, profiler og synkronisering

## Privatliv som standard

Tankstellen er privatliv-først. Konkret betydning:

- **Ingen Google Play Services.** Ingen Firebase. Ingen Google Analytics.
- **Ingen tredjeparts-sporings-SDK'er.** Tjek `pubspec.yaml` i kildekoden — nul analytics-afhængigheder.
- **Ingen konto krævet.** Appen virker fuldt ud uden tilmelding.
- **Ingen dataindsamling.** Intet forlader din telefon, medmindre du udtrykkeligt aktiverer synkronisering eller trykker "Rapportér problem".
- **Open source.** MIT-licens. Verificér privatlivspåstanden selv.

## Hvilke data er på din telefon

Alt, hvad appen bruger, gemmes lokalt i krypterede Hive-databaser:

| Box | Indhold | Krypteret? |
|---|---|---|
| `settings` | App-konfiguration, land, sprog, enheder | Ja (AES) |
| `profiles` | Dine søgeprofiler | Ja |
| `favorites` | Gemte tankstationer + deres data | Ja |
| `cache` | Cachede API-svar, ruter | Ja |
| `priceHistory` | 30-dages lokale prisregistreringer | Ja |
| `alerts` | Dine prisvarselsregler | Ja |
| `obd2Baselines` | Forbrugs-baselines pr. køretøj | Nej (ikke-PII) |
| `obd2TripHistory` | OBD2-turlogger | Nej (ikke-PII) |

API-nøgler (Tyskland, OpenChargeMap, Supabase) gemmes i Android Keystore (hardware-understøttet), ikke i Hive.

## Tilladelser forklaret

| Tilladelse | Hvorfor | Kan jeg afvise? |
|---|---|---|
| **Lokation** (mens i brug) | Nærmeste søgning, rute-start | Ja — brug postnummer i stedet |
| **Bluetooth Scan + Connect** | OBD2-adapter-parring | Ja — OBD2 er valgfri |
| **Notifikationer** | Prisvarsler | Ja — varsler vil ikke udløse |
| **Kamera** | OCR-pumpedisplay-scanning | Ja — indtast manuelt |
| **Internet** | API-kald for priser | Påkrævet |

Appen anmoder **aldrig** om baggrundslokation.

## Profiler

En **profil** er et bundt af præferencer: land, standard brændstoftype, radius, landingsskærm, enheder, foretrukne faciliteter, køretøj. Brug profiler, hvis du skifter kontekst ofte:

- "Hjemme" — Tyskland, E10, 10 km radius, favoritter som landing
- "Arbejdspendling" — Frankrig, Diesel, 25 km radius, billigste som landing
- "Ferie" — Spanien, E95, kort-landing, Apple Pay-filter slået til

Skift profiler fra **Indstillinger → Profiler** eller via profil-chippen øverst til højre.

Du har altid mindst én profil — appen opretter en standardprofil ved første start.

## TankSync (valgfri cloud-synkronisering)

TankSync er en **valgfri** Supabase-backend, der spejler dine favoritter, varsler, ignorerede tankstationer og bedømmelser på tværs af enheder. Det er opt-in. Deaktiveret = intet forlader din telefon.

### To måder at bruge det på

1. **Fællesskabsinstans** — et delt Supabase-projekt vedligeholdt af fællesskabet. Anonym autentifikation. Simpel opsætning.
2. **Selvhostet** — installér din egen Supabase-instans (SQL-skemaet + Edge Functions findes i repoet). Du bevarer **fuldt ejerskab af dataene**, og der er ingen tredjepart overhovedet.

### Opsætning

**Indstillinger → TankSync → Aktivér**. Derefter:

- **Fællesskab:** scan QR-koden fra wikien, eller indsæt URL + anon-nøgle manuelt.
- **Selvhostet:** indsæt din projekt-URL + anon-nøgle.

Anon-nøglen gemmes i Android Keystore.

### Hvad synkroniseres

- Favoritter (tankstationer)
- Prisvarsler
- Ignorerede tankstationer
- Bedømmelser (med privatlivsflag pr. bedømmelse: lokal / privat-synkroniseret / offentligt delt)

### Konfliktløsning

**Lokalt vinder altid.** Hvis du ændrer en favorit på to telefoner samtidigt, er den sidste skrivning til hver telefon den autoritative for den telefon. Synkronisering tilføjer/ændrer, men sletter aldrig lydløst — kun din eksplicitte sletningshandling udløser en serverside-sletning.

## Dataeksport og nulstilling

**Indstillinger → Data**:

- **Eksportér alle data** → én JSON-fil, du kan arkivere
- **Eksportér prishistorik** → CSV
- **Nulstil app** → sletter hver lokal box og rydder sikker lagring. Uigenkaldelig.

## Rettigheder under GDPR

Da ingen personlige data forlader appen som standard, opfyldes GDPR-retten-til-sletning ved at afinstallere eller ved **Nulstil app**. Hvis du bruger TankSync, gå til **Indstillinger → TankSync → Slet konto** for at slette dine serverside-data før afinstallation.

Se [PRIVACY.md](https://github.com/fdittgen-png/tankstellen/blob/master/PRIVACY.md) for den fulde privatlivspolitik.

---

**Næste:** [Fejlfinding og FAQ →](User-da-Troubleshooting-FAQ)
