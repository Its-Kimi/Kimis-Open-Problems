#!/usr/bin/env python3
"""Exercise the badge renderer and the separate coverage denominators."""
import re
import tempfile
import unittest
from pathlib import Path
from xml.etree import ElementTree as ET

from generate_badges import derive, generate_badge, PALETTES, srgb_hex, text_catalogue_row, build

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

    def test_color_fallback_and_contrast(self):
        def luminance(h):
            channels = [int(h[i:i+2],16)/255 for i in (1,3,5)]
            linear = [v/12.92 if v<=.04045 else ((v+.055)/1.055)**2.4 for v in channels]
            return sum(x*y for x,y in zip(linear,(.2126,.7152,.0722)))
        for status, colors in PALETTES.items():
            bg,fg,db,df = map(srgb_hex, colors)
            for a,b in ((bg,fg),(db,df)):
                values = sorted((luminance(a),luminance(b)))
                self.assertGreaterEqual((values[1]+.05)/(values[0]+.05),4.5)
            svg=generate_badge("Main",status)
            for value in (bg,fg,db,df):
                self.assertIn(value,svg)
                self.assertRegex(svg,r"#[0-9a-f]{6};(?:fill|stroke):oklch")
            fallback=re.sub(r"(?:fill|stroke):oklch\([^)]*\);","",svg)
            doc=ET.fromstring(fallback)
            rect=doc.find("{http://www.w3.org/2000/svg}rect")
            self.assertEqual(rect.attrib["fill"],bg)
            self.assertNotIn("stroke",rect.attrib)
            self.assertNotIn(".pill{stroke:",fallback)
            self.assertNotIn("oklch(",fallback)

    def test_text_rows_have_all_statuses(self):
        specs=self.derive_states([("resolved","resolved")]*3+[("open","none")]*2)
        row=text_catalogue_row("example",{"title":"Example","field":"Mathematics"},specs)
        self.assertIn("| Resolved | Partial · 3/5 | Resolved | Resolved · 3/3 |",row)
        self.assertNotIn("![",row)
        self.assertNotIn("<br>",row)
        self.assertIn("raw.githubusercontent.com",text_catalogue_row("example",{"title":"Example","field":"Mathematics"},specs,raw=True))

if __name__ == "__main__":
    unittest.main()
