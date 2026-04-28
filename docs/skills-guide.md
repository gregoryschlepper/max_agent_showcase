# Skills Guide

## What is a Skill?

A skill is a modular extension that teaches the agent a new capability. Skills are self-contained directories with:

- **`SKILL.md`** — Instructions for the agent (when and how to use the skill)
- **`scripts/`** (optional) — Executable helper scripts (Python, Bash, etc.)

## Structure

```
skills/<skill-name>/
├── SKILL.md              # Required: agent instructions
├── scripts/              # Optional: helper scripts
│   └── helper.py
└── references/           # Optional: reference data
    └── example.json
```

## SKILL.md Format

```yaml
---
name: skill-name
description: Short description of when to use this skill.
---

# Skill Name

Purpose and context.

## Rules

- Rule 1
- Rule 2

## Usage

How the agent invokes scripts or uses the skill.

## Security Boundaries

What the skill must NOT do.
```

## Security Boundaries

Every skill should define its own security boundaries:

- **No secret access** — Skills must never read, modify, or output `.env` files or credentials
- **No runtime state modification** — Skills should not touch `cron/jobs.json`, session files, or mail state
- **Workspace-scoped file access** — File operations should stay within `<WORKSPACE>/`
- **Explicit user consent** — Destructive actions require explicit confirmation
- **Read-only by default** — Skills should analyze before modifying

## Example: Browser Skill

The browser skill demonstrates a well-bounded skill:

- **Purpose**: Navigate websites, extract content, take screenshots
- **Commands**: `navigate`, `screenshot`, `extract`, `click`
- **Forbidden**: `fill`, `js`, `login` (write operations blocked)
- **Output directory**: `<WORKSPACE>/artifacts/browser/` (sandboxed)
- **Error handling**: Returns clean JSON with non-zero exit code, no tracebacks

```yaml
---
name: browser
description: Navigate websites, extract content, and capture screenshots.
---

# Browser Skill

## Available Commands

| Command | Description |
|---------|-------------|
| `navigate <url>` | Open a URL and capture the page |
| `screenshot` | Capture current page screenshot |
| `extract` | Extract readable text content |
| `click <selector>` | Click an element on the page |

## Forbidden Commands

- `fill` — No form filling
- `js` — No JavaScript execution
- `login` — No authentication flows

## Security

- Output files go to `<WORKSPACE>/artifacts/browser/`
- Errors return clean JSON: `{"ok": false, "error": "..."}`
- No secrets or credentials are accessed
```

## Adding a New Skill

1. Create `skills/<name>/SKILL.md` with clear instructions
2. Add `scripts/` if executable helpers are needed
3. Define security boundaries in the SKILL.md
4. Test with the agent before committing
5. Document usage patterns in the skill description
