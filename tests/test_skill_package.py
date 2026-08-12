from pathlib import Path
import json
import re
import unittest


ROOT = Path(__file__).resolve().parents[1]
SKILL_DIR = ROOT / "skills" / "web-reverse-intel"


class SkillPackageTest(unittest.TestCase):
    def test_skill_frontmatter_and_references(self):
        text = (SKILL_DIR / "SKILL.md").read_text(encoding="utf-8")
        self.assertTrue(text.startswith("---\n"))
        self.assertIn("name: web-reverse-intel", text)
        self.assertIn("Preflight Rule", text)
        self.assertIn("search budget", text.lower())
        self.assertIn("confidence", text.lower())
        for reference in re.findall(r"`(references/[^`]+\.md)`", text):
            self.assertTrue((SKILL_DIR / reference).exists(), reference)
        for template in re.findall(r"`(templates/[^`]+\.md)`", text):
            self.assertTrue((SKILL_DIR / template).exists(), template)

    def test_no_template_placeholders(self):
        for path in SKILL_DIR.rglob("*"):
            if path.is_file() and path.suffix in {".md", ".py", ".yaml", ".yml"}:
                text = path.read_text(encoding="utf-8")
                self.assertNotRegex(text, r"TODO|\[TODO|placeholder", path.as_posix())

    def test_reference_files_have_expected_sections(self):
        sources = (SKILL_DIR / "references" / "search-sources.md").read_text(encoding="utf-8")
        playbook = (SKILL_DIR / "references" / "query-playbook.md").read_text(encoding="utf-8")
        budget = (SKILL_DIR / "references" / "search-budget.md").read_text(encoding="utf-8")
        conflict = (SKILL_DIR / "references" / "conflict-resolution.md").read_text(encoding="utf-8")
        fingerprints = (SKILL_DIR / "references" / "fingerprint-library.md").read_text(encoding="utf-8")
        self.assertIn("Domestic Chinese Sources", sources)
        self.assertIn("International Sources", sources)
        self.assertIn("Chinese Site Operators", playbook)
        self.assertIn("International Site Operators", playbook)
        self.assertIn("Stop Conditions", budget)
        self.assertIn("When Findings Disagree", conflict)
        self.assertIn("Fingerprint Classes", fingerprints)

    def test_memory_seeds_are_json_lists(self):
        for name in ("entities.json", "algorithms.json", "vendors.json", "signatures.json"):
            data = json.loads((SKILL_DIR / "memory" / name).read_text(encoding="utf-8"))
            self.assertIsInstance(data, list)


if __name__ == "__main__":
    unittest.main()
