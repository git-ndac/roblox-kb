# Genre selection guide for a solo, AI-assisted developer

## Key takeaways
- Choose a loop where **physics, randomness or other players create the variety**, so you don't have to.
- Test several small prototypes. Give each about a week before deciding, and don't build one big game on faith.
- Top pick: a **co-op physics job game**. Second: a **short co-op survival journey**.
- Avoid as a first project: anime RPG, tower defense, pet trading, open roleplay and full shooters.
- Stopping rules matter more than picking the "right" genre. Write yours down before launch.

## Who this is for
One person, some experience making games with Claude Code, no genre or idea yet.

**Working assumption:** writing code is not the main limit. Art, content volume, live updates and multiplayer testing are.

How well the evidence supports that:
- **Supports it:** AI use is now common among top games, and two very small teams shipped in days or weeks ([trends](trends-late-2026.md), [very small builds](case-studies-breakouts.md)). Long-lived hits ended up with large teams.
- **Pushes back:** AI code still breaks in places that hurt. One parent's account describes AI-generated bugs in saving player data that the young builder could not check ([Alex Harris](https://alexdharris.substack.com/p/my-son-just-vibe-coded-his-own-roblox)). Treat **saving, purchases, trading and server-side security** as real engineering.
- **Unknown:** no good data was found comparing art, content and code as bottlenecks for solo Roblox developers.

Shortlist ratings and thresholds are the author's judgement, built on the evidence in this folder.

## Step 1: Filter ideas
Drop any idea that fails one of the first four.

1. **Fun with one player, better with two to four?** A new game has near-empty servers.
2. **Is the variety free?** It should come from physics, random layouts, rules or players.
3. **Can you say it in six words or fewer?** "Fly giant cargo without crashing."
4. **Right for the first audience?** New games start with 16+ players, and Moderate or milder keeps the 9-15 tier open later ([Official](https://github.com/Roblox/creator-docs/blob/main/content/en-us/production/publishing/kids-and-select.md)).
5. **One place, one art kit?** Roughly 20-40 reusable models, no custom character animation.
6. **Fun with the main action alone?** No upgrades, no rewards.
7. **Would someone clip it?** Failure should be funny or tense.
8. **Can it survive two weeks without an update?**
9. **Is it yours?** No borrowed characters, names or maps.

## Step 2: Score what's left
Score each 1-5, multiply by the weight, and compare. The weights are a suggestion.

| Factor | Weight |
|---|---|
| Main action feels good | 3 |
| Variety per hour of your work | 3 |
| Works with 1-4 players | 3 |
| Reason to come back tomorrow | 2 |
| Low art and animation needs | 2 |
| Easy to test alone | 2 |
| Clear from title and thumbnail | 2 |
| Different from current chart games | 1 |

## Step 3: Prototype before art
1. **Days 1-2:** grey blocks, one action, one goal. Play it on a phone.
2. **Day 3:** if you're not replaying it for fun, change the action or drop the idea.
3. **Days 4-5:** add one threat or complication and one short progression step.
4. **Days 6-7:** watch 5-8 people play **without helping them**. Note where they get stuck, laugh or quit.
5. Repeat with a second idea. Then choose.

Studio can run several simulated players for basic multiplayer checks. Test at least once with real people on different devices, because lag and odd behaviour won't show up on one machine.

## Step 4: Publish small and read the numbers
Roblox names D1 retention (players returning the next day), first-time experience and performance as the first things to fix ([retention docs, Official](https://github.com/Roblox/creator-docs/blob/main/content/en-us/production/analytics/retention.md)). Its Home ranking also counts early exits against you ([discovery docs, Official](https://github.com/Roblox/creator-docs/blob/main/content/en-us/discovery.md)).

**Reference points.** GameAnalytics 2026, games with 1M+ monthly users, as recorded in [this research note](https://github.com/VentuZAB1/shall-i-/blob/main/PetsV3/research_notes/Roblox%20simulator%20economy%20progression/roblox_dev_retention_guidance.md) (the note and the [original report](https://www.gameanalytics.com/reports/2026-roblox-report) were both opened; figures below are as given in the note):

| Metric | Lower quarter | Median | Top 1% |
|---|---|---|---|
| D1 retention | 8.4% | 10.3% | 22.2% |
| D7 retention | 1.0% | 1.6% | 9.1% |
| Session length | 7.3 min | 9.8 min | 21.1 min |

These are games that already found an audience, so matching the median is a good result. Some blogs quote D1 targets of 20-35%, which is far above this data. Prefer the "similar games" benchmark in your own dashboard.

**Default stopping rule for every idea below** (author's thresholds):
- Collect about **500 new players who are not friends**. At that size a true 10% D1 can read anywhere from about 7% to 13%, so ignore small differences.
- **Continue** if D1 is 10% or more **and** the median session fits the loop.
- **Fix** if D1 is about 7-10%. Allow two focused rounds, each aimed at the biggest drop-off.
- **Stop** if D1 is still under about 7% after two rounds, or if people leave in the first three minutes and you can't see why.
- **Time limits:** use the [release funnel](../08-release-strategy/README.md#the-recommended-funnel). Set your decision date before you publish.

## What to avoid first
| Direction | Why not yet |
|---|---|
| Anime or action RPG | Content demand, animation and rights risk |
| Collection tower defense | Every unit needs art, animation and balance |
| Pet simulator with trading | Constant content, scams, duplication bugs |
| Open roleplay town | Needs a crowd and many assets, and incumbents hold the players |
| Full arena shooter | Networking, anti-cheat and matchmaking together |
| Reskin of the current number one | About 0.4% of sampled brainrot-named follow-ups still had 1,000+ players ([data](genre-data-2026.md)) |

## Ranked shortlist

### 1. Co-op physics job game
**Idea shape:** one absurd job that physics makes difficult. Move a piano down a hill, carry soup across a ship, tow a whale. One to four players.

**Why first:** closest to documented tiny-team results (Crazy Pilots, solo in just over a month; Cat Battles, three days). Failure is the entertainment, so little content goes far. Physics games are also growing now.

- **Smallest version worth testing:** one vehicle or carrying method, one 3-minute route, five cargo objects with different weight and shape, payout by condition on arrival, three upgrades. No story, no pets, no trading.
- **Main risk:** a funny five minutes with no reason to return. Second risk: physics that lags or feels unfair on phones and between players. Test two players carrying one object **in the first two days**.
- **Early check:** players start another delivery without being asked.
- **Stop if:** fewer than half of watched testers choose a third delivery, two-player carrying still feels broken after a week, or the default rule fails.
- **Steer clear of:** gory ragdolls. They are crowded and carry moderation risk.

### 2. Short co-op survival journey
**Idea shape:** protect one thing while moving toward one goal. Keep a lighthouse lit, a raft afloat, or a broken bus moving. Runs of 10-15 minutes.

**Why second:** survival had 15% of chart players on 9% of games, and young survival games held players about three times as often as simulation. 99 Nights began as a one-week jam and has lasted better than its peers. It ranks below option 1 because it needs more systems and more multiplayer testing.

- **Smallest version worth testing:** one looping map built from about 10 shuffled pieces, one resource, one threat with a clear counter, a distance score, three permanent unlocks. Fair for one player, better with three.
- **Main risk:** too large. Crafting, classes and bosses creep in before the core is tense. Second risk: joining mid-run, disconnects and revives.
- **Early check:** after losing, players say what they'd do differently and restart.
- **Stop if:** most testers don't start a second run, solo play is dull after two tuning rounds, or the default rule fails.

### 3. Anomaly game (work a shift, spot what's wrong)
**Idea shape:** a normal job in one small room. Some customers, objects or messages are wrong in ways you can learn. Choose correctly to survive the shift.

**Why third:** one room and simple rules suit one person, it works alone, and it suits a 16+ first audience. Scary Shawarma Kiosk shows the size of the demand. New anomalies are often a few lines of data and one altered model.

- **Smallest version worth testing:** one room, a 6-8 minute shift, 12 anomalies with 5-6 chosen at random, one failure scene, co-op for two.
- **Main risk:** players memorise it and leave, so content becomes your treadmill after all. Second risk: many lookalikes exist, and strong scares can raise the rating.
- **Early check:** players argue about whether something is wrong.
- **Stop if:** testers are bored by the third shift, new anomalies take you more than about half a day each, or D7 stays under 1% after you add a second set.
- **Make it different:** avoid another food kiosk. Try lost property, a school photo studio or airport scanning.

### 4. Incremental game with one satisfying physical action
**Idea shape:** the grind itself feels good: sweeping, popping, slicing, stacking. Numbers grow, the space changes, then you reset.

**Why fourth:** the best match for AI-assisted coding. It works alone, art can be tiny, and you can simulate the economy. It ranks low because simulation is the most crowded genre, with 1.2% of sampled young games still above 1,000 players.

- **Smallest version worth testing:** one action with excellent sound and feedback, 20 minutes of upgrades, one visual change to the world, one reset, offline earnings.
- **Main risk:** being invisible among near-identical games, and being copied within weeks. Second risk: needing constant events.
- **Early check:** testers keep doing the action after you say they can stop.
- **Stop if:** the action isn't satisfying with upgrades turned off, fewer than about a third of new players reach the first reset, or the default rule fails.

### Outside bet: tiny skill duel or sport
One move, 60-second rounds, two to four players, simple bots when nobody is around. Sports had the best survival rate in the data (from only 138 games), and RIVALS grew from a duels test map. **Main risk:** responsiveness under lag, which is hard for one person to test. **Stop if** it doesn't feel fair between two real players on ordinary connections within two weeks.

## Suggested order of work
1. Prototype options 1 and 2 for one week each, with the grey-block rules above.
2. Keep whichever testers **restart without being asked**.
3. If neither works, try option 3. It needs the least multiplayer work.
4. Take one finalist to a small public release.
5. If it fails the stopping rule, keep the reusable parts (saving, upgrades, analytics, shop) and start the next. Crazy Pilots followed earlier projects that struggled to draw players ([Fix Gaming](https://www.fixgamingchannel.com/crazy-pilots-roblox-bohdan-verteletskyi-fix-stories/)).

## Gaps
- No unbiased success rate exists for solo developers by genre. The ranking is reasoned judgement.
- Crazy Pilots and Cat Battles are recent and unusually visible, and most similar attempts go unreported.
- Trend positions could change by the time a prototype is ready.

## Sources
Opened: Roblox creator-docs pages, datasets described in [genre-data-2026.md](genre-data-2026.md), and the GitHub research note. Every linked source was rechecked on 27 Dec 2026; outcomes are in `scripts/claim-audit-2026-12.csv`. Case evidence is linked in the case-study files.
