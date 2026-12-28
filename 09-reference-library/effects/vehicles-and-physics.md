# Vehicles and physics

## Key takeaways
- For one arcade truck, prototype with **Raycer** (MIT): small, touch-aware, and its config table doubles as an upgrade system. It is very new, so test hard.
- Give the driver ownership of the truck's physics. Otherwise a passenger who sits first can own it and the driver feels lag.
- Never pay out on what a client-owned truck claims. The server checks distance, time and speed itself.
- Good tyres cancel wind. A storm must weaken grip as well as push.
- Characters standing on a moving, tilting deck are the riskiest physics in the four prototypes.

## Ways to build a truck
| Way | How it works | Choose when |
|---|---|---|
| Ray per wheel | One rigid body; rays act as springs | Arcade feel, few parts, phones |
| Constraints | Real wheels on [cylindrical constraints and springs](https://github.com/Roblox/creator-docs/blob/main/content/en-us/physics/constraints/cylindrical.md) (**Official**) | Bumpy, visible suspension; no scripted tyres |
| Ready chassis | Large tuned kit | Driving realism is the game |

## Chassis code compared
Read, not run. Dates and licences checked 27 Dec 2026.

| Project | Licence | What stands out | Concern |
|---|---|---|---|
| [Raycer](https://github.com/Ransomwave/Raycer) | MIT | About 400 lines; Input Action System; touch buttons; only the driven car is simulated | Brand new, 1 star; 4 wheels only; no drift |
| [A-Chassis](https://github.com/lisphm/A-Chassis) | MPL-2.0 | Long-used, plugins, tuning manual | Realistic and larger; phone support not confirmed |
| [OpenDriveLabs/OpenChassis](https://github.com/OpenDriveLabs/OpenChassis) | MPL-2.0 | Smooth remote cars from 44-byte snapshots, 20 a second | Too heavy for a party truck |
| [roblox-car-pipeline](https://github.com/NamedAhmed/roblox-car-pipeline) | MIT | Server Authority; weather changes grip | Its notes say phones were not measured |
| [car-chassis-system](https://github.com/Patch-The-Dev/car-chassis-system) | **None** | Clear driver checks | Read only |

MPL-2.0 asks you to share changes to its own files if you distribute them. Read the licence before editing.

Raycer's defaults make a useful baseline: top speed 90 studs/s, acceleration 60, braking 130, steering 30° falling to 10° at speed, suspension 3 Hz, damping 0.7, self-righting after 2 s.

## Crew seats and ownership
- Roblox documents the passenger-first problem and [a script that gives ownership to the driver](https://github.com/Roblox/creator-docs/blob/main/content/en-us/physics/network-ownership.md) (**Official**). Loose parts on the truck should get the same owner.
- Use one `VehicleSeat` for the driver and plain `Seat`s for crew, all joined to the truck.
- Clients can fake physics they own, including touches (**Official**, same page). The server should judge: is the truck near the storm, did it stay long enough, did it move at a possible speed?
- For races where cheating matters, look at Roblox's [Server Authority notes](https://github.com/Roblox/creator-docs/blob/main/content/en-us/projects/server-authority/techniques.md) and Racing template (**Official**).
- Simulating suspension for every car on the server is a [known cost concern](https://devforum.roblox.com/t/minimising-load-on-server-with-scripted-suspension/479791) (search snippet only).

## Wind on a driven truck
Apply it on the driver's device, scaled by mass, and reduce tyre grip near the core. Full recipe, formula and tier table: [recipe 4](effect-recipes.md#4-wind-on-a-truck).

## Upgrades without extra work
Keep one truck model. Each upgrade changes one or two config values and one visible part.

| Upgrade | Value it changes | What friends see |
|---|---|---|
| Tyres | Grip, slip rate | Bigger tread |
| Engine | Acceleration, top speed | Exhaust, deeper sound |
| Armour | Damage taken; slightly slower | Plates |
| Anchors | Wind resistance when parked | Spikes that drop with a thump |
| Radar | Minimap range, storm tier shown | Dish that turns |
| Probe rack | Probes carried | Loaded rack |

- The server stores levels and builds the config. A client must never send its own stats.
- A promotional image for Tornado Ragdoll Sandbox shows a plain pickup with an arrow to an armoured one. A before-and-after picture explains progress without words.
- These values are our suggestions. Cap the top truck so it still fears the biggest tornado.

## Touch driving
- Test the default thumbstick and custom pedals. One DevForum poster found the [thumbstick poor for a vehicle](https://devforum.roblox.com/t/mobile-buttons-for-vehicleseat/1791563), and another user moved to on-screen buttons (search snippet only).
- Send touch, keyboard and gamepad through one [Input Action](https://github.com/Roblox/creator-docs/blob/main/content/en-us/input/input-action-system.md) (**Official**).
- Our suggestion: steer with the left thumb, pedals under the right, one large action button above them. Accelerate automatically as an option. Passengers get different buttons.
- Use `ThrottleFloat` and `SteerFloat`. `Throttle` and `Steer` are deprecated.

## Physics settings to decide early
- Physics steps at [240 Hz by default; adaptive mode can be up to 2.5 times faster](https://github.com/Roblox/creator-docs/blob/main/content/en-us/physics/adaptive-timestepping.md). Roblox advises Fixed for racing and complex mechanisms (**Official**).
- Try adaptive on a phone with your real truck, then lock the choice before tuning.

## Decks, balls and ropes
- **Ferry:** a physics deck held by align constraints, with tilt computed from weight, is [recipe 9](effect-recipes.md#9-tilting-ferry-deck). Threads report [characters slipping on boats over time](https://devforum.roblox.com/t/character-starts-slipping-on-boat-at-around-71s/3281079) (title only, page not opened).
- **Snowball:** one reply suggests [spinning the ball with AngularVelocity and capping its speed](https://devforum.roblox.com/t/smooth-ball-movement/3907481/8) (search snippet only). See [recipe 8](effect-recipes.md#8-growing-snowball).
- **Bait line:** RopeConstraint has a [built-in winch](https://github.com/Roblox/creator-docs/blob/main/content/en-us/physics/constraints/rope.md) (**Official**). See [recipe 10](effect-recipes.md#10-bite-and-reel-with-a-player-as-bait).

## Deprecated names in older tutorials
| Old | Use now |
|---|---|
| BodyVelocity | LinearVelocity |
| BodyForce, BodyThrust | VectorForce |
| BodyPosition / BodyGyro | AlignPosition / AlignOrientation |
| BodyAngularVelocity | AngularVelocity |
| BasePart.Velocity | AssemblyLinearVelocity |
| MakeJoints | WeldConstraint or other explicit joints |
| VehicleSeat.Throttle / Steer | ThrottleFloat / SteerFloat |

Checked in the [engine reference](https://github.com/Roblox/creator-docs/tree/main/content/en-us/reference/engine/classes), docs copy of 26 Dec 2026 (**Official**).

## Sources
Linked inline.

## Gaps
- No chassis was driven, on desktop or phone.
- No measured phone cost was found for any of them.
