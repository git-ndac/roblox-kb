# Genre map

## Key takeaways
- Pick a genre by **what makes tomorrow's session different**: other players, randomness, long progression, or your updates. If the answer is only "my updates", a solo developer will struggle.
- Cheap to code does not mean cheap to run. RPGs, tower defense and pet games need a constant supply of new content.
- Genres blend. Most breakouts put one new verb into a loop players already know, such as tycoon plus stealing.
- Genre is not a ranking factor. Roblox says its algorithm learns from player behaviour, and changing your tag does not change the signals ([Discovery FAQ, Official](https://github.com/Roblox/creator-docs/blob/main/content/en-us/discovery-faq.md)).

Unlinked loop, session and difficulty notes are the author's judgement. "Difficulty" means for one person using AI help with code. Measured numbers are in [genre-data-2026.md](genre-data-2026.md).

## At a glance
| Genre | What renews play | Build | Run | Solo fit |
|---|---|---|---|---|
| Incremental / idle | Bigger numbers, resets | Low | Medium | Good to build, very crowded |
| Tycoon | Finishing the base | Low-medium | Medium | Good |
| Simulator (collect and hatch) | Rarity, zones, events | Medium | **High** | Weak |
| Obby | Skill, next stage | Low | Low-medium | Good first project |
| Survival, co-op run | Randomness, friends | Medium | Medium | **Strong** |
| Horror, anomaly | Fear, surprise | Medium | Medium-high | Good if small |
| Physics sandbox | Emergent chaos | Medium | Low-medium | **Strong** |
| Party / round-based | Other players | Medium | Medium | Hard to fill servers |
| Roleplay / social | Other players | Medium-high | High | Weak |
| PvP / shooter | Mastery, rivals | High | High | Weak |
| Tower defense | New units, harder maps | High | **Very high** | Weak |
| Anime / action RPG | Long progression, bosses | **Very high** | **Very high** | Avoid |

## Incremental and idle
- **Loop:** simple action, number rises, buy an upgrade, reset for a permanent multiplier. Roblox defines it as "simple repetitive actions to increase a counter" ([genre list, Official](https://github.com/Roblox/creator-docs/blob/main/content/en-us/production/publishing/experience-genres.md)).
- **Session:** 5-15 active minutes, or long idle stays. Offline earnings bring people back.
- **Hooks:** instant feedback, a visible next goal, rare drops, leaderboards.
- **Examples:** +1 Speed Keyboard Escape, Sol's RNG.
- **Fails when:** the first upgrade is slow, the curve hits a wall, or the theme is a reskin.
- **Solo note:** balance can be simulated in code. Standing out is the hard part.

## Tycoon
- **Loop:** droppers make cash, cash builds the next part, the new part makes more cash. Roblox's docs note the cycle continues "until there are no more additions left to build" ([Design for Roblox, Official](https://github.com/Roblox/creator-docs/blob/main/content/en-us/production/game-design/design-for-roblox.md)). That is the genre's built-in ending.
- **Session:** 15-40 minutes, often a one-time playthrough.
- **Hooks:** watching your place grow, showing it to others.
- **Examples:** Restaurant Tycoon 3, War Tycoon. Steal a Brainrot adds theft to the formula.
- **Fails when:** waiting replaces playing, or there is no reason to return once built.
- **Solo note:** add a resettable layer, player interaction or a management decision.

## Simulator (collect, hatch, unlock)
- **Loop:** gather, sell, upgrade, hatch pets, open a new zone.
- **Session:** 15-45 minutes, spiking during updates.
- **Hooks:** rarity, collections, trading, limited events.
- **Examples:** Pet Simulator 99, Bee Swarm Simulator, Fish It!
- **Fails when:** content runs out or trading breaks through duplication bugs.
- **Solo note:** every zone needs art, pets and balance. Trading adds security and moderation work.

## Obby and platformer
- **Loop:** attempt, fail, retry from a checkpoint, reach the next stage.
- **Session:** 5-20 minutes. Tower obbies without checkpoints create "one more try".
- **Hooks:** near misses, visible progress, racing friends. Teamwork obbies force players to invite someone.
- **Examples:** Tower of Hell, Barry's Prison Run. New in late 2026: Dont Splash, with about 29,700 players on 18 Nov at 32 days old ([dataset C](https://github.com/tadjim339-links/roblox-new-games-snapshot)).
- **Fails when:** difficulty jumps early. One developer reported about 5% day-1 retention after players quit at level 3, and had not playtested before buying ads ([Mandeep Bhutani](https://mandeepbhutani.com/blog/roblox_lessons)).
- **Solo note:** the best learning project. A twist in movement matters more than stage count.

## Survival and co-op runs
- **Loop:** gather or scavenge, prepare, survive a threat, push further, die or win, spend permanent rewards, go again.
- **Session:** 15-45 minutes per run, so losing a long run has to feel fair.
- **Hooks:** friends, tension, distance or day records, classes, random layouts. Roblox's own ad playbook calls "losing everything: their streak, their run" the genre's main fear ([Survival playbook, Official](https://github.com/Roblox/creator-docs/blob/main/content/en-us/production/promotion/rewarded-video-playbooks/survival.md)).
- **Examples:** 99 Nights in the Forest, Dead Rails, Natural Disaster Survival (2008, still about 11,000 players on 15 Nov 2026).
- **Fails when:** it is dull alone, the early minutes are empty, or one strategy always wins.
- **Solo note:** randomness reuses your art. Multiplayer states and reconnecting need real testing.

## Horror and anomaly games
- **Loop:** explore or do a job, spot the danger, react correctly, survive.
- **Session:** 10-30 minutes per run or chapter.
- **Hooks:** fear shared with friends, video reactions, learning each monster's rule.
- **Examples:** DOORS, Piggy, Scary Shawarma Kiosk (job plus "spot what's wrong").
- **Fails when:** scares are memorised, deaths feel random, or a chapter is played once.
- **Solo note:** darkness hides simple art, but sound and animation carry the fear. Story chapters are costly. Rule-based anomalies are cheap to add. Stronger fear or blood raises the content rating and shrinks the audience ([content ratings, Official](https://github.com/Roblox/creator-docs/blob/main/content/en-us/production/promotion/content-ratings.md)).

## Physics sandbox and toys
- **Loop:** build, throw or crash something, laugh at the result, try a sillier version.
- **Session:** 5-20 minutes, stretched by goals or friends.
- **Hooks:** no two attempts match, and clips explain themselves.
- **Examples:** Hyper Realistic Ragdoll, Fling Things and People, Crazy Pilots, Cat Battles.
- **Fails when:** the novelty fades without goals, physics lags on phones, or gore draws moderation.
- **Solo note:** the engine creates the variety, so little content goes far.

## Party and round-based
- **Loop:** lobby, short round, result, reward, next round.
- **Session:** 2-6 minute rounds, stackable.
- **Hooks:** instant restart, hidden roles, voting, bragging.
- **Examples:** Murder Mystery 2, Dress to Impress (rounds plus dress-up), Huss Valley (tag).
- **Fails when:** a server has too few people. This is the main trap for a new game.
- **Solo note:** design for 2-4 players or add bots.

## Roleplay and social
- **Loop:** choose a role, get props (house, car, outfit), make up scenes with others. Roblox credits Brookhaven's staying power to tools that let players become each other's content ([Design for Roblox, Official](https://github.com/Roblox/creator-docs/blob/main/content/en-us/production/game-design/design-for-roblox.md)).
- **Session:** long and open-ended.
- **Hooks:** identity, friends, showing off.
- **Examples:** Brookhaven, Berry Avenue, Adopt Me!
- **Fails when:** the server is empty or the props are bland.
- **Solo note:** needs many assets and a crowd, and incumbents are entrenched. Since 7 January 2026, players must pass an age check to chat, and can chat only with their own and adjacent age groups ([Roblox](https://about.roblox.com/newsroom/2026/01/roblox-age-checks-required-to-chat)). Use emotes, props and preset phrases rather than relying on text.

## PvP, fighting and shooters
- **Loop:** match, fight, learn, unlock, rematch.
- **Session:** 3-10 minute matches.
- **Hooks:** mastery, rank, skins, clips.
- **Examples:** RIVALS, The Strongest Battlegrounds, Blade Ball. Sports hits such as Volleyball Legends behave the same way.
- **Fails when:** hits feel laggy, cheaters arrive, beginners get crushed or queues are empty.
- **Solo note:** networking, anti-cheat, balance and phone controls all have to be good at once. One-verb duels are the realistic small version.

## Tower defense
- **Loop:** place units, survive waves, earn currency, get better units, beat harder maps.
- **Session:** 10-30 minutes per match.
- **Hooks:** unit rarity, team roles, strategy.
- **Examples:** Tower Defense Simulator, Toilet Tower Defense, Anime Adventures.
- **Fails when:** new units make old ones useless, or matches drag on.
- **Solo note:** each unit needs a model, animation, effects and balance. A no-collection roguelike version is the smaller option.

## Anime and action RPG
- **Loop:** quest, fight, level up, get a new ability, sail to the next area, beat a boss, trade.
- **Session:** 30-90 minutes over months.
- **Hooks:** power fantasy, rare abilities, PvP, big updates.
- **Examples:** Blox Fruits, King Legacy.
- **Fails when:** players finish content faster than the team makes it, or a rights holder objects. Blox Fruits itself dropped the name "Blox Piece" ([RoWatcher](https://rowatcher.com/news/the-blox-fruits-timeline-from-2019-launch-to-60-billion-visits-in-2026)).
- **Solo note:** not a first project.

## Rules that hold across genres
From Roblox's [design guidance](https://github.com/Roblox/creator-docs/blob/main/content/en-us/production/game-design/design-for-roblox.md) (Official):
- Get players to the fun quickly. Long tutorials lose them.
- Follow your genre's normal controls and layout, so there is less to explain.
- Single-player games find it harder to build and keep an audience on Roblox.
- Most play is on mobile, so design for phones first.
- Players hop between games ("tourists"). Some convert to regulars ("locals").

## Sources
Opened: the Roblox creator-docs pages linked above, and datasets described in [genre-data-2026.md](genre-data-2026.md). Every linked source was rechecked on 27 Dec 2026; outcomes are in `scripts/claim-audit-2026-12.csv`.
