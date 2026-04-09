# Adding a Country

Adding support for a new country's fuel price API is the most common type of contribution. This guide walks through every file you need to create or modify.

## Prerequisites

- A publicly accessible fuel price API (free, no GPL data license)
- API documentation or example responses
- Country-specific fuel type names and postal code format

## Step-by-step

### 1. Create the Station Service

**File:** `lib/core/services/impl/<country>_station_service.dart`

This is the core implementation. It must implement `StationService` and handle fetching + parsing station data from the country's API.

```dart
import 'package:dio/dio.dart';
import '../dio_factory.dart';
import '../mixins/station_service_helpers.dart';
import '../service_result.dart';
import '../station_service.dart';

/// <Country> fuel prices from <API provider>.
class ExampleStationService
    with StationServiceHelpers
    implements StationService {
  final Dio _dio = DioFactory.create(
    connectTimeout: const Duration(seconds: 15),
    receiveTimeout: const Duration(seconds: 15),
  );

  @override
  Future<ServiceResult<List<Station>>> searchStations(
    SearchParams params, {
    CancelToken? cancelToken,
  }) async {
    try {
      final response = await _dio.get(
        'https://api.example.com/stations',
        queryParameters: {
          'lat': params.lat,
          'lng': params.lng,
          'radius': params.radiusKm,
        },
        cancelToken: cancelToken,
      );

      final items = response.data as List<dynamic>? ?? [];
      final stations = items.map((item) {
        return Station(
          id: 'xx-${item['id']}',       // prefix with country code
          name: item['name'] ?? '',
          brand: item['brand'] ?? '',
          lat: (item['lat'] as num).toDouble(),
          lng: (item['lng'] as num).toDouble(),
          dist: 0,
          e5: (item['petrol'] as num?)?.toDouble(),
          diesel: (item['diesel'] as num?)?.toDouble(),
          isOpen: true,
        );
      }).toList();

      // Calculate distances and filter by radius
      for (var i = 0; i < stations.length; i++) {
        stations[i] = stations[i].copyWith(
          dist: roundedDistance(
            params.lat, params.lng,
            stations[i].lat, stations[i].lng,
          ),
        );
      }
      final filtered = filterByRadius(stations, params.radiusKm);
      sortStations(filtered, params);

      return wrapStations(filtered, ServiceSource.exampleApi);
    } on DioException catch (e) {
      throwApiException(e, defaultMessage: 'Network error');
    }
  }
}
```

**Key patterns:**

- Use `DioFactory.create()` for HTTP -- never create raw `Dio()` instances
- Mix in `StationServiceHelpers` for distance, filtering, sorting, and wrapping utilities
- For APIs that return all stations nationally (no radius query), also mix in `CachedDatasetMixin` for in-memory caching with TTL
- Prefix station IDs with the country code to avoid collisions
- Always handle `DioException` and call `throwApiException`

**Reference implementations:**

| Pattern | Example File |
|---------|-------------|
| Radius query with API key | `tankerkoenig_station_service.dart` (DE) |
| Download all, filter locally | `denmark_station_service.dart` (DK) |
| Dataset with CSV parsing | `portugal_station_service.dart` (PT) |

### 2. Add ServiceSource Enum Value

**File:** `lib/core/services/service_result.dart`

```dart
enum ServiceSource {
  // ... existing entries ...
  exampleApi('Example API'),        // add this
}
```

### 3. Register in Service Providers

**File:** `lib/core/services/service_providers.dart`

```dart
import 'impl/example_station_service.dart';

final _countryServiceFactories = <String, StationService Function(Ref, CacheStrategy)>{
  // ... existing entries ...
  'XX': (ref, cache) => StationServiceChain(
    ExampleStationService(), cache,
    errorSource: ServiceSource.exampleApi, countryCode: 'XX',
  ),
};
```

If the API requires an API key, follow the `'DE'` pattern (check `storage.hasApiKey()` first).

### 4. Add Country Configuration

**File:** `lib/core/country/country_config.dart`

```dart
static const example = CountryConfig(
  code: 'XX',
  name: 'Example Country',
  flag: '\u{1F1FD}\u{1F1FD}',      // flag emoji
  currency: 'EUR',
  currencySymbol: '\u20ac',
  locale: 'xx_XX',
  postalCodeLength: 5,
  postalCodeRegex: r'^\d{5}$',
  postalCodeLabel: 'Postal code',
  requiresApiKey: false,
  apiProvider: 'Example Data Provider',
  attribution: 'Data: example.com',
  fuelTypes: ['Petrol 95', 'Diesel'],
  examplePostalCode: '10000',
  exampleCity: 'Capital City',
);
```

Then add it to `Countries.all`.

### 5. Add Country Bounding Box

**File:** `lib/core/country/country_bounding_box.dart`

```dart
'XX': CountryBoundingBox(minLat: 40.0, maxLat: 50.0, minLng: -5.0, maxLng: 10.0),
```

Use generous margins (1-2 degrees) around the country's actual boundaries. Source coordinates from OpenStreetMap or Natural Earth data.

### 6. Add Fuel Type Mapping

**File:** `lib/features/search/domain/entities/fuel_type.dart`

```dart
case 'XX':
  return [FuelType.e5, FuelType.diesel, FuelType.electric, FuelType.all];
```

Map the country's local fuel names to the canonical `FuelType` values. If a country sells a fuel type not in the sealed class, add a new `FuelType` subclass.

### 7. Write Tests

**Required:** Create `test/core/services/impl/<country>_station_service_test.dart`

Test at minimum:

- Parsing a valid API response into `Station` objects
- Handling empty responses gracefully
- Handling network errors (`DioException`)
- Distance calculation and radius filtering
- Station ID prefixing

Use fakes, not mocks.

### 8. Run Checks

```bash
flutter analyze --no-fatal-infos   # must be zero warnings
flutter test                        # must pass
```

## File Summary

| File | Action | Required |
|------|--------|:--------:|
| `lib/core/services/impl/<country>_station_service.dart` | Create | Yes |
| `lib/core/services/service_result.dart` | Add enum value | Yes |
| `lib/core/services/service_providers.dart` | Add import + factory entry | Yes |
| `lib/core/country/country_config.dart` | Add config + update `all` list | Yes |
| `lib/core/country/country_bounding_box.dart` | Add bounding box | Yes |
| `lib/features/search/domain/entities/fuel_type.dart` | Add `fuelTypesForCountry` case | Yes |
| `test/core/services/impl/<country>_station_service_test.dart` | Create | Yes |
| `lib/l10n/app_*.arb` | Localized strings | Optional |

## Proposing a New Country

Use the GitHub issue template `.github/ISSUE_TEMPLATE/new_country.yml` when proposing a new country. Include:

- API documentation URL
- Whether an API key is required
- Available fuel types
- Data license (must be compatible with MIT)

## Related Pages

- [[Architecture]] -- Service layer and provider patterns
- [[Testing]] -- Test conventions
- [[Contributing]] -- Git workflow and PR process
