--!strict
-- Keeps clients in sync with their data, and saves settings they send.

local HttpService = game:GetService("HttpService")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")
local ServerScriptService = game:GetService("ServerScriptService")

local Config = require(ReplicatedStorage.Shared.Config)
local NetNames = require(ReplicatedStorage.Shared.NetNames)
local SettingsSchema = require(ReplicatedStorage.Shared.SettingsSchema)
local Analytics = require(ServerScriptService.Analytics)
local Net = require(ServerScriptService.Net)
local PlayerData = require(ServerScriptService.PlayerData)

local SettingsServer = {}

function SettingsServer.start()
	-- Push data after load and after every change, so the HUD never polls.
	PlayerData.onChanged(function(player, view)
		if player.Parent ~= nil then
			Net.fire(NetNames.DataChanged, player, view)
		end
		if RunService:IsStudio() then
			-- Studio only: lets a playtest read the server's numbers from any context.
			player:SetAttribute("DebugCoins", view.coins)
			player:SetAttribute("DebugSettings", HttpService:JSONEncode(view.settings))
		end
	end)

	-- A client that connected after the first push asks again. Before load there's nothing to
	-- send; the push after load reaches it then.
	Net.on(NetNames.RequestSync, {
		rate = Config.RateLimits.RequestSync,
		validate = Net.noArguments,
	}, function(player)
		local view = PlayerData.publicView(player)
		if view then
			Net.fire(NetNames.DataChanged, player, view)
		end
	end)

	Net.on(NetNames.SaveSettings, {
		rate = Config.RateLimits.SaveSettings,
		validate = function(...)
			if select("#", ...) ~= 1 then
				return false, nil
			end
			return SettingsSchema.validate((...))
		end,
	}, function(player, settings: SettingsSchema.Settings)
		local saved = PlayerData.update(player, function(data)
			data.settings = settings
		end)
		if saved then
			Analytics.funnelStep(player, "ChangedSettings")
		end
	end)
end

return SettingsServer
