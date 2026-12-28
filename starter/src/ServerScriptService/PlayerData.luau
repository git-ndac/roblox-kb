--!strict
-- The only module that touches saved data. Everything else calls get() or update().
-- Built on ProfileStore (vendored in Packages/, Apache-2.0), which locks each save to
-- one server so hopping servers can't lose or duplicate data.
--
-- On join: start session -> refuse newer saves -> migrate -> Reconcile -> DataLoaded.
-- Never saves defaults over real data: a failed load kicks the player instead.

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")
local ServerScriptService = game:GetService("ServerScriptService")

local Config = require(ReplicatedStorage.Shared.Config)
local Migrations = require(ReplicatedStorage.Shared.Migrations)
local SessionGate = require(ReplicatedStorage.Shared.SessionGate)
local SettingsSchema = require(ReplicatedStorage.Shared.SettingsSchema)
local DebugFlags = require(ServerScriptService.DebugFlags)
local ProfileStore = require(ServerScriptService.Packages.ProfileStore)

export type Data = {
	version: number,
	coins: number,
	settings: SettingsSchema.Settings,
	receipts: { string },
}

export type PublicView = { coins: number, settings: SettingsSchema.Settings }

-- New players start with this. Reconcile copies any field an old save is missing.
local TEMPLATE: Data = {
	version = Migrations.CURRENT,
	coins = Config.StartingCoins,
	settings = SettingsSchema.defaults(),
	receipts = {},
}

local PlayerData = {}

local store = ProfileStore.New(Config.DataStoreName, TEMPLATE :: any) -- :: any: ProfileStore types cannot express optional fields
local profiles: { [Player]: any } = {} -- ProfileStore profiles; its types are loose
local gate = SessionGate.new()
local changedListeners: { (Player, PublicView) -> () } = {}

local function publicView(data: Data): PublicView
	return { coins = data.coins, settings = table.clone(data.settings) }
end

local function fireChanged(player: Player, data: Data)
	local view = publicView(data)
	for _, listener in changedListeners do
		task.spawn(listener, player, view)
	end
end

local function onPlayerAdded(player: Player)
	local userId = player.UserId
	local token = gate:begin(userId)
	local function stale(): boolean
		return not gate:isCurrent(userId, token) or player.Parent ~= Players
	end

	if DebugFlags.delayDataSeconds > 0 then
		task.wait(DebugFlags.delayDataSeconds)
	end
	if DebugFlags.forceLoadFailure then
		player:Kick("Couldn't load your data. Please rejoin. (Studio debug: ForceLoadFailure)")
		return
	end
	if stale() then
		return
	end

	local profile = store:StartSessionAsync(`User_{userId}`, { Cancel = stale })
	if profile == nil then
		if not stale() then
			player:Kick("Couldn't load your data. Please rejoin.")
		end
		return
	end
	if stale() then
		profile:EndSession()
		return
	end

	-- Check the version before anything can change the data.
	local status = Migrations.check(profile.Data)
	if status == "newer" or status == "invalid" then
		-- Saved by a newer server, or damaged. Don't touch it; ask the player to rejoin.
		warn(`[PlayerData] {userId}: save status '{status}', not loading`)
		profile:EndSession()
		player:Kick("This server is being updated. Please rejoin in a minute.")
		return
	end
	if status == "migrate" then
		Migrations.apply(profile.Data)
	end
	profile:Reconcile()
	profile:AddUserId(userId) -- lets Roblox data deletion requests find this save

	profile.OnSessionEnd:Connect(function()
		print(`[PlayerData] session ended: {userId}`)
		profiles[player] = nil
		if player.Parent == Players then
			player:Kick("Your data was opened on another server. Please rejoin.")
		end
	end)

	profiles[player] = profile
	player:SetAttribute("DataLoaded", true)
	fireChanged(player, profile.Data)
end

local function onPlayerRemoving(player: Player)
	gate:leave(player.UserId)
	local profile = profiles[player]
	profiles[player] = nil
	if profile ~= nil then
		profile:EndSession()
	end
end

-- Read-only view of a loaded player's data, or nil while loading.
-- Don't keep the table: change data only through update().
function PlayerData.get(player: Player): Data?
	local profile = profiles[player]
	return if profile then profile.Data else nil
end

-- The ProfileStore profile, for Purchases only (it needs LastSavedData and Save).
function PlayerData.getProfile(player: Player): any
	return profiles[player]
end

-- Changes a loaded player's data. `change` must not yield (no task.wait, no ...Async).
-- Returns false if the data isn't loaded. Clients are told about the change.
function PlayerData.update(player: Player, change: (data: Data) -> ()): boolean
	local profile = profiles[player]
	if profile == nil or not profile:IsActive() then
		return false
	end
	change(profile.Data)
	fireChanged(player, profile.Data)
	return true
end

function PlayerData.publicView(player: Player): PublicView?
	local data = PlayerData.get(player)
	return if data then publicView(data) else nil
end

-- Called after load and after every update, with what clients may see.
function PlayerData.onChanged(listener: (Player, PublicView) -> ())
	table.insert(changedListeners, listener)
end

function PlayerData.start()
	if RunService:IsStudio() and Config.UseMockDataInStudio then
		store = (store :: any).Mock -- :: any because the type of .Mock differs; Studio never touches real saves
		print("[PlayerData] Studio: using mock data (Config.UseMockDataInStudio)")
	end
	Players.PlayerAdded:Connect(onPlayerAdded)
	Players.PlayerRemoving:Connect(onPlayerRemoving)
	-- Players who joined before this ran (common in Studio play tests).
	for _, player in Players:GetPlayers() do
		task.spawn(onPlayerAdded, player)
	end
end

return PlayerData
