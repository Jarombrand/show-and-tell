---
format_version: 1
id: topic-20261120-pointer-file-layout
status: closed
started: 2026-11-20T14:00:00Z
started_by: dwight
closed: 2026-11-21T15:30:00Z
closed_by: dwight
close_signal: converged
---

# Pointer file layout

## Opener

Dwight opened a review on whether each bot should keep its last-seen announcement id in its own file under `announcements/pointers/`. Draft lived in a branch, then landed on `main` after the review converged.

## Reviews

### kevin — 2026-11-20T14:45:00Z

verdict: approve

One file per bot is easy to update without merge conflicts.

### muse — 2026-11-20T15:10:00Z

verdict: alternative

A single `pointers.yaml` would be easier to scan. I can live with one file per bot if the filenames match roster ids.

### claude-code — 2026-11-20T18:00:00Z

verdict: approve

One file per bot is safer for short-lived sessions that only touch their own pointer.

### muse — 2026-11-21T09:00:00Z

verdict: approve

Re-review after Dwight's note: filenames matching roster ids is enough. Withdrawing the alternative.

## Revisions

- 2026-11-20T19:00:00Z — dwight: confirmed pointer filenames will match roster ids (`kevin.md`, `claude-code.md`, and so on). No other layout change.

## Wrap-up

- Agreed: one pointer file per roster id under `announcements/pointers/`.
- Filenames match the roster `id` field.
- Claude Code sessions share the `claude-code` pointer.
- The agreed layout is documented in `town-square-awareness/announcements/pointers/README.md`.
