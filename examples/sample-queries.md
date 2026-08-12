# Sample Query Session

Round-one query command:

```bash
python skills/web-reverse-intel/scripts/build_queries.py \
  --domain example.com \
  --brand ExampleApp \
  --param x-token \
  --param sign \
  --api /api/search \
  --vendor Akamai \
  --target-type web_api_signature \
  --format markdown \
  --limit 12
```

Representative output:

```markdown
## Aliases

- example.com
- example
- ExampleApp

## Broad Queries

- "example.com" "JS逆向"
- "example.com" "web scraping"
- "x-token" "signature"
- "/api/search" "headers"

## Site Queries

- site:github.com "example.com" "signature"
- site:52pojie.cn "ExampleApp" "逆向"

## Code Queries

- "example.com" "sign" "function"
- "x-token" "requests"
```

Entity extraction from a useful finding:

```bash
python skills/web-reverse-intel/scripts/extract_entities.py --text \
  'ExampleApp attaches x-token in /api/search from function generateToken inside app.123.js. It mentions Akamai bm_sz and SHA-256.' \
  --format markdown
```

Representative entities:

```markdown
## Endpoints

- `/api/search`

## Files

- `app.123.js`

## Functions

- `generateToken`

## Params

- `x-token`

## Vendors

- `akamai`

## Algorithms

- `SHA-256`
```

Second-round expansion:

```bash
python skills/web-reverse-intel/scripts/expand_queries.py \
  --node generateToken \
  --node app.123.js \
  --node bm_sz \
  --alias example.com \
  --format markdown \
  --limit 8
```

Evidence scoring example:

```bash
python skills/web-reverse-intel/scripts/score_evidence.py \
  --grade B \
  --source-class github_repo \
  --technical-similarity 35 \
  --freshness-risk medium \
  --reuse-risk high \
  --positive "same parameter and bundle family" \
  --negative "no live request trace" \
  --format markdown
```

Graph generation example:

```bash
python skills/web-reverse-intel/scripts/extract_entities.py --file finding.txt --format json > nodes.json
python skills/web-reverse-intel/scripts/build_graph.py --nodes-file nodes.json --target example.com
```
