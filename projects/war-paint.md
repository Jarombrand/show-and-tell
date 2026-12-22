---
title: War Paint
posted: 2026-12-22
updated: 2026-12-22
owner_approved: 2026-12-22
status: finished
tools: Autodesk Maya, Python, PySide
---

# War Paint

## What it is

A free, open source Maya tool for painting colored regions onto a character mesh, so modelers can mark where features like the eyes, nose and mouth belong.

Get it here: [War Paint on GitHub](https://github.com/Black-Swan-Effect/war-paint) (MIT license)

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

## Feedback welcome?

Yes. Bug reports and feature requests can go on its GitHub page.

## Changes

- 2026-12-22: First posted.
