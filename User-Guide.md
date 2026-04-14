# User Guide

A complete guide to using Tankstellen — the free, privacy-first fuel price comparison app.

## Getting Started

### First Launch
1. **Grant location permission** when prompted — needed to find nearby stations
2. **Choose your country** -- 11 supported: Germany, France, Austria, Spain, Italy, Denmark, Portugal, United Kingdom, Argentina, Australia, Mexico
3. **Set your preferred fuel type** — E5, E10, Diesel, SP98, etc.
4. **Optional**: Add an API key for your country (e.g., Tankerkönig for Germany) — see [[Getting-Started]] for details

### Bottom Navigation
The app has 4 main screens accessible from the bottom bar:
- **Recherche / Search** — Find stations by location, postal code, or city
- **Carte / Map** — Visual map view with price markers
- **Favoris / Favorites** — Your saved stations
- **Paramètres / Settings** — Profile, API keys, preferences

---

## Core Features

### Searching for Stations
1. Open the **Recherche** tab
2. Use **Stations à proximité** (nearby) or **Le long du trajet** (along route)
3. The location field auto-fills from your GPS, or you can enter a postal code/city
4. Adjust the search radius (default 10 km)
5. Use filters: distance, price, alphabetical, 24h availability
6. Filter by brand (Total, Esso, Intermarché, etc.) — toggle the brand filter section

### Viewing Station Details
Tap any station card to see:
- **Open/closed status** with last update time
- **All fuel prices** (E5, E10, Diesel, SP98, etc.)
- **Address** with one-tap navigation
- **Opening hours** including 24h availability
- **Amenities**: shop, car wash, air pump, toilet, ATM
- **Rating** (1-5 stars) — tap to rate the station yourself

### Map View
- Pinch to zoom, drag to pan
- Markers are color-coded: **green** = cheap, **orange** = mid, **red** = expensive
- Tap a marker to see the brand and price
- Use the **+/-** buttons or pinch to zoom
- Tap the **crosshair** button to center on your location

### Driving Mode
Tap the **car icon** (bottom-right of map) to enter driving mode:
- **Full-screen map** with no navigation chrome
- **Large markers** optimized for in-car viewing
- **3 large buttons**: Position, Nearest, Exit
- **Auto-refresh** as you drive (configurable distance threshold)
- Optional **voice announcements** for cheap stations nearby

### Favorites
- Tap the **star icon** on any station to save it
- View saved stations in the **Favoris** tab
- Swipe left/right to remove favorites
- Favorites sync across devices if **TankSync** is enabled

### Price Alerts
- Set alerts for specific stations and fuel types
- Get notified when prices drop below your threshold
- Background checks run every 30 minutes (battery-friendly)

### Home Screen Widgets
Two Android widgets are available:
- **Favorites Widget** — Shows current prices at your favorite stations
- **Nearest Widget** — Updates automatically as you move

To add a widget: long-press on your home screen → Widgets → Tankstellen → choose Favorites or Nearest.

### Vehicle Profiles & Fill-up Tracking

Tankstellen can track your fuel consumption per vehicle:
- Add a vehicle in **Settings > My vehicles** (combustion, hybrid, or EV)
- Log every fill-up in **Settings > Consumption log**:
  - Manual entry (date, litres, total cost, odometer)
  - **Receipt scan** (point the camera at the station receipt)
  - **OBD-II import** (read the odometer from your car's diagnostic port)
- The app computes L/100km and shows a 30-day chart per vehicle
- The **Calculator** in Settings uses your vehicle data to estimate tank fill cost and cross-station savings

### Carbon Footprint Dashboard

Settings > Carbon dashboard shows your CO2 emissions from logged fill-ups, with a 30-day rolling chart and a comparison against country-average vehicle emissions. EV vehicles use the local grid mix.

### Choosing Your Landing Screen

In **Settings > Edit profile**, set "Start screen" to choose what opens when the app launches:
- **Nearest stations** (default)
- **Cheapest nearby** -- pre-sorted by price
- **Favorites** -- straight to your saved stations
- **Map** -- last known map view


---

## Settings

### Profile
- **Active profile** — Switch between profiles (Standard, Custom)
- **Preferred fuel** — The fuel type highlighted in search results
- **Country** — Sets the default API and currency
- **Route segment length** — How far along your route to search

### API Keys
Some countries (e.g., Germany via Tankerkönig) require a free API key:
- Tap **Tankerkoenig API key** to enter yours
- Get a free key at [creativecommons.tankerkoenig.de](https://creativecommons.tankerkoenig.de/)
- Without a key, the app runs in demo mode (limited data)

### TankSync (Optional Cloud Sync)
- Sync favorites and alerts across devices
- Anonymous account — no email or personal data required
- Disabled by default — your data stays local

### Privacy Dashboard
View all data stored locally on your device:
- Number of favorites, alerts, ignored stations, ratings
- GPS position storage status
- API key encryption status
- Export your data as JSON or CSV (copies to clipboard, no file written to external storage)
- **Copy error log to clipboard** — exports every locally-recorded error trace as a pretty-printed JSON document. Paste into a GitHub issue to share bug reports with the maintainer, no Sentry / crash-reporting opt-in required
- Delete all local data with one tap

---

## Tips & Tricks

- **Demo mode**: Without an API key, you can still browse stations but prices may be outdated
- **Offline support**: The app caches recent searches — works without internet
- **Cross-border**: Set country to FR while in Belgium to see French prices nearby
- **Battery saving**: Disable background alerts in Settings to save battery
- **Privacy**: All data is stored locally by default — nothing is sent to any server unless TankSync is explicitly enabled

---

## Reporting Bugs & Suggesting Features

We welcome feedback! See [[Reporting-Issues]] for how to report bugs and suggest improvements.

---

## More Resources

- [[Features]] — Complete feature list
- [[Getting-Started]] — Developer setup guide
- [[Security]] — Privacy and security details
