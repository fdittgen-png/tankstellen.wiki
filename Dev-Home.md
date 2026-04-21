# Developer Guide

Technical documentation for contributing to or customising Tankstellen. All developer docs are in English — the user-facing wiki is translated per country.

## Start here

- **New to the codebase?** → [Architecture Overview](Dev-Architecture-Overview) → [Project Structure](Dev-Project-Structure)
- **Want to add a feature?** → [Contributing](Dev-Contributing) → [GitHub Workflow](Dev-GitHub-Workflow)
- **Want to add a country?** → [Adding a Country](Dev-Adding-A-Country)
- **Want to understand the prediction math?** → [Fuzzy Logic Price Predictions](Dev-Fuzzy-Logic-Price-Predictions)
- **Want to wire an OBD2 adapter?** → [OBD2 Implementation](Dev-OBD2-Implementation)

## Index

### Architecture
- [Architecture Overview](Dev-Architecture-Overview) — App shell, feature-first layout, layered core
- [Project Structure](Dev-Project-Structure) — Folder-by-folder walkthrough
- [Flutter & Platform Independence](Dev-Flutter-Platform-Independence) — What Flutter buys us and the platform-specific bits

### Code patterns
- [Dart Best Practices](Dev-Dart-Best-Practices) — Freezed, null safety, async, extensions
- [State Management (Riverpod)](Dev-State-Management-Riverpod) — `@riverpod`, `keepAlive`, AsyncNotifier, watch vs read
- [Service Layer & Fallback](Dev-Service-Layer-Fallback) — `StationServiceChain`, `ServiceResult<T>`, request coalescing, rate limiting
- [Caching Strategy](Dev-Caching-Strategy) — `CacheManager`, TTLs, key design, eviction
- [Storage & Sync](Dev-Storage-Hive-Sync) — Hive boxes, profiles, TankSync over Supabase, background tasks

### Quality
- [Testing & TDD](Dev-Testing-TDD-Pyramid) — 70/20/10 pyramid, fakes over mocks, mandatory pre-fix test protocol
- [Error Reporting & Tracing](Dev-Error-Reporting-Tracing) — `TraceRecorder`, error classification, global handlers, consent-gated reports

### Deep dives
- [OBD2 Implementation](Dev-OBD2-Implementation) — transport abstraction, adapter registry, PID parsing, permissions
- [Fuzzy Logic Price Predictions](Dev-Fuzzy-Logic-Price-Predictions) — the "best time to fill" recommendation engine, learning phase, limitations
- [Localization (ARB)](Dev-Localization-ARB) — 23 locales, key-parity test, gen-l10n

### Workflow
- [CI/CD Pipeline](Dev-CI-CD-Pipeline) — GitHub Actions, artefacts, release tagging
- [GitHub Workflow](Dev-GitHub-Workflow) — Git flow, conventional commits, squash-merge, PR rules
- [Creating Issues](Dev-Creating-Issues) — Templates, labels, milestones, triage
- [Contributing](Dev-Contributing) — Fork, branch, submit, customise for personal use
- [Adding a Country](Dev-Adding-A-Country) — Step-by-step playbook for a new country API

### Reference
- [Official Docs & SDKs](Dev-Official-Docs-SDKs) — every external API, package, and country data source with links

---

## Core facts for contributors

| | |
|---|---|
| **Language** | Dart 3.11 |
| **Framework** | Flutter 3.41 (stable channel) |
| **Lint** | `flutter_lints` + custom rules (see `analysis_options.yaml`) |
| **State** | Riverpod 3 with `@riverpod` / `@Riverpod(keepAlive: true)` code-gen |
| **Models** | Freezed + json_serializable |
| **Storage** | Hive (encrypted boxes, AES from FlutterSecureStorage) |
| **HTTP** | Dio with `RateLimitInterceptor` |
| **Background** | WorkManager |
| **Testing** | `flutter_test`, `mocktail`, coverage via `flutter test --coverage` |
| **Policy** | Zero `flutter analyze` warnings before commit; tests required for every change |
