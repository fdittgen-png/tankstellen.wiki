# Privacy, Profiles & Sync

## Privacy by default

![Privacy Dashboard — your data belongs to you: see, export or delete everything the app stores](screenshots/privacy-dashboard.png)

Sparkilo is privacy-first and built **local-first**. Concrete meaning:

- **No Google Play Services.** No Firebase. No Google Analytics. No advertising identifiers.
- **No third-party tracking SDKs.** Check `pubspec.yaml` in the source — zero analytics dependencies.
- **No account required.** The app works fully without sign-up.
- **Local-first.** Everything the app knows about you lives on your phone. The only things that go out are what a search or a map needs, plus whatever you explicitly switch on:
  - **Searching** sends your search coordinates (or region) to the official price data source of the country you are in — never your identity. They are not stored on any server run by the developer.
  - **The map** fetches its tiles through a developer-run **tile proxy** (Supabase, hosted in the EU). The proxy receives the map viewport and your IP address, fetches the tiles from OpenStreetMap and keeps nothing beyond standard server logs (7 days). Switch it off in **Settings → Privacy** (the F-Droid build never uses it) and tiles come straight from tile.openstreetmap.org instead.
  - **Brand logos** are bundled with the app. Loading them from the internet (logo.clearbit.com, which would see your IP address) is **off** unless you enable it in **Settings → Privacy**.
  - **Diagnostics** are **opt-in**. Crash reports and performance traces go to Sentry only when you turn on the *Error reporting* toggle; traces are scrubbed of e-mails, coordinates and tokens first.
  - **TankSync** (cloud sync) is opt-in — see below.
- **GDPR consent on first launch**, plus a plain-language explanation **before** the system prompt for camera, Bluetooth and notifications.
- **Open source.** MIT license. Verify every claim yourself — the app's own tests fail if the privacy policy and the code drift apart.

## Who is responsible (GDPR controller)

Who the GDPR "controller" of your data is depends on how you use TankSync:

| Mode | Controller |
|---|---|
| **No TankSync** (default) | **Only you.** Nothing is stored on any server operated by the developer. |
| **Private database** | **You** — you connect your own Supabase project; the developer never sees that data. |
| **Join a group** | **The group owner** — the person (family, friends) who operates the shared Supabase project you join. |
| **Sparkilo Community** | **The developer, Florian DITTGEN** ([fdittgen@gmail.com](mailto:fdittgen@gmail.com)). Supabase, Inc. is the processor; the database is hosted in the EU (AWS eu-central-1, Frankfurt). |

The app tells you which case applies before you connect, and shows it again in **Settings → Privacy Dashboard**.

## What data is on your phone

Everything the app uses is stored locally in encrypted Hive databases (the key lives in the Android Keystore / iOS Keychain):

| Box | Contents | Encrypted? |
|---|---|---|
| `settings` | App configuration, country, language, units | Yes (AES) |
| `profiles` | Your search profiles | Yes |
| `favorites` | Saved stations + their data | Yes |
| `cache` | Cached API responses, itineraries | Yes |
| `priceHistory` | 30-day local price records | Yes |
| `price_snapshots` | Cached price snapshots used offline and by the widget | Yes |
| `alerts` | Your price alert rules | Yes |
| `service_reminders` | Your service reminders | Yes |
| `obd2Baselines` | Per-vehicle consumption baselines | Yes (AES) |
| `obd2TripHistory` | OBD2 + GPS trip logs (route, speed, sensors) | Yes (AES) |
| `obd2_supported_pids` | Which OBD2 data points your car answers (adapter cache) | Yes |
| `obd2_negotiated_protocol` | The OBD2 protocol negotiated with your adapter | Yes |

API keys (Germany, OpenChargeMap, Supabase), your GitHub token and the TankSync session are stored in the Android Keystore (hardware-backed) or the iOS Keychain, not in Hive.

## Permissions explained

| Permission | Why | Can I refuse? |
|---|---|---|
| **Location** (while in use) | Nearby search, route start, trajet recording | Yes — use postal code instead |
| **Location** (background, "Allow all the time") | Only for OBD2 **auto-record**, granted separately per vehicle, so the route keeps recording with the screen off | Yes — start trajets manually instead |
| **Bluetooth Scan + Connect** | OBD2 adapter pairing | Yes — OBD2 is optional |
| **Notifications** | Price alerts | Yes — alerts won't fire |
| **Camera** | OCR pump display / receipt scan (on-device) | Yes — type manually |
| **Internet** | API calls for prices | Required |

Before the system prompt for **camera**, **Bluetooth** and **notifications**, the app shows its own short explanation of why it needs the permission and what happens if you decline — you always decide at the system prompt. You can revoke any permission later in your device settings; the matching feature simply stops.

## Profiles

A **profile** is a bundle of preferences: country, default fuel type, radius, landing screen, units, preferred amenities, vehicle, approach radius. Use profiles if you switch contexts often:

- "Home" — Germany, E10, 10 km radius, favorites as landing
- "Work commute" — France, Diesel, 25 km radius, cheapest as landing
- "Holiday" — Spain, E10, map landing, Apple Pay filter on

Switch profiles from **Settings → Profiles** or via the profile chip in the top-right.

You always have at least one profile — the app creates a default one on first launch.

Profiles also carry the **approach overlay** preferences (radius in km + nearest vs cheapest-in-radius). See [Consumption & OBD2 → Approach overlay](User-en-Consumption-And-OBD2#approach-overlay).

## Privacy Dashboard

**Settings → Privacy Dashboard** is the one place where you see everything the app holds about you — every category stored on the device and, when TankSync is connected, every row in your TankSync database — and where the export, delete and diagnostics surfaces live.

### Save error log

The error-log button is labelled **Save** (it used to say "Copy"). When tapped, the app writes the recent error traces — sanitised, no e-mails, no GPS coordinates, no API keys or tokens — to a single file in your public **Downloads** folder via the system share / save sheet. From there you can attach it to a GitHub issue when reporting a bug. Nothing is uploaded automatically.

A clipboard fallback is used on platforms where the save fails, so the action never silently does nothing.

### Test approach overlay

A button labelled **Test approach overlay** pushes a synthetic in-radius state for **30 seconds**. If a trajet is being recorded (or you start one), the PiP tile flips to the price layout for that test station, lets you verify it renders, and clears automatically.

Use this to confirm the approach overlay works on your device — no need to actually drive past a real station to test it.

### Exports go to Downloads

Beyond the Save button, all data exports (the full export ZIP, price-history CSV, trip GPX) write to the public Downloads folder so any file manager can pick them up. The on-screen snackbar confirms the save and shows the filename.

## TankSync (optional cloud sync)

TankSync is an **optional** Supabase backend that mirrors selected data between your devices. It is **opt-in**. Disabled = nothing is stored on any server. The entire UI is translated across all 23 supported locales.

### Three ways to use it

1. **Sparkilo Community** — the shared database operated by the developer (Supabase, EU / Frankfurt). Anonymous auth: your account is a random UUID; you may optionally link an e-mail address so you can find the account again from another device. Community price reports and publicly shared ratings are readable by every signed-in user.
2. **Private database** — deploy your own Supabase project (the SQL schema + Edge Functions are in the repo). You are the controller and keep **full ownership of the data**; the developer never sees it.
3. **Join a group** — connect the Supabase project of someone you know (family, friends). That person is the controller of the shared database.

### Setup

**Settings → TankSync → Enable**. Then:

- **Sparkilo Community:** scan the QR code from the wiki or paste the URL + anon key manually.
- **Private database / group:** paste the project URL + anon key.

The anon key and your session are stored in the Android Keystore / iOS Keychain. Plain-HTTP endpoints are refused.

### What syncs

- Favorites (stations)
- Price alerts
- Ignored stations
- Ratings (with per-rating privacy flag: local / private-synced / shared publicly)
- Itineraries
- Vehicles — including the VIN and the OBD2 adapter identifier
- Fill-ups (date, station, litres, cost, odometer) and charging logs
- OBD2 consumption baselines
- **Trajets** — OBD2 + GPS trips **with their GPS samples**. **Trajet sync is opt-in even after TankSync is enabled** — flip the toggle in **Settings → TankSync → Sync trajets** if you want them mirrored. Off by default; if you turn it on later, only future trips sync until you also tap **Backfill**. The server keeps trip summaries until you delete them; the detailed GPS samples are pruned 90 days after the trip.
- Community price reports and content reports you submit (stored under your pseudonymous ID)

Every table is protected by row-level security: an account can only ever read or delete its own rows. Shared ratings and community price reports are the only rows other signed-in users can see.

### Conflict resolution

**Local always wins.** If you change a favorite on two phones simultaneously, the last write to each phone is canonical for that phone. Sync adds/changes but never silently deletes — only your explicit delete action triggers a server delete, and deletions propagate to your other devices.

## Data export & erasure

**Settings → Privacy Dashboard**:

- **Export all my data** → one ZIP with a machine-readable JSON per category — favorites, alerts, profiles, itineraries, price history, vehicles, fill-ups, trips with their GPS samples plus one GPX per trip, baselines, service reminders, charging logs and your consent record — plus a JSON export of every server table when TankSync is connected. Saved to Downloads.
- **Export price history** → CSV saved to Downloads.
- **Delete all data** → wipes **everything** on the device — profiles, favorites, alerts, price history, cached prices, vehicles, fill-ups, recorded trips and their GPS samples, OBD2 baselines and adapter caches, service reminders, achievements, error traces, API keys, tokens and the home-screen widget data — and returns the app to its first-launch state. Irreversible.

## Your rights under GDPR

Every right under Articles 15–22 GDPR has a button in the app — no support request needed:

- **Access** — **Settings → Privacy Dashboard** shows every category stored on the device and, when connected, every row in your TankSync database.
- **Export (portability)** — **Privacy Dashboard → Export all my data** (the ZIP described above).
- **Rectification** — edit any entry directly in the app; the change syncs if TankSync is on.
- **Erasure**
  - *On the device:* **Privacy Dashboard → Delete all data** (see above).
  - *On the server:* **TankSync → Data transparency → Delete account** wipes every row you own in **one transaction** — favorites, alerts, ignored stations, price reports, content reports, vehicles, fill-ups, itineraries, baselines, ratings, trips, trip shares you gave or received, wait-time pings, sync settings, deletion records and your user row — then deletes the account identity itself, including any linked e-mail address. If any table could not be erased, the app tells you **which one** instead of claiming success. Cannot be undone.
  - *Individual items:* every favorite, alert, vehicle, fill-up, trajet, price report and content report can be deleted on its own; **Forget all synced trajets** scrubs only the trajet rows and leaves the rest intact.
- **Withdraw consent** — **Settings → Privacy & data** lists every consent you gave (location, TankSync, trajet sync, diagnostics, online VIN decoding, …) with the date you gave it and the policy version you saw. Switch one off and the app stops the corresponding processing immediately; earlier processing stays lawful.
- **Restriction / objection** — switch off TankSync, trajet sync, the tile proxy or diagnostics in Settings; revoke the location, Bluetooth, camera or notification permission in your device settings.
- **Complain** — you may lodge a complaint with a supervisory authority, in particular in the EU member state of your habitual residence, place of work or place of the alleged infringement. The developer would appreciate the chance to address your concern first: [fdittgen@gmail.com](mailto:fdittgen@gmail.com).

If you can no longer access the app, request deletion by e-mail from the address linked to your account. An anonymous account that was never linked to an e-mail cannot be identified by anyone — including the developer — without the device it was created on.

The full text is the **[Privacy policy v3, 29 August 2026](https://fdittgen-png.github.io/tankstellen/privacy-policy/)** (available in all 23 app languages, e.g. [Deutsch](https://fdittgen-png.github.io/tankstellen/privacy-policy/de/), [Français](https://fdittgen-png.github.io/tankstellen/privacy-policy/fr/)). The app records the policy version you consented to and shows the policy again whenever it changes.

---

**See also:** [Getting Started](User-en-Getting-Started) (GDPR consent on first launch) · [Consumption & OBD2](User-en-Consumption-And-OBD2) (approach overlay)
**Next:** [Troubleshooting & FAQ →](User-en-Troubleshooting-FAQ)
