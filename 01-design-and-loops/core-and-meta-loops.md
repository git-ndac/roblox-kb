# Core and meta loops

**Key takeaways**
- A loop is real only when every step has a time, an input and a visible result. "Collect, upgrade, unlock" is not a design.
- Roblox's model: minute-to-minute interaction → most repeated action → progression engine. Build in that order.
- Prove the action is fun without rewards before adding pets, rebirths or dailies. Incremental games are the exception: there, test whether the *visible growth* is satisfying.
- Every wait must be shortened, given a job, made tense, or moved off-screen.
- Stack loops by time scale (seconds, minutes, session, day, week). An empty scale is where players leave.

## The three layers of a core loop
**Official:** Roblox splits a core loop into [minute-to-minute interaction, the most repeated set of actions, and a progression engine](https://github.com/Roblox/creator-docs/blob/main/content/en-us/production/game-design/core-loops.md). Its action-RPG example is explore → fight → upgrade, with upgrades improving the next round of exploring and fighting.

The test is the return arrow: **does the reward change the next pass?** If "upgrade" only makes a number larger, the loop has a scoreboard, not a progression engine.

| Reward changes... | Example | Strength |
|---|---|---|
| Where you can go | Speed opens a gap; a boat opens an island | Strong: new sights and goals |
| What you can attempt | A net catches fish the rod cannot | Strong: new decision |
| How fast you repeat | +20% income | Weak alone; needs a visible goal to buy |
| How you look to others | Bigger base, rare pet following you | Strong on Roblox because servers are shared |

## Write it with a stopwatch
The most useful Community technique found is the [timed loop table](https://github.com/blushneybusiness-glitch/roblox-game-design/blob/main/foundations/04-core-loop.md) (MIT-licensed handbook, Nov 2026, AI-assisted research; its thresholds are the authors' own reading, not measurements). Example for an invented "tide pool" collecting game:

| Step | Input | Seconds | Decision? | What visibly changes |
|---|---|---|---|---|
| Spot shells as the tide goes out | Look, run | 6 | Near common or far rare? | Shells glint; the far one is a different colour |
| Grab | Tap | 1 | No | Shell pops into the bucket |
| Go deeper or bank | Run | 8 | Yes: the wave timer is showing | Water line returns |
| Bank at the stall | Walk in | 3 | No | Coins fly to the counter |
| Buy bucket or flippers | Tap | 4 | Capacity or speed? | Tool changes on the avatar |

Totals: 22 s per pass, three choices per pass (about 8 a minute), no step without input.

Starting thresholds from that handbook (**Community**):
- Dead time (no input and no decision) under one third of the cycle.
- At least one real decision a minute. Holding a button is not a decision.
- A number or object visibly grows at least four times a minute early on.
- No skill gate before the first reward.

### Fixing waits
| Treatment | Roblox implementation |
|---|---|
| Shorten | Auto-collect radius, teleport home, first crop ready in seconds |
| Give it a job | Reposition, aim, train or sort while income accrues |
| Make it the tension | Carry the prize home while a guard or tide closes in |
| Move it off-screen | Store `os.time()` on the server and compute growth on the next join |

## Loop templates
Starting shapes, not recipes. Cycle times are our suggestions to test.

| Template | Core loop | Meta loop | Usual failure | Solo cost |
|---|---|---|---|---|
| Collect and upgrade | Gather → sell → buy tool → reach better area | Zones, collection, rebirth | Next zone is the same with bigger numbers | Low |
| Tycoon | Income → buy building → more income | Finish base, prestige, new theme | Player stands and waits | Low to medium |
| Reach and retrieve | See prize → gain reach → grab → carry home → display | Collection, bigger base | Losing already banked items causes grief | Low to medium |
| Run and bank | Enter → go deeper or leave → bank → upgrade | Classes, deeper floors | Hiding or waiting is optimal | Medium |
| Round | Vote → role → play → result → rematch | Cosmetics, ranks | Dead with few players | Medium; needs population |
| Obby or skill | Attempt → fail → retry → checkpoint | Harder courses, times, badges | Gate too early; content used once | Low code, constant content |
| Grow and return | Plant → leave → return → harvest → better seed | Rare variants, weather, trading | Timers replace play | Low |
| Social sandbox | Pick role or outfit → meet → improvise | Homes, vehicles, jobs | Empty server has no game | High content and safety needs |

For a first solo game, prefer templates that work with **one player on the server**: collect and upgrade, reach and retrieve, grow and return, or a short obby.

## Meta loops: the loop stack
| Finishes every | Player gets | Tide pool example |
|---|---|---|
| 3-10 s | Immediate feedback | A shell pops into the bucket |
| 30-90 s | A purchase or milestone | First flippers |
| 5-10 min | A new area or ability | The reef gate opens |
| Session | A set or visible change | Tank shelf complete |
| Day | A fresh reason to return | Overnight tank growth, new tide chart |
| Week | Something new or shared | Storm event with rare shells |

Fill the first four rows for a prototype. Add day and week rows only once strangers repeat the first four voluntarily.

**Official** retention docs map these layers to metrics: [core loop and first session affect D1, progression affects D7, and endgame plus social systems affect D30](https://github.com/Roblox/creator-docs/blob/main/content/en-us/production/analytics/retention.md).

## Diagnose a loop
| Symptom | Check first | Try |
|---|---|---|
| Leaves in minutes 1-3 | Longest step with no input | Shorten it or give it a job |
| Leaves the game running and tabs out | Decisions per minute | Add near/safe against far/risky |
| Long sessions for a few, tiny for most | Early skill gate | Make first attempts unfailable |
| Good first hour, no return | Day and week rows | Unfinished visible goal, then a clock or event |
| Unlocks everything and quits | The action itself | Improve feel or change the verb; do not add content |
| Identical when alone and in a full server | Interactions between players | Show, help, trade, race or take |

## Worksheet: loop design
Copy this for each concept. Unknown cells are the next thing to prototype.

```markdown
LOOP WORKSHEET: <name>
Verb sentence: You <verb> <object> to <immediate outcome>.
Why repeat it? (pick one main) skill / choice / discovery / transformation / anticipation / people / physical comedy

| # | Step | Player input | Seconds | Decision? | Sees and hears | What changes |
|---|------|--------------|---------|-----------|----------------|--------------|
| 1 |      |              |         |           |                |              |
| 2 |      |              |         |           |                |              |
| 3 |      |              |         |           |                |              |
| 4 |      |              |         |           |                |              |

Cycle time: __ s   Dead time: __ s (__%)   Decisions/min: __   Visible gains/min: __
Reward changes the next pass by: ______
Each wait is: shortened / given a job / made tense / moved off-screen

Strip test: with currency and unlocks removed, would I do this 10 times? Y/N because ___
Solo test: does it work with 1 player on the server? Y/N because ___
Tenth-pass test: what is different on pass 10? ___

| Finishes every | What finishes | What it opens next |
|---|---|---|
| 3-10 s  | | |
| 30-90 s | | |
| 5-10 min| | |
| Session | | |
| Day     | | |
| Week    | | |

Riskiest assumption: ___
Cheapest build that tests it: ___
Stop or change if: ___
```
The "strip test" and "reason to repeat" prompts are adapted from [wedxvgt2/roblox-game-design](https://github.com/wedxvgt2/roblox-game-design/blob/main/references/core-loop.md) (**Community**, Dec 2026).

## Sources
Official: core loops and retention docs, creator-docs repo snapshot 24 Dec 2026. Community: the two GitHub handbooks linked above. The tide pool example, the template table and its solo ratings are ours.

**Gaps:** no controlled data was found on ideal loop length, dead time or decision rate. Treat every threshold here as a hypothesis.
