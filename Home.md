# Tankstellen

**Free, open-source fuel price comparison app for Europe and beyond** -- 11 countries, 23 languages, privacy-first.

Tankstellen helps drivers find the cheapest fuel nearby, along a route, or in a specific city. It aggregates real-time prices from official government APIs -- no scraping, no tracking, no ads.

## Key Features

- **Real-time prices** from official government data sources
- **11 countries** -- Germany, France, Austria, Spain, Italy, Denmark, Portugal, UK, Argentina, Australia, Mexico
- **23 languages** -- from Bulgarian to Swedish
- **Route search** -- find the cheapest station along your planned route
- **EV charging** -- OpenChargeMap integration for electric vehicle stations
- **Price alerts** -- get notified when prices drop below your threshold
- **Price history & predictions** -- 30-day charts and "best time to fill" analysis
- **Favorites** -- quick access to your regular stations with swipe actions
- **Home screen widget** -- see prices without opening the app
- **Offline-capable** -- local-first architecture with smart caching
- **Cross-device sync** -- optional TankSync cloud backend (self-hostable via Supabase)
- **Privacy-first** -- no Firebase, no Google Play Services, no tracking, GDPR-compliant

See [[Features]] for a detailed breakdown of every feature.

## Quick Start

```bash
git clone https://github.com/fdittgen-png/tankstellen.git
cd tankstellen
flutter pub get
dart run build_runner build --delete-conflicting-outputs
flutter run
```

See [[Getting-Started]] for full environment setup instructions.

## Tech Stack

| Layer | Technology |
|-------|-----------|
| Framework | Flutter 3.41 / Dart 3.11 |
| State | Riverpod 3.0 with code generation |
| Storage | Hive (local-first) + optional Supabase |
| Networking | Dio 5.x with interceptors |
| Maps | flutter_map + OpenStreetMap (no Google dependency) |
| Data Classes | Freezed + json_serializable |
| Background | WorkManager for periodic alert checks |
| CI/CD | GitHub Actions -- analyze, test, build, release |

## API Keys

Some country APIs require a free API key:

| Country | API | Key Required |
|---------|-----|:------------:|
| Germany | [Tankerkoenig](https://creativecommons.tankerkoenig.de/) | Yes (free) |
| France | [Prix Carburants](https://www.prix-carburants.gouv.fr/) | No |
| Austria | [E-Control](https://www.e-control.at/) | No |
| Spain | [MiTECO](https://sedeaplicaciones.mineco.gob.es/) | No |
| Italy | [MISE](https://dgsaie.mise.gov.it/) | No |
| Denmark | OK/Shell DK | No |
| Portugal | DGEG | No |
| UK | Government open data | No |
| Argentina | Energia Argentina | No |
| Australia | Government open data | No |
| Mexico | CRE | No |

Keys are stored securely on-device (Android Keystore) -- never embedded in source code. See [[Security]] for details.

## Wiki Pages

| Page | Description |
|------|-------------|
| [[Architecture]] | Feature-first clean architecture, service layer, providers |
| [[Getting-Started]] | Environment setup, running the app, building |
| [[Features]] | All features: search, map, favorites, alerts, driving mode, sync |
| [[Contributing]] | Git workflow, PR process, conventions |
| [[Adding-a-Country]] | Step-by-step guide for new country APIs |
| [[Testing]] | Test pyramid, conventions, running tests |
| [[CI-CD]] | GitHub Actions workflows, deployment pipeline |
| [[Security]] | API key storage, encryption, GDPR |
| [[Localization]] | ARB files, adding languages, conflict resolution |
| [[FAQ]] | Common questions: privacy, API keys, build issues, contributing |

## License

MIT License -- see [LICENSE](https://github.com/fdittgen-png/tankstellen/blob/master/LICENSE).

## Acknowledgments

- Fuel price data provided by official government APIs of each supported country
- Maps powered by [OpenStreetMap](https://www.openstreetmap.org/) contributors
- Built with [Flutter](https://flutter.dev) and the Dart ecosystem
