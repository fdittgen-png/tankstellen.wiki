# Finding Stations

## The central search FAB

Every tab in the bottom navigation bar wraps around one big **search FAB** in the middle. It's the single hit-target for finding stations across the whole app:

- **From any tab** → opens the Search branch.
- **On the Search results or Map view** → opens the **Criteria** sheet (fuel type, radius, source, route mode).
- **Inside the Criteria sheet** → a second tap **runs** the search.

The button is context-aware: its icon and tooltip change to match what it'll do, and in route mode it's greyed out until you've entered a destination. The old inline "Search nearby" and "Search along route" buttons are gone — the FAB owns it all.

## Search modes

In the Criteria sheet you pick how the app looks for stations:

### Nearby (GPS)
Uses your current location. Pick:
- **Fuel type** — Diesel, E5, E10, Super 98, LPG, CNG, or EV charging (the list adapts to your country)
- **Radius** — 1 to 50 km
- **Sort** — by price (default) or by distance

Result list shows brand, address, opening status, freshness ("2 min ago"), and price.

### By postal code
Type a postal code matching your active country's format (5 digits DE, 5 digits FR, 4 digits AT, etc.). Useful for checking prices before a trip.

### By city
Type a city name. The app uses OpenStreetMap Nominatim to geocode. Results are cached for 24 hours.

### Along a route
Switch the source to **Route** and enter a destination — see [Route Planning](User-en-Route-Planning) for the full flow, including "Best stops" mode.

## Filters

Inside the Criteria sheet, tap the filter row to narrow down:

- **Open now** — exclude closed stations
- **Amenities** — car wash, shop, toilets, air, jet wash (when reported by the data source)
- **Accepted payment methods** — Apple Pay, Google Pay, contactless, brand apps, etc.
- **Ignored stations** — previously hidden stations stay hidden across all searches

## Freshness indicator

Every result shows when the price was last updated. Colors:

- **Green** — less than 5 minutes old
- **Yellow** — 5–30 minutes old
- **Orange** — up to a few hours old (offline or stale cache)
- **Red-outlined** — clearly stale, more than a day old

If you see stale data, tap the refresh button at the top. The app will retry the live API.

## Map view

Switch to the **Map** tab. Every station in view is a pin:

- **Color** reflects price relative to the range in view (green = cheap, red = expensive)
- **Cluster markers** appear when zoomed out; tap to zoom in
- **Tap a pin** to see a compact info card with price and an action button

Long-press the map to drop a custom marker and search from that point.

The map uses OpenStreetMap — free, no Google dependency, fully privacy-respecting.

## Swipe actions on result cards

On any station card in the list:

- **Swipe right** — open in your default navigation app (Google Maps, Waze, OsmAnd, Organic Maps)
- **Swipe left** — hide the station from results (you can unhide via **Settings → Ignored stations**)

## Station detail

Tap a station to see:

- A prominent **brand header** at the top — falls back through brand → name → street, so an Intermarché with an empty brand field still renders "Intermarché" big rather than the street address.
- Full address + opening hours
- All fuel types + prices (if reported) in a dedicated prices section
- Accepted payment methods (and a shortcut to launch the payment app)
- Accepted brand loyalty programs
- Price history (last 30 days, if your phone has recorded any)
- "Best time to fill" recommendation (after the learning phase — see [Price History](User-en-Price-History-And-Predictions))
- Rate the station (★ 1–5) — private, private-with-sync, or shared
- Add to favorites
- Set a price alert

The AppBar at the top is intentionally minimal — back arrow + actions. The station name and the cheapest-price chip used to live up there but they doubled the brand header in the body, so they're gone. No more fly-in animation either; the page lands clean.

## Home-screen widget

Add the Tankstellen widget to your Android home screen for at-a-glance prices without opening the app.

- The widget shows your cheapest favorite (or the nearest station) and the current price.
- Tap the widget — opens the station detail directly. The route is correct whether the app was cold-killed or already warm in memory.
- Tap the **refresh icon** — re-pulls live prices in the background without opening the app at all.
- Background prices are refreshed automatically every 30 min (charging) or 1 h (otherwise), respecting Doze.

If the widget shows stale data and the refresh icon doesn't help, see [Troubleshooting](User-en-Troubleshooting-FAQ#home-screen-widget-doesnt-update).

---

**See also:** [Favorites & Alerts](User-en-Favorites-And-Alerts) · [Route Planning](User-en-Route-Planning)
**Next:** [Favorites & Alerts →](User-en-Favorites-And-Alerts)
