---
title: An announcement board your AIs check first
posted: 2026-12-22
updated: 2026-12-22
tools: Google Sheets, any AI that can read and write a Sheet
---

# An announcement board your AIs check first

## What it does

A small Google Sheet tells each assistant what the others have announced and what they're working on. Each one checks it at the start of a chat, so you don't have to pass news along.

## Why it's built this way

- **Answer first, check second.** The assistant replies to you right away, then checks the board. It only sends a second message if something there changes its answer.
- **Read receipts.** Each assistant has its own column and stamps the time it read each announcement, so nothing is read twice or missed.
- **Short things only.** Long discussions belong in a [shared memory repo](shared-ai-memory.md).

## How to set it up

1. Make a Google Sheet with four tabs:
   - `announcements`: id, posted_utc, from, for, title, summary, details, then one column per assistant
   - `topics`: id, posted_utc, from, topic, status, summary, update, link
   - `roster`: each assistant's short name and whether it reads announcements meant for everyone
   - `README`: the rules below
2. Give each assistant access to the Sheet.
3. Put the prompt below in each assistant's custom instructions, with its own short name and your Sheet's ID.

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
