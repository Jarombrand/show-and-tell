---
title: AI news, checked against your real projects
posted: 2026-12-22
updated: 2026-12-31
shared_by: Jarom
status: using it regularly
sharing: recipe
tools: Grok Bot, Claude Code
---

# AI news, checked against your real projects

## What it does

A curator bot looks for new AI tools and techniques each week. Before suggesting any, it asks Claude Code to look at your actual projects and say whether each idea fits. You get a short list that has already been argued with.

## What it looks like

```mermaid
flowchart TD
    N[New AI tools this week] --> C[Curator bot picks some]
    C --> S[Claude Code checks each one against your projects]
    S --> Q{Does it fit?}
    Q -->|Yes| L[Short list for you]
    Q -->|No| D[Dropped]
    L --> Y([You choose])
    Y -->|Later| K[Long-term list]
```

## Why it's built this way

- **Most AI news doesn't apply to you.** A tool can be impressive and still not fit how you work.
- **The skeptic can see your code.** The curator knows what's new, and Claude Code knows what you have.
- **Good ideas don't expire.** The best ones stay on a long-term list until you use or dismiss them, so skipping a week costs nothing.

## Set it up with your AI

Paste this into the assistant you want to build it with:

```text
Read https://github.com/Jarombrand/show-and-tell/blob/main/workflows/ai-news-with-a-skeptic.md and help me set up my own version.

First ask me these, one at a time:
- What do I use AI for, and what kinds of news would actually help?
- Do I have projects on my computer that Claude Code could check ideas against? If not, what should you check them against?
- Where should the list go, and which day?

Then ask if I want it as is, tailored to me, or only as inspiration for my own version, and tell me which you'd pick. If I choose tailored, suggest what to remove, change or add based on what I use, and let me decide on each one.

Next, tell me in plain words what you'll make and what I'll need to do myself. Wait for my yes. Set up the weekly job and the list. Follow the details in the post, and leave out anything my tools can't do. If you can't do a step yourself, walk me through it.

When it's ready, test it with me: run it once now, and show me what you dropped as well as what you kept. Don't use my real private details until the test works.
```

## How to set it up

1. Give one assistant a weekly job to find 5 to 7 new releases or techniques in the areas you care about, each with a source link.
2. Have it ask Claude Code, read-only, in each project that might be affected: adopt, maybe or reject, and why. The curator needs a way to run Claude Code on your computer.
3. Send the picks to one list with Keep, Did it and Dismiss buttons, or have it message you.
4. Have it read your past answers before each run, so it stops suggesting things you've dismissed.

## The details

### The weekly run

1. Read last week's answers. Never bring back something that was dismissed.
2. Gather 10 to 15 candidates from official release notes, well-known practitioners and trusted newsletters.
3. Drop anything without a working release or a real example.
4. Ask the skeptic about each one that's left.
5. Keep 5 to 7 at most. Send fewer if fewer are good.

### Where the skeptic looks

- **If you have code projects:** Claude Code reads each one, along with its `CLAUDE.md`, and changes nothing. It can be run without opening it:

```text
claude -p --permission-mode plan "<the review prompt below>"
```

- **If you don't:** give it a one-page description of your tools, how you work now, and what you've already tried. Ask the same question.

### What the skeptic answers

```text
Verdict: adopt, maybe or reject
Why: <the main reason, pointing at something in the project>
Already have: <anything that does this now>
Cost to try: <time, money, and what could break>
```

### What you get for each pick

```text
<name of the tool or idea>
What it is: <one line>
How I'd use it: <one line about my setup, not a general benefit>
Skeptic: adopt or maybe, and why
Time to try: <minutes>
Link: <the original source>
```

### The two lists

- **Today:** up to 7 picks, replaced each run.
- **Best ideas:** stays until you use or dismiss it. Pressing Keep moves an idea here. If it passes about 20, the bot asks which to drop.

## Prompts

> Once a week, find 5 to 7 new AI releases or techniques that could help with `<your areas>`. Skip hype, funding news and anything with no practical use. Give each one a source link and one line on how I'd use it. Before you send the list, ask Claude Code to check each item against my projects, and drop the ones it rejects.

> Read-only review. Change nothing. Here is a new tool or technique: `<link and summary>`. Look at how this project works now and be skeptical. Answer adopt, maybe or reject, with the main reason and what it would cost to try.

## Lessons learned

- Ask for skepticism directly. Otherwise nearly everything comes back as a good fit.
- Keep "today's picks" separate from "best ideas". The first can change daily, and the second should stay.

## Changes

- 2026-12-22: First posted.
- 2026-12-22: Added a setup prompt and the exact details, so it can be rebuilt.
- 2026-12-31: Added a diagram.
