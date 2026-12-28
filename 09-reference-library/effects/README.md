# Effects and mechanics reference

## Key takeaways
- 64 references on weather, vehicles, game feel, fishing and sound, weighted towards storm chasing, ferry balancing, player-as-bait fishing and snowball rolling.
- **We have not played these games.** Each entry says what it rests on. Links and our own notes only: no copied images, sounds, models or code.
- Start with [effect-recipes.md](effect-recipes.md) to build, and [index.csv](index.csv) to search.
- Closest existing game to the storm idea: [Chase a Storm!](https://www.roblox.com/games/130973302679846), created 9 Nov 2026. Look at it before building.

## Files
| File | Use it for |
|---|---|
| [weather-and-disasters.md](weather-and-disasters.md) | What storm games offer, how weather is built, which disasters are cheap |
| [vehicles-and-physics.md](vehicles-and-physics.md) | Choosing a chassis, crew seats, upgrades, water and decks |
| [feel-and-sound.md](feel-and-sound.md) | Shake, rewards, warnings, carrying, fishing, sound layers |
| [effect-recipes.md](effect-recipes.md) | Ten build recipes with starting values and phone budgets (untested) |
| [index.csv](index.csv) | Every reference, one row each |

## Evidence labels in the index
| Label | Meaning | Rows |
|---|---|---|
| `page` | Opened and read: docs, a repository's files or a transcript | 38 |
| `description` | The game's own description text | 11 |
| `snippet` | Search result only; page not opened | 9 |
| `data` | Average player numbers from the tracker, to 23 Dec 2026 | 4 |
| `image` | Promotional gallery image we looked at; may not show real play | 2 |

A `description` row can also quote player numbers from the same tracker.

## Use it with Claude Code
Ask for one effect at a time, and name the recipe, the budget and the check.

- **Find:** "Search `09-reference-library/effects/index.csv` for category `lightning`. Tell me what to borrow, what to avoid and the evidence."
- **Build:** "Build recipe 2 from `effect-recipes.md`. Server decides the strike, clients draw it. Low quality level first. Then run its checks and show me the results."
- **Tune:** "Put every number from recipe 4 in one config module so I can change it while playing."
- **Review:** "List every effect that runs while driving in a storm, with particles per second and transparent layers, and compare it with the phone budget."

Rules to give Claude:
1. Check each class and property in the current Roblox docs before using it.
2. Do not use code from rows marked NO LICENCE.
3. Look at captures or play it before calling an effect finished. A script that runs is not an effect that looks right.
4. Test on a real cheap phone. Studio's emulator [does not show real memory use](https://github.com/Roblox/creator-docs/blob/main/content/en-us/performance-optimization/test-on-hardware.md) (**Official**).

## Add an entry
Use the next `fx-` number, keep all 11 columns, write what you saw yourself and choose the honest evidence label. State the licence of any code. Never add copied files.

## Related pages
[Game feel and VFX](../../03-art-and-ui/game-feel-and-vfx.md) · [Lighting](../../03-art-and-ui/lighting-and-atmosphere.md) · [Audio licensing](../../03-art-and-ui/audio-and-licensing.md) · [Low-end mobile](../../04-engineering-and-tools/performance-low-end-mobile.md) · [Networking](../../04-engineering-and-tools/networking-and-security.md) · [Code catalogue](../../04-engineering-and-tools/github-catalogue.md)

## Gaps
- DevForum and roblox.com pages could not be opened from this session. DevForum rows are snippets.
- No video was watched and no game was played.
- Repositories were read, not run.
