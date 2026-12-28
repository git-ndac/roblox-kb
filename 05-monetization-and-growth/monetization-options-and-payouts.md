# Monetization options, fees and payouts

**Checked 2026-12-25** against Roblox's open-source creator docs (repo HEAD dated 2026-12-24). Rates change often, so recheck the linked page before you budget. General information, not legal, tax or financial advice.

## Key takeaways
- Passes, developer products and Robux subscriptions pay you **70%** of the listed price. At the standard DevEx rate, a 100-Robux sale is worth about **$0.27** to you.
- Standard DevEx is **$0.0038 per Earned Robux** ($114 per 30,000, the minimum request). Some purchases by age-verified US adults pay **$0.0054**, but only in games where no player can use an R6 avatar.
- Engagement-Based Payouts ended on 24 July 2025. **Creator Rewards** replaced them, so ignore guides that tell you to optimise for "Premium playtime".
- US payouts are moving from DevEx to **Roblox Wallet** (USD, each business day). Roblox plans to phase out DevEx in the US in mid-2027.
- Selling another game's passes or products inside your game was scheduled to stop on 30 May 2026. "Donation" designs need the Robux Transfer API.

## What you can sell (all Official)

| Option | Best for | Price limits | Your share | Hold and catches |
|---|---|---|---|---|
| [Pass](https://github.com/Roblox/creator-docs/blob/main/content/en-us/production/monetization/passes.md) | One-time permanent perk | Set in Robux | 70% ([worked example](https://github.com/Roblox/creator-docs/blob/main/content/en-us/production/monetization/roblox-plus.md)) | About 5 days, per the [subscriptions page](https://github.com/Roblox/creator-docs/blob/main/content/en-us/production/monetization/subscriptions.md). One-session free trials have been available since 2 Dec 2026, off by default. |
| [Developer product](https://github.com/Roblox/creator-docs/blob/main/content/en-us/production/monetization/developer-products.md) | Repeat purchases: currency, revives, boosts | 1 to 1 billion Robux | 70% | About 5 days. Grant items through `ProcessReceipt`. |
| [Subscription, Robux](https://github.com/Roblox/creator-docs/blob/main/content/en-us/production/monetization/subscriptions.md) | Monthly benefits, all platforms | 49 Robux or more | 70% every month | About 5 days. Price can change once every 60 days. Not refundable. |
| [Subscription, local currency](https://github.com/Roblox/creator-docs/blob/main/content/en-us/production/monetization/subscriptions.md) | Monthly benefits where supported | $2.99, $4.99, $7.99, $9.99, $14.99 | 70% in month 1, then 100% | 30 days, plus refund clawbacks. Web, iOS and Android only; unavailable in 12 listed countries. |
| [Paid access, Robux](https://github.com/Roblox/creator-docs/blob/main/content/en-us/production/monetization/paid-access-robux.md) | Closed beta or premium game | 25 to 1,000 Robux | 70% implied by the Plus table; the paid-access page gives no figure | Up to 7 days. No private servers, not on Xbox. Demo mode available. |
| [Paid access, local currency](https://github.com/Roblox/creator-docs/blob/main/content/en-us/production/monetization/paid-access-local-currency.md) | Premium game | $9.99 / $29.99 / $49.99 | 50% / 60% / 70%, less taxes and certain fees | At least 60 days. Bought on desktop or web only; 48-hour refunds. |
| [Private server](https://github.com/Roblox/creator-docs/blob/main/content/en-us/production/monetization/private-servers.md) | Friend groups, creators | Free or a monthly Robux price | 70% (Plus table) | Changing the price **cancels every active subscription**. |
| [Avatar items sold in your game](https://github.com/Roblox/creator-docs/blob/main/content/en-us/marketplace/marketplace-fees-and-commissions.md) | Cosmetics | Price floors apply | Item creator 30%, game owner 40%, Roblox 30% | 30 days. |
| [Commerce (physical goods)](https://github.com/Roblox/creator-docs/blob/main/content/en-us/production/monetization/commerce-products.md) | Merch from an established brand | Shopify price | No general commission found on the page; bundles carry a bundling fee | Creator must be 18+ and ID-verified. Buyers must be in the US and 13+ (18+ in Texas). |
| [Creator Store models and plugins](https://github.com/Roblox/creator-docs/blob/main/content/en-us/production/monetization/index.md) | Selling to developers | From $2.99 (models) or $4.99 (plugins) | All but taxes and payment processing | 30 days. |

### Reading the subscription numbers
"100% from month 2" is paid **in Robux** at $0.01 per Robux of the base price, not in dollars. Roblox's example is a $5 subscription that pays 350 Robux in month 1 and 500 after that. At $0.0038, 500 Robux cashes out at **$1.90**, not $5.

A 500-Robux subscription pays 350 every month. Local currency wins on long-lived subscribers; Robux wins on platform and country reach.

## Money that comes from Roblox

### Creator Rewards ([docs](https://github.com/Roblox/creator-docs/blob/main/content/en-us/creator-rewards.md))
- **Daily Engagement:** 5 Robux (about $0.019) per *Active Spender* per day who plays 10+ minutes, if yours is one of the first three games they launch that day. An Active Spender has been active on Roblox for 60+ days and spent at least $9.99 on Roblox in the last 60 days. No enrolment needed.
- **Audience Expansion:** 35% of the first $100 that a new or returning (60+ days away) user spends anywhere on Roblox in their first 60 days. They must arrive by your share link, a direct link or a search for your game's name, and play 10+ minutes that day. Your game must average 100+ DAU over the 60 days, and you need an ID-verified account.
- Rewards are held for 60 days. Bots, alt accounts and teleport tricks can lead to forfeiture or termination.
- **To apply it:** aim for a natural first session longer than 10 minutes, and use a share link in every off-platform post.

### Roblox Plus ([docs](https://github.com/Roblox/creator-docs/blob/main/content/en-us/production/monetization/roblox-plus.md))
- Subscribers get 10% off, then 20% from month three. Roblox funds the discount, so you still earn 70 Robux on a 100-Robux item.
- You earn 250 Robux a month for up to three months (750 maximum) for each new subscriber who joins through your in-game prompt.
- You earn up to 100 Robux per subscriber per month for 60+ minutes in their own paid private server in your game, if it is among their top five.
- You earn 10% of Robux transfers prompted in your game (10 to 500 Robux each). See [Robux transfers](https://github.com/Roblox/creator-docs/blob/main/content/en-us/production/monetization/robux-transfers.md).
- **Do not hard-code prices.** Plus discounts, regional prices and price tests all change what a player pays. Read prices with `MarketplaceService`.

### Ads you host
- **[Immersive ads](https://github.com/Roblox/creator-docs/blob/main/content/en-us/production/monetization/immersive-ads.md)** pay per image or autoplay-video impression, per 15-second view or per portal teleport. Payment comes on the 25th of the following month.
- **[Rewarded video](https://github.com/Roblox/creator-docs/blob/main/content/en-us/production/promotion/rewarded-video-ads.md)** pays per impression. The reward must be a developer product you would normally sell, never Robux and never a random item. Do not make an ad the gate to progress.
- **Eligibility:** public game, 2,000+ unique visitors a month, approved content questionnaire, and an owner who is 13+, ID-verified and using 2FA. Resubmitting the questionnaire pauses ad eligibility during review.
- **Roblox's rewarded-video targets:** 10-20%+ opt-in, 2-4+ views per user per day, 0.5+ impressions per DAU ([optimization playbook](https://github.com/Roblox/creator-docs/blob/main/content/en-us/production/promotion/rewarded-video-optimization.md)).
- Use the "exclude likely purchasers" setting when the same reward is also for sale.

### Brand deals you sell yourself ([ad integrations](https://github.com/Roblox/creator-docs/blob/main/content/en-us/production/promotion/ad-integrations.md))
- Register, label and submit all brand content, including your own off-platform merch promotions. Submit at least 5 days ahead.
- Only players 13+ may receive ad rewards.
- From 2027 Roblox will bill you per 1,000 qualified visits: $1.50 US, $0.75 Tier 1, $0.20 Tier 2, $0.05 elsewhere for the first 28 days, then a flat $0.10. Campaigns cap at $400,000.
- **The start date conflicts.** News reports say a 4 December 2026 DevForum update moved it from 1 January to **1 March 2027** ([Net Influencer](https://www.netinfluencer.com/roblox-delays-creator-brand-deal-fee-to-march-2027-mandates-viewability-tracking/)). Confirm before signing. Quote brands per visit, not a flat fee.

## Turning Robux into money

### DevEx ([docs](https://github.com/Roblox/creator-docs/blob/main/content/en-us/production/monetization/developer-exchange.md))
- **Standard rate:** $0.0038, for Robux earned after 10am PT on 5 September 2025. Older balances pay $0.0035 and must be cashed out first.
- **Requirements include:** age 13+, 30,000 Earned Robux, verified email, DevEx portal account, W-9 or W-8, and good standing.
- **Timing:** one completed request per calendar month. Allow about 10 business days the first time and 5 after that, plus bank time.
- **Not Earned Robux:** bought Robux, transfers you receive, gift cards, item trading or resale. Approval is never guaranteed.

### US 18+ rate ([docs](https://github.com/Roblox/creator-docs/blob/main/content/en-us/production/monetization/18-plus-devex-rate.md))
- $0.0054, effective 8 June 2026: a 42% premium over the standard rate.
- Covers developer products, passes, subscriptions and private servers bought by US players age-checked as 18+.
- Any chance to spawn as or switch to **R6** makes the whole game ineligible. Set avatar settings to **R15 Only**, or meet the custom-character rules. Decide before you commit to an animation set.

### Roblox Wallet ([docs](https://github.com/Roblox/creator-docs/blob/main/content/en-us/production/monetization/wallet.md))
- Rolling out in waves to US sole proprietors aged 18+. Groups, LLCs and corporations are not supported yet.
- Cleared earnings arrive in USD each business day, with holds of up to 30 days (longer in some cases).
- After opening one, new earnings stop arriving as Robux. Cash out any Earned Robux before DevEx ends; if you hold under 30,000 you can only spend it on Roblox.

### Tax ([docs](https://github.com/Roblox/creator-docs/blob/main/content/en-us/production/monetization/tax-information.md))
Invalid US tax details can trigger 24% backup withholding. Non-US creators can face 0-30% withholding on sales to US players, depending on treaty. Ask a professional.

## Worked numbers (own arithmetic from the rates above)

| You want | Standard rate | 18+ rate |
|---|---|---|
| Value of a 100-Robux sale (70 net) | $0.27 | $0.38 |
| Gross sales for a 30,000-Robux request | ~42,860 Robux | same |
| Gross sales for $1,000 | ~376,000 Robux | ~264,600 Robux |

Then subtract collaborator splits, IP licence share, ads and tax.

**Reality check.** Roblox reportedly said 42,000+ creators used DevEx in the 12 months to 30 June 2026. The median received about $1,500, while the top 1,000 averaged about $1.4M ([TweakTown](https://www.tweaktown.com/news/113585/robloxs-top-10-creators-averaged-dollars65-7-million-each-while-the-median-made-dollars1500-and-roblox-everywhere-is-the-fix/index.html) and similar coverage, search snippets only). That median covers people who cashed out, not everyone who made a game.

## Which to add first
1. One or two passes with obvious permanent value, plus one developer product tied to the core loop.
2. The built-in [Shop](https://github.com/Roblox/creator-docs/blob/main/content/en-us/production/monetization/shop.md) button, and listed products so Roblox can show them outside the game.
3. A private server option if friends play together.
4. Rewarded video once you pass 2,000 monthly visitors.
5. A subscription only when you can deliver fresh value every month.
6. Commerce and brand deals only with an established audience.

## Common mistakes
- Saving pass ownership permanently. Free trials and refunds mean it can end, so check live ownership.
- Taking an old "per Premium minute" or "$0.0035" income calculator at face value.
- Changing the private server price casually.
- Counting pending Robux as cash in hand.

## Gaps
- The commerce page does not state an ordinary commission, and bundling fees are quoted per product.
- Ad earnings per 1,000 impressions vary. Use the estimator under Monetization > Ads > Eligibility.
- The [IP licensing page](https://github.com/Roblox/creator-docs/blob/main/content/en-us/ip-licensing/creators.md) still shows a 10% affiliate split for cross-game sales, which looks stale given the scheduled shutdown on the passes page.

## Sources
Roblox creator docs linked above, all opened 2026-12-25. News items marked as snippets were not opened, because the sites were unreachable from the research environment.
