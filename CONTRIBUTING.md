# Contributing

Contributions are welcome when they improve source coverage, query quality, safety boundaries, or validation.

## Good Contributions

- Add high-signal public sources with a clear reason.
- Improve query templates for a protection family, language, or source type.
- Tighten evidence scoring or reporting structure.
- Add tests for query generation or skill package validation.

## Keep The Skill Lean

Put long source lists and playbooks in `references/`. Keep `SKILL.md` focused on the core workflow so it remains cheap for an agent to load.

## Validation

Run:

```bash
python scripts/validate_repo.py
python -m unittest discover -s tests
```

Do not include private targets, live credentials, cookies, session tokens, or proprietary code in issues, examples, tests, or docs.
