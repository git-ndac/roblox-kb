# Networking and anti-exploit basics

*Checked 25 Dec 2026 against Roblox's docs source.*

## Key takeaways
- Assume a cheater can read every client script and call any remote with any arguments at any speed. That is [Roblox's stated model](https://github.com/Roblox/creator-docs/blob/main/content/en-us/scripting/security/client-server-boundary.md).
- Clients send **intent** ("buy sword"), never **results** ("I paid 10, give sword").
- Every remote handler: rate limit → types → values → context → act.
- Good design beats cheat detection. Never ban on a client-side check alone.
- Plain RemoteEvents are enough to start. Fast combat, racing or sports games should look at **server authority**.

## Choosing a channel

| Tool | Use for | Watch out |
|---|---|---|
| `RemoteEvent` | Most messages | Reliable and ordered |
| `UnreliableRemoteEvent` | Frequent cosmetic updates | May drop or reorder; payloads over 1,000 bytes are dropped |
| `RemoteFunction` client → server | Request needing an answer | Yields |
| `RemoteFunction` server → client | **Avoid** | A client can error or never answer |
| Attributes, replicated instances | State everyone may see | Server sets it, clients read it |

Clients are limited to roughly 500 requests per second per remote type ([docs](https://github.com/Roblox/creator-docs/blob/main/content/en-us/reference/engine/classes/RemoteEvent.yaml)). That is far too high to protect your game logic, so add your own limits. Tables lose metatables in transit, non-string keys can change, and lists with gaps break.

## A handler you can copy
Our own sketch, not run in Studio:

```lua
--!strict
local MAX_QUANTITY = 99

buyItem.OnServerEvent:Connect(function(player: Player, itemId: unknown, quantity: unknown)
	-- 1. Rate limit
	if not limiter.allow(player) then return end
	-- 2. Types
	if typeof(itemId) ~= "string" or typeof(quantity) ~= "number" then return end
	-- 3. Values: finite, whole, in range
	if not math.isfinite(quantity) or quantity % 1 ~= 0 then return end
	if quantity < 1 or quantity > MAX_QUANTITY then return end
	-- 4. Context: does it exist, is it allowed now, is the player near the shop?
	local item = ShopConfig[itemId]
	if not item or not isNearShop(player) then return end
	local data = PlayerData.get(player)
	if not data then return end
	-- 5. Act with the server's price, no yields in between
	local cost = item.price * quantity
	if data.coins < cost then return end
	data.coins -= cost
	data.items[itemId] = (data.items[itemId] or 0) + quantity
end)
```

Why each part matters:
- **NaN** (`0/0`) makes every `<` and `>` comparison false, so it slips past range checks. Use `math.isfinite`.
- **Negative quantity** turns a purchase into free money.
- **Instances:** check `typeof(x) == "Instance"` *and* `x:IsDescendantOf(expectedFolder)`. A table can imitate one.

Simple limiter (a token bucket allowing 5 actions per 10 seconds):

```lua
--!strict
local Players = game:GetService("Players")
local CAPACITY, REFILL_PER_SECOND = 5, 0.5
local buckets: {[Player]: {tokens: number, last: number}} = {}

local limiter = {}
function limiter.allow(player: Player): boolean
	local now = os.clock()
	local bucket = buckets[player] or {tokens = CAPACITY, last = now}
	bucket.tokens = math.min(CAPACITY, bucket.tokens + (now - bucket.last) * REFILL_PER_SECOND)
	bucket.last = now
	buckets[player] = bucket
	if bucket.tokens < 1 then return false end
	bucket.tokens -= 1
	return true
end
Players.PlayerRemoving:Connect(function(player) buckets[player] = nil end)
return limiter
```

## Things that look safe but aren't
- **ProximityPrompt:** only `Triggered` has a server distance check. **ClickDetector** has none. Check distance yourself ([docs](https://github.com/Roblox/creator-docs/blob/main/content/en-us/scripting/security/client-server-boundary.md)).
- **`Touched`:** a player controls the physics of their own character and nearby loose parts, so touches can be faked ([ownership](https://github.com/Roblox/creator-docs/blob/main/content/en-us/scripting/security/network-ownership.md)). Check position and cooldown on the server.
- **Hidden UI or disabled buttons.** The remote still works.
- **Unlisted places in your game.** Clients can teleport to them. Set *Secure within universe only* ([docs](https://github.com/Roblox/creator-docs/blob/main/content/en-us/scripting/security/access-control.md)).
- **Free models.** Hidden scripts can hand control to strangers. Read every script, look for code pushed far off-screen, and consider Roblox's beta sandboxing ([docs](https://github.com/Roblox/creator-docs/blob/main/content/en-us/scripting/security/third-party-vulnerabilities.md)). We would also search for `require(` with a number, `getfenv` and `loadstring` (our advice).

## Combat and movement
Client-reported hits: let the client show effects instantly, then have the server check fire rate, ammo, distance, line of sight, team and whether both players are alive. Allow some tolerance for lag; Roblox puts typical latency at [100-300 ms](https://github.com/Roblox/creator-docs/blob/main/content/en-us/projects/client-server.md).

For movement, prefer correcting (move the player back) to kicking. Lag, launch pads and teleports cause false alarms. Roblox suggests [building suspicion over several signals](https://github.com/Roblox/creator-docs/blob/main/content/en-us/scripting/security/server-side-detection.md).

**Server authority** (`Workspace.AuthorityMode = Server`) runs the simulation on the server while clients predict and correct. Roblox aims it at [shooters, racing, sports and combat](https://github.com/Roblox/creator-docs/blob/main/content/en-us/projects/server-authority/index.md). It turns on several other systems, needs gameplay code written for it, and may cost more server CPU. Decide **before** building core movement. **Conflict:** one [docs page](https://github.com/Roblox/creator-docs/blob/main/content/en-us/scripting/security/network-ownership.md) still calls it beta, while a [DevForum announcement](https://devforum.roblox.com/t/full-release-ship-fair-and-competitive-games-with-server-authority/4727993) launched it for all games on 9 July 2026. A tycoon or simulator doesn't need it.

## When to use a networking library
Zap, Blink and ByteNet pack data into compact buffers. Consider one when the MicroProfiler or network stats show remotes are the bottleneck. Zap and Blink also generate type checks, but **type checks are not game-rule checks**: `quantity = 99` is a valid number whether or not the player can afford it. Published speed comparisons come mostly from the libraries' own authors.

## Test it
- [ ] Studio's Network Simulation with 50-150 ms added each way ([docs](https://github.com/Roblox/creator-docs/blob/main/content/en-us/projects/client-server.md)). Studio has no lag by default.
- [ ] *Server & Clients* mode with two players.
- [ ] Every remote called from the client with nil, wrong types, NaN, infinity, negatives, huge strings, someone else's item.
- [ ] Every remote called 50 times in a second.
- [ ] Two players grabbing the same item at once.

## Common mistakes
- Validating on the client "because it already checks the price".
- `FireServer(damage)`.
- Relying on type annotations; they vanish at run time.
- Spending weeks on an anti-cheat before the game is fun.

## Gaps
No independent, current benchmark of networking libraries was found.

## Sources
[Client-server boundary](https://github.com/Roblox/creator-docs/blob/main/content/en-us/scripting/security/client-server-boundary.md) · [Defensive design](https://github.com/Roblox/creator-docs/blob/main/content/en-us/scripting/security/defensive-design.md) · [Server-side detection](https://github.com/Roblox/creator-docs/blob/main/content/en-us/scripting/security/server-side-detection.md) · [Third-party vulnerabilities](https://github.com/Roblox/creator-docs/blob/main/content/en-us/scripting/security/third-party-vulnerabilities.md) · [Remote events](https://github.com/Roblox/creator-docs/blob/main/content/en-us/scripting/events/remote.md) · [Server authority](https://github.com/Roblox/creator-docs/blob/main/content/en-us/projects/server-authority/index.md)
