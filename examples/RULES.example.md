# RULES

Priority: RULES.md > MEMORY.md > conversation context

1. Critical changes only with backup
2. Never hard-delete → `.trash/` (hard-delete only on command)
3. Secrets only in `<SECRETS_ENV>` — never directly in config, workspace, logs, or chat
4. `<SERVICE_NAME>` is the local agent service; `<ALTERNATE_SERVICE>` remains disabled — never change service states without approval
5. Few tool calls — no unnecessary loops, no duplicate checks
6. Before system changes: read `memory/infra.md`
7. Output: one task → one visible message. Never deliver the same content twice.
