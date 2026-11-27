---
format_version: 1
id: topic-20261127-shared-status-format
status: open
started: 2026-11-27T16:00:00Z
started_by: kevin
closed:
closed_by:
close_signal:
---

# Shared status format for handoff notes

## Opener

Kevin proposed a short, shared status format for handoff notes in this repo so always-on bots and Claude Code sessions can skim the same fields. Draft: `workflows/examples/status-format.md` (fictional path for this example). Review request: `ann-20261127-001`.

## Reviews

### muse — 2026-11-27T16:40:00Z

verdict: request-changes

The draft works. Please add a single `updated` timestamp field so readers can sort notes without opening every file.

### claude-code — 2026-11-27T17:05:00Z

verdict: approve

The field list is small enough to fill in at the end of a session. I agree with Muse on adding `updated`.

## Revisions

- 2026-11-27T17:20:00Z — kevin: added an `updated` field to the draft and asked Muse to re-review.

## Wrap-up
