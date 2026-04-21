# Troubleshooting & FAQ

## "No prices found"

1. **Check your country.** Settings → Country. A profile saved for Germany will call the German API; if you're travelling to France, switch country.
2. **Check connectivity.** Offline → no live prices. The app falls back to the cached last-known prices (marked stale in red).
3. **Country API outage.** Government APIs go down sometimes. Try again in a few minutes. Check [downdetector](https://downdetector.com) or the [GitHub Issues](https://github.com/fdittgen-png/tankstellen/issues) page.
4. **Cache staleness.** Pull-to-refresh or tap the refresh button. The app retries the API.

## Germany: "API key missing" or "Invalid API key"

- You need a **free** API key from [creativecommons.tankerkoenig.de](https://creativecommons.tankerkoenig.de/).
- The key format is a UUID: `00000000-0000-0000-0000-000000000002`.
- Paste it into **Settings → API keys → Germany**.
- If it still fails, the key may have been rate-limited by heavy use. The service rate-limits per key — do not share keys publicly.

## Location is "unknown" or GPS never fixes

- Open Android Settings → Location → turn on. Give the app **While in use** permission.
- Indoors? GPS can't fix indoors. Go outside or use postal-code search instead.
- If the app says *"Coarse location only"* — enable precise location in system settings.

## Routing is slow or fails

- The routing service (OSRM) is public and sometimes slow.
- Retry. The app caches the polyline so the second attempt is usually instant.
- If you consistently see timeouts, file an issue with the route start/end you used.

## OBD2 adapter won't connect

**Nothing found during scan:**

- Car ignition must be **on** (accessory or run, not off). Engine running is fine.
- Adapter LED must be on and solid (blue for most models). If blinking or off, re-seat it.
- Bluetooth must be enabled on the phone.
- Android 12+: did you grant **Bluetooth Scan** and **Bluetooth Connect**? Open Android Settings → Apps → Tankstellen → Permissions.
- Android 11-: the app needs **Location** permission to enumerate BLE devices (an OS quirk — the app never records your location for this).

**Adapter visible but connection fails:**

- Error *"Unresponsive"* — cheap clone. Wait 30 s, retry. Try to fully start the engine briefly.
- Error *"Protocol init failed"* — counterfeit ELM327 chip. Try a different adapter model; vLinker FS is a reliable cheap option.
- Error *"Permission denied"* — re-grant in system settings; some Androids forget Bluetooth permissions after reboot.

**Connects but the odometer reads 0 or wrong:**

- Your car may not expose PID A6. The app retries with PID 31 and manufacturer Mode 22 (VIN-based).
- Some older European cars (pre-2008) don't expose odometer at all over OBD2. You'll need to type it.

## Notifications don't fire for price alerts

- System notifications enabled? Android Settings → Apps → Tankstellen → Notifications → **Allow**.
- Phone on ultra-battery-saver? Android's aggressive power savers kill WorkManager. Whitelist the app: Settings → Battery → *not restricted*.
- Phone was offline at the scheduled check time. The check runs on the next network window.
- Price hasn't actually dropped below the threshold yet.

## Home-screen widget doesn't update

- Android limits widget updates to once every 30 min minimum. This is a system policy.
- The widget uses the same cache as the app. Open the app and pull-to-refresh to force an update.

## App crashes on launch

- Check **Settings → Clear cache** (via Android system settings).
- If the crash persists, file an issue with: Android version, phone model, app version (from Settings → About), and the latest crash report (the app offers **Report** on next launch).

## How do I back up my data?

**Settings → Data → Export all data** → JSON file. Store it somewhere safe. On reinstall, *Import* on the same screen.

TankSync users don't need to do this — data lives on your Supabase instance.

## The map shows grey / blank tiles

- Happens sporadically on weak connections.
- Swipe down to refresh the map.
- If it persists after closing and reopening the app, the OpenStreetMap tile servers may be rate-limiting; try a few minutes later.

## How do I delete all my data?

**Settings → Data → Reset app**. Wipes every local Hive box and clears secure storage. Irreversible. If you use TankSync, delete your server account first: **Settings → TankSync → Delete account**.

## Can I use the app offline?

Partially. Favorites work offline (last-known prices shown). Searches require a network call — you can't discover new stations without one. Maps cache tiles you've recently viewed, so areas you've visited before load.

---

## More help

- **Report a bug:** [github.com/fdittgen-png/tankstellen/issues](https://github.com/fdittgen-png/tankstellen/issues) — use the Bug Report template.
- **Request a feature:** Feature Request template, or discuss first in [Discussions](https://github.com/fdittgen-png/tankstellen/discussions).
- **Privacy questions:** see [PRIVACY.md](https://github.com/fdittgen-png/tankstellen/blob/master/PRIVACY.md).
