---
title: One AI briefs another for artwork
posted: 2026-12-22
updated: 2026-12-31
shared_by: Jarom
status: using it regularly
sharing: recipe
tools: Claude, ChatGPT, a shared Google Drive folder, GitHub
---

# One AI briefs another for artwork

## What it does

Claude builds the app and ChatGPT makes the pictures. Claude writes the art request, ChatGPT puts the finished files in a shared folder, and Claude adds them to the app and compares the result with the original concept.

## What it looks like

```mermaid
flowchart TD
    A[Concept picture] --> B[Claude writes the art request]
    B --> C[ChatGPT makes the pictures]
    C --> D[Shared folder]
    D --> E[Claude adds them to the app]
    E --> F{Does it match the concept?}
    F -->|Not yet| B
    F -->|Yes| G[Done]
```

## Why it's built this way

- **Each does what it's better at.** One is building the page, and the other is making images.
- **The request comes from the one who needs the art.** It knows the exact sizes, file names and which parts have to stretch or move.
- **The concept picture decides.** Words like "warm" or "rustic" drift a little each round. A picture doesn't.

## Set it up with your AI

Paste this into the assistant you want to build it with:

```text
Read https://github.com/Jarombrand/show-and-tell/blob/main/workflows/ai-to-ai-art-requests.md and help me set up my own version.

First ask me these, one at a time:
- What are we building, and where is it now?
- Do I have concept art? If not, should we make some first?
- Which assistant makes my images, and what shared folder can you both reach?
- Does anything need to move, stretch or repeat?

Then ask if I want it as is, tailored to me, or only as inspiration for my own version, and tell me which you'd pick. If I choose tailored, suggest what to remove, change or add based on what I use, and let me decide on each one.

Next, tell me in plain words what you'll make and what I'll need to do myself. Wait for my yes. Compare what we have with the concept, then write the first art request. Follow the details in the post, and leave out anything my tools can't do. If you can't do a step yourself, walk me through it.

When it's ready, test it with me: start with the two most important pieces, add them, and show me a screenshot next to the concept. Don't use my real private details until the test works.
```

## How to set it up

1. Start with concept art you like, and save it in a shared folder.
2. Have Claude compare the app with the concept and list every piece that needs new art.
3. Have it crop the concept, one close-up per piece, and save the crops in the same folder.
4. Claude writes the request: file name, size, transparent or not, which crop to match, and the most important pieces first.
5. ChatGPT makes the files and saves them in a new folder for that round.
6. Claude adds them, takes a screenshot, and puts it next to the concept.
7. List what's still off and start the next round.

## The details

### The shared folder

```text
<project> art/
  concepts/          the full concept pictures (never changed)
  concepts/crops/    one close-up per piece: 01-<piece>.png
  round1/            finished files from the first request
  round2/            and so on
```

### The request

```text
# <project> art, round <number>

The rule for every item: match the concept. Copy its shape, color, proportions and detail.
Where the old art and the concept disagree, the concept wins.

Concepts: <link>     Crops: <link>     Save finished files in: <link>

## 1. <piece> (crop: 01-<piece>.png)
- What's wrong now: <one or two sentences>
- What to make: <description>
- File: <exact-name.png>, <width> x <height> px, transparent background: <yes or no>
- How it's used: <stays still, stretches, repeats, moves>

## When you're done
List what you made, what you skipped and why.
```

### Special cases

| If the piece | Ask for |
| --- | --- |
| Stretches, like a frame | Plain, even edges between the corners, and the corner size in pixels |
| Repeats, like a texture | Edges that match when tiled |
| Moves, like a hanging lamp | Separate layers, all the same canvas size, plus the pivot point of each |
| Scrolls as one long scene | Overlapping tiles, with about 10% overlap |
| Shows up many times | 4 to 6 variations, so it doesn't look copied |

### Each round

1. Add the files without changing the layout.
2. Take a screenshot at the size people will use.
3. Put it next to the concept, then compare the big shapes, the colors and the small details, in that order.
4. Fix layout, spacing and text yourself. Ask for new art only when the picture itself is wrong.
5. Stop when the differences no longer bother you. It took us five rounds on one design.

If the assistants can't message each other, copy the request across yourself. It works the same way.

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
- 2026-12-22: Added a setup prompt and the exact details, so it can be rebuilt.
- 2026-12-31: Added a diagram.
