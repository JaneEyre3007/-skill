# Web Reverse Intel Skill

[![Validate](https://github.com/JaneEyre3007/-skill/actions/workflows/validate.yml/badge.svg)](https://github.com/JaneEyre3007/-skill/actions/workflows/validate.yml)

`web-reverse-intel` is a Codex skill for doing public intelligence collection before web or app reverse engineering. It helps an agent classify the target, search prior writeups, code, forum discussions, package registries, and archives, recursively expand from discovered entities, and produce a scored intelligence brief before opening debuggers, browser hooks, AST tooling, or protocol-recovery workflows.

The skill is designed for authorized research and defensive analysis. It collects public references and evidence; it does not make old snippets magically current, and it does not bypass the need to validate against the live target.

## Why This Exists

Many sites change their signing, encryption, and anti-bot logic over time, but old public cases still contain useful names, traces, vendor clues, environment reads, bundle paths, and failed attempts. This skill gives Codex a repeatable preflight workflow so it does not start every reverse-engineering task blind, and so it treats stale code as evidence to analyze rather than blindly copy.

## Repository Layout

```text
.
|-- skills/
|   `-- web-reverse-intel/
|       |-- SKILL.md
|       |-- agents/openai.yaml
|       |-- references/
|       |   |-- conflict-resolution.md
|       |   |-- entity-memory.md
|       |   |-- fingerprint-library.md
|       |   |-- query-expansion.md
|       |   |-- query-playbook.md
|       |   |-- scoring-model.md
|       |   |-- search-budget.md
|       |   |-- search-sources.md
|       |   |-- stale-analysis.md
|       |   `-- target-classification.md
|       |-- scripts/
|       |   |-- build_graph.py
|       |   |-- build_queries.py
|       |   |-- expand_queries.py
|       |   |-- extract_entities.py
|       |   `-- score_evidence.py
|       |-- memory/
|       |   |-- algorithms.json
|       |   |-- entities.json
|       |   |-- signatures.json
|       |   `-- vendors.json
|       `-- templates/
|           |-- evidence-card.md
|           |-- graph.md
|           `-- intelligence-report.md
|-- examples/
|   |-- intel-brief-template.md
|   `-- sample-queries.md
|-- scripts/validate_repo.py
|-- tests/
`-- .github/workflows/validate.yml
```

## Install

Clone the repository and place `skills/web-reverse-intel` under your Codex skills directory.

PowerShell:

```powershell
git clone https://github.com/JaneEyre3007/-skill.git
$SkillHome = if ($env:CODEX_HOME) { Join-Path $env:CODEX_HOME "skills" } else { Join-Path $HOME ".codex\skills" }
New-Item -ItemType Directory -Force -Path $SkillHome | Out-Null
Copy-Item -Recurse -Force ".\-skill\skills\web-reverse-intel" $SkillHome
```

Bash:

```bash
git clone https://github.com/JaneEyre3007/-skill.git
SKILL_HOME="${CODEX_HOME:-$HOME/.codex}/skills"
mkdir -p "$SKILL_HOME"
cp -R ./-skill/skills/web-reverse-intel "$SKILL_HOME/"
```

## Usage

Invoke it explicitly:

```text
Use $web-reverse-intel to search prior reverse cases for example.com, especially sign and x-token.
```

Or rely on the trigger: when a target site, app, API, suspicious parameter, JS bundle, or protection marker appears, the skill should run a bounded public-intelligence pass before deeper reverse-engineering skills.

The bundled query builder can generate starting searches:

```bash
python skills/web-reverse-intel/scripts/build_queries.py \
  --domain example.com \
  --brand ExampleApp \
  --param x-token \
  --api /api/search \
  --vendor Akamai \
  --target-type web_api_signature \
  --format markdown
```

When a useful article or repository reveals new names, extract entities and expand the next query round:

```bash
python skills/web-reverse-intel/scripts/extract_entities.py --file finding.txt --format json > nodes.json
python skills/web-reverse-intel/scripts/expand_queries.py --nodes-file nodes.json --alias example.com --format markdown
python skills/web-reverse-intel/scripts/build_graph.py --nodes-file nodes.json --target example.com
python skills/web-reverse-intel/scripts/score_evidence.py --grade B --source-class github_repo --technical-similarity 35 --freshness-risk medium --reuse-risk high --format markdown
```

## What Good Output Looks Like

A useful intelligence brief should include:

- Target classification and confidence.
- Target aliases and query families used.
- Query expansion rounds, budget usage, and newly discovered intelligence nodes.
- Source coverage matrix across domestic sources, international sources, code search, package registries, and archives.
- Best findings with evidence grade, source weight, technical similarity, calibrated confidence, freshness risk, and direct reuse risk.
- Stale intelligence explaining what old material still teaches and why it may no longer work.
- Reusable clues such as parameter names, bundle paths, vendor markers, global variables, call-chain hints, or old implementation details.
- A compact intelligence graph connecting target, APIs, parameters, bundles, functions, vendors, algorithms, and prior cases.
- Negative intelligence, conflicts, blind spots, and ranked investigation priorities for live validation.

See [examples/intel-brief-template.md](examples/intel-brief-template.md) for the report shape.

## Validation

Run the repository checks before publishing:

```bash
python scripts/validate_repo.py
python -m unittest discover -s tests
```

The GitHub Actions workflow runs the same checks on every push and pull request.

## Scope

Allowed:

- Public research on user-authorized targets.
- Prior-case discovery, source mapping, query generation, and evidence scoring.
- Defensive, educational, and interoperability-focused analysis.

Not allowed:

- Credential theft, session hijacking, account abuse, payment bypass, or privacy-invasive collection.
- Treating copied public code as verified without live validation.
- Expanding beyond the user's authorized target.

## License

MIT License. See [LICENSE](LICENSE).
