# Cursor Agent Skill

## Purpose
Cursor CLI-Agent for code analysis and planning in the workspace. Uses `cursor agent` in plan or ask mode for read-only analysis.

## Available Commands

| Command | Description | Mode |
|---------|-------------|------|
| `analyze <prompt>` | Code analysis, architecture review, vulnerability search | `--mode plan` (read-only) |
| `ask <prompt>` | Q&A mode, explanations, code understanding | `--mode ask` (read-only) |

## Deliberately NOT supported (initial release)
- **No execute** — Write access/implementation is not included in this version.
- **No `--force`/`--yolo`** — Not approved. Separate decision later if write access is desired.

## Security Boundaries
- **Default: Plan mode** — `--mode plan` and `--mode ask` do not modify files, only read and analyze.
- **Trust only for workspace** — `--trust` only for `<WORKSPACE>`, never for other directories.
- **No secrets** — This skill does not open, modify, or output `.env` files, API keys, or credentials.
- **No `cron/jobs.json`** — Runtime drift file is not read, modified, or committed.
- **API key** — `CURSOR_API_KEY` must be available from the running environment. The `.env` file is not opened, checked, modified, or output. The key is never passed as a CLI argument.
- **No persistent browser state** — This skill does not use a browser.

## Generated Files/Paths
- No direct file output. Analysis results are output as text/JSON in chat.

## Dependencies
- `cursor` CLI (must be installed separately)
- `CURSOR_API_KEY` must be set in the running environment

## Activation Status
**Read-only approved.** Allowed: `analyze` and `ask`. Not allowed: `execute`, `--force`, `--yolo`.
