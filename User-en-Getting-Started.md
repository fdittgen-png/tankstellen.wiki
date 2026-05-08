# Getting Started

## 1. Install

Install Tankstellen from the [Google Play Store](https://play.google.com/store/apps/) or download a release APK from [GitHub Releases](https://github.com/fdittgen-png/tankstellen/releases). The iPhone build is in **TestFlight beta** — request an invite via [GitHub Issues](https://github.com/fdittgen-png/tankstellen/issues) until the App Store listing is live.

**Minimum Android:** 7.0 (API 24). **Target:** Android 15.
**Minimum iOS:** 15.5. **Target:** iOS 18.

## 2. First launch — consent

On first launch you see a consent screen:

- **Location permission** — required to find stations near you. Choose *While using the app*. You can use a postal code instead if you prefer never to share GPS.
- **Notifications** — needed only if you want price alerts.
- **Diagnostics** — optional. Nothing is sent unless you explicitly tap *Report issue*.

If you deny location, you can still search by postal code or by picking a city on the map.

## 3. Pick your country

The app auto-detects your country from the system locale. If the detection is wrong, go to **Settings → Country** and choose the right one. The list shows only countries with a working price API.

Switching country clears cached station data so you get fresh results for the new country.

## 4. API keys (Germany only)

Most countries work out of the box. **Germany** requires a free API key because the Tankerkoenig service is rate-limited per user.

- Open [creativecommons.tankerkoenig.de](https://creativecommons.tankerkoenig.de/)
- Click *Get an API key* and fill the (short) form
- Copy the key — it looks like `00000000-0000-0000-0000-000000000002`
- In the app: **Settings → API keys → Germany** → paste → *Save*

The key is stored in the Android Keystore on Android (hardware-backed encryption) or the iOS Keychain on iPhone, and is never sent anywhere except to the Tankerkoenig API.

## 5. Your first search

Open the **Search** tab. You have three modes:

- **Nearby** — uses GPS, shows stations within your chosen radius
- **By postal code** — type a ZIP, pick fuel type, set radius
- **By city** — type a city name, pick from suggestions

Tap *Search*. You get a list of stations sorted by price (cheapest first). Tap any station to see details, opening hours, accepted payments and get directions.

## 6. Customize the home screen

Go to **Settings → Landing screen**. You can choose what opens when you tap the app icon:

- **Cheapest nearby** (default) — instant search with your last criteria
- **Nearest station** — single result, fastest route
- **Favorites** — straight to your saved stations
- **Map** — full map with cluster markers

## 7. Units

Under **Settings → Units** you can pick how distances, volumes and prices are shown. Defaults are per country: metric (km, L, €/L) in continental Europe; imperial (mi, gal) where appropriate.

---

**Next:** [Finding Stations →](User-en-Finding-Stations)
