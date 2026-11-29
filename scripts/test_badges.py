#!/usr/bin/env python3
"""Exercise the badge renderer and the separate coverage denominators."""
import tempfile
import unittest
from pathlib import Path
from xml.etree import ElementTree as ET

from generate_badges import derive, generate_badge

class BadgeTests(unittest.TestCase):
    def claim(self, status):
        return {"status": status, "evidence": [] if status == "none" else ["evidence.md"]}

    def derive_states(self, states):
        with tempfile.TemporaryDirectory() as tmp:
            directory = Path(tmp)
            (directory / "evidence.md").write_text("test")
            data = {
                "research": self.claim("resolved"),
                "lean_main": self.claim("resolved"),
                "extensions": [{"id": f"objective-{i}", "title": f"Objective {i}",
                                "research": self.claim(rs), "lean": self.claim(ls)}
                               for i, (rs, ls) in enumerate(states)]
            }
            return derive(directory, data)

    def test_independent_denominators(self):
        specs = self.derive_states([("resolved", "resolved")]*3 + [("open", "none")]*2)
        self.assertEqual(specs["extensions"], ("", "partial", 3, 5))
        self.assertEqual(specs["lean-extensions"], ("Extensions", "resolved", 3, 3))

    def test_partial_and_open(self):
        specs = self.derive_states([("resolved", "resolved"), ("resolved", "partial"), ("partial", "partial")])
        self.assertEqual(specs["extensions"], ("", "partial", 2, 3))
        self.assertEqual(specs["lean-extensions"], ("Extensions", "partial", 1, 2))
        self.assertEqual(self.derive_states([("resolved", "open")])["lean-extensions"],
                         ("Extensions", "open", 0, 1))

    def test_no_attempt_and_no_established(self):
        self.assertEqual(self.derive_states([("resolved", "none")])["lean-extensions"],
                         ("Extensions", "none", 0, 1))
        self.assertEqual(self.derive_states([("open", "partial")])["lean-extensions"],
                         ("Extensions", "none", None, None))
        self.assertEqual(self.derive_states([])["lean-main"], ("", "resolved", None, None))

    def test_invalid_claims(self):
        with self.assertRaises(ValueError):
            self.derive_states([("open", "resolved")])
        for bad in [("Main", "resolved", 2, 3), ("Extensions", "partial", 3, 3),
                    ("Extensions", "partial", 0, 0), ("", "open", 1, 5),
                    ("", "partial", 7, 5), ("Unknown", "open", None, None)]:
            with self.assertRaises(ValueError):
                generate_badge(*bad)

    def test_deterministic_svg_and_wide_counts(self):
        ns = {"s": "http://www.w3.org/2000/svg"}
        for scope in ("", "Main", "Extensions"):
            for status, n, d in (("resolved", 100, 100), ("partial", 3, 15),
                                 ("open", 0, 100), ("none", 0, 100)):
                a = generate_badge(scope, status, n, d)
                self.assertEqual(a, generate_badge(scope, status, n, d))
                doc = ET.fromstring(a)
                self.assertEqual(doc.attrib["height"], "20")
                self.assertEqual(doc.attrib["viewBox"], f'0 0 {doc.attrib["width"]} 20')
                self.assertIn(f"{n}/{d}", doc.attrib["aria-label"])
                self.assertIn("prefers-color-scheme:dark", a)
                self.assertFalse(doc.findall(".//s:script", ns))
                self.assertFalse(doc.findall(".//s:image", ns))
                self.assertEqual(len(doc.findall(".//s:text", ns)), 3 if scope else 2)

if __name__ == "__main__":
    unittest.main()
