# Game concepts

## Key takeaways
- Prototype these first: **Last Ferry**, **You Are the Bait** and **Snowball**. Each has a one-line pitch, a small first version and a stop rule.
- Six strong alternatives follow. Ten more ideas are lower priority or mostly taken by existing games.
- The rankings are judgement scores on eight filters, not predictions. None of the ideas has been tested.
- Next step: follow the [release strategy](08-release-strategy/README.md).

24 ideas for a solo developer using Claude Code: 19 added 27 December 2026, plus the original five. **None has been tested.** They are prompts to react to, not predictions. For how to test them, see [release strategy](08-release-strategy/README.md).

All aim to work with one player and be better with two to four, suit a 16+ first audience at a Moderate rating or milder, and need no typed chat. Names are placeholders and have not been checked for conflicts.

**How they were ranked.** Each idea was scored 1-5 on eight filters from this knowledge base: feel, free variety, small groups, reasons to return, low art load, testable alone, clear in one line, and different from existing games ([scores](08-release-strategy/idea-scores.csv), [script](08-release-strategy/score_ideas.py)). The scores are judgement calls, so read them as rough tiers. "Different" follows a search of titles and descriptions in a [tracker](https://github.com/Sirrseals03/roblox-trend-tracker) of games that reached about 300 players at once. That search misses smaller games and games described in other words.

## Prototype these first

### 1. Last Ferry
**Pitch:** balance an overloaded ferry until it docks.
- **Loop:** let odd passengers and cargo aboard, shift weight as the deck tilts, dock, get paid for whatever is still on board, buy a stranger boat.
- **Free variety:** random passengers, waves and cargo that slides.
- **First version:** one boat, one 2-minute crossing, six passenger types, three upgrades.
- **Biggest unknown:** whether a tilting deck feels good on a phone. Fake the tilt with simple maths before trying real boat physics.
- **Stop if:** most testers don't start a third crossing.
- **Nearest games found:** none with this loop.

### 2. You Are the Bait
**Pitch:** one friend is bait, the others reel.
- **Loop:** the bait dangles in dark water and lures something huge; the crew on deck choose when to pull; sell the catch and go deeper.
- **Free variety:** creatures with different tells, plus players panicking.
- **First version:** one boat, one depth, four creatures each with one clear tell. Solo, you are the bait and a simple winch bot pulls when you signal.
- **Biggest unknown:** whether the person on deck has enough to do.
- **Stop if:** testers only want to play one of the two roles.
- **Nearest games found:** many fishing games. *BE A FISH BAIT!* also has you "become the bait", inside a training and collecting game, at about 37 players a day in late December. No game was found where a crew fishes with a friend. *(Corrected 28 December: this said no game had a player as bait.)*

### 3. Snowball
**Pitch:** roll downhill, grow huge, swallow the village.
- **Loop:** steer a snowball, absorb things smaller than you, avoid things bigger than you, smash the target at the bottom, upgrade, take the next mountain.
- **Free variety:** routes, and what sticks to you.
- **First version:** one slope, one-thumb steering, about 30 simple props in four sizes, a 90-second run.
- **Biggest unknown:** a reason to return after the first hour. Snow is also seasonal, so check the idea survives as mud, dough or slime.
- **Stop if:** rolling isn't fun with upgrades switched off.
- **Nearest games found:** Snowball Battles (roll, grow, launch at players) and Grow a Snowman, both small. Yours must be about the descent.

## Strong alternatives

| Idea | Pitch | First version | Biggest unknown |
|---|---|---|---|
| **You're the Haunting** | You are the ghost; scare the tourists out | One house, five scare tricks, NPC visitors with visible nerves | Making NPC reactions readable and funny |
| **Drop It Clean** | Demolish the building, spare the neighbour's | Ten small towers, three charges, a tidy-fall score | Collapse physics on cheap phones |
| **Order Up** | Carry a ridiculous stack of plates to the table | One café, one-thumb balance, stack grows each trip | Depth beyond the first ten minutes |
| **Human Pinball** | You are the ball; friends work the flippers | One table, three targets, solo auto-flippers | Whether being the ball feels in control |
| **Under the Sofa** | Tiny people salvage lost things from under a sofa | One sofa, grab and haul, a vacuum cleaner as the threat | Standing out among "be tiny" games |
| **One-Room Dungeon** | The same room, rearranged and nastier each time | One room, 12 modifiers, two weapons | Combat feel, which is slow to tune |

## Lower priority

| Idea | Pitch | Why it is lower |
|---|---|---|
| Storm Chasers | Drive in, film the tornado, get out | Close to *Chase a Storm!* (crews of four, truck upgrades; 8,109 players on its best day, 1,116 on 23 December), *Twisted* and *Helicity*. Vehicles and a map are heavy work. See the [worked brief](01-design-and-loops/examples/storm-chasing-brief.md) for ways to differ |
| Don't Wake the Giant | Climb a sleeping giant and steal from its pockets | Several "don't wake them" games already |
| Runaway Food Truck | Cook in a truck rolling downhill | Two hard systems at once |
| Living Exhibit | Pose as a museum statue while the guard passes | Close to prop hunt; weak when alone |

## Mostly taken already
These looked good until the check found a close match. Roblox [reduces visibility for near-copies](https://github.com/Roblox/creator-docs/blob/main/content/en-us/discovery.md), so skip them unless you have a real twist. Player counts are daily averages from the tracker.

| Idea | What already exists |
|---|---|
| Hold Back the Tide (build sand walls against waves) | *Stop The Tsunami!* does exactly this: best day about 32,000 players, about 1,250 now |
| High-Rise Wash (clean skyscraper windows) | *Clean The Skyscraper!*: best day about 2,300, about 10 now |
| Pack the Truck (moving company) | *Moving House Simulator!* and *Moving Out!*, both under 100 now |
| Tidy Thief (sneak in and steal) | *Sneaky Thief*: about 19,000 now |
| Marble Siege (you are the attacking wave) | *Reverse Tower Defense*: about 33,000 now |
| Rope Team (climb while tied together) | *Chained* and several others |

## The original five, rechecked

| Idea | Pitch | After the check |
|---|---|---|
| **Keep the Light** | Push a lamp through the dark before it dies | Still open. Co-op survival with a light to protect; keep it to 10 shuffled map pieces and one threat |
| **Oversized Delivery** | Carry absurd cargo together without wrecking it | Still possible. Carry-together obbies and *Dangerous Cargo!* (ships) are neighbours. Test two players on one object, on phones, first |
| Unbury It | Clean a giant buried thing, sweep by sweep | Now crowded: *Dig the Desert!* has buried ships, relics and a museum (about 5,700 now) |
| Lost Property | Spot items that are wrong at the counter | Crowded: at least 23 current anomaly games by title, and *Is It Haunted?* uses the same decide-at-the-counter format |
| One Swing | A 60-second duel with one timed button | Duels are crowded, and lag makes this hard to test alone |

## Next step
1. Cross out any idea you wouldn't enjoy working on for six months.
2. Follow the [release strategy](08-release-strategy/README.md): quick toys first, then three private prototypes.
3. Fill in the [one-page design doc](01-design-and-loops/one-page-design-doc-template.md) for each prototype and give it to Claude Code as the brief.
