# Art, environment, icon and thumbnail references

70 references for how real Roblox games present themselves, plus a tool that saves their images to a private folder on your own computer.

## Key takeaways
- **No measured look predicts a lasting game.** Choose art for clarity and fit, then test real thumbnails.
- **Storm chasing has direct neighbours**, including *Chase a Storm!* (art-001). Look at it before settling on a style or pitch.
- **Two storm-chasing games warn players off weak devices** (art-014, art-015). A phone-first storm game would stand apart from them.
- Gallery images are adverts. They may not show real gameplay.

## Files
| File | Use it for |
|---|---|
| [prototype-mood-boards.md](prototype-mood-boards.md) | A one-page art direction for each of the four prototypes |
| [style-references.md](style-references.md) | Finding examples by style or setting |
| [icon-and-thumbnail-patterns.md](icon-and-thumbnail-patterns.md) | Layouts that recur, and what the measurements show |
| [index.csv](index.csv) | Searching all 70 entries |
| [image-tags.csv](image-tags.csv) | What we saw in each of the 94 games viewed |
| [references.csv](references.csv) | The 62 games the download tool fetches |
| [fetch_references.py](fetch_references.py) | The download tool |
| [analyze_images.py](analyze_images.py) | The measurements, repeatable |

For principles, see the [art style catalogue](../../03-art-and-ui/art-style-catalogue.md), [choosing a style](../../03-art-and-ui/choosing-and-documenting-a-style.md), [lighting](../../03-art-and-ui/lighting-and-atmosphere.md) and [store page guide](../../05-monetization-and-growth/discovery-and-store-page.md).

## Get the images
The images belong to their creators, so they aren't in this repository. You need Python 3.9 or later.

```
cd 09-reference-library/art
python3 fetch_references.py --dry-run
python3 fetch_references.py --group storm
```

Groups: `storm`, `driving`, `boat`, `fishing`, `snow`, `coop`, `style`. Leave out `--group` to fetch everything.

Images go to `09-reference-library/_cache/<universe id>/`, which git ignores. Open `_cache/gallery.html` to browse them. `_cache/manifest.csv` records each image's source address, date and size.

- **Not tested against Roblox.** Its servers were blocked where this was written. The tool passed against a local mock server, including slow-down replies, oversized files, wrong file types and redirects.
- **Run it on your own computer.** A Claude Code cloud session will probably block Roblox unless you allow `apis.roblox.com`, `thumbnails.roblox.com` and `tr.rbxcdn.com`.
- **Running it may breach Roblox's terms.** The Terms of Use effective 1 Nov 2026 say not to "harvest any Content or data on the Services for any purpose" ([terms](https://en.help.roblox.com/hc/en-us/articles/115004647846-Roblox-Terms-of-Use), checked 27 Dec 2026). Read the current terms before you run it. The tool is slow on purpose and stops if refused.
- **Look, don't reuse.** Don't commit, share, trace, upload or train on the images.

To add a game, put its place ID (the number in its web address) in `references.csv`. Leave `universe_id` empty and the tool looks it up.

## Your own screenshots
These are the best references, because they show real play. Save them by hand:

```
_cache/my-screenshots/<game>/<date>_<what>_<device>_<number>.png
_cache/my-screenshots/chase-a-storm/2026-12-28_minimap_phone_01.png
```

- Use lower case and hyphens. For `<what>`, use one of: `spawn`, `hud`, `minimap`, `shop`, `vehicle`, `hazard`, `reward`, `lighting`, `menu`.
- Add a line to `_cache/my-screenshots/notes.csv`: `file,game,what_i_noticed,borrow,avoid`.
- Crop or cover usernames and chat.
- Git ignores this folder too, so back it up yourself.

## Use it with Claude Code
Claude Code can open the image files, so name the folder and ask for a judgement, not a copy:

> Read `prototype-mood-boards.md`, section 1. Then look at the images in `_cache/10775482571` and `_cache/my-screenshots/chase-a-storm`. List five things that make the storm readable. Then propose lighting and colours for our map that are clearly different from this game.

> Search `09-reference-library/art/index.csv` for `boat`. Tell me which entries help with a tilting ferry deck, and why.

> Here is our icon at 150×150. Compare it with the icons in `_cache` for the storm group. What can't you identify in one second?

Then record decisions in your [style guide](../../03-art-and-ui/choosing-and-documenting-a-style.md), with reference IDs.

## How this was made
- **Source:** saved copies of icons (150×150) and gallery images (384×216) in [roblox-trend-tracker](https://github.com/Sirrseals03/roblox-trend-tracker), commit `4366c3b`, fetched by that tracker up to 24 December 2026. It has no licence, so nothing from it is copied here except short facts.
- **Viewed:** 356 images from 94 games. They were chosen by hand: storm, disaster, driving, boat, fishing, snow and co-op games found by searching names and descriptions, then well-known examples of each style. Not every match was viewed.
- **This is not a random sample.** Counts from it don't describe Roblox as a whole.
- **Not played.** Everything is from images, store text or tracker data. Many images had Christmas dressing.
- Game links in `index.csv` are built from place IDs in the tracker. We didn't open them.

| Evidence | Entries |
|---|---|
| Image viewed | 62 |
| Game's own description only | 4 |
| Measured from the tracker | 4 |

**Endpoint sources:** paths and settings come from the tracker's own [code](https://github.com/Sirrseals03/roblox-trend-tracker/blob/main/tracker/sources/roblox.py). The larger image sizes are listed in [ro.py](https://github.com/ro-py/ro.py/blob/main/roblox/thumbnails.py) (MIT, last updated September 2025). Roblox's own reference page appeared in search results but couldn't be opened.
