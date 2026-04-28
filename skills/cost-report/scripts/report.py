#!/usr/bin/env python3
"""Cost report: aggregate LLM usage from systemd journal with persistent tracking.

Data is accumulated in JSON files under cost-tracking/ so journal rotation
doesn't lose entries.  The 09:00 cron job reports the *previous* day.
"""

import json
import re
import subprocess
import sys
from datetime import date, timedelta
from pathlib import Path

# ── Pricing configuration ────────────────────────────────────────
# Replace with your model's actual pricing.
PRICING = {
    "your-model/name": {
        "input_per_m": 0.0,
        "cached_input_per_m": 0.0,
        "output_per_m": 0.0,
        "pricing_checked_at": "YYYY-MM-DD",
    }
}

USAGE_RE = re.compile(
    r"LLM usage: prompt=(\d+) completion=(\d+) cached=(\d+)"
)

TRACKING_DIR = Path(__file__).resolve().parent.parent / "cost-tracking"


# ── journal helpers ──────────────────────────────────────────────

def read_journal(since: str) -> list[str]:
    try:
        r = subprocess.run(
            ["journalctl", "--user", "-u", "<SERVICE_NAME>",
             "--since", since, "--no-pager"],
            capture_output=True, text=True, timeout=30,
        )
        return r.stdout.splitlines() if r.returncode == 0 else []
    except Exception:
        return []


def parse(lines: list[str]) -> tuple[int, int, int, int]:
    prompt = comp = cached = calls = 0
    for line in lines:
        m = USAGE_RE.search(line)
        if not m:
            continue
        prompt += int(m.group(1))
        comp += int(m.group(2))
        cached += int(m.group(3))
        calls += 1
    return prompt, comp, cached, calls


# ── cost calculation ─────────────────────────────────────────────

def calc_cost(prompt: int, comp: int, cached: int) -> float:
    p = PRICING["your-model/name"]
    effective_prompt = max(prompt - cached, 0)
    return (
        effective_prompt / 1_000_000 * p["input_per_m"]
        + cached / 1_000_000 * p["cached_input_per_m"]
        + comp / 1_000_000 * p["output_per_m"]
    )


# ── persistent tracking ──────────────────────────────────────────

def _tracking_file(day: date) -> Path:
    TRACKING_DIR.mkdir(parents=True, exist_ok=True)
    return TRACKING_DIR / f"{day.isoformat()}.json"


def load_tracking(day: date) -> dict:
    fp = _tracking_file(day)
    if fp.exists():
        try:
            return json.loads(fp.read_text())
        except (json.JSONDecodeError, OSError):
            pass
    return {
        "period": day.isoformat(),
        "model": "your-model/name",
        "total_calls": 0,
        "prompt_tokens": 0,
        "completion_tokens": 0,
        "cached_tokens": 0,
    }


def save_tracking(day: date, data: dict) -> None:
    fp = _tracking_file(day)
    fp.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")


def accumulate(day: date) -> dict:
    """Read journal for *day*, merge with saved tracking file, persist & return."""
    since = day.isoformat()
    prompt, comp, cached, calls = parse(read_journal(since))

    saved = load_tracking(day)

    # Journal is the source of truth — always overwrite with latest totals
    merged = {
        "period": day.isoformat(),
        "model": "your-model/name",
        "total_calls": calls,
        "prompt_tokens": prompt,
        "completion_tokens": comp,
        "cached_tokens": cached,
        "total_tokens": prompt + comp,
        "cache_hit_ratio": round(cached / prompt, 2) if prompt > 0 else 0.0,
        "estimated_cost_usd": round(calc_cost(prompt, comp, cached), 2),
    }

    save_tracking(day, merged)
    return merged


# ── CLI ──────────────────────────────────────────────────────────

def main():
    target = date.today() - timedelta(days=1)   # default: yesterday
    if len(sys.argv) > 1:
        target = date.fromisoformat(sys.argv[1])

    try:
        result = accumulate(target)
        print(json.dumps(result, ensure_ascii=False, indent=2))
    except Exception as exc:
        print(json.dumps({
            "period": target.isoformat(),
            "model": "your-model/name",
            "total_calls": 0,
            "prompt_tokens": 0,
            "completion_tokens": 0,
            "cached_tokens": 0,
            "total_tokens": 0,
            "cache_hit_ratio": 0.0,
            "estimated_cost_usd": 0.0,
            "error": str(exc),
        }, ensure_ascii=False, indent=2))
        sys.exit(1)


if __name__ == "__main__":
    main()
