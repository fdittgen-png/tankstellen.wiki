# Preishistorie & Vorhersagen

## Was die App aufzeichnet

Jedes Mal, wenn du eine Tankstelle suchst, zeichnet die App den aktuellen Preis lokal auf deinem Handy auf. Mit der Zeit entsteht so eine **30-Tage-Preishistorie** pro Tankstelle.

Es werden keine Preisdaten irgendwohin gesendet. Die Aufzeichnung geschieht nur auf deinem Gerät.

**Dedup:** nur ein Eintrag pro Tankstelle pro Stunde. Wenn du dieselbe Tankstelle fünfmal in 10 Minuten suchst, erhält die Historie nur einen Eintrag.

**Aufbewahrung:** Einträge, die älter als 30 Tage sind, werden automatisch gelöscht.

## Historie ansehen

Öffne eine Tankstellen-Detailseite. Unter dem Block mit dem aktuellen Preis siehst du:

- **Stundendiagramm** — Durchschnittspreis pro Tagesstunde, basierend auf den letzten 30 Tagen
- **Wochentagsdiagramm** — Durchschnittspreis pro Wochentag
- **Min / Max / Ø / Trend** — zusammenfassende Statistiken

Die **günstigste** Stunde/der günstigste Tag ist grün hervorgehoben, die teuerste/der teuerste rot.

## Empfehlung „Bester Tankzeitpunkt"

Wenn die App genug Preisänderungen gesehen hat, wird ein Banner wie dieses angezeigt:

> 💡 **Preise fallen typischerweise Dienstag 18:00–20:00** — ~3,2 Ct/L sparen

Dies ist eine einfache, ehrliche Empfehlung basierend auf dem Muster in deiner Historie, keine Vorhersage der Zukunft.

## Die Lernphase

Um verrauschte oder irreführende Ratschläge zu vermeiden, erscheint die Empfehlung erst, nachdem die App **mindestens 10 Preiseinträge** für diese Tankstelle in den letzten 30 Tagen gesehen hat. Unterhalb dieser Schwelle bleibt das Banner verborgen.

Wie lange dauert es, bis das Banner erscheint?

- Wenn du diese Tankstelle **oft** suchst (täglich oder aus den Favoriten), rechne mit ~10 Tagen.
- Wenn die Tankstelle auch Teil eines **Preis-Alarms** ist, zeichnet die Hintergrundaufgabe alle 30–60 Minuten Preise auf — die Lernphase ist in wenigen Stunden abgeschlossen.
- Wenn die Tankstelle weder Favorit noch Alarm ist, geschehen Aufzeichnungen nur, wenn du sie manuell suchst — das kann Wochen dauern.

**Tipp:** Füge eine Tankstelle zu deinen Favoriten hinzu oder setze einen Alarm, um die Lernphase zu beschleunigen.

## Warum erscheint kein Banner für meinen Favoriten?

Häufigste Gründe:

1. **Noch nicht genug Historie** — warte, bis die Hintergrundaufgabe mehrere Durchläufe abgeschlossen hat.
2. **Preise haben nicht sinnvoll variiert** — wenn der Abstand zwischen Maximum und Minimum über 30 Tage unter 0,1 Ct/L liegt, wird keine Empfehlung angezeigt (es wäre den Aufwand nicht wert).
3. **Tankstelle hat nur eine Kraftstoffart aufgezeichnet** — das Banner pro Kraftstoffart benötigt mindestens 10 Proben dieses Kraftstoffs.

## Was der Algorithmus *nicht* tut

Ehrliche Offenlegung:

- Es ist **keine Prognose**. Er sagt nicht den morgigen Preis voraus; er fasst zusammen, was in den letzten 30 Tagen passiert ist.
- Er ist **nicht wetter- oder ölmarktbewusst**.
- Er nutzt **keine** Daten anderer Nutzer. Dein Handy, deine Historie.

Wenn du eine echte Marktprognose willst, folge den Kraftstoffpreis-Nachrichten deines Landes. Die Aufgabe der App hier ist es, Muster **in deinen lokalen Daten** zu erkennen — z. B. den Montagmorgen-Aufschlag in deiner Region.

## Exportieren

Gehe zu **Einstellungen → Daten → Preishistorie exportieren**, um eine CSV aller Einträge zu erhalten: Tankstelle, Kraftstoff, Preis, Zeitstempel. Nützlich, wenn du deine eigene Analyse aufbauen möchtest.

---

**Weiter:** [Datenschutz, Profile & Sync →](User-de-Privacy-Profiles-Sync)
