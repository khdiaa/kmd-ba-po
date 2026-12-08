import re
import unittest
from pathlib import Path

from tools import validate_library as vl

ROOT = Path(__file__).resolve().parent.parent / "skills" / "ba-po"
AGENTS = ROOT / "agents"
SECTIONS = ["Role", "Inputs", "Skills to load", "Procedure", "Output", "Handoff"]
OUTPUTS = {
    "ba": "01-ba-analysis.md",
    "validation": "02-validation.md",
    "requirements": "03-",
    "stories": "04-user-stories.md",
}


def section(text, name):
    m = re.search(rf"^## {re.escape(name)}\s*\n(.*?)(?=^## |\Z)", text, re.S | re.M)
    return m.group(1) if m else ""


class AgentTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.ids = {i["id"] for i in vl.load_manifest(ROOT)["items"]}
        cls.text = {n: (AGENTS / f"{n}.md").read_text(encoding="utf-8") for n in OUTPUTS}

    def test_each_agent_has_required_sections_in_order(self):
        for n, t in self.text.items():
            heads = re.findall(r"^## (.+?)\s*$", t, re.M)
            self.assertEqual(heads, SECTIONS, n)

    def test_frontmatter(self):
        for n, t in self.text.items():
            fm = vl.parse_frontmatter(t)
            self.assertEqual(fm.get("name"), n)
            self.assertTrue(fm.get("description"))

    def test_every_backticked_id_is_in_manifest(self):
        for n, t in self.text.items():
            ids = re.findall(r"`([^`]+)`", section(t, "Skills to load"))
            self.assertTrue(ids, n)
            for i in ids:
                self.assertIn(i, self.ids, f"{n}: {i}")

    def test_agent_output_filenames(self):
        for n, want in OUTPUTS.items():
            self.assertIn(want, section(self.text[n], "Output"), n)

    def test_handoff_block_contract(self):
        for n, t in self.text.items():
            h = section(t, "Handoff")
            for token in ("Status: ready | blocked", "Open questions", "Assumptions"):
                self.assertIn(token, h, n)

    def test_validation_agent_never_authors(self):
        self.assertIn("You do not rewrite the artifact; you report findings", self.text["validation"])

    def test_validation_blocks_on_critical(self):
        t = self.text["validation"]
        self.assertIn("Status: blocked", t)
        self.assertIn("critical", t)
        self.assertIn("VAL-001", t)

    def test_agents_reference_ids_not_paths(self):
        for n, t in self.text.items():
            self.assertNotIn("library/", t, n)


if __name__ == "__main__":
    unittest.main()
