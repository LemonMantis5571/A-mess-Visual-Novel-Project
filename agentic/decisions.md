---
type: Decision Log
title: A-Mess Decision Log
description: Durable project choices with enough context to avoid reopening settled questions.
---

# Decision Log

Add an entry when a choice materially shapes future code, content, packaging, or documentation. Record the reason and the consequence, not just the implementation detail.

## 2026-07-26 - Use Agentic Lemon thin profile with development and documentation packs

- **Decision:** Keep the generated Agentic Lemon workspace thin and install only the development and documentation playbooks.
- **Context:** A-Mess is a small Ren'Py project with no database, report pipeline, or application service. The thin profile gives agents an entry point, project context, decisions, and focused workflows without adding unrelated empty structures.
- **Consequences:** Future project knowledge belongs in `AGENTS.md` and `agentic/`. Add a different pack only when the project gains a matching workflow. The `.agentic-lemon.json` manifest records the generated workspace format and selected packs.

## 2026-07-26 - Treat Ren'Py source and generated output differently

- **Decision:** Maintain `.rpy` files and assets as the editable source of truth; let Ren'Py regenerate `.rpyc` files and caches.
- **Context:** Ren'Py compiles script source and maintains runtime caches. Hand-editing generated artifacts can hide the real source change and makes local state diverge from a clean checkout.
- **Consequences:** Feature and bug fixes should target files such as `game/script.rpy`, `game/rhythm_game.rpy`, `game/atributes.rpy`, and the relevant assets. Validation must include the Ren'Py lint/compile or launch step that regenerates derived output.

## 2026-07-26 - Use rhythm-chart clears as route progression gates

- **Decision:** Character routes advance through rhythm charts, with a passing chart result required before the next story stage unlocks.
- **Context:** The current design connects each character's music to their emotional disclosure. The guide states that a C grade or better counts as a clear, and the route labels store chart results and unlocks.
- **Consequences:** Changes to chart IDs, grading, `call play_rhythm_song(...)` return values, unlocks, or route stages must be reviewed together. The music room remains both a practice surface and a way to inspect unlocked content.

## 2026-07-26 - Preserve both desktop and touch/mobile interaction

- **Decision:** UI and rhythm-game changes must keep the desktop keyboard path and the existing touch/mobile variants working.
- **Context:** The project is packaged for PC/Windows and Android, and the guide documents keyboard lanes while the Ren'Py screens include small/touch variants.
- **Consequences:** A change that works only with a mouse or keyboard is incomplete when it affects a screen used on Android. Manual verification should cover the relevant input modes when the Ren'Py environment permits it.

## 2026-07-26 - Establish a Frutiger Aero visual system for Chapter 1

- **Decision:** Use a coherent set of generated 1920x1080 Frutiger Aero backgrounds and a matching aqua/seafoam/lemon translucent-panel treatment across the main menu, game menus, music room, status screen, and intro warning.
- **Context:** World I is explicitly Frutiger Aero, but the existing scene aliases pointed at placeholder backgrounds and the menu palette was dark purple. The new assets keep the chapter's glass, water, sky, plants, and optimistic eco-futurist language consistent while leaving room for character sprites and UI overlays.
- **Consequences:** New Chapter 1 backgrounds belong in `game/images/chapter1/` and should retain the 16:9 1920x1080 contract. Future menu changes should preserve the dark-teal text, aqua highlights, lemon hover state, translucent light panels, and desktop/touch readability.

## 2026-07-26 - Keep menu content inside one high-contrast container

- **Decision:** The main-menu title, chapter/version labels, and navigation buttons must share one opaque or near-opaque panel; buttons must not cross the panel/image boundary.
- **Context:** Separately positioning the panel and navigation caused the buttons to straddle bright background water and the pale panel, making the visual hierarchy and text contrast unreliable.
- **Consequences:** Main-menu layout changes should keep the navigation screen inside `main_menu_frame`, use readable dark/light color pairs, and verify the game-menu and mobile variants separately.

## 2026-07-26 - Make rhythm performance legible and narratively consequential

- **Decision:** Rhythm feedback must expose the current combo prominently, animate successful streaks, preserve max-combo history, and use the same Frutiger Aero contrast system as the rest of Chapter 1. Story progression must explain why chart clears open conversations rather than treating them as disconnected minigames.
- **Context:** The original rhythm HUD placed a small combo value in a side panel, only animated it after five hits, and used a legacy purple palette. The route prose named the charts but did not clearly connect them to Lincoln's repeating-world premise or the characters' emotional arcs.
- **Consequences:** Future chart/UI work should keep a persistent animated combo badge, a readable hit/result summary, and explicit story payoff for each route gate. History and guide screens should help players revisit those connections.

## 2026-07-26 - Use CoolMan - Home as the Chapter 1 narrative theme

- **Decision:** `audio/chapter1_home.mp3` is the shared Chapter 1 theme for the main menu and narrative progression, including the intro, guide, travel, route transitions, and ending. Rhythm charts keep their own audio on the `rhythm` channel.
- **Context:** The supplied `CoolMan - Home.mp3` is the chapter's identity track, but using it as a chart would compete with timing feedback and character songs.
- **Consequences:** Narrative labels should resume this theme after a chart returns control to the story. Rhythm-game changes must stop the normal music channel before starting chart audio and must not replace the chart IDs or preview channel.
