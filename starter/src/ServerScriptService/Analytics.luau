--!strict
-- Thin wrapper over AnalyticsService (current Log* methods; the Fire* ones are deprecated).
-- Every call is protected: analytics must never break gameplay.
-- Events show in the Creator Hub under Analytics; see the knowledge base page
-- 05-monetization-and-growth/analytics-and-benchmarks.md for what to log.

local AnalyticsService = game:GetService("AnalyticsService")
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local Config = require(ReplicatedStorage.Shared.Config)

local Analytics = {}

local stepsLogged: { [Player]: { [string]: boolean } } = {}

local function safely(what: string, fn: () -> ())
	local ok, err = pcall(fn)
	if not ok then
		warn(`[Analytics] {what} failed: {err}`)
	end
end

-- Logs an onboarding funnel step once per player per server. Steps are listed in Config.Funnel.
function Analytics.funnelStep(player: Player, stepName: string)
	local index = table.find(Config.Funnel, stepName)
	if index == nil then
		warn(`[Analytics] unknown funnel step {stepName}; add it to Config.Funnel`)
		return
	end
	local logged = stepsLogged[player]
	if logged == nil then
		logged = {}
		stepsLogged[player] = logged
	end
	if logged[stepName] then
		return
	end
	logged[stepName] = true
	safely("funnel step", function()
		AnalyticsService:LogOnboardingFunnelStepEvent(player, index, stepName)
	end)
end

-- Logs currency coming in (Source) or going out (Sink).
function Analytics.economy(
	player: Player,
	flow: Enum.AnalyticsEconomyFlowType,
	amount: number,
	endingBalance: number,
	transactionType: Enum.AnalyticsEconomyTransactionType,
	itemSku: string
)
	safely("economy event", function()
		AnalyticsService:LogEconomyEvent(
			player,
			flow,
			Config.Currency,
			amount,
			endingBalance,
			transactionType.Name,
			itemSku
		)
	end)
end

function Analytics.custom(player: Player, eventName: string, value: number?)
	safely("custom event", function()
		AnalyticsService:LogCustomEvent(player, eventName, value or 1)
	end)
end

function Analytics.start()
	Players.PlayerAdded:Connect(function(player)
		Analytics.funnelStep(player, "Joined")
	end)
	for _, player in Players:GetPlayers() do
		Analytics.funnelStep(player, "Joined")
	end
	Players.PlayerRemoving:Connect(function(player)
		stepsLogged[player] = nil
	end)
end

return Analytics
