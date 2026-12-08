import json
import unittest
from pathlib import Path

from tools import route as r
from tools import validate_library as vl

REPO = Path(__file__).resolve().parent.parent
ROOT = REPO / "skills" / "ba-po"
FIX = REPO / "tests" / "fixtures" / "routing"


class RouteTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.manifest = vl.load_manifest(ROOT)
        cls.ids = {i["id"] for i in cls.manifest["items"]}

    def run_case(self, path):
        case = json.loads(path.read_text(encoding="utf-8"))
        out = r.route(case["text"], self.manifest, case.get("has_artifacts"))
        for key, want in case["expect"].items():
            if key == "domains":
                self.assertEqual(sorted(out[key]), sorted(want), path.name)
            else:
                self.assertEqual(out.get(key), want, f"{path.name}:{key}")

    def test_fixtures(self):
        files = sorted(FIX.glob("*.json"))
        self.assertGreaterEqual(len(files), 8)
        for f in files:
            with self.subTest(f.name):
                self.run_case(f)

    def test_unknown_domain_returns_empty_list(self):
        out = r.route("hello world", self.manifest)
        self.assertEqual(out["domains"], [])

    def test_skill_ids_exist_in_manifest(self):
        out = r.route("Write a BRD for a fintech lending app", self.manifest)
        for stage, ids in out["skills"].items():
            for i in ids:
                self.assertIn(i, self.ids, f"{stage}:{i}")

    def test_only_requested_doc_template_listed(self):
        out = r.route("Write an SRS for our payments app", self.manifest)
        docs = [i for i in out["skills"]["requirements"] if i in {"brd", "frd", "prd", "srs"}]
        self.assertEqual(docs, ["srs"])

    def test_single_deliverable_skips_pipeline_stages(self):
        out = r.route("just make a RACI matrix", self.manifest)
        self.assertEqual(list(out["skills"]), ["options"])
        self.assertIn("stakeholder-matrix", out["skills"]["options"])


if __name__ == "__main__":
    unittest.main()
