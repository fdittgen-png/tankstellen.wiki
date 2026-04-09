# Architecture

Tankstellen follows a **feature-first clean architecture** pattern. Each feature owns its data models, domain entities, providers, and presentation widgets. Shared infrastructure lives in `lib/core/`.

## Layer Diagram

```
+---------------------------------------------------------------+
|                     Navigation Shell                           |
|  Bottom Navigation: Search | Map | Favorites | Settings       |
+-------------------------------+-------------------------------+
                                |
+-------------------------------v-------------------------------+
|                     Presentation Layer                         |
|  lib/features/*/presentation/                                  |
|  Widgets, Screens, UI components                               |
+-------------------------------+-------------------------------+
                                |
                          reads / watches
                                |
+-------------------------------v-------------------------------+
|                      Provider Layer                            |
|  lib/features/*/providers/                                     |
|  Riverpod notifiers and computed providers                     |
+-------------------------------+-------------------------------+
                                |
                           calls into
                                |
+-------------------------------v-------------------------------+
|                     Service Layer                              |
|  lib/core/services/                                            |
|  StationService (abstract)                                     |
|  StationServiceChain (fallback orchestrator)                   |
+-------------------------------+-------------------------------+
                                |
                    delegates to (per country)
                                |
+-------------------------------v-------------------------------+
|                  Service Implementations                       |
|  lib/core/services/impl/                                       |
|  TankerkoenigStationService (DE)                               |
|  PrixCarburantsStationService (FR)                             |
|  EControlStationService (AT)                                   |
|  MitecoStationService (ES) ... and more                        |
+-------------------------------+-------------------------------+
                                |
+-------------------------------v-------------------------------+
|                     Core Infrastructure                        |
|  lib/core/cache/       -- CacheManager + HiveStorage           |
|  lib/core/error/       -- Exception types                      |
|  lib/core/error_tracing/ -- TraceRecorder, breadcrumbs         |
|  lib/core/storage/     -- HiveStorage (local persistence)      |
+-------------------------------+-------------------------------+
                                |
+-------------------------------v-------------------------------+
|                      External APIs                             |
|  Tankerkoenig, Prix-Carburants, E-Control, MITECO,             |
|  MIMIT/MISE, OK/Shell DK, OpenChargeMap, OSRM, Nominatim      |
+---------------------------------------------------------------+
                                |
                    optional sync (TankSync)
                                |
+-------------------------------v-------------------------------+
|                   Supabase Backend (optional)                  |
|  favorites, alerts, price_history tables (all with RLS)        |
|  Edge Functions: price_checker, trend_calculator               |
|  Push: ntfy.sh (UnifiedPush-compatible)                        |
+---------------------------------------------------------------+
```

## Directory Structure

```
lib/
  app/              # App entry, routing, theme
  core/
    api/            # API key validation
    cache/          # CacheManager, CacheKey, CacheTtl, CacheEntry
    constants/      # ApiConstants, AppConstants
    country/        # Country config, activeCountryProvider
    error/          # Exception classes (ApiException, etc.)
    error_tracing/  # TraceRecorder, breadcrumb collector
    language/       # Locale management
    location/       # LocationService, UserPositionProvider
    network/        # Shared Dio configuration
    services/       # StationService interface, ServiceResult,
                    # StationServiceChain, GeocodingChain,
                    # service_providers.dart (DI registry)
      impl/         # Concrete API implementations per country
    storage/        # HiveStorage (Hive boxes, persistence)
    sync/           # TankSync cloud backend (optional)
    utils/          # geo_utils, price_utils, etc.

  features/
    alerts/         # Price drop notifications
    calculator/     # Trip cost calculator
    favorites/      # Saved station management
    map/            # Interactive map with clustering
    price_history/  # 30-day charts & predictions
    profile/        # Settings & preferences
    report/         # Error reporting
    route_search/   # Along-the-route cheapest station
    search/         # GPS/ZIP/city search, station list
    setup/          # First-run wizard, API key entry
    station_detail/ # Single station detail view
    sync/           # Cross-device sync UI
    widget/         # Home screen widget

  l10n/             # ARB files (23 languages)
```

Each feature has `data/`, `domain/`, `providers/`, `presentation/` sub-directories (only the ones it needs).

## Service Chain Pattern

`StationServiceChain` is the central reliability mechanism. It wraps any `StationService` implementation and adds caching + fallback:

```
                    Request arrives
                         |
            +------------v------------+
            | In-flight deduplication |
            | (same cache key?)       |
            +-----+------+-----------+
                  |      |
             yes  |      | no
                  |      |
         await   |      v
         shared  | +----+----+
         future  | | Fresh   |  cache entry exists and age < TTL
                 | | cache?  |
                 | +--+---+--+
                 |    |   |
                 |  yes   no
                 |    |   |
                 v    v   v
          return data | +---------+
                      | | API     |  call _primary.searchStations()
                      | | call    |
                      | +--+---+--+
                      |    |   |
                      |  ok    error
                      |    |   |
                      |    v   v
                      | cache  | +----------+
                      | result | | Stale    |  cache entry exists, any age
                      |        | | cache?   |
                      |        | +--+----+--+
                      |           |      |
                      |         yes      no
                      |           |      |
                      |           v      v
                      |     return    throw
                      |     isStale   ServiceChainExhaustedException
                      |     =true     (with accumulated errors)
```

**Properties:**
- **Request coalescing**: Concurrent identical requests share one Future
- **Fresh-first**: Avoids unnecessary API calls when cache is valid
- **Graceful degradation**: Stale data is better than no data
- **Error accumulation**: All failures are attached to the result via `ServiceResult.errors`

## Data Flow: GPS Search

When the user taps the GPS search button:

1. **UI**: `SearchScreen` triggers GPS button tap
2. **Provider**: `SearchState.searchByGps()` is called
3. **Location**: `LocationService.getCurrentPosition()` requests device GPS
4. **Geocoding** (optional): `NominatimGeocodingProvider` reverse-geocodes GPS coordinates
5. **SearchParams**: Constructed from GPS coords + active profile settings (fuel type, radius, sort)
6. **Service dispatch**: `stationServiceProvider` checks `activeCountryProvider` and returns the correct `StationServiceChain`
7. **StationServiceChain**: Runs the 4-step fallback (fresh cache -> API -> stale cache -> error)
8. **Provider**: `state = AsyncValue.data(result)`
9. **UI**: Rebuilds station list, shows source/freshness banner

## Riverpod Provider Patterns

The project uses Riverpod 3.0 with code generation (`@riverpod` annotations).

### AsyncNotifier for API calls

```dart
@riverpod
class SearchState extends _$SearchState {
  @override
  AsyncValue<ServiceResult<List<Station>>> build() {
    return AsyncValue.data(ServiceResult(data: const [], ...));
  }

  Future<void> searchByGps() async {
    state = const AsyncValue.loading();
    try {
      final result = await ...;
      state = AsyncValue.data(result);
    } catch (e, st) {
      state = AsyncValue.error(e, st);
    }
  }
}
```

### Keep-alive singletons

For services that must persist across the app lifecycle:

```dart
@Riverpod(keepAlive: true)
CacheManager cacheManager(Ref ref) {
  return CacheManager(ref.watch(hiveStorageProvider));
}
```

Use `keepAlive: true` for: storage, favorites, profiles, auth, ignored stations.
Use plain `@riverpod` for: search results, station detail, price history.

### Derived providers

```dart
@riverpod
bool isFavorite(Ref ref, String stationId) {
  final favorites = ref.watch(favoritesProvider);
  return favorites.contains(stationId);
}
```

### Country-dispatched DI

The `stationServiceProvider` reads `activeCountryProvider` and returns the appropriate `StationServiceChain` for that country. Changing the active country automatically invalidates all dependent providers.

## Cache Architecture

All caching goes through `CacheManager` (`lib/core/cache/cache_manager.dart`). Direct calls to `HiveStorage.cacheData()` are forbidden.

### TTL Policy

| Data Type | TTL | Rationale |
|-----------|-----|-----------|
| Station search | 5 min | Prices change frequently |
| Station detail | 15 min | Opening hours change rarely |
| Prices batch | 5 min | Matches Tankerkoenig rate limit |
| Geocode results | 24 hours | ZIP codes don't move |
| Station data | 30 min | Cached for favorites offline view |
| City search | 30 min | City name lookups are stable |

### Staleness Semantics

1. **Fresh cache** (`getFresh`): age < TTL. Used as primary data source to skip the API call.
2. **Stale cache** (`get`): any age. Used as fallback when the API fails. Marked `isStale = true`.
3. **Eviction**: `evictExpired()` removes entries older than 3x their TTL to prevent unbounded growth.

## Error Handling

Exception types in `lib/core/error/exceptions.dart`:

| Exception | When |
|-----------|------|
| `ApiException` | HTTP or API-level error (status code, message) |
| `CacheException` | Hive storage failure |
| `LocationException` | GPS or geocoding failure |
| `NoApiKeyException` | Tankerkoenig used without configured key |
| `ServiceChainExhaustedException` | All fallbacks exhausted |

The `TraceRecorder` in `lib/core/error_tracing/` captures breadcrumbs (recent user actions, API calls) so that when an error occurs, the full context is available for diagnosis.

## TankSync Architecture

TankSync is the optional Supabase backend. It is never required -- the app works fully without it.

- **Auth**: Anonymous UUID (no email required), optional email auth for cross-device sync
- **Tables** (all with Row Level Security): favorites, alerts, price_history, corrections, itineraries, ignored_stations, station_ratings
- **Edge Functions**: `price_checker` (every 15 min, evaluates alerts), `trend_calculator` (hourly aggregation)
- **Push**: ntfy.sh (UnifiedPush-compatible, no Google required)
- **Data transparency**: Users can view, export, or delete all server data

### Local-First Data Strategy

- **Save locally first, then sync to server** -- never block UI on network
- **Load from DB, then overwrite with local** -- local always wins on conflict
- **Sync adds/changes but never deletes** -- only explicit user actions trigger server deletes

## Architecture Decision Records

Key architectural decisions are documented as ADRs in `docs/decisions/`:

| ADR | Decision |
|-----|----------|
| 0001 | Use Riverpod over BLoC |
| 0002 | Local-first architecture |
| 0003 | No Firebase or Google Play Services |
| 0004 | Hive for local storage |
| 0005 | Service chain fallback pattern |
| 0006 | 23-language i18n strategy |
| 0007 | MIT license choice |

## Related Pages

- [[Getting-Started]] -- Environment setup
- [[Testing]] -- Test pyramid and conventions
- [[Security]] -- API key storage and GDPR
- [[Adding-a-Country]] -- How to add a new country API
