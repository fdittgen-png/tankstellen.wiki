# Tankstellen Wiki

**Free, open-source fuel price comparison app for Europe and beyond** — 11 countries, 23 languages, privacy-first.

> *Smarter pump. Smarter drive. Save twice.*

Tankstellen helps drivers find the cheapest fuel nearby, along a route, or in a specific city — and helps them burn less of it by tracking consumption and driving behaviour. Both lenses reduce CO₂ — that is the point.

---

## 📘 User Guide

Pick your language:

| Language | Covers countries |
|---|---|
| 🇬🇧 [English](User-en-Home) | UK, Australia (default) |
| 🇩🇪 [Deutsch](User-de-Home) | Germany, Austria |
| 🇫🇷 [Français](User-fr-Home) | France |
| 🇮🇹 [Italiano](User-it-Home) | Italy |
| 🇪🇸 [Español](User-es-Home) | Spain, Argentina, Mexico |
| 🇵🇹 [Português](User-pt-Home) | Portugal |
| 🇩🇰 [Dansk](User-da-Home) | Denmark |

Every language version includes the same 10 pages:

1. **Home** — what the app does
2. **Getting Started** — install, country setup, first search
3. **Finding Stations** — search by city, GPS, or radius; the map view
4. **Favorites & Alerts** — save stations, swipe actions, price thresholds, notifications
5. **Route Planning** — cheapest, balanced, uniform strategies, best stops
6. **EV Charging** — connectors, power levels, OpenChargeMap
7. **Consumption & OBD2** — fill-up log, eco-score, OBD2 adapter pairing, learning phase
8. **Price History & Predictions** — 30-day charts, "best time to fill"
9. **Privacy, Profiles & Sync** — local-first data, optional TankSync, GDPR
10. **Troubleshooting & FAQ** — common issues, no prices, API key errors

---

## 🛠️ Developer Guide *(English only)*

- **Architecture** — [Overview](Dev-Architecture-Overview) · [Project Structure](Dev-Project-Structure) · [Flutter & Platform Independence](Dev-Flutter-Platform-Independence)
- **Code patterns** — [Dart Best Practices](Dev-Dart-Best-Practices) · [State Management (Riverpod)](Dev-State-Management-Riverpod) · [Service Layer & Fallback](Dev-Service-Layer-Fallback) · [Caching Strategy](Dev-Caching-Strategy) · [Storage & Sync](Dev-Storage-Hive-Sync)
- **Quality** — [Testing & TDD](Dev-Testing-TDD-Pyramid) · [Error Reporting & Tracing](Dev-Error-Reporting-Tracing)
- **Deep dives** — [OBD2 Implementation](Dev-OBD2-Implementation) · [Fuzzy Logic Price Predictions](Dev-Fuzzy-Logic-Price-Predictions) · [Localization (ARB)](Dev-Localization-ARB)
- **Workflow** — [CI/CD Pipeline](Dev-CI-CD-Pipeline) · [GitHub Workflow](Dev-GitHub-Workflow) · [Creating Issues](Dev-Creating-Issues) · [Contributing](Dev-Contributing) · [Adding a Country](Dev-Adding-A-Country)
- **Reference** — [Official Docs & SDKs](Dev-Official-Docs-SDKs) — every external API, SDK, and country data source we use

---

## Quick facts

- **Framework:** Flutter 3.41 / Dart 3.11
- **State:** Riverpod 3 (code-gen)
- **Storage:** Hive (local-first) + optional Supabase (TankSync cloud)
- **Maps:** flutter_map + OpenStreetMap
- **Countries:** DE, FR, AT, ES, IT, DK, PT, UK, AR, AU, MX
- **Languages:** 23 (BG, CS, DA, DE, EL, EN, ES, ET, FI, FR, HR, HU, IT, LT, LV, NB, NL, PL, PT, RO, SK, SL, SV)
- **Privacy:** No Firebase, no Google Play Services, no tracking, no ads
- **License:** MIT

## Links

- **Source:** [github.com/fdittgen-png/tankstellen](https://github.com/fdittgen-png/tankstellen)
- **Issues:** [GitHub Issues](https://github.com/fdittgen-png/tankstellen/issues)
- **Releases:** [GitHub Releases](https://github.com/fdittgen-png/tankstellen/releases)
