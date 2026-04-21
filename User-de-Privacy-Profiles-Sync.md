# Datenschutz, Profile & Sync

## Datenschutz als Voreinstellung

Tankstellen ist Privacy-first. Konkrete Bedeutung:

- **Keine Google Play Services.** Kein Firebase. Kein Google Analytics.
- **Keine Drittanbieter-Tracking-SDKs.** Schau in `pubspec.yaml` im Quellcode — null Analyse-Abhängigkeiten.
- **Kein Konto erforderlich.** Die App funktioniert vollständig ohne Anmeldung.
- **Keine Datenerhebung.** Nichts verlässt dein Handy, es sei denn, du aktivierst ausdrücklich die Synchronisation oder tippst auf „Problem melden".
- **Open Source.** MIT-Lizenz. Überprüfe die Datenschutz-Zusage selbst.

## Welche Daten auf deinem Handy liegen

Alles, was die App nutzt, wird lokal in verschlüsselten Hive-Datenbanken gespeichert:

| Box | Inhalte | Verschlüsselt? |
|---|---|---|
| `settings` | App-Konfiguration, Land, Sprache, Einheiten | Ja (AES) |
| `profiles` | Deine Such-Profile | Ja |
| `favorites` | Gespeicherte Tankstellen + deren Daten | Ja |
| `cache` | Zwischengespeicherte API-Antworten, Routen | Ja |
| `priceHistory` | 30-Tage lokale Preiseinträge | Ja |
| `alerts` | Deine Preis-Alarm-Regeln | Ja |
| `obd2Baselines` | Fahrzeugspezifische Verbrauchs-Baselines | Nein (keine PII) |
| `obd2TripHistory` | OBD2-Fahrtprotokolle | Nein (keine PII) |

API-Keys (Deutschland, OpenChargeMap, Supabase) werden im Android Keystore (hardwaregestützt) gespeichert, nicht in Hive.

## Berechtigungen erklärt

| Berechtigung | Warum | Kann ich ablehnen? |
|---|---|---|
| **Standort** (bei Nutzung) | Umkreissuche, Routenstart | Ja — stattdessen Postleitzahl verwenden |
| **Bluetooth-Scan + Verbinden** | OBD2-Adapter-Kopplung | Ja — OBD2 ist optional |
| **Benachrichtigungen** | Preis-Alarme | Ja — Alarme werden nicht ausgelöst |
| **Kamera** | OCR-Zapfsäulen-Scan | Ja — manuell tippen |
| **Internet** | API-Aufrufe für Preise | Erforderlich |

Die App fordert **niemals** Hintergrund-Standort an.

## Profile

Ein **Profil** ist ein Bündel von Einstellungen: Land, Standard-Kraftstoffart, Radius, Startbildschirm, Einheiten, bevorzugte Ausstattung, Fahrzeug. Nutze Profile, wenn du oft den Kontext wechselst:

- „Zuhause" — Deutschland, E10, 10 km Radius, Favoriten als Startbildschirm
- „Arbeitsweg" — Frankreich, Diesel, 25 km Radius, Günstigste als Startbildschirm
- „Urlaub" — Spanien, E95, Karte als Startbildschirm, Apple-Pay-Filter an

Wechsle Profile über **Einstellungen → Profile** oder über den Profil-Chip oben rechts.

Du hast immer mindestens ein Profil — die App erstellt beim ersten Start ein Standard-Profil.

## TankSync (optionale Cloud-Synchronisation)

TankSync ist ein **optionales** Supabase-Backend, das deine Favoriten, Alarme, ignorierten Tankstellen und Bewertungen geräteübergreifend spiegelt. Es ist opt-in. Deaktiviert = nichts verlässt dein Handy.

### Zwei Nutzungswege

1. **Community-Instanz** — ein gemeinsames Supabase-Projekt, das von der Community gepflegt wird. Anonyme Authentifizierung. Einfaches Setup.
2. **Selbst gehostet** — deploye deine eigene Supabase-Instanz (das SQL-Schema + die Edge Functions sind im Repo). Du behältst die **volle Datenhoheit**, und es gibt keinen Dritten.

### Einrichtung

**Einstellungen → TankSync → Aktivieren**. Dann:

- **Community:** scanne den QR-Code aus dem Wiki oder füge URL + Anon-Key manuell ein.
- **Selbst gehostet:** füge deine Projekt-URL + Anon-Key ein.

Der Anon-Key wird im Android Keystore gespeichert.

### Was synchronisiert wird

- Favoriten (Tankstellen)
- Preis-Alarme
- Ignorierte Tankstellen
- Bewertungen (mit Privatsphäre-Flag pro Bewertung: lokal / privat-synchronisiert / öffentlich geteilt)

### Konfliktauflösung

**Lokal gewinnt immer.** Wenn du einen Favoriten auf zwei Handys gleichzeitig änderst, ist der letzte Schreibvorgang pro Handy maßgeblich für dieses Handy. Die Synchronisation fügt hinzu/ändert, löscht aber nie still — nur deine explizite Löschaktion löst ein serverseitiges Löschen aus.

## Datenexport & Zurücksetzen

**Einstellungen → Daten**:

- **Alle Daten exportieren** → eine einzelne JSON, die du archivieren kannst
- **Preishistorie exportieren** → CSV
- **App zurücksetzen** → löscht jede lokale Box und leert den sicheren Speicher. Unumkehrbar.

## Rechte unter der DSGVO

Da standardmäßig keine personenbezogenen Daten die App verlassen, wird das DSGVO-Recht auf Löschung durch Deinstallieren oder durch **App zurücksetzen** erfüllt. Wenn du TankSync nutzt, gehe zu **Einstellungen → TankSync → Konto löschen**, um deine serverseitigen Daten vor der Deinstallation zu löschen.

Siehe [PRIVACY.md](https://github.com/fdittgen-png/tankstellen/blob/master/PRIVACY.md) für die vollständige Datenschutzerklärung.

---

**Weiter:** [Fehlerbehebung & FAQ →](User-de-Troubleshooting-FAQ)
