import re
import shutil
import tempfile
import unittest
from pathlib import Path

from tools import validate_library as vl

REPO = Path(__file__).resolve().parent.parent
ROOT = REPO / "skills" / "ba-po"
STAGES = {"ba", "validation", "requirements", "stories", "options"}


class LibraryTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.manifest = vl.load_manifest(ROOT)
        cls.items = cls.manifest["items"]

    def test_manifest_loads_and_has_version_1(self):
        self.assertEqual(self.manifest["version"], 1)

    def test_every_item_path_exists(self):
        for it in self.items:
            self.assertTrue((ROOT / it["path"]).is_file(), it["path"])

    def test_ids_unique_and_kebab_case(self):
        ids = [i["id"] for i in self.items]
        self.assertEqual(len(ids), len(set(ids)))
        for i in ids:
            self.assertRegex(i, r"^[a-z0-9]+(-[a-z0-9]+)*$")

    def test_no_orphan_library_files(self):
        listed = {(ROOT / i["path"]).resolve() for i in self.items}
        for p in (ROOT / "library").rglob("*"):
            if p.is_file():
                self.assertIn(p.resolve(), listed, str(p))

    def test_every_md_item_has_frontmatter_with_name_and_description(self):
        for it in self.items:
            p = ROOT / it["path"]
            if p.suffix != ".md" or it["kind"] == "template":
                continue
            fm = vl.parse_frontmatter(p.read_text(encoding="utf-8"))
            self.assertIn("name", fm, it["path"])
            self.assertTrue(fm.get("description"), it["path"])

    def test_stage_values_valid(self):
        for it in self.items:
            self.assertTrue(set(it["stages"]) <= STAGES, it["id"])
            self.assertTrue(it["stages"], it["id"])

    def test_four_doc_types_present(self):
        types = {i["doc_type"] for i in self.items if i["kind"] == "doc"}
        self.assertEqual(types, {"BRD", "FRD", "PRD", "SRS"})

    def test_all_eleven_domains_present(self):
        self.assertEqual(sum(1 for i in self.items if i["kind"] == "domain"), 11)

    def test_validate_returns_no_errors(self):
        self.assertEqual(vl.validate(ROOT), [])

    def test_validate_reports_dangling_path(self):
        with tempfile.TemporaryDirectory() as td:
            dst = Path(td) / "ba-po"
            shutil.copytree(ROOT, dst)
            victim = dst / "library" / "docs" / "brd.md"
            victim.unlink()
            errs = vl.validate(dst)
            self.assertTrue(any("library/docs/brd.md" in e for e in errs), errs)


if __name__ == "__main__":
    unittest.main()
