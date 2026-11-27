#!/usr/bin/env python3
"""Print or filter the Agent-Multi-Skill module table.

Data is parsed from references/31-modules.md so there is exactly one source of truth.

Usage:
    modules.py                 # all 31 modules
    modules.py --status LIVE   # only LIVE
    modules.py --group 5       # only section 5
    modules.py --search voice  # name/description substring
"""
import argparse
import re
import sys
from pathlib import Path

REF = Path(__file__).resolve().parent.parent / "references" / "31-modules.md"
ROW = re.compile(r"^\|\s*(\d+)\s*\|\s*(.+?)\s*\|\s*(.+?)\s*\|\s*(LIVE|PARTIAL|PENDING)\s*\|$")


def load():
    if not REF.exists():
        sys.exit(f"missing catalog: {REF}")
    rows, group = [], None
    for line in REF.read_text(encoding="utf-8").splitlines():
        if line.startswith("## "):
            group = line[3:].strip()
        m = ROW.match(line)
        if m:
            rows.append(
                {
                    "num": int(m.group(1)),
                    "name": m.group(2),
                    "desc": m.group(3),
                    "status": m.group(4),
                    "group": group,
                }
            )
    return rows


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--status", choices=["LIVE", "PARTIAL", "PENDING"])
    ap.add_argument("--group", help="section number prefix, e.g. 5")
    ap.add_argument("--search")
    ap.add_argument("--counts", action="store_true")
    a = ap.parse_args()

    rows = load()
    if not rows:
        sys.exit("catalog parsed zero modules — check the table format in references/31-modules.md")

    if a.counts:
        for st in ("LIVE", "PARTIAL", "PENDING"):
            print(f"{st:<8} {sum(r['status'] == st for r in rows)}")
        print(f"{'TOTAL':<8} {len(rows)}")
        return

    if a.status:
        rows = [r for r in rows if r["status"] == a.status]
    if a.group:
        rows = [r for r in rows if (r["group"] or "").startswith(a.group)]
    if a.search:
        q = a.search.lower()
        rows = [r for r in rows if q in r["name"].lower() or q in r["desc"].lower()]

    for r in rows:
        print(f"{r['num']:>2}  {r['status']:<8} {r['name']:<42} {r['desc'][:78]}")
    print(f"\n{len(rows)} module(s)", file=sys.stderr)


if __name__ == "__main__":
    main()
