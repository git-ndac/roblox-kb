# Top games: visual references

What 25 of Roblox's most-played games look like in play: HUDs, menus, rewards, effects and worlds, with screenshots. Captured 27-28 December 2026.

## Key takeaways
- **25 games from every genre**, picked from Roblox's "Top Playing Now" chart on 27 Dec 2026 (US, computer). Player numbers are that day's snapshot.
- **Screenshots are frames from gameplay videos or store pages.** Nobody played these games. Each caption names its video and timestamp.
- **Look for the reason, not the look.** Each shot says why it works and what to avoid. Copying a top game's look gets ranked lower; see [Borrow well](../README.md#borrow-well).
- Cross-game lessons will be in `patterns.md` (written after the game pages). Sound is in [../sound/](../sound/README.md).

## Games
| # | Game | Genre | Players (27 Dec 2026) | Page |
|---|---|---|---|---|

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
| `patterns.md` | What top games share, with image links (to come) |
| [shots.csv](shots.csv) | One row per screenshot |
| [shrink_shots.py](shrink_shots.py) | Turning a saved screenshot into a small JPEG |
| `<game>.md` | One page per game |
| `img/<game>/` | That game's screenshots |
