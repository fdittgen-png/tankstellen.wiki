# Tankstellen finden

## Der zentrale Such-FAB

Jeder Tab in der unteren Navigationsleiste umschließt einen großen **Such-FAB** in der Mitte. Er ist der einzige Trefferpunkt zum Finden von Tankstellen in der gesamten App:

- **Aus jedem Tab** → öffnet den Suchbereich.
- **In den Suchergebnissen oder der Kartenansicht** → öffnet das **Kriterien**-Blatt (Kraftstoffart, Radius, Quelle, Routenmodus).
- **Innerhalb des Kriterien-Blatts** → ein zweites Tippen **startet** die Suche.

Die Schaltfläche ist kontextsensitiv: Symbol und Tooltip ändern sich passend zu dem, was sie tun wird, und im Routenmodus ist sie ausgegraut, bis du ein Ziel eingegeben hast. Die alten Inline-Schaltflächen "In der Nähe suchen" und "Entlang der Route suchen" sind verschwunden — der FAB beherrscht alles.

## Suchmodi

Im Kriterien-Blatt legst du fest, wie die App nach Tankstellen sucht:

### In der Nähe (GPS)
Nutzt deinen aktuellen Standort. Wähle:
- **Kraftstoffart** — Diesel, E5, E10, Super 98, LPG, CNG oder EV-Laden (die Liste passt sich deinem Land an)
- **Radius** — 1 bis 50 km
- **Sortierung** — nach Preis (Standard) oder nach Entfernung

Die Ergebnisliste zeigt Marke, Adresse, Öffnungsstatus, Aktualität ("vor 2 Min.") und Preis.

### Nach Postleitzahl
Gib eine Postleitzahl im Format deines aktiven Landes ein (5-stellig DE, 5-stellig FR, 4-stellig AT usw.). Nützlich, um Preise vor einer Fahrt zu prüfen.

### Nach Stadt
Tippe einen Stadtnamen ein. Die App nutzt OpenStreetMap Nominatim zur Geokodierung. Ergebnisse werden 24 Stunden zwischengespeichert.

### Entlang einer Route
Stelle die Quelle auf **Route** und gib ein Ziel ein — siehe [Routenplanung](User-de-Route-Planning) für den vollständigen Ablauf inklusive Modus "Beste Stopps".

## Filter

Tippe im Kriterien-Blatt auf die Filterzeile, um einzugrenzen:

- **Jetzt geöffnet** — geschlossene Tankstellen ausschließen
- **Ausstattung** — Waschanlage, Shop, Toiletten, Luft, Jet-Wash (sofern von der Datenquelle gemeldet)
- **Akzeptierte Zahlungsmittel** — Apple Pay, Google Pay, kontaktlos, Marken-Apps usw.
- **Ignorierte Tankstellen** — zuvor ausgeblendete Tankstellen bleiben über alle Suchen hinweg ausgeblendet

## Aktualitätsanzeige

Jedes Ergebnis zeigt, wann der Preis zuletzt aktualisiert wurde. Farben:

- **Grün** — jünger als 5 Minuten
- **Gelb** — 5–30 Minuten alt
- **Orange** — bis zu wenige Stunden alt (offline oder veralteter Cache)
- **Rot umrandet** — deutlich veraltet, älter als ein Tag

Wenn du veraltete Daten siehst, tippe oben auf die Aktualisieren-Schaltfläche. Die App versucht die Live-API erneut.

## Kartenansicht

Wechsle in den Tab **Karte**. Jede Tankstelle im Sichtbereich ist ein Pin:

- **Farbe** spiegelt den Preis relativ zum sichtbaren Bereich wider (grün = günstig, rot = teuer)
- **Cluster-Marker** erscheinen beim Herauszoomen; tippe zum Hineinzoomen
- **Tippe auf einen Pin**, um eine kompakte Infokarte mit Preis und Aktionsschaltfläche zu sehen

Halte die Karte lang gedrückt, um einen eigenen Marker abzusetzen und von dort aus zu suchen.

Die Karte verwendet OpenStreetMap — kostenlos, ohne Google-Abhängigkeit, vollständig privatsphärenfreundlich.

## Wischaktionen auf Ergebniskarten

Auf jeder Tankstellenkarte in der Liste:

- **Nach rechts wischen** — in deiner Standard-Navigations-App öffnen (Google Maps, Waze, OsmAnd, Organic Maps)
- **Nach links wischen** — Tankstelle aus den Ergebnissen ausblenden (kann über **Einstellungen → Ignorierte Tankstellen** wieder eingeblendet werden)

## Tankstellen-Detail

Tippe auf eine Tankstelle, um zu sehen:

- Eine prominente **Markenüberschrift** ganz oben — fällt über Marke → Name → Straße zurück, sodass ein Intermarché mit leerem Markenfeld trotzdem "Intermarché" groß anzeigt statt der Straßenadresse.
- Vollständige Adresse + Öffnungszeiten
- Alle Kraftstoffarten + Preise (sofern gemeldet) in einem eigenen Preisbereich
- Akzeptierte Zahlungsmittel (und eine Abkürzung zum Start der Zahlungs-App)
- Akzeptierte Markentreueprogramme
- Preisverlauf (letzte 30 Tage, sofern dein Telefon welche aufgezeichnet hat)
- "Beste Tankzeit"-Empfehlung (nach der Lernphase — siehe [Preisverlauf](User-de-Price-History-And-Predictions))
- Tankstelle bewerten (★ 1–5) — privat, privat-mit-Sync oder geteilt
- Zu Favoriten hinzufügen
- Preisalarm einrichten

Die obere AppBar ist bewusst minimal — Zurück-Pfeil + Aktionen. Tankstellenname und Günstigster-Preis-Chip waren früher dort, doppelten aber die Markenüberschrift im Inhalt, also sind sie weg. Auch keine Fly-In-Animation mehr; die Seite landet sauber.

## Home-Screen-Widget

Füge das Tankstellen-Widget zu deinem Android-Startbildschirm hinzu, um Preise auf einen Blick zu sehen, ohne die App zu öffnen.

- Das Widget zeigt deinen günstigsten Favoriten (oder die nächstgelegene Tankstelle) und den aktuellen Preis.
- Tippe auf das Widget — öffnet das Tankstellen-Detail direkt. Die Route ist korrekt, egal ob die App per Kaltstart geöffnet wird oder bereits warm im Speicher liegt.
- Tippe auf das **Aktualisieren-Symbol** — lädt Live-Preise im Hintergrund neu, ganz ohne die App zu öffnen.
- Hintergrundpreise werden automatisch alle 30 Min. (beim Laden) bzw. 1 Std. (sonst) aktualisiert, unter Berücksichtigung von Doze.

Falls das Widget veraltete Daten zeigt und das Aktualisieren-Symbol nicht hilft, siehe [Fehlerbehebung](User-de-Troubleshooting-FAQ#home-screen-widget-doesnt-update).

---

**Siehe auch:** [Favoriten & Alarme](User-de-Favorites-And-Alerts) · [Routenplanung](User-de-Route-Planning)
**Weiter:** [Favoriten & Alarme →](User-de-Favorites-And-Alerts)
