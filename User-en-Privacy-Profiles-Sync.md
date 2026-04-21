# Privacy, Profiles & Sync

## Privacy by default

Tankstellen is privacy-first. Concrete meaning:

- **No Google Play Services.** No Firebase. No Google Analytics.
- **No third-party tracking SDKs.** Check `pubspec.yaml` in the source — zero analytics dependencies.
- **No account required.** The app works fully without sign-up.
- **No data collection.** Nothing leaves your phone unless you explicitly enable sync or tap "Report issue".
- **Open source.** MIT license. Verify the privacy claim yourself.

## What data is on your phone

Everything the app uses is stored locally in encrypted Hive databases:

| Box | Contents | Encrypted? |
|---|---|---|
| `settings` | App configuration, country, language, units | Yes (AES) |
| `profiles` | Your search profiles | Yes |
| `favorites` | Saved stations + their data | Yes |
| `cache` | Cached API responses, itineraries | Yes |
| `priceHistory` | 30-day local price records | Yes |
| `alerts` | Your price alert rules | Yes |
| `obd2Baselines` | Per-vehicle consumption baselines | No (non-PII) |
| `obd2TripHistory` | OBD2 trip logs | No (non-PII) |

API keys (Germany, OpenChargeMap, Supabase) are stored in the Android Keystore (hardware-backed), not in Hive.

## Permissions explained

| Permission | Why | Can I refuse? |
|---|---|---|
| **Location** (while in use) | Nearby search, route start | Yes — use postal code instead |
| **Bluetooth Scan + Connect** | OBD2 adapter pairing | Yes — OBD2 is optional |
| **Notifications** | Price alerts | Yes — alerts won't fire |
| **Camera** | OCR pump display scan | Yes — type manually |
| **Internet** | API calls for prices | Required |

The app **never** requests background location.

## Profiles

A **profile** is a bundle of preferences: country, default fuel type, radius, landing screen, units, preferred amenities, vehicle. Use profiles if you switch contexts often:

- "Home" — Germany, E10, 10 km radius, favorites as landing
- "Work commute" — France, Diesel, 25 km radius, cheapest as landing
- "Holiday" — Spain, E95, map landing, Apple Pay filter on

Switch profiles from **Settings → Profiles** or via the profile chip in the top-right.

You always have at least one profile — the app creates a default one on first launch.

## TankSync (optional cloud sync)

TankSync is an **optional** Supabase backend that mirrors your favorites, alerts, ignored stations, and ratings across devices. It is opt-in. Disabled = nothing leaves your phone.

### Two ways to use it

1. **Community instance** — a shared Supabase project maintained by the community. Anonymous auth. Simple setup.
2. **Self-hosted** — deploy your own Supabase instance (the SQL schema + Edge Functions are in the repo). You keep **full ownership of the data** and there's no third-party at all.

### Setup

**Settings → TankSync → Enable**. Then:

- **Community:** scan the QR code from the wiki or paste the URL + anon key manually.
- **Self-hosted:** paste your project URL + anon key.

Anon key is stored in the Android Keystore.

### What syncs

- Favorites (stations)
- Price alerts
- Ignored stations
- Ratings (with per-rating privacy flag: local / private-synced / shared publicly)

### Conflict resolution

**Local always wins.** If you change a favorite on two phones simultaneously, the last write to each phone is canonical for that phone. Sync adds/changes but never silently deletes — only your explicit delete action triggers a server delete.

## Data export & reset

**Settings → Data**:

- **Export all data** → single JSON you can archive
- **Export price history** → CSV
- **Reset app** → wipes every local box and clears secure storage. Irreversible.

## Rights under GDPR

Since no personal data leaves the app by default, the GDPR right-to-erasure is satisfied by uninstalling or by **Reset app**. If you use TankSync, go to **Settings → TankSync → Delete account** to wipe your server-side data before uninstalling.

See [PRIVACY.md](https://github.com/fdittgen-png/tankstellen/blob/master/PRIVACY.md) for the full privacy policy.

---

**Next:** [Troubleshooting & FAQ →](User-en-Troubleshooting-FAQ)
