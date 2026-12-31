---
title: Scan paper, and let an AI name and file it
posted: 2026-12-22
updated: 2026-12-31
shared_by: Jarom
status: using it regularly
sharing: recipe
tools: Dropbox mobile app, any AI that can read and move Dropbox files, Grok Bot for phone calls (optional)
---

# Scan paper, and let an AI name and file it

## What it does

You scan letters, receipts and documents with your phone. An assistant reads each one, suggests a file name and folder, and tells you if you need to do anything. You approve it, and the assistant files it.

## What it looks like

```mermaid
flowchart TD
    A[Scan paper with your phone] --> B[One Dropbox folder]
    B --> C[An assistant reads it]
    C --> D[Suggests a name and a folder]
    C --> E[Adds a task if you need to do something]
    D --> Q{Is it right?}
    Q -->|Yes| F[Renames and files it]
    Q -->|Fix it| C
```

## Why it's built this way

- **Scanning has to be quick**, or the paper piles up. You scan everything into one folder without naming anything.
- **You approve every name and folder at first.** Once the suggestions are reliably right, you can let it file on its own.
- **Reading a document often creates a task.** If a letter says to pay or call someone, the task is linked to the scan.

## Set it up with your AI

Paste this into the assistant you want to build it with:

```text
Read https://github.com/Jarombrand/show-and-tell/blob/main/workflows/scan-and-file.md and help me set up my own version.

First ask me these, one at a time:
- Do I use Dropbox, or something else such as Google Drive or iCloud? Can you reach it?
- Which folders do I already use for documents?
- Where should you show me your suggestions: here in chat, or in a spreadsheet?
- Are there documents you should never open?
- Can any of my assistants make phone calls, and would I want one to?

Then ask if I want it as is, tailored to me, or only as inspiration for my own version, and tell me which you'd pick. If I choose tailored, suggest what to remove, change or add based on what I use, and let me decide on each one.

Next, tell me in plain words what you'll make and what I'll need to do myself. Wait for my yes. Set up the scan folder, the daily check and the approval step. Follow the details in the post, and leave out anything my tools can't do. If you can't do a step yourself, walk me through it.

When it's ready, test it with me: I'll scan one unimportant piece of paper. Suggest a name and folder, and move it only after I approve. Don't use my real private details until the test works.
```

## How to set it up

### Scan with the Dropbox app

1. Open the Dropbox app, tap the plus button, and choose the option to scan a document.
2. Point the camera at the page. The app finds its edges, straightens it and squares it up.
3. If it gets the edges wrong, tap Edit and drag the four corners.
4. Pick a filter. High contrast works well for text.
5. Add more pages if you need to, and arrange them in order.
6. Tap Next, choose the file type and quality, and save it to one folder, such as `Scanned Docs`. Don't worry about the name.

### Let the assistant do the rest

1. Give your assistant access to that folder and to the folders where documents belong.
2. Have it check the folder every day.
3. For each scan, it gives you the suggested name, the folder, a one-line summary, and any action with its due date.
4. You choose Approve, Fix or Delete. With Fix, you say what's wrong and it tries again.
5. It moves the file only after you approve.

## The details

### File names

Use one pattern for everything, so files sort by date:

```text
<YYYY-MM-DD> <who it's from> - <what it is> <amount, if there is one>.pdf

2026-11-14 City Water - Bill $76.10.pdf
2026-03-02 Hardware Store - Receipt $42.18.pdf
```

Use the date on the document, not the date you scanned it.

### Folders

Start from the folders you have. If you don't have any, this is enough:

```text
Documents/
  Scanned Docs/          new scans land here
  Taxes/<tax year>/      filed by the year it's about, not the year it arrived
  Home/
  Car/
  Medical/<person>/
  Receipts/<year>/
```

### What to track for each scan

If you use a spreadsheet, make one row per scan:

```text
key | title | doc_date | scanned_at | view_link | current_name | suggested_name | suggested_folder | summary | action | amount | due | status | comment | filed_path
```

- **`action`:** `pay`, `call`, `reply`, `sign`, `review` or `file` (nothing to do but file it)
- **`status`:** `new`, then `approved`, `fix` or `delete`, then `filed` or `deleted`

### What happens after you answer

| You say | The assistant does |
| --- | --- |
| Approve | Renames and moves it exactly as suggested, then records where it went |
| Fix, with a comment | Changes its suggestion, answers your comment and asks again |
| Delete | Moves it to the trash, not permanently, and says so if it looked important |

### Phone calls

Some papers are settled fastest with a phone call, such as a wrong bill. I use Grok Bot for these, because it can make the call itself. Not every assistant can, so ask yours first. Here's how it works:

1. When a call would settle something, the assistant offers it next to the scan: who it would call, the number, and what it would ask.
2. I choose "Yes, make the call" or "I'll call myself".
3. If I say yes, it checks with me once more right before it calls. It only calls during business hours.
4. Afterward, it writes down what happened next to the scan.

A yes covers that one call only. If a different assistant handles your scans, have it pass the call to the one that can make it, with the number, the reason, and what it may and may not share or agree to.

**If none of your assistants can make calls,** have yours give you the number, what to say and any reference number from the letter, and add the call to your to-do list.

### When to stop approving

After about 30 scans in a row with no fixes, let it file receipts on its own. Keep approving tax, legal and medical documents.

## Prompts

> Every day, look in my `Scanned Docs` folder. For each new file, read it and suggest a clear file name, a folder, a one-line summary, and any action with its due date. Don't rename, move or delete anything until I approve it. If I say something is wrong, revise your suggestion and ask again. Never put full account numbers in a summary.

## Lessons learned

- Decide early whether a document belongs with the year you received it or the year it's about. Tax letters make this confusing.
- Have the assistant use a short list of folders you already have. Otherwise it invents a new one for every document.
- Check now and then that your fixes were picked up. Ours sat in a queue for weeks before anyone noticed.

## Changes

- 2026-12-22: First posted.
- 2026-12-22: Added a setup prompt and the exact details, so it can be rebuilt.
- 2026-12-22: Explained how phone calls work, and that I use Grok Bot to make them.
- 2026-12-31: Added a diagram.
