# Favoriten & Preis-Alarme

## Favoriten

Markiere jede Tankstelle als Favorit, indem du auf das ★-Symbol auf dem Tankstellen-Detail-Bildschirm oder auf einer Suchergebnis-Karte tippst.

Der Tab **Favoriten** zeigt all deine gespeicherten Tankstellen mit Live-Preisen. Preise werden automatisch aktualisiert, wenn du den Tab öffnest (unter Beachtung des 5-Minuten-API-Caches).

### Was gespeichert wird
Jeder Favorit speichert die Tankstellen-ID, ihre vollständigen Daten (Adresse, Ausstattung, akzeptierte Zahlungsmittel usw.) und die neuesten Preise. So funktionieren Favoriten auch **offline** — die zuletzt bekannten Preise werden selbst ohne Netzwerkverbindung angezeigt.

### Sortierung
- Nach Preis (günstigste zuerst, Standard)
- Nach Entfernung zu dir
- Alphabetisch

### Wisch-Aktionen

Auf einer Favoriten-Karte:

- **Nach rechts wischen** — in deiner Navigations-App öffnen
- **Nach links wischen** — aus Favoriten entfernen (mit Rückgängig-Snackbar)

### Geräteübergreifende Synchronisation

Wenn du **TankSync** aktivierst (siehe [Datenschutz, Profile & Sync](User-de-Privacy-Profiles-Sync)), werden deine Favoriten zwischen Geräten gespiegelt. Die Synchronisation ist local-first: deine lokalen Änderungen gewinnen bei Konflikten immer.

## Preis-Alarme

Ein Alarm ist eine Regel wie „Benachrichtige mich, wenn E10 an Tankstelle X unter 1,65 €/L fällt". Du kannst einen von jeder Tankstellen-Detail-Seite aus erstellen.

### Einen Alarm erstellen

1. Tippe auf **Alarm setzen** im Tankstellen-Detail.
2. Wähle die **Kraftstoffart**.
3. Setze den **Schwellenwert**-Preis.
4. Optional: **Aktiv zwischen** bestimmten Uhrzeiten (z. B. nur werktags 7–9).
5. Speichern.

### Wie Alarme geprüft werden

Die App führt eine Hintergrundaufgabe aus:

- Alle **30 Minuten**, wenn dein Handy lädt
- Alle **1 Stunde** sonst
- Nur wenn das Handy eine Netzwerkverbindung hat

Die Hintergrundaufgabe ruft Live-Preise für alle Tankstellen ab, für die du Alarme hast, vergleicht jeden mit dem Schwellenwert, und wenn ein Preis darunter fällt, löst sie eine **lokale Benachrichtigung** aus. Tippe auf die Benachrichtigung, um zum Tankstellen-Detail zu springen.

### Akkuverbrauch

Die Prüfung verbraucht ein paar KB Netzwerkverkehr, läuft in einem OS-gesteuerten Hintergrund-Slot und respektiert den Doze-Modus. Erwarteter Akkuverbrauch ist vernachlässigbar (< 0,5 % pro Tag).

### Keine Alarme mehr erhalten

Öffne **Einstellungen → Alarme** oder wische die Alarm-Karte nach links, um sie zu löschen. Du kannst einen Alarm auch pausieren (umschalten), ohne ihn zu löschen.

### Hinweise & Tipps

- **Alarme nutzen kein GPS** — nur die zwischengespeicherten Koordinaten der Tankstelle.
- Schwellenwerte gelten pro **Kraftstoffart**. Eine einzelne Tankstelle kann mehrere Alarme haben (einen für E10, einen weiteren für Diesel).
- Wenn du Benachrichtigungen auf Systemebene deaktiviert hast, greift der In-App-Schalter nicht. Reaktiviere sie in **Android-Einstellungen → Apps → Tankstellen → Benachrichtigungen**.

---

**Weiter:** [Routenplanung →](User-de-Route-Planning)
