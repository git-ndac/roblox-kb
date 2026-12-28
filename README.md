# Roblox game development knowledge base

Research notes on designing, building, and growing Roblox games, aimed at a solo developer working with Claude Code.

**Status:** first full version, researched 25 December 2026. Game concepts and release strategy added 27 December; living maps, colour guidance, reference library, worked brief and lookup skill added 28 December. Build runbook, starter project, game systems, and testing and polish added 27 December 2026.

## Start here
**New game?** Follow [Getting started](GETTING-STARTED.md): make an empty game folder, start Claude there, and paste its one-line prompt.

0. **[Build a game](BUILD-A-GAME.md):** the route from an empty folder to a live game, phase by phase, with the [starter project](starter/README.md) for the code. The `make-roblox-game` skill runs it.
1. **[Game concepts](game-concepts.md):** 24 ideas, ranked and checked against existing games.
2. **[Release strategy](08-release-strategy/README.md):** how many to build, and when to commit to one.
3. **[Genre selection guide](02-genres-and-case-studies/genre-selection-guide.md):** how to choose, and when to stop.
4. **[Solo design process](01-design-and-loops/solo-design-process.md):** prototype, playtest, decide.
5. **[Claude Code workflow](04-engineering-and-tools/claude-code-workflow.md):** connect Claude Code to Studio and catch its mistakes.
6. **[Agent workflows](07-agent-workflows/README.md):** which agents to use, and how many.
7. **[Connect it to your game](07-agent-workflows/using-this-knowledge-base.md):** let Claude Code look things up here while you build.

Worked example: the [storm-chasing brief](01-design-and-loops/examples/storm-chasing-brief.md).

Read [data saving](04-engineering-and-tools/data-persistence.md) and [security](04-engineering-and-tools/networking-and-security.md) before you store progress or sell anything, and the [launch checklist](05-monetization-and-growth/launch-checklist-and-live-ops.md) before you publish.

## What matters most
- **New games reach age-checked players 16+ and trusted friends first.** Under-16s need extra verification, a fee or subscription, and an [evaluation](05-monetization-and-growth/policy-and-safety.md).
- **No feature list makes a hit.** Across 65 games, [no trait separated lasting hits from faded ones](06-analytics-and-success-traits/README.md).
- **The first minutes and return visits count most.** Early exits hurt your place in [Home recommendations](05-monetization-and-growth/discovery-and-store-page.md).
- **Build for cheap Android phones.** They are [most of a typical game's players](04-engineering-and-tools/performance-low-end-mobile.md).
- **Have one agent write code.** Use others for research, review and testing.

## Sections
| Folder | Covers |
|---|---|
| [01-design-and-loops](01-design-and-loops/README.md) | Core loops, progression, economy, onboarding, retention, scoping |
| [02-genres-and-case-studies](02-genres-and-case-studies/README.md) | Genre map, hit-game breakdowns, trends, choosing a genre |
| [03-art-and-ui](03-art-and-ui/README.md) | Art styles, asset pipeline, lighting, colour, living maps, UI, game feel, audio |
| [04-engineering-and-tools](04-engineering-and-tools/README.md) | Architecture, data saving, security, performance, GitHub catalogue |
| [05-monetization-and-growth](05-monetization-and-growth/README.md) | Fees, discovery, analytics, live ops, policy, launch checklist |
| [06-analytics-and-success-traits](06-analytics-and-success-traits/README.md) | Cross-game dataset and the map of success traits |
| [07-agent-workflows](07-agent-workflows/README.md) | Agent roles, how many to run, workflow by phase, templates |
| [08-release-strategy](08-release-strategy/README.md) | Many small games or one full game, with tracker data and a test funnel |
| [09-reference-library](09-reference-library/README.md) | 335 references from real games and samples (UI, art, effects, sound), 25 top-game pages with 128 screenshots, cross-game patterns and build specs |
| [10-game-systems](10-game-systems/README.md) | Input, accessibility and translation, audio wiring, NPCs, teleports and cross-server services |
| [11-testing-and-polish](11-testing-and-polish/README.md) | Test layers, the polish checklist, live errors |
| [starter](starter/README.md) | A Luau project to copy into a new game: saving, checked remotes, purchases, settings, HUD, tests |

## How far to trust it
- Claims first read only in search results were marked "search snippet only" or †. On 27 Dec 2026 all 157 marked claims in topic pages were rechecked: 104 confirmed, 27 corrected, 18 cut and 8 kept (still unreachable, but a decision rests on them, so the mark stays). Results: `scripts/claim-audit-2026-12.csv`. Three marked claims in [08-release-strategy/README.md](08-release-strategy/README.md) were not rechecked. Open the source before relying on any remaining mark.
- Nothing was run in Roblox Studio unless a page says so. The starter project's automatic checks (format, lint, types, 40 unit tests, build) pass; it was playtested in Studio on 27 Dec 2026 (14 of 17 steps pass, 3 need a person; results in [starter/TESTED.md](starter/TESTED.md)). The two `03-art-and-ui/code/` files also ran in Studio. Other code samples, setup steps and agent templates are untested in Studio.
- Fees, policies and tools change often. Check the date on a page, then the live Roblox docs.

See [CONTRIBUTING.md](CONTRIBUTING.md) for sourcing and format rules.
