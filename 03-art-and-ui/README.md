# Art, UI, feel and sound

How Roblox games look, feel and sound. Researched December 2026.

| File | Use it to |
|---|---|
| [art-style-catalogue.md](art-style-catalogue.md) | Compare seven styles: traits, Studio setup, cost, genres |
| [choosing-and-documenting-a-style.md](choosing-and-documenting-a-style.md) | Pick a style, set palette and scale, copy a style guide template |
| [asset-pipeline-and-ai-tools.md](asset-pipeline-and-ai-tools.md) | Move assets from Blender to Studio; check budgets, Creator Store safety and AI tools |
| [lighting-and-atmosphere.md](lighting-and-atmosphere.md) | Set lighting style, atmosphere and post-processing, with recipes |
| [ui-ux.md](ui-ux.md) | Lay out phone-first UI: safe areas, scaling, touch sizes, accessibility |
| [game-feel-and-vfx.md](game-feel-and-vfx.md) | Add feedback, camera effects, animation and particles |
| [audio-and-licensing.md](audio-and-licensing.md) | Plan, build and mix sound; source music legally |
| [living-maps.md](living-maps.md) | Make a map feel alive with motion, sound and reactions, within a phone budget |
| [color-and-attention.md](color-and-attention.md) | Guide players with colour, using Pixar's approach, across world, UI, effects and store page |
| [code/](code/) | `AmbientMotion.client.luau` (sway and rustle) and `ColorRoles.luau` (shared colour meanings). Both ran in Studio 0.751 on 27 Dec 2026: 80 tagged parts, 59–60 swaying (cap 60), rustle sound and particles fired when the player walked past. Reduced motion and the frame-rate back-off were not tested |

For examples from real games, see the [reference library](../09-reference-library/README.md).

**New project order:** catalogue → choosing → colour → lighting → pipeline → UI → feel → audio → living maps.

## Evidence notes
- **Official** facts come from the [Roblox creator-docs source](https://github.com/Roblox/creator-docs), updated 24 Dec 2026.
- **Community** numbers are mostly from GitHub guides whose authors measured their own work. Treat them as starting points.
- Claims whose source could only be read in search results are marked "search snippet only" or †. On 27 Dec 2026 every marked claim was rechecked; results are in `scripts/claim-audit-2026-12.csv`. A few marks remain in `color-and-attention.md`, `living-maps.md` and `art-style-catalogue.md`, where the source still couldn't be opened; open the link before relying on one.
