---
name: cost-report
description: Token and cost report from the systemd journal with persistent tracking. Use this skill when the user asks about API costs, token consumption, or usage evaluation.
---

# Cost Report

Token and cost report from the systemd journal with persistent tracking.

## Usage

```bash
# Report for yesterday (default — for the 09:00 cron)
python3 scripts/report.py

# Report for a specific day
python3 scripts/report.py 2026-04-17

# Report for today (on request)
python3 scripts/report.py 2026-04-18
```

## Persistent Data

Cumulative daily data is stored in `cost-tracking/YYYY-MM-DD.json`.
This prevents data loss on journal rotation.

## Cron

Once daily at 09:00 — report for the previous day.
