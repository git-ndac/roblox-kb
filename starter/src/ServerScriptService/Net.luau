--!strict
-- Creates every RemoteEvent and wraps every client-to-server handler the same way:
-- rate limit -> validate -> handler. A handler never sees unchecked values.
-- See the knowledge base page 04-engineering-and-tools/networking-and-security.md.

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local NetNames = require(ReplicatedStorage.Shared.NetNames)
local RateLimiter = require(ReplicatedStorage.Shared.RateLimiter)

local Net = {}

-- Requests dropped by the rate limit or validation. Also mirrored as attributes on
-- ReplicatedStorage.Net (DroppedRateLimited, DroppedInvalid, DroppedFailed) so a
-- playtest can read them from any context.
Net.dropped = { rateLimited = 0, invalid = 0, failed = 0 }

local folder: Folder

local function countDrop(kind: "rateLimited" | "invalid" | "failed", attribute: string)
	Net.dropped[kind] += 1
	folder:SetAttribute(attribute, Net.dropped[kind])
end
local remotes: { [string]: RemoteEvent } = {}
local limiters: { RateLimiter.RateLimiter } = {}

function Net.start()
	folder = Instance.new("Folder")
	folder.Name = "Net"
	for _, name in NetNames :: { [string]: string } do
		local remote = Instance.new("RemoteEvent")
		remote.Name = name
		remote.Parent = folder
		remotes[name] = remote
	end
	folder.Parent = ReplicatedStorage
	Players.PlayerRemoving:Connect(function(player)
		for _, limiter in limiters do
			limiter:forget(player)
		end
	end)
end

export type Options = {
	rate: { capacity: number, perSecond: number },
	-- Receives the raw arguments. Returns (ok, value); only `value` reaches the handler.
	validate: (...unknown) -> (boolean, any),
}

-- Listens for a client-to-server event. Bad or too-fast requests are dropped silently:
-- answering would tell a cheater what the check looks for.
function Net.on(name: string, options: Options, handler: (player: Player, value: any) -> ())
	local remote = remotes[name]
	assert(remote, `Net.on: unknown remote {name}; add it to NetNames and call Net.start() first`)
	local limiter = RateLimiter.new(options.rate.capacity, options.rate.perSecond)
	table.insert(limiters, limiter)
	remote.OnServerEvent:Connect(function(player: Player, ...: unknown)
		if not limiter:allow(player, os.clock()) then
			countDrop("rateLimited", "DroppedRateLimited")
			return
		end
		local ok, value = options.validate(...)
		if not ok then
			countDrop("invalid", "DroppedInvalid")
			return
		end
		local ran, err = pcall(handler, player, value)
		if not ran then
			countDrop("failed", "DroppedFailed")
			warn(`[Net] {name} handler failed: {err}`)
		end
	end)
end

-- Sends a server-to-client event to one player.
function Net.fire(name: string, player: Player, payload: any)
	local remote = remotes[name]
	assert(remote, `Net.fire: unknown remote {name}`)
	remote:FireClient(player, payload)
end

-- For handlers that take no arguments: accepts only an empty call.
function Net.noArguments(...: unknown): (boolean, any)
	return select("#", ...) == 0, nil
end

return Net
