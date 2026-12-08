import json
import re
import unittest
from pathlib import Path

from tools import validate_library as vl

ROOT = Path(__file__).resolve().parent.parent / "skills" / "ba-po"


class OrchestratorTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.text = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        cls.manifest = vl.load_manifest(ROOT)

    def test_frontmatter_name_is_ba_po(self):
        fm = vl.parse_frontmatter(self.text)
        self.assertEqual(fm["name"], "ba-po")
        self.assertIn("BRD", fm["description"])
        self.assertIn("user stories", fm["description"])

    def test_body_mentions_all_stage_files(self):
        for f in ("00-intake.md", "01-ba-analysis.md", "02-validation.md", "03-", "04-user-stories.md", "state.json"):
            self.assertIn(f, self.text)

    def test_body_describes_gates_resume_and_menu(self):
        for h in ("## Gates", "## Resume", "## Options menu", "## Intake", "## Pipeline", "## Failure handling"):
            self.assertIn(h, self.text)

    def test_body_uses_router_command(self):
        self.assertIn("tools/route.py", self.text)

    def test_state_schema_is_valid_json_with_required_keys(self):
        s = json.loads((ROOT / "workspace" / "state.schema.json").read_text(encoding="utf-8"))
        for k in ("version", "category", "start_stage", "doc_type", "domains", "gates", "stages"):
            self.assertIn(k, s["required"])
        self.assertEqual(set(s["properties"]["stages"]["required"]), {"ba", "validation", "requirements", "stories"})

    def test_options_menu_lists_every_option_id(self):
        menu = self.text.split("## Options menu", 1)[1]
        for it in self.manifest["items"]:
            if it["kind"] == "option":
                self.assertIn(f"`{it['id']}`", menu, it["id"])

    def test_gates_define_review_and_auto_modes(self):
        gates = self.text.split("## Gates", 1)[1].split("## Resume", 1)[0]
        self.assertIn("`review`", gates)
        self.assertIn("`auto`", gates)
        schema = json.loads((ROOT / "workspace" / "state.schema.json").read_text(encoding="utf-8"))
        self.assertEqual(schema["properties"]["gates"]["enum"], ["review", "auto"])

    def test_scope_and_guidance_sections(self):
        self.assertIn("## Scope", self.text)
        self.assertIn("## Guide the user", self.text)
        scope = self.text.split("## Scope", 1)[1].split("## Pipeline", 1)[0]
        for m in ("`full`", "`from-step`", "`only`", "selected_stages"):
            self.assertIn(m, scope)
        schema = json.loads((ROOT / "workspace" / "state.schema.json").read_text(encoding="utf-8"))
        self.assertEqual(schema["properties"]["scope"]["enum"], ["full", "from-step", "only"])
        self.assertIn("selected_stages", schema["properties"])

    def test_menu_is_recommended_and_not_tied_to_stories(self):
        menu = self.text.split("## Options menu", 1)[1]
        self.assertIn("Recommended for you", menu)
        self.assertIn("whatever stages ran", menu)
        for oid in ("rtm", "uat-test-cases", "gap-analysis", "decision-log"):
            self.assertIn(f"`{oid}`", menu.split("Then offer the full list")[0])

    def test_agent_roles_are_referenced(self):
        for a in ("ba", "validation", "requirements", "stories"):
            self.assertIn(f"agents/{a}.md", self.text)

    def test_library_is_not_a_registered_skill_dir(self):
        # only the top-level SKILL.md may carry skill frontmatter named ba-po; no nested SKILL.md outside library/skills
        nested = [p for p in ROOT.rglob("SKILL.md") if p != ROOT / "SKILL.md" and "library" not in p.parts]
        self.assertEqual(nested, [])


if __name__ == "__main__":
    unittest.main()
