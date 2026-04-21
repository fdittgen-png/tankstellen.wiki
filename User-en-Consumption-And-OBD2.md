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

Tankstellen recognises these adapters automatically:

- **vLinker FS** (Bluetooth Classic SPP) — recommended, cheap, reliable
- **vLinker FD/MC** (BLE)
- **OBDLink MX+** (BLE, the gold standard, more expensive)
- **Carista OBD2** (BLE)
- **Veepeak BLE+**
- **Generic ELM327** (BLE or Classic) — cheap clones

Any ELM327-compatible adapter should work; specific models are auto-detected so the app can apply the right init delays.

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
