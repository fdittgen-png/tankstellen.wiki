# CI/CD

Tankstellen uses GitHub Actions for continuous integration and delivery. The pipeline runs on every PR, push to master, and version tag.

## Pipeline Overview

```
git push / PR
  |
  +-- analyze        (flutter analyze, module boundary check)
  +-- test           (flutter test --coverage, threshold check)
  +-- security-scan  (OSV vulnerability scan on pubspec.lock)
  +-- license-audit  (verify all deps are MIT/BSD/Apache)
  +-- dependency-check (dart pub outdated advisories)
  |
  +-- build-android  (needs: analyze + test pass)
  |     +-- APK (split per ABI: arm64-v8a, armeabi-v7a, x86_64)
  |     +-- App Bundle (.aab for Play Store)
  |
  +-- release        (only on version tag v*)
        +-- Create GitHub Release
        +-- Attach APK + AAB artifacts
        +-- Auto-generate release notes
```

## Workflow Triggers

| Trigger | Jobs Run |
|---------|----------|
| Push to `master` | analyze, test, security-scan, license-audit, dependency-check, build-android |
| Pull request to `master` | analyze, test, security-scan, license-audit, dependency-check, build-android |
| Version tag (`v*`) | All above + release |
| Weekly schedule (Sunday 06:00 UTC) | All jobs (catches dependency regressions) |

## Jobs

### analyze

Runs `flutter analyze --no-fatal-infos` and the module boundary checker script. Must pass with zero warnings.

### test

Runs `flutter test --coverage` and checks the coverage threshold (currently 45%). Also regenerates golden files for the CI platform and checks the startup time budget.

### security-scan

Uses Google's OSV scanner to check `pubspec.lock` for known vulnerabilities in dependencies.

### license-audit

Runs `scripts/license_audit.sh` to verify all dependencies use MIT/BSD/Apache-compatible licenses. No GPL allowed.

### dependency-check

Runs `scripts/pub_outdated_check.sh` to flag outdated dependencies and security advisories.

### build-android

Builds both APK (split per ABI for smaller downloads) and App Bundle (for Play Store). Artifacts are uploaded for download.

**Requires:** analyze and test jobs to pass first.

### release

Triggered only on version tags (`v*`). Creates a GitHub Release with:

- Split APK files (arm64, armv7, x86_64)
- App Bundle (.aab)
- Auto-generated release notes from commit history

## Concurrency

```yaml
concurrency:
  group: ${{ github.workflow }}-${{ github.ref }}
  cancel-in-progress: true
```

If a new push arrives while a workflow is running for the same branch, the old run is cancelled.

## Caching

The pipeline caches:

- Flutter SDK (via `subosito/flutter-action` cache)
- Pub cache (`~/.pub-cache`)
- Build tool state (`.dart_tool`)

Cache key is based on `pubspec.lock` hash, with fallback to any previous cache for the same OS.

## Releasing

### Process

1. Update `CHANGELOG.md` as part of the release PR
2. Merge the release PR to `master`
3. Tag on master: `git tag -a v4.2.0 -m "Release 4.2.0"`
4. Push the tag: `git push origin v4.2.0`
5. CI automatically builds and creates the GitHub Release with artifacts

### Build Number

The build number (`+N` in `pubspec.yaml`) is bumped before each release build. The Play Store rejects reused build codes.

## Dependabot

Dependabot is configured for weekly PRs covering:

- **Pub dependencies** (Dart/Flutter packages)
- **GitHub Actions** (workflow action versions)

For minor/patch updates: review and merge if CI passes. For major version bumps: create a dedicated `chore/bump-<package>` branch and test thoroughly.

## Distribution Channels

| Channel | Trigger | Output |
|---------|---------|--------|
| GitHub Releases | Version tag | APK + AAB |
| Google Play Store | Manual upload of AAB | Production release |
| F-Droid | Auto-detects new tags | Built from source |

See the [deployment guide](https://github.com/fdittgen-png/tankstellen/blob/master/docs/guides/DEPLOYMENT.md) for detailed per-platform instructions.

## iOS Build

Currently disabled -- iOS is not ready for distribution (no code signing, no Apple Developer enrollment). The job is commented out in `ci.yml` and will be re-enabled when iOS support is set up.

## Related Pages

- [[Contributing]] -- Git workflow and release process
- [[Testing]] -- Test pyramid and coverage targets
- [[Security]] -- Security scan details
