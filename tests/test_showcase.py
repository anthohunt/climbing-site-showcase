"""Checks for the showcase documentation (standard library only)."""

import re
import subprocess
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
READMES = [ROOT / "README.md", ROOT / "README.fr.md"]
SVG_NS = "{http://www.w3.org/2000/svg}"
IMAGE = re.compile(r"!\[([^\]]*)\]\(([^)\s]+)\)")


def images(path):
    return IMAGE.findall(path.read_text(encoding="utf-8"))


def tracked_text_files():
    out = subprocess.run(
        ["git", "ls-files"], cwd=ROOT, capture_output=True, text=True, check=True
    ).stdout.split()
    skip = {"tests/test_showcase.py", "docs/audit-0212.md", "docs/revue-0212.FINI.md"}
    return [
        ROOT / f
        for f in out
        if f.endswith((".md", ".svg", ".yml")) and f not in skip
    ]


class ReadmeTests(unittest.TestCase):
    def test_local_images_exist(self):
        for readme in READMES:
            for _, src in images(readme):
                if not src.startswith("http"):
                    self.assertTrue((ROOT / src).is_file(), f"{readme.name}: {src}")

    def test_images_have_alt_text(self):
        for readme in READMES:
            for alt, src in images(readme):
                self.assertGreater(len(alt.strip()), 20, f"{readme.name}: {src}")

    def test_both_readmes_show_the_same_images(self):
        en, fr = (sorted(src for _, src in images(r)) for r in READMES)
        self.assertEqual(en, fr)

    def test_language_switch_links(self):
        self.assertIn("[Français](README.fr.md)", READMES[0].read_text(encoding="utf-8"))
        self.assertIn("[English](README.md)", READMES[1].read_text(encoding="utf-8"))

    def test_same_section_count(self):
        en, fr = (
            len(re.findall(r"^## ", r.read_text(encoding="utf-8"), re.M)) for r in READMES
        )
        self.assertEqual(en, fr)

    def test_french_readme_leads_with_french_visuals(self):
        first = [src for _, src in images(READMES[1])][:1]
        self.assertEqual(first, ["docs/demo.fr.webp"])


class DiagramTests(unittest.TestCase):
    def test_svgs_are_valid_and_labelled(self):
        for svg in sorted((ROOT / "docs").glob("*.svg")):
            root = ET.parse(svg).getroot()
            title = root.find(f"{SVG_NS}title")
            desc = root.find(f"{SVG_NS}desc")
            self.assertIsNotNone(title, svg.name)
            self.assertIsNotNone(desc, svg.name)
            self.assertNotIn("gym", title.text.lower(), svg.name)
            self.assertEqual(root.get("role"), "img", svg.name)


class PrivacyTests(unittest.TestCase):
    PATTERNS = {
        "e-mail address": re.compile(r"[\w.+-]+@[\w-]+\.[\w.]+"),
        "local path": re.compile(r"(/home/|/Users/|[A-Z]:\\\\)"),
        "IPv4 address": re.compile(r"\b(?:\d{1,3}\.){3}\d{1,3}\b"),
        "API key": re.compile(r"(sk-[A-Za-z0-9]{20,}|eyJ[A-Za-z0-9_-]{20,})"),
    }

    def test_no_private_data_in_tracked_files(self):
        for path in tracked_text_files():
            text = path.read_text(encoding="utf-8")
            for label, pattern in self.PATTERNS.items():
                self.assertIsNone(pattern.search(text), f"{label} in {path.name}")


if __name__ == "__main__":
    unittest.main()
