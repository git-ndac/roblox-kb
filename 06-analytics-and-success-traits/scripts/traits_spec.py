"""Trait vocabulary. Written BEFORE any game was tagged. id|label|category|definition|yes test|how tagged"""
SPEC = """
persistent_power|Persistent power progress|progression|Gameplay-relevant progress (stats, units, gear, land) carries over between sessions|Leave, rejoin tomorrow: are you stronger or richer in a way that changes play, not just looks?|hand
offline_progress|Offline progress|progression|Something grows or earns while the player is not in the game|Does the game pay or grow anything for time spent logged out?|hand
idle_income|Idle income|progression|Currency accrues in-session without input|Stand still for two minutes: does your main currency rise?|hand
rebirth|Rebirth or prestige|progression|Voluntary reset of progress in exchange for a permanent bonus|Is there a rebirth, prestige or evolve-and-reset step?|hand
number_growth|Constant number growth|progression|One headline number (speed, cash per second, level) climbs during the basic action|Does the main number visibly rise at least every few seconds of normal play?|hand
collection_chase|Collection chase|progression|Filling a tiered-rarity collection is a main goal|Are there 30+ collectables in rarity tiers that players openly chase?|hand
item_variants|Item variants or mutations|progression|The same item can roll sizes, mutations or traits that change its value|Can two copies of one item differ in value because of a rolled modifier?|hand
long_endgame|Long endgame|progression|Reaching the top takes dozens of hours|Would a regular player need roughly 50+ hours to reach the end?|hand
random_rewards|Random rewards|loop|Chance rolls (eggs, crates, spins, spawns) decide what gameplay item or collectable you get|Is a random roll part of the main loop?|hand
short_rounds|Short rounds|loop|Play is cut into matches or rounds under about 15 minutes that then reset|Does a match end and restart for everyone within about 15 minutes?|hand
fail_restart_run|Fail-and-restart run|loop|A run has a start, rising danger and a loss that sends you back|Does dying or failing end a run you must begin again?|hand
pvp|Player versus player|loop|Players directly fight, shoot or raid each other|Can you attack or beat another player directly as a normal activity?|hand
steal_or_loss|Stealing or loss stakes|loop|Another player can take or make you lose something you own|Can another player remove a valuable item or stored currency from you?|hand
coop_need|Co-op need|loop|Success clearly depends on other players helping|Is a solo player at a clear disadvantage against the game's own challenge?|hand
chase_threat|Chase or looming threat|loop|A pursuer, wave or timer forces you to run|Is fleeing from something a core activity?|hand
skill_mastery|Skill mastery|loop|Aim, timing or combos decide outcomes and take practice|Would a skilled new account beat an unskilled veteran?|hand
open_roleplay|Open roleplay|loop|Players make their own goals and stories|Can you play for an hour with no objective and still be playing as intended?|hand
creative_expression|Creative expression|loop|Players design outfits, homes, drawings or builds as a main activity|Is making something that looks a certain way a main activity?|hand
trading|Player trading|social|Built-in item trading between players|Is there an official trade system?|hand
show_off|Visible show-off|social|Others in the server can see what you own or made|Do strangers see your base, pets, car, outfit or rank item without asking?|hand
friend_group_play|Friend-group play|social|The game is built around playing with a chosen group|Does it have parties, team lobbies or private-server features used for its main mode?|hand
server_moments|Server-wide moments|social|Everyone in a server experiences the same timed event|Do weather, bosses, admin events or a shared round hit the whole server at once?|hand
small_server|Small servers (8 or fewer)|social|Maximum server size is 8 or fewer|API maxPlayers <= 8|rule
one_line_premise|One-line premise|onboarding|The title alone tells a stranger what they will do|Read only the title: can you state the main action?|hand
fast_first_reward|First reward under a minute|onboarding|A new player gets a tangible reward or win moment within about 60 seconds|From spawn to first item, cash or kill: 60 seconds or less for a typical new player?|hand
one_input_core|One-input core action|onboarding|The core action needs only moving or one button|Can the core loop be done with movement plus a single tap?|hand
clip_moments|Clip-friendly moments|virality|Play regularly produces short, surprising, watchable moments|Would a 15-second unedited clip make sense and amuse someone who has never played?|hand
trend_theme|Meme or trend theme|virality|Built around a meme or outside craze current at release|Is the theme a meme or craze that was peaking when the game launched?|hand
borrowed_ip|Borrowed or licensed IP feel|virality|Uses or closely evokes a known outside franchise|Would a fan recognise characters or powers from a specific outside franchise?|hand
follow_on|Follow-on formula|virality|Premise closely follows a Roblox hit from the previous 24 months, or is its sequel|Can you name the earlier Roblox hit it is built on?|hand
horror_tension|Horror or tension|virality|Fear or dread is a main emotion|Is scaring the player a design goal?|hand
live_seasonal_event|Seasonal event live at snapshot|liveops|The title or description advertised a winter or Christmas event at the December 2026 snapshot|Title or description matches the seasonal keyword rule|rule
limited_items|Limited-time items|liveops|Items or passes that are only obtainable for a period|Are there items that can no longer be obtained, or a countdown on current ones?|hand
redeem_codes|Redeem codes|liveops|The game's own description mentions codes|Description matches the word code or codes|rule
season_pass|Season or battle pass|monetization|A tiered, time-boxed reward track with a paid lane|Is there a season, battle or event pass?|hand
paid_power|Paid power or multipliers|monetization|Sells luck, speed, income or stronger gear|Does any pass or product make you progress faster or hit harder?|hand
cosmetic_led|Cosmetic-led monetization|monetization|Most paid items change looks, emotes or sounds|Are more than half of the listed paid items non-power?|hand
paid_disruption|Paid disruption|monetization|Sells admin commands or gear used on other players|Can you pay to mess with others in the server?|hand
"""
FIELDS = ["trait_id","label","category","definition","yes_test","tagging"]
TRAITS = [dict(zip(FIELDS, l.split("|"))) for l in SPEC.strip().splitlines()]
assert all(len(t) == 6 for t in TRAITS)
