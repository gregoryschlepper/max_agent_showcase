# Architecture

## Overview

This blueprint is built on **Nanobot**, a local-first AI agent framework. The agent runs as a system service on the user's machine and communicates primarily through Telegram.

```
┌─────────────┐     ┌──────────────────┐     ┌──────────────┐
│   Telegram   │────▶│  Nanobot Gateway │────▶│  LLM Provider │
│   (TTS)      │◀────│  (WebSocket)     │◀────│  (OpenRouter) │
└─────────────┘     └──────────────────┘     └──────────────┘
                           │
                    ┌──────┴──────┐
                    │   Skills    │
                    │  (modular)  │
                    └─────────────┘
```

## Components

### Nanobot Gateway

- Local HTTP/WebSocket gateway (default: `127.0.0.1:<port>`)
- Routes messages between channels and the LLM
- Can serve a static WebUI if assets are present
- Never exposed to the public internet

### Telegram Channel

- Primary user interface
- Supports text and voice (TTS/STT)
- Configured via Nanobot's channel settings
- Chat ID is stored in runtime config, not in versioned files

### Skills

- Self-contained modules in `skills/<name>/`
- Each skill has a `SKILL.md` (instructions for the agent)
- Optional `scripts/` directory for executable helpers
- Skills are loaded at runtime — no code changes needed to add/remove
- Security boundaries are defined per-skill

### Scheduled Jobs

- Managed via Nanobot's built-in cron scheduler
- Jobs stored in runtime state (`cron/jobs.json`) — **not versioned**
- Typical jobs: daily briefings, cost reports, periodic checks
- Jobs trigger agent runs — they are not standalone scripts

### Runtime State Separation

| Category | Location | Versioned? |
|---|---|---|
| Config | `<CONFIG_PATH>/config.json` | No (contains references) |
| Secrets | `<SECRETS_ENV>` | Never |
| Skills | `<WORKSPACE>/skills/` | Yes |
| Rules & Soul | `<WORKSPACE>/SOUL.md`, `RULES.md` | Yes (sanitized) |
| Memory | `<WORKSPACE>/memory/` | No (personal data) |
| Sessions | `<WORKSPACE>/sessions/` | No |
| Cron jobs | `<WORKSPACE>/cron/` | No |
| Mail state | `<WORKSPACE>/mail/` | No |
| Cost data | `<WORKSPACE>/cost-tracking/` | No |

### Git Hygiene

- Only skills, docs, examples, and templates are tracked
- All runtime data, secrets, and personal memory are excluded via `.gitignore`
- The private workspace and the public showcase are **separate directories**
- No push from the private workspace — export and sanitize first

## File Flow

```
User message → Telegram → Nanobot Gateway → LLM → Skills (if triggered) → Response → Telegram
                                                              ↓
                                                    Scheduled jobs (cron)
                                                              ↓
                                                    Runtime state (not versioned)
```
