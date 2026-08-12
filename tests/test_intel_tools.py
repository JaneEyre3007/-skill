import importlib.util
from pathlib import Path
import sys
import unittest


ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "skills" / "web-reverse-intel" / "scripts"


def load_module(name):
    spec = importlib.util.spec_from_file_location(name, SCRIPTS / f"{name}.py")
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


extract_entities = load_module("extract_entities")
expand_queries = load_module("expand_queries")
score_evidence = load_module("score_evidence")
build_graph = load_module("build_graph")


class IntelToolsTest(unittest.TestCase):
    def test_extract_entities_finds_reverse_nodes(self):
        text = (
            "ExampleApp calls https://www.example.com/api/search?x-token=abc "
            "from function generateToken(){ return CryptoJS.SHA256(a_bogus); } "
            "inside app.123.js with Akamai bm_sz, JSEncrypt, __NEXT_DATA__, and HTTP 403."
        )
        result = extract_entities.extract_entities(text)
        self.assertIn("example.com", result["domains"])
        self.assertNotIn("webpackJsonp.push", result["domains"])
        self.assertIn("/api/search?x-token=abc", result["endpoints"])
        self.assertIn("app.123.js", result["files"])
        self.assertIn("generateToken", result["functions"])
        self.assertIn("x-token", result["params"])
        self.assertIn("akamai", result["vendors"])
        self.assertIn("CryptoJS", result["algorithms"])
        self.assertIn("JSEncrypt", result["fingerprints"])
        self.assertIn("__NEXT_DATA__", result["fingerprints"])

    def test_expand_queries_filters_generic_nodes(self):
        result = expand_queries.build_expansion_queries(
            ["sign", "generateToken", "app.123.js", "bm_sz"],
            ["example.com"],
            limit=20,
        )
        self.assertNotIn("sign", result["nodes"])
        self.assertIn("generateToken", result["nodes"])
        joined = "\n".join(result["exact_queries"] + result["site_queries"] + result["code_queries"])
        self.assertIn('"generateToken" "example.com"', joined)
        self.assertIn('site:github.com "generateToken" "example.com"', joined)
        self.assertIn('"app.123.js" language:JavaScript', joined)

    def test_expand_queries_accepts_extracted_json_shape(self):
        nodes = expand_queries.flatten_nodes({
            "domains": ["example.com"],
            "functions": ["generateToken"],
            "params": ["x-token"],
            "fingerprints": ["JSEncrypt"],
        })
        self.assertIn("generateToken", nodes)
        self.assertIn("x-token", nodes)
        self.assertIn("JSEncrypt", nodes)

    def test_score_evidence_calibrates_confidence(self):
        result = score_evidence.score_evidence(
            "B",
            source_weight=9,
            technical_similarity=35,
            freshness_risk="medium",
            reuse_risk="high",
            positive_reasons=["matching parameter"],
            negative_reasons=["no live trace"],
        )
        self.assertGreater(result["reference_value"], 0)
        self.assertLessEqual(result["confidence"], 1)
        self.assertIn("matching parameter", result["positive_reasons"])

    def test_build_graph_outputs_mermaid(self):
        graph = build_graph.build_graph(
            {"domains": ["example.com"], "functions": ["generateToken"], "fingerprints": ["JSEncrypt"]},
            target="example.com",
        )
        self.assertIn("graph TD", graph)
        self.assertIn("example.com", graph)
        self.assertIn("generateToken", graph)
        self.assertIn("JSEncrypt", graph)

    def test_build_graph_accepts_memory_list_shape(self):
        graph = build_graph.build_graph([{"entity": "CryptoJS AES", "type": "algorithms"}], target="example.com")
        self.assertIn("CryptoJS AES", graph)


if __name__ == "__main__":
    unittest.main()
