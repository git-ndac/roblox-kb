# Building Roblox games solo with Claude Code (main recommendation)

*Checked 25 Dec 2026 against Roblox's docs source (commit dated 24 Dec 2026). The commands and code here were checked against documentation and source, not run in Studio.*

## Key takeaways
- **Recommended stack:** code in files under Git, synced one way by **Rojo**; Roblox's **official Claude plugin** for looking at, testing and building non-code things in Studio; `StyLua` + `selene` + `luau-lsp` as automatic checks; **ProfileStore** for saves. Little else at first.
- **One owner per thing.** Files own scripts. Studio owns maps, meshes and lighting. If Claude edits a Rojo-managed script through Studio, the next sync wipes it.
- Claude Code can read the game tree, run Luau, start a playtest, press keys, read the console and take screenshots or video. It cannot judge fun, feel, phone performance or live-server behaviour.
- **The Studio connection only works on the Mac or Windows PC running Studio.** A cloud or web Claude session can edit the repo but cannot see or test the game.
- Treat output as a draft: on Roblox's own benchmark the best listed model passed about half the tasks first time.

## How code gets between files and Studio

| Route | Direction | Good for | Main risks |
|---|---|---|---|
| **Rojo** ([docs][rojo]) | Files → Studio, live. `rojo syncback` is a one-off import back ([docs][syncback]) | Code as files, repeatable builds, type checks, CI | Third-party. Overwrites Studio edits to managed scripts. Cannot live-sync terrain or `MeshId` ([Rojo][rojosync]) |
| **Script Sync** ([docs][scriptsync]) | Both ways, scripts and folders only | Fewest tools; Team Create | Ignores script attributes and tags, which can lose data. Two-way sync means two places to break things |
| **Studio MCP server** ([docs][mcp]) | Claude acts inside Studio | Parts, UI, properties, playtests, console, screenshots | Changes live in the place, not Git. Not everything can be undone |

**Roblox's advice differs from ours.** Its [decision tree][workflows] sends teams under five people with a single-place game to Script Sync, and its [coding-harness guide][harness] pairs Script Sync + MCP + Git. That is a perfectly good setup. We prefer Rojo for code *when an AI writes most of it* because ownership is unambiguous, and the same project file feeds the type checker and builds (our judgement). Choose Script Sync if Rojo feels like too much; Roblox notes that none of these tools lock you in.

**Is Script Sync still beta?** The harness guide says to enable it under *File → Beta Features*; the main Script Sync page has no beta label. Search found no full-release post. If you don't see it in Studio, check Beta Features.

Roblox says first-party file-based workflows are [planned][workflows], so revisit this choice in 2027.

## Setup

### 1. Connect Claude Code to Studio (Official)
On the computer running Studio, from [Roblox's plugin][plugin] (MIT):
1. In Claude Code run `/plugin`, search **Roblox Studio**, install.
2. Say "Get me set up with Roblox Studio". It installs or opens Studio if needed.
3. Sign in to Studio and open a place. In **Assistant → … → Settings → MCP Servers** (older versions: **Manage MCP Servers**) turn on **Enable Studio as MCP server**.
4. Verify: `/mcp` should show the entry for your OS connected. The other OS showing as failed is expected. Ask "list my open Roblox Studio windows".

Use the plugin **or** Studio's Quick Connect / a manual entry, not both. Two registrations give duplicate tools ([connect notes][plugin]). If Studio was installed mid-session, reconnect through `/mcp` or start a new session. The connection uses port 13469, so another app on that port breaks it ([troubleshooting][plugintrouble]).

Ignore older tutorials using `Roblox/studio-rust-mcp-server`. It is [archived and no longer developed][rustmcp].

### 2. Create the project
Install [Rokit][rokit], then per Roblox's [Rojo page][rojo]:

```bash
rojo init my-game && cd my-game
rojo plugin install      # Studio plugin
rojo build -o my-game.rbxl
rojo serve               # then open the .rbxl and click Connect in the plugin
```

Pin tools in `rokit.toml` and run `rokit install`. These were the highest tags seen on 25 Dec 2026:

```toml
[tools]
rojo = "rojo-rbx/rojo@7.8.1"
StyLua = "JohnnyMorganz/StyLua@2.7.0"
selene = "Kampfkarren/selene@0.33.0"
luau-lsp = "JohnnyMorganz/luau-lsp@1.71.0"
wally = "UpliftGames/wally@0.3.2"     # only once you need packages
```

Roblox's own docs currently pin Rojo 7.7.1; use that if 7.8.1 misbehaves.

`default.project.json`, following the *partially managed* pattern ([docs][partial]) and Roblox's [Boneheads][boneheads] project:

```json
{
  "name": "MyGame",
  "emitLegacyScripts": false,
  "servePlaceIds": [1234567890],
  "tree": {
    "$className": "DataModel",
    "ReplicatedStorage": {
      "$path": "src/ReplicatedStorage",
      "Content": { "$className": "Folder", "$ignoreUnknownInstances": true }
    },
    "ServerScriptService": { "$path": "src/ServerScriptService" }
  }
}
```

- `servePlaceIds` stops Rojo writing into the wrong game. Replace the example ID with yours, or omit it for an unpublished local file ([format][rojoformat]).
- Where `$path` is set, Rojo **deletes instances it doesn't know about by default**. Hand-built assets go in `Content` (with the ignore flag) or in services Rojo doesn't list.
- `emitLegacyScripts: false` makes `.client.luau` files Scripts with a Client run context, which can run from ReplicatedStorage.

### 3. Separate test data from live data
Studio uses your **live** data stores when API access is on ([docs][opencloud]). Make a second game (not a second place) for development, because data stores are shared across places in one game ([docs][workflows]).

### 4. Set permissions narrowly
External clients start at **Balanced** for Open Cloud. Leave monetization, bans, credentials, `universe:write` and `universe-places:write` off unless a task needs them ([docs][opencloud]). The MCP client can modify *any* place you can open, not just the current one ([docs][mcp]).

## What Claude Code can and cannot check

| Can do through Studio ([tool list][mcp]) | Cannot do, or do reliably |
|---|---|
| `search_game_tree`, `inspect_instance`: read hierarchy and properties | Tell whether the game is fun, readable or fair |
| `execute_luau` in Edit, Client or Server context | See live servers, real players or real lag through these tools |
| `start_stop_play`, `character_navigation`, keyboard and mouse input | Run several players with `start_stop_play`; it starts one client. Multi-client needs [`StudioTestService`][testservice] or you using *Server & Clients* |
| `get_console_output` | Prove code is safe because the console is quiet |
| `screen_capture`: stills; video in playtests | Judge touch controls and heat on a real phone |
| `skill`: Roblox-written guidance on debugging, unit tests, profiling, scene analysis | Measure phone memory from Studio, which runs client and server together ([docs][design]) |
| `http_get`: current Roblox docs | Rely on memory for APIs. Make it look them up |

Tools vary by Studio version. Plain file edits, linting and type checks work without Studio.

## The working loop
1. **Commit.** Save or publish a version of the place too, since not every Studio change can be undone.
2. **Ask for a small slice** ending in something playable. "Coins spawn, pickup adds to the server balance, UI shows it", not "make a simulator".
3. **Make it look first.** Ask it to inspect the relevant scripts and objects and state a plan. Roblox's benchmark found runs that inspected objects before editing them tended to succeed more often ([OpenGameEval][ogeval]).
4. **Run static checks** (below).
5. **Playtest through MCP** with a written expected result.
6. **Read the diff yourself**, mainly anything touching remotes, currency, saving or purchases.
7. **Play it yourself**, with two clients for anything multiplayer and on a phone regularly.
8. Commit.

## Automatic checks

| Check | Catches | Misses |
|---|---|---|
| `stylua --check src` | Formatting and some syntax errors | Behaviour |
| `selene src` with `std = "roblox"` in `selene.toml` | Undefined variables, unused code, wrong argument counts, deprecated library use | Types, logic |
| `luau-lsp analyze` with `--!strict` | Misspelt members, nil handling, wrong types | Anything cast to `any`; logic |
| Unit tests | Rules such as prices, rewards, data migration | Engine and network behaviour |
| MCP playtest | Runtime errors, broken flows | Exploits, races, balance |

`luau-lsp analyze` needs two inputs the editor extension normally supplies: a sourcemap and Roblox type definitions. The command-line version does not download definitions ([source][lspcli]). A script for Claude to run:

```bash
#!/usr/bin/env bash
# check.sh. First download globalTypes.None.d.luau (see note) to types/
set -e
stylua --check src
selene src
rojo sourcemap default.project.json --output sourcemap.json
luau-lsp analyze --platform=roblox --sourcemap=sourcemap.json \
  --definitions:@roblox=types/globalTypes.None.d.luau src
rojo build -o build.rbxl
```

Definitions are published at `https://luau-lsp.pages.dev/type-definitions/globalTypes.None.d.luau` ([changelog][lspchange]). `None` is the lowest permission level, which suits ordinary game scripts. Refresh it now and then. Ignore `sourcemap.json` and `build.rbxl` in Git.

For tests, start with pure ModuleScripts that take data and return data, and ask Claude to use Studio's `rbx-unit-test` skill ([docs][skills]). For terminal-driven tests see `jest-roblox-cli` in the [catalogue](github-catalogue.md); it is capable but young.

## Mistakes to look for in AI-written Luau

*We found no good measured breakdown of AI-specific Luau errors. This list combines the brief for this knowledge base with Roblox's documented pitfalls; the deprecations are taken from the [engine reference][engine].*

### Deprecated or outdated APIs

| If you see | Use instead |
|---|---|
| `wait()`, `spawn()`, `delay()` | `task.wait()`, `task.spawn()`, `task.delay()` |
| `humanoid:LoadAnimation()` | `animator:LoadAnimation()` |
| `FindPartOnRay...` | `workspace:Raycast()` with `RaycastParams` |
| `SetPrimaryPartCFrame()` | `model:PivotTo()` |
| `BodyVelocity`, `BodyPosition`, `BodyGyro` | `LinearVelocity`, `AlignPosition`, `AlignOrientation` |
| `part.Velocity` | `part.AssemblyLinearVelocity` |
| `frame:TweenPosition()` | `TweenService` |
| `LoadCharacter()`, `GetProductInfo()`, `AwardBadge()`, `UserHasBadge()` | The same names ending in `Async` |
| `GetRankInGroup()` *and* `GetRankInGroupAsync()` | `GroupService:GetRolesInGroupAsync()` |
| `Chat` service | `TextChatService` |
| Client-side `TeleportService:Teleport()` | Ask the server to call `TeleportAsync()` |
| Knit, Roact, TestEZ, ProfileService, DataStore2 | Archived, unsupported or legacy. See the [catalogue](github-catalogue.md) |

Several `...Async` renames are recent, so models trained earlier will get them wrong. Have Claude check the docs instead of arguing from memory.

### Trusting the client
- A remote like `BuyItem(player, itemId, price)` or `AddCoins(player, amount)`. The client must never send the price, reward or damage.
- No type check, no `math.isfinite` check, no rate limit, no distance or ownership check.
- Assuming a `ProximityPrompt` or `ClickDetector` can only fire nearby. Details: [networking and security](networking-and-security.md).
- Server secrets or anti-cheat logic in `ReplicatedStorage`, where any client can read it.

### Unsafe saving
- `SetAsync` in `PlayerRemoving` with no retry, no autosave, no shutdown handling.
- After a failed load, giving default data **and saving it over the real data**.
- No session lock, so fast server hops lose or duplicate items.
- Granting a purchase without saving first. Details: [data persistence](data-persistence.md).

### Code that works alone but not live
- `workspace.Map.Door` in client code. With streaming on, parts may not exist yet.
- Yielding (`task.wait`, any `...Async`) between checking a balance and deducting it, which opens a double-spend.
- Connections and per-player tables never cleaned up on leave.
- Server-side tweens and per-frame loops over everything.
- Hiding errors in `pcall` and carrying on.
- Invented properties, or fixing a type error with `:: any`.

## What to put in CLAUDE.md
Keep it short and specific. Adapt this:

```markdown
# <Game name>
One-paragraph pitch. Core loop. Target: low-end Android first. Single place.

## Source of truth
- Scripts: files in src/, synced by Rojo. NEVER edit scripts through the Studio MCP tools.
- Map, meshes, lighting: the Studio place. Change these through MCP, then tell me what changed.
- Dev game: <name / place ID>. NEVER touch the live game: <name / place ID>.
  Call list_roblox_studios and confirm the place before any change.

## Layout
- src/ServerScriptService: server only. One entry script that calls start() on modules.
- src/ReplicatedStorage: shared + client. Players can read everything here.

## Rules
- --!strict in every file. Do not silence errors with :: any without a comment saying why.
- Use task.*, never wait/spawn/delay. Unsure about an API? Check Roblox docs with http_get first.
- The server owns currency, items, damage, cooldowns. Clients send intent, never prices or amounts.
- Every client-triggered handler: rate limit, type check, finite check, state check. No yields
  between checking and changing a balance.
- All saves go through src/ServerScriptService/PlayerData. Never call DataStoreService elsewhere.
  Never save if the load failed.
- Workspace streaming is ON: client code must handle parts that are missing.
- Clean up connections and per-player state when a player leaves.
- No new packages without asking.

## Done means
1. ./check.sh passes.
2. Playtested via MCP; report console errors and what you saw against what was expected.
3. List what you did NOT test (multiplayer, mobile, saving).
```

Roblox's own Boneheads sample ships [Claude Code rules and review skills][bonerules] for style and structure (MIT). They suit a team codebase, so borrow selectively. Community packs exist but are small; read one fully before installing it.

## Playtest script to give Claude
> Start a playtest. Confirm the console has no errors. Walk to the coin at `<path>`, pick it up and check the balance on the **server**, not only the UI. Try to buy the 100-coin item with 10 coins and confirm it is refused. Call the buy remote from the client with a negative quantity, `0/0`, a table and an unknown item, then 50 times quickly. Report each expected and actual result. Stop the playtest.

Then do by hand: two clients, rejoin after earning something (in the dev game), shut the server down mid-session, and a 10-15 minute session on a phone.

## How much to trust it
**Measured (Roblox):** on the [OpenGameEval leaderboard][ogboard] (87 tasks; repo last updated 5 Oct 2026) the top entry, Claude Fable 5, passed **50.3%** of tasks on the first try and passed all five tries on 39.5%. On bug-fixing tasks it scored 64.7%. Newer models may not be listed, and these are short benchmark tasks, not your game. The lesson is that checking matters more than prompting.

## Common mistakes
- Letting the assistant run for an hour, then trying to review everything.
- Editing the same script in Studio and in files.
- Testing saves in the live game.
- Accepting "tested and working" without asking how it was tested.
- Inserting free models with scripts. Some contain [backdoors][thirdparty].

## Gaps
- DevForum, create.roblox.com and Roblox's newsroom could not be opened from here. Setup steps come from the docs' GitHub source instead.
- "Headless Studio" (running Studio without a window) is mentioned by a [community tool][jestcli] as Early Access. We found no Roblox page on it. Roblox does document [running a script in Studio from the command line](https://github.com/Roblox/creator-docs/blob/main/content/en-us/studio/cli.md) and saving its output, with `--task RunScript --quitAfterExecution`. The page doesn't say that it runs without a window.

## Sources
[Studio MCP][mcp] · [Open Cloud via MCP][opencloud] · [Claude plugin][plugin] · [Coding-harness guide][harness] · [File-based workflows][workflows] · [Rojo in Roblox docs][rojo] · [Script Sync][scriptsync] · [Boneheads][boneheads] · [OpenGameEval][ogeval]

[mcp]: https://github.com/Roblox/creator-docs/blob/main/content/en-us/studio/mcp.md
[opencloud]: https://github.com/Roblox/creator-docs/blob/main/content/en-us/studio/mcp-open-cloud.md
[harness]: https://github.com/Roblox/creator-docs/blob/main/content/en-us/ai/coding-harness.md
[workflows]: https://github.com/Roblox/creator-docs/blob/main/content/en-us/projects/file-based-workflows.md
[rojo]: https://github.com/Roblox/creator-docs/blob/main/content/en-us/projects/rojo/index.md
[partial]: https://github.com/Roblox/creator-docs/blob/main/content/en-us/projects/rojo/partially-managed.md
[syncback]: https://github.com/Roblox/creator-docs/blob/main/content/en-us/projects/rojo/syncback.md
[scriptsync]: https://github.com/Roblox/creator-docs/blob/main/content/en-us/scripting/sync.md
[skills]: https://github.com/Roblox/creator-docs/blob/main/content/en-us/assistant/skills.md
[design]: https://github.com/Roblox/creator-docs/blob/main/content/en-us/performance-optimization/design.md
[thirdparty]: https://github.com/Roblox/creator-docs/blob/main/content/en-us/scripting/security/third-party-vulnerabilities.md
[engine]: https://github.com/Roblox/creator-docs/tree/main/content/en-us/reference/engine
[testservice]: https://github.com/Roblox/creator-docs/blob/main/content/en-us/reference/engine/classes/StudioTestService.yaml
[plugin]: https://github.com/Roblox/roblox-studio-agent-plugin
[plugintrouble]: https://github.com/Roblox/roblox-studio-agent-plugin/blob/main/skills/roblox-get-started/references/troubleshoot.md
[rustmcp]: https://github.com/Roblox/studio-rust-mcp-server
[boneheads]: https://github.com/Roblox/resources/tree/main/experiences/boneheads
[bonerules]: https://github.com/Roblox/resources/tree/main/experiences/boneheads/cgs-claude-skills
[ogeval]: https://github.com/Roblox/open-game-eval
[ogboard]: https://github.com/Roblox/open-game-eval/blob/main/LLM_LEADERBOARD.md
[rokit]: https://github.com/rojo-rbx/rokit
[rojosync]: https://github.com/rojo-rbx/rojo.space/blob/master/docs/sync-details.md
[rojoformat]: https://github.com/rojo-rbx/rojo.space/blob/master/docs/project-format.md
[lspcli]: https://github.com/JohnnyMorganz/luau-lsp/blob/main/src/AnalyzeCli.cpp
[lspchange]: https://github.com/JohnnyMorganz/luau-lsp/blob/main/CHANGELOG.md
[jestcli]: https://github.com/christopher-buss/jest-roblox-cli
