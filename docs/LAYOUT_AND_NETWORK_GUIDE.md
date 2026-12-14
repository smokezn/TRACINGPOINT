# CCTV Layout & Network Planning Guide

## 1. Standard ID Naming Conventions
Consistent IDs make cross-referencing across `Sites`, `Cameras`, `Network_Topology`, `Camera_Layout`, and `Maintenance_Log` effortless:

| Entity | Format | Example |
| :--- | :--- | :--- |
| Site | `SITE-XXX` | `SITE-001` |
| Camera | `CAM-XXX` | `CAM-001` |
| Network Device | `SW-XXX`, `RTR-XXX`, `PTP-XXX`, `UPS-XXX` | `SW-001` |
| Layout Record | `LYT-XXX` | `LYT-001` |
| Service Ticket | `TKT-XXX` | `TKT-001` |

## 2. Recommended VLAN & IP Addressing Pattern
Isolating CCTV traffic from corporate/guest networks improves security and prevents broadcast storms:

- **VLAN 10 — Management / Core**: `192.168.10.0/24` (Routers, Switch Management)
- **VLAN 20 — CCTV Cameras & NVR**: `192.168.20.0/24`
  - `.1` — Default Gateway
  - `.2 – .9` — PoE / Core Switches
  - `.10 – .19` — NVR / VMS Servers
  - `.101 – .250` — IP Cameras (match last octet to `Cam_ID` where possible, e.g. `CAM-001` -> `.101`)

## 3. PoE Power Budgeting Rule of Thumb
- **802.3af (PoE)**: Up to 15.4W at switch port (typical fixed dome/bullet/turret: 5–10W).
- **802.3at (PoE+)**: Up to 30W at switch port (varifocal, heaters, ANPR, small PTZ: 12–25W).
- **802.3bt (PoE++)**: Up to 60–90W (large speed-dome PTZ, multi-sensor thermal).
- **Design Rule**: Keep total connected camera draw $\le 80\%$ of `Total_PoE_Budget_W` to allow for IR cutover spikes at dusk and cable resistance losses.

## 4. Floorplan Coordinate System (`Camera_Layout`)
- **`Grid_X_%` (0–100)**: Horizontal position from the left edge of the floorplan (`0` = far left, `100` = far right).
- **`Grid_Y_%` (0–100)**: Vertical position from the top edge of the floorplan (`0` = top, `100` = bottom).
- **`Aim_Bearing_Deg` (0–360)**: Compass direction the lens faces (`0°` = North/Up, `90°` = East/Right, `180°` = South/Down, `270°` = West/Left).
