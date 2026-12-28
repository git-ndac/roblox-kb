# Studio playtest script

Run this after changes to saving, remotes, purchases, settings, loading or UI. An agent runs it through Studio MCP (`start_stop_play`, `execute_luau`, `user_keyboard_input`, `screen_capture`, `get_console_output`). A person runs the steps marked **You**.

**Setup**
1. `lune run scripts/check`, then open `build.rbxl` in Studio. It's a local file, so data stores are off and ProfileStore uses mock data.
2. Leave `Config.Debug` at its defaults unless a step says otherwise. Rebuild after every change to it.
3. For each step, record *expected* and *actual* in `TESTED.md`. "Looks fine" is not a result.

The server's numbers can be read from any context through Studio-only attributes:
- the player's `DebugCoins` and `DebugSettings` (JSON)
- `ReplicatedStorage.Net`'s `DroppedRateLimited`, `DroppedInvalid` and `DroppedFailed`
- the local player's `DebugTweenCount`

## Steps

| # | Checks | Do | Expected |
|---|---|---|---|
| 1 | Clean start | Start play. Wait 5 s. Read the console | `[PlayerData] Studio: using mock data`; a `productId is the placeholder 0` warning; no errors. Loading screen gone. HUD shows `0 Coins` |
| 2 | E33 data arrives | Read the player's `DebugCoins` (server) and the HUD coins label text (client) | Both say 0 |
| 3 | E11 bad input | In the client context, fire `ReplicatedStorage.Net.SaveSettings` with each of: `{music = 0/0, sfx = 1, shake = 0}`, `{music = 2, sfx = 1, shake = 0}`, `"text"`, `{music = 0.5, sfx = 1, shake = 0, coins = 1e9}`, `{music = 0.5, sfx = 1, shake = 0, reducedMotion = "yes"}`, plus a call with two arguments | `DroppedInvalid` rises by 6 (minus any that the rate limit drops first; then `DroppedRateLimited` covers them). `DebugSettings` unchanged. No console errors |
| 4 | E11 spam | In the client context, fire `SaveSettings` 50 times in a loop with a valid table | `DroppedRateLimited` rises by about 45 (burst of 5). No errors |
| 5 | E32 settings saved | Open Settings (HUD button), press Music `+` three times, set Reduced motion to On, press Close | `DebugSettings` shows music 0.8 and reducedMotion true, set once on close |
| 6 | E15 reduced motion | Note `DebugTweenCount`, then press the Settings button twice | Count unchanged while Reduced motion is On. Set it to Device setting, close, press a button: count goes up by 1 (device setting off in Studio) |
| 7 | E29 typing | In the client context, create a TextBox in PlayerGui and call `:CaptureFocus()`; send M with `user_keyboard_input` | Settings menu stays closed. Release focus, send M: menu opens. Send M again: closes |
| 8 | E27 placeholder product | Press "Buy 100 Coins" | Console: `[Hud] product Coins100 has no real productId yet`. No purchase prompt |
| 9 | E12, E28 purchase | Set `Products.list[1].productId` to a developer product of your dev experience; rebuild; play. Press Buy, accept the Studio test purchase. Then call `MarketplaceService.ProcessReceipt` again from the server context with the same `PurchaseId` | Coins +100 once. The second call returns `PurchaseGranted` and coins stay the same |
| 10 | E13 layout | `screen_capture` with the Studio device emulator at a small phone (Galaxy A06 preset or similar) and at a tablet, HUD and Settings open | **You**: nothing under the top bar, the thumbstick or the jump button; all text readable; buttons at least 44 px |
| 11 | E16 gamepad | **You**: Controller Emulator. Press Y | Menu opens with Close selected; every control is reachable with the D-pad; B or Y closes |
| 12 | E14 silent sounds | With `Config.Sounds` all nil, press buttons | No errors. With a valid Roblox-uploaded click ID set: a click plays at the Effects volume |
| 13 | E17 slow data | Set `Config.Debug.DelayDataSeconds = 20`, rebuild, play | After 15 s the loading screen says "Still loading…"; after 20 s it closes and the HUD shows coins |
| 14 | E6 leave during load | Keep `DelayDataSeconds = 20`. Start play, stop it after 5 s | No errors. No `session ended` line, because the session never started |
| 15 | E7 failed load | Set `Config.Debug.ForceLoadFailure = true`, rebuild, play | Kicked with "Couldn't load your data. Please rejoin." No save attempted |
| 16 | E18 shutdown | Defaults again. Play, change a setting, stop play | Console shows `[PlayerData] session ended: <userId>` for the player. (The mock store is in memory, so a rejoin can't show saved data. Real saving is checked at Launch in a dev experience) |
| 17 | 2 players | Through MCP `execute_luau` (Edit): `task.spawn(function() StudioTestService:ExecuteMultiplayerTestAsync(2, "two-players") end)`. Wait about 30 s, then `list_roblox_studios`: the server and two clients appear as their own instances. Read players and fire remotes there; end with `StudioTestService:EndTest("done")` in the server. Or **You**: Test > Clients and Servers with 2 players | Each client shows its own coins; settings saved by one don't change the other's |

Reset `Config.Debug` and product IDs before committing.
