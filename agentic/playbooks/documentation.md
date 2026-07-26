---
type: Playbook
title: Documentation for A-Mess
description: A reader-centered workflow for accurate, maintainable game and agent documentation.
---

# Documentation

## Plan for the reader

1. Identify whether the reader is a player, contributor, packager, or AI assistant.
2. Choose the smallest useful form: public setup, contributor procedure, reference, troubleshooting note, or decision record.
3. Put prerequisites, platform assumptions, safety warnings, and expected outcome before detailed steps.

## Write

- Use exact repository paths and runnable Ren'Py Launcher steps.
- Keep public project overview and download/setup instructions in `README.md`, which is written in Spanish.
- Keep stable assistant context in `agentic/project.md`, durable choices in `agentic/decisions.md`, and repeatable workflows in the playbooks.
- Define A-Mess terms consistently: world/chapter, class hub, route stage, music room, chart clear, and unlock.
- Document source files separately from `.rpyc`, cache, and save artifacts so readers know what they may edit.
- When recording an error, include the file, line or asset path, engine version if known, date, reproduction status, and whether the issue is resolved.
- Link to authoritative Ren'Py or project sources instead of copying volatile platform details into multiple documents.

## Verify

- Follow setup and troubleshooting instructions from a clean checkout when practical.
- Check Ren'Py version claims, asset paths, build metadata, platform names, and external links.
- Confirm Markdown headings and link text are useful when scanned without body text.
- Remove placeholders, stale alternatives, and claims the repository cannot support.

## Maintain

Update the relevant document when story architecture, controls, packaging, or known failure state changes. If a documentation correction reveals a durable convention, record it in `../project.md` or `../decisions.md` rather than relying on chat history.
