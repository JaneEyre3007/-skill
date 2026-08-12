---
name: web-reverse-intel
description: Pre-reverse intelligence workflow for searching public prior cases, code, writeups, and discussion before hands-on website/app reverse engineering. Use before opening debuggers, browser automation, deobfuscation, or protocol recovery when the target may involve request signing, encryption parameters, anti-bot challenges, JS/WASM bundles, headers, cookies, tokens, or crawler reverse engineering. Also use when the user asks to search domestic or international reverse cases, build an intel net, compare public implementations, or summarize reusable evidence for web/API reverse engineering.
---

# Web Reverse Intel

## Purpose

Use this skill to search public sources for prior reverse-engineering cases before doing hands-on analysis. The goal is to find reusable clues, not to blindly copy code: collect evidence, score freshness, verify against the current target, and explain what is still uncertain.

Work only with public materials and user-authorized targets. Do not present third-party code as guaranteed working without validation, and do not help with credential theft, account abuse, payment bypass, or privacy-invasive collection.

## Preflight Rule

Run this skill as a first pass when the user provides a target website, app, API, parameter, protection marker, or JS bundle and has not explicitly asked to skip public research. Spend a bounded search pass gathering public intelligence before dynamic debugging, AST restoration, browser hooks, environment patching, iv8 execution, or protocol replay.

If another reverse-engineering skill is also relevant, use this skill first to collect vocabulary, known aliases, old implementations, and vendor clues; then hand off the live technical work to the narrower reverse skill.

## Intake

Start by extracting or asking for the smallest useful target profile:

- Target domain, app name, product name, or platform alias.
- API path, JS bundle URL, package name, or mobile app identifier if available.
- Suspicious parameter/header/cookie names such as `sign`, `signature`, `token`, `x-s`, `a_bogus`, `h5st`, `m_sign`, `anti-content`, `captcha`, or challenge cookies.
- Error names, response codes, vendor clues, or protection names such as Ruishu, Akamai, Cloudflare, GeeTest, Tencent Captcha, Dingxiang, Aliyun, or WebAssembly.
- Time sensitivity: latest-only, historical lineage, or broad background.

If the user only gives a website, derive aliases from the domain and brand names first; ask a question only when the target is ambiguous.

## Workflow

1. Build aliases: combine domain, brand names, app names, endpoint paths, parameter names, SDK names, protection vendor names, and Chinese/English reverse terms.
2. Generate queries: run `scripts/build_queries.py` when a concrete target or parameter list exists, then adapt the output rather than manually inventing every query.
3. Search broadly first: use general search engines, code search, forums, blogs, security communities, package registries, video/search indexes, and archived pages.
4. Search narrowly second: use `site:` queries, exact quoted strings, file/language filters, package names, endpoint fragments, and old parameter names.
5. Cross-check hits: prefer exact target/domain matches, current-year posts, runnable repositories, screenshots or packet traces, and discussion threads with corrections.
6. Validate cautiously: compare public code assumptions against the current JS/API shape before reusing signatures, constants, salts, or environment patches.
7. Report coverage: list searched source classes, best findings, likely stale items, unresolved gaps, and suggested next probes.

## Source References

Read `references/search-sources.md` when choosing where to search. It lists domestic and international source pools, code search surfaces, package registries, forum/blog communities, archive sources, and priority rules.

Read `references/query-playbook.md` when constructing query variants, especially for Chinese/English terms, exact-match operators, parameter names, and vendor/protection keywords.

## Evidence Scoring

Score each finding before treating it as useful:

- **A: Direct and fresh** - exact target or parameter match, recent, includes code or trace, and matches the current target structure.
- **B: Adjacent** - same vendor/protection family, same app ecosystem, or same signing library but not the exact target.
- **C: Historical clue** - old target-specific posts, stale repos, or archived snippets that explain naming, call chains, or prior algorithms.
- **D: Weak** - SEO reposts, uncited summaries, AI-looking code dumps, or snippets without target evidence.

Use A/B findings to guide implementation. Use C findings for vocabulary, old entry points, and lineage. Mention D findings only when there is little else.

## Output Format

When presenting results, include:

- Target aliases and query families used.
- Source coverage by class, not just individual links.
- Best findings with title, source, date when visible, why it matters, and freshness risk.
- Reusable clues such as parameter names, bundle names, vendor markers, environment reads, or candidate call chains.
- Gaps and next actions for live validation.

Never claim the search is exhaustive. Say "covered these surfaces" and identify blind spots such as login-only forums, paid content, deleted repositories, or region-restricted search results.
