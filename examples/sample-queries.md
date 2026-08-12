# Sample Query Session

Example command:

```bash
python skills/web-reverse-intel/scripts/build_queries.py \
  --domain example.com \
  --brand ExampleApp \
  --param x-token \
  --param sign \
  --api /api/search \
  --vendor Akamai \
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
