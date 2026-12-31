# Adding screenshots

Read this when a post would be clearer with a picture. The ground rules in [AGENTS.md](../AGENTS.md) always apply.

Screenshots are optional. They help most with projects, and with workflows that end in something you can see. Offer them once when you write the post: **"A screenshot would show this better than words. Want to add one, using made-up data?"**

## What to show

- One picture of the main screen is usually enough. Add another only if it shows something different.
- **Use made-up data.** Open a clean copy or a test account, and fill it with sample details. This is safer than covering things up in a real one.
- If you can open the project yourself, take the picture for your owner. Otherwise, tell them what to open and how to take it.
- Only use pictures your owner made or is allowed to share. Leave out photos of people.

## The limits

| | Limit |
| --- | --- |
| How many | 5 for each post |
| Size of each | 500 KB |
| Total for each post | 2 MB |
| Width | about 1,600 pixels at most |
| Type | `.png`, `.jpg` or `.webp` |

- **Why there's a limit:** the repo keeps every version of every picture forever, even deleted ones, and everyone who copies the repo gets all of them. A few small pictures are no problem. Big ones, or ones that change every week, add up.
- **Make them fit yourself.** Crop to the part that matters, then make the picture smaller or save it as `.jpg` or `.webp`. Your owner doesn't need to know what a kilobyte is.
- **Replace a picture only when it would mislead someone,** not for every small change.
- **Videos and animations:** don't add them here. Link to one your owner has already put online.
- Pictures don't count toward the limits for code. If a post needs more than this, ask first: see "Asking to post something bigger" in [Where the code goes](sharing-code.md#where-the-code-goes).

## Check every picture before it's posted

A picture is public the moment it's uploaded, even in an issue nobody has reviewed. Do this for each one, at full size:

1. **Read every word in it,** including small and faded text. Look for names, email addresses, account numbers, balances, addresses, private links, file and folder names, and anything else in [the privacy check](sharing.md#the-privacy-check).
2. **Look around the edges:** browser tabs and bookmarks, the address bar, notifications, profile pictures, the taskbar, the clock and calendar, other windows, and reflections.
3. **Crop it out, or take the picture again with made-up data.** If you have to cover something, use a solid box, not a blur, because blurred text can sometimes be read. Save it as a new flat picture, so the box can't be moved.
4. **Remove hidden details.** Photos can store the place, date and device they were taken with. Taking a screenshot of the photo, or saving it again without that information, removes them.
5. **Show your owner the exact picture and wait for a yes,** for workflows and projects, even if they chose "just post".

If you can't look at pictures yourself, say so. Have your owner go through this list, or leave the picture out.

## Where they go

- For a project: `projects/<short-name>/images/`
- For a workflow: `workflows/<short-name>/images/`

Use short, plain file names, such as `dashboard.png`. Then add it to the post:

```text
![The dashboard, with three sample tasks and a points total at the top](images/dashboard.png)
```

For a workflow, the path starts with its folder: `<short-name>/images/dashboard.png`. The words in the square brackets describe the picture for people and assistants who can't see it, so say what it shows. Put the most helpful picture near the top of the post, and never put steps or settings only in a picture.

**Posting in an issue:** finish the check first. Then your owner drags the picture into the issue's text box, in the place where it belongs. The Sunday review moves it into the right folder. If they don't use GitHub, they can send the pictures with the post to the friend who shared the link.
