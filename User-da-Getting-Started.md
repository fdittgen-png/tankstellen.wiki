# Kom godt i gang

## 1. Installer

### Google Play (Android)

Installer Sparkilo fra **[Google Play Butik](https://play.google.com/store/apps/details?id=de.tankstellen.fuelprices)** — den offentlige produktionsudgivelse.

> **Kommer du fra betaen?** Hvis du tilmeldte dig Open Testing-programmet (beta), bliver Google Play ved med at servere dig beta-builds — listen viser appnavnet med et *(beta)*-mærke og en note om "Du er betatester". Sådan skifter du til den **offentlige produktionsversion**:
>
> 1. Åbn [Play-listen](https://play.google.com/store/apps/details?id=de.tankstellen.fuelprices) → tryk under **"Du er betatester"** på **Forlad programmet**.
> 2. **Afinstaller** beta-buildet, og geninstaller det derefter fra Play.
>
> **Vil du have nye funktioner først?** Bliv hellere i beta-programmet — nye builds rulles ud til **beta-kanalen før produktion**, så testere får hver opdatering tidligere.

### F-Droid (Android, Google-frit)

Sparkilo udgiver også et fuldstændig **GMS-frit** build via sit eget F-Droid-arkiv (OpenStreetMap-kort, ingen Google-tjenester, ingen sporing). I F-Droid-appen åbner du **Indstillinger → Arkiver → +** og tilføjer:

```
https://fdittgen-png.github.io/tankstellen/fdroid/repo
```

Søg derefter efter **Sparkilo**, og installer. (Hvis du allerede har Play-buildet installeret, skal du afinstallere det først — F-Droid-buildet er signeret med en anden nøgle, så det kan ikke opdatere oven på Play-versionen.)

### Andre måder at få den på

- **APK** — download en udgivelses-APK fra [GitHub Releases](https://github.com/fdittgen-png/tankstellen/releases).
- **iPhone** — iOS-versionen er i **TestFlight-beta**; bed om en invitation via [GitHub Issues](https://github.com/fdittgen-png/tankstellen/issues), indtil App Store-listen er live.

Ingen konto, ingen tilmelding, ingen e-mail — appen virker fuldt ud, så snart den er installeret.

**Minimum Android:** 7.0 (API 24). **Mål:** Android 15.
**Minimum iOS:** 15.5. **Mål:** iOS 18.

## 2. Første start — GDPR-samtykke

Ved den allerførste start viser appen en dedikeret **GDPR-samtykkeskærm** før al anden brugerflade. Den forklarer hver tilladelse og fortsætter først, når du trykker **Acceptér**.

- **Lokationstilladelse** — kræves for at finde tankstationer i nærheden af dig. Vælg *Mens appen bruges*. Du kan i stedet bruge et postnummer, hvis du foretrækker aldrig at dele GPS.
- **Notifikationer** — kræves kun, hvis du vil have prisalarmer.
- **Diagnostik** — valgfrit og **slået fra som standard**. Nedbrudsrapporter sendes kun til Sentry, hvis du slår *Fejlrapportering* til; ellers sendes intet, og du kan stadig selv *gemme* fejlloggen og vedhæfte den til et GitHub-issue.

Appen viser desuden sin egen korte forklaring **før** systemets dialog for kamera, Bluetooth og notifikationer, så du ved, hvorfor hver tilladelse bedes om. Hvert samtykke er bagefter listet under **Indstillinger → Privatliv og data**, hvor du til enhver tid kan tilbagekalde det. Fuld politik: [Privatlivspolitik v3, 29. august 2026](https://fdittgen-png.github.io/tankstellen/privacy-policy/da/).

Hvis du afviser lokation, kan du stadig søge via postnummer eller ved at vælge en by på kortet.

## 3. Vælg dit land og sprog

Appen registrerer begge automatisk fra dit systemsprog. Hvis registreringen er forkert:

- **Indstillinger → Land** — vælg blandt de 17 understøttede lande.
- **Indstillinger → Sprog** — vælg blandt 23 oversatte sprog (bg, cs, da, de, el, en, es, et, fi, fr, hr, hu, it, lt, lv, nb, nl, pl, pt, ro, sk, sl, sv). Hele brugerfladen opdateres straks.

Når du skifter land, ryddes cachelagrede stationdata, så du får friske resultater for det nye land.

## 4. Vælg en profil (Basis / Medium / Fuld)

Vælg en af tre forudindstillinger under **Indstillinger → Profil** — de samler funktioner, så du ikke skal slå flag til enkeltvis:

- **Basis** — prissøgning, favoritter, alarmer, ruteplanlægning, EV-opladning. Ingen forbrugssporing.
- **Medium** — Basis plus fanen **Forbrug**. Manuelle tankninger *og* turoptagelse via GPS alene (ingen OBD2-hardware nødvendig). Det estimerede L/100 km konvergerer efter 3-8 tankninger via køretøjets kalibreringsmatrix.
- **Fuld** — Medium plus OBD2-turoptagelse (adapter kræves), automatisk optagelse, gamification, loyalitetskort og de haptiske/glide-økocoaches.

Du kan skifte profil når som helst eller slå enkelte funktioner til/fra under **Indstillinger → Funktioner** for at lave en brugerdefineret blanding.

## 5. API-nøgler (kun Tyskland)

De fleste lande virker uden videre. **Tyskland** kræver en gratis API-nøgle, fordi Tankerkoenig-tjenesten har rate limit pr. bruger.

- Åbn [creativecommons.tankerkoenig.de](https://creativecommons.tankerkoenig.de/)
- Klik *Få en API-nøgle*, og udfyld den (korte) formular
- Kopiér nøglen — den ser ud som `00000000-0000-0000-0000-000000000002`
- I appen: **Indstillinger → API-nøgler → Tyskland** → indsæt → *Gem*

Nøglen gemmes i Android Keystore (hardware-bagsikret kryptering) på Android eller i iOS Keychain på iPhone og sendes aldrig andre steder hen end til Tankerkoenig-API'et.

## 6. Din første søgning

Tryk på den **centrale FAB** i bundlinjen — det er den eneste søgeknap på tværs af alle faner, og den ved, hvad den skal gøre, ud fra hvor du befinder dig:

- På fanen **Søgeresultater** eller **Kort** → åbner **Kriterier**-arket, så du kan vælge brændstoftype, radius og udgangspunkt.
- Inde i **Kriterier**-arket → endnu et tryk **kører** søgningen.
- På en hvilken som helst anden fane → springer til Søgning-grenen.

Du får en liste over tankstationer sorteret efter pris (billigst først). Tryk på en tankstation for at se detaljer, åbningstider, accepterede betalingsformer og hente vejvisning. Se [Find tankstationer](User-da-Finding-Stations) for det fulde billede.

## 7. Tilpas startskærmen

Gå til **Indstillinger → Landingsskærm**. Du kan vælge, hvad der åbnes, når du trykker på appikonet:

- **Billigste i nærheden** (standard) — øjeblikkelig søgning med dine seneste kriterier
- **Nærmeste tankstation** — ét resultat, hurtigste rute
- **Favoritter** — direkte til dine gemte tankstationer
- **Kort** — fuldt kort med klyngemarkører

## 8. Enheder

Under **Indstillinger → Enheder** kan du vælge, hvordan afstande, mængder og priser vises. Standarderne varierer pr. land: metrisk (km, L, €/L) i det kontinentale Europa; semi-imperial (mi for afstandsskilte i UK, c/L for AU osv.) hvor det giver mening. Forbrugsenheden (L/100 km, km/L, mpg) er sin egen indstilling under **Enheder & visning**.

## 9. Indstillingerne i et overblik

Indstillingerne er et **træ i to niveauer**: en rod med emnefliser — **Profiler & region · Køretøjer & OBD2 · Kørsel & forbrug · Priser & advarsler · Enheder & visning · Funktioner & brugstilstand · Datakilder & placering · Synkronisering & konto · Privatliv & data · Sikkerhedskopi & gendannelse · Avanceret & udvikler · Om** — og én skærm pr. emne. Et **søgefelt** øverst filtrerer fliserne efter nøgleord (prøv „radius“, „OBD2“, „tema“). Hver parameter har præcis **ét hjem**, og hver flise bærer en rækkeviddemærkat — *denne profil*, *alle profiler* eller *dette køretøj* — så du ved, hvad en ændring påvirker.

To indstillinger, der er værd at kende fra dag ét: **Enheder & visning → Forbrugsenhed** (automatisk efter land — mpg i UK/USA, ellers L/100 km — eller dit eget valg: L/100 km, km/L, mpg) og **Kørsel & forbrug → Vindue for live-forbrug** (tallet „Seneste 5 s“ på optagelsesskærmen; 3, 5, 10 eller 30 s).
---

**Næste:** [Find tankstationer →](User-da-Finding-Stations)
