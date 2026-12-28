# Worked brief: storm-chasing game

**Key takeaways**
- This is the [one-page design doc](../one-page-design-doc-template.md) filled in for a real idea, so you can copy it into a game repository as `DESIGN.md`.
- **Status:** a paper design. Nothing here has been built or played. Every number is a GUESS that passed a [simulation](../tools/chase_sim.py), which can't tell you if driving is fun.
- A very similar game exists: *Chase a Storm!* has crews of four, truck upgrades and filming tornadoes. Play it before you build. See "What already exists".
- Build milestone 1 only, then play it on a phone. The truck is the biggest risk, not the storms.
- Numbers live in [storm-chasing.json](storm-chasing.json). Change them there, not in this page or in code.

## What already exists
Measured from [roblox-trend-tracker](https://github.com/Sirrseals03/roblox-trend-tracker), daily average players, 6 October to 23 December 2026. Descriptions are the games' own words. We haven't played them.

| Game | Best day | 23 Dec | What its page says |
|---|---|---|---|
| Chase a Storm! (page created 9 Nov 2026) | 8,109 | 1,116 | Crew of up to 4, load the truck, film tornado types for Storm Points, upgrade truck and gear, dodge lightning and hail |
| Twisted [BETA] | 3,257 | 1,114 | Data-collecting probes, armoured interceptor. "Will NOT run well on low end devices" |
| Helicity | 985 | 304 | Radar, probes, intercept vehicle. "A high end device is recommended" |

What this means:
- "Chase a tornado with friends and upgrade the truck" is taken. Roblox [reduces visibility for games that closely resemble existing ones](https://github.com/Roblox/creator-docs/blob/main/content/en-us/discovery.md).
- Three openings to test: several hazards that each need **different driving**, data you **lose unless you escape and bank it**, and a game that runs well on a **cheap phone**. Two of the three games above warn that they need strong devices. We don't know how *Chase a Storm!* runs on one.
- [Game concepts](../../game-concepts.md) ranks this idea below others because vehicles and a map are heavy work. That still holds.

## PART A: DESIGN
**1. Promise**
- Verb sentence: You drive at a moving storm to record its data, but you keep it only if you get out and bank it.
- Friend line: "It's the game where you have to decide when to run."
- Feelings: greedy tension; pride in the rig.
- Five-second clip: a truck filming beside a tornado turns to flee, one second too late.
- The one rule I change: data in the truck is worth nothing until it's banked. DECIDED

**2. Player and limits**
- For: 16+ first. Session 15-20 min. Phone first. Drive with one thumb, one action button.
- Works with 1 player: yes, required. Server size: 12, up to 4 per truck. GUESS

**3. Core loop** (times from the simulation: a normal player who leaves at 75% full)
1. Pick a storm on the minimap (5 s) → 2. drive to it (11 s) → 3. stay close and record (about 25 s) → 4. drive to the nearest bank point (about 13 s) → 5. buy an upgrade → back to 1
- Cycle about 60 s. Driving out takes 22% of it. About 1 in 5 runs is caught.
- The reward changes the next pass: a stronger rig opens stronger storms.
- What differs on pass 10: a different hazard, position and escape route.

**4. First five minutes**

| Time | Player does | Player sees or gets |
|---|---|---|
| 0:00 | Spawns in the driver's seat | A dust storm in view, 900 studs away, marked on the minimap |
| 0:16 | Reaches it | Data meter fills, screen shakes, risk warning grows |
| 0:50 | Escapes to a bank point | Data turns into money |
| 1:05 | Buys a better sensor | It appears on the truck |
| 7:00 | Buys the roll cage | Small tornadoes unlock. Until now they were visible but marked "too strong" |

These times assume a player who never hesitates. Expect real ones to be slower.

**5. Progress:** one currency; ten upgrades; about 55 minutes to buy them all alone, about 40 as a crew of four. No rebirth.

**6. Return and social**
- Unfinished when they leave: the next upgrade and the next storm level.
- Protected from loss: money, upgrades, the truck. Only the unbanked load is lost.
- Each extra person adds 15% recording speed, and **everyone gets the full payout**. A solo player earns about 82% of what a member of a full crew does, so nobody needs strangers to progress.
- [Retention guidance](../retention-and-social.md) says a new solo game shouldn't depend on roles. So every seat is a bonus, and the driver can do everything alone.

**7. World:** one flat map, 6,000 studs across, with roads and five bank points. A starting truck crosses it in about 80-90 s by road.

**8. NOT in this version:** hurricanes, floods, volcanoes, earthquakes, aircraft, boats, walking gameplay, destructible buildings, trading, rebirth, Robux items, second map.

**9. Biggest risk**
- Riskiest assumption (GUESS): driving a truck near a storm feels good with one thumb on a cheap phone.
- Cheapest test: milestone 1.
- Continue if 3 of 5 new testers start a sixth run without being asked. Stop if 0-1 do after one fix.

## Hazards: one system, different driving
All three use the same code: a circle that moves in a straight line. Only the rule inside the circle changes.

| Hazard | Moves | What makes it different to drive | Caught means |
|---|---|---|---|
| Dust storm | 14 studs/s | Hides the view: you steer by the minimap | Stuck in the sand, load lost |
| Lightning storm | 20 studs/s | Strikes are marked on the ground 1.5 s early: keep moving, never park | Truck stalls, load lost |
| Tornado, small and large | 26 and 32 studs/s | Pulls the truck inward, harder as you get closer: hold a distance | Truck is thrown, load lost |

**Later candidates that fit the same system:** wildfire front, hailstorm, waterspout on a lake road. **Poor fits:** flood, hurricane, earthquake and volcano, because they affect the whole map or need water, terrain or different vehicles.

---
## PART B: BUILD BRIEF

### Milestone 1, "Toy": is driving at a storm and escaping it fun?
Build only this:
- A flat 2,000-stud test map: grey ground, two crossing roads, ten box obstacles, one bank zone.
- One truck made of plain parts. A driver's seat only.
- One hazard, the small tornado: a transparent cylinder moving in a straight line. It respawns elsewhere when it leaves the map.
- A data meter that fills inside the recording ring and empties if you're caught.
- A square minimap: you, the bank, the tornado and its heading. Use the placeholder shapes only.

Rules of play (exact):
- In the recording ring (110 studs from the centre), data rises by 4 a second up to 120. Outside it, data stays the same.
- In the inner 45 studs for 1 s, you're caught: the load goes to 0 and you respawn at the bank in the truck within 6 s.
- Entering the bank zone banks the load after 1 s and shows the total.
- The pull starts at the recording ring. It must never exceed what a starting truck can escape at full throttle from 60 studs. This rule matters more than realism.
- Leaving mid-run: the unbanked load is lost. Flipped truck: it rights itself after 3 s.

How to build the parts that usually go wrong:
- **Storm position is data, not a part.** The server stores a small record (type, start position, heading, speed, start time). Server and clients all work out the position from it with [`Workspace:GetServerTimeNow()`](https://github.com/Roblox/creator-docs/blob/main/content/en-us/reference/engine/classes/Workspace.yaml). The minimap reads the records, so it works for storms too far away to have [streamed in](../../04-engineering-and-tools/performance-low-end-mobile.md#streaming). This tells every client the exact position. When you add a "rough scanner" upgrade, send rounded positions instead, or cheaters can read the real ones.
- **Give the driver network ownership of the truck.** Otherwise a passenger who sat down first gets control, and the driver feels lag ([docs](https://github.com/Roblox/creator-docs/blob/main/content/en-us/physics/network-ownership.md)).
- **So don't trust the truck's position blindly.** The server works out data gained, being caught and banking. It rejects impossible jumps: more than about 1.5 times top speed since the last check. See [networking and security](../../04-engineering-and-tools/networking-and-security.md).
- **How the truck drives:** UNKNOWN. Ask for two versions behind one switch: wheels on constraints, and a simple box pushed at a set speed. Compare them on the phone, then delete one. [Vehicles and physics](../../09-reference-library/effects/vehicles-and-physics.md) compares ready-made chassis.

Numbers: copy [storm-chasing.json](storm-chasing.json) to `src/ReplicatedStorage/StormConfig.json`. Rojo turns a [`.json` file into a ModuleScript](https://github.com/rojo-rbx/rojo.space/blob/master/docs/sync-details.md), so the game and the simulation read the same file. The inner radius, pull and warning times aren't in it yet. Put them in one Luau config module until the feel is settled.

Do not build: money, upgrades, saving, crew seats, other hazards, menus, art, sound beyond one wind loop.

Done when:
- [ ] Full throttle from 60 studs escapes the tornado, 5 times out of 5.
- [ ] Standing still inside the inner ring loses the load every time.
- [ ] Two clients see the tornado in the same place, to within a few studs.
- [ ] The minimap shows the tornado from the far corner of the map.
- [ ] A client that teleports the truck into the bank zone gets nothing.
- [ ] Playable with one thumb on a real phone for 10 minutes.
- [ ] No errors in the console during a 5-minute solo test and a 2-client test.

Before coding: restate the goal, list assumptions, propose files, ask about anything marked UNKNOWN. After coding: list what changed, what is NOT TESTED, and which values to tune first. Don't claim it's fun.

### Milestone 2, "Loop" (only if milestone 1 passes)
The full map size, all three hazards, money, the first five upgrades and the scripted first five minutes. **Question:** does the third upgrade make people want the fourth?

### Milestone 3, "Crew" (only if solo works)
Passenger seats: a camera operator who aims to record faster, a spotter who marks a storm for everyone, a mechanic who shortens a stall. **Question:** do two friends in one truck laugh or talk more than two in separate trucks?

## What the simulation says
Run it yourself from `01-design-and-loops/tools/`:

```bash
python3 chase_sim.py ../examples/storm-chasing.json
python3 chase_sim.py ../examples/storm-chasing.json --sweep map.size=5000,6000,9000,12000
```

| Finding | Design consequence |
|---|---|
| On this map a chase lasts only about 11 s | Small maps don't feel like chasing. At 12,000 studs it is 22 s, but the gap between upgrades goes over 5 minutes |
| With 8 storms active the drive drops to about 9 s | Keep about 4 active. More storms make the game less of a chase |
| Leaving at 75% full pays about the same as staying to 100% | Good: neither is always right. Check this again after every change to risk or capacity |
| Raising truck speed from 100 to 130 shortens the chase to under 9 s | Speed upgrades eat the core activity. Prefer sensor, storage and armour upgrades after the first two |

## Matching references
- **Screens:** [UI specs](../../09-reference-library/ui/ui-specs.md) for the minimap, truck HUD, warnings, seats and upgrades.
- **Effects:** [recipes 1-7](../../09-reference-library/effects/effect-recipes.md) for the tornado, lightning, dust, wind and rewards.
- **Look and colour:** [storm mood board](../../09-reference-library/art/prototype-mood-boards.md#1-storm-chasing) and [colour script](../../03-art-and-ui/color-and-attention.md).
- **Atmosphere:** [the storm example](../../03-art-and-ui/living-maps.md#example-the-storm-chasing-map) in living maps.

Those pages describe later milestones. If one disagrees with this brief, this brief wins.

## Sources and gaps
Measured: tracker data as above. Official: creator-docs pages linked above (26 December 2026 commit). Design and numbers are ours.

**Gaps:** the targets in the JSON file are our guesses, except driving time under a third of the cycle, which adapts a [Community threshold](../core-and-meta-loops.md#write-it-with-a-stopwatch). The simulation ignores terrain, other players and human hesitation. It treats being caught as a chance that grows the longer you stay, not as an inner ring, so tune the ring by hand until about 1 run in 5 ends badly. We found no source for good one-thumb driving on phones.
