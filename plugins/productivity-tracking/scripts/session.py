#!/usr/bin/env python3
"""Read and update the active productivity session.

The productivity skills pre-approve this script and nothing else, so every
session operation goes through one of its subcommands instead of ad-hoc
shell:

    session.py start [goal1; goal2; ...]
    session.py log <task description>
    session.py summary
"""

import json
import sys
from datetime import datetime, timezone
from pathlib import Path

SESSION_FILE = Path.home() / ".claude" / "productivity" / "active-session.json"
TIME_FORMAT = "%Y-%m-%dT%H:%M:%SZ"
NO_SESSION = "No active session. Run /productivity:start first."


def load():
    try:
        session = json.loads(SESSION_FILE.read_text(encoding="utf-8"))
    except FileNotFoundError:
        sys.exit(NO_SESSION)
    except (OSError, ValueError) as error:
        sys.exit(f"Could not read {SESSION_FILE}: {error}")
    if not isinstance(session, dict):
        sys.exit(f"Could not read {SESSION_FILE}: not a session object")
    return session


def save(session):
    SESSION_FILE.parent.mkdir(parents=True, exist_ok=True)
    SESSION_FILE.write_text(json.dumps(session, indent=2), encoding="utf-8")


def parse_time(value):
    """Return an aware datetime for an ISO 8601 string, or None."""
    try:
        parsed = datetime.fromisoformat(str(value).replace("Z", "+00:00"))
    except ValueError:
        return None
    return parsed if parsed.tzinfo else parsed.replace(tzinfo=timezone.utc)


def start(text):
    now = datetime.now(timezone.utc)
    session = {
        "id": str(int(now.timestamp())),
        "started_at": now.strftime(TIME_FORMAT),
        "goals": [goal.strip() for goal in text.split(";") if goal.strip()],
        "tasks": [],
        "turns": 0,
    }
    save(session)
    print(json.dumps(session, indent=2))


def log(text):
    if not text:
        sys.exit("Nothing to log: pass the task description.")
    session = load()
    tasks = session.get("tasks")
    if not isinstance(tasks, list):
        tasks = session["tasks"] = []
    entry = {
        "description": text,
        "logged_at": datetime.now(timezone.utc).strftime(TIME_FORMAT),
    }
    tasks.append(entry)
    save(session)
    print(json.dumps({"logged": entry, "task_count": len(tasks)}, indent=2))


def summary():
    session = load()
    lines = ["Session Summary", "─" * 33]

    started = parse_time(session.get("started_at"))
    if started:
        seconds = max(0, int((datetime.now(timezone.utc) - started).total_seconds()))
        minutes = seconds // 60
        elapsed = (
            f"{minutes // 60}h {minutes % 60}m"
            if minutes >= 60
            else f"{minutes}m {seconds % 60}s"
        )
        utc = started.astimezone(timezone.utc)
        lines.append(f"Started:   {utc.strftime('%Y-%m-%d %H:%M')} UTC")
        lines.append(f"Elapsed:   {elapsed}")
    else:
        lines.append(f"Started:   {session.get('started_at', 'unknown')}")
    if session.get("turns"):
        lines.append(f"Turns:     {session['turns']}")

    goals = [str(goal) for goal in session.get("goals") or []]
    if goals:
        lines += ["", f"Goals ({len(goals)}):"]
        lines += [f"  · {goal}" for goal in goals]

    tasks = [task for task in session.get("tasks") or [] if isinstance(task, dict)]
    if tasks:
        tasks.sort(key=lambda task: str(task.get("logged_at", "")))
        lines += ["", f"Completed Tasks ({len(tasks)}):"]
        for task in tasks:
            logged = parse_time(task.get("logged_at"))
            stamp = logged.astimezone().strftime("%H:%M") if logged else "--:--"
            lines.append(f"  {stamp}  {task.get('description', '')}")

    print("\n".join(lines))


def main(argv):
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")  # the summary is not ASCII
    command = argv[1] if len(argv) > 1 else ""
    text = " ".join(argv[2:]).strip()
    if command == "start":
        start(text)
    elif command == "log":
        log(text)
    elif command == "summary":
        summary()
    else:
        sys.exit(__doc__.strip())


if __name__ == "__main__":
    main(sys.argv)
