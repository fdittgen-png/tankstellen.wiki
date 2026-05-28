# Favorites & Price Alerts

## Favorites

Mark any station as favorite by tapping the ★ icon on the station detail screen or on a search result card.

The **Favorites** tab shows all your saved stations with live prices. Prices auto-refresh when you open the tab (respecting the 5-minute API cache).

### What's saved
Each favorite stores the station ID, its full data (address, amenities, accepted payments, etc.), and the latest prices. This way favorites work **offline** — the last-known prices are shown even without a network connection.

### Sort order
- By price (cheapest first, default)
- By distance from you
- Alphabetical

### Swipe actions

On a favorite card:

- **Swipe right** — open in your navigation app
- **Swipe left** — remove from favorites (with undo snackbar)

### Landscape & tablet split layout

On portrait phones, Favorites and Price Alerts live behind a tab switcher at the top of the screen. On **landscape phones** and on **any device wider than 600 dp** (most tablets), the two panes render **side-by-side** with a vertical divider — favorites on the left, alerts on the right. No tab toggling needed.

This applies to both fuel-station and EV-charging favorites; the right pane stays the alerts list either way.

### Cross-device sync

If you enable **TankSync** (see [Privacy, Profiles & Sync](User-en-Privacy-Profiles-Sync)), your favorites are mirrored between devices. Sync is local-first: your local changes always win on conflict. TankSync is **opt-in**; nothing is uploaded until you flip the toggle.

## Price Alerts

An alert is a rule like "notify me when E10 at station X drops below €1.65/L". You can create one from any station detail page.

### Creating an alert

1. Tap **Set alert** on the station detail.
2. Pick **fuel type**.
3. Set **threshold** price.
4. Optionally: **active between** hours (e.g. only weekdays 7–9).
5. Save.

### How alerts are checked

The app runs a background task:

- Every **30 minutes** if your phone is charging
- Every **1 hour** otherwise
- Only when the phone has a network connection

The background task fetches live prices for all stations you have alerts on, compares each to the threshold, and if any price drops below, fires a **local notification**. Tap the notification to jump to the station detail.

### Battery impact

The check is a few KB of network traffic, runs in an OS-managed background slot, and respects Doze mode. Expected battery cost is negligible (< 0.5 % per day).

### Stop getting alerts

Open **Settings → Alerts**, or swipe left on the alert card to delete it. You can also pause an alert (toggle) without deleting it.

### Notes & tips

- **Alerts don't use GPS** — only the cached coordinates of the station.
- Thresholds are per **fuel type**. A single station can have multiple alerts (one for E10, another for Diesel).
- If you disabled notifications at system level, the in-app toggle will not fire. Re-enable in **Android Settings → Apps → Tankstellen → Notifications**.

---

**See also:** [Finding Stations](User-en-Finding-Stations) · [Price History & Predictions](User-en-Price-History-And-Predictions)
**Next:** [Route Planning →](User-en-Route-Planning)
