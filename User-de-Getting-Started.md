# Erste Schritte

## 1. Installieren

### Google Play (Android)

Installiere Sparkilo aus dem **[Google Play Store](https://play.google.com/store/apps/details?id=de.tankstellen.fuelprices)** — die öffentliche Produktivversion.

> **Kommst du aus der Beta?** Wenn du am Open-Testing-Programm (Beta) teilgenommen hast, liefert dir Google Play weiterhin Beta-Builds — im Eintrag erscheint der App-Name mit einem *(beta)*-Hinweis und dem Vermerk „Du bist Betatester". So wechselst du zur **öffentlichen Produktivversion**:
>
> 1. Öffne den [Play-Eintrag](https://play.google.com/store/apps/details?id=de.tankstellen.fuelprices) → tippe unter **„Du bist Betatester"** auf **Programm verlassen**.
> 2. **Deinstalliere** den Beta-Build und installiere ihn anschließend neu aus dem Play Store.
>
> **Möchtest du neue Funktionen zuerst?** Dann bleib stattdessen im Beta-Programm — neue Builds werden im **Beta-Kanal vor der Produktivversion** ausgerollt, sodass Tester jedes Update früher erhalten.

### F-Droid (Android, ohne Google)

Sparkilo bietet über sein eigenes F-Droid-Repository außerdem einen vollständig **GMS-freien** Build (OpenStreetMap-Karten, keine Google-Dienste, kein Tracking). Öffne in der F-Droid-App **Einstellungen → Repositories → +** und füge hinzu:

```
https://fdittgen-png.github.io/tankstellen/fdroid/repo
```

Suche dann nach **Sparkilo** und installiere die App. (Falls du den Play-Build bereits installiert hast, deinstalliere ihn zuerst — der F-Droid-Build ist mit einem anderen Schlüssel signiert und kann daher nicht über die Play-Version aktualisieren.)

### Weitere Bezugswege

- **APK** — lade ein Release-APK von den [GitHub Releases](https://github.com/fdittgen-png/tankstellen/releases) herunter.
- **iPhone** — der iOS-Build befindet sich in der **TestFlight-Beta**; fordere eine Einladung über [GitHub Issues](https://github.com/fdittgen-png/tankstellen/issues) an, bis der App-Store-Eintrag live ist.

Kein Konto, keine Anmeldung, keine E-Mail — die App ist sofort nach der Installation voll nutzbar.

**Mindest-Android:** 7.0 (API 24). **Zielversion:** Android 15.
**Mindest-iOS:** 15.5. **Zielversion:** iOS 18.

## 2. Erster Start — DSGVO-Einwilligung

Beim allerersten Start zeigt die App vor jeder anderen Oberfläche einen eigenen **DSGVO-Einwilligungsbildschirm** an. Er erklärt jede Berechtigung und fährt erst fort, wenn du **Annehmen** antippst.

- **Standortberechtigung** — erforderlich, um Tankstellen in deiner Nähe zu finden. Wähle *Bei Nutzung der App*. Du kannst stattdessen eine Postleitzahl verwenden, falls du nie GPS teilen möchtest.
- **Benachrichtigungen** — nur nötig, wenn du Preisalarme möchtest.
- **Diagnose** — optional und **standardmäßig aus**. Absturzberichte gehen nur dann an Sentry, wenn du *Fehlerberichte* einschaltest; andernfalls wird nichts gesendet, und du kannst das Fehlerprotokoll trotzdem selbst *speichern* und an ein GitHub-Issue anhängen.

Die App zeigt außerdem **vor** der Systemabfrage für Kamera, Bluetooth und Benachrichtigungen eine eigene kurze Erklärung, damit du weißt, wofür jede Berechtigung gebraucht wird. Jede Einwilligung ist später in **Einstellungen → Datenschutz & Daten** aufgelistet, wo du sie jederzeit widerrufen kannst. Vollständige Erklärung: [Datenschutzerklärung v3, 29. August 2026](https://fdittgen-png.github.io/tankstellen/privacy-policy/de/).

Wenn du den Standort ablehnst, kannst du trotzdem nach Postleitzahl suchen oder eine Stadt auf der Karte auswählen.

## 3. Land und Sprache wählen

Die App erkennt beides automatisch aus deiner Systemsprache. Wenn die Erkennung falsch ist:

- **Einstellungen → Land** — wähle aus den 17 unterstützten Ländern.
- **Einstellungen → Sprache** — wähle aus 23 übersetzten Sprachen (bg, cs, da, de, el, en, es, et, fi, fr, hr, hu, it, lt, lv, nb, nl, pl, pt, ro, sk, sl, sv). Die gesamte Oberfläche aktualisiert sich sofort.

Beim Wechsel des Landes werden zwischengespeicherte Tankstellendaten gelöscht, damit du frische Ergebnisse für das neue Land erhältst.

## 4. Wähle, wie viel du willst (Basis / Mittel / Voll)

Die App kann so einfach oder so tief sein, wie du möchtest. Wähle unter **Einstellungen → Nutzungsmodus** eines von drei Presets — sie bündeln Funktionen, damit du nicht jeden Schalter einzeln umlegen musst:

- **Basis** — das Wesentliche: günstigen Sprit und EV-Laden finden, Favoriten, Preisalarme, Routenplanung. Die untere Leiste ist nur **Favoriten · Karte · Suche**. Wähle das, wenn du einfach nur günstiger tanken willst.
- **Mittel** — alles aus Basis, plus einen **Sprit**-Tab, um Tankvorgänge zu erfassen und deinen echten Verbrauch und deine Kosten zu verfolgen. Fahrten lassen sich allein mit dem GPS des Telefons aufzeichnen — keine Zusatzhardware. Die untere Leiste ergänzt **Sprit**.
- **Voll** — alles aus Mittel, plus ein **Fahrten**-Fahrtenbuch mit freihändiger Aufzeichnung und Eco-Coaching sowie Unterstützung für einen einsteckbaren OBD2-Adapter für die genauesten Werte. Die untere Leiste ergänzt **Fahrten**.

Du kannst jederzeit wechseln, und **Benutzerdefiniert** lässt dich einzelne Funktionen unter **Einstellungen → Funktionen** für deine eigene Mischung umlegen.

## 5. API-Keys (nur Deutschland — und kostenlos)

Die meisten Länder funktionieren sofort beim Öffnen der App. **Deutschland** ist die einzige Ausnahme: Sein offizieller Preisdienst verlangt von jedem Nutzer einen kostenlosen Key.

- Öffne [creativecommons.tankerkoenig.de](https://creativecommons.tankerkoenig.de/)
- Klicke auf *API-Key beantragen* und fülle das (kurze) Formular aus
- Kopiere den Key — er sieht aus wie `00000000-0000-0000-0000-000000000002`
- In der App: **Einstellungen → API-Keys → Deutschland** → einfügen → *Speichern*

Der Key wird unter Android im Android Keystore (hardwaregestützte Verschlüsselung) bzw. unter iPhone in der iOS-Keychain abgelegt und niemals irgendwohin gesendet außer an die Tankerkoenig-API.

## 6. Die untere Leiste auf einen Blick

Die Leiste am unteren Bildschirmrand hat fünf Plätze. Die große runde **Such**-Schaltfläche sitzt in der Mitte, leicht erhöht in einer Kerbe, damit sie immer am leichtesten zu treffen ist:

- ⭐ **Favoriten** — deine gespeicherten Tankstellen und Preisalarme
- 🗺️ **Karte** — jede Tankstelle in der Nähe als farbiger Pin
- 🔍 **Suche** *(die zentrale Schaltfläche)* — finde günstigen Sprit oder Strom in deiner Nähe oder entlang einer Route
- ⛽ **Sprit** — dein Tank, dein Verbrauch und deine Tankvorgänge *(erscheint bei Mittel / Voll)*
- 🛣️ **Fahrten** — dein Fahrtenbuch und das Eco-Coaching *(erscheint bei Voll)*

Einstellungen sind kein Tab — tippe auf die **Zahnrad-/Profil-Schaltfläche oben rechts** auf jedem Bildschirm.

Auf einem Tablet oder einem quer gehaltenen Telefon teilt sich die App in zwei Spalten, sodass du Liste und Karte (oder Details) gleichzeitig siehst.

## 7. Deine erste Suche

Tippe auf die große **Such**-Schaltfläche in der Mitte der unteren Leiste. Sie weiß, was du brauchst:

- Von den meisten Bildschirmen öffnet sie ein kurzes **Kriterien**-Blatt, in dem du Kraftstoffart, Suchradius und *in der Nähe* vs. *entlang einer Route* wählst.
- Tippe in diesem Blatt erneut auf **Suche**, um sie zu starten.

Du erhältst eine Liste mit der günstigsten Tankstelle zuerst. Tippe auf eine Tankstelle, um Preise, Öffnungszeiten, Ausstattung und eine Route zu sehen. Siehe [Tankstellen finden](User-de-Finding-Stations) für die ganze Tour.

## 8. Startbildschirm anpassen

Gehe zu **Einstellungen → Startbildschirm**. Du kannst festlegen, was beim Tippen auf das App-Icon geöffnet wird:

- **Günstigste in der Nähe** (Standard) — sofortige Suche mit deinen letzten Kriterien
- **Nächstgelegene Tankstelle** — einzelnes Ergebnis, schnellste Route
- **Favoriten** — direkt zu deinen gespeicherten Tankstellen
- **Karte** — Vollkarte mit Cluster-Markierungen

## 9. Einheiten

Unter **Einstellungen → Einheiten** kannst du wählen, wie Entfernungen, Volumen und Preise angezeigt werden. Standard ist je Land: metrisch (km, L, €/L) in Kontinentaleuropa; imperial-ähnlich (mi für Entfernungsschilder im UK, c/L für AU usw.) wo angebracht. Die Verbrauchseinheit (L/100 km, km/L, mpg) ist eine eigene Einstellung unter **Einheiten & Darstellung**.

## 10. Die Einstellungen im Überblick

Die Einstellungen sind ein **zweistufiger Baum**: eine Startseite mit Themen-Kacheln — **Profile & Region · Fahrzeuge & OBD2 · Fahren & Verbrauch · Preise & Alarme · Einheiten & Darstellung · Funktionen & Nutzungsmodus · Datenquellen & Standort · Synchronisierung & Konto · Datenschutz & Daten · Sicherung & Wiederherstellung · Erweitert & Entwickler · Über** — und ein Bildschirm pro Thema. Ein **Suchfeld** oben filtert die Kacheln nach Stichwort (z. B. „Radius“, „OBD2“, „Design“). Jeder Parameter hat genau **ein Zuhause**, und jede Kachel trägt eine Geltungsangabe — *dieses Profil*, *alle Profile* oder *dieses Fahrzeug* — damit klar ist, was eine Änderung betrifft.

Zwei Einstellungen, die man von Anfang an kennen sollte: **Einheiten & Darstellung → Verbrauchseinheit** (automatisch nach Land — mpg in GB/US, sonst L/100 km — oder eigene Wahl: L/100 km, km/L, mpg) und **Fahren & Verbrauch → Live-Verbrauchsfenster** (der Wert „Letzte 5 s“ auf dem Aufzeichnungsbildschirm; 3, 5, 10 oder 30 s).
---

**Weiter:** [Tankstellen finden →](User-de-Finding-Stations)
