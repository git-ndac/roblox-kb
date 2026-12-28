# <Game name>
One-paragraph pitch. Core loop in one line. Target: low-end Android phones first. Single place.
Design: `DESIGN.md` (read it first; ask before contradicting it). Current stage is its `Stage:` line.

## Knowledge base
Before designing, balancing, or changing saving, remotes, purchases, UI or performance,
load the `roblox-kb` skill and read the page it names. Tell me which page you used.
To move the game to its next stage, use the `make-roblox-game` skill.
Roblox's current docs win if they disagree.

## Source of truth
- Scripts: files in `src/`, synced by Rojo. NEVER edit scripts through the Studio MCP tools;
  the next sync would wipe the edit. Change the file, then let Rojo sync or rebuild.
- Map, meshes, lighting, terrain: the Studio place. Change these through MCP, then tell me what changed.
  Hand-built assets go in `ReplicatedStorage.Content`, which Rojo leaves alone.
- Dev game: <name / place ID>. NEVER touch the live game: <name / place ID>.
  Call `list_roblox_studios` and confirm the place before any Studio change.

## Layout
- `src/ServerScriptService`: server only. `Main.server.luau` starts each module in order.
  - `PlayerData`: the ONLY module that touches saves (ProfileStore, vendored in `Packages/`).
  - `Net`: creates remotes; every client request goes rate limit -> validate -> handler.
  - `Purchases`: developer products; grants each receipt once, after it is saved.
  - `SettingsServer`, `Analytics`, `ErrorWatch`, `DebugFlags`.
- `src/ReplicatedStorage/Shared`: pure modules (no Roblox globals), unit tested with Lune.
  `Config` (all tunable numbers), `Products`, `Guard`, `RateLimiter`, `Migrations`,
  `ReceiptLedger`, `SessionGate`, `ErrorKey`, `SettingsSchema`, `NetNames`.
- `src/ReplicatedStorage/Client`: client code. `Main.client.luau` starts each module.
  `ClientState` is the only listener for server data; UI reads from it.
- `src/ReplicatedFirst/Loading.client.luau`: loading screen.
- Players can read everything in ReplicatedStorage and ReplicatedFirst. No secrets there.

## Rules
- `--!strict` in every file. Never silence an error with `:: any` unless the same line says why.
- Use `task.*`, never `wait`/`spawn`/`delay`. Unsure about an API? Check Roblox docs with `http_get` first.
- The server owns currency, items, damage and cooldowns. Clients send intent, never prices or amounts.
- New remote: add its name to `NetNames`, register it with `Net.on` and a `Guard` check. Arguments are
  `unknown` until checked. No yields between checking and changing a balance.
- All saves go through `PlayerData.update`. Never call DataStoreService elsewhere. Never save after a
  failed load. Changing the save format: raise `Migrations.CURRENT` and add a step and a spec.
- New tunable number: put it in `Config`. New pure logic: put it in `Shared/` and add a spec in `tests/`.
- Workspace streaming is ON: client code must handle parts that are missing.
- Clean up connections and per-player state when a player leaves.
- No new packages without asking.

## Done means
1. `lune run scripts/check` passes (format, lint, deprecated APIs, types, unit tests, build).
2. Playtested via MCP; report console errors and what you saw against what was expected.
   For changes to saving, remotes or purchases, run the matching steps in `tests/studio/playtest.md`.
3. List what you did NOT test (multiplayer, phone, real data stores).
4. Never say a feature is fun or balanced. Only a person playing can judge that.
