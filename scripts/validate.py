#!/usr/bin/env python3
"""Validate Agent-Multi-Skill metadata and the canonical 31-module catalog."""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parent.parent
SKILL = ROOT / "SKILL.md"
CATALOG = ROOT / "references" / "31-modules.md"
ROW = re.compile(r"^\|\s*(\d+)\s*\|\s*([^|]+?)\s*\|.*\|\s*(LIVE|PARTIAL|PENDING)\s*\|\s*$")
EXPECTED = set(range(1, 32))


def fail(message):
    print(f"FAIL: {message}", file=sys.stderr)
    return False


def frontmatter_errors(text):
    errors = []
    if not text.startswith("---\n"):
        return ["SKILL.md must begin with YAML frontmatter"]
    parts = text.split("---", 2)
    if len(parts) < 3:
        return ["YAML frontmatter closing delimiter is missing"]
    block = parts[1]
    top_level = set()
    metadata_indent = None
    metadata_children = set()
    for line in block.splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        indent = len(line) - len(line.lstrip())
        match = re.match(r"^\s*([A-Za-z0-9_-]+)\s*:", line)
        if not match:
            continue
        key = match.group(1)
        if indent == 0:
            top_level.add(key)
            metadata_indent = indent if key == "metadata" else metadata_indent
        elif metadata_indent is not None and indent >= 2:
            metadata_children.add(key)
    for key in ("version", "author", "category"):
        if key in top_level:
            errors.append(f"'{key}' must be nested under metadata")
        if key not in metadata_children:
            errors.append(f"metadata.{key} is missing")
    if "name" not in top_level or "description" not in top_level:
        errors.append("top-level name and description are required")
    return errors


def catalog_rows(path):
    rows = []
    for line in path.read_text(encoding="utf-8").splitlines():
        match = ROW.match(line)
        if match:
            rows.append((int(match.group(1)), match.group(2).strip(), match.group(3)))
    return rows


def main():
    errors = []
    if not SKILL.exists() or not CATALOG.exists():
        return 1 if fail("SKILL.md or references/31-modules.md is missing") else 1
    skill_text = SKILL.read_text(encoding="utf-8")
    errors.extend(frontmatter_errors(skill_text))
    rows = catalog_rows(CATALOG)
    ids = [row[0] for row in rows]
    if len(rows) != 31:
        errors.append(f"expected 31 catalog rows, found {len(rows)}")
    if set(ids) != EXPECTED:
        errors.append(f"module IDs must be exactly 1–31; found {sorted(set(ids))}")
    if len(ids) != len(set(ids)):
        errors.append("duplicate module IDs found")
    for number in EXPECTED:
        if not re.search(rf"^\|\s*{number}\s*\|", skill_text, re.M):
            errors.append(f"SKILL.md is missing module {number}")
    if errors:
        for error in errors:
            print(f"FAIL: {error}", file=sys.stderr)
        return 1
    counts = {status: sum(row[2] == status for row in rows)
              for status in ("LIVE", "PARTIAL", "PENDING")}
    print("PASS: frontmatter metadata is correctly nested")
    print(f"PASS: {len(rows)} unique modules (IDs 1–31)")
    print("Status defaults: " + ", ".join(f"{key}={value}" for key, value in counts.items()))
    print("Note: status defaults are not proof of host tool availability.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
