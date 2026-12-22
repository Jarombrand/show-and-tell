---
title: One AI briefs another for artwork
posted: 2026-12-22
updated: 2026-12-22
tools: Claude, ChatGPT, a shared Google Drive folder, GitHub
---

# One AI briefs another for artwork

## What it does

Claude builds the app and ChatGPT makes the pictures. Claude writes the art request, ChatGPT puts the finished files in a shared folder, and Claude adds them to the app and compares the result with the original concept.

## Why it's built this way

- **Each does what it's better at.** One is building the page, and the other is making images.
- **The request comes from the one who needs the art.** It knows the exact sizes, file names and which parts have to stretch or move.
- **The concept picture decides.** Words like "warm" or "rustic" drift a little each round. A picture doesn't.

## How to set it up

1. Start with concept art you like, and save it in a shared folder.
2. Have Claude compare the app with the concept and list every piece that needs new art.
3. Have it crop the concept, one close-up per piece, and save the crops in the same folder.
4. Claude writes the request: file name, size, transparent or not, which crop to match, and the most important pieces first.
5. ChatGPT makes the files and saves them in a new folder for that round.
6. Claude adds them, takes a screenshot, and puts it next to the concept.
7. List what's still off and start the next round.

## Prompts

> Write an art request for `<image assistant>`. For each piece, give the exact file name, the size in pixels, whether it needs a transparent background, and the concept crop it must match. Put the most important pieces first. Say which files to replace and where to save them.

> Match the concept on every item. Copy its shape, color, proportions and detail. Where the old art and the concept disagree, the concept wins. No text in any image.

> Before you tell me it's done, take a screenshot and compare it side by side with the concept. List every difference you can see.

## Lessons learned

- Each round drifts further from the concept if you only describe changes to the last version. Point back to the original every time.
- If something will move, ask for it in separate layers with the same canvas size, plus the point each layer swings from.
- For backgrounds that slide or join, ask for some overlap at the edges.
- Reuse the same file name for a replacement, so nothing in the app has to change.

## Changes

- 2026-12-22: First posted.
