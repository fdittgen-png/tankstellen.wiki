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

### Independent station label
Stations returned by a country API without a detectable brand (common for small
independents in France / Prix Carburants, where the upstream data has no brand
field at all) get an explicit **"Station indépendante"** subtitle under the
street address. This replaces the previous "brand just disappears" behaviour
that made it impossible to tell a genuine independent from a brand-detection
bug. The label is rendered in muted italic and the underlying `brand` value is
the sentinel `BrandRegistry.independentLabel`; chip filters still bucket this
into `Others` so the filter counts stay consistent with the display.

### Foldable Services section
On stations with many services (highway / 24/7 automats routinely return 10+),
the **Services** section is an `ExpansionTile` collapsed by default. The
header shows the service count in parentheses -- e.g. "Services (10)" -- so
you can see the magnitude at a glance without needing to expand. Tapping the
header expands the chips with the standard Material animation; tapping again
collapses them. Keeps the detail screen's rating + price-history sections
visible above the fold.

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

## Driving Mode

Full-screen, in-car friendly map view. Tap the **car icon** on the regular map to enter driving mode:
- Large, distance-based markers optimized for at-a-glance reading
- Three large action buttons: Position / Nearest / Exit
- Auto-refresh as you drive (configurable distance threshold)
- Optional voice announcements when a cheap station is nearby
- Wake-lock keeps the screen on while in driving mode

## Vehicle Profiles

Manage one or more **vehicle profiles** for personalised consumption and EV recommendations:
- Combustion vehicles: tank capacity (L), preferred fuel type
- EV vehicles: battery (kWh), max charging power (kW), supported connector types (CCS / Type 2 / CHAdeMO / Tesla), min/max state-of-charge preferences
- Hybrids supported (both combustion and EV fields)
- Vehicle data feeds the Calculator, Carbon dashboard, and EV station ranking

## Fuel Consumption Tracking

Log every fill-up to compute real-world consumption and cost trends:
- **Manual entry** -- date, fuel type, litres, total cost, odometer reading, optional notes
- **Receipt scan** -- point the camera at a station receipt; OCR extracts litres, total cost, and date for verification
- **OBD-II import** -- read the odometer reading directly from the car's diagnostic port via an ELM327 adapter (Bluetooth integration ready, currently uses a fake transport pending hardware testing)
- Per-vehicle consumption charts in L/100km
- Per-station price history derived from your own fill-ups

## Calculator

Quick fuel-related calculations from the Settings menu:
- Tank fill cost ("how much does a full tank cost at this station?")
- Cross-station price comparisons (worth driving X km for Y c/L savings?)
- Per-vehicle fuel budget projections

## Carbon Footprint Dashboard

Tracks your CO2 emissions from logged fill-ups:
- Total emissions per vehicle (kg CO2)
- 30-day rolling chart
- Comparison against country-average vehicle emissions
- Includes both combustion (well-to-wheel) and EV (grid-mix-aware) calculations

## Saved Itineraries

Multi-stop route planner that survives across sessions:
- Save a planned route with start, destination, intermediate waypoints, and preferred fuel
- Sync to TankSync for cross-device access
- Re-run a saved route to refresh prices
- Export waypoints to Google Maps / Waze / Apple Maps in driving order

## Brand Registry & Filter

Country-specific brand recognition and filtering:
- Internal **brand registry** maps the raw brand strings returned by APIs (Total, TotalEnergies, Total Access, Esso, Shell, etc.) to canonical brand entries with logos
- Filter results by one or many brands via the criteria sheet
- Brand chip strip on the search results screen for one-tap filtering
- Quality score per country shown in the Brand Coverage page (Settings > Diagnostics)

## Landing Screen Selection

Choose what the app opens to after launch (Profile > Edit > Landing screen):
- **Nearest stations** (default) -- search GPS-nearby stations
- **Cheapest nearby** -- pre-sorted by price
- **Favorites** -- straight to the favorites tab
- **Map** -- open the map at your last known location

The router applies your preference only on transitions out of consent / setup, never on every navigation back to `/`.

## Onboarding & Setup

Multi-step wizard on first launch:
1. Welcome screen with hero icon and language picker
2. Country selector with API source info per country
3. Optional API key input with format validation (UUID 8-4-4-4-12)
4. Profile defaults (preferred fuel, default radius, landing screen)
5. GDPR consent (granular: location, error reporting, cloud sync)

A "demo mode" path is always available -- users can skip the API key step and explore the app with sample data.

## Help Banners

First-run educational banners on key screens (search criteria, favorites, alerts) that explain non-obvious features. Each banner is dismissible and the dismissal is persisted per-banner via `StorageKeys.helpBanner*`.

## Community Reports

Users can flag incorrect prices and open/closed status at any station via the
**"Signaler un problème"** screen reached from the station detail page's
flag icon. The feature is country-aware:

- **Germany with a Tankerkoenig API key** -- reports are submitted to the
  official Tankerkoenig complaint endpoint AND, if TankSync is connected,
  also logged to the TankSync community reports table.
- **Any other country with TankSync connected** -- reports are logged to
  the TankSync community reports table only, tagged with the **actual**
  country code (previously this was hardcoded to "DE", mislabelling every
  French / Spanish / Italian report as German data).
- **Countries without TankSync and without a Tankerkoenig key** -- the
  screen shows an explicit error-container banner explaining that no
  reporting backend is configured, and the submit button is disabled.
  Previously the submit button stayed enabled and silently failed on
  every attempt.

The fuel-type report set today is E5 / E10 / Diesel plus "shown open
but closed" / "shown closed but open". Additional fuel types (E85, SP98,
LPG) and metadata report types (wrong name, wrong address) are tracked in
[issue #484](https://github.com/fdittgen-png/tankstellen/issues/484) and
blocked on a Supabase schema change.

## Error Reporting & Observability

Opt-in Sentry-backed crash reporting plus a local error log you can
export from the Privacy dashboard.

### Sentry (opt-in)
During GDPR consent the user can toggle **Error Reporting** on. The app
initialises Sentry only when BOTH (a) the toggle is on, AND (b) a DSN is
resolvable. The DSN is resolved in this priority order:

1. User-stored `sentry_dsn` setting (for advanced users pointing at their
   own self-hosted Sentry instance)
2. Build-time `--dart-define=SENTRY_DSN=...` (baked in by the official
   release workflow from a GitHub Secret)
3. Empty -- Sentry is not initialised

If the DSN resolves but the user has revoked the consent toggle, Sentry
still does not initialise. No data leaves the device without explicit
consent.

### Local error log export
Regardless of Sentry state, the app records structured error traces
locally via `TraceRecorder` into a Hive box with a 7-day / 50-entry cap.
The **Privacy dashboard** (Settings > Privacy) has a "Copy error log to
clipboard (N)" button that serialises every trace into a pretty-printed
JSON document and copies it to the clipboard. The user can paste the
JSON into a GitHub issue, an email, or any text editor. The log contains
no personally identifying information -- just stack traces, error
categories, breadcrumbs, and app state snapshots.

This gives users a way to share bug reports with the maintainer even when
Sentry is not configured, and gives the maintainer a way to accept bug
reports without requiring users to opt into network-based crash reporting.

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
