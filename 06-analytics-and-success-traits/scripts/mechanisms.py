"""Reasoned or sourced claims: source|target|sign|confidence|evidence. Written by hand; NOT computed from the dataset.
confidence: high = official statement or measured; medium = official guidance plus reasoning, or several examples; low = design reasoning only."""
OUTCOMES = """
out_click|Click-through (play-through rate)|People who see the tile choose to play
out_first_session|Surviving the first minutes (low bounce)|New players stay past the first 60 to 180 seconds
out_return|Return visits (play days)|Players come back on later days
out_session|Session length (playtime)|Minutes per player per day, capped at 60 per game in Roblox's ranking signal
out_coplay|Co-play and invites|Players return with friends through joins, invites or private servers
out_virality|Virality off platform|Clips, streams and word of mouth bring players in
out_monetization|Monetization|Spend days and Robux per user
out_recommend|Home recommendations|Impressions from Recommended for You
out_longevity|Longevity|Still sizeable a year or more after release
"""
DISC = "Roblox discovery docs, read 2026-12-24 repo state: https://create.roblox.com/docs/discovery"
RET = "Roblox retention docs: https://create.roblox.com/docs/production/analytics/retention"
VIR = "Roblox Data Science abstract, arXiv 2611.18945 (search summary of abstract only): https://arxiv.org/abs/2611.18945"
R = "Design reasoning; not tested here"
MECH = f"""
out_click|out_recommend|+|high|Play-through rate is listed among the most important ranking signals. {DISC}
out_first_session|out_recommend|+|high|First play bounce rate is a listed negative signal. {DISC}
out_return|out_recommend|+|high|Play days per user (day 1, 2-7, 8-28) is among the most important signals. {DISC}
out_session|out_recommend|+|high|Playtime per user is among the most important signals, capped at 60 minutes per user per game per day. {DISC}
out_coplay|out_recommend|+|high|Intentional co-play days per user is a listed signal. {DISC}
out_monetization|out_recommend|+|high|Spend days and Robux per user are listed signals. {DISC}
out_recommend|out_longevity|+|medium|Docs say the system aims to promote games with strong long-term retention. {DISC}
out_return|out_longevity|+|medium|Follows from the definition: a game lasts only if players return or are replaced
out_virality|out_click|+|low|A title already seen in clips is easier to recognise. {R}
out_virality|out_recommend|0|medium|Docs say behaviour of users from social media, ads or search is not counted in the ranking stage, so virality can open the door but not hold it. {DISC}
out_coplay|out_return|+|medium|Player interaction behaviours mediated about 46% of later engagement within a viral game. {VIR}
fast_first_reward|out_first_session|+|medium|Docs advise reaching the fun quickly and giving a joyful moment after the first loop. {RET}
one_input_core|out_first_session|+|low|Nothing to learn before the first win, and it suits phones. {R}
one_line_premise|out_click|+|low|A tile gives about a second to explain itself. {R}
trend_theme|out_click|+|low|Recognition raises clicks while the trend is live. {R}
trend_theme|out_longevity|-|low|Interest falls with the meme. {R}
follow_on|out_longevity|-|low|The audience moves to the next variant. {R}
follow_on|out_click|+|low|Players already know the loop. {R}
borrowed_ip|out_click|+|low|Fans recognise characters. Unlicensed use carries takedown risk. {R}
clip_moments|out_virality|+|low|A moment must make sense in seconds to be shared. {R}
horror_tension|clip_moments|+|low|Scares produce visible reactions. {R}
steal_or_loss|clip_moments|+|low|A theft has a victim, a chase and a result. {R}
chase_threat|clip_moments|+|low|Near misses read without context. {R}
steal_or_loss|out_return|+|low|Fear of losing things and wish for revenge give a reason to return, though loss can also drive people out. {R}
offline_progress|out_return|+|low|Something is waiting at the next login. {R}
offline_progress|idle_income|+|low|Same economy, extended past logout. {R}
idle_income|out_session|+|medium|Idle and AFK-friendly games show long implied sessions, but that includes AFK and bot time. https://github.com/BoBlaire/roblox-ccu-tracker
idle_income|steal_or_loss|+|low|Income-producing items on show are worth stealing. {R}
show_off|steal_or_loss|+|low|Players must see a target to steal it. {R}
show_off|out_monetization|+|low|Status only sells when others can see it. {R}
random_rewards|collection_chase|+|low|Odds create rarity tiers and rarity makes a set worth filling. {R}
item_variants|collection_chase|+|low|Variants multiply the same content into many targets. {R}
item_variants|trading|+|low|Unique rolls give players something to price. {R}
collection_chase|trading|+|low|Duplicates and gaps create the need to trade. {R}
trading|out_return|+|low|Markets give reasons to check in, and also attract scams, alts and bots. {R}
trading|out_longevity|+|low|Items hold value socially after the content is finished. {R}
collection_chase|out_return|+|low|A visible gap is a goal for tomorrow. {R}
long_endgame|out_return|+|low|There is always a next goal. {R}
rebirth|number_growth|+|low|A reset restores the fast early curve. {R}
rebirth|long_endgame|+|low|Stretches the same content over many passes. {R}
number_growth|out_first_session|+|low|Progress is visible from the first step. {R}
random_rewards|out_monetization|+|low|Luck and rerolls are easy to sell; check current rules on paid random items first. {R}
paid_power|out_monetization|+|low|Direct demand for faster progress. {R}
paid_disruption|out_monetization|+|low|High-priced novelty; Steal a Brainrot lists Admin Commands at 7,999 Robux. https://github.com/Sirrseals03/roblox-trend-tracker
paid_disruption|clip_moments|+|low|Admin chaos is watchable. {R}
season_pass|out_return|+|medium|A tiered track gives daily tasks. Season pass guidance: https://create.roblox.com/docs/production/game-design/season-pass-design
season_pass|out_monetization|+|medium|Adds repeat spend days. https://create.roblox.com/docs/production/game-design/season-pass-design
limited_items|season_pass|+|low|Time-boxed items are what the track gives out. {R}
limited_items|trading|+|low|Retired items become the currency of the trade market. {R}
live_seasonal_event|out_return|+|medium|Content updates are official advice for bringing players back. https://create.roblox.com/docs/production/game-design/content-updates
server_moments|out_session|+|low|People wait for the next event. {R}
server_moments|out_coplay|+|low|Shared moments are worth calling friends for. {R}
coop_need|friend_group_play|+|low|Needing help is a reason to bring people. {R}
coop_need|out_coplay|+|medium|A mechanic that needs others makes the invite part of play; co-play days are a ranking signal. {DISC}
friend_group_play|out_coplay|+|medium|Parties, private servers and invites are what the co-play signal counts. {DISC}
fail_restart_run|friend_group_play|+|low|Runs give a group a clear start and end. {R}
fail_restart_run|out_session|+|low|One more try. {R}
pvp|skill_mastery|+|low|Human opponents keep raising the bar. {R}
skill_mastery|out_longevity|+|low|Practice does not run out like content does. {R}
skill_mastery|out_first_session|-|low|New players lose to veterans early. {R}
short_rounds|out_first_session|+|low|A bad start ends within minutes. {R}
short_rounds|skill_mastery|+|low|Many tries mean fast practice. {R}
open_roleplay|out_coplay|+|low|Other people are the content. {R}
open_roleplay|out_longevity|+|low|No content end point. {R}
creative_expression|show_off|+|low|Making something needs an audience. {R}
creative_expression|out_monetization|+|low|Outfits, furniture and sets are the product. {R}
cosmetic_led|out_monetization|+|low|Sells without unbalancing play, if others can see it. {R}
small_server|steal_or_loss|+|low|Few enough bases that every neighbour matters. {R}
small_server|show_off|+|low|Everyone's plot fits in view. {R}
redeem_codes|out_virality|+|low|Codes bring players to social pages for the next one. {R}
"""
