---
name: disciplined-search
description: When you need to quickly check what's available on the web about a topic, but deliberately want minimal material — few results, short snippets, no full-page fetches, no follow-up research. Ideal for a compact fact or source check before the next step.
---

# Disciplined Search

Web search with guardrails against context and cost avalanches.

## Rules

- DuckDuckGo as provider
- Maximum 3 results
- Per result: title, source, url, snippet (max 200 chars)
- No full-text fetch
- No automatic follow-up research
- Exactly one search call per request
- Output as JSON

## Usage

```bash
python3 scripts/search.py "<query>"
```
