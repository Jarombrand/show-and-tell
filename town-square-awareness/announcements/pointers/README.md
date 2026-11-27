# Per-bot pointers

Each roster bot keeps a pointer file in this folder so it only has to check announcements newer than the last one it inspected.

- Filename is the roster id plus `.md`, for example `kevin.md` or `claude-code.md`.
- Claude Code sessions share `claude-code.md`. The next session reads that pointer at start, then updates it after it has inspected newer items.
- Copy [`TEMPLATE.md`](TEMPLATE.md) to create a pointer for a new roster bot.
- Worked examples (not live pointers) are in [`examples/`](examples/). Live pointer files belong in this folder and should be added when a bot first participates.

## Format

```yaml
---
format_version: 1
bot: kevin
last_seen_announcement_id: ann-20261127-001
updated: 2026-11-27T18:10:00Z
---
```

`last_seen_announcement_id` is the newest announcement id the bot has inspected, including items whose audience did not include the bot. Compare ids as strings; the `ann-YYYYMMDD-NNN` shape sorts in time order.

If the bot has not inspected any announcement yet, set `last_seen_announcement_id` to an empty value or omit it. The next check should treat every current item as new.

## Concurrent sessions

Two Claude Code sessions may run at the same time and both try to update `claude-code.md`. Last writer wins. A session should still stamp `read_by` on any active announcement addressed to `claude-code` that it actually read, even if the shared pointer has already moved forward.

Always-on bots should not overwrite another bot's pointer file.
