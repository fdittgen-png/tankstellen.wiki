# Getting Started

## 1. Install

Install Tankstellen from the [Google Play Store](https://play.google.com/store/apps/) or download a release APK from [GitHub Releases](https://github.com/fdittgen-png/tankstellen/releases). The iPhone build is in **TestFlight beta** — request an invite via [GitHub Issues](https://github.com/fdittgen-png/tankstellen/issues) until the App Store listing is live.

**Minimum Android:** 7.0 (API 24). **Target:** Android 15.
**Minimum iOS:** 15.5. **Target:** iOS 18.

## 2. First launch — GDPR consent

On the very first launch the app shows a dedicated **GDPR consent screen** before any other UI. It explains every permission and only proceeds when you tap **Accept**.

- **Location permission** — required to find stations near you. Choose *While using the app*. You can use a postal code instead if you prefer never to share GPS.
- **Notifications** — needed only if you want price alerts.
- **Diagnostics** — optional. Nothing is sent unless you explicitly tap *Report issue*.

If you deny location, you can still search by postal code or by picking a city on the map.

## 3. Pick your country and language

The app auto-detects both from your system locale. If detection is wrong:

- **Settings → Country** — choose from the 17 supported countries.
- **Settings → Language** — choose from 23 translated locales (bg, cs, da, de, el, en, es, et, fi, fr, hr, hu, it, lt, lv, nb, nl, pl, pt, ro, sk, sl, sv). The whole UI refreshes immediately.

Switching country clears cached station data so you get fresh results for the new country.

## 4. Pick a profile (Basic / Medium / Full)

In **Settings → Profile**, choose one of three presets — they bundle features so you don't have to flip flags individually:

- **Basic** — price search, favorites, alerts, route planning, EV charging. No consumption tracking.
- **Medium** — Basic plus the **Consumption** tab. Manual fill-ups *and* GPS-only trajet recording (no OBD2 hardware needed). Estimated L/100 km converges after 3–8 fill-ups via the per-vehicle calibration matrix.
- **Full** — Medium plus OBD2 trip recording (adapter required), auto-record, gamification, loyalty cards, and the haptic/glide eco-coaches.

You can switch profiles anytime, or flip individual features in **Settings → Features** for a custom mix.

## 5. API keys (Germany only)

Most countries work out of the box. **Germany** requires a free API key because the Tankerkoenig service is rate-limited per user.

- Open [creativecommons.tankerkoenig.de](https://creativecommons.tankerkoenig.de/)
- Click *Get an API key* and fill the (short) form
- Copy the key — it looks like `00000000-0000-0000-0000-000000000002`
- In the app: **Settings → API keys → Germany** → paste → *Save*

The key is stored in the Android Keystore (hardware-backed encryption) on Android, or the iOS Keychain on iPhone, and is never sent anywhere except to the Tankerkoenig API.

## 6. Your first search

Tap the **central FAB** in the bottom navigation bar — it's the only search button across every tab and it knows what to do based on where you are:

- On the **Search results** or **Map** tab → opens the **Criteria** sheet so you can pick fuel type, radius and source location.
- Inside the **Criteria** sheet → a re-tap **runs** the search.
- On any other tab → jumps to the Search branch.

You get a list of stations sorted by price (cheapest first). Tap any station to see details, opening hours, accepted payments and get directions. See [Finding Stations](User-en-Finding-Stations) for the full picture.

## 7. Customize the home screen

Go to **Settings → Landing screen**. You can choose what opens when you tap the app icon:

- **Cheapest nearby** (default) — instant search with your last criteria
- **Nearest station** — single result, fastest route
- **Favorites** — straight to your saved stations
- **Map** — full map with cluster markers

## 8. Units

Under **Settings → Units** you can pick how distances, volumes and prices are shown. Defaults are per country: metric (km, L, €/L) in continental Europe; imperial-ish (mi for distance signs in the UK, c/L for AU, etc.) where appropriate.

---

**Next:** [Finding Stations →](User-en-Finding-Stations)
