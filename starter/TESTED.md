# What has been tested

**Automatic checks:** `lune run scripts/check` passes: format, lint, deprecated-API scan, types, 40 unit tests and build. CI runs the same checks on every push.

**Studio playtest:** run on 27 Dec 2026 in Roblox Studio 0.751.0.7511605 on Windows 11, by Claude through Studio MCP. The place was the local `build.rbxl` (not published), so ProfileStore used mock data. The steps are those in [tests/studio/playtest.md](tests/studio/playtest.md).

Result: 14 of 17 steps pass. 3 still need a person (9, 11 and the click-sound half of 12). Two layout bugs were found in step 10 and fixed (see below).

| # | Checks | Expected | Actual | Result |
|---|---|---|---|---|
| 1 | Clean start | Mock-data line, placeholder-product warning, no errors, HUD `0 Coins` | All three lines as expected. HUD `0 Coins`, loading screen gone. No starter errors (see note 1) | Pass |
| 2 | E33 data arrives | `DebugCoins` 0 and HUD 0 | `DebugCoins` 0, label `0 Coins`, `DataLoaded` true | Pass |
| 3 | E11 bad input | `DroppedInvalid` +6, settings unchanged | `DroppedInvalid` 6, `DebugSettings` unchanged, no errors | Pass |
| 4 | E11 spam | `DroppedRateLimited` about +45 | Exactly 45. The 5 that got through saved music 0.3 | Pass |
| 5 | E32 settings saved | Music +0.3 and reducedMotion true, saved once on close | Music 0.3 → 0.6 (step 4 had set 0.3), `reducedMotion` true, one save, no drops. Closing with no change sent nothing | Pass |
| 6 | E15 reduced motion | Tween count unchanged with it On; +1 with Device setting | 11 → 11 over two presses with it On. 11 → 12 after setting Device setting | Pass |
| 7 | E29 typing | M ignored while a TextBox has focus; M opens, M closes | Menu stayed closed and the box got no text while focused; then M opened it and M closed it | Pass |
| 8 | E27 placeholder product | Warning, no prompt | `[Hud] product Coins100 has no real productId yet…`, no prompt | Pass |
| 9 | E12, E28 purchase | +100 once; replay returns PurchaseGranted | Not run: needs a developer product in a dev experience | **You** |
| 10 | E13 layout | Nothing hidden, text readable, buttons ≥ 44 px | iPhone 7 landscape (666×374) and Xbox One (1920×1080) presets. Found two bugs, fixed, rechecked: see below. After the fix: HUD clear of the thumbstick and jump button, buttons 44 px tall, menu fits | Pass after fix |
| 11 | E16 gamepad | Y opens with Close selected; D-pad reaches every control | Not run: the device preset alone doesn't switch `PreferredInput` to Gamepad. Needs the Controller Emulator | **You** |
| 12 | E14 silent sounds | No errors with `Config.Sounds` nil | About 20 button presses across the session, no errors. The half with a real click ID was not run | Pass (half) |
| 13 | E17 slow data | "Still loading…" after 15 s; HUD after 20 s | At 16 s: "Still loading… If this takes much longer, rejoin." At 24 s: loading gone, HUD `0 Coins` | Pass |
| 14 | E6 leave during load | No errors, no `session ended` | Stopped after 5 s: no errors, no `session ended` line | Pass |
| 15 | E7 failed load | Kick with the rejoin message, no save | `Couldn't load your data. Please rejoin. (Studio debug: ForceLoadFailure)`, no `session ended` line | Pass |
| 16 | E18 shutdown | `session ended: <userId>` | `[PlayerData] session ended: <userId>` on every stop after a load | Pass |
| 17 | 2 players | Each has own data; settings don't cross | Player1 and Player2 both loaded with 0 coins. Player2 saved music 0.1, sfx 0.2; Player1 kept the defaults | Pass |

**Bugs found and fixed (step 10):**
- The percentage between − and + was about 3% of the row wide, so "50 %" wrapped onto two lines on every screen. The label now fills its box.
- On a landscape phone the settings panel (280 px tall at its minimum) was shorter than its content (324 px), so Close fell off the panel. The panel is now a scrolling frame capped at the content height: it scrolls on short screens and leaves no empty space on large ones.

**Notes:**
1. Each start prints `ContentId: rbxassetid://203785492 failed due to: Asset type does not match requested type`. That ID is not in the starter's code or in any instance of the place, and it also appears on a bare multiplayer test server, so it comes from Studio, not the starter.
2. Two-player route: `StudioTestService:ExecuteMultiplayerTestAsync(2, …)` works when called through MCP `execute_luau` in the Edit context. The server and each client then appear as their own Studio instances in `list_roblox_studios` (the client windows do not run code through MCP; the server window does). `StudioTestService:EndTest(…)` in the server ends the test and closes them.
3. A 5-minute idle session with the code above printed no starter errors or warnings.

Before you rely on this list, run the playtest again after any change to saving, remotes, purchases, settings, loading or UI.
