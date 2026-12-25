# Methodology and limits

## Key takeaways
- Success is **lasting audience**: median daily average CCU of 10,000+ from 6 October to 23 December 2026.
- Games were picked **by rule, before tagging**, so we could not hand-pick examples that fit a story.
- The comparison group is **faded and mid-sized games**, not failures nobody saw. This is the biggest limit.
- Most trait tags are **one researcher's judgment**. [[f"{lowyes} of {len(yes)} yes tags ({100*lowyes/len(yes):.0f}%)"]] are low confidence.
- Nothing here shows cause.

## Success definition
We set this before tagging, but after seeing player counts. An earlier draft used the last 28 days; we widened it because Christmas events had lifted some games sharply. Median rather than peak, because peaks are inflated by events and bots. Concurrent players rather than visits, because visits never go down. 10,000 is a round number for a clear hit.

| Group | Rule | Games |
|---|---|---|
| Successful | Median 10,000+ | [[R['meta']['successful']]] |
| Comparison: mid-sized | 5,000 to 9,999 | [[R['comparison_types']['mid_sized_5k_to_10k']]] |
| Comparison: small | 1,000 to 4,999 | [[R['comparison_types']['small_1k_to_5k']]] |
| Comparison: collapsed | Under 1,000 | [[R['comparison_types']['collapsed_under_1k']]] |

The bar is arbitrary near the edge. Ink Game's median of [[f"{g.set_index('game').ccu_median_window['Ink Game']:,.0f}"]] puts it in the comparison group. We therefore also ran bars of 5,000 and 20,000.

## Sample
| Slice | Rule | Successful | Comparison |
|---|---|---|---|
| A: 2024 chart | Ranks 1-20, then every fourth rank to 100, on the October 2024 chart | [[R['groups']['A_2024_chart']['successful']]] | [[R['groups']['A_2024_chart']['comparison']]] |
| B: newer | Top 20 by visits, created 15 Oct 2024 to 31 Mar 2026 | [[R['groups']['B_released_2024-10_to_2026-03']['successful']]] | [[R['groups']['B_released_2024-10_to_2026-03']['comparison']]] |
| C: recent | Top 10 by visits, created 1 Apr to 25 Sep 2026 | [[R['groups']['C_released_2026-04_to_2026-09']['successful']]] | [[R['groups']['C_released_2026-04_to_2026-09']['comparison']]] |

Five chart entries had no match in the tracker and were dropped: PETS GO!, Anime Vanguards, Hide or Die!, Livetopia and Like or Pass. We do not know whether they were renamed, removed or missed. Games under 90 days old were excluded because nobody can yet say if they last.

## Data sources
| Repository | Commit | Used for | Licence |
|---|---|---|---|
| [roblox-trend-tracker](https://github.com/Sirrseals03/roblox-trend-tracker) | `[[g.source_metrics.iloc[0].split('/tree/')[1][:10]]]` | Current metrics, passes, descriptions | None stated |
| [Roblox_Popular_Game_Analysis](https://github.com/DavidXu1721/Roblox_Popular_Game_Analysis) | `[[A.source_2024.iloc[0].split('/blob/')[1][:10]]]` | October 2024 chart | None stated; data from Kaggle |
| [roblox-new-games-snapshot](https://github.com/tadjim339-links/roblox-new-games-snapshot) | Data of 18 Nov 2026 | New-game follow-up | MIT code; CC0 data per its README |
| [roblox-game-design](https://github.com/blushneybusiness-glitch/roblox-game-design) | `[[g.source_top_earning.iloc[0].split('/blob/')[1][:10]]]` | Product lists, earning ranks. Its design opinions were not used | MIT |

- **Agreement check:** two of these collected the same 1,819 games separately on 25 November 2026. Lifetime visits differed by a median of 0.01%. Both read Roblox's public API, so this checks collection, not Roblox's own counts.
- Roblox, Rolimon's and RoMonitor were not reachable from our environment.
- Repositories without a licence are linked, not copied. `games.csv` holds selected facts for [[len(g)]] games. Check with the owners before redistributing more.
- One tracker's notes say Roblox's terms restrict automated collection and AI training. Do not train models on this data.

## Metric completeness
| Column | Filled of [[len(g)]] |
|---|---|
| Live reading, 28-day mean, median, visits, favorites, votes, window peak | [[min(fill[c] for c in ['ccu_reading','ccu_mean_28d','ccu_median_window','visits','favorites','like_ratio','peak_ccu_window'])]] |
| October 2024 CCU and visits (slice A only) | [[fill['ccu_2024_10']]] |
| Top Earning rank (blank means not on the chart, or not listed) | [[fill['top_earning_rank_2026_11_25']]] |
| All-time peak | [[fill['peak_ccu_alltime_reported']]]: search summaries of tracker sites, or relayed by a GitHub report. Not opened directly |

`created_date` is when the Roblox universe was created. It can be long before public release. The Strongest Battlegrounds and Jujutsu Shenanigans are examples of universes that may predate launch, so treat ages as upper limits.

## Tagging
1. We wrote [the 38 traits and tests](scripts/traits_spec.py) first.
2. Three traits (server size, codes, live seasonal event) come from fixed rules.
3. The other 35 were tagged by one AI researcher from general knowledge plus each game's title, description and pass names. **We did not play the games.**
4. A script then searched official text and product names for contradictions. That changed or filled [[len(pd.read_csv(D + 'tag_corrections.csv'))]] tags, all listed in [data/tag_corrections.csv](data/tag_corrections.csv).
5. Eight tags stayed unknown and were left blank.

Confidence: **high** means a rule, a product list, or a firm tag backed by official text. **Medium** means a firm judgment or a tentative one with text support. **Low** means a guess. The text match is a simple keyword search, so it can match the wrong sense of a word.

## Limits
- **Survivorship.** Even our "flops" once had large audiences. We cannot say what gets a game noticed.
- **Hindsight.** The sampling rule, success bar and tests were fixed before tagging, but not registered anywhere, and the tagger knew which games were hits, which can bias judgment calls such as "clip-friendly".
- **Present-day tags.** Features are as of December 2026. Old games gain features because they succeeded, so cause may run backwards.
- **Blunt traits.** Yes/no hides quality. Two games can both have trading, and one can be far better. The null result may partly mean our tests are too coarse.
- **Small numbers.** With 35 and 30 games, one game moves a share by about 3 points.
- **Many comparisons.** We looked at 38 traits and 703 pairs. Some patterns will be luck.
- **Season.** The window includes Halloween and Christmas events.
- **Bots and idle players.** CCU counts them. Four games are flagged, and others may be affected.
- **Platform changes.** Discovery, age checks and bot enforcement all changed in 2026, so older games grew up under different rules.

## Rerun or extend it
```
cd scripts
python3 analyze.py     # needs pandas; uses only ../data
python3 render.py      # rebuilds these pages from templates/
python3 build_web.py   # rebuilds trait-web.html
```
`extract.py <folder of clones>` rebuilds the raw files from the repositories above.

To add a game, add a row to `data/games.csv` and a line to `data/tag_input.txt`, then rerun. The most valuable extensions would be:
- a second person tagging the same games without seeing the outcome, to measure agreement
- a set of games that never passed 1,000 players
- your own game, tagged before launch and scored after 90 days

## Sources
Listed under Data sources above.
