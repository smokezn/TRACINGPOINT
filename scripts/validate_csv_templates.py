#!/usr/bin/env python3
"""Validate Tracing Point Ss CSV templates for schema consistency and duplicate IDs."""

import csv
import pathlib
import sys

EXPECTED_PRIMARY_KEYS = {
    "sites.csv": "Site_ID",
    "cameras.csv": "Cam_ID",
    "network_topology.csv": "Device_ID",
    "camera_layout.csv": "Layout_Ref",
    "maintenance_log.csv": "Ticket_ID",
}


def validate_dir(target_dir: pathlib.Path) -> int:
    errors = 0
    for fname, pk_col in EXPECTED_PRIMARY_KEYS.items():
        fpath = target_dir / fname
        if not fpath.exists():
            print(f"[ERROR] Missing template: {fpath}")
            errors += 1
            continue

        with open(fpath, newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            if not reader.fieldnames or pk_col not in reader.fieldnames:
                print(f"[ERROR] {fname}: missing primary key column '{pk_col}'")
                errors += 1
                continue

            seen_ids = set()
            row_count = 0
            for idx, row in enumerate(reader, start=2):
                row_count += 1
                pk_val = (row.get(pk_col) or "").strip()
                if not pk_val:
                    print(f"[WARN] {fname} row {idx}: empty {pk_col}")
                elif pk_val in seen_ids:
                    print(f"[ERROR] {fname} row {idx}: duplicate {pk_col} '{pk_val}'")
                    errors += 1
                else:
                    seen_ids.add(pk_val)

            print(f"[OK] {fname}: {len(reader.fieldnames)} columns, {row_count} data row(s)")

    return 1 if errors else 0


if __name__ == "__main__":
    folder = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else pathlib.Path("templates")
    sys.exit(validate_dir(folder))
