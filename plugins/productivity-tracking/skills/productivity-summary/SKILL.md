---
name: "productivity:summary"
description: "Show a summary of the current productivity session including elapsed time, goals, and completed tasks."
allowed-tools: ['Bash(python3 "${CLAUDE_PLUGIN_ROOT}/scripts/session.py" summary)']
---

# Productivity Session Summary

Read the active session and display a formatted summary.

## Steps

1. **Render the summary** with the bundled script:
   ```sh
   python3 "${CLAUDE_PLUGIN_ROOT}/scripts/session.py" summary
   ```
   If it reports that there is no active session, tell the user and stop.

2. **Print the script output unchanged** inside a fenced code block to preserve alignment:
   ```
   Session Summary
   ─────────────────────────────────
   Started:   2025-04-30 14:23 UTC
   Elapsed:   1h 12m
   Turns:     8

   Goals (2):
     · Build auth module
     · Write tests

   Completed Tasks (3):
     14:31  Set up JWT middleware
     14:45  Add login endpoint
     15:02  Write unit tests
   ```

## Notes

- Only the command above is pre-approved. Do not read the session file any other way.
- The script expresses elapsed time as `Xh Ym` if ≥60 min, `Xm Ys` if <60 min.
- The script omits empty sections: no Goals if none were set, no Tasks if none logged, no Turns line if `turns` is 0.
- All goals use `·` — they are reminders, not auto-completed.
- Tasks are sorted by `logged_at` ascending, with timestamps in the local timezone.
