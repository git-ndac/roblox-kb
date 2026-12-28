--!strict
-- Groups error messages that differ only in details (numbers, names, paths),
-- and caps how many groups are tracked so memory can't grow without limit.
-- Pure, so Lune can test it.

local ErrorKey = {}
ErrorKey.__index = ErrorKey

local MAX_LENGTH = 80

-- "Workspace.Player123.Tool:12: attempt to index nil with 'Ammo'" -> "#:#: attempt to index nil with #"
function ErrorKey.normalize(message: string): string
	local key = message
	key = string.gsub(key, "%b''", "#") -- 'quoted'
	key = string.gsub(key, '%b""', "#") -- "quoted"
	key = string.gsub(key, "[%w_]+%.[%w_%.]+", "#") -- Instance.Paths.Like.This
	key = string.gsub(key, "%-?%d+%.?%d*", "#") -- numbers
	key = string.gsub(key, "%s+", " ")
	return string.sub(key, 1, MAX_LENGTH)
end

export type Counter = typeof(setmetatable(
	{} :: { maxKeys: number, counts: { [string]: number }, size: number },
	ErrorKey
))

function ErrorKey.newCounter(maxKeys: number): Counter
	return setmetatable({ maxKeys = maxKeys, counts = {}, size = 0 }, ErrorKey)
end

-- Counts one error and returns the key it was counted under ("other" once full).
function ErrorKey.add(self: Counter, message: string): string
	local key = ErrorKey.normalize(message)
	if self.counts[key] == nil then
		if self.size >= self.maxKeys then
			key = "other"
		else
			self.size += 1
		end
	end
	self.counts[key] = (self.counts[key] or 0) + 1
	return key
end

-- Returns the count for a key and resets it to 0.
function ErrorKey.take(self: Counter, key: string): number
	local count = self.counts[key] or 0
	if self.counts[key] ~= nil then
		self.counts[key] = 0
	end
	return count
end

return ErrorKey
