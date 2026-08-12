#!/usr/bin/env python3
"""Validate the web-reverse-intel skill repository."""

from __future__ import annotations

import json
import os
import py_compile
import re
import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SKILL_DIR = ROOT / "skills" / "web-reverse-intel"
SKILL_MD = SKILL_DIR / "SKILL.md"
SCRIPTS_DIR = SKILL_DIR / "scripts"
QUERY_SCRIPT = SCRIPTS_DIR / "build_queries.py"
EXTRACT_SCRIPT = SCRIPTS_DIR / "extract_entities.py"
EXPAND_SCRIPT = SCRIPTS_DIR / "expand_queries.py"
GRAPH_SCRIPT = SCRIPTS_DIR / "build_graph.py"
SCORE_SCRIPT = SCRIPTS_DIR / "score_evidence.py"


REQUIRED_FILES = (
    "README.md",
    ".gitattributes",
    "LICENSE",
    "SECURITY.md",
    "CONTRIBUTING.md",
    ".github/workflows/validate.yml",
    "skills/web-reverse-intel/SKILL.md",
    "skills/web-reverse-intel/agents/openai.yaml",
    "skills/web-reverse-intel/references/conflict-resolution.md",
    "skills/web-reverse-intel/references/entity-memory.md",
    "skills/web-reverse-intel/references/fingerprint-library.md",
    "skills/web-reverse-intel/references/query-expansion.md",
    "skills/web-reverse-intel/references/query-playbook.md",
    "skills/web-reverse-intel/references/scoring-model.md",
    "skills/web-reverse-intel/references/search-budget.md",
    "skills/web-reverse-intel/references/search-sources.md",
    "skills/web-reverse-intel/references/stale-analysis.md",
    "skills/web-reverse-intel/references/target-classification.md",
    "skills/web-reverse-intel/scripts/build_graph.py",
    "skills/web-reverse-intel/scripts/build_queries.py",
    "skills/web-reverse-intel/scripts/expand_queries.py",
    "skills/web-reverse-intel/scripts/extract_entities.py",
    "skills/web-reverse-intel/scripts/score_evidence.py",
    "skills/web-reverse-intel/memory/algorithms.json",
    "skills/web-reverse-intel/memory/entities.json",
    "skills/web-reverse-intel/memory/signatures.json",
    "skills/web-reverse-intel/memory/vendors.json",
    "skills/web-reverse-intel/templates/evidence-card.md",
    "skills/web-reverse-intel/templates/graph.md",
    "skills/web-reverse-intel/templates/intelligence-report.md",
    "examples/intel-brief-template.md",
    "examples/sample-queries.md",
)


SCRIPT_FILES = (QUERY_SCRIPT, EXTRACT_SCRIPT, EXPAND_SCRIPT, GRAPH_SCRIPT, SCORE_SCRIPT)


def fail(message: str) -> None:
    raise SystemExit(f"[FAIL] {message}")


def parse_frontmatter(text: str) -> dict[str, str]:
    match = re.match(r"^---\n(.*?)\n---\n", text, re.DOTALL)
    if not match:
        fail("SKILL.md is missing YAML frontmatter")

    frontmatter: dict[str, str] = {}
    for raw_line in match.group(1).splitlines():
        if not raw_line.strip():
            continue
        if ":" not in raw_line:
            fail(f"Invalid frontmatter line: {raw_line}")
        key, value = raw_line.split(":", 1)
        frontmatter[key.strip()] = value.strip().strip('"')
    return frontmatter


def check_required_files() -> None:
    for relative in REQUIRED_FILES:
        path = ROOT / relative
        if not path.exists():
            fail(f"Missing required file: {relative}")


def check_skill_md() -> None:
    text = SKILL_MD.read_text(encoding="utf-8")
    frontmatter = parse_frontmatter(text)
    name = frontmatter.get("name")
    description = frontmatter.get("description", "")

    if name != "web-reverse-intel":
        fail("Skill name must be web-reverse-intel")
    if not re.fullmatch(r"[a-z0-9-]+", name):
        fail("Skill name must be lowercase hyphen-case")
    if not 80 <= len(description) <= 1024:
        fail("Skill description should be descriptive but under 1024 chars")
    for phrase in ("query expansion", "search budget", "confidence"):
        if phrase not in text.lower():
            fail(f"Skill should mention {phrase}")
    if re.search(r"TODO|placeholder|\[TODO", text, re.IGNORECASE):
        fail("Template placeholder text remains in SKILL.md")

    for referenced in re.findall(r"`(references/[^`]+\.md)`", text):
        if not (SKILL_DIR / referenced).exists():
            fail(f"Referenced file does not exist: {referenced}")
    for referenced in re.findall(r"`(templates/[^`]+\.md)`", text):
        if not (SKILL_DIR / referenced).exists():
            fail(f"Referenced file does not exist: {referenced}")


def check_agent_metadata() -> None:
    text = (SKILL_DIR / "agents" / "openai.yaml").read_text(encoding="utf-8")
    if "display_name:" not in text:
        fail("agents/openai.yaml missing display_name")
    if "$web-reverse-intel" not in text:
        fail("agents/openai.yaml default_prompt should mention $web-reverse-intel")


def run_json(command: list[str]) -> dict[str, object]:
    env = os.environ.copy()
    env["PYTHONIOENCODING"] = "utf-8"
    output = subprocess.check_output(command, text=True, encoding="utf-8", env=env)
    return json.loads(output)


def check_memory_json() -> None:
    for path in (SKILL_DIR / "memory").glob("*.json"):
        data = json.loads(path.read_text(encoding="utf-8"))
        if not isinstance(data, list):
            fail(f"Memory seed must be a JSON list: {path.name}")


def check_scripts() -> None:
    for script in SCRIPT_FILES:
        py_compile.compile(str(script), doraise=True)

    query_result = run_json([
        sys.executable, str(QUERY_SCRIPT), "--domain", "example.com", "--brand", "ExampleApp",
        "--param", "x-token", "--api", "/api/search", "--vendor", "Akamai",
        "--target-type", "web_api_signature", "--format", "json", "--limit", "8",
    ])
    if "example.com" not in query_result.get("aliases", []):
        fail("Query script did not emit normalized domain alias")
    if not query_result.get("broad") or not query_result.get("site_queries") or not query_result.get("code_queries"):
        fail("Query script emitted empty query groups")

    sample = "ExampleApp uses /api/search, x-token, function generateToken(), app.123.js, Akamai bm_sz, CryptoJS, JSEncrypt, __NEXT_DATA__."
    entity_result = run_json([sys.executable, str(EXTRACT_SCRIPT), "--text", sample, "--format", "json"])
    if "generateToken" not in entity_result.get("functions", []):
        fail("Entity extractor missed function node")
    if "x-token" not in entity_result.get("params", []):
        fail("Entity extractor missed parameter node")
    if "JSEncrypt" not in entity_result.get("fingerprints", []):
        fail("Entity extractor missed fingerprint node")

    expand_result = run_json([
        sys.executable, str(EXPAND_SCRIPT), "--node", "generateToken", "--node", "app.123.js",
        "--alias", "example.com", "--format", "json", "--limit", "8",
    ])
    if not expand_result.get("reverse_queries") or not expand_result.get("site_queries"):
        fail("Expansion script emitted empty query groups")

    score_result = run_json([
        sys.executable, str(SCORE_SCRIPT), "--grade", "B", "--source-class", "github_repo",
        "--technical-similarity", "35", "--freshness-risk", "medium", "--reuse-risk", "high",
    ])
    if score_result.get("confidence", 0) <= 0:
        fail("Score script emitted invalid confidence")


def main() -> None:
    check_required_files()
    check_skill_md()
    check_agent_metadata()
    check_memory_json()
    check_scripts()
    print("[OK] Repository validation passed")


if __name__ == "__main__":
    main()
