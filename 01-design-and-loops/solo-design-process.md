# Solo design process: from no idea to a tested game

**Key takeaways**
- Do not wait for a perfect idea. Generate 20, write 5, prototype 3, continue 1.
- Prototype one uncertain verb in grey boxes. No saves, shop or art.
- AI makes *features* cheap, not *evidence*. The bottleneck is watching people play, so limit how much is built between tests.
- Your first game should work with one player on the server, one map, one currency and data-driven content.
- Watch 5 strangers per round without explaining anything. Continue only if they repeat the action by choice.

## Step 1: no idea → three testable concepts (about 3 short sessions)

### Session A: collect raw material (60-90 min)
Play 6 games for 10 minutes each: 2 popular, 2 rising, 2 you simply enjoy. Roblox recommends [playing similar games, reading player talk and watching videos](https://github.com/Roblox/creator-docs/blob/main/content/en-us/get-started/strategies.md). For each, write:
- the verb;
- the moment you wanted to do it again;
- the moment you were bored;
- one thing players were asking for or making fun of.

Then list 10 satisfying **real-life** actions (peeling, stacking, sorting, sneaking, fishing something from under a sofa). [Folder 02](../02-genres-and-case-studies/) covers genres.

### Session B: generate 20 one-liners (45 min)
Use: **"You [verb] [object] to [immediate outcome], but [tension]."** Four generators:

| Generator | Prompt | Example |
|---|---|---|
| Change one rule | Keep a familiar loop; change who chooses, what is at risk, or how you move | Fishing where you *are* the bait |
| Real action + growth | Satisfying chore, then visible progress | Pressure-wash a giant buried statue |
| Two pleasures, one object | The object must serve both halves | Your backpack is also your boat |
| Feeling first (MDA) | Pick a feeling, then find rules that cause it | "Sneaky pride" → hide in plain sight in a museum |

Change the **verb or stakes**, not just the theme. Community case comparisons suggest [followers that changed the verb did better than reskins](https://github.com/blushneybusiness-glitch/roblox-game-design/blob/main/foundations/03-idea-and-reference.md); these are selected examples, not proof. Roblox also says it [reduces visibility of non-unique games](https://github.com/Roblox/creator-docs/blob/main/content/en-us/discovery-faq.md) (**Official**, Dec 2026).

Using Claude here: ask for 30 variations on *your* observations, then discard anything you cannot picture as a five-second silent clip. Do not ask it which idea will succeed. It has no evidence.

### Session C: filter to three (45 min)
Score 0-2 each. Drop anything with a 0 in the first four rows.

| Test | 2 means |
|---|---|
| Five-second clip | A stranger understands it with no sound or text |
| Works alone | Fun with 1 player on the server |
| Buildable grey-box | Playable in 1-3 days with parts and simple scripts |
| Cheap content | New content is a row in a table or a rearranged kit |
| Tenth repeat | You can say what differs on attempt 10 |
| Thumb-friendly | Move plus one button |
| You want to play it | You would test it 100 times |

Choose three with **different riskiest assumptions**, not three versions of one idea. Fill a [loop worksheet](core-and-meta-loops.md#worksheet-loop-design) for each.

## Step 2: apply MDA to stay honest
MDA (Hunicke, LeBlanc, Zubek, 2004) separates **mechanics** (rules), **dynamics** (what happens when people play) and **aesthetics** (what they feel). Designers work from rules towards feeling; players meet the feeling first ([paper](https://users.cs.northwestern.edu/~hunicke/MDA.pdf), search snippet only). It lists eight kinds of fun: sensation, fantasy, narrative, challenge, fellowship, discovery, expression, submission (relaxed pastime).

| Aesthetic target | Wanted dynamic | Roblox mechanics to try | Evidence in a playtest |
|---|---|---|---|
| Discovery | Players leave the path | Hints on the horizon, silhouettes in a collection book | "What's over there?" |
| Fellowship | Strangers cooperate without chat | Shared goal, emote pings, both rewarded | They wait for each other |
| Challenge | "One more try" | Instant respawn, visible cause of failure | Retries without prompting |
| Expression | Players show off | Placeable décor, visitors, likes | Rearranging without reward |
| Submission | Calm repetition | Steady feedback, no failure, visible growth | Long, quiet sessions |

Pick one main and one supporting target. When a test fails, ask which link broke: did the rule not create the behaviour, or did the behaviour not feel good? If players hide all round in a chase game, "add a coin reward" treats the wrong link; changing the safe-spot rule may treat the right one.

## Step 3: prototype
**Official:** prototypes should be [fast and test part of a feature, not all of it](https://github.com/Roblox/creator-docs/blob/main/content/en-us/production/game-design/prototyping.md). Paper suits economies, rules and UI; Studio suits movement, timing and feel. Roblox warns that paper can give false positives.

The time boxes below suit a single idea. If you are testing several, use the stricter limits in the [release funnel](../08-release-strategy/README.md#the-recommended-funnel).

| Stage | Question | Include | Exclude | Suggested box |
|---|---|---|---|---|
| Toy | Is the verb worth repeating? | One verb, one object, sound, grey boxes | Currency, saves, menus | 1-3 days each |
| Loop | Does the reward change the next pass? | Worksheet loop, 3-5 purchases | Rebirth, dailies, art | 3-5 days |
| Slice | Do strangers get through 10 minutes? | First-session script, basic UI, saves | Second map, trading | 1-2 weeks |
| Small release | Do people return? | Collection, one return reason, analytics | Anything unproven | 2-4 weeks |

The time boxes are our planning guesses for part-time to full-time solo work, not measured data. If a stage overruns by half, cut scope before adding time.

### Working with an AI coding assistant
1. Hand it the [one-page brief](one-page-design-doc-template.md), then ask for **one milestone**, not "the game".
2. Require tunables in one config module, content in data tables and server-side control of currency.
3. Ask for a plan and a list of assumptions first. Correct those before code.
4. Every task ends with something you can check in Studio in two minutes.
5. Commit each working step. Throw away prototype code when the design changes.
6. Do not accept extra systems because they were generated quickly. Each adds testing, tutorial, UI and save-migration work.
7. Never let it report a feature as fun or a test as passed unless a person did it. Mark untested things `NOT TESTED`.

## Step 4: scope for one person
| Keep | Cut from version 1 |
|---|---|
| One verb, one map, one currency | Second currency, crafting tree |
| 3 areas made from one kit | Open world |
| 12-20 collectibles from 3-4 base models | Dozens of unique rigs |
| Visible bases or tools | Trading, guilds, ranked play |
| Free official packages for dailies or missions | Custom season system |
| Simple server-checked rules | Physics-heavy multiplayer combat |

**Scope arithmetic:** estimate each system as build + UI + save + tutorial + bug-fixing. A "small" pet system easily touches inventory, equip UI, following, saving, balance and mobile layout. Count those pieces, not the headline.

**Swap rule:** nothing enters version 1 unless something of similar size leaves. Keep a "later" list so ideas are not lost.

**Risk order:** build the riskiest assumption first. Known work such as menus can wait.

## Step 5: playtest without a team

### Ways to give access
**Official** ([publishing docs](https://github.com/Roblox/creator-docs/blob/main/content/en-us/production/publishing/publish-games-and-places.md), Dec 2026):

| Stage | Access setting | Use for |
|---|---|---|
| You alone | Studio play and Studio's multi-client test | Bugs, replication |
| First outsiders | **Early testers**: up to 10 friends of similar age or trusted friends, before release; age-check rules apply | Is it understandable? |
| Wider circle | **Friends** or **Playtesters** audience setting | Repeat rounds with new people |
| Quiet public test | Release publicly and enable **Exclude from recommendations** | Strangers, first analytics |
| Real test | Public, recommendations on | D1, session time |

A simple release goes to age-checked players 16+. Reaching under-16s needs more verification and [100 plays from "highly engaged" players in 60 days](https://github.com/Roblox/creator-docs/blob/main/content/en-us/production/publishing/kids-and-select.md). So early public testers may be older than your eventual audience.

### Where to find people
No official recruiting service was found; these are Community suggestions, mostly from DevForum threads seen as search snippets.
- **Tester swaps.** Offer 15 minutes on another solo developer's game for 15 on yours. Developers are good at finding bugs and poor stand-ins for normal players.
- **DevForum and creator Discords.** Ask for a specific thing: "10 minutes, phone, tell me where you got stuck". Read each server's rules and channels first ([example thread](https://devforum.roblox.com/t/how-do-i-get-testers-for-my-game/2923849), search snippet only).
- **People you know.** Friends, siblings, classmates. Best for observing live; use each person as a "first-time player" only once.
- **A Roblox group.** Invite anyone who enjoyed a test. It becomes your repeat-test pool. A small cosmetic thank-you works better than cash.
- **A small ad burst.** Useful later, once testers understand the game. See folder 05; ad players can behave differently.

If testers are under 18, get a parent's agreement for recordings or calls, keep contact on-platform, and collect no personal details.

### Run a round (5 people, 15 minutes each)
1. Say only: "Play as you normally would. I can't answer questions. I'm testing the game, not you." Use a phone for at least half.
2. Write timestamps, not opinions: first input, first reward, first purchase, longest pause, first unprompted repeat, first sigh or laugh, when they would have left.
3. Stay quiet for 10 minutes. If they are stuck for over a minute, note it, then help.
4. Ask: What were you trying to do? What did you want next? What was annoying? What would you tell a friend this game is?
5. Avoid "Did you like it?" People are polite. "Can I keep playing?" is stronger evidence than praise.

**Why five?** A problem that hits one third of players appears at least once in 87% of five-person rounds (`1 - (2/3)^5`). Five people cannot tell you retention or prove that an idea will succeed.

**Remote version:** ask for a screen recording. Otherwise show an in-game debug panel with the timestamps above and have testers send a screenshot.

### Decide
| Result | Action |
|---|---|
| 0-1 of 5 repeat the verb voluntarily after one targeted fix | Stop; try the next concept |
| 2 of 5 repeat | Unclear: make one change, test 5 new people, then decide |
| They repeat but are confused | Keep; fix onboarding and test 5 new people |
| They love one side detail | Rebuild around it |
| 3+ of 5 repeat, state a next goal and ask for more | Build the next stage |

These cut-offs are ours; write yours down **before** the test. A postponed decision usually becomes another feature.

### When analytics start to help
- Small numbers mislead. To detect D1 moving from 10% to 13% you need roughly **1,800 new players per version** (standard two-group estimate, 80% power, 5% significance).
- Roblox [Experiments](https://github.com/Roblox/creator-docs/blob/main/content/en-us/production/experiments.md) run 14-60 days and show the smallest effect they can detect. For a new game, observation and funnels come first.
- Change one major thing per build, and write what you expected.

## A six-week example plan
| Week | Output | Gate |
|---|---|---|
| 1 | 20 one-liners, 3 worksheets, 1 toy | You play it for 10 min without being bored |
| 2 | Two more toys; 3-5 testers across them | Pick one or restart |
| 3 | Loop with config and simulation | Reward changes the next pass |
| 4 | First-session slice, saves | 5 new testers reach the first purchase unaided |
| 5 | Collection, one return reason, phone polish | 3+ of 5 ask to continue |
| 6 | Quiet public test with funnel events | Fix the largest drop-off, then decide |

## Sources
Official: strategies, prototyping, publishing, kids and select, experiments (creator-docs, 24 Dec 2026). Community: [playtest protocol and scope tiers](https://github.com/wedxvgt2/roblox-game-design/blob/main/references/scope-and-validation.md) (Dec 2026) influenced the test method; blushneybusiness-glitch handbook.

**Gaps:** no reliable data on solo Roblox success rates, typical build times or best places to recruit testers. DevForum pages could not be opened directly.
