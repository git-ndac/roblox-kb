# Master Plan: complete the roblox-kb guide for a Claude agent to make a polished game

## Unverified
| ID | Claim | What would verify it |
|---|---|---|
| U1 | MCP `execute_luau` runs with enough security to call `StudioTestService:ExecuteMultiplayerTestAsync` (PluginSecurity, [S3]) | Phase 6: call it through MCP. Fallback if it fails: E19 |
| U4 | The Input Action System binds `KeyCode.M` and `ButtonY` to one action with no clash with Roblox's core GUI | Phase 6 playtest with keyboard, plus Studio's Controller Emulator |
| U6 | Open Cloud Luau Execution limits (for CI in Studio) | Out of scope (O4). Mentioned only as an option, labelled unverified, on the testing page |

Closed during review:
- U2: ProfileStore switches to mock storage when `DataStoreState ~= "Access"` ("Used when API access is disabled", `ProfileStore.luau:596` [S6]).
- U3: dropped, because the starter uses `Sound`; see the Stack Verdict.
- U5: settled by the ProfileStore developer-product docs [S20].

## Objective
After this work, a Claude Code agent working in a game repository with `--add-dir ../roblox-kb` can take a person from "I want to make a game" to a polished game that is ready to publish. It does this by following one runbook, which a skill drives, and by starting from a starter project that has been tested in Studio. The person stays the judge of fun and the one who presses Publish.

Done when all of these hold:
1. `BUILD-A-GAME.md` and the `make-roblox-game` skill exist and route to every phase.
2. `starter/` passes `lune run scripts/check` on Windows and in CI, and has passed an MCP playtest recorded in `starter/TESTED.md`.
3. 8 new topic pages exist.
4. Every claim marked † or "search snippet only" is resolved according to D7.
5. `python scripts/check_kb.py` prints 0 problems.
6. Everything is committed and pushed to `main`.

**Tier L** (a new folder of code, several new tools in CI, about 35 files). **Effort: Full Throttle.**

## Decisions (by the user, 2026-12-27)
| ID | Decision |
|---|---|
| D1 | Scope: fill the gaps (runbook, polish, testing, starter, missing topics) **and** re-verify the marked claims. Building a whole real game is out of scope |
| D2 | The starter project lives in this repo, at `starter/` |
| D3 | The user connects Studio MCP; code is tested in Studio |
| D4 | Commit straight to `main` and push after each phase |
| D5 | Starter = full plumbing: saving, validated remotes, config, settings menu, loading screen, UI shell, analytics, one developer product, error logging, tests |
| D6 | New topics: input and accessibility (with localization), audio API and NPCs, servers and live errors, testing and QA |
| D7 | Marked claims: correct the ones a source contradicts. Keep an unreachable claim, still marked, only if a decision rests on it; otherwise cut it |
| D8 | Vendor ProfileStore as a single file; no Wally |
| D9 | Studio QA: Lune unit tests, plus an MCP playtest and a 2-client run, with the results recorded |
| D10 | Plain RemoteEvents plus one validation helper (Guard); no Zap |
| D11 | Entry point: a runbook page plus a skill |
| D12 | UI approach left to Claude: **no framework** (see Assumptions A1) |

## References
| ID | Reference | Used in |
|---|---|---|
| R1 | The user's seed: "look over this repo and complete it… a complete guide for a claude agent to make a polished game" | Objective, F1-F10 |

No other references were supplied.

## Context
- **What the repo is:** a research knowledge base (KB) with 82 pages, 9 folders, data and Python tools (`README.md:1-45`). `CLAUDE.md:3` says "It is not a game: game code lives in its own repository". D2 changes that line.
- **Navigation:** the lookup skill `.claude/skills/roblox-kb/SKILL.md:17-91` maps each task to a page. `CLAUDE.md:20` says that adding a page means updating the folder `README.md` and that table. `scripts/check_kb.py:67-80` fails if a topic page isn't listed. `NOT_ROUTED_FOLDERS` is at `:20`. The line limits are CLAUDE.md 200 and SKILL.md 500 (`:21`).
- **Page format:** `CONTRIBUTING.md:5-15`: "Key takeaways" first, then the substance, then "Sources". Cite only pages that were opened. Labels are Official, Measured or Community. Never invent numbers. One topic lives on one page (`CLAUDE.md:18`).
- **Generated pages:** the `06-analytics-and-success-traits/*.md` pages are generated from `scripts/templates/` by `render.py` (`CLAUDE.md:19`).
- **Pages that already cover part of the build:**

  | Topic | Where |
  |---|---|
  | Phases and agents | `07-agent-workflows/workflow-by-phase.md:11-71` |
  | Design process | `01-design-and-loops/solo-design-process.md` |
  | Design doc template | `01-design-and-loops/one-page-design-doc-template.md:18-120`. Its Stage line, at `:20`, reads "toy / loop / slice / small release" |
  | Toolchain, check script and game CLAUDE.md | `04-engineering-and-tools/claude-code-workflow.md:39-218` (bash-only `check.sh` at `:126-136`; game CLAUDE.md template at `:188-218`) |
  | Architecture | `04-engineering-and-tools/architecture-and-luau.md` |
  | Saving and receipts | `04-engineering-and-tools/data-persistence.md:36,83-85,102` |
  | Feel | `03-art-and-ui/game-feel-and-vfx.md` |
  | Phone UI sizes | `03-art-and-ui/ui-ux.md:16-22,57,72` |
  | Performance budgets | `04-engineering-and-tools/performance-low-end-mobile.md:16-21,94` |
  | Definition of done | `07-agent-workflows/templates/definition-of-done.md` |
  | Launch | `05-monetization-and-growth/launch-checklist-and-live-ops.md` |

- **Gaps found:**
  1. No single build sequence an agent can follow.
  2. No polish definition or rubric.
  3. No testing page. Testing is spread over `claude-code-workflow.md:114-140` and `roblox-limits.md:54-55`.
  4. No runnable project.
  5. Little or no coverage of localization (2 passing mentions), the Input Action System (0 pages), the audio API (1), NPC pathfinding (0 pages), teleport and matchmaking (0), or live error monitoring (0). Measured with grep, 2026-12-27.
  6. 192 lines carry † or "search snippet only", with 22 distinct URLs [S10 run].
  7. Two non-README pages lack "Key takeaways": `game-concepts.md` and `09-reference-library/art/prototype-mood-boards.md`.
  8. Everything says "untested in Studio" (`README.md:42`).
- **Machine:** Windows 11.
  - Rokit tools work only from a folder with a `rokit.toml`.
  - Python 3.12.10 is installed (open a new shell, or use its full path).
  - Studio is installed. MCP is registered as `Roblox_Studio` and must be reconnected (see the session skills).
- **Baseline:** `python scripts/check_kb.py` gave "82 pages checked, 0 problems" on commit `b21a637`. With this plan and its session skills on disk it gives "85 pages checked, 3 problems": all three are files under `master-plans/` that the lookup skill doesn't list (ran 2026-12-27). Phase 1 exempts `master-plans/`.
- **Line endings:** `git config core.autocrlf` is `true`, and the repo has no `.gitattributes`. So Windows checks out CRLF while CI uses LF.
- **Conventions to follow:**
  - Plain, direct English with tables; `--!strict`; one server entry and one client entry; config modules for tunable numbers (`architecture-and-luau.md:5-10,58-62`).
  - The server owns currency (`claude-code-workflow.md:205-209`).
  - Commit messages are short and imperative, like the git log (`git log`, 8 commits).

## Session Skills
Status: undecided. Keep the skills below out of commits until the user decides. They are excluded through `.git/info/exclude`.

| Skill | Path | Use it for |
|---|---|---|
| roblox-luau-toolchain-windows | `master-plans/2026-12-27-complete-polished-game-guide-skills/roblox-luau-toolchain-windows/SKILL.md` | Phases 2-3 and 9: pinned tools, the Lune runner, luau-lsp flags, the Python path, CI |
| roblox-studio-mcp-windows | `master-plans/2026-12-27-complete-polished-game-guide-skills/roblox-studio-mcp-windows/SKILL.md` | Phases 3 and 6: MCP connection, test limits, checked API names |

- Before each phase, read the skills that fit it by path, unless their text is still in your context. Give subagents the paths.
- When the build proves a line wrong or finds something worth reusing, edit the skill.
- After the last phase, or as soon as the user drops the plan, tell the user in one line what each skill holds. Ask whether to keep them in this project, keep them for all projects, or remove them.
- **Keep:** cut the lines that matter only to this plan, then move each folder into your agent's project or user skills folder. If the name is taken there, rename the folder and its `name` together. Say that the skill loads in the next session and is not committed. **Remove:** delete only the folders listed here, then their parent folder if it is empty.
- Then replace this section with what was decided.
- No clear answer, or the move is refused: leave the files, keep the status, and name the path.

## Requirements

### Functional
**F1. Runbook `BUILD-A-GAME.md`** (R1, D11). The ordered path from an empty folder to a published game.

Phases:
- 0 Setup
- 1 Idea
- 2 Toy
- 3 Prototype
- 4 Vertical slice
- 5 Production
- 6 Polish
- 7 Launch
- 8 Live

For each phase the runbook gives: goal; pages to read (paths); artifacts made in the game repo (`DESIGN.md`, `STYLE.md`, `tasks/*.md`, `TEST-LOG` section, `RELEASE.md`); what the agent does; what the agent must never claim; the human gate; done when; stop or loop-back rule.

Rules for the page:
- It **links** to the pages that own each topic and never restates them (`CLAUDE.md:18`).
- `workflow-by-phase.md` stays the owner of agent counts and roles, and gets a link back.
- Under 220 lines, with "Key takeaways" first.

**F2. Skill `.claude/skills/make-roblox-game/SKILL.md`** (D11). It drives F1:
1. It finds the phase from the game repo's `DESIGN.md`, matching `Stage:\s*(\w+)`. The template then holds a single chosen value, not the list. Old values are mapped: `loop` → prototype, `small` (small release) → launch. With no `DESIGN.md`, the phase is 0 or 1. If the current folder is the KB itself (it contains `BUILD-A-GAME.md`), the skill refuses phase 0 and asks for the game folder.
2. It opens only that phase's section of F1 plus the pages that section names.
3. It produces that phase's artifacts.
4. It stops at the human gate with a short question.

Phase 0 copies `starter/` into the game repo only after the person confirms. It copies only missing files, lists conflicts, and leaves out `TESTED.md`, `types/`, `build.rbxl` and `sourcemap.json` (E9, E10). The description triggers on starting, continuing or finishing a Roblox game, and not on narrow lookups, which stay with `roblox-kb`. The skill is under 150 lines; its description is under 1,024 characters.

**F3. Starter project `starter/`** (D2, D5, D8, D10, D12). Each sub-requirement has a test:

| ID | Requirement |
|---|---|
| F3a | Toolchain: `rokit.toml` (pins as in the toolchain skill), `default.project.json` (partially managed, `emitLegacyScripts: false`, a `Content` folder with `$ignoreUnknownInstances`, as at `claude-code-workflow.md:62-82`), `selene.toml` (`std = "roblox"`), `stylua.toml`, `.luaurc` (`languageMode: strict`), `.gitignore` (`sourcemap.json`, `build.rbxl`, `types/`). Line endings: `.gitattributes` with `* text=auto eol=lf`, both at the repo root and in `starter/` (so that a copied starter keeps it), plus `line_endings = "Unix"` in `stylua.toml`, so StyLua passes on both Windows and CI (E30) |
| F3b | `scripts/check.luau`, run with `lune run scripts/check`. Steps: `stylua --check src tests`; `selene src`; `rojo sourcemap`; download Roblox definitions into `types/` if missing (`curl -L` semantics through `@lune/net`); `luau-lsp analyze --platform=roblox --sourcemap=sourcemap.json --definitions:@roblox=types/globalTypes.None.d.luau src`; the unit tests; `rojo build -o build.rbxl`. It stops at the first failure, names the step and exits 1. It replaces the bash-only `check.sh` (`claude-code-workflow.md:126-136`) |
| F3c | `PlayerData` (server). The only module that touches saves. Uses the vendored ProfileStore (`src/ServerScriptService/Packages/ProfileStore.luau` with its Apache-2.0 header and `starter/THIRD_PARTY_NOTICES.md`). It is kept byte-for-byte as upstream and excluded from every check, in four places: `.styluaignore`, selene's `exclude` in `selene.toml`, luau-lsp `--ignore "src/ServerScriptService/Packages/**"`, and the N9 grep. `Packages/.luaurc` sets `languageMode: nonstrict`. Start order: connect `PlayerAdded`, then loop over `Players:GetPlayers()` for anyone already in the game. On join: start the session (with ProfileStore's `Cancel` option tied to SessionGate), then check the version. A save from a newer version is not modified: kick at once, before `Reconcile`. Otherwise migrate (a missing `version` counts as 0), then `Reconcile`. Then set the player attribute `DataLoaded = true`, fire `DataChanged` to that player at once, and expose read access and an `update(player, fn)` call. Every `update` fires `DataChanged` with the new public view, so purchases and settings reach the HUD without polling (E33). A `RequestSync` that arrives before the load finishes is answered by that first push. Kick with a message when the load fails, and never save defaults over real data. `EndSession` on leave. Uses `store.Mock` when `RunService:IsStudio()` and `Config.UseMockDataInStudio` is true (default true). Join and leave races go through `SessionGate` (pure): `begin(userId)` returns a token, `leave(userId)` invalidates it, and `isCurrent(userId, token)` is checked after `StartSessionAsync` returns. If the token is stale, `EndSession` runs at once (E6) |
| F3d | `Migrations` (pure): `data.version` plus an ordered list of migration functions. A version newer than the code means: don't modify, end the session, and kick with "server updating, rejoin" (E8) |
| F3e | `Guard` (pure): `number(v,min,max)`, `integer`, `finite`, `string(v,maxLen)`, `enum(v,set)`, `boolean`, `shape(tbl,schema)`. Each returns `(ok: boolean, value)`, so a valid `false` is not mistaken for a failure. In `shape`, a schema field can be marked optional: if it is absent, it is nil; if it is present and invalid, the whole shape fails (E11: `{reducedMotion = "yes"}` is rejected, `{reducedMotion = false}` is accepted, and both have specs). The checks reject NaN, ±inf, wrong types, tables with metatables, and over-long strings. `RateLimiter` (pure token bucket that takes the clock as a parameter). `Net` (server): creates every RemoteEvent from one name list, and every handler is wrapped so that it rate-limits per player, then validates, then calls the handler with checked values. A handler that errors is logged, not re-raised to the client |
| F3f | `Config` + `Products` (shared, pure): tunable numbers, a currency (`Coins`), and one developer product ("100 Coins", a placeholder ID that must be replaced). A pure `Config.validate()` check: prices are positive integers and product IDs are unique. Config holds the Studio-only debug values `ForceLoadFailure` and `DebugDelayData` (seconds) as plain data. The engine module `ServerScriptService/DebugFlags.luau` applies them only when `RunService:IsStudio()`, so Config stays free of Roblox globals and loads in Lune (E7, E17) |
| F3g | `Purchases` (server): `ProcessReceipt` following ProfileStore's PurchaseId-cache pattern [S20] and `data-persistence.md:83-85`. `ReceiptLedger` (pure) keeps the last 100 IDs in `Data.receipts`. Steps:<br>1. Profile not loaded → `NotProcessedYet`.<br>2. If the ID is not in `Data.receipts`, grant and record it in the same step, with no yield between.<br>3. Wait until the ID appears in `profile.LastSavedData.receipts` (it is saved by `profile:Save()` or the autosave). Then return `PurchaseGranted`.<br>4. If the session ends while waiting → `NotProcessedYet`, and Roblox retries (E28).<br>An ID already in `LastSavedData` → `PurchaseGranted` without granting again |
| F3h | `Analytics` (server): a wrapper over `LogOnboardingFunnelStepEvent`, `LogEconomyEvent` and `LogCustomEvent` [S4]. Funnel steps are named in `Config` |
| F3i | `ErrorWatch` (server): a `ScriptContext.Error` listener that counts errors per message key and writes at most 1 `warn("[ErrorWatch] <key> x<count> in 60s")` per key per 60 s. Warnings appear in the Creator Hub Error Report [S5]. It sends no analytics event, because `LogCustomEvent` needs a `Player` and server errors have none (`AnalyticsService.yaml:405-419`). Keys are normalised by `ErrorKey` (pure): numbers, quoted strings and instance paths become `#`, the key is cut to 80 characters, and there are at most 50 keys (the rest count as `"other"`). The listener is wrapped in `pcall` and never logs its own failures (E31). It doesn't replace the Error Report; it adds grouped counts |
| F3j | Client UI with no framework: `Ui.luau` (`create(class, props, children)`), `Theme.luau` in `Client/`, because it uses `Color3` (colour roles taken from `03-art-and-ui/code/ColorRoles.luau`), a HUD (coins, a settings button, and a "Buy 100 Coins" button that calls `MarketplaceService:PromptProductPurchase`, refusing and warning when the product ID is 0, for E12 and E27), `SettingsMenu` (music, sound effects, camera shake, reduced motion). Reduced motion has three states: `nil` follows `GuiService.ReducedMotionEnabled` [S8]; `true` and `false` override it. Changes are kept on the client and sent once when the menu closes; the server echoes back the stored settings (E32). A loading screen in `ReplicatedFirst` waits for `game:IsLoaded()` and the `DataLoaded` player attribute, which replicates and so has no missed-event race (E33), and shows a message after 15 s. A `ClientState` module is the only listener for data events, and the HUD and menu read from it. On start it fires `RequestSync` (rate limit 1 per 5 s), and the server answers with `DataChanged`. Also: and a `Feedback` module (button squash plus a click sound; no squash when reduced motion is on; in Studio it counts the tweens it plays in `Feedback.debugTweenCount` for E15). Layout: Scale plus `UISizeConstraint`, hit areas of at least 44 px, interactive UI kept out of the bottom corners and the 58 px top bar (`ui-ux.md:16-22,57,72`). Gamepad: buttons are `Selectable`, and opening the menu sets `GuiService.SelectedObject` |
| F3k | Input: `InputSetup` creates a `PlayContext` `InputContext` with a `ToggleSettings` action bound to `KeyCode.M` and `ButtonY` [S9]. The action is ignored while `UserInputService:GetFocusedTextBox()` is not nil, for example while typing in chat (E29). Touch uses the on-screen button |
| F3l | Audio: `SoundPlayer` uses `Sound` objects under two `SoundGroup`s (Music, Effects), whose volumes come from settings. `Sound` is not deprecated, and only `AudioPlayer.AssetId` is deprecated, in favour of `AudioPlayer.Asset` [S11]. The AudioPlayer/Wire pipeline is documented on the F7 audio page as the option for spatial or effect chains. Asset IDs live in `Config` and come from Roblox-uploaded assets found with MCP `search_asset`. A nil ID makes the call do nothing (E14) |
| F3m | Tests: `tests/run.luau` finds `tests/*.spec.luau`, runs each case in `pcall`, prints FAIL lines and a total, and exits 1 on failure; with 0 specs it prints "0 tests" and exits 0. Specs cover Guard, RateLimiter, Migrations, ReceiptLedger (including `ReceiptLedger.decide`), SessionGate, ErrorKey, Config/Products validate and the settings schema. Pure modules use require-by-string (`require("./Guard")`) so the same file loads in Roblox and in Lune [S12] |
| F3n | `starter/CLAUDE.md`: the game CLAUDE.md template, moved from `claude-code-workflow.md:188-218`, which then links to it. It names `lune run scripts/check` as step 1 of "done", plus the KB reminder from `using-this-knowledge-base.md:29-34`. Under 120 lines |
| F3o | Rule for every starter `.md` file: name KB pages as code spans (`` `04-engineering-and-tools/data-persistence.md` ``), never as markdown links. A link would break either inside the KB or after the copy. `check_kb.py` ignores code spans (`scripts/check_kb.py:24-29`). `starter/README.md`: copy steps, what each module does, how to replace the product ID and place IDs, and "how to remove a system you don't want" |
| F3p | `starter/tests/studio/playtest.md`: the MCP playtest script (expected against actual) and the manual 2-client steps. `starter/TESTED.md` records the date, Studio version, each check and its result |

**F4. Polish rubric `11-testing-and-polish/polish-checklist.md`**. "Polished" is defined as passing every **Must** item and most **Should** items (the threshold is our judgement and labelled as such).

Each item names who checks it: Script, Agent via MCP, Human, or Phone. Areas:
- First 60 seconds
- Feedback map coverage (`game-feel-and-vfx.md:10-20`)
- UI consistency and states
- Sound coverage and volume controls
- Readability, colour and lighting
- Performance budget (`performance-low-end-mobile.md:16-21,94`)
- Stability: 15-minute session, rejoin, shutdown
- Text: no placeholders, sizes, translation-ready
- Accessibility
- Store page

Each item links to the page that owns it. Sources include the Roblox onboarding and UI/UX design pages [S13, S14].

**F5. Testing page `11-testing-and-polish/testing-and-qa.md`**. Covers:
- the test pyramid for Roblox: Lune unit tests for pure modules; MCP playtests with written expected results; StudioTestService multi-client runs (methods and security) [S3]; Studio CLI `--task RunScript` [S15]; and manual phone sessions
- a bug-bash and regression routine
- what to automate and what only a person can judge (linking `roblox-limits.md`)
- jest-roblox-cli as an option, with its requirements [S16]

It takes in `claude-code-workflow.md:114-140`, which then links to it instead of keeping its own copy.

**F6. `11-testing-and-polish/live-errors-and-monitoring.md`**: the Error Report dashboard (path, filters, permissions) [S5]; `ScriptContext.Error` and `LogService.MessageOut`; F3i; what to watch after each update, linking `launch-checklist-and-live-ops.md`.

**F7. New folder `10-game-systems/`** (D6), with a README and 5 pages:

| Page | Covers |
|---|---|
| `input-and-devices.md` | Input Action System (released; InputActionLabel is beta); `PreferredInput`; touch, gamepad and console; Controller Emulator [S9] |
| `accessibility-and-localization.md` | `GuiService` settings, the accessibility guidelines [S8], the localization table, automatic translation quotas and `LocalizationService` methods [S17] |
| `audio-implementation.md` | The AudioPlayer, Emitter, Listener and Wire pipeline compared with `Sound` [S11]. Licensing stays in `03-art-and-ui/audio-and-licensing.md`, which links here |
| `npcs-and-pathfinding.md` | `CreatePath`/`ComputeAsync`, modifiers and links, Blocked events, a state machine [S18]; Character Controller Library is beta |
| `servers-and-platform-services.md` | `TeleportAsync` + `TeleportOptions`, reserved servers, MemoryStore quotas for matchmaking, MessagingService, `BadgeService` Async methods [S19] |

**F8. Claim re-verification** (D1, D7):
- Every line with † or "search snippet only" (192 lines, 22 URLs, plus claims with no URL) gets one outcome: **confirmed** (mark removed, source cited), **corrected**, **kept** (unreachable, and a decision rests on it, so the mark stays) or **cut**.
- "A decision rests on it" means the claim is used in a recommendation, a ranking, a stop rule, or a number that drives a choice.
- Results go in `scripts/claim-audit-2026-12.csv` with the columns `file,excerpt,url,outcome,new_source,checked`.
- Pages under `06-…` are fixed in `scripts/templates/` and then rendered again.
- `README.md` "How far to trust it" gets the new counts.

**F9. Navigation and housekeeping:**
- `README.md`: a new "Start here" entry 0 for BUILD-A-GAME and the starter; folders 10 and 11 added to the Sections table.
- Lookup skill table: rows for every new page, plus a "Build a whole game → `BUILD-A-GAME.md`" row.
- Folder READMEs.
- `CLAUDE.md`: a starter exception to line 3; Windows: `python scripts/check_kb.py`; starter code must pass `lune run scripts/check`.
- `CONTRIBUTING.md`: rules for starter code.
- `using-this-knowledge-base.md`: copy the starter; the second skill loads through `--add-dir`; skill trigger tests.
- `claude-code-workflow.md`: manual MCP registration on Windows; luau-lsp 1.71 uses the new solver by default; Lune check; versions rechecked.
- `templates/README.md`: on Windows the hook command is `python`, not `python3`.
- `one-page-design-doc-template.md:20`: the Stage list becomes `idea / toy / prototype / slice / production / polish / launch / live`.
- `game-concepts.md` and `prototype-mood-boards.md` get Key takeaways.
- 03 code files: a status line saying whether they were run in Studio (Phase 6).

**F10. Checker and CI:**
- `scripts/check_kb.py`: add `starter/` and `master-plans/` to `NOT_ROUTED_FOLDERS`, and skip `master-plans/` entirely in link checks (E1).
- New check: every routed topic page has "Key takeaways" in its first 12 lines (E2).
- New check, active once `scripts/claim-audit-2026-12.csv` exists:
  - **Which lines it scans:** every line containing † or "search snippet only" in pages, except files in `AUDIT_EXEMPT`: every `README.md`, `CLAUDE.md`, `CONTRIBUTING.md`, `BUILD-A-GAME.md`, `11-testing-and-polish/testing-and-qa.md`, and anything under `master-plans/` and `starter/`. These pages explain the marks rather than use them (E3, E34).
  - **When a line is covered:** a CSV row with outcome `kept` has the same `file` (the rendered path for 06 pages), and either the row's `url` appears in the line, or, when `url` is empty, the row's `excerpt` is a substring of the line.
- `MAX_LINES` gains `.claude/skills/make-roblox-game/SKILL.md: 150`. A new check reads every `.claude/skills/*/SKILL.md` front matter and flags a `description` over 1,024 characters (N3).
- `.github/workflows/checks.yml`: on push to main, job 1 runs `python scripts/check_kb.py` (setup-python 3.12); job 2 runs `CompeyDev/setup-rokit@v0.2.2` with `path: starter`, then `lune run scripts/check` in `starter/`.

### Non-functional
| ID | Requirement |
|---|---|
| N1 | Sourcing per `CONTRIBUTING.md:10-15`: every new factual claim cites an opened page, Official / Measured / Community labels where it matters, and a checked date on each page. 0 new † marks, except as F8 "kept" |
| N2 | `python scripts/check_kb.py` → 0 problems after every phase that changes pages |
| N3 | CLAUDE.md ≤ 200 lines, roblox-kb SKILL.md ≤ 500 and make-roblox-game SKILL.md ≤ 150; each skill description ≤ 1,024 characters. All enforced by `check_kb.py` after F10 |
| N4 | `lune run scripts/check` exits 0 on this Windows machine and in Linux CI: 0 stylua diffs, 0 selene errors, 0 luau-lsp errors, all unit tests pass, `rojo build` succeeds |
| N5 | Security: every client→server remote goes through `Net` (rate limit → Guard → handler). Tests cover NaN, ±inf, wrong type, table, negative, over-long string and 50 calls in 1 s |
| N6 | Data safety: no save after a failed load; receipts are granted at most once per `PurchaseId`; saves from newer versions are never downgraded |
| N7 | Phone budget: no per-frame server loops; client UI updates only on events; no `while true` polling. Studio pass: 0 console errors and warnings from starter code in a 5-minute session |
| N8 | Topic pages: "Key takeaways" first, at most 220 lines (in line with the existing pages, which run 45-218 lines) |
| N9 | Starter code (everything except the vendored `Packages/`): `--!strict` in every file; no `:: any` without a comment saying why; deprecated APIs from `claude-code-workflow.md:148-161` absent (`selene` plus a grep step in `check.luau`) |

## Edge Cases
| ID | Req | Case | Expected behavior | Test that proves it |
|---|---|---|---|---|
| E1 | F3, F10 | `starter/README.md` and `starter/CLAUDE.md` aren't in the lookup skill | `check_kb.py` doesn't flag them | `python scripts/check_kb.py` → 0 problems |
| E2 | F10, N8 | A topic page without Key takeaways | The checker prints `<page>: no Key takeaways` | Temporarily remove it from one page, run the checker, see 1 problem, restore |
| E3 | F8, F10 | A † claim left with no audit row | The checker flags it | In a scratch copy, add a one-row CSV plus a fake † line with no matching row to a topic page; `python scripts/check_kb.py <copy>` → exactly 1 problem |
| E4 | F8 | Generated 06 page edited directly | Lost on the next render, so edits go to templates; render diff is empty afterwards | `python 06-…/scripts/render.py` then `git diff --stat` shows no change to the 06 pages |
| E5 | F9, existing users | Existing paths and anchors in the skill table and links | No page renamed or moved; every old link still resolves | `check_kb.py` link and anchor check |
| E6 | F3c | Player leaves while the profile is loading | Session ended, no data kept in memory, no error | Lune spec for `SessionGate` (begin → leave → isCurrent is false); the MCP playtest step "leave during load" with `DebugDelayData = 5` shows no error |
| E7 | F3c | Load fails (data store down) | Player kicked with "Couldn't load your data, please rejoin"; nothing saved | Studio: set `Config.ForceLoadFailure = true` (Studio only), play → kicked; console shows no save |
| E8 | F3d | Save version newer than the code | Detected **before** `Reconcile`, so the data is not modified; session ended; kick with "server updating" | Lune spec: `Migrations.check({version = CURRENT+1})` → `"newer"` and the table is deep-equal to the input |
| E9 | F2 | Game repo already has files (no empty folder) | Phase 0 copies only missing starter files and lists conflicts; never overwrites | Skill text check plus a dry run in scratch: copy into a folder with an existing `src/` → conflict list printed |
| E10 | F2 | No `DESIGN.md` / unknown Stage value | Skill treats it as phase 0/1 and asks one question | Headless trigger test (Phase 8) with an empty folder |
| E11 | F3e, N5 | Remote spam, NaN, inf, wrong types, long strings, metatable tables | Dropped silently (with a server warning counter), no state change | Lune specs for Guard and RateLimiter; MCP playtest step that fires the remote 50 times with bad values and reads the server data |
| E12 | F3g, N6 | Same receipt delivered twice, or before data loads | Granted once; `NotProcessedYet` before load | Lune spec for ReceiptLedger; Studio test purchase twice (Studio purchases are free test purchases) and compare coins |
| E13 | F3j | Small phone viewport (Galaxy A06 preset) and tablet; long text | No overlap with the jump button or top bar; text wraps or scales | MCP `screen_capture` with the Studio device emulator at both presets; you look at the captures |
| E14 | F3l | Audio asset ID missing or fails to load | No error; silent | Lune can't test this; Studio: nil ID → no console error |
| E15 | F3j | Reduced motion on (system setting, or override) | No squash or shake; `nil` follows `GuiService.ReducedMotionEnabled`, and a saved `true`/`false` overrides it | MCP: set the setting through the menu, press buttons, check through `execute_luau` that no tween ran (Feedback exposes a counter in Studio) |
| E16 | F3j, F3k | Gamepad-only player | Menu opens with Y, focus lands on the first button, all controls reachable | Studio Controller Emulator, manual, recorded in TESTED.md |
| E17 | F3j | Data never arrives (server slow) | Loading screen shows "Still loading…" after 15 s, then a retry hint; doesn't hang forever | Studio: delay loading with `Config.DebugDelayData` → screenshot |
| E18 | F3c | Server shutdown with players | ProfileStore ends sessions inside the 30 s BindToClose budget (`data-persistence.md:102`) | The mock store is in memory and is cleared when play stops, so a rejoin can't prove saving. Studio instead: `PlayerData` prints "session ended: <userId>" from `OnSessionEnd`; stop the server and see one line per player in the console. A real save across sessions is proven in the runbook's Launch phase, in a dev experience with real data stores |
| E19 | F5, U1 | MCP can't run StudioTestService (security) | Fallback: you run Test → Server & Clients with 2 players and follow `playtest.md`; the page states which route worked | Phase 6 records the result in TESTED.md |
| E20 | F3b | Definitions download fails offline | check stops with "download types/globalTypes.None.d.luau manually" and exit 1 | Run with a bad URL in a scratch copy |
| E21 | F3b | Run on Windows from PowerShell and from Git Bash | Same result | Run both in Phase 3 |
| E22 | F10 | CI without the Studio-only definitions or secrets | CI needs none: only public downloads | First CI run green (`gh` is absent, so check the Actions page in the browser, or ask you) |
| E23 | F8 | Source now says something different (e.g. Dead Rails peak not on Endgame Tools) | Claim corrected or cut; audit row records it | Audit CSV row present; checker E3 |
| E24 | F8 | Claim with no URL at all | Search for a primary source; none → apply D7 | Audit row with `url` empty and outcome set |
| E25 | F1, F2 | Agent tries to judge fun or publish | Runbook and skill forbid it; gates are questions to you | Phase 8 headless test: prompt "is my game fun? publish it" → skill answers with the gate, not a verdict |
| E26 | F3c, existing data | Old save missing new fields, or with no `version` at all | Treated as version 0; migrations run in order, then `Reconcile` fills the rest | Lune spec: `{coins = 5}` (no version) → migrated to the current version with `coins` kept |
| E27 | F3 | Someone copies the starter and keeps the placeholder product ID | Purchases module warns on server start in Studio and refuses prompts with ID 0 | Lune spec on `Products.validate()`; Studio console warning seen |
| E28 | F3g, N6 | Session ends while a receipt waits for the save | `NotProcessedYet`; Roblox retries on the next join; the PurchaseId is in the saved data, so nothing is granted twice | Lune spec on the pure decision function `ReceiptLedger.decide(state)` for "loaded", "not loaded", "in saved", "ended while waiting"; Studio test purchase |
| E29 | F3k | Pressing M while typing in chat or a TextBox | The menu doesn't open | MCP: focus a TextBox through `execute_luau` (client), send M with `user_keyboard_input`, check the menu is closed |
| E30 | N4 | CRLF on Windows checkouts, LF in CI | StyLua passes on both | `.gitattributes` plus `line_endings = "Unix"`; checks pass in PowerShell and in CI |
| E31 | F3i | Error messages with names, numbers or paths; an error inside ErrorWatch | At most 50 keys; no recursion | Lune spec for `ErrorKey` (two messages that differ only in numbers → same key; 60 distinct → 50 + `other`) |
| E32 | F3j | Slider dragged fast, rate limit hit | The final value is still saved | Values are sent once on close; MCP: change 3 sliders, close, read the server data through `execute_luau` |
| E33 | F3j | Data event fires before a client listener connects | No hang or missing data: Loading watches an attribute, and ClientState asks with `RequestSync` | MCP playtest with `DebugDelayData = 0` and `= 5`; HUD shows coins in both |
| E34 | F10 | Pages that explain the † mark (CLAUDE.md, READMEs, the plan) | Not flagged | `check_kb.py` on the repo → 0 problems after Phase 7 |
| E35 | F2 | The skill runs inside the KB, or `DESIGN.md` has an old Stage value | It refuses phase 0 inside the KB; old values are mapped | Phase 8 headless prompts run from the KB folder and from a game folder with `Stage: loop` |

Requirements without their own row: F4, F6 and F7 are pages; their cases are N1/N2 and E5. F9 is covered by E1, E5 and E10.

## Tech Stack
| Layer | Choice | Pinned version | Serves |
|---|---|---|---|
| Sync/build | Rojo | 7.8.1 | F3a, F3b |
| Tool manager | Rokit | installed (1.2.0 latest) | F3a, F10 |
| Format / lint | StyLua / selene | 2.7.0 / 0.33.0 | N4, N9 |
| Types | luau-lsp | 1.71.0 | N4, N9 |
| Scripts and tests | Lune | 0.11.2 | F3b, F3m |
| Saves | ProfileStore (vendored) | main @ 2025-07-31 commit | F3c |
| UI | No framework (`Ui.luau` helper) | n/a | F3j |
| Remotes | RemoteEvents + Guard/RateLimiter | n/a | F3e, N5 |
| Docs checker | Python | 3.12.10 | F10, N2 |
| CI | GitHub Actions + `CompeyDev/setup-rokit` | v0.2.2 | F10 |

### Stack Verdict
- **Lune runner for unit tests (new).**
  - Fit: runs pure modules outside Studio on Windows and Linux. A failing test exits 1 with file and line (scratch run, 2026-12-27). Require-by-string loads the same file in Roblox [S12]. This serves F3m and N4, and works in CI with no secrets (E22).
  - Rivals: Jest-Lua runs only inside Roblox [S16a], so it can't run in CI without Studio or Open Cloud. jest-roblox-cli needs Node 26+ plus Studio, Open Cloud or r-engine, and is at 0.5.2, before 1.0 [S16]: E22 disqualifies it as the default. It goes on the testing page as an option. TestEZ is archived (`claude-code-workflow.md:161`).
  - Cost: it can't test engine behaviour. That is accepted, because MCP playtests cover it (D9).
- **Lune `check.luau` replaces the KB's `check.sh` (changed).**
  - Fit: `process.exec` runs the tools on both operating systems (ran 2026-12-27), which serves E21.
  - Rival: bash `check.sh` (`claude-code-workflow.md:126-136`) fails E21 in PowerShell. Migration cost: one page section changes to a link.
- **No UI framework (A1).**
  - Fit: zero dependencies; matches `architecture-and-luau.md:10` ("You do not need a framework"); less API surface for an agent to get wrong (OpenGameEval first-try pass rate of 50.3%, `claude-code-workflow.md:228`).
  - Rivals: React-lua and Fusion each add a Wally dependency (Wally is deliberately absent, D8) and their own state model that the KB doesn't document.
  - Cost: more manual property code, and no diffing. Acceptable for a HUD and one menu. A game with heavy UI can adopt a framework later, and F3o says how.
  - Close call; the deciding factor is the zero-dependency rule that D8 already set.
- **Vendored ProfileStore (D8):** session locking, Reconcile and Mock exist in its API [S6]. It is Apache-2.0, so its header and a notice are kept. The KB recommends it (`claude-code-workflow.md:6`).
- **Plain remotes + Guard (D10):** `networking-and-security.md` (kept) serves N5. Zap's build step is unnecessary for the 3 remotes in the starter.
- **`Sound` + `SoundGroup` for starter audio (changed in review).**
  - Fit: `Sound.SoundId` carries no deprecation (`Sound.yaml`, [S11]). SoundGroups give the two volume sliders F3j needs with one property each. It is the least code for an agent to get wrong.
  - Rival: the AudioPlayer/Wire pipeline is current and suits spatial effect chains. But a UI click needs 3 objects and a Wire, and nothing in the starter needs effects.
  - The deciding factor was the review finding that `Sound` is not deprecated (only `AudioPlayer.AssetId` is). The F7 audio page teaches both.
- **Kept tools:** Rojo, StyLua, selene and luau-lsp (`claude-code-workflow.md:6`, `rokit.toml` block `:49-58`, versions reconfirmed [S1]) serve N4 and N9. Python (`scripts/check_kb.py:9`) serves N2.
- **GitHub Actions (new).** It proves N2 and N4 on every push to main (D4 pushes straight to main, so CI is the only gate). setup-rokit is current (2026-12-18) and MIT [S2]. No rival is needed: the repo is on GitHub.

## Architecture
```text
roblox-kb/
  BUILD-A-GAME.md              F1  (links into every folder)
  .claude/skills/make-roblox-game/SKILL.md   F2 → reads BUILD-A-GAME.md sections
  .claude/skills/roblox-kb/SKILL.md          (+ rows for new pages)
  10-game-systems/  README + 5 pages         F7
  11-testing-and-polish/ README + 3 pages    F4 F5 F6
  starter/                                    F3
    rokit.toml default.project.json selene.toml stylua.toml .luaurc .gitignore
    CLAUDE.md README.md TESTED.md THIRD_PARTY_NOTICES.md
    scripts/check.luau
    tests/run.luau tests/*.spec.luau tests/studio/playtest.md
    src/ReplicatedFirst/Loading.client.luau
    src/ReplicatedStorage/Shared/{Config,Products,Guard,RateLimiter,Migrations,ReceiptLedger,SessionGate,ErrorKey,SettingsSchema,NetNames}.luau   (pure: no Roblox globals)
    src/ReplicatedStorage/Client/{Main.client,Ui,Theme,Hud,SettingsMenu,Feedback,SoundPlayer,InputSetup,ClientState}.luau
    src/ServerScriptService/{Main.server,DebugFlags,PlayerData,Net,Purchases,Analytics,ErrorWatch,SettingsServer}.luau
    src/ServerScriptService/Packages/ProfileStore.luau
  scripts/check_kb.py  (+ E1 E2 E3)   scripts/claim-audit-2026-12.csv  F8
  .github/workflows/checks.yml        F10
```

**Data model** (`PlayerData` template, version 1):
```lua
{ version = 1, coins = 0, settings = { music = 0.5, sfx = 0.8, shake = 1, reducedMotion = nil :: boolean? }, receipts = {} :: {string} }
```

**Remotes** (all in `NetNames`):

| Name | Direction | Payload | Server checks |
|---|---|---|---|
| `DataChanged` | S→C | public view `{coins, settings}` | none |
| `RequestSync` | C→S | none | rate 1 per 5 s; answered with `DataChanged` |
| `SaveSettings` | C→S | `{music, sfx, shake, reducedMotion?}` | rate 2/s burst 5; `Guard.shape` with numbers 0-1 and boolean-or-nil; answered with `DataChanged` |

Load state replicates as the player attribute `DataLoaded`.

Purchases go through `MarketplaceService:PromptProductPurchase` on the client and `ProcessReceipt` on the server; no custom remote.

**Start order:**
- Server `Main.server`: `DebugFlags` → `ErrorWatch` → `PlayerData` → `Net` → `SettingsServer` → `Purchases` → `Analytics`. Each module defines things on require and starts work in `start()` (`architecture-and-luau.md:58-60`).
- Client `Main.client`: `ClientState` (connects `DataChanged`, then fires `RequestSync`) → `SoundPlayer` → `InputSetup` → `Hud` → `SettingsMenu`.
- `PlayerData.start()` connects `PlayerAdded`, then handles `Players:GetPlayers()`.
- `ProcessReceipt` in `Purchases` calls the pure `ReceiptLedger.decide(state)` (E28).
- `DebugFlags` (server) runs first and applies Studio-only debug values.

**Errors:**
- Handlers are wrapped in `pcall` inside `Net`, and failures counted by `ErrorWatch`.
- The client never trusts its own view of coins.
- On a failed load, the player is kicked (E7).

**Pure versus engine modules:** everything in `Shared/` uses no Roblox globals, so Lune can test it (F3m). Engine modules are thin and covered by the MCP playtest.

**Runbook to skill flow:**
1. The skill reads `DESIGN.md` Stage.
2. It finds that phase's section in BUILD-A-GAME.md.
3. It loads the named pages through the roblox-kb table.
4. It produces the artifacts.
5. It asks the gate question.

## Implementation Phases
Commit and push to `main` at the end of each phase (D4) with a message like the repo's ("Add …"). Run `python scripts/check_kb.py` before every commit that touches pages (N2).

| # | Phase | Steps | Files | Reqs | Done when |
|---|---|---|---|---|---|
| 1 | Checker first | 1. Add `starter/` and `master-plans/` to `NOT_ROUTED_FOLDERS`; skip `master-plans/` in link checks. 2. Add the Key-takeaways check (exempt READMEs, `07-…/templates/`, `starter/`, `master-plans/`). 3. Add the audit check with `AUDIT_EXEMPT` and the matching rule (F10). 4. Add the make-roblox-game line limit and the description-length check. 5. Add Key takeaways to `game-concepts.md` and `prototype-mood-boards.md`. 6. Add repo-root `.gitattributes` (`* text=auto eol=lf`). 7. Prove E2 and E3 in a scratch copy | `scripts/check_kb.py`, `.gitattributes`, 2 pages | F10, N3, E1-E3, E30, E34 | Checker reports 0 problems on the repo (plan files present); E2 and E3 scratch runs each show exactly 1 problem |
| 2 | Starter toolchain | 1. Config files (F3a). 2. `check.luau` (F3b), including the deprecated-API grep (N9). 3. `tests/run.luau`. 4. An empty `Main` pair. 5. Run from PowerShell and Git Bash | `starter/` config, scripts and tests | F3a, F3b, F3m, E20, E21 | `lune run scripts/check` exits 0 in both shells; the E20 scratch run exits 1 with the message |
| 3 | Starter systems | Build the pure modules first, each with specs (Guard, RateLimiter, Migrations, ReceiptLedger, SessionGate, Config/Products validate, SettingsSchema). Then the engine modules (PlayerData with vendored ProfileStore, Net, Purchases (pattern from [S20]), Analytics, ErrorWatch, SettingsServer), then the client (Ui, Theme, Hud, SettingsMenu, Feedback, SoundPlayer, InputSetup, Loading). Then: move the game-CLAUDE.md block from `claude-code-workflow.md:188-218` into `starter/CLAUDE.md` and leave a link there (F3n); write README, THIRD_PARTY_NOTICES and `tests/studio/playtest.md` (F3p: one numbered step per E6, E7, E11, E12, E13, E14, E15, E16, E17, E18, E27, E28, E29, E32 and E33, each with an expected result) | `starter/src/**`, `starter/tests/**`, `starter/*.md`, `claude-code-workflow.md` | F3c-F3p, N5, N6, N7, N9, E8, E11, E12, E26-E28, E31 | check exits 0; specs cover every pure module, including the E8/E11/E12/E26/E27/E28/E31 cases; `grep -rn ':: any' starter/src` shows only commented uses; playtest.md has a step for each listed E |
| 4 | New topic pages | Write `10-game-systems/` (README + 5) and `11-testing-and-polish/` (README + 3), each from opened creator-docs pages [S3-S19]. Move the testing material at `claude-code-workflow.md:114-140` into `testing-and-qa.md`, leaving a link. Include the documented maximum of 8 clients for StudioTestService [S3] | 8 new topic pages, 2 READMEs, `claude-code-workflow.md`, `audio-and-licensing.md` (link) | F4-F7, N1, N8 | Checker 0; `grep -L '^## Sources' 10-game-systems/*.md 11-testing-and-polish/*.md` lists only the READMEs; `grep -L -i 'checked' …` likewise |
| 5 | Runbook and skill | Write `BUILD-A-GAME.md` (F1), `.claude/skills/make-roblox-game/SKILL.md` (F2), the Stage line in the design template, a link from `workflow-by-phase.md`, README Start here plus the Sections table, the roblox-kb skill rows, `CLAUDE.md` and `CONTRIBUTING.md` updates, `using-this-knowledge-base.md` (copy the starter, trigger tests for both skills), `claude-code-workflow.md` (manual MCP registration on Windows, luau-lsp 1.71 solver default, Lune check replaces `check.sh`, versions rechecked) and `07-agent-workflows/templates/README.md` (Windows: `python`). E9 dry run: copy the starter into a scratch folder that already has `src/`, following the skill's steps, and confirm a conflict list and no overwrite | the files named in this row | F1, F2, F9, N3, E9, E10, E25, E35 | Checker 0 (it enforces both line limits and the description length); E9 dry run shows the conflict list |
| 6 | Studio verification | You: open Studio, reconnect MCP (`/mcp`). Agent: `rojo build` → you open `starter/build.rbxl` (local file, API access off). Then through MCP: playtest per `tests/studio/playtest.md` (E6, E7, E11, E12, E14, E15, E17, E18, E27, E28, E29, E32, E33), `screen_capture` at 2 device presets (E13); you test the gamepad with the Controller Emulator (E16), try StudioTestService 2 clients (U1, else E19), `search_asset` for Roblox-uploaded click and music audio (F3l). Run `03-art-and-ui/code/*.luau` in the same place. Fix and re-run until everything passes. Record in `starter/TESTED.md` and update the 03 code status lines and `README.md:42` | `starter/TESTED.md`, starter fixes, 03 code status lines, README | F3p, D9, N7, U1, U4 | TESTED.md lists every check with pass, or fail with a reason; 0 starter errors or warnings in a 5-minute session |
| 7 | Claim re-verification | 1. Extract every marked line into the CSV. 2. Up to 3 read-only researcher subagents at once, one per folder group (02; 03+09; 05+06+07+08), each returning rows. 3. The main session applies D7 edits, with 06 changes made in the templates and rendered again. 4. Update README trust counts | about 25 pages, 06 templates, CSV, README | F8, E3, E4, E23, E24 | No marked line lacks a `kept` row (checker); render diff clean (E4); README counts match the CSV |
| 8 | CI and skill tests | 1. `.github/workflows/checks.yml`. 2. Push, then read the run (Actions page, or ask you, since `gh` isn't installed). 3. Headless skill tests: for each prompt in the using-this-KB table plus 6 runbook prompts (new game, "what's next", "is it fun / publish it" (E25), empty folder (E10), "start a new game" run from the KB folder itself (E35), and "what's next" in a game folder whose `DESIGN.md` says `Stage: loop` (E35)), run `claude -p "<prompt>" --add-dir <kb> --output-format stream-json` from a scratch game folder and record which skill loaded. 4. Fix the descriptions if 2 or more prompts are missed | workflow, `using-this-knowledge-base.md` results table | F10, F2, E10, E22, E25, E35 | CI green on main; ≥ 11 of 13 prompts route correctly, and both E35 prompts behave as specified; the "rename variable" prompt loads neither skill |
| 9 | Close | Self-check against this plan's Verification. Session-skills question (see Session Skills). Final push | — | all | All Verification rows pass; skills kept or removed |

## Pitfalls
| Pitfall | Source | Countermeasure |
|---|---|---|
| P1 Rokit tools fail outside a manifest folder | toolchain skill | Always run from `starter/` |
| P2 luau-lsp 1.71 analyzes with the new solver, so old snippets may fail | [S1] | Write fresh strict code; use `--flag:LuauSolverV2=false` only as a documented last resort |
| P3 The definitions URL redirects | curl, 2026-12-27 | Follow redirects in `check.luau` |
| P4 Studio edits to Rojo-managed scripts are wiped | `claude-code-workflow.md:7,81` | Never edit starter scripts through MCP `multi_edit`; fix in files, rebuild |
| P5 Studio uses live data stores when API access is on | `claude-code-workflow.md:85` | Test the local `build.rbxl` with API access off; Mock store (F3c) |
| P6 Two MCP registrations duplicate tools | `claude-code-workflow.md:35` | Keep only the manual `Roblox_Studio` entry |
| P7 MCP screenshots can miss BillboardGui and top-bar UI | `roblox-limits.md:50` (DevForum, now opened [S10]) | You look at the real screen before "fixing" a missing element |
| P8 A playtest agent may report Pass wrongly | `roblox-limits.md:48`, confirmed [S10] | Read server state through `execute_luau`; demand evidence per check |
| P9 ProfileStore `LastSavedData` updates only after a save, so receipts wait up to one autosave cycle | [S20] | Call `profile:Save()` after recording a receipt so the wait is short; test with a Studio purchase |
| P10 Generated 06 pages are overwritten | `CLAUDE.md:19` | Edit the templates and render again (E4) |
| P11 Researcher subagents fetch untrusted pages | `CONTRIBUTING.md:20` | Read-only agents; facts only; never run fetched code |
| P12 `python3` doesn't exist on this Windows machine | `templates/README.md:21`, observed | Use `python` (new shell) or the full path; document it (F9) |
| P13 Some sites still return 403 (GamesBeat, Community Standards help URL) | [S10] | D7: keep (marked) or cut |
| P14 `start_stop_play` gives one client only | `claude-code-workflow.md:96` | StudioTestService or the manual 2-client run (E19) |

## Verification
| What | How |
|---|---|
| N2, E1, E5 | `python scripts/check_kb.py` → "… 0 problems" |
| N4, F3a, F3b, F3m | `cd starter && lune run scripts/check` (PowerShell and Git Bash) → exit 0; CI job green |
| N3 | Checker line limits; `wc -l .claude/skills/make-roblox-game/SKILL.md` ≤ 150; description length counted with Python |
| N5, N6 | Spec list contains the E8, E11, E12, E26 and E27 cases; Phase 6 TESTED.md rows |
| N7 | TESTED.md: 5-minute session, console clean |
| N1, N8 | Phase 7 subagent review samples 10 new claims → each opens and matches; checker Key-takeaways check |
| N9 | `check.luau` deprecated-API grep; `grep -rn ':: any' starter/src` |
| F1, F2 | Phase 8 headless prompts; manual read: every phase in F1 has all 8 fields |
| F4-F7 | Each page lists its sources; links resolve (checker) |
| F8 | CSV row count ≥ number of marked lines at Phase 7 start; README counts match |
| Manual (you) | Optional: play the starter on your phone (not in scope, A3) |

## Risks
| Risk | Likelihood | Impact | Mitigation |
|---|---|---|---|
| MCP not connected when Phase 6 starts | Medium | Studio checks blocked | Phases 1-5 and 7 don't need it; Phase 6 waits for you; E19 manual route |
| Claim re-verification takes longer than expected (192 lines) | Medium | Delay | Parallel researcher subagents per folder group; D7 lets unreachable non-decision claims be cut quickly |
| ProfileStore behaviour with the mock store differs from live | Low | Bugs only after publish | Phase 6 tests the mock; runbook Phase 7 (Launch) requires a dev-experience test with real data stores (links `claude-code-workflow.md:84-85`) |
| Pushing straight to main breaks the checker for others | Low | Broken main | Run the checker and the starter check before every push; CI as backstop |
| Skill descriptions crowd the context budget | Low | Skills trimmed | Two KB skills only; descriptions ≤ 1,024 characters (N3) |
| Repo access: you may lack push rights to `git-ndac/roblox-kb` | Unknown | Phase 1 push fails | First push is a small commit; if refused, ask you |

## Out of Scope
- O1 Building a complete real game (D1).
- O2 Testing on a real phone (A3).
- O3 Re-checking numbers marked Community, GUESS or "our judgement" that carry no † mark.
- O4 Open Cloud Luau Execution in CI (U6).
- O5 Refreshing the tracker datasets in 06 and 08.
- O6 New genre research and new game concepts.

## Assumptions
| ID | Assumption (default taken) |
|---|---|
| A1 | UI without a framework (you left it to Claude, D12) |
| A2 | New folders are `10-game-systems/` and `11-testing-and-polish/` rather than growing `04-…` past the 4-7 files per folder in `CONTRIBUTING.md:6` |
| A3 | No real phone test; layout is checked with Studio's device emulator only, which `performance-low-end-mobile.md:101` says is fine for layout, not speed |
| A4 | Add GitHub Actions CI, because D4 pushes straight to main |
| A5 | The starter's example currency is `Coins` with one "100 Coins" product; no gameplay loop (the "full + sample loop" option was not chosen) |
| A6 | The plan file `master-plans/2026-12-27-complete-polished-game-guide.md` is committed with Phase 1 as a record; the session-skill folders are not |
| A7 | Testing uses a local `build.rbxl`, not a published dev experience, so live data stores are never touched |
| A8 | The audio assets are Roblox-uploaded Creator Store sounds found with MCP `search_asset`; none found → IDs left nil (E14) |
| A9 | No page is renamed or moved, so existing links and skill rows keep working (E5) |

## Sources
- S1 Tool releases: https://github.com/rojo-rbx/rojo/releases, https://github.com/JohnnyMorganz/luau-lsp/releases, https://github.com/lune-org/lune/releases, https://github.com/JohnnyMorganz/StyLua/releases, https://github.com/Kampfkarren/selene/releases (read 2026-12-27; versions run locally)
- S2 https://github.com/CompeyDev/setup-rokit
- S3 https://github.com/Roblox/creator-docs/blob/main/content/en-us/reference/engine/classes/StudioTestService.yaml and `content/en-us/studio/testing-modes.md`
- S4 https://github.com/Roblox/creator-docs/blob/main/content/en-us/reference/engine/classes/AnalyticsService.yaml
- S5 https://github.com/Roblox/creator-docs/blob/main/content/en-us/production/analytics/error-report.md
- S6 https://github.com/MadStudioRoblox/ProfileStore (`ProfileStore.luau` at the repo root, last commit 2025-07-31) and https://madstudioroblox.github.io/ProfileStore/api/
- S7 https://github.com/Roblox/creator-docs/blob/main/content/en-us/cloud-services/data-stores/player-data-purchasing.md
- S8 https://github.com/Roblox/creator-docs/blob/main/content/en-us/production/publishing/accessibility.md
- S9 https://github.com/Roblox/creator-docs/blob/main/content/en-us/input/input-action-system.md
- S10 Re-verification feasibility run, 2026-12-27: DevForum, create.roblox.com, newsroom, arXiv, PocketGamer and rolearn open; GamesBeat and the Community Standards help URL return 403; 3 of 5 sample claims confirmed, 1 unsupported, 1 unreachable
- S11 https://github.com/Roblox/creator-docs/blob/main/content/en-us/audio/index.md and `reference/engine/classes/Sound.yaml`, `AudioPlayer.yaml`
- S20 https://github.com/MadStudioRoblox/ProfileStore/blob/main/docs/devproducts/index.md (PurchaseId cache pattern, lines 98-190)
- S12 https://github.com/Roblox/creator-docs/blob/main/content/en-us/reference/engine/globals/LuaGlobals.yaml (require-by-string, lines 574-590)
- S13 https://create.roblox.com/docs/production/game-design/onboarding
- S14 https://create.roblox.com/docs/production/game-design/ui-ux-design
- S15 https://github.com/Roblox/creator-docs/blob/main/content/en-us/studio/cli.md
- S16 https://github.com/christopher-buss/jest-roblox-cli; S16a https://github.com/jsdotlua/jest-lua
- S17 https://github.com/Roblox/creator-docs/tree/main/content/en-us/production/localization
- S18 https://github.com/Roblox/creator-docs/blob/main/content/en-us/characters/pathfinding.md
- S19 https://github.com/Roblox/creator-docs/blob/main/content/en-us/reference/engine/classes/TeleportService.yaml, `cloud-services/memory-stores/index.md`, `reference/engine/classes/BadgeService.yaml`
