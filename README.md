# Tracing Point Ss — CCTV Site, Network & Layout Management

A standardized, field-ready repository for CCTV technicians to document, manage, and audit multi-site camera deployments, IP/PoE network topologies, physical camera layouts, and maintenance tickets.

## Repository Structure

```text
Tracing-Point-Ss/
├── workbook/
│   └── Tracing_Point_Ss_CCTV_Technician_Workbook.xlsx   # Master multi-tab Excel workbook
├── templates/
│   ├── sites.csv                                        # Site & NVR/VMS registry template
│   ├── cameras.csv                                      # Camera inventory & optics specs
│   ├── network_topology.csv                             # Switches, VLANs, PoE budgets & uplinks
│   ├── camera_layout.csv                                # Floorplan X/Y%, bearing, cable runs & blind spots
│   └── maintenance_log.csv                              # Faults, preventive maintenance & firmware log
├── docs/
│   ├── DSS_V8_HOW_TO_GUIDE.md                           # Dahua DSS Pro V8 onboarding & config guide
│   ├── FIELD_SURVEY_CHECKLIST.md                        # On-site survey, commissioning & handover checklist
│   └── LAYOUT_AND_NETWORK_GUIDE.md                      # IP/VLAN planning, PoE budgeting & FOV reference
├── scripts/
│   └── validate_csv_templates.py                        # Validates CSV schemas and duplicate IDs
├── .gitignore
└── README.md
```

## Quick Start

1. **Using the Master Workbook (`workbook/Tracing_Point_Ss_CCTV_Technician_Workbook.xlsx`)**
   - Open in Microsoft Excel or LibreOffice Calc.
   - Review the **Dashboard** tab — KPIs and status breakdowns calculate automatically from the entry tabs.
   - Clear or overwrite row 5 (`[Example]`) on each entry tab (`Sites`, `Cameras`, `Network_Topology`, `Camera_Layout`, `Maintenance_Log`) before entering production site data.
   - Use the built-in dropdown lists for `Camera_Type`, `Power_Source`, `Status`, `Device_Role`, `Cable_Type`, `Priority`, and `Issue_Category`.

2. **Using CSV Templates for Git-Tracked Site Records**
   - Duplicate the CSV files in `templates/` into a site-specific folder (e.g., `sites/SITE-001/`).
   - Run the validator before committing:
     ```bash
     python3 scripts/validate_csv_templates.py templates/
     ```

## Security & Credential Hygiene

- **Never commit plaintext passwords, NVR admin credentials, Wi-Fi PSKs, or private VPN keys** to this repository.
- Use the `Notes / Vault_Ref` column in `Sites` to store a reference ID pointing to your password manager or encrypted vault.

## Pushing This Repository to GitHub

This repository is already initialized with Git (`main` branch). To push it to your GitHub account:

```bash
# 1. Create a new empty repository named "Tracing-Point-Ss" on GitHub (do not initialize with README)
# 2. Link the remote and push:
git remote add origin https://github.com/<YOUR_USERNAME>/Tracing-Point-Ss.git
git push -u origin main
```
