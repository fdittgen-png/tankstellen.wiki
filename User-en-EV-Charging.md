# EV Charging

Tankstellen isn't only for fuel — it integrates EV charging station data worldwide via [OpenChargeMap](https://openchargemap.org).

## Enable EV

Open **Settings → Vehicles** and create an EV vehicle profile, or flip the **Show EV on map** toggle in the map overlay.

An EV vehicle profile has:

- **Battery capacity** (kWh)
- **Max AC charging power** (kW)
- **Max DC charging power** (kW)
- **Supported connectors** — Type 2, CCS, CHAdeMO, Tesla, Schuko, Type 1, 3-pin

When you search, the app filters stations down to those compatible with your vehicle's connectors.

## OpenChargeMap API key *(optional)*

OpenChargeMap works without a key at a slow rate limit. For snappier results get a free key:

- Create an account at [openchargemap.org](https://openchargemap.org).
- **My Profile → My Apps → New API key**.
- Paste into **Settings → API keys → OpenChargeMap**.

The key is stored securely on-device (same vault as the Germany key).

## Search

Tap the central **search FAB**, pick the **EV** fuel type in the Criteria sheet, and run the search. You can also use:

- **Radius search** — same as fuel, but returns charging stations
- **Filters**: connector types, minimum kW, only stations currently available (real-time status when reported)

EV stations appear as blue pins on the map. The color intensity reflects charging power (light blue = AC slow, dark blue = DC fast).

## Station detail (EV)

An EV station detail page shows:

- **Connectors** — type, quantity, max power per connector
- **Tariff** — price per kWh when known (not all operators publish)
- **Network** — e.g. Ionity, Fastned, Tesla
- **Availability status** — real-time when reported
- **Amenities** — food, restrooms, shopping
- **Opening hours** — 24/7 or operator-specified
- **Reviews** — from OpenChargeMap users

## Favorites & alerts

EV stations can be favorited just like fuel stations. On landscape phones and tablets the favorites list and alerts pane render **side-by-side** (see [Favorites & Alerts](User-en-Favorites-And-Alerts)). Price alerts are less useful for charging because most operators use flat per-kWh tariffs — but connector-availability alerts are on the roadmap.

## Cross-border

Earlier versions silently filtered out stations outside your "active country". This was intentionally removed — if you drive from Germany to France you see both countries' charging infrastructure on the same map. With 17 supported countries and OpenChargeMap's worldwide coverage, road-tripping across borders works out of the box.

---

**See also:** [Finding Stations](User-en-Finding-Stations) · [Route Planning](User-en-Route-Planning)
**Next:** [Consumption & OBD2 →](User-en-Consumption-And-OBD2)
