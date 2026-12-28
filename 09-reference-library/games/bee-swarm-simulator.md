# Bee Swarm Simulator

Collect pollen in flower fields with your bees, turn it into honey at your hive, hatch more bees, do bear quests. By Onett. [Store page](https://www.roblox.com/games/1537690962).

## Key takeaways
- **Two bars run the game:** Honey and Pollen (with "+21/sec") side by side at the top. The pollen bar shows how full your bag is, so you know when to go home.
- **Quests are always on screen** as a left column of task cards that fill from red to green.
- **Numbers pop from the ground** ("+9", "+22") where pollen is collected: the feedback sits on the thing you're doing.
- **Plain blocky shapes, flat bright colours.** Bees and bears are cubes with faces; the store art is a hand-drawn doodle collage.
- **Music changes by map area** and can be turned off in the System page [S1].

## Snapshot
| | 27 Dec 2026 |
|---|---|
| Players on chart | 206.4K (Top Playing Now) |
| Store page | 206,233 active, 4.8B+ visits, 6.7M favourites; created 21 Mar 2018, updated 27 Dec 2026; server size 6; genre Simulation, Incremental Simulator |

## Screenshots
Source: V1 [Bee Swarm Simulator Episode 1: Getting started (no commentary)](https://www.youtube.com/watch?v=w19oF7z8HZc) (uploaded 21 Aug 2026). Player and hive names, and the leaderboard, are blurred.

### HUD in a field
![Bee Swarm field: Honey and Pollen bars at the top, a left column of quest cards in red and green, a +9 pop near the player, a round timer showing 9 on the right, a seven-slot hotbar](img/bee-swarm-simulator/01-hud.jpg)
- **Shows:** Honey (1,642) and Pollen (710/4,375, +21/sec) bars top centre; quest cards on the left ("Variety Fetcher": collect 1,000 pollen from three fields) each filling green; a "+9" pop; a large round cooldown dial; a seven-slot hotbar; a feed line at the bottom right ("+249 Honey (from Rhino Beetle)"). V1 33:20.
- **Why it works:** the loop (fill bag, go home, make honey) is readable from two bars; quests tell you which field to go to.
- **Borrow:** a "per second" rate next to the main counter; quest cards that fill like progress bars.
- **Avoid:** the quest column takes a fifth of the screen.

### Shop
![Bee Swarm shop: a large red magnet on a table, an info card Magnet 5,500 Honey: Collects 2 pollen from 9 surrounding patches in 0.8 seconds, a Can't afford button between arrows, Leave Shop at the top](img/bee-swarm-simulator/02-menu.jpg)
- **Shows:** tools displayed as big 3D objects on a table; arrows move between them; an info card with price in red (can't afford) and a one-line stat ("Collects 2 pollen from 9 surrounding patches in 0.8 seconds"); "E Leave Shop" at the top. V1 23:20.
- **Why it works:** the item itself is the picture; the stat line says exactly what you get.
- **Borrow:** show shop items as 3D models in the world with a plain-language stat line; red price when unaffordable.
- **Avoid:** the "Can't afford" button gives no hint how far off you are.

### Hatch reveal
![Bee Swarm hatch: New Type Discovered! in green over a card You hatched a... Basic Bee! with the bee, Common label and a yellow description box](img/bee-swarm-simulator/03-reward.jpg)
- **Shows:** "New Type Discovered!" in green above a card: "You hatched a... Basic Bee!", the bee model, rarity "Common", and a one-line description in a yellow box. A feed line confirms it. V1 0:30, the first minute.
- **Why it works:** the first reward arrives in the first minute; the card teaches rarity before the player has heard the word.
- **Borrow:** a reveal card with name, model, rarity and one line of flavour; a "new type" banner the first time.
- **Avoid:** the card covers the hive, the thing it's about.

### Pollen pops
![Bee Swarm: bees and the player collecting in a flower field, blue +2, +4, +8 and +22 numbers rising from the flowers](img/bee-swarm-simulator/04-effect.jpg)
- **Shows:** blue "+2", "+4", "+8", "+22" numbers rising from patches as bees and the player collect; collected patches sink into the ground. Pollen shows "8,854/10,000 (+57/sec)" in red near full. V1 71:40.
- **Why it works:** many small pops make the field feel busy and rewarding; sunken patches show what's been harvested.
- **Borrow:** colour the pop by resource; change the bar colour when the bag is nearly full.
- **Avoid:** with many bees, pops overlap into a blur.

### Quest NPC
![Bee Swarm Panda Bear NPC: a blocky panda on a yellow and blue pad, a blue dialogue box Panda Bear: He strikes with the force of 10 Basic Bees!!! Click to continue](img/bee-swarm-simulator/06-npc.jpg)
- **Shows:** a quest bear on its own coloured pad, a blue dialogue box with the speaker name tab and "Click to continue". V1 58:20.
- **Why it works:** each quest giver is a big friendly animal on a bright pad, easy to find again.
- **Borrow:** give each quest giver a distinct colour pad and a name tab on the dialogue box.
- **Avoid:** long dialogue chains before the quest starts.

### Store image
![Bee Swarm store image: a colourful hand-drawn doodle collage of bees, a bear and the game's creatures with the title in green bubble letters](img/bee-swarm-simulator/07-store.jpg)
- **Shows:** a crayon-style doodle of many bees and creatures around the title. Store page, 27 Dec 2026.
- **Why it works:** it looks like fan art; dozens of creatures hint at a big collection.
- **Borrow:** a busy collage when the collection is the hook.
- **Avoid:** busy art reads poorly as a small tile; check it at thumbnail size.

## Sound
Not heard. The fan wiki's music page [S1] (datamined; may be out of date) says:
- Background music changes by map area: one track for the starter zone, another past the first gate, another in the beetle lair, and so on.
- Most of the 15 main songs are in the developer's own inventory.
- Music can be turned on or off in the System page.

## Sources
- Store page, viewed 27 Dec 2026: https://www.roblox.com/games/1537690962
- V1 as above, watched 27 Dec 2026.
- S1 Bee Swarm Simulator Wiki, Music, opened 27 Dec 2026: https://bee-swarm-simulator.fandom.com/wiki/Music
