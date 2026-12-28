--!strict
-- Groups repeated server errors and writes one summary warning per group per minute,
-- so the Creator Hub Error Report (Monitoring > Error Report) shows how often each happens.
-- Uses warn, not analytics: LogCustomEvent needs a Player and server errors have none.

local ReplicatedStorage = game:GetService("ReplicatedStorage")
local ScriptContext = game:GetService("ScriptContext")

local ErrorKey = require(ReplicatedStorage.Shared.ErrorKey)

local ErrorWatch = {}

local WINDOW_SECONDS = 60
local MAX_KEYS = 50

local counter = ErrorKey.newCounter(MAX_KEYS)
local lastWarned: { [string]: number } = {}

local function onError(message: string)
	local key = ErrorKey.add(counter, message)
	local now = os.clock()
	local last = lastWarned[key]
	if last == nil or now - last >= WINDOW_SECONDS then
		lastWarned[key] = now
		warn(`[ErrorWatch] {key} x{ErrorKey.take(counter, key)} in the last {WINDOW_SECONDS}s`)
	end
end

function ErrorWatch.start()
	ScriptContext.Error:Connect(function(message: string)
		-- Never let the watcher raise its own error.
		pcall(onError, message)
	end)
end

return ErrorWatch
