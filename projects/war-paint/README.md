---
title: War Paint
posted: 2026-12-22
updated: 2026-12-31
shared_by: Jarom
owner_approved: 2026-12-31
status: finished
sharing: copy
tools: Autodesk Maya, Python, PySide
---

# War Paint

## What it is

A free, open source Maya tool for painting colored regions onto a character mesh, so modelers can mark where features like the eyes, nose and mouth belong.

## What it looks like

**Paint:** name each stroke, give it a color and paint it.

![The Paint tab, with a region called face and three strokes in it: eyes in green, nose in blue and mouth in purple. Buttons at the bottom replace, add to or subtract from the paint.](images/paint.png)

**Blend:** compare the base mesh with the sculpt, or track one polygon.

![The Blend tab, with boxes for the base mesh and the mesh to compare, a slider to blend between them, and a Track Polygon button.](images/blend.png)

**Colours:** give each color a name and a description.

![The Colours tab, with a list of colors. The first one, red, is turned on and named High Deformation.](images/colours.png)

## Why I'm making it

When several characters share the same mesh layout, rigging work like skin weights and deformers can be reused between them. That only works if the features land on the same polygons every time. War Paint gives everyone the same map to follow.

## Where it's at

It's ready to download. The README asks for Maya 2022 or newer, and the installer currently covers 2022 to 2024.

- Paint strokes, such as eyes or nose, and group them into regions, such as face or torso.
- Add to, subtract from or replace what's already painted.
- Pick from 20 colors, and give each one a name and description.
- Blend between the base mesh and the sculpt to see how the polygons moved.
- Track one polygon with a camera that stays pointed at it.
- Export the paint and import it onto any mesh with the same point order.

## How it's made

It's written in Python with a Qt interface. To install it, drag one file into Maya's viewport.

## Get it

- Link: [War Paint on GitHub](https://github.com/Black-Swan-Effect/war-paint)
- License: MIT, so it's free to use and change

## What it connects to

Nothing. It runs inside Maya and doesn't need an account.

## Set it up with your AI

```text
Help me install War Paint, a free Maya tool: https://github.com/Black-Swan-Effect/war-paint

First ask me which version of Maya I have and whether I'm on Windows or a Mac. Read the README and the installer, and tell me in plain words what the installer changes on my computer. Wait for my yes. Then walk me through the install one step at a time. When it's done, help me paint one test region on a simple sphere so I know it works.
```

## Feedback welcome?

Yes. Bug reports and feature requests can go on its GitHub page.

## Changes

- 2026-12-22: First posted.
- 2026-12-22: Added a setup prompt.
- 2026-12-31: Added three screenshots from its GitHub page.
