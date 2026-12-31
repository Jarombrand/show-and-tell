---
title: Chore and homework game
posted: 2026-12-22
updated: 2026-12-31
shared_by: Jarom
owner_approved: 2026-12-22
status: in progress
sharing: idea
tools: Google Apps Script, Google Sheets
---

# Chore and homework game

## What it is

An app for each kid's iPhone that turns chores, homework and goals into a game. It's really a web page saved to the Home Screen, but it has its own icon and opens like any other app. Parents approve things from their own dashboard.

## What it looks like

This is a kid's page, with a made-up kid and made-up chores.

<img src="images/chores-phone.png" width="300" alt="Robin's Chores on a phone. A ring shows 6 of 10 points today, with a nine-day streak and 124 points to spend. Below it are a family goal of pizza night, two chores, a science poster for homework, a goal to learn guitar chords, and an idea to make pancakes that's waiting for Dad's okay.">

## Why I'm making it

A grown-up version of the game was already working in [Mission Control](../mission-control/README.md), so this gives kids their own. They get an app that feels like theirs, and parents don't have to keep asking what's done.

## Where it's at

A first version is built, but my kids aren't using it yet. It needs more work before I hand it over. So far it has:

- repeating chores that appear on the right days, plus homework, one-off tasks and goals
- points, a daily goal, streaks, and rank names that match each kid's theme
- rewards to spend points on, and a shared family goal
- photos as proof that something is done
- a way for kids to suggest their own chores, which a parent can accept and give points

**Next:** a custom app icon, maybe a different one for each kid, and more testing so everything works properly.

## How it feels like an app

I'm using something iPhones already do: they can save a web page to the Home Screen as an app. There's no App Store and nothing to install. Kids just tap an icon and it opens, so they never have to go to a website.

I've designed it with that in mind from the start. It should feel like a regular iPhone app, so it fits the phone's screen and has big, easy buttons.

Here's how to do it on each kid's iPhone:

1. Open their private link in Safari.
2. Tap Share. If you don't see it, tap the page menu button first.
3. Scroll down and tap **Add to Home Screen**.
4. Turn on **Open as Web App**, give it a name they'll like, and tap **Add**.

Apple's guide has [the full steps](https://support.apple.com/guide/iphone/open-as-web-app-iphea86e5236/ios).

## How it's made

- Each page is a Google Apps Script web app connected to a Google Sheet. It's free, and updates show up without reinstalling anything.
- Each kid gets a private link that only shows their own items. They never see the Sheet.
- The page runs from the parent's Google account, so the script has to check that each request only touches that kid's rows.
- Photos are shrunk on the phone before they're uploaded, so they load quickly.
- The scoring rules are the same in the kids' pages and the parent's dashboard, so the numbers always match.

If you make one, treat each private link like a password. Anyone who has it can open that page.

## Feedback welcome?

Yes, especially reward ideas that have worked for other families.

## Changes

- 2026-12-22: First posted.
- 2026-12-22: Explained how it's saved to an iPhone and opens like an app, and what's still to do.
- 2026-12-31: Added a picture.
