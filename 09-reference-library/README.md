# Reference library

What real Roblox games and samples do, in a form Claude Code can search. Researched 27-28 December 2026.

## Key takeaways
- **185 entries** in three areas, plus UI specs, effect recipes and mood boards made from them.
- **Notes and links only.** Images, sounds and models belong to their creators, so none are stored here. A [download tool](art/README.md#get-the-images) saves store images to a private folder that git ignores.
- **Nobody played these games.** Most evidence is store images, descriptions and documentation. Your own screenshots and notes are the most valuable thing you can add.
- Specs, recipes and mood boards are untested suggestions.

## Areas
| Folder | Entries | Start with |
|---|---|---|
| [ui](ui/README.md) | 51 | [Screen patterns](ui/screen-patterns.md), then the [build specs](ui/ui-specs.md) |
| [art](art/README.md) | 70 | [Mood boards](art/prototype-mood-boards.md), then [icon patterns](art/icon-and-thumbnail-patterns.md) |
| [effects](effects/README.md) | 64 | [Effect recipes](effects/effect-recipes.md), then [weather](effects/weather-and-disasters.md) |

## Search it
Each area has an `index.csv` with the same columns:

`id, area, game_or_source, place_id, category, pattern, what_to_borrow, what_to_avoid, evidence, link, checked`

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
