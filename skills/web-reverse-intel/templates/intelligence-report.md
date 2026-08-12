# Web Reverse Intelligence Brief

## Target Profile

- Target:
- Primary type:
- Secondary types:
- Confidence:
- Seed aliases:
- Seed parameters, headers, cookies:
- Seed endpoints or bundles:

## Search Rounds

| Round | Query Focus | New Nodes Found | Decision |
| --- | --- | --- | --- |
| 1 | aliases, target, known parameters |  | expand, narrow, or stop |
| 2 | extracted nodes |  | expand, narrow, or stop |

## Coverage Matrix

| Source Class | Searched | Useful Hits | Best Lead | Blind Spot |
| --- | --- | ---: | --- | --- |
| General search | yes/no | 0 |  |  |
| Code search | yes/no | 0 |  |  |
| Domestic forums/blogs | yes/no | 0 |  |  |
| International communities | yes/no | 0 |  |  |
| Package registries | yes/no | 0 |  |  |
| Archives/cache | yes/no | 0 |  |  |
| Video/social pointers | yes/no | 0 |  |  |

## Best Evidence

| Grade | Source | Date | Source Weight | Technical Similarity | Freshness Risk | Reuse Risk | Why It Matters |
| --- | --- | --- | ---: | ---: | --- | --- | --- |
| A/B/C/D |  |  |  |  | low/medium/high | low/medium/high |  |

## Stale Intelligence

| Case | Why It May Be Stale | Useful Clues Left | Live Check |
| --- | --- | --- | --- |
|  |  |  |  |

## Intelligence Graph

```mermaid
graph TD
  Target["Target"]
  Target --> API["API / endpoint"]
  Target --> Param["Parameter / header / cookie"]
  Target --> Bundle["JS/WASM bundle"]
  Bundle --> Function["Function / export"]
  Function --> Algorithm["Algorithm / vendor / runtime clue"]
  Case["Prior case"] --> Function
```

## Next Validation Probes

- Search current bundles for:
- Hook or breakpoint candidates:
- Request fields to compare:
- Public assumptions to reject first:
