#!/usr/bin/env python3
"""Exercise the badge renderer and the separate coverage denominators."""
import re
import json
import tempfile
import unittest
from pathlib import Path
from xml.etree import ElementTree as ET

from generate_badges import derive, generate_badge, PALETTES, srgb_hex, text_catalogue_row, build, load_status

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

    def test_multiple_problem_build_and_unregistered_problem(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp)
            (root/"problems").mkdir()
            def marker(name, body="old"):
                return f"<!-- BEGIN GENERATED {name} -->\n\n{body}\n\n<!-- END GENERATED {name} -->\n"
            def disclosure(name):
                return "<details>\n<summary>For agents and automated readers</summary>\n\n"+marker(name)+"\n</details>\n"
            (root/"README.md").write_text(marker("CATALOGUE")+marker("COUNT LEGEND")+disclosure("TEXT CATALOGUE"),encoding="utf-8")
            (root/"llms.txt").write_text(marker("TEXT CATALOGUE")+marker("PROBLEM RESOURCES"),encoding="utf-8")
            cases=[("alpha",[], "none"),("beta",[("resolved","resolved")]*3+[("open","none")]*2,"resolved"),
                   ("gamma",[("open","partial")],"partial")]
            for slug, states, main in cases:
                directory=root/"problems"/slug
                directory.mkdir()
                (directory/"evidence.md").write_text("Evidence",encoding="utf-8")
                data={"title":slug.title(),"field":"Mathematics","research":self.claim("resolved"),
                      "lean_main":self.claim(main),"extensions":[
                          {"id":f"objective-{i}","title":f"Objective {i}",
                           "research":self.claim(rs),"lean":self.claim(ls)}
                          for i,(rs,ls) in enumerate(states)]}
                (directory/"status.json").write_text(json.dumps(data),encoding="utf-8")
                resources = {"paper": None, "audit": None, "resources": []}
                if slug == "beta":
                    (directory/"paper.md").write_text("Canonical source")
                    (directory/"paper.pdf").write_bytes(b"fixture")
                    resources["paper"] = {"markdown":"paper.md", "pdf":"paper.pdf", "includes_extensions":True}
                    resources["audit"] = "evidence.md"
                if slug == "gamma":
                    (directory/"working notes.md").write_text("Draft")
                    resources["paper"] = {"markdown":"working notes.md", "pdf":None}
                (directory/"resources.json").write_text(json.dumps(resources),encoding="utf-8")
                # Include optional markers even for the uninvestigated case.
                (directory/"README.md").write_text("# "+data["title"]+"\n\n"+marker("PUBLICATION NAV")+marker("SECTION NAV")+"".join(marker("BADGE "+key)
                      for key in ("research","extensions","lean-main","lean-extensions"))+
                      "## Research materials and references\n\n"+disclosure("STATUS SUMMARY").replace("</details>",marker("AGENT NAV")+"</details>"),encoding="utf-8")
                if slug == "beta":
                    (directory/"lean").mkdir()
                    (directory/"lean/README.md").write_bytes(
                        ("# Lean notes\n"+marker("STATUS SUMMARY")+"\nPreserve prose.\n").replace("\n","\r\n").encode())
            outputs=build(root)
            visual=outputs[root/"README.md"].decode()
            index=outputs[root/"llms.txt"].decode()
            self.assertIn("| Alpha",visual.replace("[Alpha]","Alpha"))
            self.assertIn("| Resolved | Partial · 3/5 | Resolved | Resolved · 3/3 |",index)
            self.assertIn("| Resolved | — | — | — |",index)
            self.assertIn("### Alpha",index)
            self.assertIn("### Beta",index)
            self.assertIn("### Gamma",index)
            self.assertIn("working%20notes.md",index)
            self.assertEqual(index.count("[Paper + extensions (PDF)]"),1)
            self.assertEqual(index.count("[Paper + extensions (Markdown)]"),1)
            self.assertEqual(index.count("[Paper (PDF)]"),0)
            self.assertEqual(index.count("[Paper (Markdown)]"),1)
            self.assertEqual(index.count("[Lean project]"),1)
            self.assertIn("completed / investigated",visual)
            alpha_text = outputs[root/"problems/alpha/README.md"].decode()
            self.assertNotIn("Paper (PDF)",alpha_text)
            self.assertNotIn("Paper (Markdown)",alpha_text)
            self.assertIn("[Research materials](#research-materials-and-references)",alpha_text)
            self.assertNotIn("[Extensions](#extensions)",alpha_text)
            beta_text = outputs[root/"problems/beta/README.md"].decode()
            self.assertLess(beta_text.index("Paper + extensions (PDF)"), beta_text.index("Paper + extensions (Markdown)"))
            self.assertIn("Raw canonical paper + extensions",beta_text)
            self.assertIn("[Paper (Markdown)]",outputs[root/"problems/gamma/README.md"].decode())
            self.assertNotIn(root/"assets/badges/alpha/extensions.svg",outputs)
            self.assertIn("**Research:** Resolved · **Extensions:** —",outputs[root/"problems/alpha/README.md"].decode())
            beta=root/"problems/beta"
            self.assertIn("**Extensions:** Partial · 3/5",outputs[beta/"README.md"].decode())
            self.assertIn("**Lean — Extensions:** Resolved · 3/3",outputs[beta/"README.md"].decode())
            self.assertIn(b"**Lean",outputs[beta/"lean/README.md"])
            self.assertIn("Resolved · 3/3",outputs[beta/"lean/README.md"].decode())
            self.assertNotIn("**Research:**",outputs[beta/"lean/README.md"].decode())
            self.assertTrue(outputs[beta/"lean/README.md"].endswith(b"Preserve prose.\r\n"))
            for path, data in outputs.items():
                path.parent.mkdir(parents=True,exist_ok=True)
                path.write_bytes(data)
            self.assertEqual(outputs,build(root))
            root_readme = root/"README.md"
            saved_root = root_readme.read_bytes()
            root_readme.write_text(root_readme.read_text().replace("<details>", "<details open>"), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "closed details"):
                build(root)
            root_readme.write_bytes(saved_root)
            root_readme.write_bytes(saved_root+b"\n## Extra section\n")
            with self.assertRaisesRegex(ValueError, "must be the final section"):
                build(root)
            root_readme.write_bytes(saved_root)
            landing = beta/"README.md"
            saved_landing = landing.read_bytes()
            landing.write_text(landing.read_text().replace("## Research materials and references", "## References"), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "must follow primary content"):
                build(root)
            landing.write_bytes(saved_landing)
            resources_path = beta/"resources.json"
            original_resources = resources_path.read_bytes()
            resource_data = json.loads(original_resources)
            resource_data["paper"]["includes_extensions"] = "true"
            resources_path.write_text(json.dumps(resource_data))
            with self.assertRaisesRegex(ValueError, "includes_extensions must be a boolean"):
                build(root)
            resource_data["paper"]["includes_extensions"] = False
            resources_path.write_text(json.dumps(resource_data))
            plain=build(root)
            self.assertIn("[Paper (PDF)]",plain[beta/"README.md"].decode())
            self.assertNotIn("Paper + extensions",plain[beta/"README.md"].decode())
            resource_data["paper"]["markdown"] = "../alpha/evidence.md"
            resources_path.write_text(json.dumps(resource_data))
            with self.assertRaisesRegex(ValueError, "canonical problem-relative"):
                build(root)
            resources_path.write_bytes(original_resources)
            resource_data = json.loads(original_resources)
            resource_data["audit"] = resource_data["paper"]["markdown"]
            resources_path.write_text(json.dumps(resource_data))
            with self.assertRaisesRegex(ValueError, "duplicate resource"):
                build(root)
            resources_path.write_bytes(original_resources)
            lean_path = beta/"lean/README.md"
            saved = lean_path.read_bytes()
            lean_path.write_text("# Lean notes")
            with self.assertRaisesRegex(ValueError, "missing Lean status summary"):
                build(root)
            lean_path.write_bytes(saved)
            data=json.loads((beta/"status.json").read_text())
            data["extensions"][-1]["research"]=self.claim("resolved")
            (beta/"status.json").write_text(json.dumps(data),encoding="utf-8")
            refreshed=build(root)
            self.assertIn("**Extensions:** Partial · 4/5",refreshed[beta/"README.md"].decode())
            self.assertIn("Partial · 3/4",refreshed[beta/"lean/README.md"].decode())
            (root/"problems/delta").mkdir()
            with self.assertRaisesRegex(ValueError,"Missing status.json"):
                build(root)

    def test_invalid_metadata_is_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            directory = Path(tmp)
            (directory/"evidence.md").write_text("test")
            path = directory/"status.json"
            path.write_text('{"title":"A","title":"B"}')
            with self.assertRaisesRegex(ValueError, "Duplicate JSON key"):
                load_status(path)
            data = {"title":"Example","field":"Math","research":self.claim("resolved"),
                    "lean_main":self.claim("none"),"extensions":[]}
            path.write_text(json.dumps(dict(data, extension=[])))
            with self.assertRaisesRegex(ValueError, "unknown keys"):
                load_status(path)
            data["research"]["evidence"] *= 2
            with self.assertRaisesRegex(ValueError, "duplicate evidence"):
                derive(directory, data)
            data["research"] = self.claim("resolved")
            data["lean_main"]["evidence"] = ["evidence.md"]
            with self.assertRaisesRegex(ValueError, "inconsistent evidence"):
                derive(directory, data)

    def test_evidence_cannot_escape_problem(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp)
            (root/"outside.md").write_text("outside")
            directory=root/"problem"
            directory.mkdir()
            data={"research":{"status":"resolved","evidence":["../outside.md"]},
                  "lean_main":self.claim("none"),"extensions":[]}
            with self.assertRaisesRegex(ValueError,"missing evidence file"):
                derive(directory,data)

if __name__ == "__main__":
    unittest.main()
