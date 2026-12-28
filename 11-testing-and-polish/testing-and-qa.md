# Testing and QA

*Checked 27 Dec 2026. The starter project's automatic checks were run on Windows; the Studio steps were not yet run unless `starter/TESTED.md` says so.*

## Key takeaways
- Test in layers. Scripts catch format, types and pure logic; an agent playtest catches broken flows; only people catch fun, feel and phone problems.
- Put game rules (prices, rewards, migrations, validation) in pure modules so a unit test can run them in seconds, outside Studio.
- Every playtest has a written expected result. "Looks fine" is not a result; neither is a quiet console.
- Multiplayer needs at least 2 clients. `StudioTestService` can launch up to 8 from a plugin ([reference][sts]).
- Before each release, run the regression list, then a short bug bash on a real phone.

## The layers

| Layer | Tool | Catches | Misses | Who runs it |
|---|---|---|---|---|
| Format | StyLua | Formatting, some syntax errors | Behaviour | Script |
| Lint | selene with `std = "roblox"` | Undefined variables, unused code, wrong argument counts, deprecated library calls | Types, logic | Script |
| Types | `luau-lsp analyze` with `--!strict` | Misspelt members, nil handling, wrong types | Anything cast to `any`; logic | Script |
| Deprecated API scan | A grep in the check script | `wait`, `spawn`, `Body*` movers, uncommented `:: any` | APIs the list doesn't name | Script |
| Unit tests | Lune running `tests/*.spec.luau` | Rules: prices, rewards, migrations, validation, rate limits | Engine and network behaviour | Script |
| Build | `rojo build` | Project file errors | Runtime errors | Script |
| Playtest | Studio MCP: `start_stop_play`, `execute_luau`, `get_console_output`, `screen_capture` | Runtime errors, broken flows, wrong numbers | Exploits, races, balance, feel | Agent |
| Multiplayer | `StudioTestService` or Studio's Clients and Servers test | Replication, two players racing for one thing | Real lag | Agent or person |
| Phone session | A real cheap Android phone | Heat, memory, touch layout, readability | Rare devices | Person |
| Fun | People who didn't build it | Whether anyone wants to keep playing | — | Person |

The starter project runs every script layer with `lune run scripts/check` and stops at the first failure.

### Type-checking from a terminal
`luau-lsp analyze` needs two things the editor extension normally supplies: a sourcemap (`rojo sourcemap default.project.json --output sourcemap.json`) and Roblox type definitions. The command-line version doesn't download definitions ([source][lspcli]). Download `https://luau-lsp.pages.dev/globalTypes.None.d.luau` and pass it with `--definitions=@roblox=types/globalTypes.None.d.luau` ([changelog][lspchange]). `None` is the lowest permission level, which suits game scripts. Ignore `sourcemap.json`, `types/` and `build.rbxl` in Git.

## Unit tests
- **What to test:** any function that takes data and returns data. In the starter, that means `Guard`, `RateLimiter`, `Migrations`, `ReceiptLedger`, `SessionGate`, `ErrorKey`, `Config` and `Products` (40 tests).
- **How:** modules in `src/ReplicatedStorage/Shared/` use only Luau and require-by-string (`require("./Guard")`), which works in both Roblox and Lune ([reference][require]). Anything that touches `game`, `Instance` or `Enum` goes in another folder.
- **Cases worth writing:** empty, nil, wrong type, NaN, infinity, negative, the boundary value, one over the boundary, a duplicate.
- **Jest instead?** Roblox's Jest runs inside the engine. `jest-roblox-cli` drives it from a terminal: it needs Studio (logged in), Open Cloud credentials or a third-party engine, plus Rojo ([README][jestcli]). It's capable but young (see the [catalogue](../04-engineering-and-tools/github-catalogue.md)). Start with Lune; move when you need engine APIs in tests.
- Studio also ships a Roblox-written `rbx-unit-test` skill for its assistant ([docs][skills]).

## Playtests through Studio MCP
Write the steps first, each with an expected result. The starter's script is `starter/tests/studio/playtest.md`; copy its shape for new features:

| # | Do | Expected |
|---|---|---|
| 3 | Fire `SaveSettings` with NaN, out-of-range values, wrong types and extra keys | Drop counter rises; saved settings unchanged; no errors |

How the agent checks:
- reads server values through Studio-only attributes (e.g. `DebugCoins`) with `execute_luau`
- sends keys with `user_keyboard_input`
- reads `get_console_output` after every step
- takes `screen_capture` for layout

It writes *expected* and *actual* for each step, and lists what it didn't test.

What an agent playtest can't show is listed on [Roblox-specific limits](../07-agent-workflows/roblox-limits.md).

## Multiplayer tests
`StudioTestService` ([reference][sts]):
- `ExecuteMultiplayerTestAsync(numPlayers, args)` starts a server and clients, up to 8, and yields until the test ends.
- It can only be called from a **plugin** (PluginSecurity), not from inside a running test.
- On the server, `GetTestArgs()` reads the arguments, `AddPlayers(n)` adds clients mid-test, and `EndTest(result)` ends it and returns `result` to the plugin.
- On a client, `LeaveTest()` disconnects that client.
- One multiplayer test at a time per Studio window.

Whether Studio MCP's `execute_luau` may call the plugin-only methods depends on its permission level; if it's refused, run Test → Clients and Servers by hand. Two clients are enough for most checks:
- two players buying or grabbing the same thing at once
- one player's settings not changing the other's
- a player leaving mid-action

## Running a script from the command line
`RobloxStudio.exe --task RunScript --runScriptFile smoke.luau --outputFile out.log --quitAfterExecution` opens a place, runs a script at command-bar permission level, writes its output and closes ([docs][cli]). Add `--placeId` and `--universeId` for a published place. The docs don't say whether this works without a window; we haven't tried it.

## Regression list
Keep a short list of things that broke once. Run it before every release:
1. Join with no save; join with an old save (migration).
2. Leave during loading; leave during a purchase.
3. Every remote with bad arguments and at 50 calls a second (see [networking and security](../04-engineering-and-tools/networking-and-security.md)).
4. Buy each product once; replay a receipt.
5. Two clients doing the same thing at once.
6. 15 minutes of play on a cheap phone: frame rate, heat, memory (see [performance](../04-engineering-and-tools/performance-low-end-mobile.md)).

## Bug bash
Before a release, 30–60 minutes (our judgement), 2–4 people if you can get them:
- Each person takes a role: new player, speed-runner, button-masher, phone-only, gamepad-only.
- Log each bug with: what you did, what you expected, what happened, device, a screenshot.
- Fix the bugs that block or lose progress first; the rest go on a list.

## Common mistakes
- Testing only in Studio's default window size.
- Trusting "tested and working" without the steps and results.
- No test for the save migration until a real player's save breaks.
- Never testing with 2 players.

## Sources
[StudioTestService][sts] · [Studio command line][cli] · [luau-lsp analyze source][lspcli] · [luau-lsp changelog][lspchange] · [Require by string][require] · [jest-roblox-cli][jestcli] · [Studio assistant skills][skills]

[sts]: https://github.com/Roblox/creator-docs/blob/main/content/en-us/reference/engine/classes/StudioTestService.yaml
[cli]: https://github.com/Roblox/creator-docs/blob/main/content/en-us/studio/cli.md
[lspcli]: https://github.com/JohnnyMorganz/luau-lsp/blob/main/src/AnalyzeCli.cpp
[lspchange]: https://github.com/JohnnyMorganz/luau-lsp/blob/main/CHANGELOG.md
[require]: https://github.com/Roblox/creator-docs/blob/main/content/en-us/reference/engine/globals/LuaGlobals.yaml
[jestcli]: https://github.com/christopher-buss/jest-roblox-cli
[skills]: https://github.com/Roblox/creator-docs/blob/main/content/en-us/assistant/skills.md
