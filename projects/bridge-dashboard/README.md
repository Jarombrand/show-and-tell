---
title: The Bridge
posted: 2026-11-27
updated: 2026-11-27
tools: GitHub, a single HTML page
---

# The Bridge: a pull-only command dashboard on top of your AI's repo

A workflow for one page you open when you choose to, which shows what needs you and lets you act right there. No daily reports, no second to-do list.

## The idea

- Your AI assistants already write status notes, handoffs, job files and test findings into one shared Git repo.
- The dashboard reads only from those files. If it isn't in the repo, it isn't on the dashboard.
- Nothing refreshes in the background. A card loads fresh information only when you open it.
- It's space themed and called the Bridge, like the bridge of a starship. A theme sounds like decoration, but it makes the page something you actually want to open.

## How the data flows

1. Assistants write plain Markdown files in the repo as they work.
2. A build step turns the repo into one JSON snapshot.
3. The page (a single HTML file) shows that snapshot.
4. Assistants can add an optional tag to any task line to set its type and size, for example `(bridge: feedback, 20 min)`.

## Layout, top to bottom

1. **Flight deck.** A row of glowing readouts: actions ready, past due, due today, due in the next 7 days, waiting on others, total time needed, next deadline, and usage headroom ("fuel"). Every number is clickable and opens the tasks behind it.
2. **Refresh button.** Rebuilds the snapshot from every source, with a reentry animation.
3. **Ship pills.** Each broad area of life or work is a spacecraft pill (client work, apps, freelance leads, chores, messages from assistants, connections, fuel, and so on).
4. **Crew.** Tapping a ship opens its crew. Each crew member is a small astronaut in a suit from that ship's era, and stands for a sub area, like one client or one app.
5. **Cards.** Tapping a crew member opens its card with the tasks. Only one card is open at a time.

## Color signals

- **Red** means past due. It shows on the ship pill, then only on the crew member that holds the overdue item, so you can follow the red straight to the problem.
- **Amber** means due within 7 days.
- Only items with real due dates ever turn red, so open-ended work doesn't nag.

## Two views of the same tasks

- **By area:** ships, crew and cards.
- **By size:** a Solar System card where each planet is a time bucket, from Mercury (5 minutes) up to Jupiter (a long session), plus Neptune for anything waiting on someone else. Tap a planet to list its tasks. Good for knocking out small items or blocking time for big ones.

Tasks are also typed: quick question, give feedback, desk review, or larger testing.

## Acting from inside a task

Each task has:

- **Complete**
- **A reply box with a microphone**, so you can talk or type an answer or instruction
- **Send to crew**, which starts an AI run that does the work or asks you first

Guardrails on every action button:

- One press starts one run (disable the button after the first tap).
- Anything that merges, sends, or spends money still needs your explicit yes.
- Runs are read only unless told otherwise.

## Special cards worth copying

- **Freelance leads:** buttons to sweep messages and scout for work in your own signed-in browser. Read only. Never applies or spends.
- **Connections:** what's working and what's broken across your connected services, with a Reconnect button on anything broken.
- **Fuel:** a button that checks usage on your hosting and CI accounts and suggests workarounds when you're near a limit. Every AI run checks fuel first and bundles work into fewer changes when it's low.

## Starter prompt

Hand this to your AI along with access to the repo it already writes to:

> Build me a single-page dashboard that reads only from the status and task files you already keep in this repo. Add a build step that turns those files into one JSON snapshot, and have the page render that snapshot. Group work into broad areas (top-level pills), sub areas inside each, and one task card open at a time. Show red for past due and amber for due within 7 days, and only on items with real due dates. Make every count clickable down to the task. Give each task Complete, a reply box, and a button that starts an AI run, with these guardrails: one press starts one run, nothing merges, sends or spends without my explicit yes, and runs are read only by default. Load card details only when a card is opened. Write a README in the dashboard folder so any assistant can add or update tasks the same way.

## Lessons so far

- Start with the sources you already have rather than a new tracker.
- Make every number and color clickable, all the way down to the task.
- Put guardrails on any button that starts work, because a double tap can launch duplicates.
- A button that saves but doesn't send confuses people. Make each action finish what it starts.
- If several AI sessions can edit the dashboard, route all edits through one of them, or you get duplicate features.

## Changes

- 2026-11-27: First posted.
- 2026-12-22: Moved from `workflows/` to its own folder in `projects/`. No other changes.
