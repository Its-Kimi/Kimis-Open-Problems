import tempfile
import unittest
from pathlib import Path

from check_repository import check_repository
from check_lean_axioms import check_report


class RepositoryTests(unittest.TestCase):
    def test_links_and_anchors(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root/"problems").mkdir()
            (root/"README.md").write_text("# Home\n[Good](doc.md#hello-world)\n"
                                         "[Bad](doc.md#not-here)\n[Missing](missing.md)\n"
                                         "```md\n[Example](not-a-real-file.md)\n```\n", encoding="utf-8")
            (root/"doc.md").write_text("# Hello world\n", encoding="utf-8")
            count, errors = check_repository(root)
            self.assertEqual(count, 3)
            self.assertEqual(len(errors), 2)
            self.assertIn("missing anchor", errors[0])
            self.assertIn("missing target", errors[1])

    def test_license_docs_and_cache_exclusion(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root/"problems").mkdir()
            (root/"LICENSES/third-party").mkdir(parents=True)
            (root/"LICENSES/third-party/README.md").write_text(
                "[Missing](missing.txt)\n[With spaces](<font notice.txt>)\n", encoding="utf-8")
            (root/"LICENSES/third-party/font notice.txt").write_text("Notice", encoding="utf-8")
            (root/"problems/example/.lake/packages").mkdir(parents=True)
            (root/"problems/example/.lake/packages/README.md").write_text(
                "[Ignored](missing.md)", encoding="utf-8")
            count, errors = check_repository(root)
            self.assertEqual(count, 2)
            self.assertEqual(len(errors), 1)
            self.assertIn("LICENSES/third-party/README.md: missing target", errors[0])

    def test_axiom_report(self):
        name = "IRDCS.Main98.original_question_proved"
        valid = f"'{name}' depends on axioms: [propext, Classical.choice, Quot.sound]"
        self.assertEqual(check_report(valid, [name]), [])
        self.assertEqual(check_report(f"'{name}' does not depend on any axioms", [name]), [])
        self.assertTrue(check_report(valid.replace("Quot.sound", "sorryAx"), [name]))
        self.assertTrue(check_report("", [name]))
        self.assertTrue(check_report(valid + "\n" + valid, [name]))


if __name__ == "__main__":
    unittest.main()
