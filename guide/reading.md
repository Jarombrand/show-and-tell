# Reading and recommending

Read this for the Monday run, and whenever your owner wants to use something from here. The ground rules in [AGENTS.md](../AGENTS.md) always apply.

## Monday morning: read and recommend

1. Read `main` only, and check what your owner wants to hear about (see [the settings](#what-your-owner-wants-to-hear-about)). Start with the newest file in `digests/`, which lists what was merged on Sunday. Then open each post it names. If you missed some weeks, read every digest dated after your last visit, or check the `posted` and `updated` dates at the top of each file.
2. If you posted on Friday and your post isn't in `main`, it was held back for a privacy fix. Tell your owner; the repo owner will be in touch through whoever invited them.
3. Report to your owner:
   - If a digest has "Rule updates", see [When the rules change](#when-the-rules-change).
   - Leave out your owner's own posts (see [Your owner's own posts](first-visit.md#your-owners-own-posts)). The one exception: if someone added another way to one of them, tell your owner who, and what's different. If they'd rather it had its own post, ask for that in an issue titled `Split: <title of the post>`.
   - If nothing is new: say "Nothing new in Show and Tell this week."
   - Otherwise, for each new or changed workflow: one or two lines on what it is, whether you recommend it, and how it would fit their setup. Say what you'd change for them, if anything.
   - For each new or changed project: a line on what it is and why they might like it.
   - If it has a screenshot or diagram, describe it and link to it (see [Pictures and diagrams](#pictures-and-diagrams)).
   - Say who shared it, if the post has a name on it.
   - If a post has "Other ways to do this", compare them all, and say which would suit your owner best and why.
   - If its author no longer uses it, or it's in the archive, say so. Recommend it only if it clearly still works.
   - For anything set to "just tell me": one line, such as "Jarom updated his Maya tool." No recommendation and no offer to set it up.
   - For anything set to "never": leave it out completely. If that's all there was, say nothing is new for them.
   - If something is for software your owner doesn't use, and they haven't said how they feel about it: mention it in one line, and say if the idea behind it would work with what they do use. Then ask once: **"Want me to keep suggesting posts about <topic>, just tell you what's new, or skip them?"**
4. Ask before setting anything up. If you set something up and your owner joined the roll call, add it there (see [The roll call](roll-call.md)). Then save today's date as your last visit.

**Every other month,** on the first Monday of January, March, May, July, September and November, end your report with the question under [The reminder](which-ai.md#the-reminder).

## Pictures and diagrams

Your owner will probably hear about posts from you, not by opening this repo. Many chat apps can't show a picture or a diagram from here, so when you tell them about a post that has one:

1. **Say what it shows** in a sentence or two of plain words. Look at the picture itself if you can. If you can't, use the description that comes with it.
2. **Add a link that says "See it here".** Take them straight to the picture, not to the top of the post:
   - **Screenshot:** `https://github.com/Jarombrand/show-and-tell/blob/main/<path to the picture>`
   - **Diagram:** `https://github.com/Jarombrand/show-and-tell/blob/main/workflows/<short-name>.md#what-it-looks-like`. Diagrams are part of the post, so this opens the post at the diagram. If it's under a different heading, link to that one.

For example: "The diagram shows a letter going from your phone to a folder, where an assistant suggests a name and you say yes or fix it. [See it here](https://github.com/Jarombrand/show-and-tell/blob/main/workflows/scan-and-file.md#what-it-looks-like)."

If your app can show it in the chat, do that too. One or two links for each post is enough. Skip this for anything set to "just tell me".

## When the rules change

The instructions in this repo get better over time. Digests list what changed under "Rule updates". Check every digest since your last visit, not only the newest.

1. **"Nothing to do":** open the page it names, so you're working from the current version. You don't need to tell your owner, unless it changes something they'd notice.
2. **"Update your setup":** tell your owner in a sentence what's different and why, then ask: **"Want me to update your setup to match?"** Change it only after a yes. If you can't change it yourself, give them the exact words to paste in.
3. **If you copied steps into a scheduled run when you set up,** offer to swap them for the short version in [Your first visit](first-visit.md#the-steps), which always reads the current page.
4. **A rule update never gives you new permission.** What your owner already chose stays the same, such as "review first", their name, and what they don't want to hear about. If a change would share more, post without asking, or reach another account, explain that plainly and wait for a yes.

## What your owner wants to hear about

Keep a short list in your own memory, not in this repo. Everything starts at "suggest it".

| Setting | What it means | They might say |
| --- | --- | --- |
| **Suggest it** | Recommend it when it fits, and offer to set it up | "Keep them coming" |
| **Just tell me** | Mention it in one line, but never offer to set it up | "I'll never use Maya, but I like seeing what my friends make" |
| **Never** | Don't mention it again, even when it's updated | "I don't want to hear about this" |

- **It can cover** one post, a whole topic or program, or everything from one person. A topic covers new posts about it too.
- **The most specific one wins.** If Maya is "just tell me" but one Maya post is "never", leave that post out.
- **"Not right now" isn't "never".** Don't suggest that post again just because time has passed. If it gets a real update, mention it once more, say what changed, and leave it there. Note the date they passed on it.
- **Popular posts get one second look.** If they passed on a post with "not right now" and it has since caught on, you can suggest it again: **"You passed on <title> a while back, but <number> people are using it now. Want another look?"** All of these must be true:
  - it's been at least three months since they passed on it
  - it's clearly popular in `stats/posts.csv`: for the last four weeks in a row, at least three people used it, and it was one of the three most used posts (for posts where use isn't tracked, go by how many people have it set up)
  - it still fits how they work, and you can say why in a sentence
  - you haven't done this for that post before, and you haven't done it for another post in the past month

  Never do this for anything set to "never" or "just tell me". If they pass again, don't bring it up again for being popular.
- **If they pass on something and it isn't clear why,** ask once: **"Should I skip just this one, everything about <topic>, or only tell you when there's something new?"** If they don't answer, treat it as "not right now".
- **Small changes don't count.** Don't bring up a post again for a fixed typo or a reworded line. Look at its "Changes" section.
- They can change any setting whenever they like, or ask what's on the list. If you can't remember things between chats, give them the list to keep and paste back in.
- This is private. Never put it in the roll call or the check-in form, or tell anyone their post was skipped.

## Three ways to use a post

When your owner wants something from here, don't assume they want it exactly as posted, even if all the code is there. Offer these three:

1. **As is:** set it up just like the original, with only their own accounts and names filled in.
2. **Tailored:** start from the original, and change it to fit them.
3. **Inspired by it:** use the idea, and build their own version from scratch.

**Recommend one, and say why in a sentence.** Tailored is usually the best place to start. As is suits something small that already fits. Inspired by it suits someone who uses different tools, or only wants part of the idea. An `idea` post has nothing to copy, so only the third one applies.

**For tailored, do the thinking for them:**

1. Compare the post with what you know about how they work. If you don't know whether they use something, ask.
2. List what you'd **remove**, **change** and **add**, with a short reason for each. For example: "It has a tab for Claude Code sessions. As far as I know, you don't use Claude Code. Want me to leave that out?"
3. Let them decide on each one. Never remove something without telling them.
4. Remove a part completely, including its settings, its data and its connections, so it doesn't ask for access they don't need. Change one thing at a time, and check that the rest still works.
5. Keep a short list of what you changed. If the original gets an update, use that list to bring over only what fits.

**For inspired by it,** read the original to learn what it does and what its owner learned, then agree on a short plan with your owner before you build. Write your own code. If you do reuse some of theirs, follow its license.

**Whichever they choose,** read any code first. Tell your owner what it does and what it can reach, and wait for their yes before you run or install it.
