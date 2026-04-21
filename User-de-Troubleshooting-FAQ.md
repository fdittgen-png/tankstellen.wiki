# Fehlerbehebung & FAQ

## „Keine Preise gefunden"

1. **Prüfe dein Land.** Einstellungen → Land. Ein für Deutschland gespeichertes Profil ruft die deutsche API auf; wenn du nach Frankreich reist, wechsle das Land.
2. **Prüfe die Konnektivität.** Offline → keine Live-Preise. Die App fällt auf die zuletzt bekannten Preise zurück (rot als veraltet markiert).
3. **Ausfall der Länder-API.** Regierungs-APIs fallen manchmal aus. Versuch es in ein paar Minuten erneut. Schau bei [Downdetector](https://downdetector.com) oder auf der Seite [GitHub Issues](https://github.com/fdittgen-png/tankstellen/issues) vorbei.
4. **Cache-Aktualität.** Nach unten ziehen zum Aktualisieren oder auf die Aktualisieren-Schaltfläche tippen. Die App versucht die API erneut.

## Deutschland: „API-Key fehlt" oder „Ungültiger API-Key"

- Du benötigst einen **kostenlosen** API-Key von [creativecommons.tankerkoenig.de](https://creativecommons.tankerkoenig.de/).
- Das Key-Format ist eine UUID: `00000000-0000-0000-0000-000000000002`.
- Füge ihn in **Einstellungen → API-Keys → Deutschland** ein.
- Wenn es immer noch fehlschlägt, wurde der Key eventuell aufgrund intensiver Nutzung ratenbegrenzt. Der Dienst limitiert pro Key — teile Keys nicht öffentlich.

## Standort ist „unbekannt" oder GPS fixt nie

- Öffne Android-Einstellungen → Standort → einschalten. Gib der App die Berechtigung **Während der Nutzung**.
- Drinnen? GPS kann drinnen nicht fixen. Geh nach draußen oder nutze stattdessen die Postleitzahlen-Suche.
- Wenn die App *„Nur grober Standort"* sagt — aktiviere genauen Standort in den Systemeinstellungen.

## Routenplanung ist langsam oder schlägt fehl

- Der Routing-Dienst (OSRM) ist öffentlich und manchmal langsam.
- Erneut versuchen. Die App cached die Polylinie, sodass der zweite Versuch meist sofort geht.
- Wenn du ständig Timeouts siehst, reiche ein Issue mit den verwendeten Start-/Zielpunkten ein.

## OBD2-Adapter verbindet sich nicht

**Nichts beim Scan gefunden:**

- Autozündung muss **an** sein (Zubehör oder Fahrstellung, nicht aus). Motor läuft ist in Ordnung.
- Adapter-LED muss an und dauerhaft sein (bei den meisten Modellen blau). Wenn sie blinkt oder aus ist, erneut einstecken.
- Bluetooth muss am Handy aktiviert sein.
- Android 12+: hast du **Bluetooth-Scan** und **Bluetooth-Verbinden** erteilt? Öffne Android-Einstellungen → Apps → Tankstellen → Berechtigungen.
- Android 11-: die App benötigt **Standort**-Berechtigung, um BLE-Geräte aufzulisten (eine OS-Eigenart — die App zeichnet hierfür nie deinen Standort auf).

**Adapter sichtbar, aber Verbindung schlägt fehl:**

- Fehler *„Reagiert nicht"* — günstiger Klon. 30 s warten, erneut versuchen. Versuche, den Motor kurz vollständig zu starten.
- Fehler *„Protokoll-Init fehlgeschlagen"* — gefälschter ELM327-Chip. Versuche ein anderes Adapter-Modell; vLinker FS ist eine zuverlässige, günstige Option.
- Fehler *„Berechtigung verweigert"* — in den Systemeinstellungen erneut erteilen; manche Androids vergessen Bluetooth-Berechtigungen nach einem Neustart.

**Verbindet, aber der Kilometerstand zeigt 0 oder falsch:**

- Dein Auto stellt eventuell PID A6 nicht bereit. Die App versucht es erneut mit PID 31 und Hersteller-Mode 22 (VIN-basiert).
- Einige ältere europäische Autos (vor 2008) stellen Kilometerstand gar nicht über OBD2 bereit. Du musst ihn tippen.

## Benachrichtigungen für Preis-Alarme werden nicht ausgelöst

- System-Benachrichtigungen aktiviert? Android-Einstellungen → Apps → Tankstellen → Benachrichtigungen → **Erlauben**.
- Handy im Ultra-Energiesparmodus? Androids aggressive Energiesparer beenden WorkManager. Setze die App auf die Whitelist: Einstellungen → Akku → *nicht eingeschränkt*.
- Handy war zum geplanten Prüfzeitpunkt offline. Die Prüfung läuft im nächsten Netzwerkfenster.
- Der Preis ist tatsächlich noch nicht unter den Schwellenwert gefallen.

## Startbildschirm-Widget aktualisiert sich nicht

- Android begrenzt Widget-Aktualisierungen auf mindestens einmal alle 30 Min. Das ist eine Systemrichtlinie.
- Das Widget nutzt denselben Cache wie die App. Öffne die App und ziehe nach unten, um eine Aktualisierung zu erzwingen.

## App stürzt beim Start ab

- Prüfe **Einstellungen → Cache leeren** (über die Android-Systemeinstellungen).
- Wenn der Absturz bestehen bleibt, reiche ein Issue ein mit: Android-Version, Handy-Modell, App-Version (aus Einstellungen → Info) und dem neuesten Absturzbericht (die App bietet beim nächsten Start **Melden** an).

## Wie sichere ich meine Daten?

**Einstellungen → Daten → Alle Daten exportieren** → JSON-Datei. Speichere sie an einem sicheren Ort. Bei der Neuinstallation *Importieren* auf demselben Bildschirm.

TankSync-Nutzer müssen das nicht tun — die Daten liegen auf deiner Supabase-Instanz.

## Die Karte zeigt graue / leere Kacheln

- Passiert sporadisch bei schwachen Verbindungen.
- Nach unten wischen, um die Karte zu aktualisieren.
- Wenn es auch nach dem Schließen und erneuten Öffnen der App bleibt, begrenzen die OpenStreetMap-Kachelserver eventuell die Rate; versuche es einige Minuten später erneut.

## Wie lösche ich alle meine Daten?

**Einstellungen → Daten → App zurücksetzen**. Löscht jede lokale Hive-Box und leert den sicheren Speicher. Unumkehrbar. Wenn du TankSync nutzt, lösche zuerst dein Serverkonto: **Einstellungen → TankSync → Konto löschen**.

## Kann ich die App offline nutzen?

Teilweise. Favoriten funktionieren offline (zuletzt bekannte Preise werden angezeigt). Suchen benötigen einen Netzwerkaufruf — ohne kannst du keine neuen Tankstellen entdecken. Karten cachen kürzlich angesehene Kacheln, sodass Gebiete, die du zuvor besucht hast, laden.

---

## Weitere Hilfe

- **Bug melden:** [github.com/fdittgen-png/tankstellen/issues](https://github.com/fdittgen-png/tankstellen/issues) — verwende die Bug-Report-Vorlage.
- **Feature anfragen:** Feature-Request-Vorlage, oder zuerst in [Discussions](https://github.com/fdittgen-png/tankstellen/discussions) diskutieren.
- **Datenschutzfragen:** siehe [PRIVACY.md](https://github.com/fdittgen-png/tankstellen/blob/master/PRIVACY.md).
