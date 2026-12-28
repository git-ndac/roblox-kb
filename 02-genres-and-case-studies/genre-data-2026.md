# Genre data, late 2026

## Key takeaways
- **Simulation is the biggest genre and the most crowded.** It had 39% of main-chart games and 34% of chart players in November 2026.
- **Survival has more players per game**: 9% of games, 15% of players, and the highest median among genres with 20 or more chart games.
- **Copying a hit's name rarely lasts.** Of 1,404 sampled games with "brainrot" in the name made after Steal a Brainrot, 6 had 1,000+ players in November 2026.
- **Breakouts decay hard, and old social games don't.** Grow a Garden went from a 22.3M peak to about 20K players. Brookhaven, from 2020, had about 600K on the same day.
- These are correlations in samples of games that already got noticed. They tell you where players are, not your odds of success.

## The datasets
| ID | Source | What it covers | Main bias |
|---|---|---|---|
| **A** | [ClipClip chart data](https://github.com/clipclip-io/roblox-chart-data) (CC BY 4.0) | 919 games on Roblox's 26 charts, 5-8 Nov 2026 | Winners only |
| **B** | [EM Normandie student dataset](https://github.com/alienooooor/roblox-cc-python) | 24,006 games, Roblox API, 15 Nov 2026 | Drawn from a public icon archive, not random. No games created after 9 Apr 2026, so recent hits like Steal An Egg are missing |
| **C** | [New-games snapshot](https://github.com/tadjim339-links/roblox-new-games-snapshot) (CC0 data) | 120 games under 46 days old with 1,500+ players, 18 Nov 2026 | Winners only, one moment |

All three are small, unreviewed projects. A and B agree roughly on scale (7.7M and 7.8M players online). Results marked "computed" are this knowledge base's own calculations from the raw CSVs.

## Where players are (dataset A, 6 Nov 2026)
Games are counted on the 10 charts that rank all genres together (600 games). Players are counted across all 919 chart games. Genres are Roblox's own labels.

| Genre | % of games | % of players | Median players per game |
|---|---|---|---|
| Simulation | 39 | 34 | 2,780 |
| Action | 10 | 9 | 4,332 |
| Roleplay & avatar sim | 9 | 14 | 1,929 |
| Survival | 9 | 15 | 8,046 |
| RPG | 7 | 6 | 1,351 |
| Sports & racing | 6 | 5 | 3,335 |
| Obby & platformer | 4 | 3 | 4,284 |
| Shooter | 4 | 4 | 2,010 |
| Party & casual | 4 | 2 | 5,130 |
| Strategy (includes tower defense) | 3 | 3 | 3,869 |

ROLearn's separate November tracking gives a similar shape: simulation 41.7%, survival 13.5%, roleplay 9.2%, action 7.9%, RPG 4.5% ([ROLearn](https://rolearn.dev/trend-reports/roblox-market-report-2026-11/)).

### What is rising
From [dataset A's rising/falling test](https://github.com/clipclip-io/roblox-chart-data/blob/main/data/genre_change.csv), comparing chart games made in 2026 with older ones:
- **Rising:** Simulation (53% of 2026-made chart games vs 27% of older ones), Incremental Simulator (17% vs 8%), Tycoon (16% vs 7%).
- **Falling:** Roleplay & avatar sim (5% vs 13%), Life sims (2% vs 5%), Action (7% vs 13%).
- **RPG** went from 11% to 2%, and Action RPG from 9% to 1%. Neither got the "falling" label only because two RPGs were among 2026's 40 biggest new games.
- Tower defense had 0 of 2026's 40 biggest new games, against 4 of the 40 biggest from 2020-2024.

*Interpretation:* "fewer new roleplay games on the charts" does not mean roleplay is dying. Players are staying with old ones, which makes it hard to enter.

## Which young games still have players (computed, dataset B)
Games created January 2025 to early April 2026, and whether they still had players on 15 November 2026. Overlapping old and new labels were merged (for example "Town and City" into Roleplay, "FPS" and "Military" into Shooter, "Fighting" into Action).

| Genre | Games sampled | Still 100+ players | Still 1,000+ players |
|---|---|---|---|
| Sports & racing | 138 | 23.9% | 5.1% |
| Roleplay & avatar sim | 458 | 20.7% | 4.8% |
| Survival | 908 | 17.3% | 3.7% |
| Puzzle | 158 | 15.2% | 1.9% |
| Shooter | 334 | 15.0% | 4.5% |
| RPG | 173 | 13.9% | 4.0% |
| Action | 713 | 12.3% | 2.8% |
| Strategy | 189 | 10.6% | 1.6% |
| Party & casual | 795 | 10.2% | 1.6% |
| Obby & platformer | 2,190 | 8.9% | 1.4% |
| Adventure | 723 | 7.3% | 1.4% |
| Simulation | 5,722 | 6.4% | 1.2% |
| **All sampled genres** | **13,727** | **9.1%** | **1.8%** |

Shopping (635 games, 1.4% still above 100 players), Social (290, 11.0%), Entertainment (219, 8.7%) and Utility (50, 2.0%) are left out of the table but counted in the total.

Read this as a comparison between genres, not a forecast. The true success rate is lower, because games nobody ever noticed are mostly absent. Groups under about 200 games are noisy. Genres that are easy to build also attract more throwaway games, which drags their rate down.

## What happens to trend copies (computed, dataset B)
| Name contains | Made after | Games | 100+ players | 1,000+ players | Passed 100M visits |
|---|---|---|---|---|---|
| "brainrot" | Steal a Brainrot, 16 May 2025 | 1,404 | 53 (3.8%) | 6 (0.4%) | 28 (2.0%) |
| "steal a" | same date | 252 | 10 (4.0%) | 1 (0.4%) | 5 (2.0%) |
| "+1 " | +1 Speed Keyboard Escape, 18 Jan 2026 | 215 | 11 (5.1%) | 0 | 2 (0.9%) |
| "grow a" | Grow a Garden, 25 Mar 2025 | 69 | 0 | 0 | 0 |

A few copies earned a lot during the wave (28 brainrot-named games passed 100M visits). Almost none kept an audience. This matches by name only, so it misses renamed copies and includes games that merely mention the meme.

## How hits age
Peaks come from varied sources. "15 Nov 2026" is dataset B.

| Game | Reported peak | 15 Nov 2026 |
|---|---|---|
| Steal a Brainrot | about 25.4M, Oct 2025 ([PocketGamer.biz](https://www.pocketgamer.biz/robloxs-steal-a-brainrot-becomes-first-game-to-surpass-25m-concurrent-players/)); [Guinness](https://www.guinnessworldrecords.com/world-records/503322-most-concurrent-players-for-a-videogame-made-in-roblox) says 25.87M | 71,592 |
| Grow a Garden | 22.3M, 23 Aug 2025 ([Wikipedia](https://en.wikipedia.org/wiki/Grow_a_Garden)) | 19,777 |
| 99 Nights in the Forest | about 14M ([DevForum spotlight](https://devforum.roblox.com/t/creator-spotlight-the-story-behind-99-nights-in-the-forest/4036940)) | 236,794 |
| +1 Speed Keyboard Escape | 7.26M, 18 Jul 2026 ([Rolimons](https://www.rolimons.com/game/95082159892680)) | 36,658 |
| Dress to Impress | about 1.5M ([RoWatcher](https://rowatcher.com/news/dress-to-impress-how-a-teen-developer-s-fashion-game-hit-9-7-billion-visits)); [Wikipedia](https://en.wikipedia.org/wiki/Dress_to_Impress_(video_game)) gives 651K as its 2024 high | 103,994 |
| Brookhaven (2020) | about 0.8M, undated ([Wikipedia](https://en.wikipedia.org/wiki/Doors_(game))) | 599,567 |
| Blox Fruits (2019) | not found | 404,883 |
| Adopt Me! (2017) | not found | 238,069 |

Do not read peak-to-now as "lost 99% of its fans". Multi-million peaks are short spikes around scheduled events. Grow a Garden once fell to 7.6M within an hour of a spike ([Wikipedia summary](https://en.wikipedia.org/wiki/Grow_a_Garden)). Monthly averages are fairer: Max Power Gaming found that among 28 games that had peaked above 1M, the median drop from peak was 90.9%, and 57% averaged at least 90% below their best month by September 2026 ([Max Power Gaming](https://www.maxpowergaming.co/post/the-million-player-curse-why-roblox-s-biggest-hits-struggle-to-last)).

## Other computed facts (dataset B)
- The top 10 games held 30% of sampled players and the top 100 held 63%. ROLearn, using a wider base and monthly averages, reports 17.4% and 36.9% ([ROLearn](https://rolearn.dev/trend-reports/roblox-market-report-2026-11/)). Use ROLearn's for "how concentrated is Roblox"; B's sample leans toward known games.
- 87% of games with 1,000+ players had been updated in the previous 30 days, against 34% of the whole sample. Cause runs both ways: live games get updated because they have players.
- 39 of 187 games with over 1 billion visits had fewer than 1,000 players. Lifetime visits do not show current health.
- 105 of 744 games with 1,000+ players (14%) belong to a personal account rather than a group. That is not a count of solo developers, since solo developers often use groups.
- Among young hits (dataset C), the top five games held 18% of players. New hits are spread out.

## Gaps
- No genre-level retention from a trustworthy source. GameAnalytics' public 2026 summary has none, and tracker-blog figures show no method.
- No data on failed launches, so no true success rate by genre.
- Time of day and Halloween events affect the November snapshots.

## Sources
Opened: datasets A, B and C above, and the linked sources. Every linked source was rechecked on 27 Dec 2026; outcomes are in `scripts/claim-audit-2026-12.csv`.
