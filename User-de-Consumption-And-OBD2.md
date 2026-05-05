# Verbrauchserfassung & OBD2

Die „Smarter fahren"-Hälfte des Slogans. Jeder Liter, den du nicht verbrennst, ist gespartes Geld und vermiedenes CO₂.

## Tankprotokoll

Tippe im Tab **Verbrauch** (aktiviere ihn in **Einstellungen → Verbrauch anzeigen**) auf **➕ Tankfüllung hinzufügen**. Gib ein:

- **Datum** (automatisch = jetzt)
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
- **CO₂ pro Fahrt** (mit dem offiziellen Verbrennungsfaktor für deinen Kraftstoff)

## Öko-Score pro Tankfüllung

Ab v5.0 erhält jede Tankfüllung ein Abzeichen, das deinen **L/100 km** mit einem gleitenden Durchschnitt deiner letzten drei Tankfüllungen desselben Kraftstoffs vergleicht:

| Delta | Abzeichen | Bedeutung |
|---|---|---|
| ≥ 3 % **besser** | 🟢 Verbessernd | Du hast spürbar weniger als deine Baseline verbraucht |
| innerhalb ±3 % | ⚪ Stabil | Ungefähr wie üblich |
| ≥ 3 % **schlechter** | 🟠 Verschlechternd | Du hast mehr verbraucht — prüfe Reifendruck, Fahrstil, Kälte, Dachbox |

**Lernphase**: Das Abzeichen wird erst angezeigt, nachdem du mindestens 4 Tankfüllungen derselben Kraftstoffart hast, damit der gleitende Durchschnitt aussagekräftig ist.

## OCR-Zapfsäulen-Display

Statt zu tippen, kannst du auf die Schaltfläche **📷 Scannen** tippen und die Kamera auf das Zapfsäulen-Display richten. Die App liest die 7-Segment-Ziffern und füllt vor:

- Ausgegebene Liter
- Gesamtkosten
- Preis pro Liter
- Zapfsäulen-Nummer (falls angezeigt)

Funktioniert am besten bei ruhigem Handy, klarer Beleuchtung und horizontaler Ausrichtung. Falls ein Wert falsch aussieht, tippe zum Bearbeiten — der Scan ist eine Abkürzung, keine Sperre.

## OBD2-Adapter

Ein **OBD2-Adapter** ist ein kleines Gerät, das in den Diagnoseport deines Autos gesteckt wird (meist unter dem Armaturenbrett) und Echtzeit-Motordaten über Bluetooth bereitstellt: Drehzahl, Geschwindigkeit, Kraftstoffdurchflussrate, MAF, Motorlast und den genauen **Kilometerstand**.

### Unterstützte Adapter

Tankstellen erkennt **16 Adaptermodelle** anhand des Bluetooth-Namens. Jede Zeile trägt eine Kompatibilitätsstufe, damit du vor dem Kauf weißt, was dich erwartet:

- ✅ **Getestet** — der Maintainer hat Pairing und Live-PID-Stream auf echter Hardware bestätigt. Sicherste Wahl, wenn du noch keinen besitzt.
- 👤 **Vom Nutzer bestätigt** — mindestens ein Nutzer hat berichtet, dass das Modell funktioniert.
- ⚠️ **Theoretisch** — Profilname und Bluetooth-Transport stimmen, aber es gibt noch keine durchgängige Verifizierung. Die meisten sollten trotzdem funktionieren; wenn deiner funktioniert (oder nicht), [öffne bitte ein Issue](https://github.com/fdittgen-png/tankstellen/issues), damit wir die Stufe anheben können.

| Adapter | Transport | Hinweise | Kompatibilität |
|---|---|---|---|
| vLinker FS | Classic BT | Meistverkauftes Amazon-EU-Modell; empfohlen | ✅ Getestet |
| vLinker BM-Android | Classic BT | Classic-SPP-Pendant zum vLinker BM+ | ✅ Getestet |
| SmartOBD (BLE) | BLE | Generischer ELM327-v1.5-Klon | 👤 Vom Nutzer bestätigt |
| SmartOBD (Classic) | Classic BT | Dieselbe Marke, Classic-SPP-Variante | 👤 Vom Nutzer bestätigt |
| vLinker FD / MC | BLE | Nordic-UART-FFF0-Familie | ⚠️ Theoretisch |
| OBDLink MX+ | BLE | Scantool-Premium-Adapter | ⚠️ Theoretisch |
| Carista OBD2 | BLE | Nordic-UART-FFF0-Familie | ⚠️ Theoretisch |
| Veepeak BLE+ | BLE | Nordic-UART-FFF0-Familie | ⚠️ Theoretisch |
| ieGeek Scanner | BLE | ELM327-v2.1-BLE-Klon | ⚠️ Theoretisch |
| vLinker BM+ | BLE | BLE-only-Pendant zum vLinker BM | ⚠️ Theoretisch |
| Konnwei KW902 | Classic BT | ELM327-v1.5-Classic-Klon | ⚠️ Theoretisch |
| Vgate iCar Pro | BLE | BLE-Variante (WLAN-Variante hier nicht unterstützt) | ⚠️ Theoretisch |
| Panlong WiFi | — | Nur WLAN; enthalten, damit der Picker falsch gepaarte Einträge beschriftet | ⚠️ Theoretisch |
| BAFX 34t5 | Classic BT | Älterer ELM327 v1.5, vor allem in den USA verkauft | ⚠️ Theoretisch |
| Generischer ELM327 (BLE) | BLE | Auffangprofil für unbekannte BLE-FFF0-Klone | ⚠️ Theoretisch |
| Generischer ELM327 (Classic) | Classic BT | Auffangprofil für unbekannte Classic-SPP-Klone | ⚠️ Theoretisch |

Steht dein Adapter nicht in der Liste, übernimmt automatisch das generische ELM327-Profil. Die meisten ELM327-v1.5/v2.1-Klone funktionieren; ältere oder exotische Chips brauchen unter Umständen längere Init-Verzögerungen (siehe *Verbindungsprobleme* unten).

### Adapter koppeln

1. Drehe die Zündung auf „Ein" (Motor läuft oder Schlüssel in Fahrstellung).
2. Stecke den Adapter in den OBD2-Port.
3. Gehe in Tankstellen zu **Verbrauch → Tankfüllung hinzufügen → Kilometerstand per OBD2** (oder **Einstellungen → OBD2 → Koppeln**).
4. Erteile bei Aufforderung die Berechtigungen **Bluetooth-Scan** und **Bluetooth-Verbinden** (Android 12+). Auf älterem Android gibst du stattdessen **Standort** frei — das ist eine OS-Anforderung, keine Tracking-Entscheidung.
5. Warte ~8 Sekunden auf den Scan. Die Liste zeigt jeden gefundenen kompatiblen Adapter.
6. Tippe auf deinen Adapter, um zu verbinden. Die App führt den ELM327-Init-Handshake (ATZ, ATE0, ATL0, ATH0, ATSP0) aus und bestätigt.

### Was die App ausliest

Einmal verbunden, kann die App abfragen:

- **Kilometerstand** — versucht Standard-PID A6, fällt auf PID 31 und Hersteller-Mode 22 (VIN-basiert) zurück, wenn dein Auto A6 nicht bereitstellt
- **Geschwindigkeit** (km/h), **Drehzahl**, **Motorlast %**, **Drosselklappe %**
- **Momentaner Kraftstoffdurchfluss** (L/h) — über PID 5E oder abgeleitet aus MAF (Luftmassenmesser), falls nicht verfügbar
- **Tankfüllstand %**

### Wann zu verwenden

- **Tankfüllung protokollieren** — tippe auf **Kilometerstand auslesen**, damit du nicht aufs Armaturenbrett schauen musst
- **Fahrtaufzeichnung** *(geplant)* — eine Live-Sitzung, die Geschwindigkeit/Drehzahl/Kraftstoffdurchfluss protokolliert, um eine detaillierte Fahrtzusammenfassung zu erstellen

### Verbindungsprobleme

Wenn der Scan nichts zeigt:

- Autozündung ist aus → einschalten.
- Adapter hat keinen Strom → die blaue LED sollte dauerhaft leuchten. Erneut einstecken.
- Bluetooth auf dem Handy ist aus → einschalten.
- Alter ELM327-Klon benötigt eine längere Init-Verzögerung → 30 s warten, erneut versuchen.

Wenn der Scan den Adapter findet, aber die Verbindung mit „**Reagiert nicht**" fehlschlägt: Versuche einen anderen Tank-Port (manche Autos haben zwei) oder drehe die Zündung kurz ganz auf „Motor starten".

Weitere Lösungen siehe [Fehlerbehebung](User-de-Troubleshooting-FAQ).

---

**Weiter:** [Preishistorie & Vorhersagen →](User-de-Price-History-And-Predictions)
