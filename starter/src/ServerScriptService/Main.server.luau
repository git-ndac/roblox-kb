--!strict
-- Server entry point. Requiring a module only defines it; work starts in start().
-- Order matters: later modules use earlier ones.

local ServerScriptService = game:GetService("ServerScriptService")

local DebugFlags = require(ServerScriptService.DebugFlags)
local ErrorWatch = require(ServerScriptService.ErrorWatch)
local PlayerData = require(ServerScriptService.PlayerData)
local Net = require(ServerScriptService.Net)
local SettingsServer = require(ServerScriptService.SettingsServer)
local Purchases = require(ServerScriptService.Purchases)
local Analytics = require(ServerScriptService.Analytics)

DebugFlags.start()
ErrorWatch.start()
Net.start() -- before PlayerData, so remotes exist when the first player's data loads
SettingsServer.start() -- connects to PlayerData.onChanged before any load finishes
Purchases.start()
Analytics.start()
PlayerData.start()
