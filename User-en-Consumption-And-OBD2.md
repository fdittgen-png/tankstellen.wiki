# Consumption Tracking & OBD2

The "Smarter drive" half of the slogan. Every litre you don't burn is money saved and CO₂ avoided.

## Fill-up log

Under the **Consumption** tab (enable it in **Settings → Show consumption**), tap **➕ Add fill-up**. Enter:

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

Starting with v5.0, each fill-up gets a badge comparing your **L/100 km** to a rolling average of your last three same-fuel fill-ups:

| Delta | Badge | Meaning |
|---|---|---|
| ≥ 3 % **better** | 🟢 Improving | You burned noticeably less than your baseline |
| within ±3 % | ⚪ Stable | Roughly the same as usual |
| ≥ 3 % **worse** | 🟠 Worsening | You used more — check tyre pressure, driving style, cold weather, roof box |

**Learning phase**: the badge only shows after you have at least 4 fill-ups of the same fuel type, so the rolling average is meaningful.

## OCR pump display

Instead of typing, tap the **📷 Scan** button and point the camera at the pump display. The app reads the 7-segment digits and pre-fills:

- Litres dispensed
- Total cost
- Price per litre
- Pump number (if shown)

Works best with a stable phone, clear lighting, and horizontal framing. If any value looks wrong, tap to edit — the scan is a shortcut, not a lock.

## OBD2 adapter

An **OBD2 adapter** is a small device that plugs into your car's diagnostic port (usually under the dashboard) and exposes real-time engine data over Bluetooth: RPM, speed, fuel flow rate, MAF, engine load, and the accurate **odometer**.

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

If your adapter isn't in the list, the generic ELM327 profile picks it up automatically. Most ELM327 v1.5 / v2.1 clones work; older or exotic chips may need a longer init delay (see *Trouble connecting* below).

### Pairing an adapter

1. Turn car ignition to the "on" position (engine running or key in run).
2. Plug the adapter into the OBD2 port.
3. In Tankstellen, go to **Consumption → Add fill-up → Odometer via OBD2** (or **Settings → OBD2 → Pair**).
4. Grant **Bluetooth Scan** and **Bluetooth Connect** permissions when asked (Android 12+). On older Android you grant **Location** instead — this is the OS requirement, not a tracking choice.
5. Wait ~8 seconds for the scan. The list shows every compatible adapter it finds.
6. Tap your adapter to connect. The app runs the ELM327 init handshake (ATZ, ATE0, ATL0, ATH0, ATSP0) and confirms.

### What the app reads

Once connected the app can query:

- **Odometer** — tries standard PID A6, falls back to PID 31 and manufacturer Mode 22 (VIN-based) if your car doesn't expose A6
- **Speed** (km/h), **RPM**, **engine load %**, **throttle %**
- **Instantaneous fuel flow** (L/h) — via PID 5E, or derived from MAF (mass airflow) if unavailable
- **Fuel level %**

### When to use it

- **Logging a fill-up** — tap **Read odometer** so you don't need to look at the dashboard
- **Trip recording** *(planned)* — a live session that logs speed/RPM/fuel flow to build a detailed trip summary

### Trouble connecting

If the scan shows nothing:

- Car ignition is off → turn it on.
- Adapter isn't powered → the blue LED should be solid. Re-seat it.
- Bluetooth is off on the phone → turn on.
- Old clone ELM327 needs a longer init delay → wait 30 s, retry.

If the scan finds the adapter but the connection fails with "**Unresponsive**": try a different fuel port (some cars have two), or turn the ignition fully to "engine start" for a moment.

See [Troubleshooting](User-en-Troubleshooting-FAQ) for more fixes.

---

**Next:** [Price History & Predictions →](User-en-Price-History-And-Predictions)
