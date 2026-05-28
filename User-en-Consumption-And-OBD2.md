# Consumption Tracking & OBD2

The "Smarter drive" half of the slogan. Every litre you don't burn is money saved and CO₂ avoided.

This page covers the Consumption tab — manual fill-ups, GPS-only trajets, OBD2 trip recording, the Picture-in-Picture overlay, auto-record, and the approach overlay. Enable the tab from **Settings → Profile** (Medium or Full) or via the individual feature toggles.

## Fill-up log

Under the **Consumption** tab, tap **➕ Add fill-up**. Enter:

- **Date** (auto = now)
- **Vehicle** — combustion or EV, from your Vehicle profile
- **Fuel type**
- **Litres / kWh**
- **Total cost**
- **Odometer reading**
- Optional: **station**, **notes**

The app computes:

- **L/100 km** (or MPG, depending on your units)
- **€/L**
- **€/100 km**
- **CO₂ per trip** (using the official combustion-factor for your fuel)

## Eco-score per fill-up

Each fill-up gets a badge comparing your **L/100 km** to a rolling average of your last three same-fuel fill-ups:

| Delta | Badge | Meaning |
|---|---|---|
| ≥ 3 % **better** | 🟢 Improving | You burned noticeably less than your baseline |
| within ±3 % | ⚪ Stable | Roughly the same as usual |
| ≥ 3 % **worse** | 🟠 Worsening | You used more — check tyre pressure, driving style, cold weather, roof box |

**Learning phase:** the badge only shows after you have at least 4 fill-ups of the same fuel type, so the rolling average is meaningful.

## OCR pump display

Instead of typing, tap the **📷 Scan** button and point the camera at the pump display. The app reads the 7-segment digits and pre-fills:

- Litres dispensed
- Total cost
- Price per litre
- Pump number (if shown)

Works best with a stable phone, clear lighting, and horizontal framing. If any value looks wrong, tap to edit — the scan is a shortcut, not a lock.

## Trajets — recording a trip

OBD2 is **optional**, not required. There are two recording paths:

### GPS-only (Medium profile)

On the Medium profile the app records trajets with just the phone's GPS — no adapter, no Bluetooth pairing, no extra hardware. The Trajets tab shows the live distance, elapsed time, and a post-trip route map you can export as GPX.

The L/100 km figure is **estimated**: the app calibrates a per-vehicle matrix from your recent fill-ups + GPS-derived trajet distance. After **3–8 fill-ups** the estimate converges to within a few percent of your real consumption. Until then, the trajet is shown but the L/100 km is flagged as preliminary.

### OBD2-driven (Full profile)

On the Full profile you pair an ELM327-compatible OBD2 adapter once, then start trajets directly from the Trajets tab. Live PID streams (RPM, speed, fuel-rate, engine load, throttle) feed the on-trip coaching and a much more accurate L/100 km — no calibration phase needed.

## Auto-record

When you've paired an adapter to a vehicle, the app can take recording fully hands-off:

- **Auto-pair** — the first manual pairing remembers the adapter ↔ vehicle association.
- **Auto-connect on BLE proximity** — when the OS sees the paired adapter advertise, the app reconnects in the background.
- **Auto-start on movement** — once connected and moving, the trajet starts itself.
- **Auto-save on disconnect** — when you turn the engine off and the adapter loses power, the trajet is finalised and saved.

> **Platform note:** Auto-record is **verified on Android**. On iOS, the OS-level background wake required for "auto-connect when the adapter powers up" is still in progress (tracked by issue #1542). Until that ships, iOS users start trajets manually.

## Picture-in-Picture overlay

While a trajet is recording, you can shrink the app into a small floating tile (Android Picture-in-Picture). The tile is **context-adaptive** — it shows the most useful number for the current state, big enough to read at a glance:

| Situation | Big number | Secondary row |
|---|---|---|
| **OBD2 connected** | Live **L/100 km** (or L/h at idle) | distance · elapsed |
| **GPS-only, mid-trajet** (distance ≥ 0.1 km) | **Distance** so far | elapsed |
| **Pre-roll** (GPS warming up, distance ≈ 0) | **Elapsed time** | — |

The static "L/100 km" header from older versions is gone. Each layout picks the most useful figure for what's actually streaming, so the tile is never wasting space on a placeholder.

### Approach overlay

When a trajet is recording and you cross within **`profile.approachRadiusKm`** (default 1 km) of a station, the PiP tile flips to a huge **fuel-price** layout for that station. You see the price for your active fuel type, the brand, and the distance, all big enough to read at a glance.

Which station is targeted depends on **Settings → Profile → Approach overlay**:

- **Nearest** (default) — the first station whose radius you crossed.
- **Cheapest in radius** — the cheapest station currently inside your radius.

When you leave the radius, the price layout stays for a **5-second grace period** before switching back to the default tile — short detours through the radius don't flicker.

### Try the approach overlay without driving

You don't need to actually drive past a station to see the overlay work. Open **Settings → Privacy Dashboard → Test approach overlay**. The button pushes a **synthetic in-radius state** for 30 seconds — the PiP tile flips to the price layout immediately so you can verify it renders, then automatically clears.

## OBD2 adapter

An OBD2 adapter is a small device that plugs into your car's diagnostic port (usually under the dashboard) and exposes real-time engine data over Bluetooth: RPM, speed, fuel flow rate, MAF, engine load, and the accurate odometer.

### Supported adapters

Tankstellen recognises **16 adapter models** by Bluetooth advertisement name. Each row carries a compatibility tier so you know what to expect before buying:

- ✅ **Tested** — the maintainer has confirmed it pairs and streams live PID data on real hardware. Safest pick if you don't already own one.
- 👤 **User-verified** — at least one user has reported it working.
- ⚠️ **Theoretical** — the profile name and Bluetooth transport are correct, but no end-to-end verification yet. Most should still work; if yours does (or doesn't), [open an issue](https://github.com/fdittgen-png/tankstellen/issues) so we can promote it.

| Adapter | Transport | Notes | Compatibility |
|---|---|---|---|
| vLinker FS | Classic BT | Dominant Amazon-EU model; recommended | ✅ Tested |
| vLinker BM-Android | Classic BT | Classic SPP sibling to vLinker BM+ | ✅ Tested |
| SmartOBD (BLE) | BLE | Generic ELM327 v1.5 clone | 👤 User-verified |
| SmartOBD (Classic) | Classic BT | Same brand, Classic SPP variant | 👤 User-verified |
| vLinker FD / MC | BLE | Nordic UART FFF0 family | ⚠️ Theoretical |
| OBDLink MX+ | BLE | Scantool premium adapter | ⚠️ Theoretical |
| Carista OBD2 | BLE | Nordic UART FFF0 family | ⚠️ Theoretical |
| Veepeak BLE+ | BLE | Nordic UART FFF0 family | ⚠️ Theoretical |
| ieGeek Scanner | BLE | ELM327 v2.1 BLE clone | ⚠️ Theoretical |
| vLinker BM+ | BLE | BLE-only sibling to vLinker BM | ⚠️ Theoretical |
| Konnwei KW902 | Classic BT | ELM327 v1.5 Classic clone | ⚠️ Theoretical |
| Vgate iCar Pro | BLE | BLE variant (WiFi variant not supported here) | ⚠️ Theoretical |
| Panlong WiFi | — | WiFi-only; included so the picker labels mis-paired entries | ⚠️ Theoretical |
| BAFX 34t5 | Classic BT | Legacy ELM327 v1.5, mostly US-sold | ⚠️ Theoretical |
| Generic ELM327 (BLE) | BLE | Catch-all for unfamiliar BLE FFF0 clones | ⚠️ Theoretical |
| Generic ELM327 (Classic) | Classic BT | Catch-all for unfamiliar Classic-SPP clones | ⚠️ Theoretical |

If your adapter isn't in the list, the generic ELM327 profile picks it up automatically. Most ELM327 v1.5 / v2.1 clones work; older or exotic chips may need a longer init delay (see *Trouble connecting* in [Troubleshooting](User-en-Troubleshooting-FAQ#obd2-adapter-wont-connect)).

### Pairing an adapter

1. Turn car ignition to the "on" position (engine running or key in run).
2. Plug the adapter into the OBD2 port.
3. In Tankstellen, go to **Consumption → Trajets → Start**, or **Settings → OBD2 → Pair**.
4. Grant **Bluetooth Scan** and **Bluetooth Connect** permissions when asked (Android 12+). On older Android you grant **Location** instead — this is the OS requirement, not a tracking choice.
5. Wait ~8 seconds for the scan. The list shows every compatible adapter it finds.
6. Tap your adapter to connect. The app runs the ELM327 init handshake (ATZ, ATE0, ATL0, ATH0, ATSP0) and confirms.

### What the app reads

Once connected the app can query:

- **Odometer** — tries standard PID A6, falls back to PID 31 and manufacturer Mode 22 (VIN-based) if your car doesn't expose A6
- **Speed** (km/h), **RPM**, **engine load %**, **throttle %**
- **Instantaneous fuel flow** (L/h) — via PID 5E, or derived from MAF (mass airflow) if unavailable
- **Fuel level %**

---

**See also:** [Privacy, Profiles & Sync](User-en-Privacy-Profiles-Sync) (auto-record consent + approach test surface) · [Troubleshooting](User-en-Troubleshooting-FAQ)
**Next:** [Price History & Predictions →](User-en-Price-History-And-Predictions)
