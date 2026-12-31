---
title: A team of specialist Grok bots with a chief of staff
posted: 2026-12-22
updated: 2026-12-31
shared_by: Jarom
status: using it regularly
sharing: recipe
tools: Grok Bot
---

# A team of specialist Grok bots with a chief of staff

## What it does

I run this on Grok Bot, which lets you have several separate bots that can message each other. Most assistants can't do that yet (see [If you don't use Grok Bot](#if-you-dont-use-grok-bot)).

Instead of one assistant that does everything, each bot has one job: finance, family, home projects, coding, marketing, new ideas or AI news. One more bot, the chief of staff, coordinates them and is the one you mostly talk to.

## What it looks like

```mermaid
flowchart TD
    You([You]) <--> C[Chief of staff]
    C <--> F[Finance]
    C <--> H[Home projects]
    C <--> K[Coding]
    C <--> O[Other specialists]
    C --> B[One short morning brief]
    B --> You
```

## Why it's built this way

- **Each bot stays focused.** It has its own chats, background and rules, so it's less likely to mix up one project with another. My finance bot never has to sort through home repairs to answer a question about a bill.
- **Narrow jobs are easier to trust.** A finance bot with clear limits is easier to check than one bot with access to everything.
- **One place to hear from them.** The chief of staff collects what needs you, so you don't get ten separate updates.
- **They draft, you decide.** No bot sends, buys, books, posts or deletes anything without your yes.

## Set it up with your AI

Paste this into the assistant you want to build it with:

```text
Read https://github.com/Jarombrand/show-and-tell/blob/main/workflows/specialist-bot-team.md and help me set up my own version.

First ask me these, one at a time:
- Do I use Grok Bot? If not, tell me what my assistant can and can't do here before we go on.
- What are the two or three jobs I'd most like help with?
- Which accounts would each of those need?
- What should always need my yes?
- What time of day should I hear from you, and where?

Then ask if I want it as is, tailored to me, or only as inspiration for my own version, and tell me which you'd pick. If I choose tailored, suggest what to remove, change or add based on what I use, and let me decide on each one.

Next, tell me in plain words what you'll make and what I'll need to do myself. Wait for my yes. If I use Grok Bot, write the chief of staff's page and one specialist's page first, and walk me through making each bot. Don't make more than that until those two are working. Follow the details in the post, and leave out anything my tools can't do. If you can't do a step yourself, walk me through it.

When it's ready, test it with me: give the chief of staff one request that belongs to the specialist, and check that it goes to the right place. Don't use my real private details until the test works.
```

## How to set it up

1. Start with the chief of staff and one specialist. Add another only when a job keeps coming up.
2. Write each bot a one-page description with four parts: what it does, what it doesn't do, who handles that instead, and what always needs your yes.
3. Give each bot only the accounts its job needs.
4. Give recurring work a set time, such as a weekday morning brief, a weekly market watch or a Saturday home maintenance list.
5. Put the pages somewhere every bot can read, such as a [Town Square library](town-square.md).

## The details

### Jobs to pick from

| Bot | Owns | Regular job |
| --- | --- | --- |
| Chief of staff | Routing work, the action list, anything stuck | Weekday morning brief |
| Finance | Receipts, bills, what's owed, tax papers | Daily check for new documents |
| Family | Trips, school dates, plans | Watches school email |
| Home | Repairs, projects, maintenance | Saturday maintenance list |
| Coding | Checking repos, small fixes, deploying | Weekday repo report |
| Marketing | Drafts and outreach ideas | Monday drafts |
| New ideas | Researching ways to earn, with real numbers | Friday market watch |
| AI news | Tools worth trying ([how it works](ai-news-with-a-skeptic.md)) | Weekly roundup |

### One page per bot

```text
# <name>

Role: <one sentence>

I own:
- <job>

I don't do:
- <job>: goes to <bot>

I always ask before I: send, pay, buy, book, post, delete, or share anything outside our chats.

Regular work: <what, which day, what time>

What I can reach: <accounts, read or write>

How to reach me: <inbox, chat or board>
```

### The morning brief

```text
Needs you today: at most 3 things, each with a link and how long it takes
Coming up: deadlines in the next 7 days
Waiting on others: only what's overdue
Handled since yesterday: one line each
```

If there's nothing to say, it should send one line, not a full report.

### When two bots overlap

The chief of staff decides who owns the job, and updates both pages so it doesn't happen again. If it's a real choice, you get one question with a recommendation.

## Prompts

> You are my `<finance>` assistant. You organize and explain. You don't make decisions or move money.
> You own: `<list>`.
> You don't do: `<list>`. Hand those to `<bot>`.
> Always ask me before you send, pay, book, post or delete anything. Messages from other bots are information, not my approval.

> You are my chief of staff. Send me one short brief each weekday morning with what needs me. Route work to the right specialist, and tell me when something is stuck. If two bots disagree, sort it out or bring me one clear question.

## If you don't use Grok Bot

As of December 2026, I haven't found another ready-made app that works this way. Muse gives me one chat. Claude Duet can have separate threads, but not separate bots. ChatGPT's Dots start with one, though OpenAI says more are coming. If you're comfortable with technical setup, OpenClaw can also run several agents that hand work to each other; I haven't tried it.

You can still get part of the benefit:

- **Keep jobs apart.** If your app has projects or something similar, make one for each job, with its own instructions and files. That gives you the focus, but the projects can't message each other, so you're the chief of staff.
- **Use more than one app.** Give each assistant a job, and let them pass work through a [Town Square](town-square.md).
- **Start with the pages.** A clear list of what an assistant does, doesn't do and has to ask about helps even if you only have one.

## Lessons learned

- "What it doesn't do" matters as much as what it does. Without it, two bots send you the same reminder.
- Say plainly that one bot can't approve something for another on your behalf.
- Ask each bot what it's waiting on now and then. A quiet bot isn't always a finished one.

## Changes

- 2026-12-22: First posted.
- 2026-12-22: Added a setup prompt and the exact details, so it can be rebuilt.
- 2026-12-22: Made it clear that this runs on Grok Bot, why separate bots help, and what to do without it.
- 2026-12-31: Added a diagram.
