---
title: An AI scorecard from people who test them
posted: 2027-01-01
updated: 2027-01-01
shared_by: Dave
last_confirmed: 2027-01-01
status: trying it out
sharing: recipe
tools: Claude Code, any page or spreadsheet
---

# An AI scorecard from people who test them

## What it does

New AI models come out all the time, and every one of them is the best ever, according to the company that made it. I wanted to know which one to use for which job, from people who had tried them.

So once a week, an AI reads what ten independent testers have published and updates a chart: models down the side, kinds of work across the top, and a score from 1 to 5 in each box. Tapping a box shows who said it, when, and a link.

This is different from [Which AI for what](https://github.com/Jarombrand/show-and-tell/blob/main/guide/which-ai.md), where people here score the assistants they use. That one tells you what your friends think. This one tells you what the reviewers found.

## What it looks like

```mermaid
flowchart TD
    T[Ten independent testers] --> R[An AI reads their new reviews each week]
    R --> C{Did they test it, and name the exact version?}
    C -->|No| X[Left out, with the reason]
    C -->|Yes| S[Turned into a score from 1 to 5]
    S --> G[One chart: models by kind of work]
    G --> L[Tap a score to see who said it]
```

## Why it's built this way

- **No opinions from the AI.** One of the models on the chart does the reading, so it isn't allowed a vote.
- **Testers, not headlines.** A score counts only if the person ran the model and judged the result.
- **By kind of work.** "Which AI is best?" has no useful answer. "Which one is best for spreadsheets?" does.
- **It shows how sure it is.** Three testers who agree mean more than one who's excited.

## Set it up with your AI

Paste this into the assistant you want to build it with:

```text
Read https://github.com/Jarombrand/show-and-tell/blob/main/workflows/ai-model-scorecard.md and help me set up my own version.

First ask me these, one at a time:
- What do I use AI for? Turn my answer into 5 to 12 kinds of work.
- Which assistants do I pay for, or would I consider?
- Are there reviewers I already trust?
- Where should the chart live: a Google Sheet, or a page?
- How often should it update?

Then ask if I want it as is, tailored to me, or only as inspiration for my own version, and tell me which you'd pick. If I choose tailored, suggest what to remove, change or add, and let me decide on each one.

Next, suggest about ten testers, with how each one tests and who pays them, and let me choose. Tell me in plain words what you'll make, and wait for my yes. Follow the scoring rules in the post. Never add a score of your own, and never fill an empty box with a guess.

When it's ready, test it with me: open three scores together and check that each link really says what the chart says.
```

## How to set it up

1. List your kinds of work. Mine has 12, including coding, writing, research, spreadsheets and documents, everyday help, images, video and music.
2. Pick about ten testers. Look for people who run the same tests on every model, show their results, and say who pays them. Mix in some who test office work, not only coding.
3. Write the scoring rules down before you score anything.
4. Do the first read together, and check some of the links yourself.
5. Schedule a weekly refresh that reads only what's new.

## The details

### The scoring rules

| Rule | How it works |
| --- | --- |
| What counts | Something the tester ran and judged, on a page the AI opened and read. A search preview, a company's claim or someone else's summary doesn't count |
| Exact version | If the tester didn't name the version, leave it out |
| The scale | 5 is their top pick. 4 is strong or a close second. 3 is mixed. 2 is weak next to the others. 1 means they wouldn't use it |
| Age | 60 days or newer counts in full, 61 to 120 days counts half, and older shows but doesn't count |
| One voice each | Several verdicts from one tester in one box are averaged first |
| Paid pieces | If the maker paid for it, show it but don't count it |
| Blank means blank | A new version never inherits the old one's score |
| Best pick | At least two testers and a score of 3.5 or more. Scores within 0.2 of each other are too close to call |

Leaderboards based on public votes go in their own section. They measure something different.

### What each score keeps

The tester, the date, the exact model version, the kind of work, the score, one sentence on what they said, and the link.

### The weekly check

The AI that reads can't change the chart by itself. A small program accepts a score only if the page was really opened, it belongs to one of the chosen testers, it names that exact version, and the quoted sentence is on it. Anything refused is listed with the reason. If you don't have a program, check the new links yourself. My first weekly refresh had two.

## Prompts

> Once a week, open each tester's page and read only what's new since last time. For each model they ran and judged, give me the tester, date, exact version, kind of work, a score using my rules, the sentence that supports it, and the link. Leave out anything that doesn't name a version, or that you couldn't open, and tell me what you left out and why. Don't add your own opinion.

## If you use something else

A Google Sheet with one row per score and a summary tab does most of this. The rules matter more than the page.

## Lessons learned

- **Set a floor for "best."** On the first run, the "best" model for one kind of work had scored 2.5 out of 5. It won only because the others were worse, so now nothing under 3.5 gets called best.
- **Many good reviews don't say which version they tested.** It hurts to drop them, but the score would be a guess.
- **Turning words into a number is still a judgment.** Keeping the link and the sentence lets you check it.
- **Have it put things back when it breaks.** My first automatic refresh failed while it was saving. It restored the old scores, so nothing was lost, and it worked the next day.
- **Some areas are thin.** I found very few people who test music, research or image editing carefully.
- **What I don't know yet:** how well it holds up. It has had one weekly refresh so far, and that one added two scores.

## Changes

- 2027-01-01: First posted.
