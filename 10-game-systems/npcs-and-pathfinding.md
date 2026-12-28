# NPCs and pathfinding

*Checked 27 Dec 2026 against Roblox's docs source. Nothing here has been run in Studio unless it says so.*

## Key takeaways
- Move NPCs with `PathfindingService:CreatePath(params)`, then `path:ComputeAsync(start, goal)` in a `pcall`, then walk the waypoints with `Humanoid:MoveTo` ([docs][path]).
- Paths fail. Handle the failure (stand, pick another goal, retry later), and recompute when `path.Blocked` fires.
- Steer paths with `Costs`: material names, `PathfindingModifier` labels and `PathfindingLink` labels. `math.huge` means "never".
- Run each NPC as a small state machine on the server (Idle → Wander → Chase → Return), with a cap on how many recompute at once.
- The Character Controller Library, an alternative to the Humanoid state machine, is **beta**; don't build a first game on it ([docs][ccl]).

## Creating and computing a path
`CreatePath` takes agent parameters ([docs][path]):

| Parameter | Meaning |
|---|---|
| `AgentRadius`, `AgentHeight` | Size of the NPC (defaults 2 and 5 studs). Gaps smaller than these are treated as blocked |
| `AgentCanJump`, `AgentCanClimb` | Whether jumps (default yes) and climbing `TrussPart`s (default no) may be used |
| `WaypointSpacing` | Distance between waypoints (default 4); `math.huge` gives no in-between waypoints |
| `Costs` | Table of material names or labels → cost. Default 1; `math.huge` = not traversable |

`ComputeAsync` can error, so call it inside `pcall`, then check `path.Status == Enum.PathStatus.Success`.

**Limits** ([docs][path]):
- straight-line distance from start to goal at most 3,000 studs
- at most 20,000 nodes; big open worlds and mazes can hit this first
- fails if the agent can't fit or needs a jump it isn't allowed

## Walking the path
For each waypoint: if `waypoint.Action == Enum.PathWaypointAction.Jump`, make the humanoid jump; then `MoveTo(waypoint.Position)` and wait for `MoveToFinished`.

- `path.Blocked` gives the index of the blocked waypoint. If it's ahead of the NPC, stop and recompute.
- Give each `MoveTo` a timeout. If the NPC hasn't reached the waypoint, treat it as stuck and recompute.

## Steering paths

| Tool | Use |
|---|---|
| Material costs, e.g. `Costs = { Water = 20 }` | Prefer roads, avoid water |
| `PathfindingModifier` with a `Label`, then `Costs = { DangerZone = math.huge }` | Keep NPCs out of a region whatever its material |
| `PathfindingModifier` with `PassThrough` | Let paths go through something that would block them, such as a door |
| `PathfindingLink` between two attachments, with a `Label` | Custom moves: a boat, a ladder, a teleporter. Check the label in your waypoint loop |

Turn on navigation mesh visualisation in Studio to see what the engine thinks is walkable.

## A simple NPC brain
On the server, one loop for all NPCs is easier to cap than one loop each:

| State | Leaves when | Next |
|---|---|---|
| Idle | Timer ends | Wander |
| Wander | Player within aggro range | Chase |
| Chase | Player out of range, or no path | Return |
| Return | Back home | Idle |

- Recompute a chase path every 0.5–1 s, not every frame (our judgement).
- Spread recomputes so only a few NPCs compute in the same frame.
- Damage, loot and aggro are decided by the server, as with players ([networking and security](../04-engineering-and-tools/networking-and-security.md)).
- Lots of NPCs cost CPU and memory on phones; measure with the budgets in [performance](../04-engineering-and-tools/performance-low-end-mobile.md).

## Common mistakes
- No `pcall` around `ComputeAsync`.
- Ignoring `Blocked`, so NPCs walk into new walls forever.
- Recomputing every frame for every NPC.
- NPC damage decided by a client script.

## Gaps
No Roblox-published figure for how many pathfinding NPCs a server or phone handles. Measure in your own game.

## Sources
[Character pathfinding][path] · [Characters overview: Character Controller Library][ccl]

[path]: https://github.com/Roblox/creator-docs/blob/main/content/en-us/characters/pathfinding.md
[ccl]: https://github.com/Roblox/creator-docs/blob/main/content/en-us/characters/character-controller-library/index.md
