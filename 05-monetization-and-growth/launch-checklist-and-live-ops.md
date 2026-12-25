# Launch checklist and live ops

**Checked 2026-12-25.** Steps marked **[R]** are Roblox requirements; the rest is recommended practice.

## Key takeaways
- A new game first reaches **age-checked 16+ players and trusted friends only**. Reaching under-16s needs verification, a fee or subscription, and an evaluation. Build that delay into your plan.
- Launch small, fix the first session, then promote.
- Roblox calls weekly updates ideal and monthly the minimum, but other Roblox pages describe two weeks to a month as common. Pick what you can sustain.
- Ship behind configs so you can switch things off without a new publish.
- Protect the team. A reliable fortnight beats a heroic week followed by silence.

## Launch checklist

### 6-4 weeks before: foundations
- [ ] Owner account: age check, 2FA, verified email, correct tax country. Under 18s use facial age estimation and adults use government ID to reach all ages. **[R]**
- [ ] Decide on personal or group ownership. Write down revenue splits and who controls the account.
- [ ] Choose R15-only if you want the [18+ rate](monetization-options-and-payouts.md).
- [ ] IP check: names, characters, music, fonts, toolbox assets ([policy](policy-and-safety.md)).
- [ ] If you do not already have 2+ months of Plus or Premium, budget **1,000 Robux** (refundable, with conditions) to reach all ages. **[R]**
- [ ] Onboarding and shop funnels logging. Crash alerts ready (they need 100+ DAU).
- [ ] Playtest on a low-end phone, tablet, PC and controller.

### 3-2 weeks before: closed test
- [ ] Invite up to 10 early testers, or use Playtest access ([publishing guide](https://github.com/Roblox/creator-docs/blob/main/content/en-us/production/publishing/publish-games-and-places.md)).
- [ ] Watch at least five new players silently. Fix the first place each one stalls.
- [ ] Data saving tested: rejoin, server shutdown, two devices, failed save.
- [ ] Every purchase tested: success, cancel, rejoin mid-purchase, duplicate receipt.
- [ ] Prices shown at runtime. Dynamic Price Check passed.
- [ ] `PolicyService` checks in place for random items, trading, ads and subscriptions. **[R] where used**
- [ ] All chat goes through `TextChatService`; editable text filtered and rate-limited. **[R]**

### 1 week before: store page
- [ ] 2-5 accurate custom thumbnails, 512x512 icon, short gameplay video.
- [ ] Clear name, first-sentence description, correct genre.
- [ ] Answer the age-restricted content question **[R]**. Complete the full questionnaire for Kids, Select or precise ratings.
- [ ] Share link for each channel. Event page created.
- [ ] First two updates already built.
- [ ] Support channel, rules, moderators and ban tools ready.
- [ ] Rollback plan: last good version noted, risky features behind configs.

### Soft launch: days 1-7
- [ ] Release to 16+. Do not promote widely yet.
- [ ] Optional small ad campaign for playtest traffic.
- [ ] Daily: crashes, first 3 minutes, funnel, D1, reports.
- [ ] Fix only blockers and the largest drop-off. Avoid adding features.
- [ ] Track progress to Kids and Select in Publish Settings > Manage Audience. The documented bar is **100 unique plays by highly engaged, age-checked players within 60 days**.

### Go or no-go for wider launch
| Check | Go | Hold |
|---|---|---|
| Data loss or purchase bugs | None known | Any |
| Crashes | Stable and in line with your benchmark | Rising |
| D1 and session time | Near or above the similar-games median | Well below |
| First-session funnel | No single large unexplained drop | One step loses many players |
| Audience access | Eligible for the ages you are marketing to | Still 16+ only |

Need a fixed date? The **expedited review** costs a refundable 50,000 Robux, with a 48-hour review that restarts if you must resubmit. Refund depends on standing and other conditions.

### Wider launch day
- [ ] Publish several hours before promotion. Test the live build with a fresh account.
- [ ] One person watches data, one watches players, one can roll back.
- [ ] Creators and posts go out after the live check.
- [ ] No unrelated changes for 24 hours.
- [ ] Log everything with times, to explain the charts later.

### Days 8-30
- [ ] Review D7 on day 8 and D30 on day 31.
- [ ] Ship the two prepared updates.
- [ ] Decide: grow, fix or stop. Agree the criteria before you see the data.

## Live ops

### Choosing a cadence
Roblox's guidance is not fully consistent:
- [Monetization](https://github.com/Roblox/creator-docs/blob/main/content/en-us/production/monetization/index.md): weekly ideal, monthly bare minimum.
- [Content updates](https://github.com/Roblox/creator-docs/blob/main/content/en-us/production/game-design/content-updates.md): many games ship content every two weeks to a month, with under three weeks of effort each.
- [Retention](https://github.com/Roblox/creator-docs/blob/main/content/en-us/production/analytics/retention.md): smaller updates every 2-4 weeks, bigger ones every 2-3 months.

| Team | Suggested rhythm (judgement) |
|---|---|
| Solo, part-time | Small update every 2-4 weeks, one bigger piece each quarter |
| 2-4 people | Every 1-2 weeks, bigger piece every 6-8 weeks |
| Full-time team | Weekly content, major system every 2-3 months |

Saturday is usually Roblox's [weekly traffic peak](https://github.com/Roblox/creator-docs/blob/main/content/en-us/discovery.md). Ship before it with time to fix problems, not minutes before your team goes offline.

### Four kinds of update
From [LiveOps essentials](https://github.com/Roblox/creator-docs/blob/main/content/en-us/production/game-design/liveops-essentials.md): **content** (new pets, maps, quests on existing systems), **major systems**, **quality of life**, and **bug fixes**. Keep content art-led so programmers can work on the next system.

### An 8-week template
| Week | Ship | Goal |
|---|---|---|
| 1 | Fixes from last cycle, small content drop | Trust |
| 2 | Themed event, part 1 | Returning players |
| 3 | Event, part 2 with a shared goal | Co-play |
| 4 | Quality of life, data review | D1 |
| 5 | Content drop at the end of progression | D7 / D30 |
| 6 | Small experiment on shop or onboarding | One metric |
| 7 | Test the major system with a small group | Risk |
| 8 | Major system, new thumbnails, creators | New and lapsed players |

### Plan every event on one page
1. Goal metric, and what "worked" means.
2. Core-loop action players repeat.
3. Reward, and its effect on the economy.
4. Start, end and catch-up path for late joiners.
5. Real end date. If items will return, say so.
6. Announcement: event page, in-game sign, share link, thumbnail.
7. Off switch and owner.
8. Afterwards: compare with a matching non-event period.

Let players **earn** new content over time. Content finished in one sitting creates pressure to ship faster.

### When an update goes wrong
1. Turn off the feature with its [config](https://github.com/Roblox/creator-docs/blob/main/content/en-us/production/configs.md), or roll back.
2. Say what happened, in one plain message.
3. Protect data before restoring items.
4. Compensate fairly, without breaking the economy.
5. Add a test or an alert so it does not repeat.

## Common mistakes
- Spending the whole budget on launch day.
- Announcing dates before the build is stable.
- Stacking limited-time events until players burn out.
- Measuring an event only during the event, not the two weeks after.

## Gaps
Roblox's pages disagree on the publishing-fee refund. The [Kids and Select page](https://github.com/Roblox/creator-docs/blob/main/content/en-us/production/publishing/kids-and-select.md) says it is automatic 90 days after eligibility or payment. The [publishing guide](https://github.com/Roblox/creator-docs/blob/main/content/en-us/production/publishing/publish-games-and-places.md) says it follows 25 highly engaged players for 60 days without moderation. Check the wording at payment.

## Sources
Creator docs linked above, opened 2026-12-25. Also [LiveOps planning](https://github.com/Roblox/creator-docs/blob/main/content/en-us/production/game-design/liveops-planning.md).
