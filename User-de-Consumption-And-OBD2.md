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

Tankstellen erkennt diese Adapter automatisch:

- **vLinker FS** (Bluetooth Classic SPP) — empfohlen, günstig, zuverlässig
- **vLinker FD/MC** (BLE)
- **OBDLink MX+** (BLE, der Goldstandard, teurer)
- **Carista OBD2** (BLE)
- **Veepeak BLE+**
- **Generischer ELM327** (BLE oder Classic) — günstige Klone

Jeder ELM327-kompatible Adapter sollte funktionieren; spezifische Modelle werden automatisch erkannt, damit die App die richtigen Init-Verzögerungen anwenden kann.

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
