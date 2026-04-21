# Erste Schritte

## 1. Installieren

Installiere Tankstellen aus dem [Google Play Store](https://play.google.com/store/apps/) oder lade ein Release-APK von den [GitHub Releases](https://github.com/fdittgen-png/tankstellen/releases) herunter.

**Mindest-Android:** 7.0 (API 24). **Ziel:** Android 15.

iOS ist geplant, aber noch nicht verfügbar.

## 2. Erster Start — Einwilligung

Beim ersten Start siehst du einen Einwilligungsbildschirm:

- **Standortberechtigung** — erforderlich, um Tankstellen in deiner Nähe zu finden. Wähle *Während der App-Nutzung*. Du kannst stattdessen eine Postleitzahl verwenden, wenn du GPS nie teilen möchtest.
- **Benachrichtigungen** — nur nötig, wenn du Preis-Alarme haben möchtest.
- **Diagnose** — optional. Es wird nichts gesendet, außer du tippst ausdrücklich auf *Problem melden*.

Wenn du den Standort ablehnst, kannst du trotzdem per Postleitzahl suchen oder eine Stadt auf der Karte auswählen.

## 3. Wähle dein Land

Die App erkennt dein Land automatisch aus der Systemsprache. Falls die Erkennung falsch ist, gehe zu **Einstellungen → Land** und wähle das richtige aus. Die Liste zeigt nur Länder mit funktionierender Preis-API.

Beim Wechsel des Landes werden zwischengespeicherte Tankstellendaten gelöscht, damit du aktuelle Ergebnisse für das neue Land erhältst.

## 4. API-Keys (nur Deutschland)

Die meisten Länder funktionieren sofort. **Deutschland** benötigt einen kostenlosen API-Key, weil der Tankerkoenig-Dienst pro Nutzer ratenbegrenzt ist.

- Öffne [creativecommons.tankerkoenig.de](https://creativecommons.tankerkoenig.de/)
- Klicke auf *API-Key anfordern* und fülle das (kurze) Formular aus
- Kopiere den Key — er sieht aus wie `00000000-0000-0000-0000-000000000002`
- In der App: **Einstellungen → API-Keys → Deutschland** → einfügen → *Speichern*

Der Key wird im Android Keystore (hardwaregestützte Verschlüsselung) gespeichert und wird nirgends hingesendet außer an die Tankerkoenig-API.

## 5. Deine erste Suche

Öffne den Tab **Suche**. Du hast drei Modi:

- **In der Nähe** — nutzt GPS, zeigt Tankstellen innerhalb deines gewählten Radius
- **Nach Postleitzahl** — gib eine PLZ ein, wähle Kraftstoffart, setze den Radius
- **Nach Stadt** — gib einen Städtenamen ein, wähle aus Vorschlägen

Tippe auf *Suchen*. Du erhältst eine nach Preis sortierte Liste (günstigste zuerst). Tippe auf eine Tankstelle, um Details, Öffnungszeiten, akzeptierte Zahlungsmittel zu sehen und eine Route zu starten.

## 6. Startbildschirm anpassen

Gehe zu **Einstellungen → Startbildschirm**. Du kannst auswählen, was beim Tippen auf das App-Symbol geöffnet wird:

- **Günstigste in der Nähe** (Standard) — sofortige Suche mit deinen letzten Kriterien
- **Nächste Tankstelle** — ein einziges Ergebnis, schnellster Weg
- **Favoriten** — direkt zu deinen gespeicherten Tankstellen
- **Karte** — vollständige Karte mit Cluster-Markern

## 7. Einheiten

Unter **Einstellungen → Einheiten** kannst du wählen, wie Entfernungen, Mengen und Preise angezeigt werden. Standardwerte sind pro Land: metrisch (km, L, €/L) in Kontinentaleuropa; imperial (mi, gal) wo passend.

---

**Weiter:** [Tankstellen finden →](User-de-Finding-Stations)
