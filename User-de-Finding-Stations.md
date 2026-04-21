# Tankstellen finden

Drei Suchmethoden plus die Kartenansicht.

## Suchmodi

### In der Nähe (GPS)
Nutzt deinen aktuellen Standort. Wähle:
- **Kraftstoffart** — Diesel, E5, E10, E98, LPG, CNG oder EV-Laden
- **Radius** — 1 bis 50 km
- **Sortierung** — nach Preis (Standard) oder nach Entfernung

Die Ergebnisliste zeigt Marke, Adresse, Öffnungsstatus, Aktualität („vor 2 Min.") und Preis.

### Nach Postleitzahl
Gib eine Postleitzahl im Format deines aktiven Landes ein (5 Stellen DE, 5 Stellen FR usw.). Nützlich, um Preise vor einer Reise zu prüfen.

### Nach Stadt
Gib einen Städtenamen ein. Die App verwendet OpenStreetMap Nominatim zur Geokodierung. Ergebnisse werden 24 Stunden lang zwischengespeichert.

## Filter

Tippe auf das Filtersymbol, um einzugrenzen:

- **Jetzt geöffnet** — geschlossene Tankstellen ausschließen
- **Ausstattung** — Waschstraße, Shop, Toiletten, Luft, Hochdruckreiniger (wenn von der Datenquelle gemeldet)
- **Akzeptierte Zahlungsmittel** — Apple Pay, Google Pay, kontaktlos, Marken-Apps usw.
- **Ignorierte Tankstellen** — zuvor ausgeblendete Tankstellen bleiben in allen Suchen ausgeblendet

## Aktualitätsanzeige

Jedes Ergebnis zeigt, wann der Preis zuletzt aktualisiert wurde. Farben:

- **Grün** — weniger als 5 Minuten alt
- **Gelb** — 5–30 Minuten alt
- **Orange** — bis zu einigen Stunden alt (offline oder veralteter Cache)
- **Rot umrandet** — deutlich veraltet, mehr als einen Tag alt

Wenn du veraltete Daten siehst, tippe oben auf die Aktualisieren-Schaltfläche. Die App versucht es erneut mit der Live-API.

## Kartenansicht

Wechsle zum Tab **Karte**. Jede sichtbare Tankstelle ist eine Nadel:

- **Farbe** spiegelt den Preis relativ zum sichtbaren Bereich wider (grün = günstig, rot = teuer)
- **Cluster-Marker** erscheinen beim Herauszoomen; tippe, um hineinzuzoomen
- **Tippe auf eine Nadel**, um eine kompakte Infokarte mit Preis und Aktionsschaltfläche zu sehen

Drücke lange auf die Karte, um eine eigene Markierung zu setzen und von dort aus zu suchen.

Die Karte verwendet OpenStreetMap — kostenlos, ohne Google-Abhängigkeit, vollständig datenschutzfreundlich.

## Wisch-Aktionen auf Ergebniskarten

Auf jeder Tankstellen-Karte in der Liste:

- **Nach rechts wischen** — öffnen in deiner Standard-Navigations-App (Google Maps, Waze, OsmAnd, Organic Maps)
- **Nach links wischen** — Tankstelle aus Ergebnissen ausblenden (du kannst sie über **Einstellungen → Ignorierte Tankstellen** wieder einblenden)

## Tankstellen-Detail

Tippe auf eine Tankstelle, um zu sehen:

- Vollständige Adresse + Öffnungszeiten
- Alle Kraftstoffarten + Preise (wenn gemeldet)
- Akzeptierte Zahlungsmittel (und eine Abkürzung zum Starten der Zahlungs-App)
- Akzeptierte Marken-Treueprogramme
- Preishistorie (letzte 30 Tage, sofern dein Handy welche aufgezeichnet hat)
- Empfehlung „Bester Tankzeitpunkt" (nach der Lernphase — siehe [Preishistorie](User-de-Price-History-And-Predictions))
- Tankstelle bewerten (★ 1–5) — privat, privat-mit-Sync oder geteilt
- Zu Favoriten hinzufügen
- Preis-Alarm setzen

---

**Weiter:** [Favoriten & Preis-Alarme →](User-de-Favorites-And-Alerts)
