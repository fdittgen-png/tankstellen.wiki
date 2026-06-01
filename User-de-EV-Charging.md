# EV-Laden

Sparkilo ist nicht nur für Kraftstoff — es integriert weltweit EV-Ladestationen-Daten über [OpenChargeMap](https://openchargemap.org).

## EV aktivieren

Öffne **Einstellungen → Fahrzeuge** und erstelle ein EV-Fahrzeugprofil oder lege den Schalter **EV auf Karte anzeigen** im Karten-Overlay um.

Ein EV-Fahrzeugprofil hat:

- **Batteriekapazität** (kWh)
- **Maximale AC-Ladeleistung** (kW)
- **Maximale DC-Ladeleistung** (kW)
- **Unterstützte Stecker** — Type 2, CCS, CHAdeMO, Tesla, Schuko, Type 1, Schuko 3-polig

Bei der Suche filtert die App Stationen auf jene, die mit den Steckern deines Fahrzeugs kompatibel sind.

## OpenChargeMap-API-Key *(optional)*

OpenChargeMap funktioniert ohne Key mit einer langsamen Ratenbegrenzung. Für flottere Ergebnisse hol dir einen kostenlosen Key:

- Erstelle ein Konto unter [openchargemap.org](https://openchargemap.org).
- **My Profile → My Apps → New API key**.
- Füge ihn in **Einstellungen → API-Keys → OpenChargeMap** ein.

Der Key wird sicher auf dem Gerät gespeichert (gleicher Tresor wie der Deutschland-Key).

## Suchen

Tippe auf die zentrale **Such**-Schaltfläche, wähle im Kriterien-Blatt die Kraftstoffart **EV** und starte die Suche. Du kannst außerdem nutzen:

- **Radius-Suche** — wie für Kraftstoff, liefert aber Ladestationen
- **Filter**: Steckertypen, Mindest-kW, nur aktuell verfügbare Stationen (Echtzeit-Status, sofern gemeldet)

EV-Stationen erscheinen auf der Karte als blaue Pins. Die Farbintensität spiegelt die Ladeleistung wider (hellblau = AC langsam, dunkelblau = DC schnell).

## Stations-Detail (EV)

Eine EV-Stations-Detailseite zeigt:

- **Stecker** — Typ, Anzahl, maximale Leistung pro Stecker
- **Tarif** — Preis pro kWh, sofern bekannt (nicht alle Betreiber veröffentlichen)
- **Netzwerk** — z. B. Ionity, Fastned, Tesla
- **Verfügbarkeitsstatus** — Echtzeit, sofern gemeldet
- **Ausstattung** — Essen, Sanitäreinrichtungen, Einkaufen
- **Öffnungszeiten** — 24/7 oder vom Betreiber angegeben
- **Bewertungen** — von OpenChargeMap-Nutzern

## Favoriten & Alarme

EV-Stationen lassen sich genau wie Tankstellen favorisieren. Auf Querformat-Telefonen und Tablets werden die Favoritenliste und der Alarme-Bereich **nebeneinander** dargestellt (siehe [Favoriten & Alarme](User-de-Favorites-And-Alerts)). Preisalarme sind beim Laden weniger nützlich, weil die meisten Betreiber pauschale kWh-Tarife verwenden — aber Stecker-Verfügbarkeitsalarme stehen auf der Roadmap.

## Grenzüberschreitend

Frühere Versionen filterten Stationen außerhalb deines "aktiven Landes" stillschweigend heraus. Das wurde bewusst entfernt — wenn du von Deutschland nach Frankreich fährst, siehst du die Ladeinfrastruktur beider Länder auf derselben Karte. Mit 17 unterstützten Ländern und der weltweiten Abdeckung von OpenChargeMap funktionieren grenzüberschreitende Roadtrips sofort.

---

**Siehe auch:** [Tankstellen finden](User-de-Finding-Stations) · [Routenplanung](User-de-Route-Planning)
**Weiter:** [Verbrauch & OBD2 →](User-de-Consumption-And-OBD2)
