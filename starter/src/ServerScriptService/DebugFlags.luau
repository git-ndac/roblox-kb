--!strict
-- Applies Config.Debug only in Studio, so a forgotten debug value can never reach players.

local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")

local Config = require(ReplicatedStorage.Shared.Config)

local DebugFlags = {
	forceLoadFailure = false,
	delayDataSeconds = 0,
}

function DebugFlags.start()
	if not RunService:IsStudio() then
		return
	end
	DebugFlags.forceLoadFailure = Config.Debug.ForceLoadFailure
	DebugFlags.delayDataSeconds = Config.Debug.DelayDataSeconds
	if DebugFlags.forceLoadFailure or DebugFlags.delayDataSeconds > 0 then
		warn(
			`[DebugFlags] Studio debug on: ForceLoadFailure={DebugFlags.forceLoadFailure}, DelayDataSeconds={DebugFlags.delayDataSeconds}`
		)
	end
end

return DebugFlags
