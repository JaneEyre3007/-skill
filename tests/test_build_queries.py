import importlib.util
from pathlib import Path
import sys
import unittest


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "skills" / "web-reverse-intel" / "scripts" / "build_queries.py"

spec = importlib.util.spec_from_file_location("build_queries", SCRIPT)
build_queries_module = importlib.util.module_from_spec(spec)
assert spec.loader is not None
sys.modules[spec.name] = build_queries_module
spec.loader.exec_module(build_queries_module)


class BuildQueriesTest(unittest.TestCase):
    def test_clean_domain_strips_scheme_www_and_port(self):
        self.assertEqual(
            build_queries_module.clean_domain("https://www.example.com:443/path"),
            "example.com",
        )

    def test_build_queries_includes_aliases_params_and_target_type(self):
        query_input = build_queries_module.QueryInput(
            domain="example.com",
            brands=("ExampleApp",),
            params=("x-token",),
            apis=("/api/search",),
            vendors=("Akamai",),
            target_type="web_api_signature",
            limit=30,
        )
        result = build_queries_module.build_queries(query_input)
        self.assertIn("example.com", result["aliases"])
        self.assertIn("ExampleApp", result["aliases"])
        self.assertIn("web_api_signature", result["target_type"])
        joined = "\n".join(result["broad"] + result["site_queries"] + result["code_queries"])
        self.assertIn("x-token", joined)
        self.assertIn("/api/search", joined)
        self.assertIn("Akamai", joined)
        self.assertIn("canonical string", joined)

    def test_profile_filters_site_queries(self):
        cn_result = build_queries_module.build_queries(
            build_queries_module.QueryInput(domain="example.com", profile="cn", limit=50)
        )
        global_result = build_queries_module.build_queries(
            build_queries_module.QueryInput(domain="example.com", profile="global", limit=50)
        )
        self.assertTrue(any("52pojie.cn" in q for q in cn_result["site_queries"]))
        self.assertFalse(any("52pojie.cn" in q for q in global_result["site_queries"]))
        self.assertTrue(any("github.com" in q for q in global_result["site_queries"]))

    def test_markdown_renderer_uses_code_spans(self):
        text = build_queries_module.render_markdown({"aliases": ["example.com"], "target_type": ["web_api_signature"]})
        self.assertIn("## Aliases", text)
        self.assertIn("## Target Type", text)
        self.assertIn("`example.com`", text)


if __name__ == "__main__":
    unittest.main()
