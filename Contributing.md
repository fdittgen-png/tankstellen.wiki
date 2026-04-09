# Contributing

Thank you for your interest in contributing to Tankstellen. This page covers the Git workflow, code style, and PR process.

## Development Setup

See [[Getting-Started]] for full environment setup. Quick version:

```bash
flutter doctor          # verify setup
flutter pub get         # install dependencies
flutter run -d emulator-5554
```

## Git Workflow (GitHub Flow)

Never commit directly to `master`. The `master` branch is always deployable.

### Branching

- Branch off `master` for every change
- Keep branches short-lived (1-3 days max)
- One concern per branch -- don't mix a bug fix with a refactor
- Rebase onto latest master before pushing

**Branch naming prefixes:**

| Prefix | Purpose |
|--------|---------|
| `feat/` | New feature |
| `fix/` | Bug fix |
| `refactor/` | Code refactoring |
| `test/` | Adding or improving tests |
| `docs/` | Documentation changes |
| `chore/` | Maintenance tasks |

### Commits

Use [conventional commit](https://www.conventionalcommits.org/) messages:

```
feat: add price alerts for Portugal stations
fix: prevent duplicate API calls during rapid scroll
refactor: extract cache TTL constants to config
docs: add testing guide to wiki
test: add widget tests for station card
chore: bump riverpod to 3.0.3
```

Focus on **why**, not **what** -- the diff shows what changed.

### Pull Requests

1. Always create a PR, even for small changes
2. PR title follows conventional commit format (becomes the squash-merge message)
3. PR description uses: **What / Why / Testing / Screenshots**
4. Link issues: `Closes #N` or `Fixes #N` in the PR body
5. Keep PRs under 400 lines changed (excluding generated files)
6. For large features: split into stacked PRs (data layer -> presentation -> integration)

### Merging

- **Squash and merge** only (enforced in repo settings)
- Auto-delete head branches is enabled
- After merge: `git checkout master && git pull`

### Step-by-step

```bash
# 1. Create a feature branch
git checkout master && git pull
git checkout -b feat/my-feature

# 2. Make changes, commit
git add <files>
git commit -m "feat: describe the change"

# 3. Rebase onto latest master
git fetch origin master && git rebase origin/master

# 4. Push and create PR
git push -u origin feat/my-feature
gh pr create --title "feat: describe the change" --body "Closes #123"
```

## Code Style

- Run `flutter analyze` before every commit -- **zero warnings required**
- All user-facing strings go through ARB localization (`lib/l10n/`). See [[Localization]].
- All external services are behind abstract interfaces (`StationService`, etc.)
- All API responses are wrapped in `ServiceResult<T>` with source/freshness metadata
- All caching goes through `CacheManager` -- never call `HiveStorage.cacheData()` directly
- Generated files (`.g.dart`, `.freezed.dart`) are committed to git
- Prefer `const` constructors everywhere possible

### After Changing Models

If you modify any `@freezed`, `@riverpod`, or `@JsonSerializable` class:

```bash
dart run build_runner build --delete-conflicting-outputs
```

## Testing Requirements

**Every change must include tests -- no exceptions.**

- Target the testing pyramid: 70% unit, 20% widget, 10% integration
- Prefer fakes over mocks for service layer tests
- Use `pumpApp` from `test/helpers/pump_app.dart` for widget tests

```bash
flutter test                # all tests
flutter test --coverage     # with coverage report
```

See [[Testing]] for detailed testing conventions and patterns.

## Dependency Policy

- All dependencies must be **MIT/BSD/Apache compatible** -- no GPL
- **No Google Play Services or Firebase** (privacy constraint)
- Run `dart pub outdated` before adding new packages
- Major version bumps get their own `chore/bump-<package>` branch
- Always check changelogs for breaking changes before major bumps

## Issue Workflow

- Every feature, bug, and task should be a GitHub issue before work starts
- Use the YAML issue templates: Bug Report, Feature Request, New Country API
- Label issues with: `type/*`, `priority/*`, `area/*`, `effort/*`, `country/*` (if applicable)

### Labels

| Category | Labels |
|----------|--------|
| Type | `type/bug`, `type/feature`, `type/enhancement`, `type/refactor`, `type/test`, `type/docs`, `type/chore` |
| Priority | `P0-critical`, `P1-high`, `P2-medium`, `P3-low` |
| Area | `area/core`, `area/ui`, `area/api`, `area/sync`, `area/ci`, `area/maps`, `area/alerts`, `area/route` |
| Country | `country/de`, `country/fr`, `country/it`, `country/es`, `country/at`, `country/be`, `country/lu` |
| Effort | `effort/small` (< 2h), `effort/medium` (2-8h), `effort/large` (1+ days) |

## Releasing

- Tag on master: `git tag -a v4.2.0 -m "Release 4.2.0"` then `git push origin v4.2.0`
- Tags trigger the CI release job (builds artifacts + creates GitHub Release)
- Update `CHANGELOG.md` as part of the release PR, not after
- Build number (`+N` in pubspec) is auto-incremented via CI run number

## Related Pages

- [[Getting-Started]] -- Environment setup
- [[Testing]] -- Test pyramid and conventions
- [[CI-CD]] -- GitHub Actions pipeline
- [[Adding-a-Country]] -- Most common contribution type
