# Routenplanung

Finde den richtigen Tankstopp für eine geplante Reise — nicht nur „am günstigsten in der Nähe", sondern „am günstigsten unterwegs".

## Routensuche starten

Wähle im Tab **Suche** den Eintrag **Route**. Gib ein:

- **Start** — dein aktueller GPS-Standort oder gib eine Startstadt/-postleitzahl ein
- **Ziel** — Stadt, Postleitzahl oder Koordinaten
- **Kraftstoffart** — der Kraftstoff, den du suchst
- **Segmentlänge** — wie weit die Kandidaten-Tankstellen auseinander liegen sollen (50 bis 1000 km)
- **Suchstrategie** — siehe unten

Die App fragt den Open-Data-Routing-Dienst (OSRM) ab, um eine Polylinie zu berechnen, sampelt dann Kandidaten-Tankstellen in der Nähe der Polylinie und ruft deren Preise ab.

## Die drei Strategien

### 🎯 Günstigste

Wählt die einzelne Tankstelle mit dem niedrigsten Preis auf der gesamten Route.

Am besten für: lange Fahrten, bei denen du nur einmal tankst und maximale Ersparnis möchtest.

### ⚖️ Ausgewogen *(Standard)*

Bewertet jeden Kandidaten anhand einer Mischung aus Preis und Nähe zur Polylinie. Eine Tankstelle 5 km abseits, aber 10 Ct/L günstiger, kann gewinnen; eine Tankstelle 50 km abseits muss deutlich günstiger sein, um zu gewinnen.

Am besten für: die meisten Alltagsfahrten, bei denen ein kleiner Umweg akzeptabel ist.

### 📏 Gleichmäßig

Teilt die Route in gleiche Segmente auf und schlägt einen Stopp pro Segment vor.

Am besten für: grenzüberschreitende Langstrecken, bei denen du weißt, dass du mehrmals tankst.

## Ergebnisse

Die Ergebnisliste zeigt:

- **Entfernung vom Start** — wie weit entlang der Route jede Tankstelle liegt
- **Umweg** — wie viele zusätzliche km du gegenüber der direkten Route hinzufügst
- **Preis**
- **Ersparnis ggü. Durchschnitt** — verglichen mit dem Durchschnitt auf der Route
- **Nach rechts wischen** — Tankstelle in deiner Navigations-App öffnen

Wechsle zu **Alle Tankstellen**, wenn du jede Tankstelle entlang der Route sehen möchtest, nicht nur die besten Stopps. Die Karte zeigt die Polylinie und alle Nadeln.

## Tipps

- Setze **Autobahnen vermeiden** in deinem Profil, wenn der Router Nebenstraßen bevorzugen soll.
- Gib bei sehr langen Routen (>500 km) der Suche ein paar zusätzliche Sekunden — sie sampelt viele Tankstellen.
- Wenn der Start „Auto-GPS" ist und du offline gehst, fällt die Routensuche auf die zuletzt fixierten Koordinaten zurück.

## Gespeicherte Routen

Tippe auf **Route speichern** auf dem Ergebnisbildschirm, um die Route für später zu behalten. Gespeicherte Routen erscheinen oben im Routensuch-Formular; tippe, um die Suche mit frischen Preisen erneut auszuführen.

---

**Weiter:** [EV-Laden →](User-de-EV-Charging)
