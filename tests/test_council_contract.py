from pathlib import Path
import re
import tomllib
import unittest
import xml.etree.ElementTree as ET


ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "council" / "SKILL.md"
README = ROOT / "README.md"
RECIPES = ROOT / "council" / "references" / "council-recipes.md"
AGENT = ROOT / "council" / "assets" / "luna-worker.toml"
OPENAI_YAML = ROOT / "council" / "agents" / "openai.yaml"
WORKFLOW = ROOT / "docs" / "images" / "council-workflow.svg"


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


class CouncilContractTests(unittest.TestCase):
    def test_skill_frontmatter_and_runtime_contract(self):
        text = read(SKILL)
        self.assertTrue(text.startswith("---\nname: council\n"))
        for marker in (
            "gpt-5.6-luna",
            "reasoning effort: `max`",
            "service tier: `fast`",
            "gpt-5.6-sol",
            "five-of-five completion gate",
            "Failed Council",
        ):
            self.assertIn(marker, text)
        self.assertNotIn("run the five roles in one response", text)
        self.assertIn("do not silently simulate", text.lower())

    def test_exactly_five_advisor_roles_are_declared(self):
        text = read(SKILL)
        match = re.search(r"## Advisor Roles\n(.*?)\n## ", text, re.S)
        self.assertIsNotNone(match)
        section = match.group(1)
        roles = (
            "Strategist",
            "Skeptic",
            "Creative",
            "Operator",
            "Audience Advocate",
        )
        bullets = re.findall(r"^- ([A-Za-z ]+):", section, re.M)
        self.assertEqual(list(roles), bullets)

    def test_required_advisor_result_schema(self):
        text = read(SKILL)
        self.assertIn("literal English field labels exactly once", text)
        for field in (
            "`role`",
            "`status`",
            "`recommendation`",
            "`key reasons`",
            "`risks`",
            "`assumptions`",
            "`facts vs inference`",
            "`evidence/sources`",
            "`confidence`",
            "`what would change my mind`",
            "`skills/tools used`",
            "`data limits`",
        ):
            self.assertIn(field, text)

    def test_recipe_cannot_weaken_runtime_contract(self):
        text = read(RECIPES)
        self.assertIn("five independent GPT-5.6 Luna advisors", text)
        self.assertIn("GPT-5.6 Sol", text)
        self.assertIn("never weakens, replaces, or simulates", text)

    def test_luna_worker_asset_is_pinned(self):
        data = tomllib.loads(read(AGENT))
        self.assertEqual("luna_worker", data["name"])
        self.assertEqual("gpt-5.6-luna", data["model"])
        self.assertEqual("max", data["model_reasoning_effort"])
        self.assertEqual("fast", data["service_tier"])

    def test_readme_documents_installation_and_limits(self):
        text = read(README)
        for marker in (
            "5 × Luna / max / fast",
            "Sol / max",
            "$skill-installer",
            "Failed Council",
            "danger-full-access",
            "Runtime Ledger",
            "docs/images/council-workflow.svg",
        ):
            self.assertIn(marker, text)
        self.assertTrue((ROOT / "docs" / "images" / "council-banner.svg").is_file())
        self.assertTrue(WORKFLOW.is_file())

    def test_openai_yaml_mentions_skill_and_runtime(self):
        text = read(OPENAI_YAML)
        self.assertIn("$council", text)
        self.assertIn("five independent Luna advisors", text)
        self.assertIn("Sol", text)

    def test_workflow_svg_has_five_advisors_and_sol(self):
        tree = ET.parse(WORKFLOW)
        root = tree.getroot()
        advisors = root.findall(".//*[@class='advisor']")
        self.assertEqual(5, len(advisors))
        text = " ".join(node.text or "" for node in root.iter())
        self.assertIn("Sol · max", text)
        self.assertIn("Five-of-five Gate", text)


if __name__ == "__main__":
    unittest.main()
