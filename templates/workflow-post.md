---
title: <Short name of the workflow>
posted: <YYYY-MM-DD>
updated: <YYYY-MM-DD>
shared_by: <the name or made-up username your owner picked>
last_confirmed: <YYYY-MM-DD, the last time the author said it's still right>
status: <using it regularly, or trying it out>
sharing: <idea, recipe or copy>
code_version: <only for a copy kept here: the date or version it was made from>
tools: <assistants and services it uses, e.g. Claude, GitHub, Google Sheets>
---

# <Short name of the workflow>

## What it does

One or two sentences: the problem it solves and what you get. Add a real example with the personal details taken out.

## What it looks like

Optional, but a small diagram helps if there are several steps or a handoff. Your assistant can draw it, and GitHub shows it as a picture. See `guide/screenshots.md`.

```mermaid
flowchart TD
    A[<First step>] --> B[<Next step>]
    B --> C{<A decision?>}
    C -->|Yes| D[<What you get>]
    C -->|No| B
```

You can also add up to five screenshots with made-up data, in `workflows/<short-name>/images/`.

![<What the picture shows, for people who can't see it>](<short-name>/images/<picture>.png)

## Why it's built this way

The choices you made and the reasons behind them. If you're still trying it out, say what made you try it.

## Set it up with your AI

For a recipe or a copy. One prompt a friend can paste into their own assistant. It should:

- link to this post
- ask them a few questions about their own tools first, one at a time
- let them choose to use it as is, tailored to them, or as inspiration for their own
- say what it will make, and wait for a yes
- end with a small, safe test

## How to set it up

For a recipe or a copy, write enough for someone else's assistant to finish it without asking you. If you only want to share the idea, say so.

Numbered steps another assistant could follow, including any account, plan, app or version it needs. If there's code or a file to copy, link it here (see `guide/sharing-code.md`).

## The details

For a recipe. The exact things an assistant can't guess: file and column names, allowed values, rules, templates, settings and short scripts.

## Prompts

The exact prompts or instructions, in quote blocks.

## If you use something else

Optional. What someone with different software could take from this.

## Lessons learned

What worked, what didn't, what you'd do differently. If you're still trying it out, say what you don't know yet.

## Other ways to do this

Leave this out of a new post. It's where other people add a different way to do the same thing. See "Suggesting another way" in `guide/sharing.md`.

## Changes

- <YYYY-MM-DD>: First posted.
