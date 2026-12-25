# What the numbers say

## Key takeaways
- **No trait on our list separates hits from faded games.** The largest gap is [[f"{100*noise['observed_largest']:.0f}"]] points. Shuffling the labels at random typically produces a largest gap of [[f"{100*noise['median_largest_gap_by_luck']:.0f}"]].
- **Copying a hit's feature list is not a plan.** Collections, random rewards, a clear premise and fast first rewards appear in most hits and in most fades.
- **Decay is the normal outcome.** Of [[new['tracked']]] new games that already had 1,500+ players in November, [[new['all']['kept_half']]] still had half their players five weeks later.
- **Older games held on better.** Among games on the October 2024 chart, those already 3+ years old lost 90% of players far less often than those under a year old.
- **Like ratio tells you almost nothing** about which group a game is in.

"Successful" means a median of 10,000+ average daily concurrent players (CCU) from 6 October to 23 December 2026. That gives [[R['meta']['successful']]] successful and [[R['meta']['comparison']]] comparison games. Most comparison games were once large, so this compares **lasting hits with faded or mid-sized games**, not hits with games nobody played. All of it is correlation. See [methodology](05-methodology-and-limits.md).

## 1. Traits do not separate the groups
Measured, from [data/trait_stats.csv](data/trait_stats.csv). We tested 38 traits.

- Traits with a gap of 20 points or more: **[[noise['observed']]]**.
- Expected from pure luck, using 2,000 random shuffles: [[noise['avg_traits_with_gap_20pts_by_luck']]] on average.

Traits leaning towards successful games:

[[top(5)]]

Traits leaning towards comparison games:

[[bottom(5)]]

With 65 games we could only have spotted a large difference. A modest real effect could be hidden in here, so "no separation found" is not "traits do not matter".

Treat both tables as questions to test, not findings. Two leans have some logic behind them:

- **Rebirth** ([[T('rebirth')]]) leans towards fades, mostly among newer games. One reading is that a reset loop stretches thin content but does not add any. Another is that rebirth marks a fast-moving genre where everything fades.
- **Redeem codes** ([[T('redeem_codes')]]) lean towards fades. This only detects codes mentioned in the game's own description. Struggling games may simply advertise codes more.

### Asking 2,228 games instead
The tracker we used also tags every game by keywords. We compared [[K.of_10k_plus.iloc[0]]] games at 10,000+ median CCU with [[f"{K.of_300_to_9999.iloc[0]:,}"]] games at 300 to 9,999. Large games first in each line:

- Trading: [[kw('trading')]]. No difference.
- Stealing: [[kw('stealing')]].
- Rebirth: [[kw('rebirth')]].
- Offline earnings: [[kw('offline_earnings')]].
- Extra-storage passes: [[kw('pass_storage')]]. The widest gap of the 69 tags.
- Multiplier passes: [[kw('pass_multiplier')]]. The widest gap the other way.

Bigger games may sell storage because players own enough to need it, so this is probably an effect of success rather than a cause. Keyword tags also miss any feature the description does not mention.

## 2. How fast games fade
### The October 2024 chart, two years later
We looked up [[c24['listed']]] games from the top 300 of an [October 2024 snapshot](https://github.com/DavidXu1721/Roblox_Popular_Game_Analysis) and could match [[c24['matched']]]. Current CCU is the average for 26 November to 23 December 2026.

| Age in October 2024 | Games | Median share of players kept | Kept at least half | Lost 90% or more | Grew |
|---|---|---|---|---|---|
| Under 1 year | [[coh('under_1y')]] |
| 1 to 3 years | [[coh('y1_to_3')]] |
| Over 3 years | [[coh('over_3y')]] |
| All matched | [[coh('all')]] |

Three cautions:
- A game that is still charting after three years has already survived the drop that younger ones had ahead of them. Age is partly a filter, not a cause.
- The [[c24['listed'] - c24['matched']]] unmatched games were renamed, removed, or too small to be tracked. Real losses are probably worse than shown.
- One snapshot is compared with a four-week average that includes Christmas events.

### New games, five weeks later
Source: [120 games under 46 days old with 1,500+ players on 18 November 2026](https://github.com/tadjim339-links/roblox-new-games-snapshot), followed up with 17 to 23 December averages. [[new['tracked']]] were still tracked.

- Median game kept [[f"{100*new['all']['median_ratio']:.0f}%"]] of its players.
- [[p(new['all']['grew'], new['tracked'])]] grew. [[p(new['all']['lost_90pct'], new['tracked'])]] lost 90% or more.
- Games at 10,000+ players went from [[new['all']['was_10k']]] to [[new['all']['now_10k']]].
- The 20 largest did no better: median [[f"{100*new['top20']['median_ratio']:.0f}%"]] kept.

A single midday (UTC) reading is compared with a daily average, which overstates the drop somewhat.

**Use it:** plan for your launch peak to fall by two-thirds or more within weeks. Decide before launch what brings a player back in week two, and budget updates past the peak.

### Big totals hide faded games
[[R['n_billion_visits']]] of the [[len(g)]] games have passed 1 billion visits. [[len(nb)]] of those are now below the 10,000 bar, including Escape Tsunami For Brainrots!, Plants & Brainrots and Grow a Garden 2. A faded game may still have earned a great deal. Our definition measures lasting audience, not profit.

## 3. Metrics people quote
| Metric (group median) | Successful | Comparison | What to make of it |
|---|---|---|---|
| Like ratio | [[f"{med['like_ratio']['successful']:.3f}"]] | [[f"{med['like_ratio']['comparison']:.3f}"]] | No difference. A high ratio is an entry ticket, not a predictor |
| Favorites per 1,000 visits | [[f"{med['fav_per_1k']['successful']:.2f}"]] | [[f"{med['fav_per_1k']['comparison']:.2f}"]] | Falls as repeat visits pile up. Do not read it as quality |
| Implied minutes per visit | [[f"{med['session_minutes_implied']['successful']:.1f}"]] | [[f"{med['session_minutes_implied']['comparison']:.1f}"]] | Slightly longer in successful games, but includes idle and bot time |
| Maximum server size | [[f"{med['max_players']['successful']:.0f}"]] | [[f"{med['max_players']['comparison']:.0f}"]] | No difference |

Implied minutes per visit is CCU x 1,440 / daily visits, over 28 days. It is our estimate, not a Roblox figure.

**Earnings:** on 25 November 2026, [[p(R['top_earning']['top100_success'], R['meta']['successful'])]] successful games were in the top 100 of Roblox's Top Earning chart, against [[p(R['top_earning']['top100_comparison'], R['meta']['comparison'])]] comparison games ([chart data](https://github.com/blushneybusiness-glitch/roblox-game-design/blob/main/data/charts.csv)). Much of that is just size: more players, more spending.

## 4. Player counts can lie
Roblox confirmed a bot enforcement wave in August 2026 ([DevForum](https://devforum.roblox.com/t/actioning-against-bot-accounts-on-roblox/4820656), read through [this report](https://github.com/BoBlaire/roblox-ccu-tracker/blob/main/reports/Roblox%20bot%20share%20by%20game.md)). The same report estimates that 56% to 89% of Murder Mystery 2's players vanished at each crash. That is an outside estimate, not a Roblox figure.

- Judge a competitor on a median over weeks, never on its peak.
- Check visits against CCU. Anime Pixel Legends had about 48 lifetime visits per current player on 11 December, against about 655 for a younger hit. We left it out because it was under 90 days old, but it shows the pattern.
- Four games in our sample carry a warning flag in `games.csv`. Without them, one trait (rebirth) reaches a [[f"{abs(100*S.gap_without_flagged_games['rebirth']):.0f}"]]-point gap, still within what luck produces.

## Sources
- [roblox-trend-tracker](https://github.com/Sirrseals03/roblox-trend-tracker): hourly Roblox API readings, all current metrics (Measured)
- [Roblox_Popular_Game_Analysis](https://github.com/DavidXu1721/Roblox_Popular_Game_Analysis): October 2024 top 1,000 (Measured)
- [roblox-new-games-snapshot](https://github.com/tadjim339-links/roblox-new-games-snapshot): new games, 18 November 2026 (Measured)
- [roblox-game-design data](https://github.com/blushneybusiness-glitch/roblox-game-design/tree/main/data): earning ranks and product lists, 25 November 2026 (Measured, MIT)
- [roblox-ccu-tracker](https://github.com/BoBlaire/roblox-ccu-tracker): bot research (third-party estimates)
