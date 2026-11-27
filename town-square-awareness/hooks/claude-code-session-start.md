# Claude Code session-start hook pattern

This is a pattern note and an example, not a hook installed in this repo. Copy and adapt it into the project where Claude Code actually runs.

## What the hook should do

On session start (and on resume), the hook compares current announcements with what this session can already see — in practice, announcements newer than the shared `claude-code` [pointer](../announcements/pointers/), plus any still-active items addressed to `everyone` or `claude-code` that are not yet in `read_by`.

- If nothing is new, print a one-line "no new announcements" message and exit 0.
- If there are new items, print a short list (id, kind, summary, audience).
- If any new item has `requires_restart: true` (usually a standing-instruction change or a review outcome the session should reload), **flag a restart advisory**. Do not restart the session. Do not block startup. Tell the user that something newer may require a restart, and let them choose: restart, or continue this session.
- Exit 0 in every case so a missing file or a script error cannot stall Claude Code. If the check itself fails, print a warning and still exit 0.

The hook should not stamp `read_by` or update the pointer. Those are actions the session takes after it has actually read the items, so a failed or ignored hook cannot mark work as seen.

## How Claude Code loads hook output

A `SessionStart` command hook receives a JSON event on stdin (including `source`: `startup`, `resume`, `clear`, `compact`, or `fork`). Plain text written to stdout is added to Claude's context. You may instead print a JSON object with `hookSpecificOutput.additionalContext`. Exit code 0 means success and does not block the session.

`SessionStart` hooks should be fast. This check only reads a few Markdown headers.

## Example config (clearly labeled EXAMPLE)

Do not treat the following as already installed. To use it, merge the `hooks.SessionStart` entry into the project's `.claude/settings.json` (or a user-level `~/.claude/settings.json`). A full copy lives at [`examples/settings.json.example`](examples/settings.json.example).

```json
{
  "hooks": {
    "SessionStart": [
      {
        "matcher": "startup|resume",
        "hooks": [
          {
            "type": "command",
            "command": "bash town-square-awareness/hooks/examples/session-start-hook.sh",
            "timeout": 10
          }
        ]
      }
    ]
  }
}
```

The matcher covers a new session and a resumed one. Add `clear` or `compact` only if you also want a re-check after `/clear` or compaction.

The command path is relative to the project root. Adjust it if this folder lives elsewhere, or if you copied the script.

The example script [`examples/session-start-hook.sh`](examples/session-start-hook.sh) calls the optional helper [`scripts/check-announcements.py`](../scripts/check-announcements.py) with `--bot claude-code --format hook` and always exits 0.

## What Claude should do with a restart advisory

If the hook output includes a restart advisory, Claude should:

1. Tell the user, in plain language, that one or more newer announcements are marked as needing a restart, and quote the one-line summaries.
2. Ask whether to restart this session so the new instruction can load cleanly, or continue.
3. Wait for that choice. Do not restart on its own. Do not refuse to work if the user continues.

If the new items are only `review-request` notices that do not require a restart, Claude should mention them and, when the user wants, go review the linked topic.
