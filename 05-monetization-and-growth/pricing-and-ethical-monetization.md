# Pricing and ethical monetization

**Checked 2026-12-25.** Policy points are Official and linked. Design advice is labelled where it is judgement. Not legal advice.

## Key takeaways
- Fix retention before pricing. Roblox's own FAQ says to work on core gameplay first and use monetization to extend reach once retention is strong.
- Offer a spread of prices and both durable and consumable items. Cover players who stop by once and players who stay.
- Show prices at runtime. Regional pricing, Plus discounts and price tests mean there is no single price.
- Fake urgency is against Roblox guidance. No false countdowns, no permanent "sales", no pressure wording aimed at minors.
- Assume a child is buying. Design for a purchase that the player and their parent would both still call fair tomorrow.

## Build the offer
Roblox groups players into **tourists**, who hop between games and want instant effects, and **locals**, who stay and value long-term benefits ([Monetization](https://github.com/Roblox/creator-docs/blob/main/content/en-us/production/monetization/index.md)).

| Player moment | Suitable offer | Avoid |
|---|---|---|
| First minutes | Nothing, or a visible shop button | A pop-up before they have played |
| First goal reached | Low-priced starter pack, clearly itemised | "One time only" if it returns |
| Out of a resource | Small consumable, with a free route shown beside it | Tuning difficulty to force the sale |
| Between rounds | Cosmetic, theme vote, next-round helper | A prompt during combat |
| Regular player | Pass, season pass, subscription, private server | Selling power that ruins other players' matches |

The first-minutes and avoid columns are design judgement. Roblox's [contextual purchases guide](https://github.com/Roblox/creator-docs/blob/main/content/en-us/production/game-design/contextual-purchases.md) supports the "right item, right time" approach. It warns that a purchase including the "buy Robux" step takes several seconds, so use pauses. It also says a starter pack is not appropriate on the very first loading screen.

Roblox says timers you pay to skip, common on mobile, are **unpopular** with its players ([Monetization](https://github.com/Roblox/creator-docs/blob/main/content/en-us/production/monetization/index.md)).

## Set prices
1. **List every item** with its purpose, durable or consumable, and what a free player does instead.
2. **Start with a ladder.** An example to test, not a benchmark: 25-49, 99-149, 299-499 and 799+ Robux. Each step should be obviously better, not just bigger.
3. **Check value consistency.** Convert each item to hours of play saved or to cosmetic rarity. Remove any item that beats a pricier one.
4. **Script the price** with `MarketplaceService`, then run the [Dynamic Price Check](https://github.com/Roblox/creator-docs/blob/main/content/en-us/production/monetization/price-optimization.md) tool to catch hard-coded labels.
5. **Turn on [Managed Pricing](https://github.com/Roblox/creator-docs/blob/main/content/en-us/production/monetization/managed-pricing.md)**, or decide not to. New games and newly created items are enrolled by default. Regional prices range from 30% to 100% of your default.
6. **Protect trading.** Players in different regions pay different prices. Use `GetUsersPriceLevelsAsync` to limit arbitrage in trades and gifts ([Regional pricing](https://github.com/Roblox/creator-docs/blob/main/content/en-us/production/monetization/regional-pricing.md)).
7. **Test price only with enough sales.** Roblox's optimiser generally needs about **60,000 transactions in 30 days** and takes about three weeks. Below that, compare value and placement instead of chasing small price differences.

### Example: a small fishing game (illustrative)
- 49 Robux: 30-minute shared luck boost. This affects random outcomes, so if any of them are paid, the new odds must be shown.
- 149 Robux: permanent extra rod slot.
- 299 Robux: boat skin, cosmetic only.
- 199 Robux a month: monthly skin plus a daily bait bundle.
- Free route: every rod and location can be earned through play.

## Rules for honest offers
From Roblox's [monetization guidelines](https://github.com/Roblox/creator-docs/blob/main/content/en-us/production/monetization/index.md):
- A discount is **not genuine** if the item is always on sale, and **not fair** if it is offered so briefly that it pressures people.
- Do not claim false scarcity or restart a countdown for the same item.
- Swap pressure wording for neutral wording: "View Item", not "GET IT NOW"; "Open Shop", not "BUY BEFORE IT'S GONE!".

From the [subscription rules](https://github.com/Roblox/creator-docs/blob/main/content/en-us/production/monetization/subscriptions.md):
- State the price and duration.
- Do not take benefits away mid-term, or ask for extra tasks (such as social posts) to unlock paid benefits.
- Do not use the Roblox app to send people elsewhere to buy.

From [notification rules](https://github.com/Roblox/creator-docs/blob/main/content/en-us/production/promotion/experience-notifications.md): no disguised ads, false time pressure or bait-and-switch gifts.

## A stricter standard worth adopting
Judgement, beyond the minimum rules:
- Show the Robux price on the button, and what the player gets, before the prompt opens.
- Avoid chains such as Robux to gems to tickets to spins. They hide cost, and tickets for random rewards count as [paid random items](https://github.com/Roblox/creator-docs/blob/main/content/en-us/production/monetization/paid-random-items.md) anyway.
- Put "No thanks" where people expect it, at normal size.
- One unprompted offer per session at most. Never prompt again right after a refusal.
- Do not use friends as leverage ("your friend needs you to buy this").
- Never sell relief from a frustration you created on purpose.
- Prefer direct purchase to paid random rewards. It also removes most regional restrictions.
- Keep a support route and a log of grants, so a missed item can be fixed fast.

**The parent test:** could you explain this item, its price and its odds to a parent in one sentence without feeling embarrassed?

## Diagnose with data

| Pattern | Likely cause | First thing to try |
|---|---|---|
| Few people open the shop | Visibility | Shop button, one contextual entry point |
| Many open, few buy | Value or clarity | Fewer items, better previews, cheaper first step |
| Good conversion, low ARPPU | Nothing more to want | New cosmetics, repeatable consumables, higher tier |
| High ARPPU, low ARPDAU | A few heavy spenders carry it | Broader low-price value |
| Revenue up, D7 down | Selling is hurting play | Roll back and test again |

Roblox's [monetization analytics page](https://github.com/Roblox/creator-docs/blob/main/content/en-us/production/analytics/monetization.md) makes the ARPPU/ARPDAU point and gives matching advice. The other rows are inference.

## Common mistakes
- Copying another game's prices without its retention or depth.
- Launching with 20 passes. Three good ones are easier to understand and to measure.
- Treating Robux spend as the only success measure.

## Gaps
No reliable public data was found on the best price points by genre. Treat any "ideal pass price" as opinion.

## Sources
Roblox creator docs linked above, opened 2026-12-25. Also [Monetization foundations](https://github.com/Roblox/creator-docs/blob/main/content/en-us/production/game-design/monetization-foundations.md).
