# CI / CD Pipeline

GitHub Actions. Definitions live in `.github/workflows/`.

## Triggers

| Event | Workflow | Action |
|---|---|---|
| PR opened / updated | `ci.yml` | `flutter analyze` + `flutter test` in parallel |
| Push to `master` | `ci.yml` + `build.yml` | Above + build Android APKs (per-ABI) and AAB |
| Tag `v*` pushed | `release.yml` | Create GitHub Release with artefacts + auto-notes |
| Weekly | Dependabot | Dependency bump PRs |

## `ci.yml` — every PR

```yaml
jobs:
  analyze:
    steps:
      - checkout
      - setup-flutter (pinned 3.41.5)
      - flutter pub get
      - dart run build_runner build --delete-conflicting-outputs
      - flutter analyze  # must be zero warnings
  test:
    runs-in-parallel-with: analyze
    steps:
      - checkout
      - setup-flutter
      - flutter pub get
      - dart run build_runner build ...
      - flutter test --coverage --reporter=expanded
      - upload lcov.info as artefact
```

`analyze` and `test` run in parallel to keep the PR cycle under 5 min.

Pub and pub-cache are cached across runs keyed on `pubspec.lock`.

## Coverage threshold

`ci.yml` post-processes `lcov.info`:

- Excludes `lib/l10n/`, `**.g.dart`, `**.freezed.dart`, `**.config.dart`, `test/**`.
- Fails the job if line coverage on the remaining files drops below **45 %**.

Historical rationale: UI is tested via widget tests which aren't cleanly attributed by lcov; counting them toward a higher number would give a false sense of safety.

## `build.yml` — master push

Produces three artefacts:

- `app-armeabi-v7a-release.apk` — ~20 MB
- `app-arm64-v8a-release.apk` — ~22 MB
- `app-release.aab` — fat bundle for Play Store

Build parameters:

- Build number auto-incremented from GitHub run number
- Signing: upload keystore from GitHub Secrets (`KEYSTORE_BASE64`, `KEYSTORE_PASSWORD`, `KEY_ALIAS`, `KEY_PASSWORD`)
- `--obfuscate --split-debug-info=build/symbols` — stack traces stay readable locally but binary is harder to analyse
- ABI split via `flutter build apk --split-per-abi`

Artefacts are uploaded to the workflow run; the release workflow fetches them on tag.

## `release.yml` — on tag

Triggered by `git push origin v5.0.0`:

1. Download the artefacts from the last `master` build
2. `gh release create v5.0.0 --generate-notes` — GitHub composes notes from PR titles since the previous tag
3. Upload all three APKs + the AAB

The `CHANGELOG.md` is NOT auto-updated — update it on the release PR, not after the tag.

## iOS

Disabled. `iOS.yml` exists but is commented out. Enabling it requires:

- Apple Developer account ($99/year)
- Certificate + provisioning profile in GitHub Secrets
- An iOS runner (macOS)
- iOS privacy disclosures + App Store review passes

## Dependabot

`.github/dependabot.yml` enables weekly PRs for:

- pub (Dart/Flutter packages)
- github-actions (workflow versions)

Review policy:

- Minor / patch → merge if CI passes
- Major → dedicated `chore/bump-<package>` branch, tested thoroughly, check the changelog for breaking changes
- License check: all deps must be MIT / BSD / Apache-compatible. No GPL.

## Running CI locally

The same checks run with:

```bash
flutter analyze          # zero warnings
flutter test --coverage  # must pass, coverage ≥ 45 %
```

Pre-push hook (optional, `.git/hooks/pre-push`):

```bash
#!/usr/bin/env bash
set -e
flutter analyze
flutter test
```

## Secrets

| Secret | Used by | Purpose |
|---|---|---|
| `KEYSTORE_BASE64` | `build.yml` | Release signing |
| `KEYSTORE_PASSWORD` | `build.yml` | Keystore pwd |
| `KEY_ALIAS` | `build.yml` | Key alias in keystore |
| `KEY_PASSWORD` | `build.yml` | Key pwd |

Only the repo owner can touch these. Dependabot PRs don't receive secrets, so they can analyze + test but can't build.

## Troubleshooting

**"gradle cache" errors** — full Gradle wipe fixes them after dep updates. Locally: `cd android && ./gradlew clean` + `rm -rf ~/.gradle/caches`. CI handles this automatically.

**Coverage flakes** — one flaky integration test on slow runners. Mark with `@Tags(['flaky'])` and exclude in CI only while investigating. Never silently add `skip: true`.

**"Signing config failed"** — `KEYSTORE_BASE64` didn't expand. Re-check `docs/CONTRIBUTING.md` for the env var layout.

## Related

- [GitHub Workflow](Dev-GitHub-Workflow) — how PRs flow through the pipeline
- [Testing & TDD](Dev-Testing-TDD-Pyramid) — what the `test` job checks
