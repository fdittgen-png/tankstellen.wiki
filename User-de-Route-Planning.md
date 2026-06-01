# Routenplanung

Finde den passenden Tankstopp für eine geplante Fahrt — nicht nur "am günstigsten in meiner Nähe", sondern "am günstigsten auf dem Weg".

## Eine Routensuche starten

Tippe auf die zentrale **Such**-Schaltfläche und stelle im Kriterien-Blatt die Quelle auf **Route**. Gib ein:

- **Start** — dein aktueller GPS-Standort oder gib eine Startstadt/Postleitzahl ein
- **Ziel** — Stadt, Postleitzahl oder Koordinaten
- **Kraftstoffart** — der Kraftstoff, den du suchst
- **Segmentlänge** — wie weit Kandidatentankstellen auseinander liegen sollen (50 bis 1000 km)
- **Suchstrategie** — siehe unten

Die Schaltfläche bleibt ausgegraut, bis sowohl Ziel als auch Kraftstoffart ausgefüllt sind; ein zweites Tippen startet dann die Suche. Die App fragt den Open-Data-Routingdienst (OSRM) ab, um eine Polylinie zu berechnen, sucht dann Kandidatentankstellen in der Nähe der Polylinie und lädt deren Preise.

## Teilergebnisse strömen ein

Eine Route kann mehrere Länder durchqueren, und eine langsame Länder-API sollte dich nicht auf die übrigen warten lassen. Die Routensuche streamt jetzt **Teilergebnisse** — sobald jedes Land antwortet, erscheinen seine Tankstellen in der Liste und ein kleines Banner zeigt, welche Quellen noch ausstehen. Du kannst auf ein günstiges Ergebnis tippen, sobald es eintrifft, ohne auf das langsamste Land warten zu müssen.

## Die Strategien

### 🏆 Beste Stopps *(Standard)*

Hebt die **3–5 günstigsten Tankstellen entlang der Route** als sortierte Chips am Anfang der Ergebnisliste hervor. Umwege werden klein gehalten, damit die Chips realistisch erreichbar sind. Das ist, was die meisten Fahrer wollen: eine kurze Auswahlliste, nach Preis sortiert, fertig zum Antippen.

### 🎯 Günstigste

Wählt die einzelne günstigste Tankstelle auf der gesamten Route.

Am besten für: lange Fahrten, bei denen du nur einmal tankst und maximale Ersparnis willst.

### ⚖️ Ausgewogen

Bewertet jeden Kandidaten anhand einer Mischung aus Preis und Nähe zur Polylinie. Eine Tankstelle 5 km abseits der Route, aber 10 c/L günstiger, kann gewinnen; eine Tankstelle 50 km abseits muss deutlich günstiger sein, um zu gewinnen.

Am besten für: Alltagsfahrten, bei denen ein kleiner Umweg akzeptabel ist.

### 📏 Gleichmäßig

Teilt die Route in gleiche Segmente und schlägt einen Stopp pro Segment vor.

Am besten für: lange Auslandsfahrten, bei denen du weißt, dass du mehrfach tankst.

## Ergebnisse

Die Ergebnisliste zeigt:

- **Entfernung vom Start** — wie weit entlang der Route jede Tankstelle liegt
- **Umweg** — wie viele zusätzliche km du gegenüber der direkten Route fährst
- **Preis**
- **Ersparnis vs. Durchschnitt** — verglichen mit dem Durchschnitt auf der Route
- **Nach rechts wischen** — die Tankstelle in deiner Navigations-App öffnen

Wechsle zu **Alle Tankstellen**, falls du jede Tankstelle entlang der Route sehen willst, nicht nur die besten Stopps. Die Karte zeigt die Polylinie und alle Pins.

## Tipps

- Setze in deinem Profil **Autobahnen vermeiden**, wenn der Router Landstraßen bevorzugen soll.
- Bei sehr langen Routen (>500 km) gib der Suche ein paar Sekunden mehr — sie tastet viele Tankstellen pro Land ab.
- Wenn der Start "Auto-GPS" ist und du offline gehst, fällt die Routensuche auf die letzten fixierten Koordinaten zurück.
- Eine Route, die 3+ Länder durchquert, wird progressiv befüllt — das Teilergebnis-Banner zeigt dir, welche APIs noch antworten.

## Gespeicherte Routen

Tippe im Ergebnisbildschirm auf **Route speichern**, um die Route für später aufzubewahren. Gespeicherte Routen erscheinen oben im Routen-Suchformular; tippe darauf, um die Suche mit frischen Preisen erneut auszuführen.

---

**Siehe auch:** [Tankstellen finden](User-de-Finding-Stations) · [Favoriten & Alarme](User-de-Favorites-And-Alerts)
**Weiter:** [EV-Laden →](User-de-EV-Charging)
