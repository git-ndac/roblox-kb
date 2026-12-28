--!strict
-- The client's copy of what the server says about this player (coins, settings).
-- The only listener for DataChanged; the HUD and menus read from here.
-- Never trust it for game rules: the server holds the truth.

local ReplicatedStorage = game:GetService("ReplicatedStorage")

local NetNames = require(ReplicatedStorage.Shared.NetNames)
local SettingsSchema = require(ReplicatedStorage.Shared.SettingsSchema)

export type View = { coins: number, settings: SettingsSchema.Settings }

local ClientState = {}

local current: View? = nil
local listeners: { (View) -> () } = {}

function ClientState.get(): View?
	return current
end

-- Calls `listener` now if data has arrived, and again after every change.
function ClientState.onChange(listener: (View) -> ())
	table.insert(listeners, listener)
	if current then
		task.spawn(listener, current)
	end
end

function ClientState.remote(name: string): RemoteEvent
	return ReplicatedStorage:WaitForChild("Net"):WaitForChild(name) :: RemoteEvent
end

function ClientState.start()
	ClientState.remote(NetNames.DataChanged).OnClientEvent:Connect(function(view: View)
		current = view
		for _, listener in listeners do
			task.spawn(listener, view)
		end
	end)
	-- In case the first push arrived before we connected.
	ClientState.remote(NetNames.RequestSync):FireServer()
end

return ClientState
