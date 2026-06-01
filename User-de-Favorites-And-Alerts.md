# Favoriten & Preisalarme

Der Tab **Favoriten** (das ⭐ links in der unteren Leiste) ist deine engere Auswahl — die Tankstellen, die du wirklich nutzt, plus die Alarme, die sie für dich überwachen.

## Favoriten

Markiere jede beliebige Tankstelle als Favorit, indem du den ★ auf einer Ergebniskarte oder auf der Detailseite der Tankstelle antippst.

Der Tab **Favoriten** zeigt alle deine gespeicherten Tankstellen mit ihren neuesten Preisen. Die Preise aktualisieren sich beim Öffnen des Tabs.

### EV-Ladepunkte in den Favoriten

Du kannst auch Ladepunkte als Favorit speichern, und die Karte zeigt auf einen Blick, was ein EV-Fahrer braucht:

- die **Leistung** jedes Anschlusses (kW),
- wie viele **gerade verfügbar** sind (z. B. "2 / 4 verfügbar"),
- und die **Steckertypen** (CCS, Typ 2, CHAdeMO …).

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

Ein Preisalarm sorgt dafür, dass dein Telefon dich anpingt, wenn Sprit günstig wird — so verpasst du nie einen guten Tag an der Zapfsäule. Es gibt zwei Arten.

![Preisalarme — ein Einzel-Tankstellen-Alarm mit Ein/Aus-Schalter](screenshots/price-alerts.png)

### Einzel-Tankstellen-Alarm

Eine Regel wie "pinge mich an, wenn E10 an dieser Tankstelle unter 1,65 €/L fällt". Erstelle einen aus jeder Tankstellen-Detailseite:

1. Tippe im Tankstellen-Detail auf **Alarm einrichten**.
2. Wähle die **Kraftstoffart**.
3. Lege deinen **Zielpreis** fest.
4. Optional auf bestimmte **Uhrzeiten** begrenzen (z. B. nur werktags morgens).
5. Speichern.

### Umkreis-Alarm ("irgendwo in meiner Nähe")

Keine Lust, eine Tankstelle auszuwählen? Ein **Umkreis-Alarm** überwacht *jede* Tankstelle innerhalb einer Distanz um einen von dir gewählten Punkt (dein Zuhause, dein Büro) und pingt dich an, sobald eine davon deinen Zielpreis für eine Kraftstoffart unterbietet. Ideal für "sag mir Bescheid, wenn Diesel irgendwo im Umkreis von 5 km um mein Zuhause unter 1,60 € fällt".

### Alarm-Statistik

Der Alarm-Bildschirm zeigt außerdem eine kleine **Statistik** — wie oft deine Alarme ausgelöst haben, den niedrigsten gefangenen Preis und wie viel du hättest sparen können — damit du siehst, dass sich die Funktion lohnt.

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
- Wenn du Benachrichtigungen auf Systemebene deaktiviert hast, löst der In-App-Schalter nichts aus. Wieder aktivieren unter **Android-Einstellungen → Apps → Sparkilo → Benachrichtigungen**.

---

**Siehe auch:** [Tankstellen finden](User-de-Finding-Stations) · [Preisverlauf & Vorhersagen](User-de-Price-History-And-Predictions)
**Weiter:** [Routenplanung →](User-de-Route-Planning)
