# Published studies and platform data

## Key takeaways
- The best public evidence on what Roblox rewards is **Roblox's own list of ranking signals**, not any study of game features.
- One Roblox data-science paper finds that **playing with others** and **discovering new games** carry much of a viral hit's lasting effect.
- Outside analysis agrees with ours on decay: a study of 28 million-player games found a median fall of about 91%.
- We found **no peer-reviewed study** showing that a given design trait makes a Roblox game succeed.

Items marked † were read only as search summaries, because the sites were blocked in our environment. Open the link before relying on them.

## What Roblox says it ranks (Official)
From the [discovery docs](https://create.roblox.com/docs/discovery), as of 24 December 2026:

| Priority | Signal |
|---|---|
| Most important | Play-through rate; first-play bounce rate (negative); play days per user; playtime per user (capped at 60 minutes per day) |
| Important | Intentional co-play days; qualified sessions; spend days; Robux per user |

- Play days, playtime, co-play and spending are measured for day 1, days 2-7 and days 8-28.
- Ranking counts only players who came **from Home recommendations**. Players from ads, search, friends or social media do not count at that stage.
- Signals are averages per user, so small games are not penalised for size.

**Why it matters here:** a trait helps your reach only if it moves one of these. That is why the graph routes traits through them. Details are in [05-monetization-and-growth](../05-monetization-and-growth/discovery-and-store-page.md).

## Roblox research and filings
| Source | Date | Finding |
|---|---|---|
| [From Viral Exposure to Engagement](https://arxiv.org/abs/2611.18945)† (Roblox Data Science, 5-page preprint) | Nov 2026 | Two anonymous viral games. Player interaction carried about 46% of later engagement inside the viral game; discovering new games carried about 52% of engagement elsewhere |
| [Q2 2026 letter](https://www.sec.gov/Archives/edgar/data/0001315098/000162828026051059/ex991-robloxq22026earnin.htm)† | Q2 2026 | Top 10 games took about 20% of hours, down from 30% three years earlier. Hours outside the top 10 grew 25% in a year |
| [Q3 2026 call](https://s27.q4cdn.com/984876518/files/content_files/Roblox-Q3-2026-Earnings-Conference-Call-Transcript_.pdf)† | Q3 2026 | 40% of the weekly top 100 recommended games by impressions were under three months old |
| [Q3 2026 letter](https://www.marketscreener.com/news/roblox-third-quarter-2026-shareholder-letter-ce785fdadc89ff22)† | Q3 2026 | Two AI-generated games, Break and Steal an Egg and Huss Valley, reached the top 20 by concurrent players |

**Read together:** new games do get shown, and AI-built games can chart. Our data adds the second half: Break and Steal an Egg averaged about [[f"{g.set_index('game').ccu_mean_28d['Break and Steal an Egg']:,.0f}"]] players in the four weeks to 23 December, against a median of [[f"{g.set_index('game').ccu_median_window['Break and Steal an Egg']:,.0f}"]] since October.

## Independent papers
Two prediction papers turned up, [one using XGBoost](https://www.researchgate.net/publication/401490286_Regression_Based_Prediction_of_Roblox_Game_Popularity_Using_Extreme_Gradient_Boosting_with_Hyperparameter_Optimization)† and one using random forests. The first predicts visits from likes, dislikes, favorites and active players. Those are other measures of the same popularity, so it does not tell you what to build.

## Industry data
| Source | Finding | Caution |
|---|---|---|
| [Max Power Gaming](https://www.maxpowergaming.co/post/the-million-player-curse-why-roblox-s-biggest-hits-struggle-to-last)† | 28 games that hit 1M players: median fall 90.9% from best month; 8 still average 100K+ | Its method note says 30 games, not 28 |
| [ROLearn, November 2026](https://rolearn.dev/trend-reports/roblox-market-report-2026-11/)† | 241 games averaged 10,000+ CCU. The top 100 held 36.9% of players in games averaging 50+ | Its own tracked set |
| [Newzoo and GEEIQ](https://gamedevreports.substack.com/p/newzoo-and-geeiq-the-roblox-audience)† | 26 Roblox clones of one Steam hit within about three weeks | Second-hand summary |
| [GameAnalytics 2026](https://www.gameanalytics.com/reports/2026-roblox-report)† | Median day-1 retention 10.3%, day-30 0.5%, across 500+ games with 1M+ monthly users | Large games only. See folder 05 for benchmarks |

### Where our data and theirs overlap
- **Bar:** ROLearn counts 241 games at 10,000+ in November. We chose the same bar independently as a round number for "a clear hit". It is roughly the top 250 games on a platform with millions.
- **Averages:** ROLearn has Steal An Egg at 791,406 in November. Our 79-day median is [[f"{g.set_index('game').ccu_median_window['Steal An Egg']:,.0f}"]].

## Where sources disagree
- **Peaks.** Escape Tsunami For Brainrots! is listed at [4,996,032](https://www.rolimons.com/game/131623223084840)† on one site and 1.25M on another. Trackers that started in 2026 miss 2025 peaks entirely. We record all-time peaks for only [[fill['peak_ccu_alltime_reported']]] games.
- **Grow a Garden 2.** Trackers put its June 2026 peak anywhere from about 0.5M to 0.97M†, so we left the cell blank.

## Gaps
- No public data on retention, session length or revenue by named game.
- No controlled study of design traits on Roblox. Roblox could run one, but we found nothing published.
- No dataset of games that never found players, tagged by design.
