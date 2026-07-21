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

## OpenChargeMap

Alle EV-Ladedaten in Sparkilo stammen von [OpenChargeMap](https://openchargemap.org) (OCM) — dem weltweit größten offenen, von der Community gepflegten Verzeichnis von Ladestationen.

### Wie Sparkilo OCM nutzt

Sparkilo fragt die OCM-POI-API live für den Bereich ab, den du gerade betrachtest:

- **Karten-Overlay** — mit aktiviertem **EV auf Karte anzeigen** werden Ladesäulen rund um die Kartenmitte geladen und als blaue Pins gezeichnet.
- **EV-Suche** — die Auswahl des Typs **EV** im Kriterien-Sheet startet eine Umkreissuche gegen OpenChargeMap.

Geladene Stationen werden auf dem Gerät gecacht, die letzten Ergebnisse bleiben also offline sichtbar. Ist OpenChargeMap nicht erreichbar, fällt die App auf einen kleinen eingebauten **Demo-Datensatz** zurück statt auf eine leere Karte — wenn du überall dieselbe Handvoll generischer Stationen siehst, ist das der Fallback und der Live-Abruf ist fehlgeschlagen (Verbindung bzw. API-Key prüfen).

### Einen eigenen kostenlosen API-Key beantragen

Sparkilo bringt einen eingebauten, geteilten OpenChargeMap-Key mit — **EV-Daten funktionieren also sofort, ohne Einrichtung**. Du kannst trotzdem einen persönlichen Key verwenden: Du bekommst ein eigenes Rate-Limit (der geteilte Key wird über alle Nutzer gedrosselt) und OpenChargeMap sieht die reale Nutzung seiner Daten. Ein Key ist kostenlos:

1. Erstelle ein Konto auf [openchargemap.org](https://openchargemap.org) — **Sign In → Register**.
2. Öffne angemeldet **My Profile → My Apps** ([map.openchargemap.io/#/profile/applications](https://map.openchargemap.io/#/profile/applications)).
3. Wähle **Register an Application**, gib eine kurze Beschreibung ein (z. B. „persönliche Nutzung in Sparkilo") und sende ab. Dein **API-Key** (eine UUID wie `123e4567-…`) wird sofort erzeugt.

### Den Key in der App eintragen

Kopiere den Key und füge ihn unter **Einstellungen → API-Keys → OpenChargeMap** ein. Er wird im sicheren Speicher des Geräts abgelegt (derselbe Tresor wie der Deutschland-Key), verlässt dein Gerät nie und wird ausschließlich an OpenChargeMap selbst gesendet. Feld leeren = zurück zum eingebauten geteilten Key.

### Etwas zurückgeben

OpenChargeMap ist offene, von der Community gepflegte Daten. Fehlt eine Ladesäule oder stimmt etwas nicht, melde dich auf [openchargemap.org](https://openchargemap.org) an und ergänze oder korrigiere sie dort — Sparkilo übernimmt die Korrektur beim nächsten Abruf, genau wie jede andere OCM-basierte App.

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
