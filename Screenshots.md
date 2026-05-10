# Screenshots

Live screenshots of the **Sparkilo** app captured on a Samsung Galaxy S20 (Android 14, French locale) against the live `Prix Carburants` (France) API. UI is fully localised — these are the French strings; English / German renders the same screens.

> If you want raw assets to embed elsewhere, every image below is a PNG in [`screenshots/`](https://github.com/fdittgen-png/tankstellen/wiki/screenshots) at original 1080×2316 resolution.

---

## Find fuel & EV charging

### Search results
Real-time prices ranked by distance with brand 24h / amenity badges and a swipe-to-navigate hint. The bottom nav is constant: **Recherche · Carte · Favoris · Paramètres**.

![Search results — list of nearby stations with prices, distance, and 24h badges](screenshots/search-results.png)

### Search criteria
Modal sheet for nearby vs along-route, fuel type (Super E5 / E10 / Super 98), radius slider, and 8 amenity filters (Boutique, Lavage, Air, WC, Resto, DAB, WiFi, Recharge).

![Search criteria modal — nearby vs along-route, fuel type, radius slider, amenity chips](screenshots/search-criteria.png)

### Map view
Interactive map with green-to-red price markers and a one-tap driving-mode launcher (the blue car FAB). Range selector at the bottom (10 km in this shot).

![Map view — color-coded price markers across Hérault with the bon-marché/cher legend](screenshots/map-view.png)

### Map (EV)
Same map, EV mode: charger filter chips (Type 2 / CCS / CHAdeMO) and connector availability. EV stations from the Open Charge Map integration.

![Map view with EV charging stations — Type 2 / CCS / CHAdeMO filter chips](screenshots/map-ev-charging.png)

### Station detail
Per-fuel pricing with last-update timestamp, full address, opening hours, and region badge. Star to favorite, bell to set a price alert.

![Total station detail — Super E5 / E10 / Diesel / Super 98 prices, address, opening hours, region](screenshots/station-detail.png)

---

## Save & follow

### Favorites
Saved stations with multi-fuel pricing and swipe-to-navigate / swipe-to-remove gestures.

![Favorites tab — saved stations with per-fuel pricing](screenshots/favorites.png)

### Price alerts (list + create)
Threshold-based price alerts; one toggle per station + fuel type. Background check fires every 30 minutes.

| List | Create |
| --- | --- |
| ![Price alerts tab — single Diesel ≤ 2,200 € alert with on/off toggle](screenshots/price-alerts.png) | ![Create price alert dialog — pick fuel type, set target threshold in EUR/L](screenshots/price-alert-create.png) |

---

## Track your consumption (Medium + Full profiles)

The Consumption tab is hidden under the Basic profile. Pick **Medium** or **Full** in Settings → Use mode to surface it.

### Empty state
Fuel + Trips tabs; empty state guides the user to the first fill-up.

![Fuel consumption empty state with prominent Add fill-up CTA](screenshots/consumption-empty.png)

### Pick a station
Pre-fills brand, fuel type, and current price from the user's recent search results — no manual entry if you already searched the station.

![Pick a station picker — auto-fills brand, fuel type, and price from the search history](screenshots/consumption-pick-station.png)

### Tank + stats
Live tank level (OBD2-measured when an adapter is paired) plus L/100 km, cost/km, totals.

![Fuel consumption with data — tank level 30L / 429 km of range, consumption stats card](screenshots/consumption-tank-stats.png)

---

## Vehicle & OBD2 (Full profile)

The OBD2 stack is hidden under Basic + Medium. Pick **Full** in Settings → Use mode.

### Vehicle catalog picker
30+ vehicle catalog (more landing every release) keyed by make / model / year / engine.

![Vehicle catalog picker — searchable Peugeot / Renault list with engine + year + fuel](screenshots/vehicle-catalog-picker.png)

### Service reminders + Auto-record
One-tap reminder presets (Oil 15k km, Tires 20k km, Inspection 30k km) plus per-vehicle hands-free auto-record with configurable start-speed and save-delay sliders.

![Edit vehicle — Service reminder presets, Auto-record toggle with start-speed and save-delay sliders](screenshots/vehicle-edit.png)

### OBD2 + baseline calibration
Pair an ELM327-compatible adapter and the app learns a per-driving-situation fuel baseline (Idle, Stop & go, Urban, Highway, Decelerating, Climbing-loaded — 30 samples each).

![Edit vehicle — OBD2 adapter pairing block + 6-axis baseline calibration progress](screenshots/vehicle-obd2-baseline.png)

---

## Privacy first

### GDPR consent
Per-purpose GDPR consent at first launch — granular and revocable any time from Settings → Your Privacy.

![GDPR consent screen — per-purpose toggles for Location and Error Reporting](screenshots/privacy-consent.png)

### Privacy section in Settings
Five granular toggles for Location, Error Reporting, Cloud Sync, Community Wait Times, and VIN online decode.

![Settings → Your Privacy — 5 granular consent toggles](screenshots/settings-privacy.png)

### Privacy Dashboard
One-glance summary of what's stored, who has it, and which API keys are in use.

![Privacy Dashboard top — profile, API keys, cloud sync state, privacy summary](screenshots/privacy-dashboard.png)

### Export & delete
One-tap export of every stored row as JSON or CSV. One-tap delete-all.

![Privacy Dashboard scrolled — Data on this device counts + JSON / CSV export + delete-all](screenshots/privacy-dashboard-export.png)
