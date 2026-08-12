# Reverse Intel Brief Template

## Target Profile

- Domain/app:
- Primary type:
- Secondary types:
- Confidence:
- Aliases:
- API paths or bundles:
- Parameters/headers/cookies:
- Vendor/protection clues:
- Time scope:

## Query Rounds

| Round | Query Focus | New Nodes Found | Decision |
| --- | --- | --- | --- |
| 1 | aliases, target, known parameters |  | expand, narrow, or stop |
| 2 | extracted nodes |  | expand, narrow, or stop |

## Coverage Matrix

| Source Class | Searched | Useful Hits | Best Lead | Blind Spot |
| --- | --- | ---: | --- | --- |
| General search | yes/no | 0 |  |  |
| Code search | yes/no | 0 |  |  |
| Domestic sources | yes/no | 0 |  |  |
| International sources | yes/no | 0 |  |  |
| Package registries | yes/no | 0 |  |  |
| Archives/cache | yes/no | 0 |  |  |

## Best Evidence

| Grade | Source | Date | Source Weight | Technical Similarity | Freshness Risk | Reuse Risk | Why It Matters |
| --- | --- | --- | ---: | ---: | --- | --- | --- |
| A/B/C/D | title + URL | visible date | 0-10 | 0-60 | low/medium/high | low/medium/high | reusable clue |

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

## Next Probes

- Live bundle strings to search:
- Hooks or breakpoints to place:
- API calls to compare:
- Evidence that would invalidate public code:
