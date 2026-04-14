# Security

Tankstellen is designed with privacy and security as core principles. No Firebase, no Google Play Services, no tracking, no ads.

## Security Design Principles

- **No API keys in source code** -- users provide their own keys, stored in platform-specific secure storage
- **No tracking or analytics** -- no Firebase, no Google Play Services, no ad SDKs
- **Minimal permissions** -- only location (for nearby search) and internet (for API calls)
- **No PII collection** -- anonymous auth only, no email required (email is optional for TankSync)
- **Input validation** -- all user input sanitized (URLs, postal codes, search queries)
- **Dependency auditing** -- all dependencies must be MIT/BSD/Apache licensed, scanned weekly
- **HTTPS only** -- all API communication over TLS

## API Key Storage

API keys (e.g., Tankerkoenig) are stored using `FlutterSecureStorage`:

| Platform | Backend |
|----------|---------|
| Android | Android Keystore |
| iOS | iOS Keychain |
| Windows | Windows DPAPI |

Keys are:

- **Never embedded** in source code, URLs, or log output
- **Cached in memory** (`_apiKeyCache`) to avoid async reads on every API call
- **Injected at request time** via Dio interceptors -- never visible in request URLs
- **Entered by the user** in the Settings screen

## Input Validation

| Input | Validation |
|-------|-----------|
| URLs | Strip whitespace/newlines, validate format |
| Postal codes | Country-specific regex (e.g., `^\d{5}$` for Germany) |
| Station IDs | Prefix validation per country |
| Search queries | Length limits, sanitization |

## Error Tracing

The `TraceRecorder` captures structured error context for diagnosis:

- **No PII** in error traces
- **No API keys** in log output
- Error traces contain: device type, app version, error details, breadcrumbs (recent actions)
- Error trace upload is **disabled by default** and entirely optional
- If enabled, traces are sent to a user-configured URL only

## GDPR Compliance

### Data Collection

| Data | Sent To | When | Purpose |
|------|---------|------|---------|
| GPS coordinates | Fuel price API | When searching by GPS | Find nearby stations |
| Postal code | Nominatim (OpenStreetMap) | When searching by postal code | Convert to coordinates |
| Map viewport | OpenStreetMap tile servers | When viewing the map | Load map tiles |
| API key (if configured) | Tankerkoenig API | With every API request | Authentication |

### Data Stored On-Device Only

- Profile settings (name, preferred fuel, search radius)
- Favorite stations
- Search cache (automatically expires)
- Error traces (if enabled)
- Language and country preferences

### Data NOT Collected

- No search history stored permanently
- No user accounts required
- No personal information beyond what the user voluntarily enters
- No usage analytics or telemetry
- No advertising identifiers

### User Rights

| GDPR Right | How Exercised |
|------------|---------------|
| Right to access | View all stored data in Profile screen |
| Right to erasure | "Delete all data" in Profile > Storage & Cache |
| Right to data portability | Error traces exportable as JSON |
| Right to withdraw consent | Revoke location permission in system settings |

### TankSync Data Transparency

If TankSync cloud sync is enabled:

- All server data is viewable as raw JSON in the Data Transparency screen
- All data is exportable
- All server data can be deleted with one tap
- TankSync can be disconnected entirely (reverts to local-only)

## Reporting Vulnerabilities

**Do NOT open a public GitHub issue for security vulnerabilities.**

Report to: **florian@dittgen.dev** with subject `[SECURITY] Tankstellen -- <brief description>`

| Severity | Response Time | Fix Target |
|----------|---------------|------------|
| Critical (data leak, RCE) | 24 hours | 48 hours |
| High (auth bypass, injection) | 48 hours | 1 week |
| Medium (info disclosure) | 1 week | 2 weeks |
| Low (minor issue) | 2 weeks | Next release |

### Scope

**In scope:**
- The Tankstellen mobile app
- TankSync backend (Supabase Edge Functions, RLS policies)
- CI/CD pipeline security (GitHub Actions workflows)
- Dependencies with known CVEs

**Out of scope:**
- Third-party fuel price APIs (report to the respective government agency)
- OpenStreetMap tile servers
- Supabase platform infrastructure (report to Supabase)

## CI Security Checks

The CI pipeline includes automated security measures:

- **OSV vulnerability scan** on every PR (checks `pubspec.lock` against known CVEs)
- **License audit** verifying all dependencies are MIT/BSD/Apache (no GPL)
- **Dependency check** flagging outdated packages with security advisories
- **No secrets in code** -- API keys and keystores stored in GitHub Secrets only

## Android Release Signing

The release keystore was rotated in April 2026 (tracking issue #48) after an
audit flagged plaintext passwords sitting in the working directory. Signing
now follows a fail-fast, secrets-first model:

### Resolution order (gradle)

`android/app/build.gradle.kts` resolves the release signing config in this
priority order on every build:

1. **Environment variables** -- `ANDROID_KEYSTORE_PATH`,
   `ANDROID_KEYSTORE_PASSWORD`, `ANDROID_KEY_ALIAS` (plus optional
   `ANDROID_KEY_PASSWORD`, falling back to the store password). This is the CI
   path and also the recommended local-dev path via `direnv` or a shell rc
   file.
2. **Legacy `key.properties`** at the project root -- still supported for
   developer convenience but slated for removal once every contributor
   switches to env vars.
3. **Neither available** -- `GradleException` with an error message naming
   every env var the user must set. No silent fallback to the debug signing
   key. Prior to #48 the release build silently dropped to debug signing when
   `key.properties` was missing, which meant every CI master-push artefact
   was debug-signed without anyone noticing.

### CI pipeline

The `build-android` job in `.github/workflows/ci.yml` decodes a base64
keystore from a GitHub Secret into `$RUNNER_TEMP` (outside the checkout, so
it cannot end up in any artefact), exports the three env vars gradle reads,
runs the APK + AAB build, then unconditionally removes the decoded keystore
in an `if: always()` cleanup step.

### Required repository secrets

Release CI cannot run without these three secrets:

- `ANDROID_KEYSTORE_BASE64` -- `base64` of `fuel-prices-release.jks`
- `ANDROID_KEYSTORE_PASSWORD` -- the store/key password (same value)
- `ANDROID_KEY_ALIAS` -- `fuel-prices`

If any of the three is missing the CI step fails fast with a descriptive
`::error::` message referencing #48. Never paste secret values into
conversations, chat, or PR bodies -- use `gh secret set --body-file -` to
pipe from a local file (which should live inside OneDrive Personal Vault or
a password manager, never inside the repo).

## Error Reporting & Observability

See [[Features]] "Error Reporting & Observability" for the user-facing
behaviour. Security-relevant notes:

- **No data leaves the device unless** (a) the user has explicitly consented
  via the GDPR screen's "Error Reporting" toggle AND (b) a Sentry DSN is
  either baked in at build time (`--dart-define=SENTRY_DSN=...`) or entered
  manually in Settings.
- Local error traces are persisted to a Hive box (`error_traces`) with a
  7-day / 50-entry cap enforced by `TraceStorage._prune`. They stay on
  device until the user exports or clears them via the Privacy dashboard.
- The export serialises every trace into a pretty-printed JSON document
  via `Clipboard.setData` -- no `share_plus` dependency, no file written
  to external storage, no network roundtrip. The user decides where to
  paste the log.

## Privacy Policy

The full privacy policy is available at [privacy-policy/index.html](https://github.com/fdittgen-png/tankstellen/blob/master/docs/privacy-policy/index.html) and within the app under Settings.

## Related Pages

- [[Architecture]] -- Service layer and error handling
- [[CI-CD]] -- Security scans in the pipeline
- [[Contributing]] -- Dependency policy
