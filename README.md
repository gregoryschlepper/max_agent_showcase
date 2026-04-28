# MAX Agent Showcase

A sanitized blueprint for a local, Nanobot-based personal AI agent.

## What is this?

This repository contains the **structure, skills, rules, and patterns** of a production-grade personal agent built on [Nanobot](https://github.com/nanobot-ai/nanobot). It is a **showcase / blueprint** — not a plug-and-play production config.

## What's included

- **Skills** — modular capabilities (browser automation, disciplined search, cost reporting, facts & decisions, and more)
- **Rules & Soul** — behavioral guidelines and personality templates for your agent
- **Examples** — sanitized templates for `SOUL.md`, `RULES.md`, `USER.md`, `AGENTS.md`
- **Docs** — architecture overview, skills guide, deployment guide
- **Templates** — skill skeleton and config snippets to start your own

## What's NOT included

- No secrets, API keys, or credentials
- No personal data, names, or contact information
- No runtime state, session history, or logs
- No email accounts, calendar IDs, or chat IDs
- No cost-tracking data or usage metrics

## Quick start

1. Install Nanobot
2. Copy the `examples/` templates into your workspace
3. Customize `SOUL.md`, `RULES.md`, and `USER.md` with your own values
4. Drop skills into your `skills/` directory
5. Configure your channels in Nanobot's config

See `docs/deployment.md` for a step-by-step guide.

## Structure

```
├── docs/              # Architecture, skills guide, deployment
├── skills/            # Ready-to-use skill modules
├── examples/          # Template files with placeholders
├── templates/         # Skill skeleton & config snippets
├── README.md
├── LICENSE
└── .gitignore
```

## License

MIT — see [LICENSE](LICENSE) for details.
