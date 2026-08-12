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
QUERY_SCRIPT = SKILL_DIR / "scripts" / "build_queries.py"


REQUIRED_FILES = (
    "README.md",
    "LICENSE",
    "SECURITY.md",
    "CONTRIBUTING.md",
    ".github/workflows/validate.yml",
    "skills/web-reverse-intel/SKILL.md",
    "skills/web-reverse-intel/agents/openai.yaml",
    "skills/web-reverse-intel/references/query-playbook.md",
    "skills/web-reverse-intel/references/search-sources.md",
    "skills/web-reverse-intel/scripts/build_queries.py",
    "examples/intel-brief-template.md",
    "examples/sample-queries.md",
)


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
    if "Pre-reverse" not in description and "before" not in description:
        fail("Skill description must emphasize pre-reverse usage")
    if re.search(r"TODO|placeholder|\[TODO", text, re.IGNORECASE):
        fail("Template placeholder text remains in SKILL.md")

    for referenced in re.findall(r"`(references/[^`]+\.md)`", text):
        if not (SKILL_DIR / referenced).exists():
            fail(f"Referenced file does not exist: {referenced}")


def check_agent_metadata() -> None:
    text = (SKILL_DIR / "agents" / "openai.yaml").read_text(encoding="utf-8")
    if "display_name:" not in text:
        fail("agents/openai.yaml missing display_name")
    if "$web-reverse-intel" not in text:
        fail("agents/openai.yaml default_prompt should mention $web-reverse-intel")


def check_query_script() -> None:
    py_compile.compile(str(QUERY_SCRIPT), doraise=True)
    env = os.environ.copy()
    env["PYTHONIOENCODING"] = "utf-8"
    command = [
        sys.executable,
        str(QUERY_SCRIPT),
        "--domain",
        "example.com",
        "--brand",
        "ExampleApp",
        "--param",
        "x-token",
        "--api",
        "/api/search",
        "--vendor",
        "Akamai",
        "--format",
        "json",
        "--limit",
        "8",
    ]
    output = subprocess.check_output(command, text=True, encoding="utf-8", env=env)
    result = json.loads(output)
    if "example.com" not in result.get("aliases", []):
        fail("Query script did not emit normalized domain alias")
    if not result.get("broad") or not result.get("site_queries") or not result.get("code_queries"):
        fail("Query script emitted empty query groups")


def main() -> None:
    check_required_files()
    check_skill_md()
    check_agent_metadata()
    check_query_script()
    print("[OK] Repository validation passed")


if __name__ == "__main__":
    main()
