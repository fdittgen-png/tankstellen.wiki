# Erste Schritte

## 1. Installieren

Installiere Tankstellen aus dem [Google Play Store](https://play.google.com/store/apps/) oder lade ein Release-APK von den [GitHub Releases](https://github.com/fdittgen-png/tankstellen/releases) herunter. Der iPhone-Build befindet sich in der **TestFlight-Beta** — fordere eine Einladung über [GitHub Issues](https://github.com/fdittgen-png/tankstellen/issues) an, bis der App-Store-Eintrag live ist.

**Mindest-Android:** 7.0 (API 24). **Zielversion:** Android 15.
**Mindest-iOS:** 15.5. **Zielversion:** iOS 18.

## 2. Erster Start — DSGVO-Einwilligung

Beim allerersten Start zeigt die App vor jeder anderen Oberfläche einen eigenen **DSGVO-Einwilligungsbildschirm** an. Er erklärt jede Berechtigung und fährt erst fort, wenn du **Annehmen** antippst.

- **Standortberechtigung** — erforderlich, um Tankstellen in deiner Nähe zu finden. Wähle *Bei Nutzung der App*. Du kannst stattdessen eine Postleitzahl verwenden, falls du nie GPS teilen möchtest.
- **Benachrichtigungen** — nur nötig, wenn du Preisalarme möchtest.
- **Diagnose** — optional. Es wird nichts gesendet, sofern du nicht ausdrücklich *Problem melden* antippst.

Wenn du den Standort ablehnst, kannst du trotzdem nach Postleitzahl suchen oder eine Stadt auf der Karte auswählen.

## 3. Land und Sprache wählen

Die App erkennt beides automatisch aus deiner Systemsprache. Wenn die Erkennung falsch ist:

- **Einstellungen → Land** — wähle aus den 17 unterstützten Ländern.
- **Einstellungen → Sprache** — wähle aus 23 übersetzten Sprachen (bg, cs, da, de, el, en, es, et, fi, fr, hr, hu, it, lt, lv, nb, nl, pl, pt, ro, sk, sl, sv). Die gesamte Oberfläche aktualisiert sich sofort.

Beim Wechsel des Landes werden zwischengespeicherte Tankstellendaten gelöscht, damit du frische Ergebnisse für das neue Land erhältst.

## 4. Profil wählen (Basis / Mittel / Voll)

Wähle unter **Einstellungen → Profil** eines von drei Presets — sie bündeln Funktionen, damit du nicht jeden Schalter einzeln umlegen musst:

- **Basis** — Preissuche, Favoriten, Alarme, Routenplanung, EV-Laden. Keine Verbrauchsverfolgung.
- **Mittel** — Basis plus den Tab **Verbrauch**. Manuelle Tankvorgänge *und* GPS-Trajet-Aufzeichnung (keine OBD2-Hardware nötig). Der geschätzte L/100 km-Wert konvergiert nach 3–8 Tankvorgängen über die fahrzeugspezifische Kalibrierungsmatrix.
- **Voll** — Mittel plus OBD2-Fahrtaufzeichnung (Adapter erforderlich), Auto-Aufzeichnung, Gamification, Treuekarten und die haptischen/Glide-Eco-Coaches.

Du kannst jederzeit das Profil wechseln oder einzelne Funktionen in **Einstellungen → Funktionen** für eine individuelle Kombination umlegen.

## 5. API-Keys (nur Deutschland)

Die meisten Länder funktionieren sofort. **Deutschland** benötigt einen kostenlosen API-Key, weil der Tankerkoenig-Dienst pro Nutzer ratenbegrenzt ist.

- Öffne [creativecommons.tankerkoenig.de](https://creativecommons.tankerkoenig.de/)
- Klicke auf *API-Key beantragen* und fülle das (kurze) Formular aus
- Kopiere den Key — er sieht aus wie `00000000-0000-0000-0000-000000000002`
- In der App: **Einstellungen → API-Keys → Deutschland** → einfügen → *Speichern*

Der Key wird unter Android im Android Keystore (hardwaregestützte Verschlüsselung) bzw. unter iPhone in der iOS-Keychain abgelegt und niemals irgendwohin gesendet außer an die Tankerkoenig-API.

## 6. Deine erste Suche

Tippe auf den **zentralen FAB** in der unteren Navigationsleiste — er ist die einzige Such-Schaltfläche über alle Tabs hinweg und weiß je nach Standort, was zu tun ist:

- Im Tab **Suchergebnisse** oder **Karte** → öffnet das **Kriterien**-Blatt, damit du Kraftstoffart, Radius und Quellort wählen kannst.
- Innerhalb des **Kriterien**-Blatts → ein erneutes Tippen **startet** die Suche.
- In jedem anderen Tab → springt in den Suchbereich.

Du erhältst eine nach Preis sortierte Tankstellenliste (günstigste zuerst). Tippe auf eine Tankstelle, um Details, Öffnungszeiten und akzeptierte Zahlungsmittel zu sehen und eine Route zu erhalten. Siehe [Tankstellen finden](User-de-Finding-Stations) für das gesamte Bild.

## 7. Startbildschirm anpassen

Gehe zu **Einstellungen → Startbildschirm**. Du kannst festlegen, was beim Tippen auf das App-Icon geöffnet wird:

- **Günstigste in der Nähe** (Standard) — sofortige Suche mit deinen letzten Kriterien
- **Nächstgelegene Tankstelle** — einzelnes Ergebnis, schnellste Route
- **Favoriten** — direkt zu deinen gespeicherten Tankstellen
- **Karte** — Vollkarte mit Cluster-Markierungen

## 8. Einheiten

Unter **Einstellungen → Einheiten** kannst du wählen, wie Entfernungen, Volumen und Preise angezeigt werden. Standard ist je Land: metrisch (km, L, €/L) in Kontinentaleuropa; imperial-ähnlich (mi für Entfernungsschilder im UK, c/L für AU usw.) wo angebracht.

---

**Weiter:** [Tankstellen finden →](User-de-Finding-Stations)
