# Getting Started

## 1. Install

### Google Play (Android)

Install Sparkilo from the **[Google Play Store](https://play.google.com/store/apps/details?id=de.tankstellen.fuelprices)** — the public production release.

> **Coming from the beta?** If you joined the Open Testing (beta) programme, Google Play keeps serving you beta builds — the listing shows the app name with a *(beta)* tag and a "You're a beta tester" note. To switch to the **public production** version:
>
> 1. Open the [Play listing](https://play.google.com/store/apps/details?id=de.tankstellen.fuelprices) → under **"You're a beta tester"**, tap **Leave the programme**.
> 2. **Uninstall** the beta build, then reinstall it from Play.
>
> **Want new features first?** Stay in the beta programme instead — new builds roll out to the **beta channel before production**, so testers get every update earlier.

### F-Droid (Android, Google-free)

Sparkilo also ships a fully **GMS-free** build through its own F-Droid repository (OpenStreetMap maps, no Google services, no tracking). In the F-Droid app open **Settings → Repositories → +** and add:

```
https://fdittgen-png.github.io/tankstellen/fdroid/repo
```

Then search for **Sparkilo** and install. (If you already have the Play build installed, uninstall it first — the F-Droid build is signed with a different key, so it cannot update over the Play version.)

### Other ways to get it

- **APK** — download a release APK from [GitHub Releases](https://github.com/fdittgen-png/tankstellen/releases).
- **iPhone** — the iOS build is in **TestFlight beta**; request an invite via [GitHub Issues](https://github.com/fdittgen-png/tankstellen/issues) until the App Store listing is live.

No account, no sign-up, no email — the app works fully the moment it's installed.

**Minimum Android:** 7.0 (API 24). **Target:** Android 15.
**Minimum iOS:** 15.5. **Target:** iOS 18.

## 2. First launch — GDPR consent

On the very first launch the app shows a dedicated **GDPR consent screen** before any other UI. It explains every permission and only proceeds when you tap **Accept**.

- **Location permission** — required to find stations near you. Choose *While using the app*. You can use a postal code instead if you prefer never to share GPS.
- **Notifications** — needed only if you want price alerts.
- **Diagnostics** — optional and **off by default**. Crash reports go to Sentry only if you switch on *Error reporting*; otherwise nothing is sent, and you can still *Save* the error log yourself and attach it to a GitHub issue.

The app also shows its own short explanation **before** the system prompt for camera, Bluetooth and notifications, so you know why each permission is asked for. Every consent is listed later in **Settings → Privacy & data**, where you can withdraw it at any time. Full policy: [Privacy policy v3, 29 August 2026](https://fdittgen-png.github.io/tankstellen/privacy-policy/).

If you deny location, you can still search by postal code or by picking a city on the map.

## 3. Pick your country and language

The app auto-detects both from your system locale. If detection is wrong:

- **Settings → Country** — choose from the 17 supported countries.
- **Settings → Language** — choose from 23 translated locales (bg, cs, da, de, el, en, es, et, fi, fr, hr, hu, it, lt, lv, nb, nl, pl, pt, ro, sk, sl, sv). The whole UI refreshes immediately.

Switching country clears cached station data so you get fresh results for the new country.

## 4. Pick how much you want (Basic / Medium / Full)

The app can be as simple or as deep as you like. In **Settings → Use mode** you pick one of three presets — each one just bundles features so you don't have to hunt through toggles:

- **Basic** — the essentials: find cheap fuel and EV charging, favourites, price alerts, route planning. The bottom bar is just **Favourites · Map · Search**. Pick this if all you want is cheaper fuel.
- **Medium** — everything in Basic, plus a **Fuel** tab so you can log your fill-ups and track your real consumption and cost. Trips can be recorded with your phone's GPS alone — no extra hardware. The bottom bar adds **Fuel**.
- **Full** — everything in Medium, plus a **Trips** logbook with hands-free recording and eco-coaching, and support for a plug-in OBD2 adapter for the most accurate numbers. The bottom bar adds **Trips**.

You can switch any time, and **Custom** lets you flip individual features in **Settings → Features** for your own mix.

## 5. API keys (Germany only — and it's free)

Most countries work the instant you open the app. **Germany** is the one exception: its official price service asks each user for a free key.

- Open [creativecommons.tankerkoenig.de](https://creativecommons.tankerkoenig.de/)
- Click *Get an API key* and fill in the (short) form
- Copy the key — it looks like `00000000-0000-0000-0000-000000000002`
- In the app: **Settings → API keys → Germany** → paste → *Save*

The key is stored in a hardware-protected vault on your phone (Android Keystore / iOS Keychain) and is only ever sent to the German price service — never to us.

## 6. The bottom bar at a glance

The bar across the bottom of the screen has five spots. The big round **Search** button sits in the middle, raised into a little notch so it's always the easiest thing to tap:

- ⭐ **Favourites** — your saved stations and price alerts
- 🗺️ **Map** — every nearby station as a coloured pin
- 🔍 **Search** *(the central button)* — find the cheapest fuel or charging near you, or along a route
- ⛽ **Fuel** — your tank, your consumption and your fill-ups *(appears on Medium / Full)*
- 🛣️ **Trips** — your trip logbook and eco-coaching *(appears on Full)*

Settings isn't a tab — tap the **gear / profile button in the top-right corner** of any screen to reach it.

On a tablet or a phone held sideways, the app splits into two columns so you see a list and the map (or details) at the same time.

## 7. Your first search

Tap the big **Search** button in the middle of the bottom bar. It's smart about what you need:

- From most screens, it opens a short **Criteria** sheet where you choose your fuel type, how far to look, and whether to search *nearby* or *along a route*.
- Tap **Search** again inside that sheet to run it.

You get a list of stations with the cheapest first. Tap any station to see its prices, opening hours, amenities and a button to get directions. See [Finding Stations](User-en-Finding-Stations) for the full tour.

## 8. Customise the home screen

Go to **Settings → Landing screen**. You can choose what opens when you tap the app icon:

- **Cheapest nearby** (default) — instant search with your last criteria
- **Nearest station** — single result, fastest route
- **Favorites** — straight to your saved stations
- **Map** — full map with cluster markers

## 9. Units

Under **Settings → Units** you can pick how distances, volumes and prices are shown. Defaults are per country: metric (km, L, €/L) in continental Europe; imperial-ish (mi for distance signs in the UK, c/L for AU, etc.) where appropriate. The consumption unit (L/100 km, km/L, mpg) is its own setting under **Units & display**.

## 10. Settings at a glance

Settings is a **two-level tree**: a root of topic tiles — **Profiles & region · Vehicles & OBD2 · Driving & consumption · Prices & alerts · Units & display · Features & use mode · Data sources & location · Sync & account · Privacy & data · Backup & restore · Advanced & developer · About** — and one screen per topic. A **search field** at the top filters the tiles by keyword (try "radius", "OBD2", "theme"). Every parameter has exactly **one home**, and each tile carries a scope label — *this profile*, *all profiles* or *this vehicle* — so you know what a change affects.

Two settings worth knowing from day one: **Units & display → Consumption unit** (automatic by country — mpg in the UK/US, L/100 km elsewhere — or your own pick of L/100 km, km/L, mpg) and **Driving & consumption → Live consumption window** (the "Last 5 s" figure on the recording screen; choose 3, 5, 10 or 30 s).
---

**Next:** [Finding Stations →](User-en-Finding-Stations)
