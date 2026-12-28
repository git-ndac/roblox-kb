# Starter project

A small Roblox project that a new game copies on day one. It holds the plumbing every game needs, and no gameplay:
- saving
- checked remotes
- one developer product
- settings
- a loading screen
- a HUD
- analytics
- error grouping
- tests

Built for Claude Code working with a person: strict types, one check command, and a playtest script.

**Status:** see [TESTED.md](TESTED.md) for what has been run in Studio and what hasn't.

## Copy it into a new game
1. Create the game repository and copy everything in this folder into it **except** `TESTED.md`, `types/`, `build.rbxl` and `sourcemap.json`. Never overwrite files the game already has; list the conflicts and decide one by one.
2. Install the tools: [Rokit](https://github.com/rojo-rbx/rokit), then `rokit install` in the game folder.
3. Run `lune run scripts/check`. It should end with "All checks passed".
4. Fill in `CLAUDE.md`: the name, the pitch and the place IDs.
5. Make the game's `DESIGN.md` from the knowledge base template `01-design-and-loops/one-page-design-doc-template.md`.
6. Open `build.rbxl` in Studio, or run `rojo serve` and connect with the Rojo plugin.

## Before publishing
- Replace `productId = 0` in `src/ReplicatedStorage/Shared/Products.luau` with your developer product IDs.
- Set `Config.Sounds` to sounds you have the right to use, or leave them nil.
- Rename `Config.Funnel` steps to your real first five minutes.
- Test saving in a separate **development experience** with real data stores. Studio uses mock data by default (`Config.UseMockDataInStudio`).

## What each part does

| Path | Does |
|---|---|
| `scripts/check.luau` | Format, lint, deprecated-API scan, strict type check, unit tests, build. Run `lune run scripts/check` |
| `tests/*.spec.luau`, `tests/run.luau` | Unit tests for `Shared/`, run with Lune outside Studio |
| `tests/studio/playtest.md` | Steps to check the game in Studio by hand or through MCP |
| `src/ServerScriptService/PlayerData.luau` | Loads, migrates and saves each player's data with ProfileStore. The only code that touches saves |
| `src/ServerScriptService/Net.luau` | Creates remotes; rate limit -> validate -> handler for every client request |
| `src/ServerScriptService/Purchases.luau` | Developer products, granted once each and confirmed only after saving |
| `src/ServerScriptService/SettingsServer.luau` | Saves settings and pushes data changes to the client |
| `src/ServerScriptService/Analytics.luau` | Funnel, economy and custom events |
| `src/ServerScriptService/ErrorWatch.luau` | Groups repeated server errors into one warning a minute |
| `src/ServerScriptService/DebugFlags.luau` | Studio-only switches for testing slow or failed loads |
| `src/ReplicatedStorage/Shared/` | Pure modules: `Config`, `Products`, `Guard`, `RateLimiter`, `Migrations`, `ReceiptLedger`, `SessionGate`, `ErrorKey`, `SettingsSchema`, `NetNames` |
| `src/ReplicatedStorage/Client/` | `ClientState`, `Hud`, `SettingsMenu`, `Ui`, `Theme`, `Feedback`, `SoundPlayer`, `InputSetup` |
| `src/ReplicatedFirst/Loading.client.luau` | Loading screen |

## Remove what you don't need
- **No purchases:** delete `Purchases.luau`, its line in `Main.server.luau`, the Buy button in `Hud.luau`, and `Products.luau` with its spec cases.
- **No analytics:** make the functions in `Analytics.luau` do nothing. Other modules call them.
- **Want a UI framework later:** keep `Theme`, and replace `Ui`, `Hud` and `SettingsMenu`. Nothing else depends on them.

## Third-party code
`src/ServerScriptService/Packages/ProfileStore.luau` is [ProfileStore](https://github.com/MadStudioRoblox/ProfileStore) by loleris (MadStudio), commit `45c9847` (last changed 31 July 2025), Apache License 2.0. It is unchanged and excluded from the checks. See [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).
