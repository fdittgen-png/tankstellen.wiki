# Finding Stations

Three ways to search, plus the map view.

## Search modes

### Nearby (GPS)
Uses your current location. Pick:
- **Fuel type** — Diesel, E5, E10, E98, LPG, CNG, or EV charging
- **Radius** — 1 to 50 km
- **Sort** — by price (default) or by distance

Result list shows brand, address, opening status, freshness ("2 min ago"), and price.

### By postal code
Type a postal code matching your active country's format (5 digits DE, 5 digits FR, etc.). Useful for checking prices before a trip.

### By city
Type a city name. The app uses OpenStreetMap Nominatim to geocode. Results are cached for 24 hours.

## Filters

Tap the filter icon to narrow down:

- **Open now** — exclude closed stations
- **Amenities** — car wash, shop, toilets, air, jet wash (when reported by the data source)
- **Accepted payment methods** — Apple Pay, Google Pay, contactless, brand apps, etc.
- **Ignored stations** — previously hidden stations stay hidden across all searches

## Freshness indicator

Every result shows when the price was last updated. Colors:

- **Green** — less than 5 minutes old
- **Yellow** — 5-30 minutes old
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

- Full address + opening hours
- All fuel types + prices (if reported)
- Accepted payment methods (and a shortcut to launch the payment app)
- Accepted brand loyalty programs
- Price history (last 30 days, if your phone has recorded any)
- "Best time to fill" recommendation (after the learning phase — see [Price History](User-en-Price-History-And-Predictions))
- Rate the station (★ 1-5) — private, private-with-sync, or shared
- Add to favorites
- Set a price alert

---

**Next:** [Favorites & Alerts →](User-en-Favorites-And-Alerts)
