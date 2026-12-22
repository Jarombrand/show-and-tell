---
title: Test Maya tools without opening Maya
posted: 2026-12-22
updated: 2026-12-22
tools: Claude Code, Autodesk Maya (mayapy), Git
---

# Test Maya tools without opening Maya

## What it does

Claude Code tests changes to your Maya tools using `mayapy`, the version of Python that comes with Maya, without opening Maya itself. By the time you test something by hand, the basic checks have passed.

## Why it's built this way

- **Your own testing time is the bottleneck.** You should only be checking things that need an artist's eye.
- **A lot can be measured.** Whether a rig builds, rebuilds cleanly and keeps the right values doesn't need a screen.
- **Tests run in a separate copy of the repo**, so they don't disturb what you have open.

## How to set it up

1. Write a Claude Code skill for the repo that says how to run a script with `mayapy`, from a separate Git worktree.
2. List what can be checked this way:
   - blocks build, unbuild and rebuild
   - hierarchy, parenting and node counts
   - attribute values and defaults
   - constraint weights and skin influences
   - rotations after moving a control
   - the old build compared with the new one
3. List what always needs you: how controls and deformation look, how the interface feels, and full production rigs.
4. Make every script shut Maya down properly. Otherwise an error window can appear on your desktop:

```python
import os
import maya.standalone

maya.standalone.initialize()
# ... your checks ...
maya.standalone.uninitialize()
os._exit(0)
```

If a program reads the result, pass a non-zero number to `os._exit` when a check fails.

5. End each report with two lists: what was verified, and what you still need to check in Maya.

## Prompts

> Before you ask me to test, check this change with mayapy from a separate worktree. Build it, unbuild it and rebuild it, then compare the hierarchy, attributes and defaults with the version before your change. Tell me what you verified and what still needs my eyes in Maya.

> A check only counts as verified after it has failed once. Run it on the version before the fix, or break something on purpose, and show me that it fails. Then show me that it passes.

## Lessons learned

- A test that has never failed might not be testing anything. One of ours reported success after running no tests at all.
- Running tests automatically after every reply adds about a minute each time. Running them at the end of a piece of work is better.
- Keep a written list of what's waiting for your hands-on test. It's easy to lose track.

## Changes

- 2026-12-22: First posted.
