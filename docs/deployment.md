# Deployment Guide

This guide covers a generic local deployment of a Nanobot-based personal agent. All paths use placeholders — replace them with your actual values.

## Prerequisites

- Linux or macOS
- Python 3.11+
- Nanobot installed and configured
- Telegram Bot Token (from @BotFather)
- LLM API key (e.g., OpenRouter)

## Directory Layout

```
<WORKSPACE>/
├── SOUL.md              # Agent personality
├── RULES.md             # Behavioral rules
├── USER.md              # User profile (your data)
├── AGENTS.md            # Agent instructions
├── skills/              # Skill modules
├── docs/                # Documentation
├── examples/            # Templates
└── templates/           # Skill skeletons
```

## Step 1: Create Workspace

```bash
mkdir -p <WORKSPACE>
cd <WORKSPACE>
```

Copy the example templates:

```bash
cp examples/SOUL.example.md SOUL.md
cp examples/RULES.example.md RULES.md
cp examples/USER.example.md USER.md
cp examples/AGENTS.example.md AGENTS.md
```

## Step 2: Configure Nanobot

Edit your Nanobot config (typically at `<CONFIG_PATH>/config.json`):

- Set `workspace` to your `<WORKSPACE>` path
- Configure your Telegram channel with the bot token
- Set your LLM provider and API key reference
- Enable/disable channels as needed

**Never store API keys directly in config files.** Use environment variable references like `${VAR_NAME}` and store actual values in `<SECRETS_ENV>`.

## Step 3: Set Up Secrets

Create your secrets file:

```bash
mkdir -p <WORKSPACE>/.secrets
chmod 700 <WORKSPACE>/.secrets
touch <WORKSPACE>/.secrets/max.env
chmod 600 <WORKSPACE>/.secrets/max.env
```

Add your keys:

```
OPENROUTER_API_KEY=your_key_here
TELEGRAM_BOT_TOKEN=your_bot_token_here
```

## Step 4: Create System Service

Create a systemd service file (Linux):

```ini
[Unit]
Description=<SERVICE_NAME>
After=network.target

[Service]
Type=simple
EnvironmentFile=<SECRETS_ENV>
ExecStart=nanobot agent run
WorkingDirectory=<WORKSPACE>
Restart=on-failure

[Install]
WantedBy=default.target
```

Enable and start:

```bash
sudo systemctl enable <SERVICE_NAME>
sudo systemctl start <SERVICE_NAME>
```

## Step 5: Add Skills

Copy skills into your workspace:

```bash
cp -r /path/to/skills/browser <WORKSPACE>/skills/
cp -r /path/to/skills/disciplined-search <WORKSPACE>/skills/
```

Skills are auto-discovered by Nanobot when placed in the `skills/` directory.

## Step 6: Verify

Check service status:

```bash
systemctl status <SERVICE_NAME>
```

Send a test message to your Telegram bot. The agent should respond.

## Git Setup (Optional)

If you want to version-control your workspace:

```bash
cd <WORKSPACE>
git init
# Ensure .gitignore excludes secrets, state, and runtime data
git add skills/ docs/ examples/ templates/ .gitignore LICENSE README.md
git commit -m "Initial agent setup"
```

**Commit personal config files with care:**

- `SOUL.md`, `RULES.md`, `USER.md`, `AGENTS.md` may contain personal data — only commit after a thorough sanitization review
- Recommended: keep personalized root-level config files local, or commit only sanitized examples (e.g. `examples/*.md`)
- Templates, skills, docs, and code are safe to commit

**Never commit:**

- `.env` files or secrets
- `cron/jobs.json` or runtime state
- Session files or chat history
- Mail state or cost-tracking data
- Memory files with personal information

## Troubleshooting

| Issue | Check |
|---|---|
| Agent doesn't respond | Service status, Telegram bot token |
| Skills not loading | `SKILL.md` format, directory structure |
| API errors | Key validity, provider status |
| Service won't start | Logs: `journalctl -u <SERVICE_NAME>` |
