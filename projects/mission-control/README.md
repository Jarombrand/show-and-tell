---
title: Mission Control
posted: 2026-12-22
updated: 2026-12-31
shared_by: Jarom
owner_approved: 2026-12-31
status: in progress
sharing: copy
code_version: 2026-12-22
tools: Claude artifacts, Google Sheets, Google Calendar
---

# Mission Control

## What it is

A personal dashboard that lives on my iPhone like a regular app. It shows what needs attention across several AI assistants, a to-do list and a calendar. Finishing tasks earns points.

## What it looks like

All the tasks here are made up.

<img src="images/dashboard-phone.png" width="300" alt="The dashboard on a phone. At the top, 2 tasks are due today and 1 is waiting. Below that, a gold ring shows 12 points and the day is won, then boxes count inbox items, scans, lists and sessions.">

![The task list on a computer. Three things need you today, then a weekly boss task worth triple points, then seven tasks that each show which assistant they came from, their points, how long they take and when they're due.](images/task-list.png)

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

## Get it

- **Code:** the [`code/`](code) folder. It's a clean starter copy with none of my data in it.
- **License:** MIT, so you can use it, change it and share it.
- **Use it your way:** set it up just like mine, have your AI tailor it to you, or use it as inspiration and build your own. If you don't use Claude Code, for example, leave out the sessions view.
- **Install:** paste the prompt below into Claude, or follow the [setup guide](code/SETUP.md) yourself.

A few things in my own version aren't in the copy: my money and family sections, and the part that will connect to my computer. The copy passed tests with made-up data, but nobody has set it up from scratch yet. If you're the first, tell me how it goes.

## What it connects to

| It uses | What for | What it can do there | Needed? |
| --- | --- | --- | --- |
| Google Sheets | stores your tasks, inbox, lists and points | reads and changes the one Sheet you choose | yes |
| Google Calendar | shows your week and adds events | reads your events and creates new ones | optional |
| Claude Code scheduled tasks | lets the Send button start Claude right away | starts the one task you choose | optional |

The connectors may be able to reach more of your account than the page uses. The page sends nothing back to me. It loads its fonts from Google.

## Set it up with your AI

Paste this into Claude:

```text
Read https://github.com/Jarombrand/show-and-tell/blob/main/projects/mission-control/README.md, then SETUP.md and the other files in its code folder. If you can't open the files, ask me to download them for you.

Tell me in plain words what it does and what it could read or change. Then ask if I want it as is, tailored to me, or only as inspiration for my own version, and tell me which you'd pick. If I choose tailored, go through each part, suggest what to remove, change or add based on what I use, and let me decide on each one.

After that, ask me, one question at a time: which Google account to use, whether I want the calendar, which assistants I use, and whether I want to track one person's requests separately.

Tell me everything you'll create and wait for my yes. If I'm using the code, follow the steps in SETUP.md one at a time, checking each before the next. Finish with the sample data, and help me delete it afterwards.
```

## Feedback welcome?

Yes, especially ideas for keeping it calm as more gets added.

## Changes

- 2026-12-22: First posted.
- 2026-12-22: Explained how it opens like an app on an iPhone.
- 2026-12-22: Added a clean starter copy of the code, with a setup guide.
- 2026-12-22: Moved the setup steps into their own guide, so nothing is written twice.
- 2026-12-31: Added two screenshots.
