--!strict
-- Every tunable number in one place, so balancing never touches logic.
-- Pure data plus a validate() check. No Roblox globals: Lune loads this file.
-- Both server and client can read it, so never put secrets here.

export type RateLimit = { capacity: number, perSecond: number }

local Config = {}

Config.Currency = "Coins"
Config.StartingCoins = 0

-- Saving
Config.DataStoreName = "PlayerData_v1"
Config.UseMockDataInStudio = true -- Studio never touches real saves unless you set this false
Config.ReceiptCacheSize = 100 -- recent purchase IDs kept per player
Config.ReceiptSaveWaitSeconds = 60 -- longest wait for a save before Roblox is asked to retry

-- Client
Config.LoadingSlowSeconds = 15 -- loading screen says "Still loading" after this

-- Rate limits per player: capacity = burst size, perSecond = refill speed
Config.RateLimits = {
	SaveSettings = { capacity = 5, perSecond = 2 },
	RequestSync = { capacity = 1, perSecond = 0.2 },
} :: { [string]: RateLimit }

-- Onboarding funnel, logged once per player each. Rename to match your first five minutes.
Config.Funnel = { "Joined", "DataLoaded", "ChangedSettings", "FirstPurchase" }

-- Sound asset IDs ("rbxassetid://123"). nil = silent. Only use sounds you have the right to use.
Config.Sounds = {
	Click = nil :: string?,
	Music = nil :: string?,
}

-- Studio-only debug values. ServerScriptService.DebugFlags ignores them outside Studio.
Config.Debug = {
	ForceLoadFailure = false, -- kick every player as if loading failed
	DelayDataSeconds = 0, -- wait this long before loading data
}

-- Returns a list of problems. Empty means valid. Run by the unit tests.
function Config.validate(): { string }
	local problems = {}
	local function check(condition: boolean, message: string)
		if not condition then
			table.insert(problems, message)
		end
	end
	check(
		Config.StartingCoins >= 0 and Config.StartingCoins % 1 == 0,
		"StartingCoins must be a whole number >= 0"
	)
	check(#Config.DataStoreName > 0 and #Config.DataStoreName <= 50, "DataStoreName must be 1-50 characters")
	check(Config.ReceiptCacheSize >= 10, "ReceiptCacheSize should be at least 10")
	check(Config.LoadingSlowSeconds > 0, "LoadingSlowSeconds must be positive")
	for name, limit in Config.RateLimits do
		check(
			limit.capacity >= 1 and limit.perSecond > 0,
			`RateLimits.{name} needs capacity >= 1 and perSecond > 0`
		)
	end
	local seen = {}
	for _, step in Config.Funnel do
		check(seen[step] == nil, `Funnel step {step} appears twice`)
		seen[step] = true
	end
	return problems
end

return Config
