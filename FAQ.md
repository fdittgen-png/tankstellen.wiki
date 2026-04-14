# Frequently Asked Questions

Common questions about installing, using, and contributing to Tankstellen.

---

## General

### What is Tankstellen?
A free, open-source fuel price comparison app for Europe and beyond. It aggregates real-time prices from official government APIs in 11 countries -- no scraping, no tracking, no ads.

### How is it free?
The app is MIT-licensed and built on free / open data sources (government APIs, OpenStreetMap, OpenChargeMap, OSRM, Nominatim). There is no advertising, no telemetry, and no premium tier. Optional features that need a backend (TankSync) use a self-hostable Supabase instance, so you control the costs.

### Why no Google Play Services or Firebase?
Privacy. Google Play Services bring tracking, advertising IDs, and integrations many users don't want. The app is published outside the Play Store ecosystem (alpha track today, public beta in the works) and works completely offline. As a side effect this also makes the app easier to ship to F-Droid and to non-Google Android variants like LineageOS, /e/, and GrapheneOS.

### Does it run on iOS?
Not yet. iOS support is tracked in [#9](https://github.com/fdittgen-png/tankstellen/issues/9) but is currently deferred -- the build, signing, and notification stack all need iOS-specific work and there is no test device in the loop.

---

## API keys

### Which countries need an API key?
Only Germany (Tankerkoenig). All other supported countries -- France, Austria, Spain, Italy, Denmark, Portugal, UK, Argentina, Australia, Mexico -- use open APIs that need no key.

### How do I get a Tankerkoenig key?
Register for free at [creativecommons.tankerkoenig.de](https://creativecommons.tankerkoenig.de/). The form takes about a minute. Paste the resulting UUID into **Settings > API key** in the app, or enter it during the setup wizard.

### What happens if I skip the API key?
You can use the app in **demo mode** -- a small set of sample stations is shown so you can explore the UI without committing. Demo mode is signposted by a yellow "demo data" banner at the top of the search screen.

### Where is my API key stored?
On-device, in `flutter_secure_storage`. On Android that backs onto the Keystore (hardware-backed where available); on Windows it's DPAPI. The key never leaves your device, never appears in logs, and is never written to Hive boxes.

---

## Privacy & Data

### What data does the app collect?
None. There is no analytics, no crash reporter (unless you opt in to Sentry during setup), no advertising identifier, and no telemetry. Sample of what's stored locally: your favorites, ignored stations, profile preferences, and your last-known GPS position. You can review every byte under **Settings > Privacy dashboard**.

### Does the app share my location with anyone?
No. GPS is used only on-device to query the country API for nearby stations. The fuel-price APIs receive coordinates that you searched for (which may be your current position), but rounded for cache key efficiency. Nothing is sent to a Tankstellen-controlled server unless you explicitly enable TankSync.

### What is TankSync?
An optional cloud sync for favorites, alerts, ignored stations, and price history. It's backed by Supabase (Postgres + Row Level Security) and is **self-hostable** -- you run the database, not us. The setup wizard supports both "create new database" and "join existing database" flows.

### Can I export or delete my data?
Yes. **Settings > Privacy dashboard** offers a one-tap "Export to JSON" and "Delete all local data". If you use TankSync, the same screen also lets you wipe your server-side data and disconnect.

---

## Features

### How does the brand filter work?
Each country API returns a free-text "brand" field that varies wildly (`Total`, `TotalEnergies`, `Total Access`, `TOTAL Energies SAS`, ...). The internal **brand registry** maps these strings to canonical brand entries with logos. The criteria sheet then lets you toggle one or more brands; results are filtered client-side against the canonicalised brand.

### What is "driving mode"?
A full-screen, in-car friendly map view with large markers, three big action buttons (Position / Nearest / Exit), wake-lock, and optional voice announcements when a cheap station is nearby. Tap the car icon on the regular map to enter.

### What can I track in the consumption log?
Per fill-up: date, fuel type, litres, total cost, odometer, and free-text notes. Three input methods: manual entry, **receipt scan** (camera + OCR), and **OBD-II import** (reads the odometer over an ELM327 adapter). The app computes L/100km charts per vehicle and feeds the carbon dashboard.

### Why don't I see prices for my country?
Either: (a) the country isn't supported yet (see [[Adding-a-Country]] for how to add it), (b) the API requires a key you haven't entered (currently only Germany), or (c) the API is down -- the search status banner will say "stale cache" or "demo data" in that case.

### Why does a station show "Station indépendante" under the address?
The station has no brand in the upstream API and the address/services heuristic didn't find a brand keyword either (common for small French independents that aren't part of any chain). This is a **label, not a bug** -- it explicitly tells you the station is genuinely unaffiliated with a major network. Prior to this label, brandless stations rendered nothing where the brand should be, which made it impossible to distinguish genuine independents from brand-detection failures.

### Why is the "Signaler un problème" submit button greyed out?
You're in a country where neither reporting backend is configured:
- The **Tankerkoenig complaint endpoint** only accepts reports for German stations and needs a Tankerkoenig API key
- **TankSync community reports** need TankSync to be set up (Settings > TankSync)

If neither is available, the screen shows a banner explaining what's missing and keeps the submit button disabled to prevent silent failures. Set up TankSync to enable community reports in any country, or add a Tankerkoenig API key if you're in Germany.

### Where does the error log end up?
If you've toggled **Error Reporting** on during GDPR consent and the build has a Sentry DSN baked in (official releases do), errors go to Sentry and the maintainer can act on them. Otherwise, and always in parallel, the app records errors locally to a Hive box with a 7-day / 50-entry cap. You can export that log any time from **Settings > Privacy dashboard** with the "Copy error log to clipboard" button, then paste the JSON into a GitHub issue or an email to share with the maintainer. No network is involved unless Sentry is configured and opted-in -- the export button is always available offline.

### My "Others" brand filter is showing stations with known brands like Total / Esso. Why?
That was a bug (tracked and fixed as issue #481). Two causes compounded:
1. The chip-count builder was silently dropping stations with empty brand strings, so the totals didn't add up.
2. The OSM brand enricher was writing whatever OpenStreetMap returned in the `name` field directly to its cache, including garbage values that leaked into the chip strip as mystery labels.

The fix adds a sanitiser that rejects implausible brand strings (too short, phone numbers, opening-hours strings) on both read and write, so historically poisoned cache entries get re-enriched on next search. If you still see the issue after an update, clearing the app's cache from **Settings > Storage & cache > Clear cache** forces a fresh enrichment pass.

---

## Building from source

### Which Flutter version do I need?
Flutter 3.41.5 / Dart 3.11.3. See [[Getting-Started]] for the full toolchain (JDK 17, Android SDK, etc.).

### Why does `flutter pub get` complain about `package_info_plus`?
The package is **pinned to `^8.3.1`** because 9.x breaks plugin registration on Android. Don't bump it without verifying a known Flutter SDK fix exists. See the gotchas list in [CONTRIBUTING.md](https://github.com/fdittgen-png/tankstellen/blob/master/CONTRIBUTING.md).

### Generated files (`.g.dart`, `.freezed.dart`) are out of date after I pulled. What do I do?
```
dart run build_runner build --delete-conflicting-outputs
```
If that still fails, delete `.dart_tool/` first and retry.

### How do I run the network-tagged tests?
They are excluded from CI by default because the upstream APIs are flaky. Run them on demand with:
```
flutter test --tags=network
```

---

## Contributing

### Where do I start?
Read the **For Junior Devs** section in [CONTRIBUTING.md](https://github.com/fdittgen-png/tankstellen/blob/master/CONTRIBUTING.md). It walks you through the cold-start sequence, the feature-first layout, the Riverpod read/watch rules, and the recipe for adding a new feature module.

### How do I add a new country?
See [[Adding-a-Country]] -- it's the most common contribution and the page lists every file you need to touch.

### What's the branching policy?
Branch off `master`, one concern per branch, push and open a PR with a `Closes #N` link. PRs are squash-merged. See the **Branch and PR Workflow** section of CONTRIBUTING.md for the full convention.

### How do I report a bug?
See [[Reporting-Issues]]. The issue templates collect the device, Flutter version, and reproduction steps automatically.
