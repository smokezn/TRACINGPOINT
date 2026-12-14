# CCTV Field Survey, Commissioning & Handover Checklist

Use this checklist on-site to capture all required details for **Sites**, **Cameras**, **Network_Topology**, and **Camera_Layout**.

## 1. Pre-Visit & Site Intake
- [ ] Confirm `Site_ID`, `Site_Name`, client contact, and physical address / GPS coordinates.
- [ ] Obtain site floorplan or satellite screenshot for `Camera_Layout` (`Grid_X_%`, `Grid_Y_%`) mapping.
- [ ] Verify power availability (mains, UPS/inverter backup, solar/battery) and rack/cabinet space.
- [ ] Confirm WAN/ISP type (Fiber, LTE/5G, Starlink, DSL) and remote access policy (VPN, P2P, DDNS).

## 2. Physical Camera & Layout Capture
- [ ] Assign unique `Cam_ID` (`CAM-001`, `CAM-002`, ...) and label physical cable ends + junction boxes.
- [ ] Record mounting height (`m`), lens focal length (`mm`), and compass aim bearing (`0–360°`).
- [ ] Document target coverage zone (entry gate, perimeter, POS, loading bay) and detection range (`m`).
- [ ] Note any obstructions or blind spots (tree foliage, glare/backlight, signage, pillars).
- [ ] Measure cable run length (`m`) and record cable type (`Cat6 UTP`, `Cat6a STP`, `Fiber SM`, etc.) and conduit/pathway.
- [ ] Verify weatherproofing (IP66/IP67 glands, drip loops, silicone seal on outdoor junction boxes).

## 3. Network, PoE & NVR/VMS Verification
- [ ] Assign static IP or DHCP reservation per site VLAN plan; record `MAC_Address` and `Serial_Number`.
- [ ] Confirm PoE standard (`802.3af/at/bt`) and verify total switch PoE wattage stays under **80%** of switch budget.
- [ ] Test every cable run (wiremap / continuity / PoE load test) and document switch port mapping.
- [ ] Configure NTP time sync on NVR and all cameras (critical for evidentiary timestamps).
- [ ] Verify recording schedule (continuous vs. motion/smart events), bitrates, and retention days against `Storage_TB`.
- [ ] Test night/IR performance, WDR/BLC settings, and remote viewing via approved method.

## 4. Handover & Documentation
- [ ] Store NVR/camera credentials in the team password vault and record only the `Vault_Ref` ID in `Sites`.
- [ ] Update all 5 tabs in `Tracing_Point_Ss_CCTV_Technician_Workbook.xlsx` (or site CSVs).
- [ ] Log any open snags or pending parts in `Maintenance_Log`.
