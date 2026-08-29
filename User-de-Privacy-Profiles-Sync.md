# Datenschutz, Profile & Sync

## Datenschutz als Voreinstellung

![Datenschutz-Dashboard — deine Daten gehören dir: alles, was die App speichert, einsehen, exportieren oder löschen](screenshots/privacy-dashboard.png)

Sparkilo ist privacy-first und **local-first** gebaut. Konkret bedeutet das:

- **Keine Google Play Services.** Kein Firebase. Kein Google Analytics. Keine Werbe-IDs.
- **Keine Drittanbieter-Tracking-SDKs.** Prüfe `pubspec.yaml` im Quellcode — null Analytics-Abhängigkeiten.
- **Kein Konto erforderlich.** Die App funktioniert vollständig ohne Registrierung.
- **Local-first.** Alles, was die App über dich weiß, liegt auf deinem Telefon. Nach außen geht nur, was eine Suche oder eine Karte braucht — plus das, was du ausdrücklich einschaltest:
  - **Die Suche** sendet deine Suchkoordinaten (bzw. die Region) an die offizielle Preisdatenquelle des Landes, in dem du dich befindest — nie deine Identität. Sie werden auf keinem vom Entwickler betriebenen Server gespeichert.
  - **Die Karte** lädt ihre Kacheln über einen vom Entwickler betriebenen **Kachel-Proxy** (Supabase, gehostet in der EU). Der Proxy erhält den Kartenausschnitt und deine IP-Adresse, holt die Kacheln von OpenStreetMap und behält nichts über die üblichen Server-Logs (7 Tage) hinaus. Schalte ihn in **Einstellungen → Datenschutz** ab (der F-Droid-Build nutzt ihn nie) — dann kommen die Kacheln direkt von tile.openstreetmap.org.
  - **Markenlogos** sind in der App gebündelt. Das Laden aus dem Internet (logo.clearbit.com, das deine IP-Adresse sehen würde) ist **aus**, sofern du es nicht in **Einstellungen → Datenschutz** aktivierst.
  - **Diagnose** ist **Opt-in**. Absturzberichte und Performance-Traces gehen nur dann an Sentry, wenn du den Schalter *Fehlerberichte* einschaltest; Traces werden vorher von E-Mails, Koordinaten und Tokens bereinigt.
  - **TankSync** (Cloud-Sync) ist Opt-in — siehe unten.
- **DSGVO-Einwilligung beim ersten Start**, plus eine verständliche Erklärung **vor** der Systemabfrage für Kamera, Bluetooth und Benachrichtigungen.
- **Open Source.** MIT-Lizenz. Verifiziere jede Aussage selbst — die Tests der App schlagen fehl, wenn Datenschutzerklärung und Code auseinanderlaufen.

## Wer verantwortlich ist (DSGVO-Verantwortlicher)

Wer der „Verantwortliche" im Sinne der DSGVO für deine Daten ist, hängt davon ab, wie du TankSync nutzt:

| Modus | Verantwortlicher |
|---|---|
| **Kein TankSync** (Standard) | **Nur du.** Auf keinem vom Entwickler betriebenen Server wird etwas gespeichert. |
| **Private Datenbank** | **Du** — du verbindest dein eigenes Supabase-Projekt; der Entwickler sieht diese Daten nie. |
| **Gruppe beitreten** | **Der Gruppeninhaber** — die Person (Familie, Freunde), die das gemeinsame Supabase-Projekt betreibt, dem du beitrittst. |
| **Sparkilo Community** | **Der Entwickler, Florian DITTGEN** ([fdittgen@gmail.com](mailto:fdittgen@gmail.com)). Supabase, Inc. ist Auftragsverarbeiter; die Datenbank wird in der EU gehostet (AWS eu-central-1, Frankfurt). |

Die App sagt dir vor dem Verbinden, welcher Fall zutrifft, und zeigt es erneut in **Einstellungen → Datenschutz-Dashboard**.

## Welche Daten auf deinem Telefon liegen

Alles, was die App nutzt, wird lokal in verschlüsselten Hive-Datenbanken gespeichert (der Schlüssel liegt im Android Keystore / in der iOS-Keychain):

| Box | Inhalt | Verschlüsselt? |
|---|---|---|
| `settings` | App-Konfiguration, Land, Sprache, Einheiten | Ja (AES) |
| `profiles` | Deine Suchprofile | Ja |
| `favorites` | Gespeicherte Tankstellen + ihre Daten | Ja |
| `cache` | Zwischengespeicherte API-Antworten, Routen | Ja |
| `priceHistory` | Lokale 30-Tage-Preisdatensätze | Ja |
| `price_snapshots` | Zwischengespeicherte Preis-Snapshots für Offline-Nutzung und Widget | Ja |
| `alerts` | Deine Preisalarm-Regeln | Ja |
| `service_reminders` | Deine Service-Erinnerungen | Ja |
| `obd2Baselines` | Fahrzeugspezifische Verbrauchs-Baselines | Ja (AES) |
| `obd2TripHistory` | OBD2- + GPS-Fahrtprotokolle (Route, Geschwindigkeit, Sensoren) | Ja (AES) |
| `obd2_supported_pids` | Welche OBD2-Datenpunkte dein Auto beantwortet (Adapter-Cache) | Ja |
| `obd2_negotiated_protocol` | Das mit deinem Adapter ausgehandelte OBD2-Protokoll | Ja |

API-Keys (Deutschland, OpenChargeMap, Supabase), dein GitHub-Token und die TankSync-Sitzung werden im Android Keystore (hardwaregestützt) bzw. in der iOS-Keychain abgelegt, nicht in Hive.

## Berechtigungen erklärt

| Berechtigung | Wofür | Kann ich ablehnen? |
|---|---|---|
| **Standort** (während der Nutzung) | Suche in der Nähe, Routenstart, Trajet-Aufzeichnung | Ja — stattdessen Postleitzahl verwenden |
| **Standort** (Hintergrund, „Immer zulassen") | Nur für die OBD2-**Auto-Aufzeichnung**, separat pro Fahrzeug erteilt, damit die Route bei ausgeschaltetem Bildschirm weiter aufgezeichnet wird | Ja — Trajets stattdessen manuell starten |
| **Bluetooth-Scan + Verbindung** | OBD2-Adapter-Pairing | Ja — OBD2 ist optional |
| **Benachrichtigungen** | Preisalarme | Ja — Alarme lösen nicht aus |
| **Kamera** | OCR-Scan von Zapfsäulen-Display / Quittung (auf dem Gerät) | Ja — manuell eintippen |
| **Internet** | API-Aufrufe für Preise | Erforderlich |

Vor der Systemabfrage für **Kamera**, **Bluetooth** und **Benachrichtigungen** zeigt die App eine eigene kurze Erklärung, wofür sie die Berechtigung braucht und was passiert, wenn du ablehnst — die Entscheidung triffst immer du in der Systemabfrage. Jede Berechtigung kannst du später in den Geräteeinstellungen widerrufen; die zugehörige Funktion hört dann einfach auf.

## Profile

Ein **Profil** ist ein Bündel von Voreinstellungen: Land, Standard-Kraftstoffart, Radius, Startbildschirm, Einheiten, bevorzugte Ausstattung, Fahrzeug, Annäherungsradius. Verwende Profile, wenn du oft den Kontext wechselst:

- "Zu Hause" — Deutschland, E10, 10 km Radius, Favoriten als Startbildschirm
- "Arbeitsweg" — Frankreich, Diesel, 25 km Radius, Günstigste als Startbildschirm
- "Urlaub" — Spanien, E10, Karte als Startbildschirm, Apple-Pay-Filter an

Wechsle Profile über **Einstellungen → Profile** oder über den Profil-Chip oben rechts.

Du hast immer mindestens ein Profil — die App erstellt beim ersten Start ein Standardprofil.

Profile tragen auch die Einstellungen des **Annäherungs-Overlays** (Radius in km + Nächste vs. Günstigste-im-Radius). Siehe [Verbrauch & OBD2 → Annäherungs-Overlay](User-de-Consumption-And-OBD2#approach-overlay).

## Datenschutz-Dashboard

**Einstellungen → Datenschutz-Dashboard** ist die zentrale Stelle, an der du alles siehst, was die App über dich hält — jede auf dem Gerät gespeicherte Kategorie und, bei verbundenem TankSync, jede Zeile in deiner TankSync-Datenbank — und an der Export, Löschen und die Diagnosefunktionen liegen.

### Fehlerprotokoll speichern

Die Fehlerprotokoll-Schaltfläche heißt **Speichern** (früher hieß sie "Kopieren"). Beim Antippen schreibt die App die jüngsten Fehler-Traces — bereinigt, keine E-Mails, keine GPS-Koordinaten, keine API-Keys oder Tokens — in eine einzelne Datei in deinem öffentlichen **Downloads**-Ordner über das System-Share-/Speichern-Sheet. Von dort aus kannst du sie beim Melden eines Bugs an ein GitHub-Issue anhängen. Nichts wird automatisch hochgeladen.

Auf Plattformen, auf denen das Speichern fehlschlägt, wird auf die Zwischenablage zurückgegriffen, damit die Aktion nie stillschweigend nichts tut.

### Annäherungs-Overlay testen

Eine Schaltfläche mit der Beschriftung **Annäherungs-Overlay testen** pusht einen synthetischen Im-Radius-Zustand für **30 Sekunden**. Wenn ein Trajet aufgezeichnet wird (oder du eines startest), wechselt die PiP-Kachel zum Preis-Layout für diese Test-Tankstelle, du kannst verifizieren, dass es rendert, und sie räumt sich automatisch.

Damit bestätigst du, dass das Annäherungs-Overlay auf deinem Gerät funktioniert — ohne tatsächlich an einer echten Tankstelle vorbeifahren zu müssen, um es zu testen.

### Exporte landen in Downloads

Über die Speichern-Schaltfläche hinaus schreiben alle Datenexporte (das vollständige Export-ZIP, Preisverlauf-CSV, Fahrt-GPX) in den öffentlichen Downloads-Ordner, sodass jeder Dateimanager sie aufnehmen kann. Die On-Screen-Snackbar bestätigt das Speichern und zeigt den Dateinamen.

## TankSync (optionale Cloud-Synchronisation)

TankSync ist ein **optionales** Supabase-Backend, das ausgewählte Daten zwischen deinen Geräten spiegelt. Es ist **Opt-in**. Deaktiviert = auf keinem Server wird etwas gespeichert. Die gesamte Oberfläche ist in allen 23 unterstützten Sprachen übersetzt.

### Drei Nutzungswege

1. **Sparkilo Community** — die gemeinsame Datenbank, die der Entwickler betreibt (Supabase, EU / Frankfurt). Anonyme Auth: dein Konto ist eine zufällige UUID; optional kannst du eine E-Mail-Adresse verknüpfen, um das Konto von einem anderen Gerät aus wiederzufinden. Community-Preismeldungen und öffentlich geteilte Bewertungen sind für jeden angemeldeten Nutzer lesbar.
2. **Private Datenbank** — deploye dein eigenes Supabase-Projekt (SQL-Schema + Edge Functions liegen im Repo). Du bist der Verantwortliche und behältst **volle Datenhoheit**; der Entwickler sieht die Daten nie.
3. **Gruppe beitreten** — verbinde das Supabase-Projekt einer Person, die du kennst (Familie, Freunde). Diese Person ist der Verantwortliche für die gemeinsame Datenbank.

### Einrichtung

**Einstellungen → TankSync → Aktivieren**. Dann:

- **Sparkilo Community:** Scanne den QR-Code aus dem Wiki oder füge URL + Anon-Key manuell ein.
- **Private Datenbank / Gruppe:** Füge die Projekt-URL + Anon-Key ein.

Anon-Key und Sitzung werden im Android Keystore / in der iOS-Keychain gespeichert. Unverschlüsselte HTTP-Endpunkte werden abgelehnt.

### Was synchronisiert wird

- Favoriten (Tankstellen)
- Preisalarme
- Ignorierte Tankstellen
- Bewertungen (mit Datenschutz-Flag pro Bewertung: lokal / privat-synchronisiert / öffentlich geteilt)
- Routen
- Fahrzeuge — einschließlich FIN (VIN) und OBD2-Adapter-Kennung
- Tankvorgänge (Datum, Tankstelle, Liter, Kosten, Kilometerstand) und Ladeprotokolle
- OBD2-Verbrauchs-Baselines
- **Trajets** — OBD2- + GPS-Fahrten **mitsamt ihren GPS-Samples**. **Die Trajet-Sync ist auch nach Aktivierung von TankSync Opt-in** — lege den Schalter in **Einstellungen → TankSync → Trajets synchronisieren** um, falls du sie gespiegelt haben möchtest. Standardmäßig aus; wenn du sie später einschaltest, werden nur zukünftige Fahrten synchronisiert, bis du zusätzlich **Backfill** antippst. Der Server behält Fahrt-Zusammenfassungen, bis du sie löschst; die detaillierten GPS-Samples werden 90 Tage nach der Fahrt entfernt.
- Community-Preismeldungen und Inhaltsmeldungen, die du einreichst (gespeichert unter deiner pseudonymen ID)

Jede Tabelle ist durch Row-Level-Security geschützt: Ein Konto kann immer nur seine eigenen Zeilen lesen oder löschen. Geteilte Bewertungen und Community-Preismeldungen sind die einzigen Zeilen, die andere angemeldete Nutzer sehen.

### Konfliktauflösung

**Lokal gewinnt immer.** Wenn du einen Favoriten gleichzeitig auf zwei Telefonen änderst, ist der letzte Schreibvorgang auf jedem Telefon kanonisch für dieses Telefon. Sync ergänzt/ändert, löscht aber nie still — nur deine ausdrückliche Lösch-Aktion löst ein Server-Löschen aus, und Löschungen werden auf deine anderen Geräte weitergegeben.

## Datenexport & Löschung

**Einstellungen → Datenschutz-Dashboard**:

- **Alle meine Daten exportieren** → ein ZIP mit einer maschinenlesbaren JSON pro Kategorie — Favoriten, Alarme, Profile, Routen, Preisverlauf, Fahrzeuge, Tankvorgänge, Fahrten mit ihren GPS-Samples plus eine GPX-Datei pro Fahrt, Baselines, Service-Erinnerungen, Ladeprotokolle und dein Einwilligungsprotokoll — plus ein JSON-Export jeder Server-Tabelle, wenn TankSync verbunden ist. Gespeichert in Downloads.
- **Preisverlauf exportieren** → CSV, gespeichert in Downloads.
- **Alle Daten löschen** → löscht **alles** auf dem Gerät — Profile, Favoriten, Alarme, Preisverlauf, zwischengespeicherte Preise, Fahrzeuge, Tankvorgänge, aufgezeichnete Fahrten und ihre GPS-Samples, OBD2-Baselines und Adapter-Caches, Service-Erinnerungen, Erfolge, Fehler-Traces, API-Keys, Tokens und die Home-Screen-Widget-Daten — und versetzt die App in den Zustand des ersten Starts zurück. Irreversibel.

## Deine Rechte nach DSGVO

Für jedes Recht aus Art. 15–22 DSGVO gibt es eine Schaltfläche in der App — keine Support-Anfrage nötig:

- **Auskunft** — **Einstellungen → Datenschutz-Dashboard** zeigt jede auf dem Gerät gespeicherte Kategorie und, bei bestehender Verbindung, jede Zeile in deiner TankSync-Datenbank.
- **Export (Datenübertragbarkeit)** — **Datenschutz-Dashboard → Alle meine Daten exportieren** (das oben beschriebene ZIP).
- **Berichtigung** — bearbeite jeden Eintrag direkt in der App; die Änderung wird synchronisiert, wenn TankSync an ist.
- **Löschung**
  - *Auf dem Gerät:* **Datenschutz-Dashboard → Alle Daten löschen** (siehe oben).
  - *Auf dem Server:* **TankSync → Datentransparenz → Konto löschen** löscht jede Zeile, die dir gehört, in **einer Transaktion** — Favoriten, Alarme, ignorierte Tankstellen, Preismeldungen, Inhaltsmeldungen, Fahrzeuge, Tankvorgänge, Routen, Baselines, Bewertungen, Fahrten, Fahrt-Freigaben, die du erteilt oder erhalten hast, Wartezeit-Pings, Sync-Einstellungen, Löschprotokolle und deine Nutzer-Zeile — und löscht anschließend die Konto-Identität selbst, einschließlich einer verknüpften E-Mail-Adresse. Konnte eine Tabelle nicht gelöscht werden, nennt die App **welche**, statt Erfolg zu behaupten. Nicht rückgängig zu machen.
  - *Einzelne Einträge:* jeder Favorit, Alarm, jedes Fahrzeug, jeder Tankvorgang, jedes Trajet, jede Preis- und Inhaltsmeldung lässt sich einzeln löschen; **Alle synchronisierten Trajets vergessen** säubert nur die Trajet-Zeilen und lässt den Rest intakt.
- **Einwilligung widerrufen** — **Einstellungen → Datenschutz & Daten** listet jede Einwilligung, die du erteilt hast (Standort, TankSync, Trajet-Sync, Diagnose, Online-FIN-Decodierung, …), mit Datum und der Version der Datenschutzerklärung, die du gesehen hast. Schalte eine ab, und die App beendet die entsprechende Verarbeitung sofort; frühere Verarbeitung bleibt rechtmäßig.
- **Einschränkung / Widerspruch** — schalte TankSync, Trajet-Sync, den Kachel-Proxy oder die Diagnose in den Einstellungen ab; widerrufe die Berechtigung für Standort, Bluetooth, Kamera oder Benachrichtigungen in den Geräteeinstellungen.
- **Beschwerde** — du kannst dich bei einer Aufsichtsbehörde beschweren, insbesondere im EU-Mitgliedstaat deines gewöhnlichen Aufenthalts, deines Arbeitsplatzes oder des Orts des mutmaßlichen Verstoßes. Der Entwickler würde sich freuen, dein Anliegen zuerst klären zu dürfen: [fdittgen@gmail.com](mailto:fdittgen@gmail.com).

Wenn du nicht mehr auf die App zugreifen kannst, beantrage die Löschung per E-Mail von der mit deinem Konto verknüpften Adresse. Ein anonymes Konto, das nie mit einer E-Mail verknüpft wurde, kann von niemandem — auch nicht vom Entwickler — ohne das Gerät identifiziert werden, auf dem es erstellt wurde.

Der vollständige Text ist die **[Datenschutzerklärung v3, 29. August 2026](https://fdittgen-png.github.io/tankstellen/privacy-policy/de/)** (deutsch; [englisches Original](https://fdittgen-png.github.io/tankstellen/privacy-policy/) und alle 23 App-Sprachen). Die App speichert die Version, der du zugestimmt hast, und zeigt die Erklärung erneut, sobald sie sich ändert.

---

**Siehe auch:** [Erste Schritte](User-de-Getting-Started) (DSGVO-Einwilligung beim ersten Start) · [Verbrauch & OBD2](User-de-Consumption-And-OBD2) (Annäherungs-Overlay)
**Weiter:** [Fehlerbehebung & FAQ →](User-de-Troubleshooting-FAQ)
