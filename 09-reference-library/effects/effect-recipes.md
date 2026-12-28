# Effect recipes

## Key takeaways
- Ten short build recipes for Claude Code. **They are this knowledge base's suggestions and have not been run in Studio.** Numbers are starting values to tune, not measurements.
- One rule covers all of them: the server owns facts (where, when, how strong, who gets paid). Each client draws its own effect.
- Build the phone version first, then add layers for strong devices.
- Every class and property named was found in Roblox's [engine reference](https://github.com/Roblox/creator-docs/tree/main/content/en-us/reference/engine) (docs copy of 26 Dec 2026) and none is marked deprecated. That proves they exist, not that a recipe looks or plays well.

## Shared setup
**Storm state (server).** One Folder per storm in ReplicatedStorage with attributes: `Kind`, `Tier` (1-4), `StartTime`, `StartPos`, `MoveVelocity`, `Radius`, `Seed`. Change them only when the storm turns or changes tier. Both sides compute position from `Workspace:GetServerTimeNow()`:

```lua
local function stormPosition(state: Folder): Vector3
	local elapsed = workspace:GetServerTimeNow() - state:GetAttribute("StartTime")
	return state:GetAttribute("StartPos") + state:GetAttribute("MoveVelocity") * elapsed
end
```

If finding the storm is part of the game, do not send its exact future to clients: a cheater can read it. Send short segments.

**Quality level (client).** Three levels: Low, Medium, High. Start touch devices on Low. Measure average frame time for 10 s (`Stats.FrameTime`, or `RunService.PreRender`'s delta) and go down one level above 28 ms. Move up only from the settings menu, so quality does not flicker.

**Comfort.** When `GuiService.ReducedMotionEnabled` is true: no camera shake, no field-of-view change, no full-screen flash. Keep the sound and the ground marker.

**Particle ceiling.** Roblox documents [400 particles a second per emitter, 100 on mobile](https://github.com/Roblox/creator-docs/blob/main/content/en-us/effects/particle-emitters.md) (**Official**). Our suggested phone total for all weather is 150 a second.

---

## 1. Tornado funnel
**Layers:** (a) funnel of 4 stacked MeshParts, (b) dust skirt at the ground, (c) small orbiting debris, (d) darker sky, (e) roar.

- **Server:** storm state only. No tornado parts exist on the server.
- **Client:** create the parts locally, `Anchored`, with `CanCollide`, `CanQuery`, `CanTouch` and `CastShadow` off. Each frame, place each segment at the storm position plus a small sideways offset that grows with height and lags behind turns. Spin it, and move everything with one `Workspace:BulkMoveTo` call.

| Setting | Start |
|---|---|
| Width at ground / cloud | Rope 10 / 40 · cone 30 / 120 · wedge 160 / 260 studs |
| Height | 300 studs |
| Spin | 120°/s at the bottom, 50°/s at the top |
| Funnel transparency | 0.25 near the ground, 0.6 at the top |
| Dust: `ParticleEmitter` in a flat part | `Shape` Cylinder, `Rate` 40, `Lifetime` 1.5-2.5, `Size` 12→28, `Transparency` 0.4→1, `RotSpeed` ±60, `Drag` 2, `LightEmission` 0 |
| Debris | 24 pooled parts on calculated circles, not physics |

- **Phone budget:** 4 segments in a single layer, dust `Rate` 25, 8 debris parts, no light.
- **Cheaper fallback:** one funnel mesh, spinning, no debris.
- **High only:** a second, slower outer shell. Overlapping transparency is the main cost.
- **Why mesh:** a DevForum poster reports particles are visible [only within about 1,000 studs](https://devforum.roblox.com/t/what-is-the-best-way-to-recreate-a-tornado/723959) (search snippet only). The stacked-mesh idea follows [Duvall Drive](https://github.com/Roblox/creator-docs/blob/main/content/en-us/resources/the-mystery-of-duvall-drive/develop-a-moving-world.md) (**Official**).
- **Check:** two test clients must see the funnel in the same place (stand a tagged marker under it). Look from 100, 500 and 1,500 studs at graphics level 1. **Not checked:** how far away a local mesh is still drawn on a weak phone. If it vanishes, use a camera-facing picture for distant storms.

## 2. Lightning strike with warning
**Layers:** (a) ground ring, (b) rising crackle, (c) bolt, (d) flash, (e) thunder, (f) scorch mark.

- **Server:** pick a point, raycast to the ground, then send `{id, position, strikeTime}` with a RemoteEvent, `strikeTime` 1.5 s ahead. At `strikeTime`, use `Workspace:GetPartBoundsInRadius` and damage from the server's own positions. Allow 1 stud in the player's favour.
- **Client:** draw a ring that fills and completes exactly at `strikeTime` by `GetServerTimeNow`. Late message: show whatever time is left.

| Setting | Start |
|---|---|
| Danger radius | 12 studs; the ring matches it exactly |
| Bolt | 6-8 jagged `Beam` pieces, `Width0`/`Width1` 2→0.6, `LightEmission` 1, `Brightness` 5, `FaceCamera` on, `Segments` 1 |
| Bolt life | 0.12 s, gap 0.05 s, second weaker flash 0.08 s |
| Flash | `ColorCorrectionEffect.Brightness` 0→0.15→0 over 0.25 s, only within 150 studs |
| Thunder delay | distance ÷ 600 studs/s, at most 2 s (game time, not real physics) |
| Gap between flashes | At least 3 s for each player |

- **Phone budget:** 4 Beams, no PointLight, no bloom change.
- **Cheaper fallback:** one straight Beam, ring and sound.
- **Check:** with 200 ms simulated lag the ring still completes on the strike. A player who leaves when the ring appears is never hit. With reduced motion on, nothing flashes. The two-pulse flash at 3 s spacing is our cautious choice, not a certified photosensitivity limit.

## 3. Dust storm
**Layers:** (a) a visible wall outside, (b) thick air inside, (c) streaks past the camera, (d) muffled sound.

- **Server:** storm state plus wall width and depth.
- **Client:** work out `inside` from 0 to 1 with a 60-stud soft edge. Blend the air, particles and sound from that one number.

| Setting | Clear → inside |
|---|---|
| `Atmosphere.Density` | 0.3 → 0.6 |
| `Atmosphere.Haze` | 1 → 6 |
| `Atmosphere.Color` | your day colour → 190, 140, 90 |
| `Atmosphere.Offset` | 0.25 → 0 |
| Streaks: `ParticleEmitter` in a 40×20×40 local part ahead of the camera | `Rate` 0 → 60, `Lifetime` 0.6-1, `Speed` 40-60, `Size` 0.6-1.5, `Orientation` VelocityParallel, `Squash` -2 |
| Wind sound `AudioEqualizer.HighGain` (inside the truck) | 0 → -18 dB |

- **Wall:** 3 wide MeshParts with a dusty texture, transparency 0.2-0.5, sliding at the front edge. Fade them out as `inside` rises.
- **Phone budget:** streaks at 25 a second, wall of 1-2 planes.
- **Cheaper fallback:** Atmosphere and sound only. This is the cheapest full-screen weather here and suits a first storm type.
- **Play rule:** a player must still see the road about 60 studs ahead. Add reflective posts or tail lights.
- **Check:** walk through the edge both ways with no jump in colour. Leave the game area and rejoin: values must return to clear.

## 4. Wind on a truck
**Use:** a storm that pulls a driven truck without rubber-banding.

- **Who applies it:** the driver's client, because the driver [should own the vehicle's physics](https://github.com/Roblox/creator-docs/blob/main/content/en-us/physics/network-ownership.md) (**Official**). Put a `VectorForce` on the chassis: `ApplyAtCenterOfMass` true, `RelativeTo` World. Update `Force` on `RunService.PreSimulation`.
- **Server:** gives ownership to the driver, keeps its own storm position, and judges danger and payouts by itself. It also rejects impossible movement.

```lua
-- offset: storm centre minus truck position, flattened. R = core radius.
-- pull: studs/s² for the storm's tier. resist: 1 for a stock truck, less when upgraded.
local function windAcceleration(offset: Vector3, R: number, pull: number, resist: number): Vector3
	local d = offset.Magnitude
	if d < 1 or d > 4 * R then return Vector3.zero end
	local strength = if d < R then d / R else (R / d) ^ 2
	local inward = offset.Unit
	local around = Vector3.yAxis:Cross(inward)
	return (inward * 0.6 + around * 0.8) * strength * pull * resist
end
-- force.Force = windAcceleration(...) * chassis.AssemblyMass
```

| Tier | Pull (studs/s²) | Meaning for a truck with 60 studs/s² acceleration |
|---|---|---|
| Rope | 15 | Felt, easy to leave |
| Cone | 30 | Half your acceleration at the core edge |
| Wedge | 50 | Barely escapes; upgrades matter |

- **The trap:** good tyres cancel wind. In [Raycer](https://github.com/Ransomwave/Raycer) (MIT) each tyre cancels sideways motion at `SLIP_RATE` 25 per second, up to `GRIP` 1.8 times its load. Our calculation: a sideways pull of 30 studs/s² then gives only about 30 ÷ 25 = 1.2 studs/s of drift. Lower the slip rate to about 3 near the core for about 10 studs/s of drift. Test this on whichever chassis you use.
- **Lift:** only for the top tier, inside R, never above 60% of `Workspace.Gravity` × mass. Prefer a scripted "thrown" moment over free tumbling.
- **Phone budget:** one force and a few sums per frame for the local truck only; cost should be tiny.
- **Cheaper fallback:** no force; shake, sound and a top-speed penalty.
- **Check:** park at 1.0 R, 1.5 R and 3 R and record drift. A stock truck must escape a rope and a cone from 1.5 R. Swap drivers in the storm: the force must stop on the old client. Test with a passenger who sat first.

## 5. Rain that follows the camera
- **Server:** intensity 0-1 and wind only.
- **Client:** one invisible local part about 60×1×60, 35 studs above and slightly ahead of the camera. Do not parent it to the camera's rotation.

| Setting | Start |
|---|---|
| `Rate` | 300 desktop, 80 phone, times intensity |
| `EmissionDirection` / `Speed` | Bottom / 80-100 |
| `Lifetime` | 0.5 s |
| `Orientation` / `Squash` | VelocityParallel / -3 |
| `LightInfluence` / `Transparency` | 1 / 0.4 |

- **Roof:** one upward `Workspace:Raycast` every 0.25 s. Under cover, stop the emitter and switch to the indoor rain sound.
- **Order:** clouds darken over 10-20 s, then rain, then wind ([Weather Island](https://github.com/Roblox/resources/tree/main/experiences/weather-island), MIT, starts rain halfway through its cloud change).
- **Phone budget:** one emitter at 80. **Fallback:** streak images on the screen, drawn in 2 layers.
- **Check:** drive at top speed: the rain must not lag behind. Stand under a roof and look out: rain vanishing outside too is the known weakness of this method.

## 6. Reward burst
- **Server:** checks the data, banks it, then sends `{amount, tier, newTotal}`. Nothing celebrates before that.
- **Client, in order:**

| Time | What happens |
|---|---|
| 0 s | Sound hit; `ParticleEmitter:Emit(12)` at the truck; `HapticEffect` UINotification |
| 0.05 s | "+amount" appears at `UIScale.Scale` 0.6, springs past 1.15, settles by 0.2 s |
| 0.25 s | 6-8 small icons fly to the counter, 0.04 s apart, 0.45 s each |
| 0.7 s | Counter counts up over 0.4 s with small rising clicks |

- **Tiers:** common = number and sound only. Good = the table above. Record = add a banner and one light flash. Keep the top version rare.
- **Particle start:** `Lifetime` 0.4-0.8, `Speed` 12-20, `SpreadAngle` 180,180, `Drag` 5, `LightEmission` 0.8.
- **Phone budget:** `Emit(8)`, 5 icons, reuse the same labels. **Fallback:** number, sound and counter.
- **Check:** trigger 10 in one second: they must merge, not pile up. Counter always ends on the server's total. Kill the connection mid-burst: no false total.

## 7. Near miss
**Use:** a flying barn just misses the truck.

- **Client:** track the closest distance to each pooled debris object. Call it a near miss when it passes within 10 studs at over 60 studs/s without touching. Cooldown 3 s.
- **Feel:** whoosh that peaks at the closest point; shake 0.3 s; `Camera.FieldOfView` +3° and back in 0.25 s; `HapticEffect` GameplayCollision.
- **Shake:** keep a `trauma` value 0-1, falling by 1.5 per second. Rotation = 1.5° × trauma² × `math.noise`. Apply with `RunService:BindToRenderStep` just after `Enum.RenderPriority.Camera`. Undo your last offset first if the camera is scripted.
- **Server:** if a near miss pays, recheck it roughly from server positions and cap it at a small bonus.
- **Phone budget:** maths only. **Fallback:** sound and haptic.
- **Check:** a truck parked beside a road does not farm near misses. Shake never moves the aim of a camcorder.

## 8. Growing snowball
- **Server:** holds the radius. Adds growth from its own measured distance on snow, not from a client number.
- **Physics:** one Ball `Part` owned by its pusher. Turn it with an `AngularVelocity` constraint and cap `AssemblyLinearVelocity`.

| Setting | Start |
|---|---|
| Radius | 1.5 → 12 studs |
| Growth | +0.02 studs per stud rolled: about 525 studs for full size, or 26 s at 20 studs/s |
| Size updates | In steps of 0.25 studs, at most 4 a second; raise the centre by the same amount |
| Density | Scale by 1/radius with `CustomPhysicalProperties`, so 8× the radius gives 64× the mass instead of 512× |
| Stuck objects | Up to 20 welded, `Massless`, `CanCollide` off; hide the oldest as the ball swallows it |

- **Feel:** deeper rumble and slower turn as it grows; camera pulls back smoothly with radius; `Emit(10)` snow on every pick-up.
- **Phone budget:** 8 stuck objects per ball, snow trail `Rate` 15. **Fallback:** no stuck objects, change the texture instead.
- **Check:** grow beside a wall and on a slope: the ball must not sink or jump. **Not checked:** how welded objects behave when the ball's `Size` changes. Test that first.

## 9. Tilting ferry deck
- **Server:** every 0.1 s, add up `weight × sideways distance from centre` for crew and cargo standing on the deck. Target tilt = that sum ÷ capacity, limited to 14°. Ease towards it over about 1 s and add a 2° wave.
- **Deck:** one unanchored assembly held by `AlignPosition` and `AlignOrientation`, owned by the server. Start with `AlignOrientation.Responsiveness` 10.
- **Cargo:** a crate slides when tan(tilt) is greater than friction. For sliding at about 11°, give both crate and deck friction 0.2 with `PhysicalProperties`. Friction is a [weighted average of both parts](https://github.com/Roblox/creator-docs/blob/main/content/en-us/reference/engine/datatypes/PhysicalProperties.yaml) (**Official**).
- **Warning:** creak at 6°, louder creak and a sliding gauge at 9°, crates go at 11°. Players must hear it before they lose anything.
- **Characters:** `Humanoid.MaxSlopeAngle` defaults to 89°, so people will not slide by themselves. Push them with a small script if you want that.
- **Phone budget:** 12 loose crates, simple box collision. **Fallback:** crates fixed to the deck that fall off one at a time by script.
- **Check:** ride for 5 minutes with 6 players and 200 ms lag. DevForum threads report [characters slipping on boats](https://devforum.roblox.com/t/character-starts-slipping-on-boat-at-around-71s/3281079) (title only). This is the riskiest recipe here, so prototype it first.

## 10. Bite and reel, with a player as bait
- **Server states:** Lowering → Waiting → Bite → Reeling → Landed or Lost. The server picks the bite time (4-12 s) from a seed.
- **Bite sequence:** shadow passes (1.5 s before), line twitch (0.6 s before), then the bite. The window to pull is 0.9 s plus 0.2 s allowance for lag.
- **Rope:** `RopeConstraint` from winch to bait with `WinchEnabled`. `WinchSpeed` 12, `WinchTarget` 3, `WinchForce` = 2.5 × the bait's `AssemblyMass` × `Workspace.Gravity`. Below 1 × it cannot lift them. In water, buoyancy changes this.
- **Reeling:** hold to pull, release to rest. Tension rises 35% a second while pulling and falls 50% a second at rest; snap at 100%. The fish's surges come from the seed. Clients send press and release only; the server works out the result (idea from [Fishing-Fight-System](https://github.com/DanieiR/Roblox-Fishing-Fight-System), no licence, so do not copy its code).
- **Feel:** the bait sees the mouth, the crew sees the gauge. Two different screens make people talk.
- **Phone budget:** one creature, one rope, `Emit(10)` bubbles. **Fallback:** draw the rope as a `Beam` and move the bait by script.
- **Check:** at 200 ms lag a pull inside the window counts. A client that sends nothing but "won" gets nothing. The bait leaving mid-reel ends the round cleanly.

---

## Other disasters, same parts
| Disaster | Reuse | Extra work |
|---|---|---|
| Meteor shower | Recipe 2's ring and timing, falling part, `Emit` burst | Low |
| Hail | Recipe 5 with a white round texture, dents as damage over time | Low |
| Blizzard | Recipe 3 in white, plus slippery tyres from recipe 4 | Low |
| Flood | One flat surface rising by script, drag on the truck | Medium |
| Tsunami | Moving wall mesh plus a pushed volume | High: visual and force must agree |
| Earthquake | Shake from recipe 7, pre-cut pieces that fall | Medium to high |

This ranking is our judgement, not measured.

## Sources
Official docs copy of 26 Dec 2026; repositories linked above, read 27 Dec 2026. DevForum links were seen as search snippets only.

## Gaps
- Nothing here has been run in Studio or on a phone.
- No Roblox page we found states a safe total particle count for a cheap phone, so our 150 a second is a guess to test.
