# Preisverlauf & Vorhersagen

## Was die App aufzeichnet

Jedes Mal, wenn du eine Tankstelle suchst, zeichnet die App den aktuellen Preis lokal auf deinem Telefon auf. Mit der Zeit entsteht so ein **30-Tage-Preisverlauf** pro Tankstelle.

Es werden keine Preisdaten irgendwohin gesendet. Die Aufzeichnung erfolgt ausschließlich auf deinem Gerät.

**Dedup:** nur ein Eintrag pro Tankstelle pro Stunde. Wenn du dieselbe Tankstelle fünfmal in 10 Minuten suchst, bekommt der Verlauf nur einen Eintrag.

**Aufbewahrung:** Einträge älter als 30 Tage werden automatisch gelöscht.

## Verlauf ansehen

Öffne die Detailseite einer Tankstelle. Unter dem Block mit dem aktuellen Preis siehst du:

- **Stundendiagramm** — Durchschnittspreis für jede Tagesstunde, basierend auf den letzten 30 Tagen
- **Wochentagsdiagramm** — Durchschnittspreis für jeden Wochentag
- **Min / Max / Ø / Trend** — zusammenfassende Statistiken

Die **günstigste** Stunde/der günstigste Tag ist grün hervorgehoben, die teuerste rot.

## "Beste Tankzeit"-Empfehlung

Wenn die App genügend Preisänderungen gesehen hat, erscheint ein Banner wie:

> 💡 **Preise fallen typischerweise dienstags 18:00–20:00** — spare ca. 3,2 c/L

Das ist eine schlichte, ehrliche Empfehlung, basierend auf dem Muster in deinem Verlauf, keine Vorhersage der Zukunft.

## Die Lernphase

Um keinen verrauschten oder irreführenden Rat zu geben, erscheint die Empfehlung erst, wenn die App **mindestens 10 Preisdatensätze** für diese Tankstelle in den letzten 30 Tagen gesehen hat. Unterhalb dieser Schwelle bleibt das Banner versteckt.

Wie lange dauert es, bis das Banner erscheint?

- Wenn du diese Tankstelle **oft** suchst (täglich oder aus den Favoriten), rechne mit ca. 10 Tagen.
- Wenn die Tankstelle auch Teil eines **Preisalarms** ist, zeichnet die Hintergrundaufgabe alle 30–60 Minuten Preise auf — die Lernphase ist in wenigen Stunden abgeschlossen.
- Wenn die Tankstelle weder Favorit noch Alarm ist, erfolgen Aufzeichnungen nur, wenn du sie manuell suchst — kann Wochen dauern.

**Tipp:** Füge eine Tankstelle zu deinen Favoriten hinzu oder richte einen Alarm ein, um die Lernphase zu beschleunigen.

## Warum gibt es kein Banner für meinen Favoriten?

Häufigste Gründe:

1. **Noch nicht genug Verlauf** — warte, bis die Hintergrundaufgabe mehrere Durchläufe abgeschlossen hat.
2. **Preise haben sich nicht merklich verändert** — wenn der Min-Max-Abstand über 30 Tage unter 0,1 c/L liegt, wird keine Empfehlung gezeigt (es würde sich nicht lohnen, danach zu handeln).
3. **Tankstelle hat nur eine Kraftstoffart aufgezeichnet** — das Banner pro Kraftstoffart braucht mindestens 10 Proben dieses Kraftstoffs.

## Was der Algorithmus *nicht* tut

Ehrliche Offenlegung:

- Es ist **keine Prognose**. Er sagt nicht den morgigen Preis voraus; er fasst zusammen, was in den letzten 30 Tagen passiert ist.
- Er ist **nicht wetter- oder ölmarktbewusst**.
- Er nutzt **keine** Daten anderer Nutzer. Dein Telefon, dein Verlauf.

Wenn du eine echte Marktprognose willst, verfolge die Spritpreis-Nachrichten deines Landes. Die Aufgabe der App hier ist es, Muster **in deinen lokalen Daten** zu erkennen — z. B. den regionalen Montagmorgen-Aufschlag.

## Exportieren

Gehe zu **Einstellungen → Daten → Preisverlauf exportieren**, um eine CSV mit jedem Eintrag zu erhalten: Tankstelle, Kraftstoff, Preis, Zeitstempel. Die Datei wird im öffentlichen Ordner **Downloads** deines Geräts gespeichert, sodass jeder Dateimanager sie aufnehmen kann.

---

**Siehe auch:** [Tankstellen finden](User-de-Finding-Stations) · [Favoriten & Alarme](User-de-Favorites-And-Alerts)
**Weiter:** [Datenschutz, Profile & Sync →](User-de-Privacy-Profiles-Sync)
