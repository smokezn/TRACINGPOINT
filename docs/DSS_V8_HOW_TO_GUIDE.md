# Dahua DSS Pro V8 (DSS 8) — Technician How-To Guide

Quick-reference field guide for onboarding, configuring, and maintaining sites on **Dahua DSS Professional V8 (DSS 8)** alongside the **Tracing Point Ss** workbook.

## Official Manuals & References
- [Dahua DSS Professional Official Downloads & Manuals](https://software.dahuasecurity.com/en/download/detail/62) (PC Client, Web Client, DSS Agile 8 App, Quick Deployment Manuals)
- [DSS Professional V8.2.0 User's Manual (PDF)](https://www.dahua.market/software/DSS-Professional_UsersManual_V8.2.0_20221222.pdf)
- [Dahua Wiki: Add Device](https://dahuawiki.com/DSS/V8/DSS_Pro/Instruction/Add_Device)
- [Dahua Wiki: Add Device via P2P](https://dahuawiki.com/DSS/V8/DSS_Pro/Instruction/Add_Device_via_P2P)
- [Dahua Wiki: Device Configuration](https://dahuawiki.com/DSS/V8/DSS_Pro/Instruction/Device_Configuration)
- [Dahua Wiki: User & Role Management](https://dahuawiki.com/DSS/V8/DSS_Pro/Instruction/User_Management)

---

## 1. Adding a Site / Device to DSS Pro V8

### Option A: IP Address / Domain Mode (LAN or VPN)
1. Log in to **DSS Pro Client** and open **Configurations > Device** (or click the **Wrench** icon > **Basic Config > Device**).
2. Click **+ Add**.
3. Select **Add Mode: IP Address** (or Domain), then enter the device IP, port, username, and password.
4. Enter a clear **Device Name** (match `Site_ID` / `Site_Name` in the `Sites` tab), select **Device Type**, and set the **Time Zone**.
5. Click **OK** and verify the status indicator turns **Online** (green).

### Option B: Auto-Register (Recommended for Remote / Multi-Site over WAN)
- Configure **Auto-Register** on the NVR/IP camera first, pointing to the DSS Pro server's public WAN IP or mapped domain name.
- Auto-Register supports large multi-site deployments (>32 devices) as well as access control and alarm controllers.
- If the DSS server sits behind NAT on a local network, map its LAN IP to a WAN IP or domain name in DSS platform network settings.

### Option C: P2P Mode (Quick Remote Access)
1. Ensure **P2P** is enabled and **Online** on the NVR/camera.
2. In DSS Pro Client, go to **Wrench Icon > Basic Config > Device > + Add**.
3. Set **Add Mode** to **P2P**, then enter the device **Serial Number (SN)**, **Username**, and **Password**.
4. Name the device, click **OK**, and confirm the green **Online** status.
5. Open **Home > Monitoring Center** and double-click the device to pull up live view.
   > **Note:** P2P mode is typically limited in device count and supports local NVR playback and alarm-triggered recording rather than continuous 24/7 central DSS server recording.

### Option D: RTSP Stream (Encoders / Third-Party Streams)
- Select **RTSP** as the Add Mode, set the device name, type, and channel count, then edit the **Video Channel** settings (gear icon) to enter the RTSP URL.

### Troubleshooting: Device Added, No Cameras Visible
1. Click **Edit** on the added device.
2. Open **Video Channels** and click **Get Info** (or manually select device features under **Features**).
3. Wait for DSS to refresh the channel tree, then click **OK**.

---

## 2. Device, Recording & Channel Configuration

Navigate to **Home > Configuration > Device > Device Configuration** and select a device/channel in the center Device Tree:

1. **Configuration**: Configure **Smart Plan** / Intelligent Analysis (IVS, perimeter, SMD) on supported devices.
2. **Event Information**: Review and bind device event triggers.
3. **Recording Information**: Add or modify recording schedules (continuous or motion/alarm-based).
4. **Record Retrieval**: Configure automated backup so recordings stored on edge NVRs/SD cards upload to the DSS server for redundancy.
5. **Recording Storage Config**: Set the video **retention period** for recordings stored on the DSS server (oldest footage overwrites automatically when storage fills).
6. **Channel Bind**: Bind a video channel to an alarm input, ANPR camera, access control door, or another overview camera so associated video pops up automatically when an event triggers.

---

## 3. User Roles & Permissions

1. From **Home**, click **User**.
2. **Create a Role**: Select **Role > Add**, name the role (or copy from an existing role), and assign:
   - **Device Permissions** (which sites/cameras the role can see)
   - **Control Permissions** (PTZ, playback, export, talk)
   - **Menu Permissions** (access to Monitoring Center, Playback, Configuration, etc.)
3. **Create a User**: Select **User > Add**, enter username/password, apply password expiration/change policies, and assign the user to the appropriate **Role**.

---

## 4. Mapping DSS V8 Fields to `Tracing Point Ss`

| DSS Pro V8 Field | Workbook Tab & Column |
| :--- | :--- |
| Device Name / Site | `Sites` -> `Site_Name` / `Site_ID` |
| NVR IP / Domain / P2P | `Sites` -> `NVR_IP_Address` & `Remote_Access` |
| DSS Storage Retention | `Sites` -> `Storage_TB` & `Retention_Days` |
| Camera Channel / SN / MAC / IP | `Cameras` -> `Cam_ID`, `Serial_Number`, `MAC_Address`, `IP_Address` |
| Channel Bind / Smart Plan Notes | `Cameras` -> `Notes` / `Camera_Layout` -> `Target_Coverage_Zone` |
