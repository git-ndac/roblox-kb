# Analytics and success traits

A [[len(g)]]-game dataset, 38 traits tested on every game, and a graph of how traits connect. Data snapshot: 24 December 2026.

**The one-line answer:** the traits people credit for hits are just as common in games that faded. In this sample no single trait separates the two groups, though a sample this small would miss modest effects. Most games that chart lose most of their players, so plan for keeping people, not only for launch.

| File | What it gives you |
|---|---|
| [trait-web.html](trait-web.html) | Interactive trait map. Download and open it in a browser; rebuild with `scripts/build_web.py` |
| [01-what-the-numbers-say.md](01-what-the-numbers-say.md) | Findings with counts: what differs, what does not, how fast hits fade |
| [02-trait-web.md](02-trait-web.md) | The five trait clusters, traits shared by hits and flops, combinations worth trying |
| [03-published-studies-and-platform-data.md](03-published-studies-and-platform-data.md) | Roblox's own signals, earnings data, papers, third-party trackers |
| [04-full-trait-table.md](04-full-trait-table.md) | Every trait with counts and robustness checks |
| [05-methodology-and-limits.md](05-methodology-and-limits.md) | Success definition, sampling, tagging, bias, how to rerun |

## Data files
| File | Contents |
|---|---|
| [data/games.csv](data/games.csv) | One row per game: metrics, dates, sources, group |
| [data/traits.csv](data/traits.csv) | Trait definitions and yes/no tests |
| [data/game_traits.csv](data/game_traits.csv) | Every game against every trait, with confidence and basis |
| [data/trait_graph.json](data/trait_graph.json) | Nodes and edges for the interactive visual |
| [data/trait_stats.csv](data/trait_stats.csv), [data/trait_pairs.csv](data/trait_pairs.csv), [data/underused_pairs.csv](data/underused_pairs.csv) | Computed shares, all pairs, rare pairs |
| [data/cohort_2024_chart.csv](data/cohort_2024_chart.csv), [data/cohort_new_games.csv](data/cohort_new_games.csv) | What became of two groups of charting games |
| [data/keyword_crosscheck.csv](data/keyword_crosscheck.csv) | The same question asked of 2,228 games using automatic tags |

### Reading `trait_graph.json`
- `nodes[].kind` is `trait` or `outcome`. Outcome nodes have `null` counts and shares.
- `edges[].type` is `co_occurrence` (computed, undirected, `weight` is a correlation from 0 to 1) or `mechanism` (a claim, directed, `weight` is confidence only: 0.3 low, 0.6 medium, 0.9 high).
- The two weights mean different things, so draw the two edge types differently. `sign` can be `+`, `-` or `0`.
- `nodes[].cluster` groups traits for layout; it is `null` for traits outside the five clusters.
