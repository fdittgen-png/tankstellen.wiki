# Favourites & Price Alerts

The **Favourites** tab (the ⭐ on the left of the bottom bar) is your shortlist — the stations you actually use, plus the alerts that watch them for you.

## Favourites

Mark any station as a favourite by tapping the ★ on a result card or on the station's detail screen.

The **Favourites** tab shows all your saved stations with their latest prices. Prices refresh when you open the tab.

### EV chargers in favourites

You can favourite charging points too, and the card shows what an EV driver needs at a glance:

- the **power** of each connector (kW),
- how many are **available right now** (e.g. "2 / 4 available"),
- and the **connector types** (CCS, Type 2, CHAdeMO, …).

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

A price alert tells your phone to ping you when fuel gets cheap — so you never miss a good day at the pump. There are two kinds.

![Price alerts — a per-station threshold alert with an on/off toggle](screenshots/price-alerts.png)

### Per-station alert

A rule like "ping me when E10 at this station drops below €1.65/L". Create one from any station's detail page:

1. Tap **Set alert** on the station detail.
2. Pick the **fuel type**.
3. Set your **target price**.
4. Optionally limit it to certain **hours** (e.g. only weekday mornings).
5. Save.

### Radius alert ("anywhere near me")

Don't want to pick a station? A **radius alert** watches *every* station within a distance of a point you choose (your home, your office) and pings you whenever any of them beats your target price for a fuel type. Great for "tell me whenever Diesel drops below €1.60 anywhere within 5 km of home".

### Alert statistics

The alerts screen also shows a little **stats** summary — how often your alerts have fired, the lowest price they've caught, and how much you could have saved — so you can see the feature earning its keep.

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
- If you disabled notifications at system level, the in-app toggle will not fire. Re-enable in **Android Settings → Apps → Sparkilo → Notifications**.

---

**See also:** [Finding Stations](User-en-Finding-Stations) · [Price History & Predictions](User-en-Price-History-And-Predictions)
**Next:** [Route Planning →](User-en-Route-Planning)
