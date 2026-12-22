# Numbers over time

The Sunday review adds to these files every week, so there's a history to look back on. They hold totals only, never names, usernames or check-in codes. Nobody else edits them.

- **`weekly.csv`** has one row per week:
  - `date`: the Sunday of the review
  - `people_posted`: how many different people had a post published
  - `posts_published`: how many posts were published or updated
  - `reading` and `sharing`: how many people have the Monday and Friday routines set up
  - `checked_in`: how many people checked in during the past 7 days
- **`posts.csv`** has one row per post each week, for every post someone has set up or stopped using:
  - `date`: the Sunday of the review
  - `post`: the path to the post, such as `workflows/town-square.md`
  - `using`: how many people have it set up now
  - `used_this_week`: how many of them used it in the past 7 days (blank for posts that have nothing to do with AI, where use isn't tracked)
  - `stopped`: how many people, in total, have said they stopped using it

**What the numbers mean:** they count people who joined the [roll call](https://github.com/Jarombrand/show-and-tell/issues/2) or use the check-in form, so the real numbers may be higher. If a week is missing, the review didn't run; its numbers aren't zero.
