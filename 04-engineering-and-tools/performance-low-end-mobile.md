# Performance on low-end mobile

*Checked 25 Dec 2026 against Roblox's docs source.*

## Key takeaways
- Design for a 2-4 GB Android phone. About **65% of a typical game's players are on Android**, and about 60% of those have 2-4 GB of RAM ([Roblox, Official](https://github.com/Roblox/creator-docs/blob/main/content/en-us/performance-optimization/test-on-hardware.md)).
- Keep **streaming on** and write client code that copes with missing parts.
- Studio cannot tell you phone memory use. Buy or borrow one cheap phone and test 10-15 minutes at a time.
- Measure first: is it CPU scripts, rendering, memory or network? Each has different fixes.
- Slow leaks matter most on servers, because one server can run for a long time.

## Budgets

| Thing | Starting target | Status |
|---|---|---|
| Frame time | 16.67 ms (60 FPS) | Official |
| Draw calls | Under 1,000 | Roblox's *example* for a baseline device, not a rule ([source](https://github.com/Roblox/creator-docs/blob/main/content/en-us/performance-optimization/design.md)) |
| Triangles on screen | Under 1,000,000 | Same |
| Large textures | 512×512 or less | Official. 1024×1024 uses four times the memory ([source](https://github.com/Roblox/creator-docs/blob/main/content/en-us/performance-optimization/improve.md)) |
| Minor images | Under 256×256 | Official |
| Server memory available | 6.25 GiB + 100 MiB × most players connected | [Official](https://github.com/Roblox/creator-docs/blob/main/content/en-us/performance-optimization/identify.md) |

Set your own limits by finding where *your* cheap phone starts to struggle. Roblox names the Infinix Smart 9, Moto G05, Oppo A18 and Fire HD 10 (2023) as example test devices.

## Find the problem

| Symptom | Look at | Likely causes |
|---|---|---|
| Low FPS everywhere | MicroProfiler, **Ctrl+Alt+F6** | Per-frame scripts, too many moving parts |
| Low FPS in one area | Render stats, **Shift+F2** | Draw calls, transparency, lights |
| Crashes on phones | Developer Console (**F9**) → Memory | Textures, leaks, too much loaded at once |
| Fine at first, bad after 10 min | Memory over time; phone heat | Leaks, thermal throttling |
| Rubber-banding, delayed actions | Server heartbeat, network stats | Server scripts, chatty remotes |
| Slow joins | What is in ReplicatedStorage and ReplicatedFirst | Too much sent up front |

After launch, watch crash rate and memory in the [Performance Dashboard](https://github.com/Roblox/creator-docs/blob/main/content/en-us/performance-optimization/monitor.md).

**With Claude Code:** Studio's MCP server offers Roblox-written skills for profiling and scene analysis ([docs](https://github.com/Roblox/creator-docs/blob/main/content/en-us/assistant/skills.md)). Ask for the measurement first and the fix second. Without a number, an assistant tends to "optimise" code that was never slow. Studio figures only compare before and after; the phone gives the verdict.

## Streaming
Streaming sends only nearby parts of the world. It is on by default in new places. Roblox's [recommended settings](https://github.com/Roblox/creator-docs/blob/main/content/en-us/workspace/streaming/index.md):

| Property | Value |
|---|---|
| `ModelStreamingBehavior` | `Improved` |
| `StreamingIntegrityMode` | `PauseOutsideLoadedArea` |
| `StreamingMinRadius` / `StreamingTargetRadius` | 64 / 1024 studs |
| `StreamOutBehavior` | `Opportunistic` |
| `LevelOfDetail` on static models | `SLIM` ([docs](https://github.com/Roblox/creator-docs/blob/main/content/en-us/workspace/streaming/slim.md)) |

What it changes in code:

```lua
-- Breaks when the door has not streamed in
local door = workspace.Map.Door

-- Works: react whenever a tagged door arrives or leaves
CollectionService:GetInstanceAddedSignal("Door"):Connect(setUpDoor)
CollectionService:GetInstanceRemovedSignal("Door"):Connect(cleanUpDoor)
for _, door in CollectionService:GetTagged("Door") do setUpDoor(door) end
```

- Set a model to **Atomic** when a client script needs all its parts together. Keep **Persistent** for the rare thing every client always needs.
- Client raycasts miss things that are not loaded. Do important checks on the server.
- Roblox has an [AI streaming conversion skill](https://github.com/Roblox/creator-docs/blob/main/content/en-us/workspace/streaming/techniques.md) for older games. Commit first.

## Fixes, most useful first

**Memory**
1. Shrink and reuse textures; use built-in materials where the style allows.
2. Keep big assets in ServerStorage until needed. Clients download all of ReplicatedStorage.
3. Fix leaks: disconnect connections, clear per-player tables on leave, enable `Workspace.PlayerCharacterDestroyBehavior`.
4. Preload only the loading screen, main menu and spawn area.

**Rendering**
1. Reuse the same mesh and texture IDs so Roblox can batch them.
2. Avoid stacks of semi-transparent parts. Use fully visible or fully invisible.
3. Limit shadow-casting lights and particles.

**Physics**
1. Anchor everything that doesn't move.
2. Use Box or Hull collision on decorative meshes.
3. Turn off `CanCollide`, `CanTouch` and `CanQuery` on decoration.

**Scripts**
1. React to events instead of checking every frame.
2. Tween and animate **on the client**. The server just announces "door opened".
3. Spread long work across frames, a few milliseconds at a time.
4. Reuse projectiles, effects and NPCs instead of creating and destroying them.
5. One loop over 200 coins beats 200 scripts with a loop each.

## Test routine
- [ ] Every week: 10-15 minutes on the cheap phone, in the busiest area.
- [ ] Note FPS and memory at minute 1 and minute 15. Rising memory means a leak.
- [ ] Join on mobile data, not only Wi-Fi.
- [ ] Check the busiest moment: full server, all effects firing.
- [ ] Buttons reachable and text readable on the small screen.
- [ ] After each update, compare crash rate with the previous version.

## Common mistakes
- Trusting Studio's device emulator for speed or memory. It is only good for layout and controls.
- Turning streaming off because one script broke.
- `RenderStepped` loops updating text that changes once a minute.
- Optimising before measuring.

## Gaps
Roblox's device shares are averages and differ by genre and country. We found no official "maximum memory" figure for a 2 GB phone.

## Sources
[Test on hardware](https://github.com/Roblox/creator-docs/blob/main/content/en-us/performance-optimization/test-on-hardware.md) · [Design](https://github.com/Roblox/creator-docs/blob/main/content/en-us/performance-optimization/design.md) · [Identify](https://github.com/Roblox/creator-docs/blob/main/content/en-us/performance-optimization/identify.md) · [Improve](https://github.com/Roblox/creator-docs/blob/main/content/en-us/performance-optimization/improve.md) · [Monitor](https://github.com/Roblox/creator-docs/blob/main/content/en-us/performance-optimization/monitor.md) · [Streaming](https://github.com/Roblox/creator-docs/blob/main/content/en-us/workspace/streaming/index.md) · [Streaming techniques](https://github.com/Roblox/creator-docs/blob/main/content/en-us/workspace/streaming/techniques.md)
