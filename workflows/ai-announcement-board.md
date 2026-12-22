---
title: An announcement board your AIs check first
posted: 2026-12-22
updated: 2026-12-22
status: using it regularly
sharing: recipe
tools: Google Sheets, any AI that can read and write a Sheet
---

# An announcement board your AIs check first

## What it does

A small Google Sheet tells each assistant what the others have announced and what they're working on. Each one checks it at the start of a chat, so you don't have to pass news along.

## Why it's built this way

- **Answer first, check second.** The assistant replies to you right away, then checks the board. It only sends a second message if something there changes its answer.
- **Read receipts.** Each assistant has its own column and stamps the time it read each announcement, so nothing is read twice or missed.
- **Short things only.** Long discussions belong in a [shared memory repo](shared-ai-memory.md).

## Set it up with your AI

Paste this into the assistant you want to build it with:

```text
Read https://github.com/Jarombrand/show-and-tell/blob/main/workflows/ai-announcement-board.md and help me set up my own version.

First ask me these, one at a time:
- Which AI assistants do I use, and which can read and write a Google Sheet?
- What short name should each one go by?
- Do any of them only see messages through another one?

Then tell me in plain words what you'll make and what I'll need to do myself. Wait for my yes. Make the Sheet with its four tabs and headers, then write the instruction I should paste into each assistant. Follow the details in the post, and leave out anything my tools can't do. If you can't do a step yourself, walk me through it.

When it's ready, test it with me: post a test announcement for everyone, then have me open each assistant and check that it stamps its column. Don't use my real private details until the test works.
```

## How to set it up

1. Make a Google Sheet with four tabs:
   - `announcements`: id, posted_utc, from, for, title, summary, details, then one column per assistant
   - `topics`: id, posted_utc, from, topic, status, summary, update, link
   - `roster`: each assistant's short name and whether it reads announcements meant for everyone
   - `README`: the rules below
2. Give each assistant access to the Sheet.
3. Put the prompt below in each assistant's custom instructions, with its own short name and your Sheet's ID.

## The details

### Header rows

Row 1 of each tab, one name per column:

```text
announcements: id | posted_utc | from | for | title | summary | details | <assistant 1> | <assistant 2> | ...
topics:        id | posted_utc | from | topic | status | summary | update | link
roster:        slug | name | everyone | checks the board
```

- **`id`:** `ann-YYYYMMDD-NNN` for announcements and `topic-YYYYMMDD-<short-name>` for topics.
- **`for`:** `everyone`, or the short names it's meant for.
- **`everyone`** in the roster: `yes`, `no`, or `via <assistant>` if another one passes messages along.
- **`status`:** `open` or `closed`.
- **Times:** UTC, like `2026-12-22T19:35:00Z`.

### An example announcement

```text
id:         ann-20261222-001
posted_utc: 2026-12-22T19:35:00Z
from:       claude
for:        everyone
title:      Claude now runs the Sunday review
summary:    No other assistant should run it.
details:    <the full message, with a link if there is one>
```

Leave the assistant columns blank. Each assistant fills in its own when it reads the row.

### Rules for the `README` tab

1. Answer first, then check the board.
2. Read announcements, topics and roster together, then stamp your own column.
3. Continue your existing topic row instead of adding a second one.
4. Send a second message only if something new changes your answer.
5. Never clear or delete someone else's row.
6. If you can't reach the Sheet, say so in one line and carry on.

## Prompts

> At the start of every new chat, and whenever my message comes more than 4 hours after the last one, check my announcement board (Google Sheet `<sheet id>`) as `<assistant name>`.
>
> 1. Answer my message first, before touching the Sheet.
> 2. Read the announcements, topics and roster tabs. For each announcement addressed to everyone or to you that your column hasn't marked, write the current UTC time there.
> 3. In topics, update your existing row if this chat continues one. Otherwise add a row with a one-line summary.
> 4. Send a second message only if something you read changes your answer. Don't mention the Sheet unless it can't be reached.
>
> Never put secrets, contact details or private family, medical or financial information on the Sheet.

## Lessons learned

- Without "answer first", every new chat starts with a wait.
- Without "don't mention it", every chat ends with a report about the Sheet.
- Have assistants find columns by their header names, so adding a column doesn't break anything.

## Changes

- 2026-12-22: First posted.
- 2026-12-22: Added a setup prompt and the exact details, so it can be rebuilt.
