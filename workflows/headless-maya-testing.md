---
title: Test Maya tools without opening Maya
posted: 2026-12-22
updated: 2026-12-31
shared_by: Jarom
status: using it regularly
sharing: recipe
tools: Claude Code, Autodesk Maya (mayapy), Git
---

# Test Maya tools without opening Maya

## What it does

Claude Code tests changes to your Maya tools using `mayapy`, the version of Python that comes with Maya, without opening Maya itself. By the time you test something by hand, the basic checks have passed.

## What it looks like

```mermaid
flowchart TD
    A[Claude Code changes a tool] --> B[Copies it to a separate test folder]
    B --> C[Runs checks with mayapy, without opening Maya]
    C --> D{Did every check pass?}
    D -->|No| A
    D -->|Yes| E[Tells you what it checked]
    E --> F([You test what needs an artist's eye])
```

## Why it's built this way

- **Your own testing time is the bottleneck.** You should only be checking things that need an artist's eye.
- **A lot can be measured.** Whether a rig builds, rebuilds cleanly and keeps the right values doesn't need a screen.
- **Tests run in a separate copy of the repo**, so they don't disturb what you have open.

## Set it up with your AI

Paste this into the assistant you want to build it with:

```text
Read https://github.com/Jarombrand/show-and-tell/blob/main/workflows/headless-maya-testing.md and help me set up my own version.

First ask me these, one at a time:
- Where is the repo with my Maya tools, and which Maya versions do I have to support?
- What do you usually break, or what do I end up testing by hand most often?
- Is there anything in the repo you must not touch?

Then ask if I want it as is, tailored to me, or only as inspiration for my own version, and tell me which you'd pick. If I choose tailored, suggest what to remove, change or add based on what I use, and let me decide on each one.

Next, tell me in plain words what you'll make and what I'll need to do myself. Wait for my yes. Add the skill, and write one small check for the tool I use most. Follow the details in the post, and leave out anything my tools can't do. If you can't do a step yourself, walk me through it.

When it's ready, test it with me: break something on purpose, show me the check failing, then undo it and show me the check passing. Don't use my real private details until the test works.
```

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
4. Make every script shut Maya down properly, as the one below does. Otherwise an error window can appear on your desktop.

5. End each report with two lists: what was verified, and what you still need to check in Maya.

## The details

### The skill

Save this in your repo as `.claude/skills/headless-maya-test/SKILL.md`:

```text
---
name: headless-maya-test
description: Check a change to our Maya tools with mayapy, without opening Maya. Use after any change to rigs, blocks or tools, before asking for a hands-on test.
---

# Headless Maya test

1. Commit nothing. Make a separate worktree to test in:
   git worktree add ../<repo>-test HEAD
   Copy the changed files into it.
2. Write a throwaway script outside the repo, based on the skeleton below.
3. Run it with Maya's own Python:
   Windows: "C:/Program Files/Autodesk/Maya<version>/bin/mayapy.exe" <script>
   Mac: /Applications/Autodesk/maya<version>/Maya.app/Contents/bin/mayapy <script>
4. Prove each check can fail: run it on the version before the change, or break an expected value.
   Then show it passing. A check that has never failed isn't verified.
5. Remove the worktree when you're finished: git worktree remove ../<repo>-test

Report two lists:
- Verified: what you checked, with the FAIL and PASS lines
- Needs your eyes: deformation, how controls look, how the interface feels, big production rigs
```

### The script

This runs as it is, but the first check fails until you add your own build steps. That's on purpose:

```python
import os
import sys
import traceback

import maya.standalone

maya.standalone.initialize()
from maya import cmds  # must come after initialize()

sys.path.insert(0, "<path to the test worktree>/scripts")

results = []


def check(name, got, expected):
    ok = got == expected
    results.append(ok)
    print(("PASS " if ok else "FAIL ") + name + ("" if ok else f": got {got!r}, expected {expected!r}"))


def snapshot():
    """Everything that should be the same after a rebuild."""
    return sorted(cmds.ls(type="transform", long=True))


try:
    cmds.file(new=True, force=True)
    before = snapshot()

    # build your rig here
    built = snapshot()
    check("build made something", len(built) > len(before), True)

    # remove it here
    check("removing it leaves nothing behind", snapshot(), before)

    # build it again here
    check("rebuild matches the first build", snapshot(), built)
except Exception:
    traceback.print_exc()
    results.append(False)

passed = bool(results) and all(results)
print(f"{sum(results)} of {len(results)} checks passed")
sys.stdout.flush()
maya.standalone.uninitialize()
os._exit(0 if passed else 1)
```

It counts as failed if no checks ran at all.

### Line for your `CLAUDE.md`

> After any change to a rig, block or tool, use the headless-maya-test skill before you ask me to test. Never say something is verified unless you've seen the check fail first.

### More checks worth adding

| Check | How |
| --- | --- |
| Attribute defaults | Compare `cmds.getAttr` values with a saved list |
| Constraint weights | Read the weights, move the control, read them again |
| Skin influences | Compare `cmds.skinCluster(<skin>, query=True, influence=True)` |
| A control really moves the rig | Set its rotation, then compare `cmds.xform(<joint>, query=True, worldSpace=True, rotation=True)` |
| Old against new | Run the same script on both versions and compare the output |

Round decimals before comparing them, or tiny differences will look like failures.

## Prompts

> Before you ask me to test, check this change with mayapy from a separate worktree. Build it, unbuild it and rebuild it, then compare the hierarchy, attributes and defaults with the version before your change. Tell me what you verified and what still needs my eyes in Maya.

> A check only counts as verified after it has failed once. Run it on the version before the fix, or break something on purpose, and show me that it fails. Then show me that it passes.

## Lessons learned

- A test that has never failed might not be testing anything. One of ours reported success after running no tests at all.
- Running tests automatically after every reply adds about a minute each time. Running them at the end of a piece of work is better.
- Keep a written list of what's waiting for your hands-on test. It's easy to lose track.

## Changes

- 2026-12-22: First posted.
- 2026-12-22: Added a setup prompt and the exact details, so it can be rebuilt.
- 2026-12-31: Added a diagram.
