---
title: AI news, checked against your real projects
posted: 2026-12-22
updated: 2026-12-22
tools: Grok Bot, Claude Code
---

# AI news, checked against your real projects

## What it does

A curator bot looks for new AI tools and techniques each week. Before suggesting any, it asks Claude Code to look at your actual projects and say whether each idea fits. You get a short list that has already been argued with.

## Why it's built this way

- **Most AI news doesn't apply to you.** A tool can be impressive and still not fit how you work.
- **The skeptic can see your code.** The curator knows what's new, and Claude Code knows what you have.
- **Good ideas don't expire.** The best ones stay on a long-term list until you use or dismiss them, so skipping a week costs nothing.

## How to set it up

1. Give one assistant a weekly job to find 5 to 7 new releases or techniques in the areas you care about, each with a source link.
2. Have it ask Claude Code, read-only, in each project that might be affected: adopt, maybe or reject, and why. The curator needs a way to run Claude Code on your computer.
3. Send the picks to one list with Keep, Did it and Dismiss buttons, or have it message you.
4. Have it read your past answers before each run, so it stops suggesting things you've dismissed.

## Prompts

> Once a week, find 5 to 7 new AI releases or techniques that could help with `<your areas>`. Skip hype, funding news and anything with no practical use. Give each one a source link and one line on how I'd use it. Before you send the list, ask Claude Code to check each item against my projects, and drop the ones it rejects.

> Read-only review. Change nothing. Here is a new tool or technique: `<link and summary>`. Look at how this project works now and be skeptical. Answer adopt, maybe or reject, with the main reason and what it would cost to try.

## Lessons learned

- Ask for skepticism directly. Otherwise nearly everything comes back as a good fit.
- Keep "today's picks" separate from "best ideas". The first can change daily, and the second should stay.

## Changes

- 2026-12-22: First posted.
