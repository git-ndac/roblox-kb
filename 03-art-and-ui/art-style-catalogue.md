# Art style catalogue

## Key takeaways
- Roblox has no user-written shaders (search snippet only, see Anime). Style comes from shape language, colour, materials and lighting, so pick one that needs little else.
- **Lowest-risk default for a small team:** studs/brick or flat-colour low-poly. Both lean on built-in parts, flat colour and few textures.
- **Realistic and horror** cost most: PBR maps, dynamic shadows and small light sources all hit the low-RAM phones many players use.
- "Low-poly" is a triangle count, not a style. A clear palette and silhouette do the work.
- Cost ratings below are this KB's judgement from the cited budgets, not measurements.

## Comparison

| Style | Production cost | Runtime cost | Suits | Main risk |
|---|---|---|---|---|
| Studs / brick | Low | Low, unless part count explodes | Obby, tycoon, simulator, sandbox | Looks unfinished without trims and palette |
| Flat low-poly | Low-medium | Low | Simulator, adventure, survival, racing | Generic asset-pack look |
| Cartoony simulator | Medium (UI and VFX heavy) | Medium (particles, UI) | Simulator, collection, pet, party | Visual noise |
| Stylized / hand-painted | High (painting skill) | Medium (unique textures) | RPG, fantasy, story | Inconsistent artists |
| Anime | Medium-high (characters, VFX) | Medium-high (outlines, VFX) | Battlegrounds, RPG, tower defence | IP infringement; outline cost |
| Realistic | High | High | FPS, driving, roleplay, showcase | Unplayable on weak phones |
| Horror / atmospheric | Medium | Medium-high (lights, fog) | Horror, mystery, story | Too dark on mobile |

Audience context (**Official**):
- Younger players are [less sensitive to visual fidelity, and most players are on mobile](https://github.com/Roblox/creator-docs/blob/main/content/en-us/production/game-design/design-for-roblox.md).
- Android is [about 65% of a typical game's players; about 60% of those have 2-4 GB of RAM](https://github.com/Roblox/creator-docs/blob/main/content/en-us/performance-optimization/test-on-hardware.md).

Before building, open Roblox's free [templates](https://github.com/Roblox/creator-docs/blob/main/content/en-us/resources/templates.md) (Village, Castle, Pirate Island, Modern City, Laser Tag). They show several looks already working in Studio.

## 1. Studs / classic brick
**Traits:** visible studs, plastic, right angles, bright blocks, chunky trims.

**Build it in Studio**
1. Use Parts with `Plastic` and a stud [MaterialVariant](https://github.com/Roblox/creator-docs/blob/main/content/en-us/parts/materials.md), so every part tiles from one texture.
2. Snap to a fine grid and rotate in fixed steps. One community recipe uses [a 0.1-stud grid, 15° rotations and 5-8 colours per zone](https://github.com/zriptic/roclicks-skills/blob/main/studify/SKILL.md) (**Community**).
3. Build in passes: massing, mid detail (stepped roofs, trims proud of walls), then small detail. Keep Neon as an accent.
4. Set `Lighting.LightingStyle` to Soft, which the docs describe as a [flat, retro look](https://github.com/Roblox/creator-docs/blob/main/content/en-us/environment/lighting.md). For a pre-2019 look, add a ColorGradingEffect with the [Retro tonemapper](https://github.com/Roblox/creator-docs/blob/main/content/en-us/environment/post-processing-effects.md) and light brightness of 1.0 or less.

**Mistakes:** plain gray parts called "classic"; coplanar faces that flicker; hundreds of tiny parts where one mesh would do.

## 2. Flat low-poly
**Traits:** visible facets, flat colour, simplified shapes, soft light.

**Build it**
1. Model with flat shading. A community guide suggests [6-12 segments on round shapes, small bevels, and most props under 3,000 triangles](https://github.com/RoDesignerAI/roblox-skills/blob/main/plugins/roblox-skills/skills/roblox-blender-export/SKILL.md) (**Community**).
2. Colour whole kits from one small palette texture. Shared meshes and textures allow [instancing](https://github.com/Roblox/creator-docs/blob/main/content/en-us/performance-optimization/improve.md).
3. Use 3-5 tones per material and vary hue between regions ([world-builder guide](https://github.com/benigeci/roblox-world-builder/blob/main/SKILL.md), **Community**).
4. Light with Soft plus a gentle Atmosphere.

**Mistakes:** bevelling everything (the same guide shows a box going from 12 to 44 triangles); mixing smooth-shaded and faceted assets; random kits with different palettes.

DevForum builders note that [low-poly is technically a polygon count, not a style](https://devforum.roblox.com/t/3143597) (search snippet only).

## 3. Cartoony simulator
**Traits:** saturated colour, oversized props, rounded forms, thick outlines on UI, constant small rewards.

**Build it**
1. Start from section 1 or 2 geometry and exaggerate: thick handles, big heads, short buildings.
2. Reserve the most saturated colours for things players can use. Keep ground and walls calmer.
3. Use built-in or lightly textured materials. The [Material Generator](https://github.com/Roblox/creator-docs/blob/main/content/en-us/studio/material-generator.md) responds to words like "cartoon" and "hand-drawn".
4. Spend the saved budget on [feedback](game-feel-and-vfx.md) and [UI](ui-ux.md).

**Mistakes:** everything glowing at once. Roblox's map-polish video advises [reducing visual noise, especially for younger audiences](https://github.com/Roblox/creator-docs/blob/main/content/en-us/videos/how-to-polish-a-3-lane-fps-map-on-roblox.md) (Feb 2026).

A Roblox newsroom interview calls the blocky, saturated look [relatively approachable to produce](https://about.roblox.com/newsroom/2026/07/roblox-studio-fidelity-creator-interviews-twin-atlas-fluorlite-maximillian-ecos) (Jul 2026, search snippet only).

## 4. Stylized / hand-painted
**Traits:** painted light and wear in the colour map, chunky silhouettes, little specular shine.

**Build it**
1. Paint into the colour map and use Soft lighting. With full PBR lighting, [baked shading can look wrong](https://github.com/Roblox/creator-docs/blob/main/content/en-us/art/modeling/surface-appearance.md) because the engine lights the surface again.
2. Build modular kits around one or two [trim sheets](https://github.com/Roblox/creator-docs/blob/main/content/en-us/tutorials/curriculums/environmental-art/develop-polished-assets.md) rather than one texture per prop.
3. Paint near-white or grayscale variants and tint them with `SurfaceAppearance.Color`. The docs say tinting has [no performance cost and saves texture memory](https://github.com/Roblox/creator-docs/blob/main/content/en-us/art/modeling/surface-appearance.md).
4. Mock one house, one tree and one character together before building the kit.

**Mistakes:** painted props beside photo-scanned materials; realistic water or skybox behind painted terrain.

## 5. Anime
**Traits:** clean colour, large hair and eye shapes, outlines, two-tone shading, dramatic VFX.

**Build it.** Because custom shaders are unavailable, creators approximate cel shading. All rows are **Community**, search snippet only.

| Method | Trade-off |
|---|---|
| [Inverted hull](https://devforum.roblox.com/t/361005) (flipped, slightly larger copy) | Roughly doubles outlined parts |
| [ForceField material trick](https://devforum.roblox.com/t/524315) | Another thread reports [inconsistent results across devices](https://devforum.roblox.com/t/1472627) |
| `Highlight` outline | Fixed thickness |

- `Highlight` has a hard ceiling of [255 per client; extras are silently ignored](https://github.com/Roblox/creator-docs/blob/main/content/en-us/effects/highlighting.md) (**Official**). Use it for a few characters, not scenery.
- Safest approach: outline only characters and key pickups, paint two-tone shading into textures, and put effort into effects.

**Mistakes:** copying show characters, logos or signature moves. Credit or "fan-made" status [does not prevent infringement](https://github.com/Roblox/creator-docs/blob/main/content/en-us/production/publishing/ip-guidelines.md) (**Official**).

## 6. Realistic
**Traits:** PBR materials, true-to-life scale, contact shadows, muted colour, surface wear.

**Build it**
1. Set LightingStyle to Realistic and both `EnvironmentDiffuseScale` and `EnvironmentSpecularScale` [near 1](https://github.com/Roblox/creator-docs/blob/main/content/en-us/environment/lighting.md), so metal reads as metal.
2. Use tileable MaterialVariants for large surfaces and [SurfaceAppearance](https://github.com/Roblox/creator-docs/blob/main/content/en-us/art/modeling/surface-appearance.md) for unique props.
3. Avoid baked light in colour maps, except critical self-shadow on thin details ([artist guide](https://github.com/Roblox/creator-docs/blob/main/content/en-us/onboarding/artists.md)).
4. Budget maps by role. Roblox's Duvall Drive demo used, for one leather material, [normal 1024, colour 512, roughness 256 and no metalness map](https://github.com/Roblox/creator-docs/blob/main/content/en-us/resources/the-mystery-of-duvall-drive/materialize-the-world.md).
5. Check the lowest quality level early. Weak devices [fall back to a cheaper Soft path](https://github.com/Roblox/creator-docs/blob/main/content/en-us/onboarding/artists.md), so the scene must read without shadows.

**Mistakes:** 1024+ maps on small props; realism in props but default avatars and UI; relying on reflections to show gameplay information.

## 7. Horror / atmospheric
**Traits:** limited view distance, small pools of light, desaturated colour, strong sound.

**Build it**
1. Use a dark gray-blue Ambient, not pure black, plus Atmosphere density and haze. See [lighting](lighting-and-atmosphere.md).
2. Light goals and exits first, then add darkness between them.
3. Use few shadow-casting lights with short ranges ([performance guide](https://github.com/Roblox/creator-docs/blob/main/content/en-us/performance-optimization/improve.md)).
4. Put a more interesting sound always [slightly farther ahead](https://github.com/Roblox/creator-docs/blob/main/content/en-us/resources/the-mystery-of-duvall-drive/design-dark-soundscapes.md) to pull players on.

**Mistakes:** tuning darkness on a desktop monitor. Developers report scenes that look [far darker on phones](https://devforum.roblox.com/t/game-is-darker-on-mobile/2806476) and [stacked fog that makes mobile unplayable](https://devforum.roblox.com/t/overloading-fog-makes-mobile-unplayable/4059222) (**Community**, search snippets only). Offer a brightness slider.

## Gaps
- No controlled comparison of styles by production hours, frame rate or player numbers was found.
- DevForum style threads could not be opened from this environment, so community opinion here rests on search snippets.

## Sources
- Official: linked creator-docs pages (repository last updated 24 Dec 2026).
- Community, opened: [roclicks-skills](https://github.com/zriptic/roclicks-skills) (MIT), [roblox-world-builder](https://github.com/benigeci/roblox-world-builder) (MIT), [RoDesignerAI/roblox-skills](https://github.com/RoDesignerAI/roblox-skills) (MIT, linked to a vendor).
- Search snippets only: DevForum threads and the Roblox newsroom interview, as marked.
