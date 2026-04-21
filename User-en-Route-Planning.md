# Route Planning

Find the right refuel stop for a planned trip — not just "cheapest near me", but "cheapest on the way".

## Start a route search

From the **Search** tab, pick **Route**. Enter:

- **Start** — your current GPS location, or type a start city/postal code
- **Destination** — city, postal code, or coordinates
- **Fuel type** — the fuel you're looking for
- **Segment length** — how far apart candidate stations should be (50 to 1000 km)
- **Search strategy** — see below

The app queries the open-data routing service (OSRM) to compute a polyline, then samples candidate stations near the polyline and fetches prices for them.

## The three strategies

### 🎯 Cheapest

Picks the single lowest-price station on the entire route.

Best for: long trips where you only refuel once and want maximum savings.

### ⚖️ Balanced *(default)*

Scores each candidate by a mix of price and proximity to the polyline. A station 5 km off-route but 10 c/L cheaper may win; a station 50 km off-route has to be much cheaper to win.

Best for: most day-to-day trips where a small detour is acceptable.

### 📏 Uniform

Divides the route into equal segments and suggests one stop per segment.

Best for: long-distance cross-border drives where you know you'll refuel multiple times.

## Results

The result list shows:

- **Distance from start** — how far along the route each station sits
- **Detour** — how many extra km you add vs. the straight route
- **Price**
- **Saving vs. average** — compared to the average on the route
- **Swipe right** — open the station in your navigation app

Switch to **All stations** if you want to see every station along the route, not just the best stops. The map shows the polyline and all pins.

## Tips

- Set **Avoid highways** in your profile if you want the router to prefer secondary roads.
- For very long routes (>500 km), give the search a few extra seconds — it samples many stations.
- If the start is "auto GPS" and you go offline, the route search falls back to the last fixed coordinates.

## Saved itineraries

Tap **Save route** on the results screen to keep the route for later. Saved itineraries appear at the top of the Route search form; tap to re-run the search with fresh prices.

---

**Next:** [EV Charging →](User-en-EV-Charging)
