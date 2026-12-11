---
name: "productivity:log"
description: "Log a completed task to the active productivity session."
argument-hint: "<task description>"
allowed-tools: ['Bash(python3 "${CLAUDE_PLUGIN_ROOT}/scripts/session.py" log *)']
---

# Log Completed Task

Append a completed task entry to the active productivity session.

## Steps

1. **Check arguments.** If `$ARGUMENTS` is empty, ask the user what task to log and stop.

2. **Append the task** with the bundled script. Pass `$ARGUMENTS` unchanged as one single-quoted argument, writing any single quote inside it as `'\''`:
   ```sh
   python3 "${CLAUDE_PLUGIN_ROOT}/scripts/session.py" log '<task>'
   ```
   The script adds this entry to the `tasks` array in `~/.claude/productivity/active-session.json`, keeps the existing tasks, and prints the entry with the running task count:
   ```json
   { "description": "<task>", "logged_at": "<ISO 8601 datetime>" }
   ```
   If it reports that there is no active session, tell the user to run `/productivity:start` first and stop.

3. **Confirm:** show the logged task and running task count (e.g., "Logged: Set up JWT middleware (3 tasks total)").

## Notes

- Only the command above is pre-approved. Do not read or write the session file any other way.
