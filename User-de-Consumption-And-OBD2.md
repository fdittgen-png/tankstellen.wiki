# Verbrauchsverfolgung & OBD2

Die "Smarter fahren"-Hälfte des Slogans. Jeder Liter, den du nicht verbrennst, ist gespartes Geld und vermiedenes CO₂.

Diese Seite behandelt den Tab Verbrauch — manuelle Tankvorgänge, GPS-Trajets, OBD2-Fahrtaufzeichnung, das Picture-in-Picture-Overlay, Auto-Aufzeichnung und das Annäherungs-Overlay. Aktiviere den Tab über **Einstellungen → Profil** (Mittel oder Voll) oder über die einzelnen Funktionsschalter.

## Tankprotokoll

Tippe im Tab **Verbrauch** auf **➕ Tankvorgang hinzufügen**. Gib ein:

- **Datum** (Auto = jetzt)
- **Fahrzeug** — Verbrenner oder EV, aus deinem Fahrzeugprofil
- **Kraftstoffart**
- **Liter / kWh**
- **Gesamtkosten**
- **Kilometerstand**
- Optional: **Tankstelle**, **Notizen**

Die App berechnet:

- **L/100 km** (oder MPG, je nach Einheiten)
- **€/L**
- **€/100 km**
- **CO₂ pro Fahrt** (anhand des offiziellen Verbrennungsfaktors deines Kraftstoffs)

## Eco-Score pro Tankvorgang

Jeder Tankvorgang erhält ein Abzeichen, das deinen **L/100 km**-Wert mit einem gleitenden Durchschnitt deiner letzten drei gleichartigen Tankvorgänge vergleicht:

| Differenz | Abzeichen | Bedeutung |
|---|---|---|
| ≥ 3 % **besser** | 🟢 Verbessernd | Du hast spürbar weniger verbrannt als deine Baseline |
| innerhalb ±3 % | ⚪ Stabil | Etwa wie üblich |
| ≥ 3 % **schlechter** | 🟠 Verschlechternd | Du hast mehr verbraucht — prüfe Reifendruck, Fahrweise, Kälte, Dachbox |

**Lernphase:** Das Abzeichen erscheint erst, wenn du mindestens 4 Tankvorgänge derselben Kraftstoffart hast, damit der gleitende Durchschnitt aussagekräftig ist.

## OCR Zapfsäulen-Display

Statt zu tippen, drücke die **📷 Scan**-Schaltfläche und richte die Kamera auf das Zapfsäulen-Display. Die App liest die 7-Segment-Ziffern und füllt vorab aus:

- Abgegebene Liter
- Gesamtkosten
- Preis pro Liter
- Zapfsäulennummer (falls angezeigt)

Funktioniert am besten mit ruhig gehaltenem Telefon, klarer Beleuchtung und horizontalem Bildausschnitt. Wenn ein Wert falsch aussieht, tippe zum Bearbeiten — der Scan ist eine Abkürzung, keine Sperre.

## Trajets — eine Fahrt aufzeichnen

OBD2 ist **optional**, nicht erforderlich. Es gibt zwei Aufzeichnungspfade:

### Nur GPS (Profil Mittel)

Im Profil Mittel zeichnet die App Trajets nur mit dem GPS des Telefons auf — kein Adapter, kein Bluetooth-Pairing, keine zusätzliche Hardware. Der Tab Trajets zeigt die Live-Entfernung, die verstrichene Zeit und eine Routenkarte nach der Fahrt, die du als GPX exportieren kannst.

Der L/100 km-Wert ist **geschätzt**: Die App kalibriert eine fahrzeugspezifische Matrix aus deinen jüngsten Tankvorgängen + der GPS-ermittelten Trajet-Distanz. Nach **3–8 Tankvorgängen** konvergiert die Schätzung auf wenige Prozent deines tatsächlichen Verbrauchs. Bis dahin wird das Trajet angezeigt, aber der L/100 km-Wert als vorläufig gekennzeichnet.

### OBD2-gesteuert (Profil Voll)

Im Profil Voll koppelst du einmal einen ELM327-kompatiblen OBD2-Adapter und startest Trajets dann direkt aus dem Tab Trajets. Live-PID-Streams (Drehzahl, Geschwindigkeit, Kraftstofffluss, Motorlast, Drosselklappe) speisen das Fahrt-Coaching und einen deutlich genaueren L/100 km — keine Kalibrierungsphase nötig.

## Auto-Aufzeichnung

Sobald du einen Adapter mit einem Fahrzeug gekoppelt hast, kann die App die Aufzeichnung vollständig freihändig übernehmen:

- **Auto-Pairing** — das erste manuelle Pairing merkt sich die Zuordnung Adapter ↔ Fahrzeug.
- **Auto-Verbindung bei BLE-Nähe** — wenn das Betriebssystem den gekoppelten Adapter senden sieht, verbindet sich die App im Hintergrund neu.
- **Auto-Start bei Bewegung** — sobald verbunden und in Bewegung, startet das Trajet von selbst.
- **Auto-Speichern beim Trennen** — wenn du den Motor ausschaltest und der Adapter Strom verliert, wird das Trajet abgeschlossen und gespeichert.

> **Plattform-Hinweis:** Auto-Aufzeichnung ist **auf Android verifiziert**. Auf iOS ist das vom Betriebssystem nötige Hintergrund-Wakeup für "Auto-Verbindung beim Einschalten des Adapters" noch in Arbeit (verfolgt durch Issue #1542). Bis das ausgeliefert ist, starten iOS-Nutzer Trajets manuell.

## Picture-in-Picture-Overlay

Während ein Trajet aufzeichnet, kannst du die App auf eine kleine schwebende Kachel verkleinern (Android Picture-in-Picture). Die Kachel ist **kontextadaptiv** — sie zeigt die nützlichste Zahl für den aktuellen Zustand, groß genug, um sie auf einen Blick zu lesen:

| Situation | Große Zahl | Sekundärzeile |
|---|---|---|
| **OBD2 verbunden** | Live **L/100 km** (oder L/h im Leerlauf) | Distanz · verstrichen |
| **Nur GPS, Trajet läuft** (Distanz ≥ 0,1 km) | **Bisherige Distanz** | verstrichen |
| **Vorlauf** (GPS wärmt auf, Distanz ≈ 0) | **Verstrichene Zeit** | — |

Der statische "L/100 km"-Header aus älteren Versionen ist weg. Jedes Layout wählt die nützlichste Zahl für das, was tatsächlich gestreamt wird, sodass die Kachel niemals Platz an einen Platzhalter verschwendet.

### Annäherungs-Overlay

Wenn ein Trajet aufzeichnet und du innerhalb von **`profile.approachRadiusKm`** (Standard 1 km) an einer Tankstelle vorbeikommst, schaltet die PiP-Kachel auf ein riesiges **Spritpreis**-Layout für diese Tankstelle um. Du siehst den Preis für deine aktive Kraftstoffart, die Marke und die Distanz, alles groß genug, um sie auf einen Blick zu lesen.

Welche Tankstelle gewählt wird, hängt von **Einstellungen → Profil → Annäherungs-Overlay** ab:

- **Nächste** (Standard) — die erste Tankstelle, deren Radius du überschritten hast.
- **Günstigste im Radius** — die günstigste Tankstelle, die sich gerade in deinem Radius befindet.

Wenn du den Radius verlässt, bleibt das Preis-Layout für eine **5-Sekunden-Karenzzeit**, bevor es zur Standardkachel zurückwechselt — kurze Umwege durch den Radius flackern nicht.

### Annäherungs-Overlay testen ohne zu fahren

Du musst nicht tatsächlich an einer Tankstelle vorbeifahren, um das Overlay in Aktion zu sehen. Öffne **Einstellungen → Datenschutz-Dashboard → Annäherungs-Overlay testen**. Die Schaltfläche pusht einen **synthetischen Im-Radius-Zustand** für 30 Sekunden — die PiP-Kachel wechselt sofort zum Preis-Layout, sodass du verifizieren kannst, dass es rendert, und löscht sich anschließend automatisch.

## OBD2-Adapter

Ein OBD2-Adapter ist ein kleines Gerät, das in den Diagnoseport deines Autos (meist unterhalb des Armaturenbretts) gesteckt wird und Motorlive-Daten über Bluetooth bereitstellt: Drehzahl, Geschwindigkeit, Kraftstofffluss, MAF, Motorlast und den genauen Kilometerstand.

### Unterstützte Adapter

Tankstellen erkennt **16 Adaptermodelle** am Bluetooth-Sendename. Jede Zeile trägt eine Kompatibilitätsstufe, damit du vor dem Kauf weißt, was zu erwarten ist:

- ✅ **Getestet** — der Maintainer hat bestätigt, dass er auf echter Hardware koppelt und Live-PID-Daten streamt. Sicherste Wahl, wenn du noch keinen besitzt.
- 👤 **Nutzer-verifiziert** — mindestens ein Nutzer hat berichtet, dass er funktioniert.
- ⚠️ **Theoretisch** — der Profilname und der Bluetooth-Transport stimmen, aber noch keine Ende-zu-Ende-Verifikation. Die meisten sollten trotzdem funktionieren; wenn deiner es tut (oder nicht), [öffne ein Issue](https://github.com/fdittgen-png/tankstellen/issues), damit wir ihn hochstufen können.

| Adapter | Transport | Hinweise | Kompatibilität |
|---|---|---|---|
| vLinker FS | Classic BT | Dominantes Amazon-EU-Modell; empfohlen | ✅ Getestet |
| vLinker BM-Android | Classic BT | Classic-SPP-Geschwister des vLinker BM+ | ✅ Getestet |
| SmartOBD (BLE) | BLE | Generischer ELM327 v1.5-Klon | 👤 Nutzer-verifiziert |
| SmartOBD (Classic) | Classic BT | Gleiche Marke, Classic-SPP-Variante | 👤 Nutzer-verifiziert |
| vLinker FD / MC | BLE | Nordic-UART-FFF0-Familie | ⚠️ Theoretisch |
| OBDLink MX+ | BLE | Scantool-Premium-Adapter | ⚠️ Theoretisch |
| Carista OBD2 | BLE | Nordic-UART-FFF0-Familie | ⚠️ Theoretisch |
| Veepeak BLE+ | BLE | Nordic-UART-FFF0-Familie | ⚠️ Theoretisch |
| ieGeek Scanner | BLE | ELM327 v2.1 BLE-Klon | ⚠️ Theoretisch |
| vLinker BM+ | BLE | Reines BLE-Geschwister des vLinker BM | ⚠️ Theoretisch |
| Konnwei KW902 | Classic BT | ELM327 v1.5 Classic-Klon | ⚠️ Theoretisch |
| Vgate iCar Pro | BLE | BLE-Variante (WiFi-Variante hier nicht unterstützt) | ⚠️ Theoretisch |
| Panlong WiFi | — | Nur WiFi; enthalten, damit der Picker fehlgekoppelte Einträge kennzeichnet | ⚠️ Theoretisch |
| BAFX 34t5 | Classic BT | Legacy ELM327 v1.5, vorwiegend in den USA verkauft | ⚠️ Theoretisch |
| Generic ELM327 (BLE) | BLE | Auffangposition für unbekannte BLE-FFF0-Klone | ⚠️ Theoretisch |
| Generic ELM327 (Classic) | Classic BT | Auffangposition für unbekannte Classic-SPP-Klone | ⚠️ Theoretisch |

Falls dein Adapter nicht in der Liste steht, übernimmt ihn das generische ELM327-Profil automatisch. Die meisten ELM327 v1.5 / v2.1-Klone funktionieren; ältere oder exotische Chips brauchen evtl. eine längere Init-Verzögerung (siehe *Verbindungsprobleme* in [Fehlerbehebung](User-de-Troubleshooting-FAQ#obd2-adapter-wont-connect)).

### Einen Adapter koppeln

1. Drehe die Zündung in Stellung "An" (Motor läuft oder Schlüssel in Run).
2. Stecke den Adapter in den OBD2-Port.
3. Gehe in Tankstellen zu **Verbrauch → Trajets → Start** oder **Einstellungen → OBD2 → Koppeln**.
4. Erteile die Berechtigungen **Bluetooth-Scan** und **Bluetooth-Verbindung**, wenn gefragt (Android 12+). Auf älterem Android erteilst du stattdessen **Standort** — das ist die OS-Anforderung, keine Tracking-Wahl.
5. Warte ca. 8 Sekunden auf den Scan. Die Liste zeigt jeden kompatiblen Adapter, den sie findet.
6. Tippe deinen Adapter zum Verbinden an. Die App führt den ELM327-Init-Handshake aus (ATZ, ATE0, ATL0, ATH0, ATSP0) und bestätigt.

### Was die App liest

Sobald verbunden, kann die App abfragen:

- **Kilometerstand** — versucht Standard-PID A6, fällt auf PID 31 und herstellerspezifischen Mode 22 (VIN-basiert) zurück, falls dein Auto A6 nicht bereitstellt
- **Geschwindigkeit** (km/h), **Drehzahl**, **Motorlast %**, **Drosselklappe %**
- **Momentaner Kraftstofffluss** (L/h) — über PID 5E oder aus MAF (Luftmassenmesser) abgeleitet, falls nicht verfügbar
- **Tankfüllstand %**

---

**Siehe auch:** [Datenschutz, Profile & Sync](User-de-Privacy-Profiles-Sync) (Auto-Aufzeichnung-Einwilligung + Annäherungs-Testfläche) · [Fehlerbehebung](User-de-Troubleshooting-FAQ)
**Weiter:** [Preisverlauf & Vorhersagen →](User-de-Price-History-And-Predictions)
