# Sparkilo — Brugervejledning (Dansk)

> ℹ️ *Denne side kan halte lidt bagefter de fuldt opdaterede engelske, tyske og franske versioner. De aktuelle facts gælder dog også her: 17 lande, 23 sprog, den centrale Søg-knap i en bundlinje med fanerne Favoritter · Kort · Søg · Brændstof · Ture, Carbon-dashboardet, brændstofomkostningsberegneren og radius-alarmer.*

> *Betal mindre pr. liter. Brænd færre af dem pr. kilometer. Se præcis, hvad du brugte.*

Sparkilo er en gratis open source-app, der **sænker driftsomkostningerne for din bil** — helt uden konto. Den arbejder på tre fronter:

1. **Betal mindre ved pumpen** — live-prissammenligning på brændstof i **17 lande**, rute-bevidst "Bedste stop"-planlægning, prisalarmer og 30-dages prishistorik.
2. **Brænd mindre bag rattet** — optag ture med blot din telefons GPS (ingen hardware nødvendig), eller tilslut en hvilken som helst ELM327-kompatibel OBD-II-adapter for live-coaching, scorer pr. tur og de øjeblikke, der spildte brændstof.
3. **Se hvad du faktisk brugte** — tankningslog (manuel, kvitterings-OCR, OCR af pumpedisplay eller automatisk import ved OBD-II-frakobling), fuld turhistorik med pris pr. tur, CO₂-oversigt og brændstofbudgetprognoser.

Privacy-first, GDPR-kompatibel, ingen reklamer, ingen trackere. Ingen Google Play Services. Ingen Firebase. Dine data ligger på din telefon — en søgning sender kun sine koordinater til landets priskilde, kortet henter fliser, og alt andet (cloudsynkronisering, diagnostik) er tilvalg. Du kan eksportere og slette alt direkte i appen.

<a href="https://play.google.com/store/apps/details?id=de.tankstellen.fuelprices">
  <img alt="Hent på Google Play" src="https://play.google.com/intl/en_us/badges/static/images/badges/en_badge_web_generic.png" height="80"/>
</a>

---

## Hvad er der i denne brugervejledning

| Side | Hvad du lærer |
|---|---|
| [Kom godt i gang](User-da-Getting-Started) | Installer, vælg dit land, konfigurer appen ved første start |
| [Find tankstationer](User-da-Finding-Stations) | Den centrale søge-FAB, kortvisning, filtre, widget til startskærmen |
| [Favoritter og alarmer](User-da-Favorites-And-Alerts) | Gem tankstationer, sæt prisgrænser, opdelt liggende layout |
| [Ruteplanlægning](User-da-Route-Planning) | "Bedste stop" langs ruten, streaming af delresultater |
| [EV-opladning](User-da-EV-Charging) | Find ladestandere, filtrer efter stik og effekt |
| [Forbrug og OBD2](User-da-Consumption-And-OBD2) | GPS-baserede ture, OBD2-turoptagelse, PiP-overlay, automatisk optagelse, tilnærmelsesoverlay |
| [Prishistorik og forudsigelser](User-da-Price-History-And-Predictions) | 30-dages diagrammer, anbefalinger om "bedste tid at tanke" |
| [Privatliv, profiler og synkronisering](User-da-Privacy-Profiles-Sync) | Multi-profil, GDPR-samtykke, TankSync (tilvalg), GDPR-rettigheder: eksportér og slet alt direkte i appen |
| [Fejlfinding og FAQ](User-da-Troubleshooting-FAQ) | Ingen priser vises? Fejl i API-nøgle? OBD2 vil ikke forbinde? |

---

## De 17 understøttede lande

🇩🇪 Tyskland · 🇫🇷 Frankrig · 🇦🇹 Østrig · 🇪🇸 Spanien · 🇮🇹 Italien · 🇩🇰 Danmark · 🇵🇹 Portugal · 🇱🇺 Luxembourg · 🇸🇮 Slovenien · 🇬🇧 Storbritannien · 🇦🇷 Argentina · 🇦🇺 Australien · 🇲🇽 Mexico · 🇰🇷 Sydkorea · 🇨🇱 Chile · 🇬🇷 Grækenland · 🇷🇴 Rumænien

Priserne hentes fra hvert lands officielle offentlige open data-kilde. Tyskland kræver en gratis API-nøgle (fra [tankerkoenig.de](https://creativecommons.tankerkoenig.de/)); de øvrige virker uden videre.

Appen er også oversat til **23 sprog** — bg, cs, da, de, el, en, es, et, fi, fr, hr, hu, it, lt, lv, nb, nl, pl, pt, ro, sk, sl, sv — og vælger automatisk det rigtige ud fra dit systemsprog.

---

## Første gang? Start her

1. Installer appen fra Play Butik eller en direkte APK.
2. Accepter GDPR-/privatlivssamtykket (vises ved første start).
3. Vælg dit land (registreres automatisk fra systemsproget).
4. Indtast de nødvendige API-nøgler (Tyskland).
5. Tryk på den **centrale søge-FAB** i bundlinjen for at finde den billigste tankstation i nærheden.
6. *(Valgfrit, men her vokser besparelserne for alvor)* — åbn fanen **Forbrug** og begynd at optage ture. Du behøver kun en OBD2-adapter på profilen Fuld; profilen Medium optager ture med blot telefonens GPS.

Fortsæt med [Kom godt i gang →](User-da-Getting-Started)
