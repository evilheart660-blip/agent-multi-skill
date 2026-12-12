#!/usr/bin/env python3
"""Dependency-free structural checks for the public repository."""
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]


class RepositoryIntegrityTests(unittest.TestCase):
    def test_catalog_has_exactly_31_unique_numbered_modules(self):
        text = (ROOT / "references/31-modules.md").read_text(encoding="utf-8")
        rows = re.findall(r"^\|\s*(\d+)\s*\|.*\|\s*(LIVE|PARTIAL|PENDING)\s*\|$", text, re.M)
        numbers = [int(number) for number, _ in rows]
        self.assertEqual(numbers, list(range(1, 32)))
        self.assertEqual(len(set(numbers)), 31)

    def test_catalog_parser_reports_31_modules(self):
        import subprocess
        result = subprocess.run(
            ["python3", str(ROOT / "scripts/modules.py"), "--counts"],
            cwd=ROOT, capture_output=True, text=True, check=True,
        )
        self.assertRegex(result.stdout, r"TOTAL\s+31")

    def test_automotive_skill_has_frontmatter_and_is_discoverable(self):
        skill_path = ROOT / "skills/automotive-cinematic-video/SKILL.md"
        skill = skill_path.read_text(encoding="utf-8")
        self.assertTrue(skill.startswith("---\n"))
        self.assertIn("name: automotive-cinematic-video", skill)
        self.assertIn("skills/automotive-cinematic-video/SKILL.md",
                      (ROOT / "README.md").read_text(encoding="utf-8"))
        self.assertIn("automotive-cinematic-video", 
                      (ROOT / "INSTALL.md").read_text(encoding="utf-8"))

    def test_preflight_is_explicitly_read_only(self):
        source = (ROOT / "scripts/preflight.py").read_text(encoding="utf-8")
        self.assertIn("Read-only", source)
        self.assertIn('"ffmpeg": True', source)
        self.assertIn('"ffprobe": True', source)


if __name__ == "__main__":
    unittest.main()
