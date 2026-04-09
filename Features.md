# Features

A comprehensive breakdown of all features in Tankstellen v4.x.

## Search

### GPS Search
Find nearby fuel stations using the device's GPS. Stations are sorted by distance or price. Results include real-time prices from government APIs.

### Postal Code / City Search
Search by postal code or city name. The app geocodes the input via Nominatim (OpenStreetMap) and queries the country-specific fuel price API.

### Fuel Type Selection
Filter results by fuel type: E5 (Super), E10, Diesel, LPG, or "All". Available fuel types vary by country.

### EV Charging Stations
Search for electric vehicle charging stations via the OpenChargeMap API. EV station cards show: operator, max power (kW), connector types (CCS/Type2/CHAdeMO), usage cost, and availability status.

## Route Search

### Along-the-Route Search
Enter start and destination (with autocomplete) plus optional intermediate stops. The route is calculated via OSRM (free, no API key). Stations are found every 15km along the route from country-specific APIs.

### Search Strategies
Three pluggable algorithms:
- **Uniform** -- thorough search at regular intervals
- **Cheapest** -- price-focused, finds absolute lowest prices
- **Balanced** -- combined price + proximity scoring

### Route Map
Polyline drawn on the map with station markers color-coded by price. Two view modes: "All stations" and "Best stops" (cheapest per segment). Select stations and send them as waypoints to Google Maps or Waze in driving order.

### Route Saving
Save routes to TankSync cloud for cross-device access. Load and manage saved routes from the "Saved routes" screen.

## Map

### Interactive Map
Full-screen map powered by flutter_map and OpenStreetMap. No Google Maps dependency.

### Marker Clustering
Uses `flutter_map_marker_cluster` to group dense station markers at lower zoom levels.

### Price Markers
Map markers display fuel prices directly. Pastel/flashy colors distinguish selected vs non-selected stations.

## Favorites

### Saved Stations
Mark any station as a favorite for quick access. Station data (name, address, prices) is persisted permanently in Hive storage (not subject to cache expiration).

### Swipe Actions
- Swipe right on any station card to open in maps/navigation
- Swipe left on favorites to remove
- Undo via snackbar

### Offline Access
Favorites are available offline from local storage. Prices refresh automatically when connected.

## Price Alerts

### Threshold Alerts
Set a target price for any fuel type at any station. When the price drops below the threshold, you get a notification.

### Background Monitoring
WorkManager runs every hour to check prices for all alert stations. Uses the Tankerkoenig batch API for efficiency.

### Notifications
Local push notifications via `flutter_local_notifications`. If TankSync is enabled, also push via ntfy.sh (UnifiedPush-compatible, no Google required).

## Price History & Predictions

### 30-Day Price Charts
Price history graph on every station detail page. Current price is auto-recorded on every visit. Falls back to TankSync server history when local data is empty.

### Best Time to Fill
Statistical analysis of price patterns to suggest optimal refueling times.

### Auto Fuel Type Detection
Charts auto-detect the best fuel type to display: diesel > e10 > e5 > first available.

## Station Detail

### Station Information
Full station details: name, brand, address, opening hours, all available fuel prices.

### Station Ratings
5-star rating system with three privacy modes:
- **Local only** -- stored on device
- **Private sync** -- synced to your TankSync database
- **Shared** -- visible to all database users

### Navigate
Open the station in Google Maps, Waze, or other navigation apps with one tap.

## Ignored Stations

Swipe left to hide any station from results, map, and routes. Synced to TankSync when configured. Undo via snackbar.

## Home Screen Widget

See favorite station prices without opening the app. Updated via background refresh.

## Profile & Settings

### Country Profiles
Switch between supported countries. Each country has its own fuel types, API, currency, and postal code format.

### Search Configuration
- Search radius (adjustable)
- Route segment interval (50-1000 km)
- Highway avoidance toggle
- Show/hide fuel stations and/or EV charging stations

### API Key Management
Enter and manage API keys. Status indicators show whether each key is configured and valid. Links to registration pages.

### Data Transparency
View all stored data, cache sizes, and sync status. Clear cache, delete all data, or export error traces.

## TankSync (Cloud Sync)

### Optional Backend
Self-hostable Supabase backend for cross-device sync. Never required -- the app works fully offline.

### Setup Wizard
Multi-step guided flow with "Create new" and "Join existing" paths. QR code sharing for easy database joining.

### Authentication
- **Anonymous** -- UUID-based, no email required
- **Email** -- optional, enables cross-device sync via Supabase Auth
- **Link Device** -- copy UUID to another device to merge data

### What Syncs
Favorites, alerts, ignored stations, station ratings, itineraries, and price history. All with Row Level Security.

### Data Sovereignty
Users can view, export, or delete all server data from the Data Transparency screen. Disconnect TankSync entirely at any time.

## Accessibility

- Meets `androidTapTargetGuideline` (48x48dp minimum tap targets)
- Semantic labels throughout
- Responsive layout with `isWideScreen()` for split-view support

## Privacy

- No Firebase, no Google Play Services, no tracking
- No advertising identifiers
- GDPR-compliant with full data transparency
- See [[Security]] for details

## Navigation

### Bottom Navigation Bar
Four top-level destinations: Search, Map, Favorites, Settings. Smooth slide + fade animations (280ms) between tabs with horizontal swipe support.

### Bounce Animations
Nav bar icons animate on selection with outlined/filled icon switching.

## Related Pages

- [[Architecture]] -- How features are organized in the codebase
- [[Getting-Started]] -- Running the app
- [[Security]] -- Privacy and data handling
