---
type: Playbook
title: Software Development for A-Mess
description: A focused workflow for safe Ren'Py code, asset, route, and screen changes.
---

# Software Development

Use this playbook for story features, rhythm-game changes, UI work, bug fixes, and refactors.

## Before changing code

1. Restate the observable behavior and the affected player flow.
2. Read the relevant `.rpy` source, nearby labels/screens, and the matching asset paths.
3. Trace callers and consumers before changing a label, state variable, screen parameter, or rhythm result shape.
4. Check `agentic/project.md`, the decision log, and the existing error logs for constraints and known failures.
5. Identify whether the change affects desktop keyboard input, touch/mobile variants, packaging metadata, or public README instructions.

## Implement

- Make the smallest cohesive change in editable `.rpy` files or source assets.
- Keep route state declarations in `game/atributes.rpy` and preserve the existing naming and unlock conventions.
- Preserve `call`/`return` contracts between story labels, rhythm charts, the music room, and custom screens.
- Match existing Ren'Py screen-language structure and style definitions. Keep expressions valid for the statement that owns them.
- Preserve exact asset paths and avoid introducing filenames that Ren'Py can parse as image modifiers.
- Keep keyboard and touch/mobile interactions aligned when the same feature is available on both platforms.
- Do not add a Node, Python, database, or service dependency to the game runtime just to support agent documentation.
- Do not hand-edit `.rpyc`, `game/cache/`, or save files.

## Verify

- Run the narrowest Ren'Py lint/compile check while iterating, then launch the project.
- Exercise the changed story route, music-room/rhythm flow, and relevant status or mobile screen.
- Check both a successful and a failure/retry path when the change involves grading, unlocks, or route stages.
- Review `git diff` and `git status` for accidental generated-file rewrites and preserve unrelated pre-existing changes.
- Report the exact validation performed; this repository has no automated test suite recorded.

## Durable learning

When implementation reveals a lasting project constraint or architectural choice, update `../project.md` or add a concise dated entry to `../decisions.md` after human review.
