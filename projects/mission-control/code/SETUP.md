# Mission Control: set up your own

This guide covers the setup steps only. The [main page](../README.md) explains what Mission Control is, what it connects to and its license, and has the prompt to paste into Claude. Start there.

## What's in this folder

- `index.html`: the page. Your settings are in the block marked YOUR SETTINGS.
- `setup.gs`: a script that makes the empty tabs in your Google Sheet, plus made-up samples if you want them.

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
8. To open it like an app on an iPhone, follow [these steps](../README.md#how-it-feels-like-an-app).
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
