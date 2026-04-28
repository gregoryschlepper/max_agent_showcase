---
name: facts-and-decisions
description: Store, retrieve, or list long-lived facts and decisions. Use this skill when the user explicitly asks to save something as a fact or decision, query it, or list them.
---

# Facts and Decisions

Explicit channel for fixed project truths, separate from conversation history and from Dream.

## Write Rule

Writing **only on explicit instruction** from the user. Do not automatically derive or store from conversations.

Trigger examples:
- "Remember as fact: …"
- "This is a decision: …"
- "Write to decisions: …"

## Usage

```bash
python3 scripts/store.py get_fact <key>
python3 scripts/store.py set_fact <key> <value> [scope]
python3 scripts/store.py list_decisions [topic]
python3 scripts/store.py save_decision <topic> <decision> <rationale_short>
```

## Files

- `facts.yaml` — Project facts (empty template)
- `decisions.yaml` — Project decisions (empty template)
- `write_log.txt` — Log of all write operations
