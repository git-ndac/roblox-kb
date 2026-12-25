# Architecture and Luau

*Checked 25 Dec 2026 against Roblox's docs source.*

## Key takeaways
- Every player's device runs its own copy of the game. The server holds the truth; clients show it and send requests.
- Use **one server entry script and one client entry script**. Put everything else in ModuleScripts with a `start()` function.
- Attach behaviour to objects with **CollectionService tags**, not scripts pasted into parts.
- Turn on `--!strict` from day one. It is the cheapest reviewer you will get for AI-written code.
- You do not need a framework.

## Who runs what (Official)

| Container | Runs or holds | Players can read it? |
|---|---|---|
| `ServerScriptService` | Server code | No |
| `ServerStorage` | Server-only assets, maps, templates | No |
| `ReplicatedStorage` | Shared modules, client code, RemoteEvents | **Yes, all of it, and it is all downloaded** |
| `ReplicatedFirst` | Loading screen only | Yes |
| `StarterPlayerScripts`, `StarterGui` | Copied to each player | Yes |
| `Workspace` | The 3D world | Yes, whatever has replicated |

Exploiters can [decompile client-visible scripts](https://github.com/Roblox/creator-docs/blob/main/content/en-us/scripting/security/access-control.md), so treat anything replicated as public.

Roblox's [script location guide](https://github.com/Roblox/creator-docs/blob/main/content/en-us/scripting/locations.md) recommends a `Script` with **RunContext Server** in ServerScriptService and one with **RunContext Client** in ReplicatedStorage. Don't put a Client-context Script in a Starter container: it runs twice, once in the original and once in the copy.

## A structure that scales for one person

```text
src/
  ServerScriptService/
    Main.server.luau        -- requires modules, then calls start() on each
    PlayerData.luau         -- the only module that touches saves
    ShopServer.luau
  ReplicatedStorage/
    Main.client.luau
    ShopClient.luau         -- UI and requests
    ShopConfig.luau         -- prices both sides may read
    Remotes.model.json      -- or create the remotes in Studio
```

Organise **by feature** (Shop, Pets, Rounds) and split each into server, client and shared config. Roblox's [Boneheads](https://github.com/Roblox/resources/tree/main/experiences/boneheads) sample uses the same idea with `*Server` and `*Client` suffixes.

Entry script:

```lua
--!strict
local ServerScriptService = game:GetService("ServerScriptService")

local PlayerData = require(ServerScriptService.PlayerData)
local ShopServer = require(ServerScriptService.ShopServer)

-- Load everything first, then start, so modules can safely refer to each other.
PlayerData.start()
ShopServer.start()
```

Rules that keep it healthy:
- Requiring a module only defines things. Work begins in `start()`.
- Dependencies point one way: `ShopServer` → `PlayerData`, never back. If two modules need each other, move the shared part to a third.
- A module is loaded separately on the server and on each client. Changing a table on one side **does not** change it on the other.
- Tunable numbers live in config modules, so balancing doesn't touch logic.

## Patterns worth knowing

| Pattern | Use for | Notes |
|---|---|---|
| Single-script entry | Everything | Clear start order |
| Tags + setup/cleanup | Coins, doors, hazards, NPCs | Handle `GetTagged`, `GetInstanceAddedSignal` **and** the removed signal. Works with streaming |
| Attributes | Small replicated values on an object | Fine for `Price` or `IsOpen`; not for secrets |
| State machine | Rounds, NPC behaviour | One variable, named states, explicit transitions. See [npc-state-machine](https://github.com/Roblox/resources/tree/main/experiences) |
| Cleanup object (Trove, Janitor) | Anything with connections | One call destroys everything |
| Entity component system | Thousands of similar things | Powerful, but more to learn and review. Skip at first |

Tag example:

```lua
--!strict
local CollectionService = game:GetService("CollectionService")
local TAG = "Hazard"
local connections: {[Instance]: RBXScriptConnection} = {}

local function setUp(instance: Instance)
	if not instance:IsA("BasePart") or connections[instance] then return end
	connections[instance] = instance.Touched:Connect(function(hit: BasePart)
		local character = hit.Parent
		local humanoid = character and character:FindFirstChildOfClass("Humanoid")
		if humanoid then humanoid.Health = 0 end
	end)
end

local function cleanUp(instance: Instance)
	local connection = connections[instance]
	if connection then
		connection:Disconnect()
		connections[instance] = nil
	end
end

local Hazards = {}
function Hazards.start()
	CollectionService:GetInstanceAddedSignal(TAG):Connect(setUp)
	CollectionService:GetInstanceRemovedSignal(TAG):Connect(cleanUp)
	for _, instance in CollectionService:GetTagged(TAG) do setUp(instance) end
end
return Hazards
```

## Typed Luau
Modes are `--!nocheck`, `--!nonstrict` and `--!strict` ([docs](https://github.com/Roblox/creator-docs/blob/main/content/en-us/luau/type-checking.md)). `Workspace.LuauTypeCheckMode` sets the default.

```lua
export type Item = { id: string, price: number, limited: boolean? }

local function findItem(items: {[string]: Item}, id: string): Item?
	return items[id]
end
```

- The `?` makes "might be nil" visible, and strict mode makes you handle it. That suits Roblox, where players leave and parts vanish.
- **Types are not checked at run time.** `function(player: Player, amount: number)` on a remote does not stop a client sending a string. Declare remote arguments as `unknown` and check them.
- `:: any` switches checking off. Search for it in every AI diff.

## Yielding, the source of quiet bugs
`task.wait`, `WaitForChild`, `InvokeServer` and methods ending in `Async` pause the current thread while other code runs. After any yield, assume the world changed: re-check that the player is still in the game and the balance is still enough.

```lua
-- Unsafe: two quick requests can both pass the check
if data.coins >= price then
	logPurchaseAsync(player)   -- yields here
	data.coins -= price
end

-- Safe: check and change together, then do slow work
if data.coins >= price then
	data.coins -= price
	logPurchaseAsync(player)
end
```

## Common mistakes
- A script inside every coin, so one fix means editing 200 copies.
- Secrets, drop-rate tricks or admin lists in ReplicatedStorage.
- A LocalScript changing currency, then wondering why the server disagrees.
- `WaitForChild` everywhere on the server, hiding a wrong path.
- Adopting Knit from an old tutorial. It was [archived in July 2024](https://github.com/Sleitnick/Knit).

## Sources
[Script locations](https://github.com/Roblox/creator-docs/blob/main/content/en-us/scripting/locations.md) · [Client-server runtime](https://github.com/Roblox/creator-docs/blob/main/content/en-us/projects/client-server.md) · [Type checking](https://github.com/Roblox/creator-docs/blob/main/content/en-us/luau/type-checking.md) · [Access control](https://github.com/Roblox/creator-docs/blob/main/content/en-us/scripting/security/access-control.md) · [Plant reference project](https://github.com/Roblox/creator-docs/blob/main/content/en-us/resources/plant-reference-project.md) · [Boneheads](https://github.com/Roblox/resources/tree/main/experiences/boneheads)

Code samples here are our own and have not been run in Studio.
