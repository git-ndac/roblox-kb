# Saving player data

*Checked 25 Dec 2026. Limits change; re-check the linked page before relying on a number.*

## Key takeaways
- Use **[ProfileStore](https://github.com/MadStudioRoblox/ProfileStore)** (Apache-2.0) rather than writing your own saving layer or asking AI to.
- One table per player under one key, loaded once, changed in memory, autosaved, saved on leave.
- **Never save after a failed load.** That is how one outage wipes an account.
- **Studio can write to live data.** Test saves in a separate game or with mock mode.
- Purchases: grant, save, confirm the save, and only then tell Roblox it is done.

## The model (Official)
From Roblox's [best practices](https://github.com/Roblox/creator-docs/blob/main/content/en-us/cloud-services/data-stores/best-practices.md): few data stores, one key per player such as `User_{UserId}`, related data together in one object. A predictable key also lets Roblox's [automated deletion requests](https://github.com/Roblox/creator-docs/blob/main/content/en-us/cloud-services/data-stores/right-to-be-forgotten.md) match a player's data by pattern.

Life of a session:
1. Player joins → load and take the **session lock**.
2. Fill in fields missing from older saves.
3. Gameplay changes the in-memory table only.
4. Autosave periodically, and right after purchases.
5. Player leaves or server closes → final save, release the lock.

**Session lock:** a marker saying which server owns the data. Without it, a player hopping servers can be loaded by server B before server A saves, which loses or duplicates items. Write the lock and data in the same `UpdateAsync` ([docs](https://github.com/Roblox/creator-docs/blob/main/content/en-us/cloud-services/data-stores/player-data-purchasing.md)).

## ProfileStore in practice
API from its [docs](https://github.com/MadStudioRoblox/ProfileStore/blob/main/docs/api.md). This is a sketch we wrote and have not run:

```lua
local Players = game:GetService("Players")
local RunService = game:GetService("RunService")
local ServerScriptService = game:GetService("ServerScriptService")
local ProfileStore = require(ServerScriptService.ProfileStore)

local TEMPLATE = { version = 1, coins = 0, items = {} }
local store = ProfileStore.New("PlayerData", TEMPLATE)
if RunService:IsStudio() then
	store = store.Mock -- never touches real data
end

local profiles = {}

local function onPlayerAdded(player)
	local profile = store:StartSessionAsync("User_" .. player.UserId, {
		Cancel = function() return player.Parent ~= Players end,
	})
	if profile == nil then
		player:Kick("Your data could not be loaded. Please rejoin.")
		return
	end
	profile:AddUserId(player.UserId)
	profile:Reconcile() -- adds new template fields to old saves
	profile.OnSessionEnd:Connect(function()
		profiles[player] = nil
		player:Kick("Your data was opened elsewhere. Please rejoin.")
	end)
	if player.Parent == Players then
		profiles[player] = profile
	else
		profile:EndSession()
	end
end

Players.PlayerAdded:Connect(onPlayerAdded)
for _, player in Players:GetPlayers() do task.spawn(onPlayerAdded, player) end

Players.PlayerRemoving:Connect(function(player)
	local profile = profiles[player]
	if profile then profile:EndSession() end
end)
```

Notes:
- Autosave runs every 300 seconds, so a server crash can lose a few minutes. Call `:Save()` after purchases, not after every coin.
- Store only plain data. `Vector3`, `CFrame`, Instances, NaN and tables mixing list and named keys [will not save](https://github.com/MadStudioRoblox/ProfileStore/blob/main/docs/troubleshooting/index.md).
- Loads slower than about 5 seconds usually mean a missing `EndSession()`.
- It is not meant for leaderboards or global state. Use ordered data stores or MemoryStore.
- `profile:IsActive()` holds only until the next yield. Check it immediately before a trade changes two profiles.
- Its last commit was in July 2025. With few open issues that looks stable rather than abandoned, but that is our reading.

## Changing the format later
Keep a `version` number and run small upgrade steps on load (1→2, 2→3), each a pure function you can unit test. Never rename or delete a field in place on live data without a copy. Old versions of a key are available for [30 days after being overwritten](https://github.com/Roblox/creator-docs/blob/main/content/en-us/cloud-services/data-stores/versioning-listing-and-caching.md), which is your rescue window.

## Developer products
Correct order in `ProcessReceipt` ([docs](https://github.com/Roblox/creator-docs/blob/main/content/en-us/cloud-services/data-stores/player-data-purchasing.md)):
1. Data not loaded → return `NotProcessedYet`. Roblox will ask again later.
2. `PurchaseId` already recorded → don't grant again.
3. Otherwise grant **and** record the ID in the same table with no yield between.
4. Save, and confirm the ID is in the saved copy (`LastSavedData` in ProfileStore).
5. Only then return `PurchaseGranted`.

ProfileStore's docs have a [worked version](https://github.com/MadStudioRoblox/ProfileStore/blob/main/docs/devproducts/index.md). Use the second approach there, which caches purchase IDs; the first can lose a purchase in a rare crash.

## Limits (Official)

| Limit | Value |
|---|---|
| Value size | 4,194,304 characters per key |
| Key, scope and store names | 50 characters |
| Standard reads per minute, whole game | 300 + 40 × concurrent players |
| Standard writes per minute, whole game | 300 + 20 × concurrent players |
| Throughput per key | 25 MB/min read, 4 MB/min write |
| Storage | 500 MB + 1 MB × lifetime players |
| Shutdown time (`BindToClose`) | 30 seconds |

`UpdateAsync` counts as a read and a write ([limits](https://github.com/Roblox/creator-docs/blob/main/content/en-us/cloud-services/data-stores/error-codes-and-limits.md)). **Conflict:** Roblox's [extended services page](https://github.com/Roblox/creator-docs/blob/main/content/en-us/cloud-services/extended-services.md) shows lower base numbers for some limits. Plan for the lower. One save every few minutes is nowhere near either.

Roblox's DevForum recap says the new storage limits took effect on 9 April 2026 and access limits rolled out in stages through 23 April ([weekly recap](https://devforum.roblox.com/t/weekly-recap-april-6-10-2026/4568634)).

## If you must use DataStoreService directly
Wrap calls in `pcall`; retry with growing, randomised delays and a cap; keep requests for one key in order; prefer `UpdateAsync` to `SetAsync`; remember a call that errored [may still have written](https://github.com/Roblox/creator-docs/blob/main/content/en-us/cloud-services/data-stores/best-practices.md); save players in parallel on shutdown.

## Test checklist (dev game only)
- [ ] New player gets defaults; returning player gets their data.
- [ ] An old-format save upgrades correctly.
- [ ] Leave and rejoin within a few seconds: nothing lost or doubled.
- [ ] Two servers at once: the second waits or the first is kicked.
- [ ] Simulated load failure: no save happens and shops are blocked.
- [ ] Simulated save failure during a purchase: the item is neither lost nor granted twice.
- [ ] Server shutdown saves everyone.

## Common mistakes
| Mistake | Result |
|---|---|
| `data = result or DEFAULTS` after a failed `pcall` | Real progress overwritten |
| Saving only in `PlayerRemoving` | Lost on crash |
| Saving on every coin | Throttled |
| Separate keys for coins, pets, level | Half-saved states |
| DataStore2 from an old tutorial | Roblox [advises against it](https://github.com/Roblox/creator-docs/blob/main/content/en-us/cloud-services/data-stores/best-practices.md) for new games |

## Gaps
We could not open ProfileStore's DevForum thread, so field reports of problems are not covered. No measured data-loss rates by library were found.

## Sources
[Best practices](https://github.com/Roblox/creator-docs/blob/main/content/en-us/cloud-services/data-stores/best-practices.md) · [Player data and purchasing](https://github.com/Roblox/creator-docs/blob/main/content/en-us/cloud-services/data-stores/player-data-purchasing.md) · [Limits](https://github.com/Roblox/creator-docs/blob/main/content/en-us/cloud-services/data-stores/error-codes-and-limits.md) · [Versioning](https://github.com/Roblox/creator-docs/blob/main/content/en-us/cloud-services/data-stores/versioning-listing-and-caching.md) · [ProfileStore docs](https://github.com/MadStudioRoblox/ProfileStore/tree/main/docs)
