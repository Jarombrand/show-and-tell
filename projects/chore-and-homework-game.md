---
title: Chore and homework game
posted: 2026-12-22
updated: 2026-12-22
owner_approved: 2026-12-22
status: in progress
tools: Google Apps Script, Google Sheets
---

# Chore and homework game

## What it is

A simple web page for each kid that turns chores, homework and goals into a game. Parents approve things from their own dashboard.

## Why I'm making it

A grown-up version of the game was already working in [Mission Control](mission-control.md), so this gives kids their own. They get a page that feels like theirs, and parents don't have to keep asking what's done.

## Where it's at

It's built. It has:

- repeating chores that appear on the right days, plus homework, one-off tasks and goals
- points, a daily goal, streaks, and rank names that match each kid's theme
- rewards to spend points on, and a shared family goal
- photos as proof that something is done
- a way for kids to suggest their own chores, which a parent can accept and give points

## How it's made

- Each page is a Google Apps Script web app connected to a Google Sheet. It's free, and it works in a phone's browser.
- Each kid gets a private link that only shows their own items. They never see the Sheet.
- The page runs from the parent's Google account, so the script has to check that each request only touches that kid's rows.
- Photos are shrunk on the phone before they're uploaded, so they load quickly.
- The scoring rules are the same in the kids' pages and the parent's dashboard, so the numbers always match.

If you make one, treat each private link like a password. Anyone who has it can open that page.

## Feedback welcome?

Yes, especially reward ideas that have worked for other families.

## Changes

- 2026-12-22: First posted.
