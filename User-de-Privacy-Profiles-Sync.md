# Datenschutz, Daten & Sync

Sparkilos Datenschutzversprechen sind überprüfbar, und auf dieser Seite überprüfst du sie.

---

## Datenschutz als Standard

<img src="guide/privacy-dashboard-1.jpg" width="340" alt="Kopf des Datenschutz-Dashboards: deine Daten gehören dir, Profil, API-Schlüssel, Sync-Status">

*Einstellungen → Datenschutz & Daten → **Datenschutz-Dashboard**. Alles, was die App hält, auf einem lesbaren Bildschirm.*

Konkret:

- **Keine Google Play Services. Kein Firebase. Kein Google Analytics. Keine Werbe-IDs.**
- **Keine Tracking-SDKs Dritter** — die öffentliche `pubspec.yaml` hat null Analytics-Abhängigkeiten.
- **Kein Konto nötig.** Die App ist ohne eines voll funktionsfähig.
- **Local-first.** Alles bleibt auf deinem Telefon, bis du etwas einschaltest.
- **Einwilligung vor Verarbeitung**, plus eine Erklärung in Klartext *vor* jeder System-Abfrage.
- **Open Source, MIT.** Die eigenen Tests des Projekts schlagen fehl, wenn Datenschutzerklärung und Code auseinanderlaufen.

### Was das Telefon tatsächlich verlässt

| Daten | An wen | Wann | Vermeidbar? |
|---|---|---|---|
| Suchkoordinaten oder Regionscode | Der offizielle Preisanbieter deines Landes | Bei jeder Live-Suche | Nach Postleitzahl statt per GPS suchen |
| Kartenausschnitt + IP | Der EU-Kachel-Proxy des Entwicklers, der von OpenStreetMap holt | Kartennutzung | Proxy aus — dann sieht OpenStreetMap deine IP direkt |
| Deine IP | logo.clearbit.com | Nur mit aktivierten Internet-Logos | Aus lassen (Standard) |
| Bereinigte Absturzspuren | Sentry | Nur mit *Fehlerberichterstattung* an | Standardmäßig aus |
| Deine synchronisierten Zeilen | Deine gewählte TankSync-Datenbank | Nur mit TankSync an | Standardmäßig aus |

**Deine Identität ist nie Teil einer Preisabfrage**, und der Entwickler betreibt keinen Server, der deine Suchen speichert.

---

## Wer ist Verantwortlicher

Das hängt vollständig davon ab, wie du TankSync nutzt:

| Modus | Verantwortlicher |
|---|---|
| **Kein TankSync** *(Standard)* | **Nur du.** Nichts liegt auf einem Server des Entwicklers |
| **Eigenes Supabase-Projekt** | **Du** — der Entwickler sieht es nie |
| **Datenbank einer Gruppe** | **Der Gruppenbesitzer**, der das Projekt betreibt |
| **Sparkilo Community** | **Der Entwickler, Florian DITTGEN** ([fdittgen@gmail.com](mailto:fdittgen@gmail.com)); Supabase, Inc. ist Auftragsverarbeiter; gehostet in der EU (AWS eu-central-1, Frankfurt) |

Die App nennt den zutreffenden Fall **vor** dem Verbinden und noch einmal im Dashboard.

---

## Was auf deinem Telefon gespeichert ist

<img src="guide/privacy-dashboard-2.jpg" width="340" alt="Daten auf diesem Gerät: Favoriten, Notizen, Suchprofile, Cache-Einträge, API-Schlüssel, geschätzter Speicher">

*Zähler, keine vage Beruhigung. „5 leere Zeilen anzeigen" klappt die Kategorien auf, die gerade nichts enthalten.*

Alles liegt in **verschlüsselten Hive-Datenbanken**; der Schlüssel steckt im Android Keystore / iOS Keychain.

| Box | Inhalt |
|---|---|
| `settings` | Konfiguration, Land, Sprache, Einheiten |
| `profiles` | Deine Suchprofile |
| `favorites` | Gespeicherte Stationen mit allen Daten |
| `cache` | Zwischengespeicherte API-Antworten und Routen |
| `priceHistory` | Die lokalen 30-Tage-Preisdaten |
| `price_snapshots` | Snapshots für Offline-Nutzung und Widget |
| `alerts` | Deine Alarmregeln |
| `service_reminders` | Wartungserinnerungen |
| `obd2Baselines` | Verbrauchs-Baselines je Fahrzeug |
| `obd2TripHistory` | Fahrten: Route, Geschwindigkeit, Sensoren |
| `obd2_supported_pids` / `obd2_negotiated_protocol` | Adapter-Fähigkeits-Caches |

API-Schlüssel, das GitHub-Token und die TankSync-Sitzung liegen im hardwaregestützten Tresor, nicht in Hive.

<img src="guide/privacy-dashboard-3.jpg" width="340" alt="Weitere Speicherzähler: Alarme, verfolgte Stationen, Routen, Cache-Einträge, Schlüssel-Kennzeichen">

*Fortsetzung — inklusive der Frage, ob ein Schlüsselfeld gefüllt ist, ohne den Schlüssel je zu zeigen.*

---

## Berechtigungen

| Berechtigung | Wofür | Ablehnbar? |
|---|---|---|
| **Standort** *(bei Nutzung)* | Umkreissuche, Routenstart, Fahrtaufzeichnung | Ja — Postleitzahl nutzen |
| **Standort** *(„Immer zulassen")* | **Nur** OBD2-Autoaufzeichnung, damit die Route bei ausgeschaltetem Bildschirm weiterläuft | Ja — Fahrten manuell starten |
| **Bluetooth-Suche + -Verbindung** | Adapter koppeln | Ja — OBD2 ist optional |
| **Benachrichtigungen** | Preisalarme | Ja — Alarme lösen nicht aus |
| **Kamera** | OCR von Zapfsäulen, Belegen und QR-Codes auf dem Gerät | Ja — von Hand tippen |
| **Internet** | Preis- und Kartenaufrufe | Erforderlich |

Bis Android 11 verlangt das System **Standort** für jede Bluetooth-Suche — eine Plattformregel, keine Tracking-Entscheidung. Jede Berechtigung lässt sich später in den Systemeinstellungen entziehen; die zugehörige Funktion stellt dann einfach ihre Arbeit ein.

---

## Einwilligungen

<img src="guide/sync-and-account.jpg" width="340" alt="Synchronisierung &amp; Konto mit dem Einwilligungs-Eintrag und der Erklärung, wo Fahrten gespeichert werden">

*Einwilligungen stehen mit dem **Datum der Erteilung** und der **Fassung der Richtlinie**, die du gesehen hast — die Nachweiskette, die die DSGVO verlangt.*

Eine zurückzuziehen stoppt diese Verarbeitung sofort; frühere Verarbeitung bleibt rechtmäßig. Cloud-Sync- und Fahrten-Sync-Einwilligungen stehen bei den übrigen Datenschutz-Einwilligungen, damit das Gesamtbild an einer Stelle liegt.

---

## Blockierte Nutzer

<img src="guide/privacy-dashboard-4.jpg" width="340" alt="Abschnitt blockierte Nutzer und der Cloud-Sync-Block mit dem Baseline-Schalter">

*Von einem blockierten Konto geteilte Inhalte werden auf diesem Gerät ausgeblendet. Blockieren ist lokal — es meldet das Konto nicht.*

---

## TankSync (optionale Cloud-Synchronisierung)

Freiwillig. Ausgeschaltet heißt: nichts liegt auf irgendeinem Server.

### Drei Betriebsformen

1. **Sparkilo Community** — die gemeinsame Datenbank des Entwicklers (Supabase, EU/Frankfurt). Dein Konto ist eine zufällige UUID; du kannst eine E-Mail verknüpfen, um es von einem anderen Gerät zu erreichen. Community-Preismeldungen und öffentlich geteilte Bewertungen sind für alle angemeldeten Nutzer lesbar.
2. **Eigenes Supabase-Projekt** — SQL-Schema und Edge Functions liegen im Repository. Du bist Verantwortlicher und behältst das volle Eigentum.
3. **Datenbank einer Gruppe** — verbinde dich mit einem Projekt von Familie oder Freunden. Diese Person ist Verantwortliche.

### Einrichten

**Einstellungen → Synchronisierung & Konto → Aktivieren.** Für Community den QR aus dem Wiki scannen oder URL und Anon-Key einfügen; für eigenes oder Gruppenprojekt Projekt-URL und Anon-Key einfügen. Beides liegt im hardwaregestützten Tresor, und reine HTTP-Endpunkte werden rundweg abgelehnt.

> **Selbsthoster:** Nach einem App-Update kann der Bildschirm warnen, dein **Schema sei veraltet**. Führe das angebotene Einrichtungs-SQL erneut aus — sonst scheitert die Synchronisierung der neueren Tabellen **stillschweigend**, was weit schlimmer ist als ein sichtbarer Fehler.

### Was synchronisiert wird

Favoriten · Preisalarme · ignorierte Stationen · Bewertungen (mit Datenschutz-Kennzeichen je Bewertung: lokal / privat synchronisiert / öffentlich geteilt) · Routen · Fahrzeuge inklusive FIN und Adapterkennung · Tankfüllungen und Ladeprotokolle · Verbrauchs-Baselines · von dir eingereichte Community- und Inhaltsmeldungen.

**Fahrten sind getrennt.** Die Fahrten-Synchronisierung ist auch *nach* dem Einschalten von TankSync freiwillig. Schaltest du sie an, synchronisieren nur künftige Fahrten, bis du zusätzlich **Nachtragen** antippst. Auf dem Server bleiben Fahrtzusammenfassungen bis zur Löschung; die detaillierten GPS-Stichproben werden nach 90 Tagen entfernt.

Jede Tabelle ist durch Row-Level-Security geschützt: ein Konto kann nur eigene Zeilen lesen oder löschen. Geteilte Bewertungen und Community-Preismeldungen sind die einzigen Zeilen, die andere angemeldete Nutzer sehen.

### Konflikte

**Lokal gewinnt immer.** Sync ergänzt und aktualisiert, löscht aber nie still — nur dein ausdrückliches Löschen löst ein Serverlöschen aus, das sich dann auf deine anderen Geräte fortpflanzt.

---

## Export, Sicherung und Löschung

<img src="guide/privacy-dashboard-5.jpg" width="340" alt="Alle Daten als ZIP, JSON, CSV exportieren, Fehlerprotokoll speichern und alles löschen">

*Vier Exporte und ein unwiderruflicher roter Knopf, alles an einer Stelle.*

| Aktion | Was du bekommst |
|---|---|
| **Alle meine Daten exportieren (ZIP)** | Ein maschinenlesbares JSON je Kategorie — Favoriten, Alarme, Profile, Routen, Preisverlauf, Fahrzeuge, Tankfüllungen, Fahrten mit GPS-Stichproben plus ein GPX je Fahrt, Baselines, Wartungserinnerungen, Ladeprotokolle und dein Einwilligungsnachweis — plus jede Servertabelle, wenn TankSync verbunden ist |
| **Als JSON / CSV exportieren** | Derselbe Inhalt in einer flachen Datei |
| **Fehlerprotokoll speichern** | Bereinigte Spuren — keine E-Mails, Koordinaten, Schlüssel oder Token — in die Downloads für einen Fehlerbericht. Es wird nie automatisch etwas hochgeladen |
| **Alles löschen** | Löscht das Gerät leer und setzt die App auf den Erststart-Zustand zurück. Unwiderruflich |

Alle Exporte landen im **öffentlichen Downloads**-Ordner, damit jeder Dateimanager sie findet; ein Hinweis bestätigt den Dateinamen.

Für einen wiederherstellbaren Stand statt eines Datenexports nimm **Einstellungen → Sicherung & Wiederherstellung** — siehe [Einstellungen-Referenz](User-de-Settings-Reference#sicherung--wiederherstellung).

---

## Deine Rechte nach der DSGVO

Jedes Recht aus Art. 15–22 hat einen Knopf. Keine Supportanfrage nötig.

- **Auskunft** — das Datenschutz-Dashboard listet jede Kategorie auf dem Gerät und, wenn verbunden, jede Zeile in deiner TankSync-Datenbank.
- **Datenübertragbarkeit** — *Alle meine Daten exportieren*.
- **Berichtigung** — jeden Eintrag direkt bearbeiten; die Änderung synchronisiert, wenn TankSync an ist.
- **Löschung**
  - *Gerät:* **Alles löschen**.
  - *Server:* **Synchronisierung & Konto → Datentransparenz → Konto löschen** löscht jede dir gehörende Zeile **in einer Transaktion** — Favoriten, Alarme, ignorierte Stationen, Preis- und Inhaltsmeldungen, Fahrzeuge, Tankfüllungen, Routen, Baselines, Bewertungen, Fahrten, gegebene und erhaltene Fahrtfreigaben, Sync-Einstellungen, Löschnachweise und deine Nutzerzeile — dann die Kontoidentität selbst samt verknüpfter E-Mail. Ließ sich eine Tabelle nicht löschen, **nennt die App welche**, statt Erfolg zu behaupten.
  - *Einzelne Elemente:* alles ist einzeln löschbar; **Alle synchronisierten Fahrten vergessen** entfernt nur die Fahrtzeilen.
- **Widerruf der Einwilligung** — Einstellungen → Datenschutz & Daten; die Verarbeitung endet sofort.
- **Einschränkung / Widerspruch** — TankSync, Fahrten-Sync, Kachel-Proxy oder Diagnose ausschalten; Berechtigungen in den Systemeinstellungen entziehen.
- **Beschwerde** — bei einer Aufsichtsbehörde, insbesondere in deinem Wohnsitz-, Arbeits- oder Verstoßland. Der Entwickler würde sich über die Chance freuen, es vorher zu klären: [fdittgen@gmail.com](mailto:fdittgen@gmail.com).

Kannst du die App nicht mehr öffnen, fordere die Löschung per E-Mail von der mit dem Konto verknüpften Adresse an. **Ein anonymes Konto ohne verknüpfte E-Mail kann von niemandem identifiziert werden — auch nicht vom Entwickler — ohne das Gerät, das es erzeugt hat.** Das ist der Preis dafür, dass du dich nicht registrieren musst.

Volltext: **[Datenschutzerklärung v3, 29. August 2026](https://fdittgen-png.github.io/tankstellen/privacy-policy/de/)**, in allen 23 App-Sprachen verfügbar. Die App merkt sich, welcher Fassung du zugestimmt hast, und zeigt die Richtlinie erneut, wenn sie sich ändert.

---

<details>
<summary>Gesamtansicht — Datenschutz-Dashboard, ganze Seite</summary>

<img src="guide/full/privacy-dashboard.jpg" width="420" alt="Vollständiges Datenschutz-Dashboard aus fünf Aufnahmen zusammengesetzt">

</details>

---

**Siehe auch:** [Einstellungen-Referenz](User-de-Settings-Reference) · [Wie Sparkilo funktioniert → Wo deine Daten liegen](User-de-How-It-Works#wo-deine-daten-liegen)
**Weiter:** [Fehlersuche & FAQ →](User-de-Troubleshooting-FAQ)
