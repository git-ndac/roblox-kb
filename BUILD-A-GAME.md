# Build a game: the runbook

*Written 27 Dec 2026. The order of steps and the gates are our recommendation. Every topic is owned by the page linked; this page only says when to read it.*

## Key takeaways
- Nine phases from an empty folder to a live game: Setup, Idea, Toy, Prototype, Slice, Production, Polish, Launch, Live. The game's `DESIGN.md` records which one you're in with its `Stage:` line.
- Every phase ends at a **gate**: a question only the person can answer after playing. The agent asks it and stops.
- An agent may say a feature works, with the steps it ran. It may never say the game is fun, balanced or ready to publish, and it never publishes.
- Start the code from the [starter project](starter/README.md): saving, remotes, purchases, settings, HUD and checks already work and are tested.
- The `make-roblox-game` skill runs this page one phase at a time. How many agents to use in each phase: [workflow by phase](07-agent-workflows/workflow-by-phase.md).

## How to use it
- **Person:** read the phase you're in, make the gate decision, and update `Stage:` in `DESIGN.md` when you move on.
- **Agent:** read only the current phase, open the pages it names (through the `roblox-kb` skill table), make its artifacts, then ask the gate question. If a phase says "loop back", set `Stage:` to that phase only after the person agrees.

**Artifacts in the game repository**

| File | Made in | Holds |
|---|---|---|
| `CLAUDE.md` | Setup | Rules for agents (from `starter/CLAUDE.md`) |
| `DESIGN.md` | Idea | The design, `Stage:` line, decisions, test results |
| `STYLE.md` | Prototype | Art, UI and sound rules |
| `tasks/*.md` | Slice onward | One handoff per task ([template](07-agent-workflows/templates/task-handoff.md)) |
| `TESTED.md` | Every build | Date, what was checked, expected and actual |
| `POLISH.md` | Polish | The [polish checklist](11-testing-and-polish/polish-checklist.md) with results |
| `RELEASE.md` | Launch | Version, date, what changed, what to watch |

**Never claim** (every phase): that the game is fun, balanced, ready or safe to publish; that something was tested when it wasn't; that a Studio change was made without saying what changed.

## Phase 0: Setup
- **Goal:** an empty game repository with the starter, the checks passing, and Studio connected.
- **Read:** [starter README](starter/README.md); [Claude Code workflow](04-engineering-and-tools/claude-code-workflow.md); [connect this knowledge base](07-agent-workflows/using-this-knowledge-base.md).
- **Agent:**
  1. Confirm the current folder is the game repository, **not** this knowledge base.
  2. Ask before copying the starter. Copy only files that don't exist yet. List conflicts and don't overwrite them. Leave out `TESTED.md`, `types/`, `build.rbxl` and `sourcemap.json`.
  3. Run `rokit install`, then `lune run scripts/check`.
  4. Fill in `CLAUDE.md` with the placeholders the person gives.
- **Person:** make two games on the Creator Hub, a dev game and a live one. Connect Studio MCP. Open `build.rbxl` or run `rojo serve`.
- **Gate:** "Checks pass and Studio is connected to the dev place `<name>`. Is that the right place?"
- **Done when:** `lune run scripts/check` passes and the agent can list the Studio window.

## Phase 1: Idea
- **Goal:** one idea, written as a one-page design with its riskiest guess named.
- **Read:** [game concepts](game-concepts.md); [genre selection](02-genres-and-case-studies/genre-selection-guide.md); [solo design process](01-design-and-loops/solo-design-process.md) steps 1–2; [release strategy](08-release-strategy/README.md).
- **Make:** `DESIGN.md` from the [template](01-design-and-loops/one-page-design-doc-template.md), part A only, with `Stage: idea`.
- **Agent:** offers 2–3 candidates with the strongest reason each will fail; fills the template; marks every claim DECIDED, GUESS or UNKNOWN.
- **Gate:** "Which idea do we toy with, and what's the one thing it must make you feel?"
- **Done when:** the core verb, the loop in one line and the riskiest guess are written down.

## Phase 2: Toy
- **Goal:** the core verb, playable, in a throwaway place. No saving, no UI beyond what's needed, no store.
- **Read:** [core and meta loops](01-design-and-loops/core-and-meta-loops.md); [game feel](03-art-and-ui/game-feel-and-vfx.md).
- **Agent:** builds the verb in the starter's structure with grey parts, playtests it through MCP for errors, and reports what it can't judge. Short prompts; the person plays every few minutes.
- **Gate:** "You've played it. Is the verb worth doing 100 times? Continue, change or drop?"
- **Done when:** the person has played it and chosen.
- **Loop back:** "change" stays in Toy (at most 3 tries, our judgement); "drop" returns to Idea.

## Phase 3: Prototype
- **Goal:** the whole core loop, repeatable, with rough numbers and a first look.
- **Read:** [progression and economy](01-design-and-loops/progression-and-economy.md); [world and level design](01-design-and-loops/world-and-level-design.md); [choosing a style](03-art-and-ui/choosing-and-documenting-a-style.md).
- **Make:** `STYLE.md` from the style guide template; numbers in `Config`; `DESIGN.md` part B as needed.
- **Agent:** builds the loop, puts every tunable number in `Config`, writes specs for any pure rule, runs the checks, then a playtest with expected results.
- **Gate:** "Play 10 minutes, and watch 2–3 people play. Did anyone want to keep going?" ([how to run it](01-design-and-loops/solo-design-process.md))
- **Done when:** strangers have played and the person has decided.
- **Loop back:** to Toy if the loop isn't fun; to Idea if the riskiest guess failed.

## Phase 4: Vertical slice
- **Goal:** the first 5–10 minutes at release quality: onboarding, saving, one area finished, sound and UI in style.
- **Read:** [onboarding](01-design-and-loops/onboarding-first-minutes.md); [UI/UX](03-art-and-ui/ui-ux.md); [data persistence](04-engineering-and-tools/data-persistence.md); [networking and security](04-engineering-and-tools/networking-and-security.md); [input and devices](10-game-systems/input-and-devices.md); [audio implementation](10-game-systems/audio-implementation.md).
- **Agent:** works from `tasks/*.md`, one task at a time; checks and the starter's playtest steps after each; adds steps for new remotes and saved fields.
- **Gate:** "Watch 5 new players with the [playtest round](01-design-and-loops/solo-design-process.md). Would strangers replay it?"
- **Done when:** the slice passes the polish checklist's **Must** items for the areas it has.
- **Loop back:** to Prototype if players don't get past the first minutes.

## Phase 5: Production
- **Goal:** the rest of the content and systems the release needs, nothing more.
- **Read:** pages for each system as needed, e.g. [retention and social](01-design-and-loops/retention-and-social.md), [NPCs](10-game-systems/npcs-and-pathfinding.md), [servers](10-game-systems/servers-and-platform-services.md), [monetization](05-monetization-and-growth/pricing-and-ethical-monetization.md), [performance](04-engineering-and-tools/performance-low-end-mobile.md).
- **Agent:** one task at a time; checks every task; reviewer pass on anything touching saving, remotes or purchases ([roles](07-agent-workflows/roles.md)); a 15-minute phone check every week for the person.
- **Gate (weekly):** "Here's what's done and what's left. What do we cut?"
- **Done when:** the release scope in `DESIGN.md` is built and the checks pass.

## Phase 6: Polish
- **Goal:** the [polish checklist](11-testing-and-polish/polish-checklist.md) passes: every Must, and at least 80% of the Should items.
- **Read:** [polish checklist](11-testing-and-polish/polish-checklist.md); [testing and QA](11-testing-and-polish/testing-and-qa.md); [accessibility and localization](10-game-systems/accessibility-and-localization.md).
- **Make:** `POLISH.md`.
- **Agent:** runs the Script and Agent items and writes results; lists the Human and Phone items for the person; fixes fails, Musts first. Runs the regression list.
- **Gate:** "These Human and Phone items are open: <list>. Please check them on a phone."
- **Done when:** `POLISH.md` meets the bar and a bug bash found no blocking bugs.

## Phase 7: Launch
- **Goal:** published, with a soft launch first.
- **Read:** [launch checklist](05-monetization-and-growth/launch-checklist-and-live-ops.md); [discovery and store page](05-monetization-and-growth/discovery-and-store-page.md); [policy and safety](05-monetization-and-growth/policy-and-safety.md); [analytics](05-monetization-and-growth/analytics-and-benchmarks.md).
- **Make:** `RELEASE.md`; real product IDs in `Products`; real sound IDs; funnel steps renamed.
- **Agent:** prepares the checklist items it can (product IDs set, `Config.Debug` off, checks pass, test saving in the dev game with real data stores). **The person publishes.**
- **Gate:** "The launch checklist is ready except: <list>. Do you publish?"
- **Done when:** the person has published and the soft-launch numbers are being collected.

## Phase 8: Live
- **Goal:** keep it healthy and decide each update by its numbers.
- **Read:** [live errors and monitoring](11-testing-and-polish/live-errors-and-monitoring.md); [live ops](05-monetization-and-growth/launch-checklist-and-live-ops.md); [release strategy](08-release-strategy/README.md).
- **Agent:** after each update, summarises Error Report and funnel changes against the previous version; proposes fixes; never changes the live place directly.
- **Gate (each update):** "Here's what changed in the numbers. Keep, change or revert?"
- **Stop rule:** the release strategy page's rule for when to stop updating and start the next game.

## Old Stage values
Design docs written before this page used `toy / loop / slice / small release`. Read `loop` as Prototype and `small release` as Launch.
