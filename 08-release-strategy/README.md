# Release strategy: many small games or one full game?

Researched 27 December 2026.

## Key takeaways
- **Neither extreme. Use a funnel:** many cheap toys, three private prototypes, one or two small public tests, then one full game.
- **Test publicly with something small, not something rough.** Roblox ranks new games partly on how many people leave in the first session.
- **Run one public game at a time.** Claude Code speeds up building. It does not speed up watching players or running live updates.
- **Decide the stop rule before you launch.**

## The two options compared

| | Several public MVPs | One full game first |
|---|---|---|
| Best at | Finding out whether strangers care, early | Depth, polish and reasons to return |
| Main risk | Ten weak first impressions and nothing finished | Months spent on an idea nobody wanted |
| Cost to a solo developer | Split attention, repeated store pages and support | One big bet with late feedback |
| Suits | Games whose fun shows in five minutes | Story or horror games that need content to work |

## Evidence for testing early
- Roblox's own advice is to build an MVP and get it to players as soon as it's ready, including limited-time public tests ([strategies, Official](https://github.com/Roblox/creator-docs/blob/main/content/en-us/get-started/strategies.md)).
- Roblox says a poor start carries no penalty. Signals use a moving window and it keeps testing games with new users. Signals are averages per user, so small games aren't disadvantaged ([Discovery FAQ, Official](https://github.com/Roblox/creator-docs/blob/main/content/en-us/discovery-faq.md)).
- Some hits started small: 99 Nights in the Forest began as a [week-long jam that grew into three months](https://devforum.roblox.com/t/creator-spotlight-the-story-behind-99-nights-in-the-forest/4036940), and Crazy Pilots took one person [just over a month](https://www.pocketgamer.biz/what-does-it-take-to-build-and-sustain-a-game-on-roblox/) after [many unsuccessful attempts](https://www.fixgamingchannel.com/crazy-pilots-roblox-bohdan-verteletskyi-fix-stories/) (all search snippet only).

## Evidence for polish before exposure
- First-play bounce rate and play-through rate are among the four most important ranking signals ([Discovery FAQ, Official](https://github.com/Roblox/creator-docs/blob/main/content/en-us/discovery-faq.md)).
- RIVALS was tested by friends and family, then published quietly and fixed before it was announced ([Roblox newsroom](https://about.roblox.com/newsroom/2026/12/publish-listen-improve-the-feedback-loop-behind-creator-success), search snippet only).
- Slow starters rarely took off within five weeks (next section).

## What the tracker data shows (Measured)
Counts come from [roblox-trend-tracker](https://github.com/Sirrseals03/roblox-trend-tracker), 6 October to 23 December 2026, using [analyze_releases.py](analyze_releases.py).

**696 young games, followed for five weeks from when the tracker first saw them:**

| Average players in week 1 | Games | Reached 3,000+ in weeks 2-5 | Still 1,000+ in week 5 |
|---|---|---|---|
| Under 500 | 96 | 1 (1%) | 1 (1%) |
| 500-999 | 89 | 5 (6%) | 8 (9%) |
| 1,000-2,999 | 205 | 29 (14%) | 44 (21%) |
| 3,000+ | 306 | 231 (75%) | 163 (53%) |

- Week 1 was the best week for 68% of them. Only 21% kept at least half their first-week players by week 5.
- Among creators with 2+ tracked games and 1,000+ players in total, the biggest game typically holds 89% of the players. In practice one game becomes the business.
- 2026 games from creators with one or two earlier tracked games were more often above 5,000 players now (52 of 436, 12%) than those from creators with none (228 of 3,770, 6%). The pattern does not continue at three or more (6 of 83, 7%).

**Read this carefully:**
- **Failures are missing.** Games enter the tracker only after about 300 players at once. Most new games never get there, so these are not your odds of success.
- "Young" means the game page was created within 30 days of first being tracked. Page creation is not the release date. Limiting it to 7 days leaves 36 games, too few to rely on.
- A slow start going with a weak result doesn't prove the start caused it. Weaker games may simply start slower.
- Creators often use a separate group for each game, so earlier games are undercounted.

No source found measures many small releases against one big one for solo developers. The recommendation below is a judgement from the evidence above.

## The recommended funnel

| Stage | How many | Time limit each | Who plays | Move on if |
|---|---|---|---|---|
| 1. Toy: one action, grey blocks | 6-8 | 1 day | You | You keep playing after the test is over |
| 2. Private prototype: full loop once | 3 | 1 week | 5 people you watch, up to 10 early testers | Most start another round without being asked |
| 3. Small public game | 1, then a second if the first stops | 3-4 weeks to build, 2-6 weeks live | Strangers | It passes the rule below |
| 4. Full game | 1 | Ongoing | Everyone | Keep going while updates bring players back |

Time limits assume roughly full-time weeks. Stretch them if you have fewer hours, but keep the counts.

**Why not release all three prototypes?** Each public game needs its own store page, tutorial, phone testing, bug fixes and weekly attention. Watching five people play tells you if a loop is dead for much less work.

**Why more than one attempt?** If each attempt had a 10% chance, one try would give 10%, three 27% and six 47%. The 10% is only an illustration, and it assumes attempts are independent and equally good. More tries help only if each one stays good.

### What "small public game" means
- 10-20 minutes of content that is finished, not a wide game that is half done.
- Clear within 30 seconds, stable on a cheap Android phone, with sound and feedback on the main action.
- Saving works. One reason to come back tomorrow. Analytics events are in place.
- One or two fair purchases at most. Skip seasons, trading and big shops.

### How to run the public test
1. Publish to 16+ with **Exclude from recommendations** on. Fix crashes and the first three minutes.
2. Optional: buy a small number of plays. At Roblox's November 2025 average for new players ($0.0187 each, search snippet only), 500 plays would cost about $9. The [Only longer plays](https://github.com/Roblox/creator-docs/blob/main/content/en-us/production/promotion/ads-manager.md) goal costs more. Ad players don't count towards Home ranking, and paid traffic behaves differently from Home traffic.
3. Turn recommendations on and wait for about 500 new players who aren't friends.
4. Apply the [continue, fix or stop rule](../02-genres-and-case-studies/genre-selection-guide.md): continue at 10%+ D1 with a sensible session length, fix at about 7-10%, stop if still under about 7% after two rounds of fixes.
5. If too few strangers arrive to judge, change the icon, title and thumbnail first. That is a store-page problem until shown otherwise.
6. Go for [all-ages release](../05-monetization-and-growth/policy-and-safety.md) only with the game you continue. It needs a refundable 1,000 Robux per game, or two months of Plus or Premium.

### Reuse the plumbing, not the game
Build one starter project with saving, settings, analytics, shop and UI parts, and reuse it. Keep the core loop, map, title and art distinct. Roblox reduces visibility for games whose [metadata and place files closely resemble existing ones](https://github.com/Roblox/creator-docs/blob/main/content/en-us/discovery.md).

## When to break the rule
- **Go straight to one game** if a prototype already has strangers asking to play again, or the idea can't be judged without content, such as a story game.
- **Do more small releases** if you have never shipped on Roblox. Make the first one tiny and treat it as practice.
- **Stop testing and commit** once one passes. Constantly switching is its own way to fail.

## Files
- [analyze_releases.py](analyze_releases.py): reproduces the tracker counts.
- [score_ideas.py](score_ideas.py) and [idea-scores.csv](idea-scores.csv): the scoring behind [game concepts](../game-concepts.md).

## Gaps
- No Roblox data on solo developers' hit rates by number of games released.
- No figure for how many developers quit partway through a full build.
- Current ad prices were not confirmed.
