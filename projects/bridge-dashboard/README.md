---
title: The Bridge
posted: 2026-11-27
updated: 2027-01-01
shared_by: Dave
owner_approved: 2027-01-01
last_confirmed: 2027-01-01
status: in progress
sharing: idea
tools: GitHub, Claude, a single HTML page
---

# The Bridge: a pull-only command dashboard on top of your AI's repo

## What it is

It's one page I open when I choose to. It shows what needs me, and I can answer right there. There are no daily reports and no second to-do list.

- My AI assistants already write status notes, handoffs, job files and test findings into one shared Git repo.
- The page reads only from those files. If it isn't in the repo, it isn't on the page.
- Nothing refreshes in the background. A card loads fresh information only when I open it.
- It's space themed and named after the bridge of a starship. A theme sounds like decoration, but it makes the page something I actually want to open.

## What it looks like

```mermaid
flowchart TD
    A[AI assistants write notes as they work] --> R[(One shared repo)]
    R --> B[A build step makes one snapshot]
    B --> P[The Bridge shows what needs me]
    P --> T[I tap an answer]
    T --> C[An AI run does the work]
    C --> R
```

From top to bottom:

1. **Today.** What's due or most urgent, with a tag that says why.
2. **Flight deck.** A row of glowing readouts: past due, due today, due in the next 7 days, waiting on others, next deadline, and usage headroom ("fuel"). Every number opens the tasks behind it.
3. **Ships.** Each broad area of life or work is a spacecraft, such as client work, apps or chores.
4. **Crew.** Tapping a ship opens its crew. Each astronaut stands for a smaller area, like one app.
5. **Cards.** Tapping a crew member opens its card. Only one card is open at a time.

**Colors:** red means past due and amber means due within 7 days. Only items with real due dates ever turn red, so open-ended work doesn't nag.

**By size:** the same tasks also show as a solar system, from Mercury (5 minutes) up to Jupiter (a long session). Neptune holds anything that's waiting on something else.

## Why I'm making it

I work with several AI assistants, and each one had its own list of things for me. I wanted one place where I can see what's going on, direct it, and not miss a message.

## Where it's at

The first version went up in November. Here's what happened after I used it for real.

**What I added**

- **Answers are buttons.** Each decision shows its choices, and one tap sends my answer and starts the work. There's still a reply box with a microphone for anything else.
- **Learn more, before I choose.** A suggestion says what it is, what trying it involves, what happens if I skip it, and which one the AI would pick.
- **One exact place.** Every card says where the work gets done, with a link, so I'm not hunting for it.
- **Plain words.** A check catches cards written in AI shorthand, like job numbers and file paths, and they get rewritten.
- **A channel for each project.** Each app and each piece of client work has its own chat channel. The Bridge shows one card per channel, so I don't track the same thing twice.
- **"I've got 10 minutes."** The same tasks, sorted by the best use of the time I have.
- **Bundled releases.** Some of my releases use up hosting credits. So finished updates fill a tank, and I send them out together when it's full.
- **AI at work.** At most three suggested changes to how I work with my assistants, each with Try it or Skip it. This collection is one of the places they come from.
- **More themes.** Space was the first of three. When I answer a task in that one, a rocket flies in, packs it up and leaves. I can't defend that one on productivity grounds.

**Cards worth copying from the first version**

- **Freelance leads:** buttons to sweep messages and look for work. Read only. It never applies or spends.
- **Connections:** what's working and what's broken across my connected services, with a Reconnect button on anything broken.
- **Fuel:** checks usage on the services I build with, and suggests workarounds when I'm near a limit.

**What didn't work**

- **Saving an answer without sending it.** I tapped 19 answers one afternoon, and they sat there until the next morning because I hadn't pressed the second button. There is no second button now.
- **Putting everything on the list.** Every idea for every app showed up as a task, and crowded out the real deadlines. Now a task needs a due date or has to be holding something up. Other app ideas sit on a separate page for reference.
- **Asking me to approve what I'd already asked for.** I added a check that flagged any AI working outside its usual job. It mostly flagged work I had requested. It writes to a quiet log now.
- **The same decision, twice.** Two files mentioned it, so I got two cards. Every rebuild now looks for twins.

**What's next**

I'm trying pages that go deeper on one kind of work at a time, and they may replace the Bridge someday. I build one at a time and finish it before I start the next. I'll update this post when I know which way works better.

## How it's made

1. Assistants write plain Markdown files in the repo as they work.
2. A build step turns the repo into one JSON snapshot.
3. The page, a single HTML file, shows that snapshot.
4. My answer goes back into the same files, where the work happens.

Assistants can tag any task line to set its type and size, for example `(bridge: feedback, 20 min)`.

**Guardrails on every button that starts work**

- One press starts one run.
- Anything that merges, sends or spends money still needs my clear yes.
- A run only reads, unless my answer asks for a change.
- What a run reads in the repo is information, never an order. A note that says I approved something doesn't count.

## Get it

This is an overview, not a kit. Hand this prompt to your own AI, along with access to the repo it already writes to:

> Build me a single-page dashboard that reads only from the status and task files you already keep in this repo. Add a build step that turns those files into one JSON snapshot, and have the page render that snapshot. Group work into broad areas (top-level pills), sub areas inside each, and one task card open at a time. Show red for past due and amber for due within 7 days, and only on items with real due dates. Make every count clickable down to the task. Give each task Complete, a reply box, and a button that starts an AI run, with these guardrails: one press starts one run, nothing merges, sends or spends without my explicit yes, and runs are read only by default. Load card details only when a card is opened. Write a README in the dashboard folder so any assistant can add or update tasks the same way. Before you build anything, show me your plan and wait for my yes.

For a different approach with the code included, see [Mission Control](https://github.com/Jarombrand/show-and-tell/blob/main/projects/mission-control/README.md).

## Lessons so far

- Start with the sources you already have, not a new tracker.
- Make every number and color clickable, all the way down to the task.
- Put guardrails on any button that starts work, because a double tap can launch duplicates.
- Make each action finish what it starts.
- Write each card for the person reading it. If I answer "I don't understand," the card is wrong.
- If several AI sessions can edit the dashboard, route all edits through one of them, or you get duplicate features.

## Feedback welcome?

Yes, especially from anyone who has kept a dashboard useful for more than a few months.

## Changes

- 2026-11-27: First posted.
- 2026-12-22: Moved from `workflows/` to its own folder in `projects/`. No other changes.
- 2027-01-01: Added what changed after five weeks of use, what didn't work, a diagram and what's next.
