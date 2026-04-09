# Getting Started

This guide walks you through setting up the development environment and running the Tankstellen app.

## Prerequisites

- **Flutter SDK** 3.41+ (stable channel)
- **Android SDK** with at least one emulator or connected device
- **JDK 17** (Eclipse Adoptium recommended)
- **Git**

## Environment Setup

### Windows

```bash
# Flutter SDK path
export PATH="/c/dev/flutter/bin:$PATH"

# Java (required for Android builds)
export JAVA_HOME="/c/Program Files/Eclipse Adoptium/jdk-17.0.18.8-hotspot"

# Android SDK
export ANDROID_HOME="$LOCALAPPDATA/Android/Sdk"
```

### Verify Setup

```bash
flutter doctor
```

All checks should be green. The app does not require Chrome/web or Visual Studio/desktop toolchains -- only the Flutter and Android SDK entries matter.

## Clone and Run

```bash
# Clone the repository
git clone https://github.com/fdittgen-png/tankstellen.git
cd tankstellen

# Install dependencies
flutter pub get

# Run code generation (freezed + riverpod)
dart run build_runner build --delete-conflicting-outputs

# Launch on a connected device or emulator
flutter run -d emulator-5554
```

## Key Commands

| Command | Purpose |
|---------|---------|
| `flutter run` | Run in debug mode |
| `flutter run -d emulator-5554` | Run on a specific emulator |
| `flutter test` | Run all tests |
| `flutter test --coverage` | Run tests with coverage report |
| `flutter analyze` | Static analysis (must be zero warnings) |
| `dart run build_runner build --delete-conflicting-outputs` | Regenerate code (after model/provider changes) |
| `flutter build apk --release` | Build release APK |
| `flutter build appbundle --release` | Build App Bundle for Play Store |

## Code Generation

The project uses `freezed` and `riverpod` code generation. After changing any file that uses `@freezed`, `@riverpod`, or `@JsonSerializable` annotations, regenerate:

```bash
dart run build_runner build --delete-conflicting-outputs
```

Generated files (`.g.dart`, `.freezed.dart`) are committed to git, so you only need to regenerate after making changes to annotated classes.

## API Keys

The app works without any API keys for most countries (France, Austria, Spain, Italy, etc.). For **Germany** (Tankerkoenig), a free API key is required:

1. Register at [creativecommons.tankerkoenig.de](https://creativecommons.tankerkoenig.de/)
2. Open the app and go to Settings
3. Enter the API key -- it is stored securely in Android Keystore

## TankSync (Optional)

TankSync is the optional Supabase backend for cross-device sync. It is not required for development.

If you want to work on TankSync features:

```bash
# Start local Supabase stack (Docker required)
supabase start

# Apply database migrations
supabase db push

# Deploy Edge Functions to hosted project
supabase functions deploy
```

## Project Structure

See [[Architecture]] for a full overview. The key directories are:

- `lib/core/` -- Shared infrastructure (services, cache, storage, error handling)
- `lib/features/` -- Feature modules (search, map, favorites, alerts, etc.)
- `lib/l10n/` -- Localization ARB files (23 languages)
- `test/` -- Tests (mirrors `lib/` structure)

## IDE Setup

**VS Code** with the Flutter and Dart extensions is recommended. The project includes `.vscode/` settings for consistent formatting and launch configurations.

## Related Pages

- [[Architecture]] -- How the codebase is organized
- [[Contributing]] -- Git workflow and PR process
- [[Testing]] -- Running and writing tests
