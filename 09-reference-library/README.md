# Reference library

What real Roblox games and samples do, in a form Claude Code can search. Researched 27-28 December 2026.

## Key takeaways
- **335 entries** in four indexes, plus **25 top-game pages with 128 screenshots**, UI specs, effect recipes and mood boards.
- **Start with the pictures:** [games/patterns.md](games/patterns.md) shows 12 patterns the top 25 games share, each with screenshots.
- **Screenshots are private study copies.** They belong to their creators; see the [rights notice](games/README.md#rights-notice). Keep this repository private.
- **Nobody played these games.** Evidence is gameplay videos, store pages, guides and documentation. Sound was never heard. Your own play notes are the most valuable thing you can add.
- Specs, recipes and mood boards are untested suggestions.

## Areas
| Folder | Entries | Start with |
|---|---|---|
| [ui](ui/README.md) | 127 | [Screen patterns](ui/screen-patterns.md), then the [build specs](ui/ui-specs.md) |
| [art](art/README.md) | 100 | [Mood boards](art/prototype-mood-boards.md), then [icon patterns](art/icon-and-thumbnail-patterns.md) |
| [effects](effects/README.md) | 83 | [Effect recipes](effects/effect-recipes.md), then [weather](effects/weather-and-disasters.md) |
| [games](games/README.md) | 25 pages, 128 screenshots | [Patterns](games/patterns.md), then one game's page |
| [sound](sound/README.md) | 25 | [Soundscape patterns](sound/soundscape-patterns.md) |

## Search it
Each area has an `index.csv` with the same columns:

`id, area, game_or_source, place_id, category, pattern, what_to_borrow, what_to_avoid, evidence, link, checked, image`

`image` points at a screenshot under `games/img/` (empty for older rows).

### Evidence labels
| Label | Meaning |
|---|---|
| `video` | Seen in a gameplay video we watched; the link has the timestamp |
| `image` | Seen in a store image or screenshot |
| `page` | Read on an opened page (docs, wiki, guide, developer post) |
| `snippet` | Search snippet only; the page was not opened |
| `description` | From the game's own store description |
| `data` | From a store page's listed details or a stated data source |
| `not-heard` | A sound fact from a source or the screen; nobody listened (said in the row's text) |
| `played` | Someone played the game and checked it |

> Search the `index.csv` files under `09-reference-library/` for `minimap` or `radar`. Show the three most useful entries, what to borrow, what to avoid and how strong the evidence is. Don't build anything yet.

## Borrow well
1. Look at three or more references, never one.
2. Write down **why** each works before deciding anything.
3. Keep the principle and change the look. Roblox [ranks near-copies lower](https://github.com/Roblox/creator-docs/blob/main/content/en-us/discovery.md).
4. Record the choice and its reference IDs in your [style guide](../03-art-and-ui/choosing-and-documenting-a-style.md).

## Add to it by playing
Spend 20 minutes in a game, on a phone if you can:
- [ ] First 60 seconds: what did you see, and what did you do first?
- [ ] What did your eye go to, and why?
- [ ] Screenshot the HUD, map, shop, best reward and scariest moment
- [ ] One thing that reacted to you
- [ ] One thing that annoyed you
- [ ] Why you stopped

Start with *Chase a Storm!*, the closest game to the storm-chasing idea. Save pictures as described in [your own screenshots](art/README.md#your-own-screenshots), then add a row marked `played`.

## If pages disagree
General guidance lives in the numbered folders. For the storm game, the [worked brief](../01-design-and-loops/examples/storm-chasing-brief.md) wins.
