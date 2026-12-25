# Choosing and documenting an art style

## Key takeaways
- Choose the style your team can repeat 200 times on a phone budget, not the best single screenshot.
- Prove it with one small "beauty corner" before building the map.
- Write down palette, scale, materials, lighting and budgets on one page. AI tools and new artists need the same page.
- Enforce consistency with shared materials, packages and an asset library, not memory.

## Choose in five steps
1. **List constraints.** Genre, audience, weakest device, artist skills, number of unique assets.
2. **Build a mood board.** Roblox's environment course [starts here, before any asset](https://github.com/Roblox/creator-docs/blob/main/content/en-us/tutorials/curriculums/environmental-art/develop-polished-assets.md) (**Official**). Pull references from several games and non-game sources so you are not cloning one.
3. **Shortlist two styles** from the [catalogue](art-style-catalogue.md) and score them:

| Question | Weight (suggested) |
|---|---|
| Can we make one finished prop in under our time limit? | 3 |
| Does gameplay read at phone size? | 3 |
| Does it fit the lowest-device budget? | 3 |
| Can we source matching assets legally? | 2 |
| Is it recognisable beside competitors? | 2 |

4. **Build a beauty corner** (about 60×60 studs): ground, one building, one tree, three props, one character, one pickup, one HUD panel.
5. **Test it.** View far, at play distance and close up; on a real phone; at the lowest [Editor Quality Level](https://github.com/Roblox/creator-docs/blob/main/content/en-us/performance-optimization/design.md). Ask someone new what they can interact with. Choose, then lock the guide.

The weights and corner size are starting suggestions from this KB, not published standards.

**Let production drive style.** The Duvall Drive team chose a craftsman house partly because [one wood trim set could serve most of it](https://github.com/Roblox/creator-docs/blob/main/content/en-us/resources/the-mystery-of-duvall-drive/materialize-the-world.md) (**Official**).

## Scale reference
| Item | Studs | Source |
|---|---|---|
| Character height | about 5 | [studify](https://github.com/zriptic/roclicks-skills/blob/main/studify/SKILL.md), **Community** |
| Door | 7-8 high × 4-5 wide | same |
| Storey | 10-12 high | same |
| Terrain voxel | 4×4×4 | [artist guide](https://github.com/Roblox/creator-docs/blob/main/content/en-us/onboarding/artists.md), **Official** |
| Modular kit | 5-stud grid; largest piece 15×5 | [sample course](https://github.com/Roblox/creator-docs/blob/main/content/en-us/tutorials/curriculums/environmental-art/develop-polished-assets.md), **Official** example |
| Macro / meso / micro forms | 50-300+ / 10-40 / under 8 | [world-builder](https://github.com/benigeci/roblox-world-builder/blob/main/SKILL.md), **Community** |
| Jump height, walk speed (stock) | 7.2 studs, 16 studs/s | same |

Doors and rooms are larger than real life because the third-person camera needs space. Test interiors with the camera, not only the avatar.

## Palette method
1. Pick 5-8 colours per zone: two ground, two structure, one or two foliage or sky, one accent.
2. Give each region its own hue family; keep the interaction accent identical everywhere.
3. Assign meanings (danger, reward, locked, friendly) and share them with UI and VFX.
4. Do not rely on colour alone. Roblox says [more than 5% of people are colour-blind](https://github.com/Roblox/creator-docs/blob/main/content/en-us/production/publishing/accessibility.md); add shape, icon or text.
5. Take a grayscale screenshot. If the path and pickups vanish, fix values before hues.

## Keep it consistent in Studio
- **Materials:** keep approved MaterialVariants in MaterialService. Parts reference variants by name, so [swapping a same-named set restyles the place](https://github.com/Roblox/creator-docs/blob/main/content/en-us/parts/materials.md). Renaming a variant means re-applying it.
- **Packages:** keep masters in a [dedicated assets place](https://github.com/Roblox/creator-docs/blob/main/content/en-us/onboarding/artists.md) and insert packages.
- **UI:** store colours, fonts and spacing as [StyleSheet tokens](https://github.com/Roblox/creator-docs/blob/main/content/en-us/ui/styling/index.md).
- **Tinting:** prefer one near-white texture tinted many ways over many textures.
- **Lighting:** save one preset per region. Judge every asset under it, not under a new place's default.

**Asset acceptance checklist**
- [ ] Correct scale beside the reference character
- [ ] Palette colours only; approved material
- [ ] Silhouette reads at play distance
- [ ] Within triangle and texture budget
- [ ] Collision, shadow and RenderFidelity set
- [ ] Pivot and name follow convention
- [ ] Source and licence logged

## Style guide template
Copy into the project and fill in. Keep it to one page plus images.

```markdown
# [Game] style guide  v0.1
One sentence: [e.g. "Toy-like harbour town, chunky and sunny"]
Three words we are / three words we are not:
References (link + what we take from each):

## Shape
Silhouette rule:            Edge treatment:
Exaggeration:               Smallest detail allowed (studs):

## Scale
Character:    Door:    Storey:    Grid:    Kit sizes:

## Colour (RGB)
Zone | Ground | Structure | Foliage | Accent
Interact: ___  Danger: ___  Reward: ___  Locked: ___

## Materials
Allowed base materials:     MaterialVariants:
SurfaceAppearance allowed on:
Banned:

## Lighting presets
Region | LightingStyle | ClockTime | Ambient | Atmosphere | Colour correction

## Budgets
Small prop: __ tris / __ px   Hero prop: __ / __   Building: __ / __
Test device:                  Target frame rate:

## Characters and animation
Proportions:        Outline:        Timing (snappy / weighty):

## UI
Font:   Text sizes:   Corner radius:   Stroke:   Icon rules:

## VFX and audio
Effect shapes:   Colours per effect:   Max duration:   Sound palette:

## Asset rules
Approved sources:   Naming:   Licence log location:
Approved examples (screenshots):   Rejected examples and why:
```

## Using the guide with AI assistants
- Paste the one-sentence style, palette RGB values, banned list and budgets into every request.
- Ask for one asset in the beauty corner first, then batch.
- Reject by rule ("smallest detail is 0.5 studs"), not taste ("make it nicer").

## Common mistakes
- Mixing Creator Store kits by theme rather than by shape, texel density and palette.
- Styling the world but leaving default UI and sounds.
- Changing the lighting late, which invalidates every colour choice.
- Detailing everything equally, so nothing leads the eye.

## Gaps
- No published full Roblox studio style guide was found. The template combines the cited practices with this KB's judgement.

## Sources
Official creator-docs pages and the two MIT-licensed community repositories linked above. All were opened as GitHub source.
