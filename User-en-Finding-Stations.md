# Finding Stations

## One big Search button

The bottom bar has five spots, and the big round **Search** button sits in the middle, raised into a little notch so it's always the easiest thing to reach. It's the one button you use to find fuel or charging anywhere in the app:

- **From any screen** → tap it to start a search.
- **On the results list or map** → it opens a short **Criteria** sheet (fuel type, how far, nearby vs along a route).
- **Inside that sheet** → tap **Search** again to run it.

The button is smart: its label changes to match what it'll do, and in route mode it waits until you've typed a destination. You never have to hunt for separate "search nearby" and "search along route" buttons — it's all the one button.

## Search modes

In the Criteria sheet you pick how the app looks for stations:

### Nearby (GPS)
Uses your current location. Pick:
- **Fuel type** — E10 / E5 / Super 98, Diesel, LPG, CNG, E85, or EV charging (the list adapts to your country)
- **Radius** — how far to look
- **Open now**, **highway only**, and **amenities** (shop, car wash, air, WC) if you want to narrow it down

The results can be sorted by **Distance**, **Price**, **A–Z**, or **24 h** (always-open first). A small line tells you which official open-data source the prices came from.

## Reading a station card

Each result is a card you can read at a glance:

![Search results — nearby stations with prices, trend arrows, ratings and distance](screenshots/search-results.png)

- **Price** — the headline price for the fuel you searched for.
- **Trend arrow** — ▲ / ▼ / ▬ next to the price tells you whether this station's price has been going up, down, or holding steady lately.
- **Star rating** — the community rating (and your own, if you've rated it).
- **Amenities** — little icons for shop, car wash, air, toilets, and so on.
- **Distance** from you, and **how fresh** the price is ("2 min ago").
- **★ favourite** — tap the star to save it.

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

Switch to the **Map** tab. Every station in view is a coloured pin:

![Map view — colour-coded price pins from cheap (green) to expensive (red)](screenshots/map-view.png)

- **Colour** shows price at a glance — green is cheap, red is expensive (relative to what's on screen).
- **Cluster markers** group pins when you zoom out; tap to zoom in.
- **Tap a pin** for a compact card with the price and a button to go there.
- An **EV toggle** flips the map to show charging points instead of fuel.
- A **share** button lets you send the current view to a friend.

Long-press anywhere on the map to drop your own marker and search from that spot.

The map uses OpenStreetMap — free, no Google, fully privacy-respecting.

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

## The fuel-cost calculator

Want to know what a trip will cost before you set off? The built-in **fuel-cost calculator** does the sum for you. Give it three numbers:

- **Distance** of the journey
- Your car's **consumption** (L/100 km)
- The **fuel price**

…and it tells you the **litres** you'll burn, the **total cost**, and the **cost per kilometre**. It smart-fills the consumption and price from your own data when it can, so often you only type the distance. Handy for deciding whether a cheaper station a little further away is actually worth the detour.

## Home-screen widget

Add the Sparkilo widget to your home screen for at-a-glance prices without opening the app.

- The widget shows your cheapest favorite (or the nearest station) and the current price.
- Tap the widget — opens the station detail directly. The route is correct whether the app was cold-killed or already warm in memory.
- Tap the **refresh icon** — re-pulls live prices in the background without opening the app at all.
- Background prices are refreshed automatically every 30 min (charging) or 1 h (otherwise), respecting Doze.

If the widget shows stale data and the refresh icon doesn't help, see [Troubleshooting](User-en-Troubleshooting-FAQ#home-screen-widget-doesnt-update).

---

**See also:** [Favorites & Alerts](User-en-Favorites-And-Alerts) · [Route Planning](User-en-Route-Planning)
**Next:** [Favorites & Alerts →](User-en-Favorites-And-Alerts)
