--!strict
-- Guards against a player leaving while their data is still loading.
-- Loading yields, so by the time it finishes the player may be gone or may have
-- rejoined. Pure: keyed by UserId, so Lune can test it.

local SessionGate = {}
SessionGate.__index = SessionGate

export type SessionGate = typeof(setmetatable(
	{} :: { tokens: { [number]: number }, next: number },
	SessionGate
))

function SessionGate.new(): SessionGate
	return setmetatable({ tokens = {}, next = 0 }, SessionGate)
end

-- Call when loading starts. Keep the token and check it after every yield.
function SessionGate.begin(self: SessionGate, userId: number): number
	self.next += 1
	self.tokens[userId] = self.next
	return self.next
end

-- Call when the player leaves. Any load still running for them becomes stale.
function SessionGate.leave(self: SessionGate, userId: number)
	self.tokens[userId] = nil
end

function SessionGate.isCurrent(self: SessionGate, userId: number, token: number): boolean
	return self.tokens[userId] == token
end

return SessionGate
