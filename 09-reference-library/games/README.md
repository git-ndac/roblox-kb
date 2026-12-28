# Top games: visual references

What 25 of Roblox's most-played games look like in play: HUDs, menus, rewards, effects and worlds, with screenshots. Captured 27-28 December 2026.

## Key takeaways
- **25 games from every genre**, picked from Roblox's "Top Playing Now" chart on 27 Dec 2026 (US, computer). Player numbers are that day's snapshot.
- **Screenshots are frames from gameplay videos or store pages.** Nobody played these games. Each caption names its video and timestamp.
- **Look for the reason, not the look.** Each shot says why it works and what to avoid. Copying a top game's look gets ranked lower; see [Borrow well](../README.md#borrow-well).
- **Start with [patterns.md](patterns.md):** 12 patterns the 25 games share, each with screenshots from at least three games. Sound is in [../sound/](../sound/README.md).

## Games
| # | Game | Genre | Players (27 Dec 2026) | Page |
|---|---|---|---|---|
| 1 | Blox Fruits | Action RPG | 722.7K | [blox-fruits.md](blox-fruits.md) |
| 2 | Murder Mystery 2 | Social deduction | 563.8K | [murder-mystery-2.md](murder-mystery-2.md) |
| 3 | Brookhaven RP | Town roleplay | 441.2K | [brookhaven.md](brookhaven.md) |
| 4 | Adopt Me! | Pet care roleplay | 413.9K | [adopt-me.md](adopt-me.md) |
| 5 | Fisch | Fishing simulation | 227.4K | [fisch.md](fisch.md) |
| 6 | Bee Swarm Simulator | Collection simulator | 206.4K | [bee-swarm-simulator.md](bee-swarm-simulator.md) |
| 7 | 99 Nights in the Forest | Co-op survival | 194.1K | [99-nights-in-the-forest.md](99-nights-in-the-forest.md) |
| 8 | RIVALS | First-person shooter | 185K | [rivals.md](rivals.md) |
| 9 | Dandy's World | Co-op mascot horror | 130.3K | [dandys-world.md](dandys-world.md) |
| 10 | Volleyball Legends | Sports | 109.8K | [volleyball-legends.md](volleyball-legends.md) |
| 11 | The Strongest Battlegrounds | Fighting | 107.8K | [strongest-battlegrounds.md](strongest-battlegrounds.md) |
| 12 | Steal a Brainrot | Tycoon with theft | 102.5K | [steal-a-brainrot.md](steal-a-brainrot.md) |
| 13 | Pet Simulator 99 | Collection simulator | 87K | [pet-simulator-99.md](pet-simulator-99.md) |
| 14 | Forsaken | Asymmetric horror | 68.1K | [forsaken.md](forsaken.md) |
| 15 | Grow a Garden | Farming tycoon | 57.8K | [grow-a-garden.md](grow-a-garden.md) |
| 16 | Dress To Impress | Dress-up contest | 57.7K | [dress-to-impress.md](dress-to-impress.md) |
| 17 | Evade | Chase survival | 60.6K | [evade.md](evade.md) |
| 18 | Sol's RNG | RNG collection | 36.1K | [sols-rng.md](sols-rng.md) |
| 19 | Dead Rails | Survival adventure | 32.8K | [dead-rails.md](dead-rails.md) |
| 20 | BedWars | Team PvP | 30.8K | [bedwars.md](bedwars.md) |
| 21 | Creatures of Sonaria | Creature survival | 24.1K | [creatures-of-sonaria.md](creatures-of-sonaria.md) |
| 22 | Anime Adventures | Gacha tower defense | 61.5K | [anime-adventures.md](anime-adventures.md) |
| 23 | Tower Defense Simulator | Co-op tower defense | 19.7K | [tower-defense-simulator.md](tower-defense-simulator.md) |
| 24 | Hypershot | Arcade shooter | 19.4K | [hypershot.md](hypershot.md) |
| 25 | Piggy | Chapter horror escape | 17.8K | [piggy.md](piggy.md) |

## How these were captured
1. Claude, driving the owner's Chrome while they watched, opened each game's store page once and one or two 2026 gameplay videos on YouTube.
2. Frames were saved with Chrome screenshots, cropped to remove other players' names and chat, and shrunk with [shrink_shots.py](shrink_shots.py) (at most 960 px wide, 200 KB).
3. Each image has a row in [shots.csv](shots.csv): file, game, shot type, area, source and timestamp, video date, capture date and caption.

Roblox, YouTube and Fandom terms restrict automated access (Roblox's terms name AI use). The repository owner chose to proceed, view only, and accepts that risk. Don't repeat this capture at scale, and don't automate it with scripts.

## Rights notice
- **These images belong to their games' creators and to the video makers.** They are kept here only as private study references for this repository's owner.
- **Keep this repository private.** Before making it public, delete `games/img/` and the image links.
- **Don't reuse them:** no tracing, uploading to Roblox, thumbnails, marketing or AI training.
- **Removal:** if a rights holder asks, delete the image, its row in `shots.csv` and every link to it, then commit.

## Files
| File | Use it for |
|---|---|
| [patterns.md](patterns.md) | 12 patterns the top games share, with image links |
| [shots.csv](shots.csv) | One row per screenshot |
| [shrink_shots.py](shrink_shots.py) | Turning a saved screenshot into a small JPEG |
| `<game>.md` | One page per game |
| `img/<game>/` | That game's screenshots |
