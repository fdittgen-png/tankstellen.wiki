# EV-Laden

Tankstellen ist nicht nur für Kraftstoff — es integriert weltweit Daten zu Ladestationen über [OpenChargeMap](https://openchargemap.org).

## EV aktivieren

Öffne **Einstellungen → Fahrzeuge** und erstelle ein EV-Fahrzeugprofil oder aktiviere den Schalter **EV auf Karte anzeigen** im Karten-Overlay.

Ein EV-Fahrzeugprofil hat:

- **Batteriekapazität** (kWh)
- **Max. AC-Ladeleistung** (kW)
- **Max. DC-Ladeleistung** (kW)
- **Unterstützte Stecker** — Typ 2, CCS, CHAdeMO, Tesla, Schuko, Typ 1, 3-polig

Bei der Suche filtert die App die Stationen auf diejenigen, die mit den Steckern deines Fahrzeugs kompatibel sind.

## OpenChargeMap-API-Key *(optional)*

OpenChargeMap funktioniert ohne Key mit einem niedrigen Rate-Limit. Für schnellere Ergebnisse hol dir einen kostenlosen Key:

- Erstelle ein Konto auf [openchargemap.org](https://openchargemap.org).
- **My Profile → My Apps → New API key**.
- In **Einstellungen → API-Keys → OpenChargeMap** einfügen.

Der Key wird sicher auf dem Gerät gespeichert (gleicher Tresor wie der Deutschland-Key).

## Suche

Wähle im Haupt-Tab **Suche** die Kraftstoffart **EV**. Du kannst außerdem verwenden:

- **Radius-Suche** — wie bei Kraftstoff, gibt aber Ladestationen zurück
- **Filter**: Steckertypen, minimale kW, nur aktuell verfügbare Stationen (Echtzeit-Status, wenn gemeldet)

EV-Stationen erscheinen als blaue Nadeln auf der Karte. Die Farbintensität spiegelt die Ladeleistung wider (hellblau = AC langsam, dunkelblau = DC schnell).

## Stationsdetails (EV)

Eine EV-Stations-Detailseite zeigt:

- **Stecker** — Typ, Anzahl, maximale Leistung pro Stecker
- **Tarif** — Preis pro kWh, sofern bekannt (nicht alle Betreiber veröffentlichen diesen)
- **Netzwerk** — z. B. Ionity, Fastned, Tesla
- **Verfügbarkeitsstatus** — in Echtzeit, wenn gemeldet
- **Ausstattung** — Essen, Toiletten, Einkauf
- **Öffnungszeiten** — 24/7 oder betreiberspezifisch
- **Bewertungen** — von OpenChargeMap-Nutzern

## Favoriten & Alarme

EV-Stationen können genauso wie Tankstellen favorisiert werden. Preis-Alarme sind beim Laden weniger nützlich, weil die meisten Betreiber feste Pauschaltarife pro kWh verwenden — aber Alarme zur Stecker-Verfügbarkeit stehen auf der Roadmap.

## Grenzüberschreitend

Frühere Versionen haben Stationen außerhalb deines „aktiven Landes" stillschweigend ausgefiltert. Das wurde bewusst entfernt — wenn du von Deutschland nach Frankreich fährst, siehst du die Ladeinfrastruktur beider Länder auf derselben Karte.

---

**Weiter:** [Verbrauch & OBD2 →](User-de-Consumption-And-OBD2)
