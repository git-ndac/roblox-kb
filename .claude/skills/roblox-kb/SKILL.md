---
name: roblox-kb
description: Looks up Roblox game development guidance in this knowledge base. Use when designing, building, balancing, testing, launching or pricing a Roblox game, or when choosing Luau structure, saving, remotes, UI, art, sound, analytics, tools or agents for one. Use it before answering from memory.
---

# Roblox knowledge base lookup

The knowledge base root is `${CLAUDE_SKILL_DIR}/../../..`. Paths below start from that root.

## How to use it
1. Find the row that matches the task. Open one page, two at most.
2. Read its "Key takeaways", then only the section you need.
3. Say which page you used and its checked date. Say what is a guess or untested; nothing here has run in Studio unless the page says so.
4. For fees, policies, limits, versions and API names, confirm in current Roblox docs. The docs win over this knowledge base.
5. If no row fits, search with Grep. If nothing is there, say so. Don't fill the gap from memory without labelling it.

## Which page

### Deciding what to make
| Task | Page |
|---|---|
| Pick or compare ideas | `game-concepts.md` |
| How many games to build, when to stop | `08-release-strategy/README.md` |
| Choose a genre, filter an idea | `02-genres-and-case-studies/genre-selection-guide.md` |
| What each genre needs | `02-genres-and-case-studies/genre-map.md` |
| Genre survival numbers, current trends | `02-genres-and-case-studies/genre-data-2026.md`, `02-genres-and-case-studies/trends-late-2026.md` |
| How specific hits grew or lasted | `02-genres-and-case-studies/case-studies-breakouts.md`, `02-genres-and-case-studies/case-studies-long-lived.md` |
| Which features go with success, and how weak that evidence is | `06-analytics-and-success-traits/01-what-the-numbers-say.md`, `06-analytics-and-success-traits/05-methodology-and-limits.md` |
| Traits that appear together, full trait table, other published studies | `06-analytics-and-success-traits/02-trait-web.md`, `06-analytics-and-success-traits/04-full-trait-table.md`, `06-analytics-and-success-traits/03-published-studies-and-platform-data.md` |

### Designing it
| Task | Page |
|---|---|
| Go from no idea to a tested prototype; run a playtest | `01-design-and-loops/solo-design-process.md` |
| Write the design doc and build brief | `01-design-and-loops/one-page-design-doc-template.md` |
| See a filled brief with numbers (storm chasing) | `01-design-and-loops/examples/storm-chasing-brief.md` |
| Design or fix a core loop | `01-design-and-loops/core-and-meta-loops.md` |
| Prices, upgrades, rebirth, economy | `01-design-and-loops/progression-and-economy.md` |
| Simulate a travel, gather and bank loop | `01-design-and-loops/tools/chase_sim.py` |
| First five minutes | `01-design-and-loops/onboarding-first-minutes.md` |
| Reasons to return, playing with friends | `01-design-and-loops/retention-and-social.md` |
| Map size, layout, greybox | `01-design-and-loops/world-and-level-design.md` |

### Building it
| Task | Page |
|---|---|
| Set up a new game folder and start Claude in it | `GETTING-STARTED.md` |
| Build a whole game, phase by phase | `BUILD-A-GAME.md` (or the `make-roblox-game` skill) |
| Start a new game's code: saving, remotes, purchases, settings, HUD, checks | `starter/README.md` |
| Set up Studio, Rojo and MCP; the game's own CLAUDE.md | `04-engineering-and-tools/claude-code-workflow.md` |
| Which tools to start with; questions for every AI diff | `04-engineering-and-tools/starter-stacks-and-learning-path.md` |
| Script layout, modules, types, yielding | `04-engineering-and-tools/architecture-and-luau.md` |
| Remotes, validation, exploits, vehicles owned by a client | `04-engineering-and-tools/networking-and-security.md` |
| Saving, purchases granted, data versions | `04-engineering-and-tools/data-persistence.md` |
| Frame rate, memory, streaming, cheap Android phones | `04-engineering-and-tools/performance-low-end-mobile.md` |
| Is this library alive and licensed? | `04-engineering-and-tools/github-catalogue.md` |
| Keyboard, gamepad, touch; Input Action System | `10-game-systems/input-and-devices.md` |
| Text size, reduced motion, colour-blind safe; translation | `10-game-systems/accessibility-and-localization.md` |
| Wire up sounds, music and volume settings | `10-game-systems/audio-implementation.md` |
| NPCs that walk, chase or patrol | `10-game-systems/npcs-and-pathfinding.md` |
| Teleports, lobbies, matchmaking, cross-server messages, badges | `10-game-systems/servers-and-platform-services.md` |

### Testing and polish
| Task | Page |
|---|---|
| Unit tests, playtest scripts, multi-client tests, bug bash | `11-testing-and-polish/testing-and-qa.md` |
| Is it polished enough to release? | `11-testing-and-polish/polish-checklist.md` |
| Errors in the live game; what to watch after an update | `11-testing-and-polish/live-errors-and-monitoring.md` |

### Looks, UI and sound
| Task | Page |
|---|---|
| Pick a style, write a style guide | `03-art-and-ui/art-style-catalogue.md`, `03-art-and-ui/choosing-and-documenting-a-style.md` |
| Get models in; AI asset tools; budgets | `03-art-and-ui/asset-pipeline-and-ai-tools.md` |
| Lighting | `03-art-and-ui/lighting-and-atmosphere.md` |
| Colour roles, drawing the eye | `03-art-and-ui/color-and-attention.md` |
| Ambient motion, weather, a world that reacts | `03-art-and-ui/living-maps.md` |
| Phone UI layout and sizes | `03-art-and-ui/ui-ux.md` |
| Feedback, camera, particles | `03-art-and-ui/game-feel-and-vfx.md` |
| Sound and music rights | `03-art-and-ui/audio-and-licensing.md` |
| Build a minimap, vehicle HUD, warning, seat picker, upgrade or results screen | `09-reference-library/ui/ui-specs.md` |
| Build a tornado, lightning, dust, rain, reward, tilting deck, snowball or reeling effect | `09-reference-library/effects/effect-recipes.md` |
| Choose a vehicle chassis; wind, crew seats | `09-reference-library/effects/vehicles-and-physics.md` |
| What top games look like: HUDs, menus, rewards, effects, store images | `09-reference-library/games/patterns.md`, then `09-reference-library/games/<game>.md` |
| How top games use music, warnings and voice | `09-reference-library/sound/soundscape-patterns.md` |
| Examples from real games | Grep the `index.csv` files under `09-reference-library/` (ui, art, effects, sound) for the genre or pattern; the `image` column links a screenshot |

### Launching and running it
| Task | Page |
|---|---|
| Launch steps, updates, rollback | `05-monetization-and-growth/launch-checklist-and-live-ops.md` |
| Age ratings, random items, moderation, IP | `05-monetization-and-growth/policy-and-safety.md` |
| What to sell, fees and payouts | `05-monetization-and-growth/monetization-options-and-payouts.md` |
| Prices and fair selling | `05-monetization-and-growth/pricing-and-ethical-monetization.md` |
| Icon, title, how players find it | `05-monetization-and-growth/discovery-and-store-page.md` |
| Events to log, benchmarks, A/B tests | `05-monetization-and-growth/analytics-and-benchmarks.md` |
| Ads, creators, community | `05-monetization-and-growth/marketing-ads-and-community.md` |

### Working with agents
| Task | Page |
|---|---|
| How many agents, and which roles | `07-agent-workflows/how-many-agents.md`, `07-agent-workflows/roles.md` |
| What to do in each phase | `07-agent-workflows/workflow-by-phase.md` |
| Skills, hooks, worktrees, permissions | `07-agent-workflows/claude-code-mechanics.md` |
| What agents can and can't check in Studio | `07-agent-workflows/roblox-limits.md` |
| Something keeps failing, or costs too much | `07-agent-workflows/failure-modes-and-costs.md` |
| Copyable agents, hooks, handoff, definition of done | `07-agent-workflows/templates/README.md` |
| Connect this knowledge base to a game repository | `07-agent-workflows/using-this-knowledge-base.md` |
