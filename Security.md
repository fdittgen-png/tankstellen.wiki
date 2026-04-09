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

## Privacy Policy

The full privacy policy is available at [privacy-policy/index.html](https://github.com/fdittgen-png/tankstellen/blob/master/docs/privacy-policy/index.html) and within the app under Settings.

## Related Pages

- [[Architecture]] -- Service layer and error handling
- [[CI-CD]] -- Security scans in the pipeline
- [[Contributing]] -- Dependency policy
