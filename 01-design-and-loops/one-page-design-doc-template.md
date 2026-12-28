# One-page design doc and AI build brief

**Key takeaways**
- Part A is for deciding. Part B turns those decisions into instructions a coding assistant can follow.
- An empty line is useful: write `UNKNOWN` and how you will find out. Do not let the assistant fill it silently.
- "Not in this version" and "Done when" prevent more wasted work than the feature list.
- Fill Part A before the toy prototype, Part B for each milestone. Delete lines that do not apply.

## How to use it
1. Fill sections 1-4 in 20-30 minutes. If you cannot write the verb sentence, return to the [idea method](solo-design-process.md#step-1-no-idea--three-testable-concepts-about-3-short-sessions).
2. Complete the [loop worksheet](core-and-meta-loops.md#worksheet-loop-design) and copy its totals.
3. Save it in the repo as `DESIGN.md`. Tell the assistant to read it first and to ask before contradicting it.
4. Paste **one** Part B milestone per session.
5. After each playtest, update the log and change the doc before the code.

## Template (copy from here)

```markdown
# DESIGN: <working title>
Version: __  Date: __  Stage: idea
<!-- Stage is one of: idea, toy, prototype, slice, production, polish, launch, live. See BUILD-A-GAME.md in the knowledge base. -->
Mark every claim: DECIDED, GUESS (needs a test) or UNKNOWN.

## PART A: DESIGN (about one page)

### 1. Promise
- Verb sentence: You <verb> <object> to <outcome>, but <tension>.
- A player tells a friend: "It's the game where you ___."
- Main feeling: ___   Supporting feeling: ___
- Five-second silent clip: ___
- Closest existing game: ___   What I keep: ___   The one rule I change: ___

### 2. Player and limits
- For: ___   Session length: __ min   Device first: phone
- Inputs: move + ___
- Works with 1 player on the server? Y/N   Server size: __
- Maker: solo, __ h/week, target small release on ___

### 3. Core loop
1. ___ (__ s) -> 2. ___ (__ s) -> 3. ___ (__ s) -> back to 1
- Cycle __ s, dead time __ %, decisions/min __
- The reward changes the next pass by: ___
- What differs on pass 10: ___

### 4. First five minutes
| Time | Player does | Player sees or gets |
|---|---|---|
| 0:05 | | |
| 0:15 | | |
| 0:60 | | |
| 3:00 | | |
| 5:00 | | long goal: |

### 5. Progress and economy
- Currency: ___   Sources: ___   Sinks: ___
- First purchase at __ s; next area at __ min; content ends at __ h
- Price step x__   Income step x__   Wall at ___, broken by ___
- Rebirth: none / requirement x__, reward ___

### 6. Return and social
- Unfinished, growing or approaching when they leave: ___
- What others can see: ___   What players can do together: ___
- Protected from loss: ___

### 7. World
- Areas (max 3): ___   Longest walk in the loop: __ s
- First view from spawn: ___

### 8. NOT in this version
- ___

### 9. Biggest risk and decision rule
- Riskiest assumption: ___
- Cheapest test: ___
- Continue if: ___   Stop or change if: ___

---
## PART B: BUILD BRIEF FOR THE CODING ASSISTANT

### Milestone: <name>, answers the question "<question>"
Build only this:
- ___

Rules of play (exact):
- When <trigger>, <result>, within <time>. Limits: ___
- On failure: ___   On leaving mid-action: ___   Two players at once: ___

Tunable values (all in one config module; do not hard-code):
| Key | Start value | Unit | Safe range |
|---|---|---|---|
| | | | |

Content table (data, not code):
| Id | Name | Price | Effect | Unlock |
|---|---|---|---|---|
| | | | | |

Must hold:
- Server decides currency, prices, rewards and random rolls. Clients send requests only.
- Usable on a phone: one thumb for movement, one for the action.
- Placeholder parts and sounds unless listed here: ___
- Existing project conventions and tools: ___ (or "propose first")

Do not build: ___ (copy from section 8)

Done when (I can check each in under 2 minutes):
- [ ] ___
- [ ] ___
- [ ] No errors in Output during a 5-minute solo and a 2-player test

Before coding: restate the goal, list assumptions and open questions, propose files
to add or change. Ask if an UNKNOWN affects this milestone. Suggest cuts, not extras.
After coding: list what changed, how to check it, what was NOT TESTED and which
values I should tune first. Do not claim that it is fun or balanced.

---
## TEST LOG
| Date | Build | Testers (new/returning, device) | What happened, with times | Decision |
|---|---|---|---|---|
| | | | | |
```

## Filled example (invented game, shortened)

**Part A**
- Verb sentence: You grab shells from the exposed seabed to fill your tank, but the tide returns on a timer.
- Friend line: "It's the game where you run out when the sea disappears."
- Feelings: greedy tension; pride of display.
- Loop: spot (6 s) → grab (1 s) → deeper or bank (8 s) → sell (3 s) → upgrade (4 s). 22 s.
- Reward changes the next pass: flippers let you reach the wreck and still get back.
- Loss: only the unbanked bucket. Tank contents are never lost.
- Not in this version: saves, rebirth, trading, pets, Robux items, second map.
- Riskiest assumption (GUESS): choosing to go deeper stays exciting after ten tides.
- Continue if 3 of 5 new testers play a sixth tide unprompted. Stop if 0-1 do after one fix.

**Part B, milestone "Toy": is racing the tide fun?**
- Build: one beach, a water part that retreats and returns, 20 shell spawns in 3 value bands, bucket, bank zone, score.
- Rule: the water retreats for 20 s, warns for 5 s, then returns over 6 s. If it touches you, the bucket empties and you respawn at the bank within 2 s.
- Config:

| Key | Start | Unit | Range |
|---|---|---|---|
| `lowTideSeconds` | 20 | s | 10-40 |
| `warningSeconds` | 5 | s | 2-8 |
| `returnSeconds` | 6 | s | 3-12 |
| `bucketSize` | 5 | shells | 3-10 |
| `shellValues` | 1 / 3 / 10 | points | - |

- Done when: the far shells are reachable but risky at default speed; two players cannot both collect the same shell; the warning is visible and audible on a phone.
- Do not build: a shop, saves, art or a menu.

Notice what this gives the assistant: exact timings, failure behaviour, a conflict rule and limits. "Make a fun tide game" leaves all four to chance.

## Common mistakes
- Pasting the entire doc and asking for the whole game at once.
- Writing "satisfying" or "balanced" in a build brief. State the time, number or visible result.
- Letting `GUESS` values become permanent because they are already in code.
- Changing the design in chat without updating `DESIGN.md`, so the next session works from old rules.
- Writing a 30-page doc before the toy test.

## Sources
The structure is ours, combining Roblox's [MVP questions](https://github.com/Roblox/creator-docs/blob/main/content/en-us/get-started/strategies.md) and [prototyping focus areas](https://github.com/Roblox/creator-docs/blob/main/content/en-us/production/game-design/prototyping.md) (core loop, UI, rules, edge cases) with ideas from two Community templates: [one-page design](https://github.com/blushneybusiness-glitch/roblox-game-design/blob/main/kit/templates/one-page-design.md) (MIT) and [Game Dev Underground's one-pager](https://github.com/android272/Game-Design-Document-Template) (2017, CC BY 4.0). The [kosinaz beginner template](https://github.com/kosinaz/game-design-document-template-for-beginners) is another option if you want something longer.

**Gaps:** the filled example is a paper design and has not been built or tested.
