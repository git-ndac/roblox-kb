# Policy, safety, regional rules and IP

**Checked 2026-12-25.** This is a working summary, **not legal advice**. Rules changed several times in 2026. Read the linked page before you act, and get a professional for contracts, privacy, gambling-type mechanics or IP disputes.

## Key takeaways
- **Default reach is 16+.** Under-16s need a verified creator, 2FA, a fee or subscription, a full rating and a passed evaluation.
- **Paid random items need numeric odds for every outcome before purchase**, plus a per-player `PolicyService` check. Paid tickets and luck boosts count.
- **Player conversation must use `TextChatService`.** Many players cannot chat, so the game must work without it.
- Answer the content questionnaire for the **most extreme** thing a player can meet, and redo it when an update changes an answer.
- Using someone else's characters without a licence can remove your game at any time, even if it is free or credited.

## Who can play your game
[Kids and Select](https://github.com/Roblox/creator-docs/blob/main/content/en-us/production/publishing/kids-and-select.md) launched worldwide in June 2026 ([newsroom](https://about.roblox.com/newsroom/2026/06/age-based-roblox-kids-and-select-accounts-now-globally-available), search snippet only).

| Account | Age | Ratings allowed | Chat |
|---|---|---|---|
| Roblox Kids | 5-8 | Minimal, Mild | Off; a linked parent can enable it after an age check |
| Roblox Select | 9-15, plus anyone 9+ not yet age-checked | Up to Moderate | Off until age-checked, then introduced gradually with safeguards |
| Roblox | Age-checked 16+ | All but Restricted (18+ only) | On by default where available |

**To reach under-16s you need:**
1. Verified owner (facial age estimation under 18, government ID at 18+), 2FA and good standing.
2. A Plus or Premium subscription active for 2 consecutive months, **or** a refundable 1,000 Robux per game.
3. A complete questionnaire with a Minimal, Mild or Moderate result.
4. An evaluation: trial with 16+, safety review, and 100 unique plays by highly engaged age-checked players within 60 days.

"Highly engaged" is judged from signals such as account age, play history and spending on Roblox. The page gives no exact cut-off.

**Why it matters commercially:** by the end of Q3 2026, 64% of daily users had completed an age check (75% in the US and UK), and 18+ made up an estimated 29% of age-checked daily users ([Q3 letter](https://www.sec.gov/Archives/edgar/data/0001315098/000162828026068235/ex991-q32026earningsshar.htm) and coverage, search snippets only). A game stuck at 16+ misses most of the audience.

## Content rating
[Content ratings](https://github.com/Roblox/creator-docs/blob/main/content/en-us/production/promotion/content-ratings.md) has the full questionnaire guidance.
- Allow 15 minutes to an hour. Results give a Roblox maturity label and regional IARC ratings.
- Roblox is moving to a new system. Existing Kids and Select games may have ratings pre-filled by reviewers for you to accept or correct.
- Common triggers: realistic blood, close or first-person violence, fear, crude humour, gambling imagery, alcohol.
- Icons and thumbnails must suit everyone regardless of rating.
- Repeated wrong answers can lead to moderation.
- Avoid settings that are mainly private spaces (bedrooms, bathrooms) if under-18s can play. Games set mainly in clubs or bars should be 18+ ([Safety](https://github.com/Roblox/creator-docs/blob/main/content/en-us/safety.md)).

**Design tip:** decide the target label first. List every weapon effect, scare, joke and item against it before making art.

## Paid random items
The [policy](https://github.com/Roblox/creator-docs/blob/main/content/en-us/production/monetization/paid-random-items.md) covers anything random bought with Robux **or with currency bought with Robux**: eggs, crates, spins, rerolls, paid shop refreshes, uncertain upgrades, luck boosts and pity systems. A paid sequence that ends in a "free" random item counts too.

**Checklist**
- [ ] Every outcome and its exact percentage shown before purchase, totalling 100%.
- [ ] Long lists open from a button with a word such as "Details". An (i) icon alone is not enough.
- [ ] Odds update when boosts are active or items are used up. Pity rules shown.
- [ ] Every result has some value to that player. No skins for weapons they lack.
- [ ] `ArePaidRandomItemsRestricted` checked on the server, for each player.
- [ ] If restricted: sell the item directly, show a fixed order, give an earnable route, or remove it.
- [ ] `IsPaidItemTradingAllowed` checked before trading.
- [ ] No random rewards for watching ads.
- [ ] Safe fallback if the policy call fails: treat the player as restricted. (Recommendation.)

Simplest option for a small team: keep random rewards fully free, or sell items directly.

## Other `PolicyService` checks
From the [API reference](https://github.com/Roblox/creator-docs/blob/main/content/en-us/reference/engine/classes/PolicyService.yaml):

| Feature | Field |
|---|---|
| Immersive ads | `AreAdsAllowed` |
| Subscriptions | `IsEligibleToPurchaseSubscription` |
| Physical goods | `IsEligibleToPurchaseCommerceProduct` |
| Player-shared images, video or similar | `IsContentSharingAllowed` |

Use the API, not your own country list. It covers location, age and platform, and Roblox updates it.

## Chat and player text
From the [chat guidelines](https://github.com/Roblox/creator-docs/blob/main/content/en-us/chat/guidelines.md):
- Any back-and-forth in under 60 seconds is chat and must use `TextChatService`. That includes phones, radios and admin messages.
- Signs, pet names and boards must be filtered **and** limited to one edit a minute per player, with no replies.
- Check `CanUserChatAsync` and hide chat buttons that will not work.
- **By May 2027**, preset phrases must use Quick Words, and [platform-integrated chat](https://github.com/Roblox/creator-docs/blob/main/content/en-us/chat/platform-integrated-chat.md) will be required for all games. Your code will no longer be able to read message text, so plan replacements for custom chat windows and chat-parsed commands.

Age checks have been required for chat worldwide since January 2026, with people chatting mainly within similar age groups ([Roblox](https://about.roblox.com/newsroom/2026/01/roblox-age-checks-required-to-chat), search snippet only).

**Design for silent players:** pings, emotes, contextual markers and clear roles. Test co-op with chat switched off.

## Safety operations
- Use `Players:BanAsync()` for bans, and give clear reasons.
- Pre-moderate player creations or limit them to presets.
- Watch abuse reports per 1,000 play hours in Safety > Overview after each social feature.
- Never collect real names, contact details or photos from players. Do not move children to private channels.
- Limit staff permissions, and remove access when people leave.

## Ads and brand content
- Label it, register it and check eligibility for each player. Ad rewards are 13+ only ([ad integrations](https://github.com/Roblox/creator-docs/blob/main/content/en-us/production/promotion/ad-integrations.md)).
- Promoting your own merch can count as advertising too.

## Regional issues
- **Availability:** Roblox may [hide a game in one country](https://github.com/Roblox/creator-docs/blob/main/content/en-us/production/promotion/regional-content-availability.md) without affecting others. Whole-platform blocks have been reported in countries including Russia, Turkey, Iraq, Qatar and Egypt ([Wikipedia](https://en.wikipedia.org/wiki/Censorship_of_Roblox), search snippet only). Status changes; do not build a plan on one market.
- **Loot-box law** (search snippets only, verify locally):
  - Brazil: banned since 17 March 2026 in games aimed at or likely to be used by minors ([overview](https://www.ascjogos.org.br/en/post/brazil-loot-box-ban-eca-digital-kids-games)).
  - Belgium: regulator treated paid loot boxes as illegal gambling in 2018.
  - Australia: M minimum classification since 22 September 2024.
  - Netherlands: sources conflict after a 2022 court ruling.
  - UK: mainly industry principles.
  - General map: [futura.law](https://www.futura.law/media-center/articles/loot-boxes-regulation-2026).
- **Data requests:** you may need to delete a user's data on request. See [Right to be forgotten](https://github.com/Roblox/creator-docs/blob/main/content/en-us/production/publishing/RTBF-and-creators.md).

## Intellectual property
From Roblox's [IP guidelines](https://github.com/Roblox/creator-docs/blob/main/content/en-us/production/publishing/ip-guidelines.md): crediting the owner, not charging, buying a copy or seeing others do it does **not** make use lawful. Repeat infringement can end your account.

| Asset | Safer route |
|---|---|
| Anime, film or game characters | Original designs, or the Licenses Catalog |
| Trending meme characters | Do not assume they are free. Ownership has been litigated |
| Music | Roblox-licensed catalogue, or written permission |
| Toolbox models | Check creator, scripts and obvious copied brands |
| Commissioned art | Written transfer or licence before payment |
| Another game's mechanic | Mechanics are generally less protected than art, names or code, but near-copies also lose Roblox discovery |

**[Licensing through Roblox](https://github.com/Roblox/creator-docs/blob/main/content/en-us/ip-licensing/creators.md):** request a licence in the Licenses Catalog. Rights holders set the share (0-95%), content standards and minimum daily users. The share is taken **after** Roblox's fee: at 10%, a 100-Robux product pays the owner 7 and you 63. Read what happens to the IP content when the licence ends.

**If you get a claim:** do not re-upload. Save evidence, read the notice, remove the content or contact the claimant, and consider a counter notice only if you truly have the right. False statements carry legal risk.

**Protect your own work:** keep dated source files and contracts, and choose a distinctive name. Eligible owners can file through [Rights Manager](https://github.com/Roblox/creator-docs/blob/main/content/en-us/production/publishing/rights-manager.md).

## Common mistakes
- Hiding a loot box in one country by hand instead of using the API.
- Showing rarity names ("Legendary") without percentages.
- Building a co-op game that depends on typed chat.
- Planning a launch video for 10-year-olds while the game is still 16+ only.

## Gaps
- Roblox does not publish which countries return `ArePaidRandomItemsRestricted`.
- A Roblox DevForum clarification on paid random items (reported as May 2026) could not be opened. The current docs page above was used instead.
- The Community Standards page itself was unreachable. Read it before launch: https://about.roblox.com/community-standards

## Sources
Creator docs linked above, opened 2026-12-25; other items as marked.
