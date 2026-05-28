# Favoriten & Preisalarme

## Favoriten

Markiere jede beliebige Tankstelle als Favorit, indem du das ★-Symbol im Tankstellen-Detailbildschirm oder auf einer Suchergebniskarte antippst.

Der Tab **Favoriten** zeigt alle deine gespeicherten Tankstellen mit Live-Preisen. Die Preise aktualisieren sich automatisch beim Öffnen des Tabs (unter Berücksichtigung des 5-Minuten-API-Caches).

### Was gespeichert wird
Jeder Favorit speichert die Tankstellen-ID, ihre vollständigen Daten (Adresse, Ausstattung, akzeptierte Zahlungsmittel usw.) und die neuesten Preise. So funktionieren Favoriten **offline** — die zuletzt bekannten Preise werden auch ohne Netzwerkverbindung angezeigt.

### Sortierung
- Nach Preis (günstigste zuerst, Standard)
- Nach Entfernung von dir
- Alphabetisch

### Wischaktionen

Auf einer Favoritenkarte:

- **Nach rechts wischen** — in deiner Navigations-App öffnen
- **Nach links wischen** — aus Favoriten entfernen (mit Rückgängig-Snackbar)

### Querformat- & Tablet-Splitlayout

Auf Hochformat-Telefonen liegen Favoriten und Preisalarme hinter einem Tab-Umschalter oben am Bildschirm. Auf **Querformat-Telefonen** und auf **jedem Gerät breiter als 600 dp** (die meisten Tablets) werden die beiden Bereiche **nebeneinander** mit einer vertikalen Trennlinie gerendert — Favoriten links, Alarme rechts. Kein Tab-Wechsel nötig.

Dies gilt sowohl für Tankstellen- als auch für EV-Lade-Favoriten; der rechte Bereich bleibt in beiden Fällen die Alarmliste.

### Geräteübergreifende Synchronisation

Wenn du **TankSync** aktivierst (siehe [Datenschutz, Profile & Sync](User-de-Privacy-Profiles-Sync)), werden deine Favoriten zwischen Geräten gespiegelt. Die Sync ist local-first: Bei Konflikten gewinnen deine lokalen Änderungen immer. TankSync ist **Opt-in**; nichts wird hochgeladen, bis du den Schalter umlegst.

## Preisalarme

Ein Alarm ist eine Regel wie "benachrichtige mich, wenn E10 an Tankstelle X unter 1,65 €/L fällt". Du kannst einen Alarm aus jeder Tankstellen-Detailseite erstellen.

### Alarm erstellen

1. Tippe im Tankstellen-Detail auf **Alarm einrichten**.
2. Wähle **Kraftstoffart**.
3. Lege den **Schwellenpreis** fest.
4. Optional: **aktiv zwischen** Uhrzeiten (z. B. nur werktags 7–9).
5. Speichern.

### Wie Alarme geprüft werden

Die App führt eine Hintergrundaufgabe aus:

- Alle **30 Minuten**, wenn dein Telefon lädt
- Alle **1 Stunde** sonst
- Nur wenn das Telefon eine Netzwerkverbindung hat

Die Hintergrundaufgabe lädt Live-Preise für alle Tankstellen, für die du Alarme hast, vergleicht jeden mit dem Schwellenwert, und falls einer darunter fällt, wird eine **lokale Benachrichtigung** ausgelöst. Tippe auf die Benachrichtigung, um zum Tankstellen-Detail zu springen.

### Akku-Auswirkung

Die Prüfung verursacht einige KB Netzwerkverkehr, läuft in einem vom Betriebssystem verwalteten Hintergrundslot und respektiert den Doze-Modus. Die erwartete Akkulast ist vernachlässigbar (< 0,5 % pro Tag).

### Alarme abstellen

Öffne **Einstellungen → Alarme** oder wische auf der Alarmkarte nach links, um sie zu löschen. Du kannst einen Alarm auch pausieren (Schalter), ohne ihn zu löschen.

### Hinweise & Tipps

- **Alarme nutzen kein GPS** — nur die zwischengespeicherten Koordinaten der Tankstelle.
- Schwellenwerte gelten pro **Kraftstoffart**. Eine einzelne Tankstelle kann mehrere Alarme haben (einer für E10, ein anderer für Diesel).
- Wenn du Benachrichtigungen auf Systemebene deaktiviert hast, löst der In-App-Schalter nichts aus. Wieder aktivieren unter **Android-Einstellungen → Apps → Tankstellen → Benachrichtigungen**.

---

**Siehe auch:** [Tankstellen finden](User-de-Finding-Stations) · [Preisverlauf & Vorhersagen](User-de-Price-History-And-Predictions)
**Weiter:** [Routenplanung →](User-de-Route-Planning)
