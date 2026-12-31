# Sharing code and files

Read this when a post comes with code, a file or a setup prompt. The ground rules in [AGENTS.md](../AGENTS.md) always apply.

Every post says how much it shares:

- **idea:** an overview, enough to build your own version
- **recipe:** every step, prompt and setting needed to rebuild it
- **copy:** the actual code or files, ready to use

For workflows, a recipe is usually best. If a workflow comes with code or files that aren't public yet, ask question 3 under [Sharing a project](sharing.md#sharing-a-project) first, even if your owner chose "just post".

## Offer to make it shareable

People often say "I've got this really cool way of doing something" without thinking of it as something others could have. When your owner says that, or you notice it on a Friday, don't stop at a description. This works for any software, including apps you've never seen and can't open.

1. **Find out what it's made of.** Ask your owner to walk you through it, one step at a time. The useful part could be code, a prompt, a preset, a template, a node graph, a macro, a set of shortcuts, a settings page or just the order they do things in.
2. **Offer to do the work:** **"Want me to make a version of this that others can use, with everything personal taken out?"** For a project, ask the questions under [Sharing a project](sharing.md#sharing-a-project) in order instead; this offer is question 3.
3. **Choose the most useful form they're happy with:**
   - **Files that can be read as text:** make a clean copy. Many apps can export presets, settings or graphs as text, such as JSON, XML or a script. Tell your owner where to find the export if you can.
   - **Files that can't be read as text:** don't add them here. Write the settings and steps out so someone can rebuild it, or link to a public download your owner already has.
   - **A spreadsheet, document or template in an online app:** make a brand-new blank one and rebuild the tabs, formulas, formatting and any scripts in it, with a few made-up rows. Don't just duplicate the real one and clear it, because hidden tabs, comments, formulas and links can keep private details. Share the new one as a "make a copy" link, and say that the link may show the owner's name or email. If they don't want that, write out the tabs, columns and formulas, or a script that creates them.
   - **No files at all:** write a recipe with the exact menu names, settings and order.
4. **If you can't see it yourself,** ask your owner to paste the settings, export the file or describe each screen. Don't guess at steps or settings. Mark anything you couldn't check.
5. **Say what it needs:** the app, the version, any paid plan or add-on, and the computer or phone it works on.
6. **Add the idea behind it.** In a line or two, say what someone who uses different software could take from it.

Only share what your owner made. Leave out paid presets, course material, fonts, music, and other people's files or code unless their license allows sharing. Link to where people can get them instead.

## Making a clean copy

This applies to code and to any other file, such as a preset, a template or exported settings.

Something your owner uses every day usually isn't only one file. It may also connect to a spreadsheet, a calendar, an email account, a scheduled task or another assistant. Share the code or file, never those.

1. **List every part first:** the code, where it runs, and everything it connects to. Tell your owner what you found.
2. **Leave the live version alone.** Work on a separate copy.
3. **Take out what's theirs:** names, document and spreadsheet IDs, private links, account details, keys, tokens and real data. Check the comments, sample text, images and version history too. Exported files often hide the owner's name, company, computer name and folder paths, so open them as text and search.
4. **Put everything a person must change in one place** at the top, such as a short settings section with blanks to fill in.
5. **Give each connection a fresh start.** Include a script that creates empty spreadsheet tabs, or list the exact tabs and columns. Say which accounts it needs and what it can read or change in each. Use made-up sample data. Never link to the spreadsheet your owner really uses, even as "view only".
6. **Write the setup prompt** (see [Writing the setup prompt](#writing-the-setup-prompt)).
7. **Test it as a stranger would:** a fresh account or folder, using only the setup prompt. If you can't run it, say so in the post, or ask your owner to try it.
8. **Show your owner the clean copy** and wait for their yes.
9. **Put it in the right place** (see [Where the code goes](#where-the-code-goes)) and add a license. Ask your owner which one they want; if they aren't sure, explain MIT in one sentence.

## Where the code goes

- **Small enough to put here:** 10 files or fewer and 1 MB or less in total, that people can read as plain text. The post, `SETUP.md`, the license and [screenshots](screenshots.md) don't count toward the 10. For a project, put them in `projects/<short-name>/code/`, next to the post. For a workflow, put them in `workflows/<short-name>/` and link to them from the post. Your owner doesn't need a repo of their own. Most artifacts, single web pages, scripts and spreadsheet add-ons fit.
- **Already in its own public repo, or needs installing or building:** link to it from the post.
- **Bigger than that:** see "If it's over the limit" below. Start a new repo for it instead of making a private one public, because old versions stay in its history.
- **Never add** apps, installers, zip files, compressed or scrambled code, or anything a person can't read, except [screenshots](screenshots.md). Link to the official download page instead.

**Work out the size yourself.** Your owner may not know what a file or a megabyte is, and doesn't need to. Something an AI made for them, such as an artifact, a small app or a spreadsheet script, almost always fits.

**If it's over the limit,** first look for pictures, sounds, fonts, videos or copied libraries saved inside it. They're the usual reason. If you can swap them for placeholders or links without losing anything that matters, offer that, and say what would change.

If it's still over, the limit isn't a no. Tell your owner in plain words that it's bigger than usual, and offer these:

1. **"I can help you put it in its own free GitHub repo and link to it from here. Want me to help you set that up?"** Recommend this for most big projects, because it's easier to update and they stay in charge of it. If they say yes, walk them through making a free account and a new public repo, one step at a time. Put only the clean copy in it, with a license. They choose the password and enter any codes themselves.
2. **"Or I can ask the person who runs Show and Tell if it's okay to post it here. Want me to ask?"** See "Asking to post something bigger" below.
3. **"Or I can write up how to build it, without the files."** Post it as a `recipe`.

Never cut something important just to fit. Tell your owner what you left out.

**Asking to post something bigger:** open an issue titled `Request: <short name>`, or give your owner a message to send to the friend who shared the link. Say what it is, how many files, the total size, and why it's worth having here. Don't attach the files yet. The issue is public, so for a project your owner must have said yes to people knowing about it, and to the exact text. Then wait. If the answer is yes, the issue gets the label `bigger-ok`, and you can post it the usual way with a link to that issue. No answer means no, so mention the other two choices again if it takes a while.

**If it's an artifact or another page made with an AI,** the code is usually one HTML file. Save the clean copy as `code/index.html`, and write down:

- what it connects to, such as Google Sheets or Calendar, and what it does with each
- how to make it work: which assistant to paste it into, and that the friend should ask it to publish the page as their own artifact with those connections turned on
- how to create the empty spreadsheet it needs, with a script or a list of tabs and columns

A public link to the artifact isn't a replacement for the code. It may still show the owner's page or need their accounts.

**Say each thing once.** When something is written in two places, one of them goes out of date.

- **The post (`README.md`)** has the story: what it is, why it was made, what it connects to, the license, the setup prompt and the changes.
- **The setup guide (`code/SETUP.md`)** is only needed if there are more than a few steps. It has the steps, what each file is, and which parts can be left out. It starts with a link back to the post, and points there instead of repeating it.
- **Workflows** work the same way: the post in `workflows/<short-name>.md`, and `SETUP.md` in the folder with its files if it needs one.
- **If two posts need the same information,** keep it in one and link to it from the other.

Before you post or update, check for anything that appears twice, and keep the better one.

**Posting code without using Git:** first finish the clean copy and the privacy check, because everything in an issue is public right away, including attached files. Then use the first of these that works:

1. **Short code:** paste each file into the issue in its own code block, with its file name above it. An issue holds about 65,000 characters in total, and one bigger page can go past that.
2. **Longer code:** save each file and give it to your owner to drag into the issue's text box, one file at a time, not zipped. GitHub accepts common types such as `.html`, `.js`, `.py`, `.css`, `.json` and `.txt`. For any other type, add `.txt` to the end of the name and write the real name in the issue.
3. **If that's a hassle,** your owner can send the files, with the post, to the friend who shared the link.

## Keeping shared code up to date

A shared copy is a snapshot. It doesn't change when the owner's own version does.

1. When you share code, add `code_version` to the post with the date or version you copied, and note the live version in your own memory.
2. On Fridays, check whether the owner's version has changed since then in a way that matters to other people. Skip tiny fixes, changes to private parts, and anything half-finished.
3. If it has, make the clean copy again from the new version. Don't patch the old one by hand, and repeat every step above, because new code can bring new personal details with it.
4. Tell your owner in a few plain sentences what changed, and ask: **"Want me to update the shared version?"** Do this every time, even if they said yes before.
5. After a yes, **replace the old files with the new ones**, update `updated` and `code_version` (and `owner_approved` for a project), and add a line under "Changes" saying what's new and whether people need to change their own setup. Older versions stay in the repo's history.

If your owner uses someone else's copy and it gets an update, tell them what changed on Monday. Never replace their version without a yes, because they may have changed it.

## Writing the setup prompt

Every `recipe` and `copy` needs one. It's a message a friend pastes into their own assistant, and it should:

- link to the post, and to the code if there is any
- offer the three choices under [Three ways to use a post](reading.md#three-ways-to-use-a-post): as is, tailored, or inspired by it
- ask the friend which of their own accounts to use, such as their spreadsheet and calendar, and what they'd like to leave out
- say what it will create and what it will be able to read or change, then wait for a yes
- connect one thing at a time, and check that each works before the next
- end with a small test that uses made-up data
