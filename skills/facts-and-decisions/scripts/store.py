#!/usr/bin/env python3
"""Facts and decisions store: explicit, human-editable YAML persistence."""

import sys
from datetime import date
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
FACTS_FILE = BASE / "facts.yaml"
DECISIONS_FILE = BASE / "decisions.yaml"
LOG_FILE = BASE / "write_log.txt"

VALID_SCOPES = {"max"}

USAGE = """Usage: store.py <operation> [args...]
  get_fact <key>
  set_fact <key> <value> [scope]
  list_decisions [topic]
  save_decision <topic> <decision> <rationale_short>"""


def _usage_exit() -> None:
    print(USAGE, file=sys.stderr)
    sys.exit(1)


def _read_yaml(path: Path) -> list[dict]:
    try:
        text = path.read_text().strip()
    except FileNotFoundError:
        return []
    except OSError as e:
        print(f"Cannot read {path}: {e}", file=sys.stderr)
        sys.exit(1)

    if not text or text in ("[]", "---"):
        return []

    import yaml

    try:
        data = yaml.safe_load(text)
    except yaml.YAMLError as e:
        print(f"Invalid YAML in {path}: {e}", file=sys.stderr)
        sys.exit(1)

    if data is None:
        return []
    if isinstance(data, list):
        return data
    print(
        f"Invalid YAML root in {path}: expected sequence (list), got {type(data).__name__}",
        file=sys.stderr,
    )
    sys.exit(1)


def _write_yaml(path: Path, data: list[dict]) -> None:
    import yaml
    path.write_text(yaml.dump(data, allow_unicode=True, default_flow_style=False).strip() + "\n")


def _log(operation: str, key: str) -> None:
    today = date.today().isoformat()
    with open(LOG_FILE, "a") as f:
        f.write(f"{today} | {operation} | {key}\n")


def get_fact(key: str) -> None:
    for entry in _read_yaml(FACTS_FILE):
        if entry.get("key") == key:
            print(entry.get("value", ""))
            return
    print("")


def set_fact(key: str, value: str, scope: str = "max") -> None:
    if scope not in VALID_SCOPES:
        print(f"Invalid scope: {scope}", file=sys.stderr)
        sys.exit(1)
    facts = _read_yaml(FACTS_FILE)
    today = date.today().isoformat()
    for entry in facts:
        if entry.get("key") == key:
            entry["value"] = value
            entry["scope"] = scope
            entry["updated_at"] = today
            _write_yaml(FACTS_FILE, facts)
            _log("set_fact", key)
            return
    facts.append({"key": key, "value": value, "scope": scope, "updated_at": today})
    _write_yaml(FACTS_FILE, facts)
    _log("set_fact", key)


def list_decisions(topic: str | None = None) -> None:
    decisions = _read_yaml(DECISIONS_FILE)
    if topic:
        decisions = [d for d in decisions if d.get("topic") == topic]
    for d in decisions:
        print(f"[{d.get('topic')}] {d.get('decision')} — {d.get('rationale_short')}")


def save_decision(topic: str, decision: str, rationale: str) -> None:
    decisions = _read_yaml(DECISIONS_FILE)
    today = date.today().isoformat()
    for entry in decisions:
        if entry.get("topic") == topic:
            entry["decision"] = decision
            entry["rationale_short"] = rationale
            entry["updated_at"] = today
            _write_yaml(DECISIONS_FILE, decisions)
            _log("save_decision", topic)
            return
    decisions.append({"topic": topic, "decision": decision, "rationale_short": rationale, "updated_at": today})
    _write_yaml(DECISIONS_FILE, decisions)
    _log("save_decision", topic)


def main() -> None:
    if len(sys.argv) < 2:
        _usage_exit()
    op = sys.argv[1]
    if op == "get_fact":
        if len(sys.argv) < 3:
            _usage_exit()
        get_fact(sys.argv[2])
    elif op == "set_fact":
        if len(sys.argv) < 4:
            _usage_exit()
        set_fact(sys.argv[2], sys.argv[3], sys.argv[4] if len(sys.argv) > 4 else "max")
    elif op == "list_decisions":
        list_decisions(sys.argv[2] if len(sys.argv) > 2 else None)
    elif op == "save_decision":
        if len(sys.argv) < 5:
            _usage_exit()
        save_decision(sys.argv[2], sys.argv[3], sys.argv[4])
    else:
        print(f"Unknown operation: {op}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
