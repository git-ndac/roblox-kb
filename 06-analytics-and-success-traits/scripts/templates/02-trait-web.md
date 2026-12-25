# The trait web

## Key takeaways
- Traits travel in **five clusters**. Each cluster contains lasting hits and faded games, so a cluster is a genre recipe and not a success formula.
- The most connected traits are persistent power, number growth and collection chase. They are the plumbing of Roblox simulators.
- **Clear premise, fast first reward, clips, limited items and paid power are common in both groups.** Expect to need them, and do not expect them to be enough.
- The most useful openings are rare pairs, such as skill plus one-button controls. They are untested, not proven.

The graph is in [data/trait_graph.json](data/trait_graph.json): [[len(G['nodes'])]] nodes, [[R['edges']['co_occurrence']]] computed links and [[R['edges']['mechanism']]] reasoned links.

## Two kinds of link
| Link | Meaning | Trust |
|---|---|---|
| **Co-occurrence** | The traits appear together more than chance would suggest in our [[len(g)]] games | Computed, but depends on our tags |
| **Mechanism** | A claim about why one thing helps another | Written by hand. Each has a source or says it is design reasoning |

Only [[sum(e['type']=='mechanism' and e['confidence']=='high' for e in G['edges'])]] mechanism links are high confidence. All of them come from Roblox's [discovery docs](https://create.roblox.com/docs/discovery), which name the signals behind Home recommendations.

## The strongest co-occurrences
Weight runs from 0 (unrelated) to 1 (always together).

| Pair | Weight | Games with both | Of those, successful |
|---|---|---|---|
[[edges(12)]]

## The five clusters
We read these groupings off the links by eye. A game counts as a member if it has at least three quarters of the cluster's traits. Games can be in more than one.

### 1. Collection economy: [[clust('collection_economy')]] successful
Persistent power, collection chase, random rewards, item variants, trading, long endgame, limited items.
- **How it holds together:** random odds create rarity, rarity makes a set worth filling, variants multiply the set, and gaps and duplicates create trades.
- **Lasting:** [[names('collection_economy','successful')]].
- **Faded or smaller:** [[names('collection_economy','comparison')]].
- **Solo cost:** high. It needs constant new items and an economy that resists duplication and scams.

### 2. Idle plot: [[clust('idle_plot')]] successful
Idle income, offline progress, rebirth, number growth, one-input core, small servers.
- **How it holds together:** income runs by itself, so the player's job is to choose upgrades. Small servers put every rival's base in view.
- **Lasting:** [[names('idle_plot','successful')]].
- **Faded or smaller:** [[names('idle_plot','comparison')]].
- **Solo cost:** low to build, high to stay ahead. It is the easiest cluster to clone, including by others cloning you.

### 3. Scare run: [[clust('scare_run')]] successful
Fail-and-restart runs, horror or tension, chase, co-op need, clip moments.
- **How it holds together:** danger needs a loss, a loss makes a run, and a run gives a group a clear start and end.
- **Lasting:** [[names('scare_run','successful')]].
- **Faded or smaller:** [[names('scare_run','comparison')]].
- **Solo cost:** medium. Reused rooms and random events stretch content, but atmosphere and monster behaviour need polish.

### 4. Skill arena: [[clust('skill_arena')]] successful
PvP, skill mastery, short rounds, friend-group play, cosmetic-led sales, borrowed IP feel.
- **How it holds together:** other players supply the challenge, so content lasts longer. Selling looks avoids pay-to-win complaints.
- **Lasting:** [[names('skill_arena','successful')]].
- **Faded or smaller:** [[names('skill_arena','comparison')]].
- **Solo cost:** medium content, high engineering. Hit detection, lag and cheating are the real work, and empty servers kill it early.

### 5. Social stage: [[clust('social_stage')]] successful
Open roleplay, creative expression, visible show-off.
- **How it holds together:** players are each other's content, and what they make needs an audience.
- **Lasting:** [[names('social_stage','successful')]].
- **Faded or smaller:** [[names('social_stage','comparison')]].
- **Solo cost:** high. These need large maps and many props, and they feel dead without a crowd. Mukbang Game shows a narrow version can work.
- Only five games, so the count says very little.

## Common to hits and fades alike
| Trait | Successful | Comparison |
|---|---|---|
[["\n".join(f"| {L[t]} | {p(S.n_success[t], S.of_success[t])} | {p(S.n_comparison[t], S.of_comparison[t])} |" for t in ['limited_items','fast_first_reward','show_off','paid_power','one_line_premise','clip_moments','collection_chase','random_rewards'])]]

Every game here reached a large audience at some point. These traits may help a game get noticed, but our data cannot show that because it contains no games that were never noticed. What it does show is that having them did not mark out the games that lasted.

## Combinations worth trying
These come from [data/underused_pairs.csv](data/underused_pairs.csv) (pairs of common traits that rarely meet) and from the mechanism links. We picked them after looking at the data, so the counts are leads and not evidence. A rare pair may be rare because it does not work.

| Combination | In our sample | Why it might work | Test it cheaply |
|---|---|---|---|
| **Collection chase + skill mastery** | [[pair('collection_chase','skill_mastery')]] successful | Skill gives the collection a use; the collection gives losing players progress | One arena, three weapons, ten skins. Do losers queue again? |
| **Skill mastery + one-input core** | [[pair('skill_mastery','one_input_core')]] successful | Timing or aim on one button suits phones and still rewards practice | A single-button duel. Do players improve and notice it? |
| **Co-op need + persistent power** | [[pair('coop_need','persistent_power')]] successful | Scare runs give friends a reason to come, saved progress gives them a reason to return | Add one permanent upgrade to a run game and compare day-7 return |
| **Long endgame + clip moments** | [[pair('long_endgame','clip_moments')]] successful | Clips bring players in, depth keeps them | Build the clip moment first, then check whether week-two players still have a goal |
| **Horror + fast first reward** | [[pair('horror_tension','fast_first_reward')]] successful | Most horror games open slowly, which risks early exits | First scare or first coin inside 60 seconds |
| **Item variants + friend-group play** | [[pair('item_variants','friend_group_play')]] successful | Shared hunts for rare rolls. The weak count is a warning | Only as an add-on to a loop that already works |

For a first solo project, the second and fifth rows are the smallest to prototype.

## Using the web on your own idea
1. Pick **one** cluster as the base and list which of its traits you will build. Three or four is enough for a prototype.
2. Add **one** trait from another cluster, and say in a sentence what it changes for the player.
3. Trace a path from your traits to **return visits** in the graph. If every path ends at click-through or virality, you have a launch and no second week.
4. Write down which trait you would cut first.
5. Test on the signals Roblox ranks: early bounce, play days, playtime and co-play days. [05-monetization-and-growth](../05-monetization-and-growth/analytics-and-benchmarks.md) covers how to read them.

## Common mistakes
- Reading a thick link as "add both traits". It only means they are often built together.
- Copying a whole cluster. You then compete with every game already in it.
- Treating a mechanism link as proven. [[sum(e['type']=='mechanism' and e['confidence']=='low' for e in G['edges'])]] of [[R['edges']['mechanism']]] are low confidence.

## Sources
- [data/trait_pairs.csv](data/trait_pairs.csv) and [scripts/mechanisms.py](scripts/mechanisms.py), which holds the evidence for every mechanism link
- [Roblox discovery docs](https://create.roblox.com/docs/discovery), [retention docs](https://create.roblox.com/docs/production/analytics/retention) and [season pass docs](https://create.roblox.com/docs/production/game-design/season-pass-design) (Official, read in the [creator-docs repo](https://github.com/Roblox/creator-docs), 24 December 2026)
