# Discovery, icons, thumbnails and titles

**Checked 2026-12-25.** Signals below come from Roblox's own [Discovery](https://github.com/Roblox/creator-docs/blob/main/content/en-us/discovery.md) and [Discovery FAQ](https://github.com/Roblox/creator-docs/blob/main/content/en-us/discovery-faq.md) pages. Roblox says it will keep adding, removing and reweighting signals.

## Key takeaways
- Home's **Recommended For You (RFY)** has four top signals: play-through rate, first-play bounce rate, play days per user and playtime per user.
- RFY counts only people who found you **through RFY**. Ads and social traffic can help you get considered, but cannot improve your ranking signals.
- Time windows are day 1, days 2-7 and days 8-28. New games do **not** wait 28 days to be recommended.
- A **custom thumbnail is required** for Home recommendations.
- Honest packaging wins. A thumbnail that oversells raises clicks and bounces together.

## How RFY works
1. **Retrieval** picks candidate games. A small number of plays from any source, including ads, friends, search or social, can speed this up.
2. **Ranking** orders them for each person using organic RFY behaviour only.

Roblox then explores with small groups and expands if they respond well. The FAQ says a poor start carries no lasting penalty, because signals use a moving window and old games are retested.

| Priority | Signal | What it means | What to work on |
|---|---|---|---|
| Most important | Play-through rate | Plays after seeing the tile | Thumbnail, title |
| Most important | First-play bounce (negative) | Leaving within 60 s, or 61-180 s | Load time, spawn, first action |
| Most important | Play days per user | Distinct days played | Goals that carry over, updates |
| Most important | Playtime per user | Capped at 60 min per user per game per day | Session depth, not AFK farming |
| Important | Intentional co-play days | Days played with friends via join, invite or private server | Reasons to invite |
| Important | Qualified play sessions | Real sessions, not misclicks | Accurate promise |
| Important | Spend days, Robux per user | Breadth and depth of spending | Fair, useful items |

Averages are per user, so small games are not penalised for size. Genre tags are not an explicit ranking factor, but wrong tags cause bounces. Analytics benchmarks do not affect ranking either.

**Older guides are out of date.** In June 2026 Roblox widened RFY from a 7-day to a 28-day view ([newsroom](https://about.roblox.com/newsroom/2026/06/optimizing-discovery-great-games-reach-millions-players-roblox), search snippet only). Roblox also replaced qualified play-through rate with play-through rate plus bounce rate ([DevForum](https://devforum.roblox.com/t/recommended-for-you-algorithm-improvements-that-better-value-long-term-retention/4684575), search snippet only).

## What reduces your reach
Official causes of reduced exposure:
- Leading with giveaways or money ("Robux! Play now!").
- Titles or art that do not match the game.
- Near-copies of existing games in metadata or place file.
- Breaking the rules. The Creator Dashboard shows a daily-updated banner if quality has reduced your exposure.

Audience access also limits reach. Until your game passes review for Kids and Select accounts, only age-checked 16+ players and your trusted friends can play. See [policy-and-safety.md](policy-and-safety.md).

## When impressions fall
1. Check the date. **12 October 2026** changed how impressions, clicks and plays are counted, which can lower measured play-through rate slightly. Do not compare across it ([DevForum](https://devforum.roblox.com/t/improved-discovery-measurement-in-creator-analytics/4930122), search snippet only).
2. Check weekday and season. Saturdays usually peak.
3. Open Analytics > Acquisition > Home Recommendations. Check the four top signals, then the rest, for D1, D2-7 and D8-28.
4. Match the drop to an update. D1 fell: onboarding or bugs. Only D8-28 fell: not enough long-term content.
5. Still steady? Competing games may have improved faster.
6. Running ads can lower RFY impressions, because players acquired by ads are generally not shown your RFY tile. Roblox says this is not a penalty.

A temporary play-through dip while impressions rise is normal.

## Thumbnails

| Item | Spec |
|---|---|
| [Thumbnail](https://github.com/Roblox/creator-docs/blob/main/content/en-us/production/publishing/thumbnails.md) | 16:9, ideally 1920x1080, under 3 MB for Home; up to 10 on the details page |
| [Icon](https://github.com/Roblox/creator-docs/blob/main/content/en-us/production/publishing/experience-icons.md) | Square, at least 512x512; check it at 150x150 |
| Video | Real gameplay only; 3 uploads a month; no voice-over or lyrics |

**Make one:**
1. Finish this sentence: "In this game you ___." Show that verb.
2. One focal character, one action, one readable setting.
3. Shrink it to phone tile size. If you cannot name the genre in a second, simplify.
4. Keep text short, and keep it away from the **bottom**, where the player count may cover it.
5. Check it against the live game. Every item shown should exist.

Steps 1-3 are practical advice rather than Roblox rules. All icons and thumbnails must suit a broad audience: no heavy blood, guns pointed at anyone, crosshairs, horrifying characters, gambling in use or toilets.

**Test them with [thumbnail personalization](https://github.com/Roblox/creator-docs/blob/main/content/en-us/production/publishing/thumbnails.md):**
- Activate 2-5 thumbnails. Roblox shows them to random groups, then favours the best one for each group.
- Roblox reports an average **+8.5%** qualified play-through rate in its testing, with some games up 50% (Official, vendor-reported).
- Test different *ideas* (action, characters, social scene), not colour tweaks.
- Keep several active instead of crowning one winner. Refresh with major updates, then leave them alone until the next.
- Judge by plays **and** average playtime.

For faster creative feedback, an "All plays" ad campaign shows up to 25 thumbnails evenly. That audience is not your RFY audience, so confirm on Home.

## Title and description
Official advice from [Publish games](https://github.com/Roblox/creator-docs/blob/main/content/en-us/production/publishing/publish-games-and-places.md):
- Keep the name stable, avoid repeated words, use one or two emoji at most.
- Say what the game is in the first sentence of the description. Include relevant keywords once.
- Never list other games' names.

A useful pattern: `[Short update tag] Distinctive Name`. The name should carry the genre or verb where possible. Roblox's [experimental description guide](https://github.com/Roblox/creator-docs/blob/main/content/en-us/production/publishing/descriptions.md), meant only for select creators, suggests making the first 160 characters a complete hook and says hashtags do nothing.

You can change genre once every 30 days ([Genres](https://github.com/Roblox/creator-docs/blob/main/content/en-us/production/publishing/experience-genres.md)).

## Other ways to be found
- **Search** understands natural-language queries, so describe the game plainly.
- **[Standout Games](https://github.com/Roblox/creator-docs/blob/main/content/en-us/creator-programs/standout-games.md):** hand-picked novel games. Apply with footage. Roblox says RPG, strategy, puzzle and shooter are underrepresented; copies are a hard sell.
- **[Events](https://github.com/Roblox/creator-docs/blob/main/content/en-us/production/promotion/experience-events.md):** the Trending Events chart needs 1,000+ RSVPs and a start within the last 7 days.
- **[Localization](https://github.com/Roblox/creator-docs/blob/main/content/en-us/production/localization/index.md):** translate the store page and game before promoting in a region.

## Common mistakes
- Buying low-intent traffic to "feed the algorithm".
- Changing title, icon, thumbnail and onboarding on the same day, then guessing which one worked.
- Adding AFK rewards to inflate playtime, despite the 60-minute cap.

## Gaps
Roblox publishes signal order, not weights or pass marks. Any exact "you need X% CTR" figure is unofficial.

## Sources
Creator docs linked above, opened 2026-12-25. DevForum and newsroom pages were unreachable; only search extracts were read.
