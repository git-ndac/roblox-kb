# Progression, rebirth and economy balancing

**Key takeaways**
- Balance **time to next purchase (TTNP)**, not prices. TTNP = cost ÷ income per second.
- Cost growing faster than income creates a wall. Decide where walls go and what breaks them.
- A rebirth requirement that grows much faster than its multiplier becomes unplayable within a few resets. Print the table before coding.
- Give each currency source a named sink. For events, a separate event currency is Roblox's safest recommendation.
- Keep every number in one config table so you, your assistant and a simulation all use the same values.

## Core formulas
| Need | Formula |
|---|---|
| Next copy's price | `base * growth^owned` |
| Buy n more from k owned | `base * growth^k * (growth^n - 1) / (growth - 1)` |
| TTNP | `price / incomePerSecond` |
| Payback | `price / incomeAdded` |
| Expected value of a random reward | `sum(chance * value)` |
| Offline pay | `min(awaySeconds, cap) * rate * efficiency` |
| Additive rebirth bonus | `1 + k * bonus` |
| Multiplicative rebirth bonus | `q^k` |

The price formula is the standard idle-game form in Pecorella's [Math of Idle Games](https://gamedeveloper.com/design/the-math-of-idle-games-part-i) (search snippet only), which cites growth of 1.07 for AdVenture Capitalist's first generator. A Community simulator guide suggests [1.07-1.15 for upgrades bought many times and 1.5-3 for rare large ones](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/main/skills/other-engines/roblox-simulator-economy/SKILL.md) (Nov 2026). Another handbook found [no source for the common "1.07-1.15 is standard" claim](https://github.com/blushneybusiness-glitch/roblox-game-design/blob/main/foundations/06-progression-and-economy.md), so use it as a starting point only.

## Worked example 1: repeatable upgrades
Base price 10; each copy earns 1 coin/s. "Milestones" doubles income at 10, 25, 50, 75 and 100 copies. Our calculation.

| Owned | Next price, 1.07 | TTNP | TTNP + milestones | Next price, 1.15 | TTNP | TTNP + milestones |
|---|---|---|---|---|---|---|
| 10 | 19.7 | 2 s | 1 s | 40.5 | 4 s | 2 s |
| 25 | 54 | 2 s | 0.5 s | 329 | 13 s | 3 s |
| 50 | 295 | 6 s | 0.7 s | 10,837 | 3.6 min | 27 s |
| 75 | 1,599 | 21 s | 1.3 s | 356,729 | 79 min | 5 min |
| 100 | 8,677 | 87 s | 2.7 s | 11.7M | 33 h | 61 min |

Read it this way:
- At 1.15, copy 50 is a natural soft wall. At 1.07, copy 100 is still easy.
- With milestones, 1.07 is too fast: purchases land faster than a person can tap. Offer buy-max, or raise growth.
- To stretch content, add a visible milestone or new tier near the wall rather than raising growth.

## Worked example 2: a tier ladder
Each tier replaces the last. Prices are 25, 75, 225... (×3). Only the income step differs. Our calculation.

| Income step | Payback, tier 1 → 12 | Wait for tier 2 → 12 | Tier 12 bought at |
|---|---|---|---|
| ×3.0 | 25 s → 25 s | 75 s → 75 s | 14 min |
| ×2.8 | 25 s → 53 s | 75 s → 150 s | 20 min |
| ×2.5 | 25 s → 186 s | 75 s → 464 s | 40 min |

- **Wait = price step × payback of what you own.** Small gaps between price step and income step compound.
- Even the first wait here is 75 s, too long for minute 1. Fix it by adding active income, starting cash or a cheap in-between item, not by discounting the whole ladder.
- Twelve tiers last 14-40 minutes. Content is consumed faster than new developers expect.

**Community reference:** the handbook's tables of wiki-sourced prices show real Roblox ladders [mostly stepping 2-3.5×, with about 10× jumps at a zone or currency change](https://github.com/blushneybusiness-glitch/roblox-game-design/blob/main/foundations/06-progression-and-economy.md), and payback of roughly 25-300 s for most of Steal a Brainrot's ladder. Player-written wikis; medium reliability.

## Worked example 3: rebirth and prestige
First run is 20 minutes. Run length ≈ `20 * requirementGrowth^k / multiplier`. This is a simple model that assumes income within a run scales only with the multiplier; your own ladder changes it. Minutes for each run:

| Requirement / reward | Run 1 | 2 | 3 | 4 | 5 | 6 | 8 | 10 | Total, 10 runs |
|---|---|---|---|---|---|---|---|---|---|
| ×3 each, +1× (additive) | 20 | 30 | 60 | 135 | 324 | 810 | 5,468 | 39,366 | 1,048 h |
| ×1.8 each, +1× (additive) | 20 | 18 | 22 | 29 | 42 | 63 | 153 | 397 | 18 h |
| ×3 each, ×2 (multiplicative) | 20 | 30 | 45 | 68 | 101 | 152 | 342 | 769 | 38 h |
| ×2.5 each, ×2 (multiplicative) | 20 | 25 | 31 | 39 | 49 | 61 | 95 | 149 | 11 h |

Rules that follow:
1. With a multiplicative bonus, each run is `requirementGrowth / multiplierGrowth` times the last. Aim for about 1.2-1.5 ([Community](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/main/skills/other-engines/roblox-simulator-economy/SKILL.md)).
2. With an additive bonus, the requirement eventually wins. Use lower growth or cap the rebirth count.
3. Pay out something **visible** each time (slot, area, tool, base floor), not only a multiplier.
4. State what is kept and lost before the player confirms. Do not wipe collections or things bought with Robux.
5. First reset: the handbook proposes 20-40 minutes of play. Test it; in a badge snapshot it published, [42% of a very simple incremental game's joiners had rebirthed once](https://github.com/blushneybusiness-glitch/roblox-game-design/blob/main/data/badges.csv) (151.9M of 358.6M, +1 Speed Keyboard Escape, 25 Nov 2026).

**Prestige currency** commonly uses a root, for example `floor(sqrt(lifetime / 10000))`. Then 1M → 10, 4M → 20, 9M → 30, 100M → 100: doubling prestige needs 4× earnings. A cube root needs 8×.

**Skip rebirth** if your loop is skill, story or social. It exists to refresh a number ladder, and it adds saves, migration and balance work.

### Other progression types
| Type | Good for | Watch for |
|---|---|---|
| Player level | Clear early wins; keep [early thresholds low](https://github.com/Roblox/creator-docs/blob/main/content/en-us/production/game-design/onboarding.md) (**Official**) | Levels that unlock nothing |
| Area unlock | Showing the next goal physically | Same activity in a new colour |
| Collection | Variety from cheap content; works beside any loop | Useless duplicates |
| Mastery | Obbies, combat | Needs fair retries and visible personal bests |
| Cosmetic status | Shared servers | Rare must be readable at a distance |

## Sources and sinks
**Official:** track [who buys what, which actions yield currency, and earned against purchased currency](https://github.com/Roblox/creator-docs/blob/main/content/en-us/production/game-design/balance-virtual-economies.md). `AnalyticsService:LogEconomyEvent` records [each source and sink with balance and reason](https://github.com/Roblox/creator-docs/blob/main/content/en-us/production/analytics/economy-events.md); it works only from the server in published games, not in Studio.

### Budget one day
Illustrative player: 15 active minutes a day.

| Flow | Coins/day |
|---|---|
| Play: 30/min × 15 | +450 |
| Three daily quests × 50 | +150 |
| Login reward, average | +50 |
| **Total source** | **+650** |
| Consumables or repairs | −130 |
| **Left to save** | **520** |

A 12,000-coin catalogue therefore lasts about 23 days (12,000 / 520). A player at 60 minutes earns 1,800 + 200 = 2,000 and, spending 130, finishes in under 7. **Always run a light, typical and heavy player**, then add a repeatable sink for the heavy one.

| Sink | Example | Use when |
|---|---|---|
| Fixed | Tools, plots, areas | Start here |
| Exponential | Extra slots | Heavy players pile up cash |
| Repeatable | Bait, crafting, restock | Steady daily income |
| Competitive or cosmetic | Rotating décor, titles | Late game |
| Duplicate | Fuse 5 into 1 | Collections |

Avoid punitive sinks such as taxes or decay in a first game; players read them as loss.

### Event inflation, worked
Roblox's fishing example: catfish 70% × 10, trout 20% × 20, salmon 10% × 30 = **14 gold per cast**. (The page prints salmon as "30%" in one line; 10% is the value that gives its stated total.) It then proposes a 0.1% Golden Salmon worth 1,000, which adds only about 1 gold: 15 per cast, or +7%.

The damage comes from volume. At 1,000 casts/day the game mints 14,000. If the event triples casts, it mints 3,000 × 15 = **45,000, or 3.2×** (the tripling is our assumption). Model **participation**, not only drop value. Roblox calls an [event-only currency spent in an event shop the safest solution](https://github.com/Roblox/creator-docs/blob/main/content/en-us/production/game-design/balance-virtual-economies.md).

## Random rewards
- At chance `p`, the average is `1/p` tries, but 37% of players still have nothing after that many. At 1%, a guarantee on try 100 lowers the average from 100 to 63 tries, and about 37% of players reach it.
- Never put luck alone in front of progression. Offer a slow, certain route.
- If Robux is involved, directly or through purchased currency, [numerical odds must be shown before purchase, and luck boosts and pity count too](https://github.com/Roblox/creator-docs/blob/main/content/en-us/production/monetization/paid-random-items.md) (**Official**, checked Dec 2026). A first game is simpler with earned-only randomness. See folder 05.

## Solo balancing workflow
1. Write target times first: first purchase, first area, first reset, content exhausted.
2. Put prices and incomes in one `EconomyConfig` module.
3. Ask your coding assistant for a pure simulation (no Studio dependencies) that buys sensibly and prints time of each purchase and longest wait for light, typical and heavy players.
4. Fix the longest wait. Change one lever, then rerun.
5. Play it with a stopwatch. A simulation is an ideal player, so real times are longer.
6. After release, move tunables to [Configs](https://github.com/Roblox/creator-docs/blob/main/content/en-us/production/configs.md), which update live without restarting servers.

Two open examples to read: [roblox-economy-sim](https://github.com/reliasdomi/roblox-agent-skills/tree/main/skills/roblox-economy-sim) (MIT; its check fails when milestone times are missed) and [pacing.py](https://github.com/blushneybusiness-glitch/roblox-game-design/blob/main/tools/pacing.py) (MIT). We read but did not run them.

**Checklist**
- [ ] First purchase within the first minute.
- [ ] No unexplained wait over about 90 s in the first 15 minutes (Community threshold).
- [ ] Every wall has a named breaker and is visible in advance.
- [ ] Every source has a sink; light, typical and heavy players modelled.
- [ ] Rebirths 1-10 printed in minutes.
- [ ] Offline pay is capped, uses server time and earns less than playing.
- [ ] Prices, grants and random rolls are decided on the server.

## Sources
Official: creator-docs pages linked above (snapshot 24 Dec 2026). Community: three GitHub projects linked above. Calculations in the worked examples are ours and can be reproduced from the stated inputs.

**Gaps:** DevForum balancing threads and the original idle-math articles could not be opened from this environment. No studio-published TTNP targets or rebirth retention data were found.
