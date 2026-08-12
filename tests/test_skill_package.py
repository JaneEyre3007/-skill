from pathlib import Path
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
        for reference in re.findall(r"`(references/[^`]+\.md)`", text):
            self.assertTrue((SKILL_DIR / reference).exists(), reference)

    def test_no_template_placeholders(self):
        for path in SKILL_DIR.rglob("*"):
            if path.is_file() and path.suffix in {".md", ".py", ".yaml", ".yml"}:
                text = path.read_text(encoding="utf-8")
                self.assertNotRegex(text, r"TODO|\[TODO|placeholder", path.as_posix())

    def test_reference_files_have_expected_sections(self):
        sources = (SKILL_DIR / "references" / "search-sources.md").read_text(encoding="utf-8")
        playbook = (SKILL_DIR / "references" / "query-playbook.md").read_text(encoding="utf-8")
        self.assertIn("Domestic Chinese Sources", sources)
        self.assertIn("International Sources", sources)
        self.assertIn("Chinese Site Operators", playbook)
        self.assertIn("International Site Operators", playbook)


if __name__ == "__main__":
    unittest.main()
