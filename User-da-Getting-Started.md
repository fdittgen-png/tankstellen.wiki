# Kom godt i gang

## 1. Installér

Installér Tankstellen fra [Google Play Store](https://play.google.com/store/apps/) eller download en release-APK fra [GitHub Releases](https://github.com/fdittgen-png/tankstellen/releases).

**Minimum Android:** 7.0 (API 24). **Mål:** Android 15.

iOS er planlagt, men endnu ikke tilgængeligt.

## 2. Første start — samtykke

Ved første start ser du en samtykkeskærm:

- **Lokationstilladelse** — påkrævet for at finde tankstationer i nærheden. Vælg *Mens appen bruges*. Du kan i stedet bruge et postnummer, hvis du foretrækker aldrig at dele GPS.
- **Notifikationer** — kun nødvendigt, hvis du vil have prisvarsler.
- **Diagnostik** — valgfri. Intet sendes, medmindre du udtrykkeligt trykker *Rapportér problem*.

Hvis du afviser lokation, kan du stadig søge efter postnummer eller vælge en by på kortet.

## 3. Vælg dit land

Appen registrerer automatisk dit land ud fra systemets sprog. Hvis registreringen er forkert, gå til **Indstillinger → Land** og vælg det rigtige. Listen viser kun lande med et fungerende pris-API.

Skift af land rydder cachede tankstationsdata, så du får friske resultater for det nye land.

## 4. API-nøgler (kun Tyskland)

De fleste lande virker uden konfiguration. **Tyskland** kræver en gratis API-nøgle, fordi Tankerkoenig-tjenesten er rate-limiteret pr. bruger.

- Åbn [creativecommons.tankerkoenig.de](https://creativecommons.tankerkoenig.de/)
- Klik på *Get an API key* og udfyld den (korte) formular
- Kopiér nøglen — den ser ud som `00000000-0000-0000-0000-000000000002`
- I appen: **Indstillinger → API-nøgler → Tyskland** → indsæt → *Gem*

Nøglen gemmes i Android Keystore (hardware-understøttet kryptering) og sendes aldrig nogen steder hen undtagen til Tankerkoenig-API'en.

## 5. Din første søgning

Åbn fanen **Søgning**. Du har tre tilstande:

- **I nærheden** — bruger GPS, viser tankstationer inden for din valgte radius
- **Efter postnummer** — indtast et postnummer, vælg brændstoftype, sæt radius
- **Efter by** — indtast et bynavn, vælg fra forslag

Tryk på *Søg*. Du får en liste over tankstationer sorteret efter pris (billigste først). Tryk på en tankstation for at se detaljer, åbningstider, accepterede betalingsmidler og få vejvisning.

## 6. Tilpas startskærmen

Gå til **Indstillinger → Landingsskærm**. Du kan vælge, hvad der åbnes, når du trykker på appens ikon:

- **Billigste i nærheden** (standard) — øjeblikkelig søgning med dine seneste kriterier
- **Nærmeste tankstation** — enkelt resultat, hurtigste rute
- **Favoritter** — direkte til dine gemte tankstationer
- **Kort** — fuldt kort med klyngemarkører

## 7. Enheder

Under **Indstillinger → Enheder** kan du vælge, hvordan afstande, mængder og priser vises. Standarder er pr. land: metrisk (km, L, €/L) i det kontinentale Europa; imperialt (mi, gal) hvor det er relevant.

---

**Næste:** [Find tankstationer →](User-da-Finding-Stations)
