# Weather and disasters

## Key takeaways
- The storm-chasing idea already has a close match: **Chase a Storm!**, created 9 Nov 2026. A new game needs a clear difference, such as phones first or stronger crew jobs.
- Several storm games warn about weak devices. A storm game that runs well on cheap phones is a real opening.
- Build order by effort: dust storm, lightning, rope tornado, wedge tornado. Leave tsunami and building destruction for later. This orders the *effects*. To test the driving first, use a plain cylinder as the [worked brief](../../01-design-and-loops/examples/storm-chasing-brief.md) does.
- Draw weather on each player's device. Keep only position, strength and hits on the server.

## What storm games say they do
From game descriptions and tracker data (average players a day, to 23 Dec 2026). We have not played them.

| Game | Its own claims | Best → latest |
|---|---|---|
| [Chase a Storm!](https://www.roblox.com/games/130973302679846) | Crew of 4, truck, film the twister, Storm Points, battery-limited camcorder, lightning, hail, debris, upgrades | 8,109 → 1,117 |
| [Twisted](https://www.roblox.com/games/6161235818) | Probes, intercept vehicle, photos | 3,257 → 1,114 |
| [Just Tornadoes](https://www.roblox.com/games/76812848652979) | Made for low-end devices on purpose | 1,986 → 1,110 |
| [Tornado Ragdoll Sandbox](https://www.roblox.com/games/70836134327501) | (Images only: funnels, ragdolls, interceptors) | 3,337 → 994 |
| [Helicity](https://www.roblox.com/games/17759606919) | Radar, probes, intercept vehicle | 985 → 304 |
| [Suburban Weather Simulator](https://www.roblox.com/games/113279432715097) | Radios, alerts, radar displays | 769 → 248 |
| [Tornado Lab](https://www.roblox.com/games/132150005986776) | Build and test interceptors | 5,436 → 198 |
| [Storm Inc.](https://www.roblox.com/games/137236259576011) | Radar, probes, miniature tornadoes | 626 → 98 |

What this suggests (our reading):
- **Three data jobs repeat:** scan from far, place a probe, get close. They map neatly to safe, medium and dangerous crew roles.
- **Peaks fade.** Chase a Storm! fell by about 86% from its best day in under a month. Plan reasons to return before launch.
- **Real brands are licensed.** Twisted says its DOMINATOR vehicle is used under licence. Invent your own truck.
- **Pictures sell danger by funnel width.** Promotional images for Tornado Ragdoll Sandbox line up four funnels from thin rope to huge wedge.

## Why they warn about weak devices
| Game | What it tells players |
|---|---|
| Twisted | Will not run well on low-end devices |
| Helicity | High-end device recommended |
| Suburban Weather Simulator | Graphics quality 7 or more recommended |
| [Southwest Florida](https://www.roblox.com/games/5104202731) (driving) | For higher-end devices |
| [Chop a Tree](https://www.roblox.com/games/86473586185495) | Laggy phone? Turn on Low graphics |

Likely causes, each a normal storm feature:
1. **Transparent layers.** Clouds, rain, dust and funnel overlap across the whole screen.
2. **Loose physics.** One thread links [more unanchored parts to more server load](https://devforum.roblox.com/t/tornado-doing-minimal-damage/3745986) (search snippet only).
3. **Long views.** You must see the storm from far away, so more of the map is drawn.
4. **Emitter counts.** Roblox's [weather sample](https://github.com/Roblox/resources/tree/main/experiences/weather-island) (MIT) covers its map with rain cells. At its default settings we calculate about 50,000 particles a second across all 625 cells. Treat it as a lesson in structure, not a phone preset.

An [article](https://www.giantfreakinrobot.com/?p=544088) blames Twisted's demands on wind, damage and debris (search snippet only). The causes above are our analysis, not statements by the developers.

## How each effect is built

### Tornado
- **Picture:** Roblox's Duvall Drive team [stacked semi-transparent cloud meshes](https://github.com/Roblox/creator-docs/blob/main/content/en-us/resources/the-mystery-of-duvall-drive/develop-a-moving-world.md), modelled a twist into them and spun them from one LocalScript (**Official**).
- **Pull:** one open repository [checks every 0.2 s and caps orbiting parts at 50](https://github.com/xyxneweraxyx/tornado) (no licence: read, do not copy).
- **Falloff:** Twisted's 1.16 notes describe wind [weakening with distance from the core](https://devforum.roblox.com/t/twisted-116-changelog/1316554) (search snippet only).
- **Old tutorials:** many use BodyPosition, BodyVelocity or BodyForce. All are deprecated. Use AlignPosition, LinearVelocity and VectorForce ([conversion table](https://github.com/Roblox/creator-docs/blob/main/content/en-us/physics/mover-constraints.md), **Official**).

### Lightning
- Duvall Drive's server chooses strike settings every 3-10 s and each client draws a Beam, a colour flash and sound. Effects are off indoors (**Official**, same page).
- [Lightning-Beams](https://github.com/SamyBlue/Lightning-Beams) (MIT, last commit 2021) draws bolts from Beams.
- For a fair hit, warn first. Roblox's [obstacle course sample](https://github.com/Roblox/resources/tree/main/experiences/high-fidelity-motion-obstacle-course) (MIT) flashes a ring before a punch and runs everything from the shared server clock.

### Rain
- Three official methods: [2D overlay, hand-placed emitters, dynamic system](https://github.com/Roblox/creator-docs/blob/main/content/en-us/videos/how-to-add-rain-to-roblox-games.md) (**Official**, Oct 2026).
- [buildthomas/Rain](https://github.com/buildthomas/Rain) (Apache-2.0) moves one emitter block with the camera. Its rate of 600 is above today's documented limit of 400, or 100 on mobile.

### Dust storm and fog
- One Atmosphere object thickens the whole view with no particles. This makes dust the cheapest big storm in this list.
- A forum reply suggests [dust from an invisible part that follows the player](https://devforum.roblox.com/t/how-do-i-make-world-events-seem-more-threatening/2645710/19) and does not turn with them (search snippet only).
- [rbxts-weather](https://github.com/Shadercloud/rbxts-weather) (ISC, roblox-ts) attaches a weather zone to a moving part and blends at the edge. That is the right structure for "each storm has its own weather".

### Wind
- [GlobalWind](https://github.com/Roblox/creator-docs/blob/main/content/en-us/environment/global-wind.md) moves grass, clouds, smoke and particles that opt in (**Official**). The page lists no push on vehicles: add that force yourself.
- Engine aerodynamics exists as `Workspace.FluidForces`, but its on setting is still named Experimental and only Studio can change it (**Official**).

### Waves and floating objects
- Compute the same wave formula on server and client from the shared clock, and send nothing. [roblox-sailing](https://github.com/jaybarrett34/roblox-sailing) (MIT) documents this well.
- [YkXero/Ocean](https://github.com/YkXero/Ocean) (no licence) picks one of three quality levels from measured frame time. The idea is worth reusing.
- The [Sinking Ship](https://www.roblox.com/games/17218764178) developer says voxel water and unscripted sinking cause lag. Fake the water with a flat surface.

## Which disasters fit one truck
| Disaster | Same truck and map? | Effort (our judgement) | Data the crew collects |
|---|---|---|---|
| Dust storm | Yes | Low | Air samples inside the wall |
| Lightning storm | Yes | Low | Place rods, photograph strikes |
| Hail | Yes | Low | Catch the largest stone |
| Tornado | Yes | Medium | Film, probes, pressure at the edge |
| Meteor shower | Yes | Low to medium | Warm fragments |
| Blizzard | Yes, slippery tyres | Medium | Snow depth |
| Wildfire | Yes | Medium to high: fire spread | Heat readings |
| Flood | Partly | Medium | Water level markers |
| Tsunami, eruption, earthquake | Needs its own map moments | High | Leave for later |

A [minimap](https://github.com/Roblox/creator-docs/blob/main/content/en-us/resources/battle-royale/minimap-system.md) can use one map image and tagged icons; Roblox's version shows the storm's position now and next (**Official**). Its [storm stages are a config table](https://github.com/Roblox/creator-docs/blob/main/content/en-us/resources/battle-royale/the-storm.md) with a debug speed, which helps testing.

## Sources
Linked inline. Game text and numbers: tracker data to 23 Dec 2026. Docs copy: 26 Dec 2026.

## Gaps
- No storm game was played, so nothing here describes their real controls, difficulty or frame rate.
- Why these games lost players is unknown.
