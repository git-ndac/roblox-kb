# Ads, social video, creators and community

**Checked 2026-12-25.** Not legal advice.

## Key takeaways
- Use ads to buy **information and steady traffic**, not ranking. Players from ads are excluded from Recommended For You signals.
- Compare cost per play with what a player is worth to you. At $0.0073 per play you need about **2 Robux net** per play to break even.
- Make one share link per channel. Judge channels by D7 retention and revenue, not views.
- Discord and other social links are allowed only on the game's page, never inside the game, and only age-checked 16+ users can see them.
- In-platform tools reach players that Discord cannot: events, update announcements, notifications, invites, Roblox communities.

## Paid ads with Ads Manager
All from the [Ads Manager docs](https://github.com/Roblox/creator-docs/blob/main/content/en-us/production/promotion/ads-manager.md) unless marked.

**To start:** age 13+ with a verified email. Card payment needs 18+. Robux can be converted to ad credits, which cannot be reversed, and Robux earned at the higher 18+ rate converts **first**. Check the preview before you confirm. Moderation aims for 24 hours.

| Goal | Use it to | Watch out for |
|---|---|---|
| All plays | Reach widely, compare thumbnails | Cheapest traffic, not the most committed |
| Only longer plays (beta) | Playtest with people likely to stay | Mostly opted-in 18+ players, higher cost, does not count towards Kids and Select |
| Earnings | Find likely spenders, tracked by ROAS | Only for eligible games with a developed economy |
| Roblox Kids and Select | Reach the highly engaged player threshold | Costs more per play; stops when you reach it |

Goal, audience and budget type are fixed after publishing. The Recent and Lapsed audiences need 10,000 and 20,000 players. Narrow targeting reaches only people eligible for personalized ads.

### A small first campaign (suggested method)
1. Wait until onboarding works on a phone and the game is stable.
2. Set an amount you can afford to lose. Choose All plays and a daily budget.
3. Upload 5-10 different thumbnail ideas.
4. Leave it for the first 24 hours, which Roblox calls "Learning". Reporting can lag up to 48 hours.
5. Compare cost per play, average session time and earnings. Pause weak thumbnails.
6. Change one thing in the game, then run a second equal campaign.
7. Scale only if players stay and value exceeds cost, or if you are knowingly paying for test data.

### Is it worth it?
`break-even net Robux per play = cost per play / 0.0038`

| Cost per play | Net Robux needed | Gross player spend needed |
|---|---|---|
| $0.0073 | 1.9 | 2.7 |
| $0.02 | 5.3 | 7.5 |
| $0.05 | 13.2 | 18.8 |

Own arithmetic. $0.0073 was Roblox's published benchmark for the old "Plays" goal on 11 November 2025 ([DevForum](https://devforum.roblox.com/t/ads-manager-updates-home-search-combined-new-benchmarks-and-sunsetting-the-classic-flow/4084863)). It is over a year old, so use your own cost. A new player's plays and earnings are credited to the ad for 30 days, so do not judge revenue on day two.

Roblox claims games running ads see 150% more impressions, 24% more plays and 16% more playtime ([Advertise](https://github.com/Roblox/creator-docs/blob/main/content/en-us/production/promotion/advertise.md)). Read that as marketing: no method is given.

## Organic short video
Little independent data exists here. The following is Community-level practice.

**Clip structure:** the surprising moment in the first second or two, then what the player did, then the result. Show real gameplay with the title readable. End on something the viewer wants to try.

**Eight clip ideas to start with:** a funny failure; a rare result; before and after; two friends disagreeing; a secret; a developer reacting to a bug; a teaser vote; a challenge with a clear rule.

**Routine:**
1. Record 30 minutes of play each week. Cut 5 clips.
2. Post natively to each platform, with a [share link](https://github.com/Roblox/creator-docs/blob/main/content/en-us/production/promotion/share-links.md) unique to that channel where links are possible.
3. After two weeks compare users with plays, 7-day playtime, D7 and 30-day revenue per link.
4. Repeat the two best formats and drop the rest.
5. Build a **moment** into the game that films well: visible rarity, physics chaos, a big reveal.

Share links also support Creator Rewards: 35% of a new or returning user's first $100 spent, under conditions ([details](monetization-options-and-payouts.md)).

## Working with creators
- Check fit first: audience age, usual genres, recent views, comment quality, and whether past sponsored games kept players.
- Smaller creators who genuinely like the genre are a safer first test than one expensive video (Community opinion).
- Quoted prices vary widely. One vendor blog cites about $150-$600 for an integration with a creator of 50K-150K followers and $500-$2,500 for mid-tier (200K-500K) creators, taken from DevForum discussions ([RoWatcher](https://rowatcher.com/news/what-roblox-influencer-deals-actually-cost-after-platform-fees)). It sells an analytics tool; use the figures only as a sense of range.
- Agree in writing: deliverables, date, usage rights, link, disclosure wording, payment terms and what happens if the update slips.
- **Disclose paid promotion.** Rules vary by country and platform. If a creator is a minor, involve a parent or guardian.
- Coordinate a creator code or spawn-in reward through share-link launch data.
- Prepare servers, support and onboarding for the spike. Retention often dips after a large influx, and Roblox calls that [typical and temporary](https://github.com/Roblox/creator-docs/blob/main/content/en-us/production/analytics/retention.md).

## Community and re-engagement

| Tool | Reach and limits |
|---|---|
| [Social links](https://github.com/Roblox/creator-docs/blob/main/content/en-us/production/promotion/social-media-links.md) | Up to 3. You must be age-checked 16+ to add them, and so must viewers. In game, say "links on our game's page"; never show a URL or invite code. |
| [Events and updates](https://github.com/Roblox/creator-docs/blob/main/content/en-us/production/promotion/experience-events.md) | Up to 10 current or upcoming events. Players opt in to a start notification. |
| [Notifications](https://github.com/Roblox/creator-docs/blob/main/content/en-us/production/promotion/experience-notifications.md) | Opted-in 13+ users. One per user per day per game. Game needs 100+ visits. Must be personal and actionable, not an advert. |
| [Invite prompts](https://github.com/Roblox/creator-docs/blob/main/content/en-us/production/promotion/invite-prompts.md) | Ask after a shared win, not at spawn. |
| [Friend referrals](https://github.com/Roblox/creator-docs/blob/main/content/en-us/production/promotion/referral-system.md) | Reward both sides. Do not encourage alt accounts. |
| Roblox community (group) | Works for ages that cannot see Discord. Also handles roles and payouts. |

**Good notification:** "You're 2 races away from completing the weekly challenge!" **Bad:** "New cars just dropped!" Both are Roblox's own examples.

Community basics (judgement):
- Before launch, set rules, a moderator rota, a report channel and a bug format.
- Post a short weekly note: what changed, what is next, what you heard.
- Ask about problems, not features: "Where did you get bored?"
- Never move under-16 players to private off-platform chat. Keep staff contact public, and do not DM minors.

## Common mistakes
- Running a big campaign before fixing the first three minutes.
- Measuring a creator deal by views.
- Promising free Robux. It breaks trust, limits exposure and invites moderation.
- Putting a Discord code on an in-game sign.

## Gaps
No independent 2026 data was found linking TikTok or Shorts views to Roblox plays. Run your own small tests.

## Sources
Creator docs linked above, opened 2026-12-25. Also [Acquisition analytics](https://github.com/Roblox/creator-docs/blob/main/content/en-us/production/analytics/acquisition.md).
