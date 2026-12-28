# World and level design basics

**Key takeaways**
- Greybox first, at true avatar scale, and play it before making art.
- The first view from spawn should show what to do now and what to want later.
- Smaller is usually better: players meet each other, travel is short, and phones cope.
- Each area should add a decision, movement change or hazard, not just a new colour.
- Teach safely, test, then combine.

## Set your measurements
| Thing | Value | Source |
|---|---|---|
| 1 stud | About 28 cm | [Official](https://github.com/Roblox/creator-docs/blob/main/content/en-us/tutorials/curriculums/core/building/greybox-a-playable-area.md) |
| Default walk speed | 16 studs/s | [Official](https://github.com/Roblox/creator-docs/blob/main/content/en-us/tutorials/fundamentals/coding-3/powerups-with-if-statements.md) |
| Doorways and halls | At least 10 studs wide, so two players pass | [Official sample map](https://github.com/Roblox/creator-docs/blob/main/content/en-us/tutorials/curriculums/environmental-art/greybox-your-environment.md) |
| Walls | At least 10 studs high, so nobody jumps over and the camera has room | Same |
| Snap | 5 studs and 90° while greyboxing | Same |

**Use time, not studs, for distance.** At 16 studs/s: 5 s = 80 studs, 10 s = 160, 30 s = 480. A 480-stud walk home each loop is 30 seconds of dead time. If players buy speed upgrades, lay out for the slowest and the fastest.

Jump reach depends on your settings and avatar scaling. Measure it in your place. A sensible rule is required gaps at about 70% of measured reach, saving about 95% for optional challenges ([Community](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/main/skills/disciplines/level-design/SKILL.md)).

## Layout for a progression game
```
        [Zone 3: visible in the distance, locked]
                        |
        [Zone 2 gate: requirement shown on the gate]
                        |
[Shop]----[Spawn: faces Zone 1]----[Player bases, visible to all]
                        |
             [Zone 1: first verb within 5 s]
```
- **Spawn:** point the `SpawnLocation` and camera at the first objective. Nothing should block the view.
- **Triangle rule:** keep collect, sell and upgrade within a few seconds of each other early on.
- **Show the next gate** early, with a number and a glimpse behind it.
- **Bases around shared space** make progress visible and create meetings for free.
- **Return paths:** add a one-way drop, launch pad or teleport once the walk stops being interesting.

## Guide without walls of text
1. **Landmark:** one tall, unique object per area, visible from the previous one.
2. **Contrast:** the interactive thing is the brightest, moving or lit thing in view.
3. **Lines:** paths, fences, rivers and coin trails lead to the goal.
4. **Framing:** arches and doorways present the next destination.
5. **Colour zoning:** Roblox's sample colours each side of its map so [seeing any one colour tells players where they are](https://github.com/Roblox/creator-docs/blob/main/content/en-us/tutorials/curriculums/environmental-art/greybox-your-environment.md).

Look first for a missing sightline when a tester gets lost; add a sign or arrow second.

## Structure a zone
| Beat | Purpose | Tide pool zone 2 |
|---|---|---|
| Teach | New rule with no risk | Slippery rocks over shallow water |
| Test | Same rule with a small cost | Slippery rocks as the tide returns |
| Combine | Mix with an earlier rule | Carry a heavy shell across them |
| Rest | Reward and view | Safe ledge showing the wreck |
| Climax | Best payoff | Rare shell in the wreck, short tide window |

Difficulty should rise in waves with rests, not a straight line. Vertical progress is easy to read on Roblox: the official *Island Jump* tutorial raises successive platform steps through [8, 20, 35, 55, 81 and 110 studs](https://github.com/Roblox/creator-docs/blob/main/content/en-us/tutorials/curriculums/core/building/greybox-a-playable-area.md) as players buy jump power.

**Competitive maps:** the official example is a three-lane layout: opposing spawns, three routes, cross-lanes, height changes to break sightlines and little cover in crossings. Check for spawn camping and one dominant vantage point.

**Social spaces:** give players a reason to stop near each other (sell point, stage, crafting table), somewhere to stand and something to look at. Put it on the main path.

## Size for your population and devices
- Estimate players per area: a 10-player server over 5 areas is 2 per area. Merge areas until people meet. Roblox notes [players can be spread too thin](https://github.com/Roblox/creator-docs/blob/main/content/en-us/get-started/strategies.md).
- Instance streaming is on by default for new places, with a recommended [minimum radius of 64 studs and target of 1,024](https://github.com/Roblox/creator-docs/blob/main/content/en-us/workspace/streaming/index.md). Distant landmarks may not be loaded on weak devices, so test your key view on a phone. Folder 04 covers the technical options.
- Build areas from a small modular kit. Vary arrangement, height, light and rules before adding unique assets.

## Greybox process
1. Sketch top-down with travel times marked in seconds.
2. Block out with anchored parts, 5-stud snapping and one colour per area.
3. Drop in an avatar and walk the full loop. Time it.
4. Playtest. Ask Roblox's own questions: can players tell where they are, are there too many choices, can parts be bypassed, does the area cause the intended feeling?
5. Watch one new person, silently. Mark every stop and wrong turn on the sketch.
6. Change the layout and repeat until two new people in a row reach the goal unaided.
7. Only then replace parts with art, and time it again; decoration often blocks routes and sightlines.

**Brief for an AI assistant:** give a list of named parts with sizes and positions, or a sketch turned into coordinates, rather than "make a cool map". Ask for a reusable script that rebuilds the greybox in a folder such as `Workspace.Blockout`, so you can regenerate it without touching finished work.

## Common mistakes
- A beautiful spawn plaza with no visible activity.
- A huge map to look impressive, then empty servers.
- Selling and buying at opposite ends of the map.
- Making a zone gate the first time a mechanic is required.
- Judging in Studio's free camera instead of from the avatar on a phone.

## Sources
Official: greybox tutorials, strategies, streaming (creator-docs, 24 Dec 2026). Community: gamedev-skills level-design guide (Dec 2026; its examples are for Godot, principles only used here). The zone beats, spawn diagram and triangle rule are our synthesis.

**Gaps:** The DevForum [Mad Studio guidebook](https://devforum.roblox.com/t/mad-studio-map-layout-design-guidebook/1246963) gives map sizes by mode, not by player count: all assume about 16 players, with roughly 200x200 studs per 16 players as its rule of thumb (lobby 80x80 to 120x120; free-for-all 180x180 to 240x240; capture the flag 250x450). No good evidence was found on hub or lobby layouts.
