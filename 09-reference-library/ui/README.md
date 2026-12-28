# UI reference library

## Key takeaways
- 51 references for the screens a Roblox game needs, weighted toward minimaps and vehicle HUDs.
- They are written descriptions and links. No screenshots or assets are stored here, because those belong to their creators.
- We have not played these games. Each row states its evidence.
- The specs are our own suggestions and have not been tested in Studio.

## Files

| File | Use it to |
|---|---|
| [screen-patterns.md](screen-patterns.md) | Choose a layout for one screen type |
| [ui-specs.md](ui-specs.md) | Give Claude Code something it can build: minimap, truck HUD, warnings, seats, upgrades, results |
| [index.csv](index.csv) | Search or filter the references |

General rules on phone layout, sizes and accessibility stay in [ui-ux.md](../../03-art-and-ui/ui-ux.md).

## How to use it with Claude Code
1. Pick one screen. Read its section in the patterns page and open two or three of the linked game pages yourself.
2. Write down what the player must know on that screen, in order.
3. Give Claude Code one spec and one job. For example:

> Read 09-reference-library/ui/ui-specs.md, spec 1, and 03-art-and-ui/ui-ux.md. Build only the rough tier of the minimap with placeholder shapes. Use one fake storm that moves in a circle. List any size or API you had to change.

4. Test on the smallest phone preset, then a real phone. Judge it by the spec's "Done when" line.
5. Correct the spec with what you learned, and mark it as tested with the date.

To filter the index, ask for a category, for example: "List the `minimap` and `radar` rows in index.csv with evidence `image` or `page`."

**Borrow the idea, not the look.** Combine patterns from several games and use your own icons, colours and shapes.

## What the evidence values mean

| Value | Rows | Meaning |
|---|---|---|
| `image` | 32 | We viewed a gallery image or an image in Roblox's docs. The row says which |
| `page` | 7 | We opened and read the page |
| `description` | 2 | The game's own description text |
| `snippet` | 10 | Search result only. Check before relying on it |

Gallery images are promotional, can change at any time, and may not show real play. We looked through 3,836 small gallery images from 1,445 games in a tracker snapshot from October to December 2026. Most were rendered artwork; only about 75 seemed worth a closer look for UI. A gallery is a poor place to learn a game's real HUD.

**The best way to improve this library:** play five of these games on a phone, take notes on what sits where, and update the rows. Start with Cross Country, Police: District 911, Twisted, Chase a Storm! and Driving Empire.

## Open-source UI worth a look
READMEs read, code not run. Check the licence yourself before using any file.

| Repo | What it is | Licence |
|---|---|---|
| [lisphm/A-Chassis](https://github.com/lisphm/A-Chassis) | Car chassis with gauges and phone steering | MPL-2.0 |
| [ispikers/rorender-chunk](https://github.com/ispikers/rorender-chunk) | Renders a large map to image tiles | MIT |
| [XopoIII/HudBlox](https://github.com/XopoIII/HudBlox) | HUD pieces that avoid the notch, top bar and thumbstick | MIT |
| [myflxr/mobile-ui-checker](https://github.com/myflxr/mobile-ui-checker) | Studio plugin that flags overlap, small buttons and off-screen UI | MIT |
| [EvannT-acc/roblox-ui-kits](https://github.com/EvannT-acc/roblox-ui-kits) | Sample HUD, shop and skill tree kits | MIT |
| [RoDesignerAI/roblox-skills](https://github.com/RoDesignerAI/roblox-skills) | Claude Code skills with phone layout numbers | MIT |

- [lakeviewprojects/Minimap](https://github.com/lakeviewprojects/Minimap) and [ShouxTech/roblox-minimap](https://github.com/ShouxTech/roblox-minimap) show no licence, so read them for ideas only and do not copy code.
- Be careful with search results. Several new repos copy the names of known Roblox UI libraries, add "2026" to the title and have no licence. Reach a library through its author's own page.

## Adding a row
- Use the next `ui-` number and keep all 11 columns.
- Record only what you saw or read, and name the image.
- Write the general idea in your own words. Do not save images, icons or decompiled files.

## Gaps
- No real image of a seat picker, a settings screen or a storm game's live HUD.
- DevForum, wiki and guide pages were blocked here, so those rows rest on search snippets.
- Nothing here was measured on a phone.

## Sources
Game pages, Roblox docs and repositories are linked in [index.csv](index.csv) and above. Gallery images were viewed as 384×216 copies in a public tracker snapshot.
