# Localization

Tankstellen supports **23 languages** using Flutter's built-in ARB-based localization system. German is the primary development language; English is the secondary fallback.

## Supported Languages

| Code | Language | Code | Language |
|------|----------|------|----------|
| `bg` | Bulgarian | `lt` | Lithuanian |
| `cs` | Czech | `lv` | Latvian |
| `da` | Danish | `nb` | Norwegian Bokmal |
| `de` | **German** (primary) | `nl` | Dutch |
| `el` | Greek | `pl` | Polish |
| `en` | **English** (fallback) | `pt` | Portuguese |
| `es` | Spanish | `ro` | Romanian |
| `et` | Estonian | `sk` | Slovak |
| `fi` | Finnish | `sl` | Slovenian |
| `fr` | French | `sv` | Swedish |
| `hr` | Croatian | | |
| `hu` | Hungarian | | |
| `it` | Italian | | |

## ARB Files

All localization files are in `lib/l10n/`:

```
lib/l10n/
  app_de.arb    # German (primary, most complete)
  app_en.arb    # English (fallback)
  app_fr.arb    # French
  app_es.arb    # Spanish
  ... (23 files total)
```

### ARB File Format

ARB (Application Resource Bundle) files are JSON with metadata:

```json
{
  "searchTitle": "Suche",
  "@searchTitle": {
    "description": "Title of the search screen"
  },
  "stationsFound": "{count} Tankstellen gefunden",
  "@stationsFound": {
    "description": "Number of stations found",
    "placeholders": {
      "count": {
        "type": "int"
      }
    }
  }
}
```

## Accessing Strings in Code

Always use `AppLocalizations` -- never hardcode strings:

```dart
// Correct
final title = AppLocalizations.of(context)?.searchTitle ?? 'Search';

// Wrong -- never do this
const title = 'Suche';
const title = 'Search';
```

The `?? 'English fallback'` pattern ensures the app works even if a translation is missing.

## Adding a New String

1. **Add to all 23 ARB files.** At minimum, add to `app_de.arb` (primary) and `app_en.arb` (fallback). Other languages can follow later.

2. **Include metadata.** Every key should have a `@key` entry with a description:

```json
{
  "newFeatureTitle": "New Feature",
  "@newFeatureTitle": {
    "description": "Title shown on the new feature screen"
  }
}
```

3. **Run code generation:**

```bash
dart run build_runner build --delete-conflicting-outputs
```

This regenerates `app_localizations.dart` and all language-specific files.

4. **Use in widgets:**

```dart
AppLocalizations.of(context)?.newFeatureTitle ?? 'New Feature'
```

## Adding a New Language

1. Create a new ARB file: `lib/l10n/app_xx.arb` (where `xx` is the ISO 639-1 code)
2. Copy all keys from `app_en.arb` as a starting point
3. Translate all values
4. Run code generation: `dart run build_runner build --delete-conflicting-outputs`
5. The new language is automatically available -- Flutter picks it up based on device locale

## Conventions

- **German is primary**: New features are often written with German strings first, then English
- **English is fallback**: The `?? 'English fallback'` pattern ensures English is always shown if a translation is missing
- **All user-facing strings must be localized** -- no hardcoded German or English in widget code
- **Error messages too**: Even error messages and button labels should go through l10n
- **Placeholders**: Use ICU message syntax for variables (`{count}`, `{name}`)
- **No HTML/markup in strings**: ARB values are plain text only

## Translation Quality

Translations may be generated via AI or contributed by the community. Quality varies:

- German and English are maintained by the core developer
- Other languages are best-effort translations
- Community corrections are welcome via PR

## Why ARB over Alternatives?

This was captured in [ADR 0006](https://github.com/fdittgen-png/tankstellen/blob/master/docs/decisions/0006-23-language-i18n-strategy.md):

- **ARB is Flutter's native format** -- integrates with `gen-l10n` tooling
- **No runtime dependency** -- translations compile to efficient Dart code
- **Tree-shaking** -- unused translations are removed from the bundle
- **Minimal bundle size impact** -- strings are lightweight

Alternatives considered and rejected:
- Server-side translations (Crowdin) -- adds runtime dependency
- gettext/.po files -- not the Flutter convention

## Related Pages

- [[Contributing]] -- Code style (all strings through l10n)
- [[Adding-a-Country]] -- Localized country names
- [[Features]] -- All user-facing feature descriptions
