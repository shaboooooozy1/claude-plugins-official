---
name: "productivity:start"
description: "Start a new productivity tracking session with optional semicolon-separated goals."
argument-hint: "[goal1; goal2; ...]"
allowed-tools: ['Bash(python3 "${CLAUDE_PLUGIN_ROOT}/scripts/session.py" start *)']
---

# Start Productivity Session

Initialize a new session file at `~/.claude/productivity/active-session.json` and optionally record goals.

## Steps

1. **Start the session** with the bundled script. Pass `$ARGUMENTS` unchanged as one single-quoted argument, writing any single quote inside it as `'\''` (pass `''` when it is empty, so the command still matches the pre-approved rule):
   ```sh
   python3 "${CLAUDE_PLUGIN_ROOT}/scripts/session.py" start '<goals>'
   ```
   The script creates `~/.claude/productivity/`, splits the goals on `;`, trims whitespace (empty string → empty goals array), and writes `~/.claude/productivity/active-session.json` (overwriting any existing file):
   ```json
   {
     "id": "<unix-timestamp>",
     "started_at": "<ISO 8601 datetime>",
     "goals": ["goal 1", "goal 2"],
     "tasks": [],
     "turns": 0
   }
   ```
   It prints the new session as JSON.

2. **Confirm** to the user: show start time and the goals list. If no goals, print "No goals set". Keep it to one short message.

## Notes

- Only the command above is pre-approved. Do not read or write the session file any other way.
- Overwriting an existing session starts fresh — no warning needed.
- Goals are reminders only; they are not automatically marked complete.
- Example: `/productivity:start Build auth module; Write tests; Update docs`
