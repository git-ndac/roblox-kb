---
name: roblox-studio-mcp-windows
description: How Claude Code is connected to Roblox Studio on this Windows machine, what the Studio MCP can and cannot run, and Roblox API facts checked for the starter project. Use when connecting to Studio, playtesting the starter through MCP, or writing starter code that uses analytics, testing or purchase APIs.
---

# Roblox Studio MCP on this Windows machine

## Connection
- The official plugin is named `roblox-studio` (display name "Roblox Studio", v0.2.3). Its repo has no `.claude-plugin/marketplace.json`, so `/plugin` search may not find it. (https://raw.githubusercontent.com/Roblox/roblox-studio-agent-plugin/main/.claude-plugin/plugin.json; 404 on marketplace.json, 2026-12-27)
- The plugin's Windows server runs `cmd.exe /c "cd /d %LOCALAPPDATA%\Roblox && .\mcp.bat"`. (same plugin.json)
- `C:\Users\caden\AppData\Local\Roblox\mcp.bat` exists and starts `StudioMCP.exe` from the current Studio version folder. (read 2026-12-27)
- Registered manually: `claude mcp add --scope user Roblox_Studio -- 'C:\Users\caden\AppData\Local\Roblox\mcp.bat'`. Tools are then named `mcp__Roblox_Studio__<tool>`. Don't also install the plugin: two registrations duplicate tools. (ran 2026-12-27; duplicate warning from 04-engineering-and-tools/claude-code-workflow.md:35)
- A new server needs `/mcp` → Reconnect or a restart (`claude --continue`) before its tools appear.
- Studio side: Assistant → … → Settings → MCP Servers → "Enable Studio as MCP server". (04-engineering-and-tools/claude-code-workflow.md:32)

## Limits that shape tests
- `StudioTestService:ExecuteMultiplayerTestAsync`, `ExecutePlayModeAsync` and `ExecuteRunModeAsync` need PluginSecurity. (https://github.com/Roblox/creator-docs/blob/main/content/en-us/reference/engine/classes/StudioTestService.yaml)
- MCP `execute_luau` (Edit) CAN call `ExecuteMultiplayerTestAsync(2, …)`; run it inside `task.spawn` because it yields until the test ends. After about 30 s the server and each client show up in `list_roblox_studios` as their own instances. The server instance runs `execute_luau` in its Server context; the Server context of a client window does not answer. `StudioTestService:EndTest(…)` in the server ends the test. (ran in Studio 0.751, 2026-12-27; starter/TESTED.md)
- `start_stop_play` starts one client. (04-engineering-and-tools/claude-code-workflow.md:96)
- Device presets: `StudioDeviceSimulatorService:SetDeviceAsync(id)` in Edit before `start_stop_play`, then `screen_capture` the Client. Restore with `StopSimulationAsync()`. A preset doesn't change `UserInputService.PreferredInput`, so gamepad checks still need the Controller Emulator. Load the `rbx-device-simulator-lua` Studio skill first. (ran 2026-12-27)
- `user_mouse_input` coordinates are viewport pixels: add the 58 px top-bar inset to a GuiObject's `AbsolutePosition` only if its ScreenGui ignores the inset; otherwise click `AbsolutePosition + AbsoluteSize/2` as is, or pass `instance_path`. (ran 2026-12-27)
- The starter place has no floor: anything that depends on the character standing (proximity, camera distance) needs a temporary floor part. (ran 2026-12-27)
- Studio uses live data stores when API access is on. Test in a separate experience or a local file. (04-engineering-and-tools/claude-code-workflow.md:85)

## APIs checked in creator-docs (2026-12-27)
- AnalyticsService current methods: `LogCustomEvent`, `LogEconomyEvent`, `LogFunnelStepEvent`, `LogOnboardingFunnelStepEvent`, `LogProgressionEvent` (+ Start/Complete/Fail), `LogJourneyEvent`. `Fire*` methods are deprecated. (https://github.com/Roblox/creator-docs/blob/main/content/en-us/reference/engine/classes/AnalyticsService.yaml)
- `MarketplaceService.ProcessReceipt` is the purchase callback. (MarketplaceService.yaml, line 2290)
- ProfileStore API: `ProfileStore.New(name, template)`, `:StartSessionAsync(key, params)`, `profile:Reconcile()`, `profile:EndSession()`, `profile.OnSessionEnd`, `store.Mock`. Single ModuleScript (`ProfileStore.luau` at the repo root), Apache-2.0, last commit 2025-07-31. (https://github.com/MadStudioRoblox/ProfileStore, via research 2026-12-27)
- ProfileStore uses mock storage when `DataStoreState ~= "Access"` ("Used when API access is disabled"). (ProfileStore.luau:596, read 2026-12-27)
- Developer products: either call `profile:Save()` then return `PurchaseGranted`, or keep a PurchaseId cache (size 100) in `Data`, grant and record together, and return `PurchaseGranted` once the ID is in `profile.LastSavedData`. (https://github.com/MadStudioRoblox/ProfileStore/blob/main/docs/devproducts/index.md, lines 22-27, 98-136)
- `Sound.SoundId` is not deprecated; `AudioPlayer.AssetId` is deprecated in favour of `AudioPlayer.Asset`. (creator-docs Sound.yaml / AudioPlayer.yaml, review 2026-12-27)
