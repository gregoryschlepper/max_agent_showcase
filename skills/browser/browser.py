#!/usr/bin/env python3
"""Browser skill: navigate, screenshot, extract, click.

Outputs are sandboxed to <WORKSPACE>/artifacts/browser/.
"""

import json
import sys
import time
from datetime import datetime
from pathlib import Path

# ── Configuration ────────────────────────────────────────────────
# Replace with your actual workspace path or set via environment variable.
ARTIFACTS_DIR = Path(__file__).resolve().parent.parent.parent / "artifacts" / "browser"
ARTIFACTS_DIR.mkdir(parents=True, exist_ok=True)

# ── State ────────────────────────────────────────────────────────
STATE_FILE = ARTIFACTS_DIR / "state.json"


def _save_state(url: str = "", title: str = "", status: str = "idle") -> None:
    state = {"url": url, "title": title, "status": status, "updated_at": datetime.now().isoformat()}
    STATE_FILE.write_text(json.dumps(state, ensure_ascii=False, indent=2) + "\n")


def _error_exit(msg: str) -> None:
    """Print clean JSON error and exit with non-zero code."""
    print(json.dumps({"ok": False, "error": msg}, ensure_ascii=False), file=sys.stderr)
    sys.exit(1)


def navigate(url: str) -> dict:
    """Navigate to a URL and capture page state."""
    try:
        # Placeholder: replace with actual browser automation (Playwright, etc.)
        _save_state(url=url, status="navigated")
        return {"ok": True, "url": url, "status": "navigated"}
    except Exception as e:
        _error_exit(str(e))


def screenshot() -> dict:
    """Capture a screenshot of the current page."""
    try:
        ts = datetime.now().strftime("%Y%m%d_%H%M%S")
        output_path = ARTIFACTS_DIR / f"screenshot_{ts}.png"
        # Placeholder: replace with actual screenshot logic
        output_path.touch()
        return {"ok": True, "path": str(output_path)}
    except Exception as e:
        _error_exit(str(e))


def extract() -> dict:
    """Extract readable text content from the current page."""
    try:
        ts = datetime.now().strftime("%Y%m%d_%H%M%S")
        output_path = ARTIFACTS_DIR / f"extract_{ts}.md"
        # Placeholder: replace with actual extraction logic
        output_path.write_text("# Extracted content\n\nPlaceholder.")
        return {"ok": True, "path": str(output_path)}
    except Exception as e:
        _error_exit(str(e))


def click(selector: str) -> dict:
    """Click an element on the current page."""
    try:
        # Placeholder: replace with actual click logic
        _save_state(status=f"clicked: {selector}")
        return {"ok": True, "selector": selector}
    except Exception as e:
        _error_exit(str(e))


def main() -> None:
    if len(sys.argv) < 2:
        _error_exit("Usage: browser.py <command> [args...]")

    command = sys.argv[1]

    if command == "navigate":
        if len(sys.argv) < 3:
            _error_exit("Usage: browser.py navigate <url>")
        result = navigate(sys.argv[2])
    elif command == "screenshot":
        result = screenshot()
    elif command == "extract":
        result = extract()
    elif command == "click":
        if len(sys.argv) < 3:
            _error_exit("Usage: browser.py click <selector>")
        result = click(sys.argv[2])
    else:
        _error_exit(f"Unknown command: {command}")

    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
