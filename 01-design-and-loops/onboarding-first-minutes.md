# Onboarding: the first five minutes

**Key takeaways**
- The first session is the game itself, not a tutorial in front of it.
- Roblox advises reaching the fun in 5 minutes or less; competing for attention on the platform, aim for the first reward in seconds.
- Early exits also hurt reach: first-play bounce is a negative signal in Home recommendations.
- Teach by pointing and doing. Show help only to players who are stuck.
- Script the first five minutes, watch strangers play it, then fix the largest drop-off.

## Why it matters
- **Official:** players [hop between games easily, so experiences that get to the fun quickly tend to do better](https://github.com/Roblox/creator-docs/blob/main/content/en-us/production/game-design/design-for-roblox.md), and long tutorials cause bounces.
- **Official:** [first-play bounce rate is a negative recommendation signal](https://github.com/Roblox/creator-docs/blob/main/content/en-us/discovery.md) (checked Dec 2026; ranking rules change).
- **Measured:** GameAnalytics' 2026 report gives [10.3% median next-day return across 500+ Roblox games with 1M+ monthly users](https://www.gameanalytics.com/reports/2026-roblox-report). GameAnalytics' 2023 report gave [12-15%](https://gamedevreports.substack.com/p/gameanalytics-key-roblox-and-games) for a different sample (via a summary; the report page itself shows no figure). Either way, most players only ever see the first session.
- **Measured:** badge counts show how early gates filter people. In a [25 Nov 2026 snapshot](https://github.com/blushneybusiness-glitch/roblox-game-design/blob/main/data/badges.csv), A Dusty Trip's 1,000-metre badge had 25% as many awards as its welcome badge; Doors' first-monster badge ("Out Of My Way") had 55%. Lifetime counts and badges added at different dates make these indicative.

## What onboarding must do
Roblox's three goals: [teach the essentials, get to the fun quickly, leave players wanting more](https://github.com/Roblox/creator-docs/blob/main/content/en-us/production/game-design/onboarding.md). By minute five a new player should be able to say:
1. What do I do? (verb)
2. Why? (what it gets me)
3. What am I trying to get next? (visible goal)

## Script template with starting gates
Times are Community targets [derived from collect-and-earn hits](https://github.com/blushneybusiness-glitch/roblox-game-design/blob/main/foundations/05-first-session.md), adapted here. Round and horror games run slower.

| Time | Gate | Design rule | Tide pool example |
|---|---|---|---|
| 0:00-0:05 | First input | The object to act on is in front of the spawn, facing the camera | A glowing shell 8 studs ahead |
| 0:05-0:15 | First reward | Cannot fail; not the dullest reward | Shell pops, coins fly to the counter |
| 0:15-0:30 | Title's promise happens | The thumbnail's scene occurs in play | The tide rushes out, revealing dozens |
| 0:30-0:60 | First purchase | Affordable to the coin; visibly changes the avatar or world | Bigger bucket appears on the back |
| 1:00-3:00 | Second and third loop | One new idea at a time | Rare shell in riskier water |
| 3:00-5:00 | Wanting more | One long goal and one advanced player visible | Locked reef gate; neighbour's full tank |

Do not open shops, daily reward windows or offers automatically during this script.

## Techniques
| Technique | Use | Roblox example |
|---|---|---|
| [Visual pointers](https://github.com/Roblox/creator-docs/blob/main/content/en-us/production/game-design/onboarding-techniques.md) | Replace text; helps young and non-English players | Beam to the target, bouncing arrow, dimmed UI with one lit button |
| World signs | One core rule | *Color or Die* puts its survival rule on a sign in the line of sight |
| Contextual tutorial | Teach on first use | *Squishmallows* explains combining only when you hold matching items |
| Timed hint | Help only the stuck | If most testers act within 10 s, highlight at 11 s |
| Quest as tutorial | Longer systems, one per quest | Each objective doubles as a funnel step |
| Feedback on every action | Prevents "is it broken?" | Sound, number and object change together |

All of these are **Official** guidance from the page linked in the first row and the [quest design page](https://github.com/Roblox/creator-docs/blob/main/content/en-us/production/game-design/introduction-to-quest-design.md).

**Starter gifts:** give enough currency for one meaningful choice, not enough to skip the loop. Roblox suggests testing different starting amounts.

**Friction checks:** playable with one thumb; first objective visible on a small screen; no choice needed before the player understands it (class, team, plot); save loads before the first purchase; joining a friend does not dump a newcomer into endgame.

## Measure it
**Official:** use [`LogOnboardingFunnelStepEvent`](https://github.com/Roblox/creator-docs/blob/main/content/en-us/production/analytics/funnel-events.md). It fires from the server in published games only, so record timestamps by hand in Studio tests.

Suggested steps: 1 joined and loaded → 2 first input → 3 first reward → 4 first purchase → 5 second purchase → 6 saw long goal → 7 five minutes played.

| Largest drop | Likely cause | First fix |
|---|---|---|
| 1 → 2 | Load time, spawn facing wrong way, no obvious object | Move the object, turn the spawn, cut spawn-area assets |
| 2 → 3 | First attempt can fail or takes too long | Rig the first attempt |
| 3 → 4 | Shop not found or price too high | Walk-over purchase pad beside the seller |
| 4 → 5 | Second loop slower than the first | Lower the second price |
| 5 → 7 | No reason to continue | Show the next area and its requirement |

Fix one step per build. With under a few hundred new players, trust watching people over percentages.

## Common mistakes
- A slideshow tutorial with high completion and poor return: it measured obedience, not interest.
- Testing only with friends who heard you explain the game.
- Teaching the shop, pets, rebirth and trading in the first session.
- Putting the first hard jump or enemy before the first reward.
- A UI full of buttons that do nothing useful yet. Reveal each when needed.

## Sources
Official: onboarding, onboarding techniques, design for Roblox, retention ("ideally in 5 minutes or less"), funnel events and discovery pages (creator-docs, 24 Dec 2026). Community: blushneybusiness-glitch handbook, Nov 2026.

**Gaps:** no official second-by-second targets exist. A "95% at 30 s / 87% at 1 min / 65% at 5 min" survival bar circulates, but the handbook that reports it could not find a written source; do not treat it as a benchmark.
