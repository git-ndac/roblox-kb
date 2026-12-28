# Lighting and atmosphere

## Key takeaways
- Choose `LightingStyle` first: Realistic for shadows and PBR, Soft for flat, stylized looks. It replaces the deprecated `Technology` setting.
- Work in order: sky and sun, ambient, Atmosphere, local lights, then post-processing. Do not fix bad light with bloom.
- Light guides players. Make goals brighter, warmer or more contrasted than their surroundings.
- Judge at the lowest quality level and on a phone. Shadows may be missing there.

## Core settings
| Setting | What it does | Start with |
|---|---|---|
| `LightingStyle` | Realistic or [Soft ("flat, retro")](https://github.com/Roblox/creator-docs/blob/main/content/en-us/environment/lighting.md) | Soft for studs or cartoon; Realistic for PBR or horror |
| `PrioritizeLightingQuality` | On: keeps lighting quality first. Off: keeps view distance first | Off for large open maps |
| `Ambient`, `OutdoorAmbient` | Base light in shade | Tinted gray, never pure black |
| `EnvironmentDiffuseScale`, `EnvironmentSpecularScale` | Light and reflection from the sky | Near 1 for PBR |
| `ExposureCompensation` | Overall exposure | 0; adjust last |
| `ShadowSoftness` | Shadow edge | Works only with Realistic |

Sources: [lighting docs](https://github.com/Roblox/creator-docs/blob/main/content/en-us/environment/lighting.md) and [class reference](https://github.com/Roblox/creator-docs/blob/main/content/en-us/reference/engine/classes/Lighting.yaml), **Official**. "Start with" values are this KB's suggestions.

**Reading older tutorials** ([announcement](https://devforum.roblox.com/t/3401512), Jul 2025):

| Old Technology | New equivalent |
|---|---|
| Future | Realistic, prioritize on |
| ShadowMap | Soft, prioritize on |
| Voxel | Soft, prioritize off |

## Atmosphere
[Atmosphere](https://github.com/Roblox/creator-docs/blob/main/content/en-us/environment/atmosphere.md) gives depth and hides distant pop-in (**Official**).
- **Density:** how much air blocks the view. **Offset:** how strongly silhouettes show against the sky.
- **Haze** and **Color:** the mood tint. **Glare** needs Haze above 0. **Decay** needs Haze and Glare above 0.
- **StartDistance:** keeps nearby space clear. The docs example uses 250.

Match the lower half of the skybox to the far terrain colour so the horizon blends.

## Post-processing
[Effects](https://github.com/Roblox/creator-docs/blob/main/content/en-us/environment/post-processing-effects.md) under Lighting affect everyone; under the Camera they affect one player.

| Effect | Good use | Overuse symptom |
|---|---|---|
| ColorCorrection | Region mood; damage flash | Crushed blacks on phones |
| Bloom | Neon, magic | Washed-out UI and sky |
| DepthOfField | Menus, cutscenes | Blurry gameplay |
| SunRays | Outdoor mood | Glare hides enemies |
| Blur | Behind menus | Motion discomfort |
| ColorGrading | Retro or default tone | Colours shift late in production |

## Recipes

### Warm outdoor dusk (**Official** [tutorial](https://github.com/Roblox/creator-docs/blob/main/content/en-us/tutorials/use-case-tutorials/lighting/enhance-outdoor-environments.md))
- Realistic; both environment scales 1; ClockTime 17
- Ambient and OutdoorAmbient `156,136,176`
- Atmosphere Density 0.272, Haze 1, Color `85,78,54`
- Campfire PointLight: Range 48, Brightness 2, Color `255,179,73`, Shadows on

### Cosy cabin interior (**Official** [tutorial](https://github.com/Roblox/creator-docs/blob/main/content/en-us/tutorials/use-case-tutorials/lighting/enhance-indoor-environments.md))
- ClockTime 15.6; GeographicLatitude 323; Ambient `83,70,57`
- Atmosphere Density 0.5; SunRays Intensity 0.023, Spread 0.266
- Candle PointLight: Brightness 0.7, Color `255,202,156`
- Lamp SpotLight: Angle 140, Brightness 4, Range 12
- ExposureCompensation 0.5; ColorCorrection Contrast 0.05, Saturation 0.1
- Walls at least 1 stud thick to stop light leaks (the sample uses 2.5)

### Starting points to tune (this KB's suggestions, untested)
| Look | Style | ClockTime | Ambient | Atmosphere | Extra |
|---|---|---|---|---|---|
| Bright simulator | Soft | 14 | `140,140,150` | Density 0.25, pale blue | Saturation +0.1 |
| Classic studs | Soft | 14 | `128,128,128` | Very light | Retro tonemapper |
| Horror interior | Realistic | 0 | `25,28,38` | Density 0.4, gray-blue | Saturation -0.2 |
| Neon city | Realistic | 0 | `45,40,70` | Density 0.35, violet | Light bloom |

## Lead players with light
1. Mark the critical path with the brightest or warmest spot in each view.
2. Give interactables one repeated light colour.
3. Contrast regions. Roblox's FPS map lesson pairs [golden-hour exteriors with cool blue interiors](https://github.com/Roblox/creator-docs/blob/main/content/en-us/videos/how-to-polish-a-3-lane-fps-map-on-roblox.md) (Feb 2026, **Official**).
4. Change region lighting on the client with short tweens, so players in different areas see different moods.

## Horror without losing players
- Keep enough ambient to see walls and floor. Use contrast and sound for fear.
- Give the flashlight a wide, soft cone; test at arm's length on a phone in a bright room.
- Add a brightness slider that adjusts ExposureCompensation locally.
- Do not stack legacy fog, dense Atmosphere and smoke. One developer reports an [overloaded fog trick that looks fine on PC but renders completely dark on mobile](https://devforum.roblox.com/t/overloading-fog-makes-mobile-unplayable/4059222) (**Community**); a reply suggests disabling it on mobile and using ColorCorrection instead.

## Performance
From the [performance guide](https://github.com/Roblox/creator-docs/blob/main/content/en-us/performance-optimization/improve.md) (**Official**):
- Limit the number, Range and Angle of local lights, especially shadow-casting ones.
- Turn CastShadow off on small and moving parts where nobody will notice.
- Shadows switch off below quality level 4, so never hide a clue only in shadow.
- More Brightness [does not extend a light's Range](https://github.com/Roblox/creator-docs/blob/main/content/en-us/effects/light-sources.md).
- The lowest quality level still draws [at least 500 studs](https://github.com/Roblox/creator-docs/blob/main/content/en-us/performance-optimization/design.md); do not assume distance hides unfinished areas.

## Checklist
- [ ] Path and exits visible at lowest quality level
- [ ] Checked on a real phone
- [ ] No light leaks at wall joins
- [ ] White UI text readable against sky and bright floors
- [ ] No flashing that repeats rapidly
- [ ] Preset values recorded in the [style guide](choosing-and-documenting-a-style.md)

## Gaps
- No official figure for how many shadowed lights a low-end phone can handle was found. Measure your scene.
- Reports of darker mobile rendering are community-only, with no confirmed cause.

## Sources
Official creator-docs pages linked above. DevForum items are search snippets only.
