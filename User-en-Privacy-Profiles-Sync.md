# Privacy, Data & Sync

Sparkilo's privacy claims are checkable, and this page is where you check them.

---

## Privacy by default

<img src="guide/privacy-dashboard-1.jpg" width="340" alt="Privacy dashboard header: your data belongs to you, profile, API keys, sync status">

*Settings → Privacy & data → **Privacy Dashboard**. Everything the app holds, in one screen you can read.*

Concretely:

- **No Google Play Services. No Firebase. No Google Analytics. No advertising identifiers.**
- **No third-party tracking SDKs** — `pubspec.yaml` in the public source has zero analytics dependencies.
- **No account required.** The app is fully functional without one.
- **Local-first.** Everything lives on your phone unless you switch something on.
- **Consent before processing**, plus a plain-language explanation *before* each system permission prompt.
- **Open source, MIT.** The project's own tests fail if the privacy policy and the code drift apart.

### What actually leaves the phone

| Data | To whom | When | Avoidable? |
|---|---|---|---|
| Search coordinates or a region code | Your country's official price provider | Every live search | Search by postal code instead of GPS |
| Map viewport + IP | The developer's EU tile proxy, which fetches from OpenStreetMap | Map use | Turn the proxy off — OpenStreetMap then sees your IP directly |
| Your IP | logo.clearbit.com | Only if you enable internet brand logos | Leave it off (default) |
| Sanitised crash traces | Sentry | Only with *Error reporting* on | Off by default |
| Your synced rows | Your chosen TankSync database | Only with TankSync on | Off by default |

**Your identity is never part of a price query**, and the developer runs no server that stores your searches.

---

## Who is the data controller

It depends entirely on how you use TankSync:

| Mode | Controller |
|---|---|
| **No TankSync** *(default)* | **Only you.** Nothing sits on any server the developer operates |
| **Your own Supabase project** | **You** — the developer never sees it |
| **A group's database** | **The group owner** who runs that project |
| **Sparkilo Community** | **The developer, Florian DITTGEN** ([fdittgen@gmail.com](mailto:fdittgen@gmail.com)); Supabase, Inc. is the processor; hosted in the EU (AWS eu-central-1, Frankfurt) |

The app states which case applies **before** you connect, and again in the dashboard.

---

## What is stored on your phone

<img src="guide/privacy-dashboard-2.jpg" width="340" alt="Data on this device: favourites, notes, search profiles, cached entries, API key, estimated storage">

*Counts, not vague reassurance. "Show 5 empty rows" expands the categories that currently hold nothing.*

Everything sits in **encrypted Hive databases**; the key is in the Android Keystore / iOS Keychain.

| Box | Contents |
|---|---|
| `settings` | Configuration, country, language, units |
| `profiles` | Your search profiles |
| `favorites` | Saved stations with their full data |
| `cache` | Cached API responses and itineraries |
| `priceHistory` | The local 30-day price records |
| `price_snapshots` | Snapshots used offline and by the widget |
| `alerts` | Your alert rules |
| `service_reminders` | Service reminders |
| `obd2Baselines` | Per-vehicle consumption baselines |
| `obd2TripHistory` | Trips: route, speed, sensors |
| `obd2_supported_pids` / `obd2_negotiated_protocol` | Adapter capability caches |

API keys, the GitHub token and the TankSync session live in the hardware-backed vault, not in Hive.

<img src="guide/privacy-dashboard-3.jpg" width="340" alt="Storage counters continued: alerts, tracked stations, itineraries, cached entries, API key flags">

*Continued — including whether each API key slot is filled, without ever showing the key.*

---

## Permissions

| Permission | Why | Refusable? |
|---|---|---|
| **Location** *(while in use)* | Nearby search, route start, trip recording | Yes — use a postal code |
| **Location** *("Allow all the time")* | **Only** OBD2 auto-record, so the route keeps recording with the screen off | Yes — start trips manually |
| **Bluetooth Scan + Connect** | Adapter pairing | Yes — OBD2 is optional |
| **Notifications** | Price alerts | Yes — alerts won't fire |
| **Camera** | On-device OCR of pump displays, receipts and QR codes | Yes — type manually |
| **Internet** | Price and map calls | Required |

On Android 11 and below the OS demands **Location** for any Bluetooth scan — that is a platform rule, not a tracking decision. Revoke any permission later in your device settings; the matching feature simply stops.

---

## Consents

<img src="guide/sync-and-account.jpg" width="340" alt="Sync &amp; account with the Consents entry explaining where trips are stored">

*Consents are listed with the **date you gave them** and the **policy version you saw** — the audit trail GDPR asks for.*

Withdrawing one stops that processing immediately; earlier processing remains lawful. Cloud sync and trip-sync consents live together with the other privacy consents so the whole picture is in one place.

---

## Blocked users

<img src="guide/privacy-dashboard-4.jpg" width="340" alt="Blocked users section and the cloud sync block with the shared-baselines toggle">

*Content shared by a blocked account is hidden on this device. Blocking is local — it does not report the account.*

---

## TankSync (optional cloud sync)

Opt-in. Disabled means nothing is stored on any server, anywhere.

### Three deployment shapes

1. **Sparkilo Community** — the shared database the developer runs (Supabase, EU/Frankfurt). Your account is a random UUID; you may link an e-mail so you can reach it from another device. Community price reports and publicly shared ratings are readable by every signed-in user.
2. **Your own Supabase project** — the SQL schema and Edge Functions are in the repository. You are the controller and keep full ownership.
3. **A group's database** — connect to a project run by family or friends. That person is the controller.

### Setting it up

**Settings → Sync & account → Enable.** For Community, scan the QR from the wiki or paste the URL and anon key; for your own or a group's project, paste the project URL and anon key. Both are stored in the hardware-backed vault, and plain-HTTP endpoints are refused outright.

> **Self-hosters:** after an app update the screen may warn that your **schema is outdated**. Re-run the setup SQL it offers — otherwise the newer tables fail to sync **silently**, which is far worse than a visible error.

### What syncs

Favourites · price alerts · ignored stations · ratings (with a per-rating privacy flag: local / private-synced / publicly shared) · itineraries · vehicles including VIN and adapter identifier · fill-ups and charging logs · consumption baselines · community and content reports you submit.

**Trips are separate.** Trip sync is opt-in *even after* TankSync is on. Turn it on and only future trips sync until you also tap **Backfill**. On the server, trip summaries stay until you delete them; the detailed GPS samples are pruned after 90 days.

Every table is protected by row-level security: an account can only read or delete its own rows. Shared ratings and community price reports are the only rows other signed-in users can see.

### Conflicts

**Local always wins.** Sync adds and updates but never silently deletes — only your explicit delete triggers a server delete, which then propagates to your other devices.

---

## Export, backup and erasure

<img src="guide/privacy-dashboard-5.jpg" width="340" alt="Export all data as ZIP, JSON, CSV, save error log and delete everything">

*Four exports and one irreversible red button, all in one place.*

| Action | What you get |
|---|---|
| **Export all my data (ZIP)** | One machine-readable JSON per category — favourites, alerts, profiles, itineraries, price history, vehicles, fill-ups, trips with GPS samples plus a GPX per trip, baselines, service reminders, charging logs, and your consent record — plus every server table when TankSync is connected |
| **Export as JSON / CSV** | The same content in a single flat file |
| **Save error log** | Sanitised traces — no e-mails, coordinates, keys or tokens — written to Downloads for a bug report. Nothing is ever uploaded automatically |
| **Delete everything** | Wipes the device clean and returns the app to first-launch state. Irreversible |

All exports land in your **public Downloads** folder, so any file manager can pick them up; a snackbar confirms the filename.

For a restorable snapshot rather than a data export, use **Settings → Backup & restore** — see [Settings Reference](User-en-Settings-Reference#backup--restore).

---

## Your rights under the GDPR

Every right in Articles 15–22 has a button. No support request needed.

- **Access** — the Privacy Dashboard lists every category on the device and, when connected, every row in your TankSync database.
- **Portability** — *Export all my data*.
- **Rectification** — edit any entry in place; the change syncs if TankSync is on.
- **Erasure**
  - *Device:* **Delete everything**.
  - *Server:* **Sync & account → Data transparency → Delete account** erases every row you own **in one transaction** — favourites, alerts, ignored stations, price and content reports, vehicles, fill-ups, itineraries, baselines, ratings, trips, trip shares given and received, sync settings, deletion records and your user row — then the account identity itself, including any linked e-mail. If a table could not be erased, the app **tells you which one** instead of claiming success.
  - *Individual items:* everything is individually deletable; **Forget all synced trips** scrubs only the trip rows.
- **Withdraw consent** — Settings → Privacy & data; processing stops immediately.
- **Restriction / objection** — switch off TankSync, trip sync, the tile proxy or diagnostics; revoke permissions in your device settings.
- **Complain** — to a supervisory authority, in particular in your country of residence, workplace or of the alleged infringement. The developer would appreciate a chance to fix it first: [fdittgen@gmail.com](mailto:fdittgen@gmail.com).

If you can no longer open the app, request deletion by e-mail from the address linked to your account. **An anonymous account never linked to an e-mail cannot be identified by anyone — including the developer — without the device that created it.** That is the price of not asking you to register.

Full text: **[Privacy policy v3, 29 August 2026](https://fdittgen-png.github.io/tankstellen/privacy-policy/)**, available in all 23 app languages ([Deutsch](https://fdittgen-png.github.io/tankstellen/privacy-policy/de/), [Français](https://fdittgen-png.github.io/tankstellen/privacy-policy/fr/), …). The app records which version you consented to and shows the policy again whenever it changes.

---

<details>
<summary>Whole-screen reference — the Privacy Dashboard, full page</summary>

<img src="guide/full/privacy-dashboard.jpg" width="420" alt="Full privacy dashboard stitched from five captures">

</details>

---

**See also:** [Settings Reference](User-en-Settings-Reference) · [How Sparkilo Works → Where your data lives](User-en-How-It-Works#where-your-data-lives)
**Next:** [Troubleshooting & FAQ →](User-en-Troubleshooting-FAQ)
