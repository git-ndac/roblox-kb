# Retention and social play

**Key takeaways**
- Retention systems multiply a loop people already like. They do not rescue a dull one.
- Fix in order: first session (D1), progression and goals (D7), endgame, updates and social play (D30).
- End each session with something **unfinished, growing or approaching**.
- Daily rewards probably help short-term return, but no good public Roblox measurement was found. Keep them small and forgiving.
- For a solo developer, collections, offline growth and player-to-player content are cheaper than a constant stream of new levels.

## Match the fix to the metric
**Official** ([retention docs](https://github.com/Roblox/creator-docs/blob/main/content/en-us/production/analytics/retention.md)):

| Metric | Work on | Not yet |
|---|---|---|
| D1 (next day) | Core loop, first session, performance | Season pass |
| D7 | Short and long goals, content variety, difficulty curve | Large event |
| D30 | More content, trading, parties, guilds, competition | More tutorial |

Roblox gives a common rhythm of small updates every 2-4 weeks and larger features every 2-3 months. Its content page says [two weeks to a month, with under three weeks' work per cadence release](https://github.com/Roblox/creator-docs/blob/main/content/en-us/production/game-design/content-updates.md). Many top games go faster: 93% of a Nov 2026 top-100 snapshot had [published something within 7 days](https://github.com/blushneybusiness-glitch/roblox-game-design/blob/main/data/ANALYSIS.md) (**Measured**, but any hotfix counts, and most are not solo projects). Pick a pace you can hold.

Discovery also counts [play days per user in day 1, days 2-7 and days 8-28, and caps playtime credit at 60 minutes per user per day](https://github.com/Roblox/creator-docs/blob/main/content/en-us/discovery.md) (**Official**, Dec 2026). Another day of play is worth designing for more than one very long session.

## Mechanics, with a solo-cost view
| Mechanic | What it does | Good starting version | Cost | Main risk |
|---|---|---|---|---|
| Next goal always visible | Pulls to the next session | One HUD line: "Reef gate: 320/500" | Very low | Goal too distant |
| Collection book | Turns variants into goals | 12-20 items, silhouettes for missing ones | Low | Last item depends only on luck |
| Offline growth | Something to come back to | 25-50% of active rate, capped at 8 h (Community values) | Low | Makes playing pointless |
| Restock or world clock | Several reasons to look back | Shop changes every few minutes; server-shared weather | Low | Feels like an appointment |
| Daily quests | Directs a short session | 3 quests, about 10 minutes together | Medium | Chores |
| Login reward | Reminder to return | 7-step cycle | Low; [free official package](https://github.com/Roblox/creator-docs/blob/main/content/en-us/resources/feature-packages/engagement-rewards.md) | Player claims and leaves |
| Weekly event | Shared moment | Rule modifier on existing content | Medium | Economy inflation |
| Season pass | Month-long goals | ~10 tiers, one month, a week's rest between | High | Too much for a first game |

### Quests
**Official** structure: [objective + quantity + reward](https://github.com/Roblox/creator-docs/blob/main/content/en-us/production/game-design/introduction-to-quest-design.md). Mix three horizons: one session, days to weeks, and months.

A daily set that avoids chores:
1. One quest the player completes by playing normally ("bank 20 shells").
2. One that points at an underused feature ("catch something at night").
3. One optional social or skill quest, with a solo alternative ("visit another tank" or "fill a shelf").

Test: would a normal 10-15 minute session finish at least two? The [Missions package](https://github.com/Roblox/creator-docs/blob/main/content/en-us/resources/feature-packages/missions.md) (beta) gives a base to build on.

### Daily rewards: what the evidence says
- **For:** Roblox ships a package for login streaks and playtime rewards and recommends dailies as a dependable soft-currency source.
- **Against or mixed:** in a [DevForum discussion](https://devforum.roblox.com/t/do-daily-rewards-actually-keep-players-retention/3556728) developers differ, with one suggesting a 5-7 day streak before trying 30 days; a commercial blog argues they mostly create [return visits rather than engagement](https://rowatcher.com/news/reward-schedules-in-roblox-why-daily-login-bonuses-backfire) (both search snippets only). Nobody showed measured results.
- **Our recommendation:** a cumulative 7-step track that pauses, not resets, after a missed day. Reward something useful *in the loop* (bait, a seed), and show it after the first action, not on the join screen. The official package defines dailies by **consecutive** days, so a pausing track needs customisation.
- Judge it on D7 and D30, not only next-day return.

### Collections
- Cheap content: one rig or mesh × colour × size × rare variant. Put data in a table so each addition is a row.
- Give every item a home others can see (tank, shelf, garden, following pet).
- Give duplicates a use: sell, fuse, feed, gift.
- Provide a certain path to the last items.

### Events
Start with a modifier, not a new map: double-low tide, one special spawn, a server-wide goal. Use event-only currency (see [progression-and-economy.md](progression-and-economy.md)). Compare the week before, during and after. Roblox's [event system](https://github.com/Roblox/creator-docs/blob/main/content/en-us/production/promotion/experience-events.md) lets players opt into a start notification.

## Social play
**Official:** players act as [evergreen content for each other, and single-player games often find it harder to retain an audience](https://github.com/Roblox/creator-docs/blob/main/content/en-us/production/game-design/design-for-roblox.md). "Intentional co-play days" is also a recommendation signal.

You do not need complex multiplayer. Add in this order:

| Level | Feature | Works alone? |
|---|---|---|
| 1. See | Tools, pets, bases and rare finds visible in the world | Yes |
| 2. React | Wave, like, admire; announce rare finds | Yes |
| 3. Help | Small bonus for nearby friends, shared server goal, gifting | Yes, if bonus is optional |
| 4. Compete | Race, weekly board, best-of-server | Mostly |
| 5. Depend | Roles, co-op doors, teams | No: needs population |
| 6. Exchange | Trading | Costly: scams, duplication bugs, policy, economy |

**For a new solo game, stop at level 3 or 4.** Early servers are nearly empty, so anything at level 5 is untestable and unplayable. Crew jobs are fine if one player can do everything alone and extra people only make it faster or funnier.

**Server size:** players should meet without being told to. In a Nov 2026 snapshot the [top-300 median was 15 per server: 8 for simulation, 20 for survival, 25 for roleplay](https://github.com/blushneybusiness-glitch/roblox-game-design/blob/main/data/ANALYSIS.md) (**Measured**, secondary dataset). Small maps with 6-10 players are a sensible start for collecting games. Roblox warns that on [huge maps players may be spread too thin](https://github.com/Roblox/creator-docs/blob/main/content/en-us/get-started/strategies.md).

**Do not depend on chat.** It is [off by default for Kids accounts and limited for Select](https://github.com/Roblox/creator-docs/blob/main/content/en-us/production/publishing/kids-and-select.md) (Dec 2026). Use emotes, pings, visible objects and shared goals.

## Fair retention for a young audience
Many players are children, so avoid designs that work through pressure:
- Losing a long streak, then selling it back.
- Countdown timers on purchases or fake scarcity.
- Several login appointments a day.
- Letting stronger players destroy saved progress.

Prefer: catch-up, capped dailies, a natural stopping point, losses limited to the current unbanked run. A useful check is whether you would be comfortable explaining the mechanic to the player's parent.

## Build order for one person
1. Loop strangers repeat voluntarily.
2. Save data, next-goal line, collection book.
3. One overnight reason to return (growth or changing stock).
4. Visible bases or items, small friend bonus.
5. Three daily quests.
6. One reusable weekly modifier.
7. Season pass, trading and guilds only if the game has earned them.

## Sources
Official: retention, discovery, content updates, quests, season pass, engagement rewards, missions, design for Roblox, strategies, kids and select (creator-docs, 24 Dec 2026). Season pass numbers: [season pass design](https://github.com/Roblox/creator-docs/blob/main/content/en-us/production/game-design/season-pass-design.md). Community or secondary: blushneybusiness-glitch dataset, 25 Nov 2026.

**Gaps:** no causal Roblox data was found for streaks, playtime rewards, offline growth or friend bonuses. All cross-game figures are correlations.
