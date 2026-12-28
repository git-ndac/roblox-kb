# Fisch

Fishing and exploration: cast, wait, play a reel minigame, sell, buy better rods, sail to new islands. By Fisching (solo developer at launch). [Store page](https://www.roblox.com/games/16732694052).

## Key takeaways
- **One core minigame, shown with almost no UI:** a "SHAKE" box, then a white bar you keep on a moving fish, with a progress bar under it. The store page teaches it in four lines.
- **The world carries the mood.** Dark blue nights, warm lanterns, a soft low-saturation palette; the HUD is thin grey text in the corners.
- **Rating words for skill:** a cast gets a word ("Amazing!!") over your head, not a number.
- **Talking NPCs instead of shop screens:** the merchant greets you in a speech line with reply options.
- **The developer credits a trailer on the store page** for much of the game's early reach [S1].

## Snapshot
| | 27 Dec 2026 |
|---|---|
| Players on chart | 227.4K (Top Playing Now) |
| Store page | 230,388 active, 5.4B+ visits, 3.9M favourites; created 13 Mar 2024, updated 26 Dec 2026; server size 20; genre Simulation |

## Screenshots
Source: V1 [Fisch Part 1, no commentary](https://www.youtube.com/watch?v=6dVS9jkRPFA) (uploaded 20 Jan 2026), a new player's first hour. The player's nametag is blurred.

### HUD while fishing
![Fisch at night: a SHAKE button in a square frame beside the player, a nine-slot hotbar of rods and bait at the bottom, level and C$ money at the bottom right, a compass at the top](img/fisch/01-hud.jpg)
- **Shows:** a "SHAKE" button in a thin square frame next to the player, "To Cast!" hint, a compass strip with Shop and Menu at the top, a nine-slot hotbar (rods, bait, items) at the bottom, "Level 7" and "1,758 C$" bottom right with weather and moon icons. V1 6:55.
- **Why it works:** the only bright, framed thing on screen is the thing to press; everything else is small grey text at the edges.
- **Borrow:** frame the one action button and leave the rest of the HUD dim.
- **Avoid:** the hotbar labels are tiny; hard to read on a phone.

### Merchant
![Fisch merchant stall: an NPC behind a red wooden counter, a speech line Hello! How can I help you? and a reply option to sell the inventory; rods, crates and cages around](img/fisch/02-menu.jpg)
- **Shows:** a stall with the NPC name "Merchant" above, the line "Hello! How can I help you?" and a faded reply option to sell. Rods for sale stand outside with "$" markers above them. V1 21:40.
- **Why it works:** buying and selling happen in the world; "$" markers over items show what can be bought from far away.
- **Borrow:** floating "$" markers over buyable items; one-line NPC greetings with reply choices.
- **Avoid:** the reply options are faint grey on a busy stall.

### Cast rating
![Fisch dock at night: the word Amazing!! floats over the player after a cast, the bobber in the water ahead](img/fisch/03-reward.jpg)
- **Shows:** "Amazing!!" in italic white over the player after a well-timed cast; Level 5 and money bottom right. V1 0:20.
- **Why it works:** a word, not a number, praises timing without slowing the loop.
- **Borrow:** a short rating word for skill moments (Good, Great, Amazing!!).
- **Avoid:** the word is small and thin; it can be missed against a bright sky.

### Reel minigame
![Fisch reel minigame: a horizontal bar with a white zone the player keeps over the fish icon, and a progress bar below it](img/fisch/04-effect.jpg)
- **Shows:** a horizontal track at the bottom middle with a white zone over a fish marker, and a thinner progress bar below with "+20% Progress Speed". V1 7:10.
- **Why it works:** the store page explains it in two lines (keep the white bar on the fish; fill the progress bar). Each fish has a "Resilience" stat that sets how fast its bar moves [S1].
- **Borrow:** one minigame whose difficulty comes from a per-item stat, so every catch feels different with no new UI.
- **Avoid:** the white zone on a light track is low contrast in daytime.

### World: open sea by boat
![Fisch open sea: a small wooden boat with a lantern on calm water, distant islands with location markers in the haze](img/fisch/05-world.jpg)
- **Shows:** a small rowboat with a red lantern on misty grey-blue water, faint islands with name markers on the horizon. V1 46:40.
- **Why it works:** haze and distant markers make the sea feel big and pull you to the next island.
- **Borrow:** place markers for far islands; fog to sell distance cheaply.
- **Avoid:** the fog flattens all colour; the boat is the only warm point.

### Store image
![Fisch store image: a glowing ice-blue fish leaping beside a player with a frosted rod on a snowy dock, the yellow FISCH logo bottom left](img/fisch/07-store.jpg)
- **Shows:** the winter event art: a big crystal-blue fish on the line, two players on a frozen dock, a postage-stamp "C$" mark, a tilted yellow logo. Store page, 27 Dec 2026.
- **Why it works:** the rare fish is the hero; one colour family (ice blue) with a yellow logo for contrast.
- **Borrow:** put the rarest catch in the store image.
- **Avoid:** the logo covers part of the fish's tail.

## What the developer says
From the Roblox Creator Spotlight [S1], 22 Nov 2024:
- The fishing system was inspired by Stardew Valley's; the developer built the game alone in four months.
- Fish are generated: the weight is used as a random seed that changes each part of the fish model.
- Events should add a challenge, feature or gift and lore, not only visuals. The Halloween event added characters and fish that appeared only during the event.
- A trailer on the store page drew much of the early organic traffic.
- He recommends a plugin that changes hue, saturation and luminance of many parts at once (Color Adjust).

## Sound
Not heard. No sound cue is visible in V1, and the spotlight [S1] does not discuss audio.

## Sources
- Store page, viewed 27 Dec 2026: https://www.roblox.com/games/16732694052
- V1 as above, watched 27 Dec 2026.
- S1 Creator Spotlight: WoozyNate Makes a Splash with Fisch, DevForum, 22 Nov 2024, opened 27 Dec 2026: https://devforum.roblox.com/t/creator-spotlight-woozynate-makes-a-splash-with-fisch/3269481
