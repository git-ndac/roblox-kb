# Analytics, benchmarks and experiments

**Checked 2026-12-25.**

## Key takeaways
- Work in Roblox's own order: D1 retention and session time, then D7/D30, then payer conversion and ARPPU, and only then acquisition ([Analytics](https://github.com/Roblox/creator-docs/blob/main/content/en-us/production/analytics/index.md)).
- Your best benchmark is in your dashboard: 50th to 90th percentile for games with **similar players**.
- Public medians are far lower than popular advice. GameAnalytics' 2026 sample reportedly has a median D1 of **10.3%**, not 20-40%.
- Small games are noisy. With 1,000 new players, a 10% D1 is really about 8-12%.
- Every number should lead to a decision: metric, suspected cause, change, check date.

## What to watch

| Metric | Definition | If it is weak |
|---|---|---|
| First-play bounce | Left within 60 s / 61-180 s | Loading, spawn, first action |
| New-user first session curve | Share still playing after X minutes | Find the minute it drops |
| D1 | New users back the next day | Core loop, first session, performance |
| D7 | Back a week later | Goals and progression |
| D30 | Back a month later | New content, social and end-game systems |
| Session time | Playtime / sessions | Goal clarity, pacing |
| Payer conversion | Daily users who pay | Shop visibility, first offer, value |
| ARPPU | Revenue per paying user | Range, repeatable value |
| ARPDAU | Revenue per daily user (conversion x ARPPU) | Whichever half is low |
| Play-through rate | Plays / impressions | Thumbnail, title, audience fit |
| Crash rate, frame rate, memory | By device | Fix before anything else |

Definitions: [Retention](https://github.com/Roblox/creator-docs/blob/main/content/en-us/production/analytics/retention.md), [Engagement](https://github.com/Roblox/creator-docs/blob/main/content/en-us/production/analytics/engagement.md), [Monetization](https://github.com/Roblox/creator-docs/blob/main/content/en-us/production/analytics/monetization.md), [Acquisition](https://github.com/Roblox/creator-docs/blob/main/content/en-us/production/analytics/acquisition.md).

**Thresholds:** the full dashboard needs more than 10 DAU and 10 play hours for 7 straight days. Benchmark scorecards and performance alerts need 100+ DAU ([Dashboard](https://github.com/Roblox/creator-docs/blob/main/content/en-us/production/analytics/analytics-dashboard.md), [Alerts](https://github.com/Roblox/creator-docs/blob/main/content/en-us/production/analytics/alerts.md)).

## Published benchmarks

| Source | Sample | Figures | Trust |
|---|---|---|---|
| Your Creator Dashboard | Games with similar players, 100+ DAU, updated daily | 50th-90th percentile for retention, session time, conversion, ARPPU, ARPDAU, play-through rate | **Best** |
| [Roblox docs example](https://github.com/Roblox/creator-docs/blob/main/content/en-us/production/analytics/analytics-dashboard.md) | One illustration, not a platform figure | D1 of 12.11% (50th) to 18.73% (90th) | Sense of scale only |
| [GameAnalytics 2026 report](https://www.gameanalytics.com/reports/2026-roblox-report) | 500+ games on its SDK, Aug 2025 to Jul 2026 | Median D1 10.3%, D7 1.6%, D30 0.5%. Top 1%: 22.2%, 9.1%, 4.7% | Measured |
| Same, [benchmarks hub](https://www.gameanalytics.com/benchmarks-hub) | 538 games with 1M+ MAU, 4.76bn sessions, Aug 2025 to Jul 2026 | Per game: median session 9.8 min; 75th percentile 12.0; 95th 16.6. Per player across all tracked games: median 7.28, 75th 14.85, 95th 37.18 | Measured |
| Same, [via RRQ blog](https://blog.rrqworld.com/roblox-game-retention/) | As above | Median game averages 9.8 min per session; 3.8% of players paid; about $0.70 per paying user | Secondary |

**Read these carefully:**
- 7.28 and 9.8 minutes probably differ because one is across sessions and the other across games. That is an inference, but a [third-party research note](https://github.com/VentuZAB1/shall-i-/blob/main/PetsV3/research_notes/Roblox%20simulator%20economy%20progression/roblox_dev_retention_guidance.md) (opened) also labels 9.8 as a per-game median, with 7.3 as its lower quartile.
- That note describes the sample as games with **1M+ monthly users each**. Other sources are unclear on this. If it is right, these are already-successful games and a new game should expect less.
- It includes only games using one analytics SDK. Your genre may differ a lot.
- 3.8% covers a whole reporting period. Roblox's conversion metric is **daily**, so do not compare them.
- Advice such as "20% D1 is good" describes something close to the top 1% of this sample. Treat it as an ambition, not a pass mark.

**Practical goal:** reach the 50th percentile of your similar-games benchmark on D1 and session time before spending much on growth, then aim for the 90th.

## Set up events in week one
1. **Onboarding funnel**, 5-8 steps with `LogOnboardingFunnelStepEvent`. Example: joined, moved, first action, first reward, first upgrade, second loop, met a friend.
2. **Shop funnel**: opened, viewed item, prompt shown, bought. Use a new `funnelSessionId` for each visit ([Funnels](https://github.com/Roblox/creator-docs/blob/main/content/en-us/production/analytics/funnel-events.md)).
3. **[Economy events](https://github.com/Roblox/creator-docs/blob/main/content/en-us/production/analytics/economy-events.md)**: every source and sink of currency.
4. **[Custom events](https://github.com/Roblox/creator-docs/blob/main/content/en-us/production/analytics/custom-events.md)**: only the few actions you would act on.
5. **[Alerts](https://github.com/Roblox/creator-docs/blob/main/content/en-us/production/analytics/alerts.md)** on crash rate and session time, sent to a webhook.

Events work only from the server in a published game. Validate steps so exploiters cannot fake them.

## Turn a number into a decision
**Worked example (illustrative).** D1 is 7% and the similar-games median is 12%.
1. First session curve: 45% leave by minute 3.
2. Funnel: 38% never complete "first upgrade".
3. Split by platform: phone completion is half of PC.
4. Watch five phone playtests. The button sits under the thumbstick.
5. Move it, then ship that alone.
6. Compare new-user cohorts for the next 7 days, on the same weekdays.

| Pattern | Look first at |
|---|---|
| High play-through, high bounce | Thumbnail promise does not match the first minute |
| Good D1, poor D7 | No medium-term goal, or content used up |
| Long sessions, poor D1 | Players finish everything in one sitting, or go AFK |
| Everything drops together | Bug, crash, platform outage, bad update, season |
| Only one country or device drops | Localization, performance, policy restriction |
| New users drop, returning steady | Discovery or packaging |

The table is diagnostic judgement, not Roblox policy.

## How sure can you be?
Approximate 95% margin for a rate `p` with `n` users: `1.96 x sqrt(p(1-p)/n)`.

| New players in cohort | D1 of 10% could be |
|---|---|
| 200 | 5.8% to 14.2% |
| 1,000 | 8.1% to 11.9% |
| 10,000 | 9.4% to 10.6% |

Below a few hundred new players a day, use weekly cohorts, big changes and watched playtests.

## A/B tests ([Experiments](https://github.com/Roblox/creator-docs/blob/main/content/en-us/production/experiments.md))
- Built on [configs](https://github.com/Roblox/creator-docs/blob/main/content/en-us/production/configs.md), which change values without a new publish.
- Runs 14 to 60 days, with up to two variants plus control. Roblox suggests a simple 50/50 split for most cases.
- Choose one goal metric. Check the **minimum detectable effect** before starting; if it is larger than any change you expect, do not run the test.
- Playtime, conversion and ARPU update every 5 minutes on the first day, to catch early harm.
- Guard revenue tests with D1/D7. A price win that costs retention is a loss.
- Metrics, variants and rollout cannot be changed after the start.
- Thumbnails use [their own tool](discovery-and-store-page.md), and prices can use [price optimization](https://github.com/Roblox/creator-docs/blob/main/content/en-us/production/monetization/price-optimization.md).

## A 30-minute weekly review
1. **Health (5 min):** crashes, errors, frame rate.
2. **Packaging (5):** play-through, bounce, impressions by source.
3. **Retention (10):** D1, D7, D30 against last week and the benchmark. Annotate updates.
4. **Money (5):** conversion, ARPPU, ARPDAU, top items.
5. **Decide (5):** one problem, one change, one owner, one check date.

## Common mistakes
- Averaging ad, social and Home users together. Behaviour differs by source.
- Comparing play-through rate across 12 October 2026, when [measurement changed](discovery-and-store-page.md).
- Calling a holiday spike a success.

## Gaps
The GameAnalytics report could not be opened. Verify its figures and method before quoting them. No trustworthy public Roblox ARPDAU or by-genre conversion benchmark was found.

## Sources
Creator docs linked above, opened 2026-12-25; third-party figures as marked.
