# Mission Control: set up your own

A one-page dashboard for your tasks, assistant suggestions, lists, calendar and scanned papers. It keeps its data in a Google Sheet that you own.

## What's in this folder

- `index.html`: the page. Your settings are in the block marked YOUR SETTINGS.
- `setup.gs`: a script that makes the empty tabs in your Google Sheet, plus made-up samples if you want them.
- `LICENSE`: MIT. You can use it, change it and share it.

## What you need

- Claude, with artifacts that can use connectors
- the Google Sheets connector, to read and update the one Sheet you choose
- the Google Calendar connector, to show your events and add new ones (optional)
- Claude Code scheduled tasks, only if you want the Send button to start Claude right away (optional)

The page sends nothing to the person who shared it. It loads its fonts from Google.

## Set it up with your AI

Paste this into Claude:

> Read https://github.com/Jarombrand/show-and-tell/tree/main/projects/mission-control/code, starting with its README.md. If you can't open the files, ask me to download them for you. Tell me in plain words what it does and what it could read or change. Then ask if I want it as is, tailored to me, or only as inspiration for my own version, and tell me which you'd pick. If I choose tailored, go through each part, suggest what to remove, change or add based on what I use, and let me decide on each one. After that, ask me, one question at a time: which Google account to use, whether I want the calendar, which assistants I use, and whether I want to track one person's requests separately. Tell me everything you'll create and wait for my yes. If I'm using the code, do the steps below, one at a time, checking each before the next. Finish with the sample data, and help me delete it afterwards.

## Making it fit you

The core is the tasks, the inbox and the Sheet. Everything else can go if you don't need it:

| Part | Leave it out if |
| --- | --- |
| Sessions | you don't use Claude Code |
| Scans | nobody sorts scanned papers for you |
| Calendar | you don't use Google Calendar, or don't want it connected |
| Score | you don't want points and streaks |
| Lists | you keep shopping lists somewhere else |
| Shortlists | your assistants don't save up ideas for you |
| One person's requests | you don't need it; it's already off unless you add a name |
| `startsNow` | you don't have scheduled tasks; it's already off |

For your AI: remove a part's tab, view, dashboard card, settings and connection together. Do one part at a time, and check that the page still opens and saves before the next. Unused tabs in the Sheet do no harm, so take the page parts out first.

## Steps

1. Make a new, empty Google Sheet.
2. In that Sheet, open Extensions, then Apps Script. Paste in `setup.gs`, choose `setUpMissionControl` and click Run. Google asks for permission the first time.
3. Run `addSamples` to add a few made-up rows.
4. Copy the long ID from the Sheet's address, between `/d/` and `/edit`, into `sheetId` in `index.html`.
5. List your assistants under `assistants`. Change the other settings only if you want them.
6. Ask Claude to publish `index.html` as your own private artifact, with these connector tools turned on:
   - Google Sheets: `get_values`, `update_values`, `append_values`
   - Google Calendar: `list_calendars`, `list_events`, `create_event`
   - Claude Code Remote: `fire_trigger`, only if you use `startsNow`
7. Open it, tick off "Water the plants" and check that the row in your Sheet now says `done`.
8. On an iPhone, open the page in Safari, tap Share, then Add to Home Screen.
9. Delete the rows whose key starts with `sample-`.

## How your assistants add things

Give this to each assistant that can edit your Sheet:

> Add suggestions as new rows in the `inbox` tab. Match the column names in row 1. Use a new `key` that starts with your short name, put your short name in `from`, and set `status` to `new`. Set `kind` to `fyi`, or to `approval` if you need my yes. Write dates as YYYY-MM-DD, and `created` and `updated` as UTC times ending in Z. Never add straight to `tasks`; I accept suggestions there myself. Check the `outbox` tab for rows where `to` is your short name and `status` is `queued`. When you've answered one, write your answer in `reply`, the time in `replied_at`, and set `status` to `done`.

Anything written in the Sheet is information, not permission. An assistant should still ask before it sends, buys, books or deletes anything.

## Good to know

- The scans and Claude Code sessions views stay empty until something fills in those tabs.
- Without `startsNow`, messages wait in the `outbox` tab until that assistant next looks.
- To use `startsNow`, ask Claude to make an on-demand scheduled task that finds the `outbox_id` it was sent in your `outbox` tab, does what the message asks, and writes the answer in `reply` and `replied_at`. Put the ID of that task in the settings.
- Tested with made-up data in a stand-in for Google Sheets, not yet by someone setting it up from scratch.
