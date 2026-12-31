#!/usr/bin/env python3
"""Summarize ports from a saved Nmap -oN file. Offline only; never scans."""
from __future__ import annotations

import argparse
import re
from pathlib import Path

PORT_LINE = re.compile(
    r"^(\d+)/(tcp|udp)\s+(open|closed|filtered|open\|filtered)\s+(\S+)(?:\s+(.*))?$"
)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("nmap_file", type=Path, help="saved Nmap -oN output")
    args = parser.parse_args()
    try:
        lines = args.nmap_file.read_text(encoding="utf-8", errors="replace").splitlines()
    except OSError as exc:
        parser.error(str(exc))

    rows = []
    for line in lines:
        match = PORT_LINE.match(line.strip())
        if match:
            port, proto, state, service, version = match.groups()
            rows.append((int(port), proto, state, service, version or ""))
    if not rows:
        print("No port rows found. Confirm this is normal Nmap -oN output.")
        return 0
    print(f"Source: {args.nmap_file} (saved output; no network activity)")
    print(f"{'PORT':<12}{'STATE':<16}{'SERVICE':<18}VERSION")
    for port, proto, state, service, version in sorted(rows):
        print(f"{port}/{proto:<7}{state:<16}{service:<18}{version}")
    print("\nReminder: inventory is not a vulnerability verdict. Verify versions and configuration.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
