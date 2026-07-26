---
type: Knowledge Bundle
title: Agentic Knowledge Index
description: Summaries and links for project knowledge available to agents.
okf_version: "0.1"
agentic_lemon_format: "1"
---

# Knowledge Index

Read these summaries first, then open only the concepts relevant to the current task.

## Core knowledge

- [Project context](project.md) - Purpose, players, Ren'Py systems, constraints, and terminology.
- [Decision log](decisions.md) - Durable implementation and documentation choices.

## Playbooks

- [Software development](playbooks/software-development.md) - Safe workflow for Ren'Py code, assets, route state, and screens.
- [Debugging](playbooks/debugging.md) - Evidence-first workflow for parse, asset, runtime, and UI failures.
- [Documentation](playbooks/documentation.md) - How to keep the Spanish public README and agent knowledge accurate.

## Project references

- [Public README](../README.md) - Spanish overview, download link, setup steps, and repository structure.
- [Ren'Py project metadata](../project.json) - PC/Windows packaging settings.
- [Android metadata](../.android.json) - Android package, version, permissions, and build settings.
- [File manifest](../files.txt) - Tracked game files and packaged assets.
- [Known parser error log](../errors.txt) - Last recorded Ren'Py parser error.
- [Known runtime traceback](../traceback.txt) - Last recorded startup image-loading traceback.

## Reading rule

Use the project context for facts, the decision log for settled direction, and the playbooks for workflow. Treat `agentic/` as context for the assistant, not as executable game code.
