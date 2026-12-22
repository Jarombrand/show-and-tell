---
title: Mission Control
posted: 2026-12-22
updated: 2026-12-22
owner_approved: 2026-12-22
status: in progress
sharing: idea
tools: Claude artifacts, Google Sheets, Google Calendar
---

# Mission Control

## What it is

A personal dashboard that lives on my iPhone like a regular app. It shows what needs attention across several AI assistants, a to-do list and a calendar. Finishing tasks earns points.

## Why I'm making it

Several assistants were sending reports and suggestions, and it was easy to fall behind on all of them. This puts everything in one place. The points make small tasks more satisfying to clear.

## Where it's at

It's in daily use. It has:

- a Today view with the few things that matter most, then the full task list
- filters for 5-minute tasks, phone or desk, urgent and waiting
- an inbox where suggestions wait for a yes, and a shelf for ideas worth keeping
- shopping lists, the week's calendar, and scanned documents to approve
- a view of every Claude Code session, with the ones waiting for an answer first
- a message box on each task that can start Claude and bring its answer back

**The game**

- Points depend on how long a task takes, with extra for late or urgent ones.
- A daily goal builds a streak. Rest days don't break it, and two missed days a month are forgiven.
- Every Monday, the task you've put off longest becomes the weekly boss, worth triple points.
- A 15-minute sprint shows only quick phone tasks, and each one is worth more than the last.
- The assistants have a scoreboard too. They earn points when their suggestions get used and lose them when they're dismissed.

**Next:** sending messages straight to a chosen Claude Code session.

## How it feels like an app

It's really a web page, but I open it from an icon on my Home Screen. iPhones can save a web page as an app, so there's no App Store and nothing to install. I designed it for the phone first, with buttons along the bottom like other apps.

Here's how to do it with a page of your own:

1. Open the page's link in Safari, and sign in if it asks.
2. Tap Share. If you don't see it, tap the page menu button first.
3. Scroll down and tap **Add to Home Screen**.
4. Turn on **Open as Web App**, give it a name, and tap **Add**.

Apple's guide has [the full steps](https://support.apple.com/guide/iphone/open-as-web-app-iphea86e5236/ios). My [chore and homework game](../chore-and-homework-game/README.md) works the same way.

## How it's made

It's one HTML page, made as a Claude artifact, that reads and writes a Google Sheet. The assistants write to the same Sheet and never touch the page. Changes show on screen right away and save in the background.

To build something like it, start with [One dashboard that all your AIs feed](../../workflows/one-dashboard-many-ais.md). It was partly inspired by a friend's dashboard, and [The Bridge](../bridge-dashboard/README.md) is a good example of a different approach.

## Feedback welcome?

Yes, especially ideas for keeping it calm as more gets added.

## Changes

- 2026-12-22: First posted.
- 2026-12-22: Explained how it opens like an app on an iPhone.
