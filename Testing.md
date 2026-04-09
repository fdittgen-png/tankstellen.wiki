# Testing

Every change must include tests -- no exceptions. This page covers the testing pyramid, conventions, helpers, and how to run tests.

## Testing Pyramid (70/20/10)

| Level | Target | Speed | What to Test |
|-------|--------|-------|-------------|
| **Unit (70%)** | ~1ms | Providers, services, models, utils, error classification, cache TTL |
| **Widget (20%)** | ~50-200ms | Individual widgets, user interactions, state-driven UI, accessibility |
| **Integration (10%)** | ~seconds | Full user flows, deep links, navigation guards |

## Running Tests

```bash
# All tests
flutter test

# Specific file
flutter test test/core/services/station_service_chain_test.dart

# Specific test by name
flutter test --name "returns fresh cache"

# With coverage
flutter test --coverage

# Verbose output
flutter test --reporter expanded
```

### Coverage Report

```bash
flutter test --coverage
# Install lcov if needed, then:
genhtml coverage/lcov.info -o coverage/html
# Open coverage/html/index.html in a browser
```

Coverage is measured on app code only (excludes `l10n/`, `.g.dart`, `.freezed.dart`). The CI threshold is 45%.

## Test Directory Structure

Tests mirror the `lib/` directory structure:

```
test/
  core/
    cache/          -- CacheManager, TTL, eviction
    country/        -- Country registry, defaults
    error/          -- Exception formatting
    error_tracing/  -- Breadcrumbs, error classification
    services/       -- Service chain, API parsing, result types
    storage/        -- Persistence layer
    utils/          -- Price formatting, geo utils

  features/
    map/            -- Map marker rendering
    profile/        -- Profile card UI, storage bar
    search/         -- Search params, station entity, station card
    setup/          -- API key validation

  fixtures/         -- Sample Station factories
  helpers/          -- pumpApp, mock providers, test utilities
  mocks/            -- Mock class declarations
```

## Test Helpers

### pumpApp

The `pumpApp` function wraps a widget in the required `MaterialApp` + `ProviderScope` scaffolding:

```dart
import '../helpers/pump_app.dart';

testWidgets('renders station name', (tester) async {
  await tester.pumpApp(
    StationCard(station: testStation),
    overrides: [
      favoritesProvider.overrideWith(() => TestFavorites()),
    ],
  );

  expect(find.text('Shell'), findsOneWidget);
});
```

### mock_providers.dart

Pre-configured mock providers via `standardTestOverrides` for common dependencies (storage, cache, location).

### Fixtures

All fixtures live in `test/fixtures/`. Use factory functions instead of constructing objects inline:

```dart
import '../fixtures/stations.dart';

final station = makeStation(id: '123', brand: 'Shell', e5: 1.899);
```

Fixtures use realistic data (real brand names, plausible coordinates, typical prices).

## Mock Patterns

The project uses [mocktail](https://pub.dev/packages/mocktail) for type-safe mocking. **Prefer fakes over mocks** for service layer tests.

### Declaring Mocks

All mock classes are in `test/mocks/mocks.dart`:

```dart
class MockStationService extends Mock implements StationService {}
class MockCacheManager extends Mock implements CacheManager {}
```

### Stubbing

```dart
when(() => mock.searchStations(any())).thenAnswer(
  (_) async => ServiceResult(
    data: [makeStation()],
    source: ServiceSource.tankerkoenigApi,
    fetchedAt: DateTime.now(),
  ),
);
```

### Registering Fallback Values

For classes used as `any()` matchers:

```dart
setUpAll(() {
  registerFallbackValue(SearchParams(
    lat: 0, lng: 0, radiusKm: 10,
    fuelType: FuelType.all,
  ));
});
```

## Provider Test Patterns

Test provider logic without UI using `ProviderContainer`:

```dart
test('search returns stations', () async {
  final container = ProviderContainer(overrides: [
    stationServiceProvider.overrideWithValue(mockService),
  ]);
  addTearDown(container.dispose);

  final notifier = container.read(searchStateProvider.notifier);
  await notifier.searchByGps();

  final state = container.read(searchStateProvider);
  expect(state.value?.data, hasLength(3));
});
```

## Widget Test Patterns

```dart
testWidgets('StationCard shows brand and price', (tester) async {
  final station = makeStation(brand: 'Aral', e5: 1.879);

  await tester.pumpApp(
    StationCard(station: station),
  );

  expect(find.text('Aral'), findsOneWidget);
  expect(find.text('1.879'), findsOneWidget);
});
```

## What to Test

### Service Layer
- Service chain fallback: API success, API fail + stale cache, all fail
- Request coalescing: concurrent calls for same key share one Future
- API response parsing into Station objects
- Empty responses and error responses (429, 500, timeout)

### Cache
- Cache TTL behavior: fresh hit, stale hit, miss
- Eviction of expired entries
- Cache key generation

### Error Handling
- Error classification exhaustively (8+ error categories)
- Exception formatting and message generation
- TraceRecorder breadcrumb capture

### Providers
- AsyncNotifier state transitions: loading -> data, loading -> error
- Derived providers react to upstream changes
- Provider invalidation and refresh cycles

### Widgets
- Correct rendering of station data
- User interactions (tap, swipe, scroll)
- Loading, empty, and error states
- Accessibility: `meetsGuideline(androidTapTargetGuideline)`

## Coverage Targets by Module

| Module | Target |
|--------|--------|
| `lib/core/cache/` | 80%+ |
| `lib/core/services/` | 70%+ |
| `lib/core/services/impl/` | 80%+ |
| `lib/core/error/` | 90%+ |
| `lib/core/error_tracing/` | 70%+ |
| `lib/core/storage/` | 70%+ |
| `lib/core/utils/` | 80%+ |
| `lib/features/search/` | 50%+ |
| `lib/features/favorites/` | 50%+ |
| `lib/features/map/` | 40%+ |

## Common Pitfalls

- Don't construct test data inline -- use shared fixtures
- Don't use mocks when a fake would be clearer
- Don't forget `addTearDown(container.dispose)` for ProviderContainer tests
- Don't skip the `registerFallbackValue` step when using `any()` matchers
- Don't hardcode strings in expectations -- they may be localized

## Related Pages

- [[Contributing]] -- Git workflow and code style
- [[CI-CD]] -- How tests run in CI
- [[Architecture]] -- Code organization
