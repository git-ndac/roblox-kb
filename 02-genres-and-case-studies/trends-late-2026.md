# Trends, late 2026

## Key takeaways
- **New games can still break in, but turnover is fast.** About 40% of the games most shown on Home were under three months old at the end of Q3 2026.
- **AI-built games are normal, so AI is not an edge.** It lowers everyone's cost, including people copying you.
- **New games reach 16+ players first.** Under-16s come only after an evaluation. A game aimed at young children now starts with the wrong audience.
- **Physics chaos is the newest wave** and co-op survival the steadier one. Waves are short, so follow the reason they work rather than the name.

Dataset letters are explained in [genre-data-2026.md](genre-data-2026.md).

## 1. The platform is large but past its 2025 spike
Q3 2026 had 138M daily users, down 9% year on year, and hours down 15%. Seasonally adjusted retention was reported as the best since 2021 ([earnings summary](https://quartr.com/events/roblox-rblx-q3-2026_ozGBemPh)). The comparison quarter contained the Grow a Garden and Steal a Brainrot peaks.

## 2. Fast turnover
- About 40% of the weekly top 100 games by Home impressions were created in the previous three months ([Q3 2026 shareholder letter](https://www.sec.gov/Archives/edgar/data/0001315098/000162828026068235/ex991-q32026earningsshar.htm)).
- 47% of games on the main charts in early November were made in 2026 (281 of 600, [dataset A](https://github.com/clipclip-io/roblox-chart-data)).
- The hours leaders are mostly older: Brookhaven, Steal An Egg, 99 Nights, Blox Fruits and Adopt Me! were the 2026 top five ([Roblox Replay](https://about.roblox.com/newsroom/2026/12/the-2026-roblox-replay-what-players-searched-wore-and-watched-and-what-comes-next)).

**So what:** getting noticed and staying are separate problems. Test for the first cheaply, then judge the second by return visits.

## 3. AI-assisted building is mainstream
- Roblox says over 80% of the top 100 games by hours used AI tools in the past month ([Q3 2026 shareholder letter](https://www.sec.gov/Archives/edgar/data/0001315098/000162828026068235/ex991-q32026earningsshar.htm)).
- It says Break and Steal an Egg and Huss Valley were made "almost entirely with AI" and reached the top 20 by players ([same letter](https://www.sec.gov/Archives/edgar/data/0001315098/000162828026068235/ex991-q32026earningsshar.htm)). One outlet found no independent account of how they were made ([Maccus](https://maccus.fr/en/roblox-ai-built-games/)). Roblox sells AI tools, so treat this as interested evidence.
- Roblox documents connecting coding agents, including Claude Code, to Studio through Script Sync and MCP ([Official](https://github.com/Roblox/creator-docs/blob/main/content/en-us/ai/coding-harness.md)).

**So what:** code is no longer a barrier that protects you. Feel, theme, taste and speed of learning are.

## 4. Age tiers decide who sees a new game
From [Kids and Select, Official](https://github.com/Roblox/creator-docs/blob/main/content/en-us/production/publishing/kids-and-select.md), read December 2026:
- New games go **first to age-checked players aged 16+**.
- To reach under-16s you need a verified account, two-step verification, a content rating of Moderate or lower, and a subscription held for two months or a refundable fee. The game must also get 100 unique plays by "highly engaged" players within 60 days.
- An optional 50,000 Robux refundable fee speeds up review.
- Older articles quote other thresholds (250 or 500). The rules changed several times in 2026, so check the live page.
- Ages 5-8 see only Minimal and Mild games. Ages 9-15 also see Moderate.
- One snippet says social hangouts and free-form drawing are excluded from the younger tiers by default. The current doc page does not say this, so **verify before building either**.

**So what (interpretation):** your first few hundred testers are 16 or older. Pick an idea that amuses them, stays Moderate or milder, and works with one to four people.

## 5. Chat is weaker
Players must pass an age check to chat, and only with nearby age groups, since 7 January 2026 ([Roblox](https://about.roblox.com/newsroom/2026/01/roblox-age-checks-required-to-chat)). No data was found on which genres this hurt. **So what:** let players cooperate without typing, using pings, emotes and shared objects.

## 6. Genre movement
- **Physics sandbox:** ROLearn tracked it from about 112K average players in September to 616K in November ([ROLearn](https://rolearn.dev/trend-reports/emerging-roblox-game-genres-q2-2026/)). In [dataset C](https://github.com/tadjim339-links/roblox-new-games-snapshot), 11 of 120 young hits had "ragdoll" in the name and held about 201K of 1.26M players. ROLearn says 89% of November's physics sandbox players were in games made since May ([ROLearn](https://rolearn.dev/trend-reports/emerging-roblox-game-genres-q2-2026/)), so staying power is untested.
- **Survival:** second-largest by players in dataset A. Among young hits, 17 of 120 games and 225K players. Several are journeys or countdowns, such as 100 Miles Down the River and 13 Days to Escape.
- **Incremental and tycoon:** rising share on the charts, and by far the most competition.
- **"Evolution" growth games:** five of the 120 young hits, about 80K players.
- **Sports and racing:** ROLearn reports 161% growth from May to November ([ROLearn](https://rolearn.dev/trend-reports/emerging-roblox-game-genres-q2-2026/)).
- **Horror:** sources conflict. ROLearn gives about 872K players in November (5.9%) ([ROLearn](https://rolearn.dev/trend-reports/emerging-roblox-game-genres-q2-2026/)). Another blog reported rapid growth from five games.
- **Memes:** "brainrot" names drew huge crowds, then thinned out ([data](genre-data-2026.md)).

## 7. Roblox is pushing "novel" and older-audience games
From June 2026, qualifying novel games earn a 42% higher payout rate on spending by age-checked US adults, with R15 avatars required ([Roblox](https://about.roblox.com/newsroom/2026/04/roblox-fuels-high-fidelity-games-over-18-players-increases-qualifying-devex-rate-42)). A "Standout Games" row and creator programs support the same goal. Cat Battles, a three-day build, was featured there, so novelty does not have to mean high fidelity. Details belong in folder 05.

## 8. Copying is riskier
Roblox says it is increasing moderation of games that copy others ([2026 roadmap](https://devforum.roblox.com/t/creator-roadmap-2026-spring-update/4625473)). Broad mechanics are widely reused. Names, thumbnails, maps, characters and copied code are where the danger lies. Avoid anime, film and meme characters you don't have rights to. This is not legal advice.

## Shelf life of these notes
Physics and "evolution" waves could fade within weeks. Re-check the Roblox charts just before committing. The structural points (age tiers, fast turnover, common AI use) should last longer.

## Sources
Opened: Roblox creator-docs pages, datasets A-C and the linked sources. Every linked source was rechecked on 27 Dec 2026; outcomes are in `scripts/claim-audit-2026-12.csv`.
