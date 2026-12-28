# Living maps: motion, sound and reaction on a budget

Researched 28 December 2026. Nobody has played these games for this page. Most community and news sources were opened on 27 Dec 2026; those that could only be read as search excerpts are marked †. Roblox docs and sample code were read in full.

## Key takeaways
- **Give the world a cause.** The strongest examples let one thing, such as a storm, a fire or nightfall, change sky, light, sound and gameplay together.
- **Reaction beats decoration.** Ten bushes that rustle when you push through them say more than a hundred that only sway.
- **Sound is usually the cheapest life you can add.** Start there.
- **Animate only what is near the player, on the client, in one script with a hard cap.** [AmbientMotion.client.luau](code/AmbientMotion.client.luau) does this.
- **Keep background motion slow and small.** Movement draws the eye, so save the strongest for things that matter ([colour and attention](color-and-attention.md)).

## What strong examples do

| Example | What makes it feel alive | Borrow this |
|---|---|---|
| **The Mystery of Duvall Drive** (Roblox showcase, [Official](https://github.com/Roblox/creator-docs/blob/main/content/en-us/resources/the-mystery-of-duvall-drive/develop-a-moving-world.md)) | A storm drives swaying trees, leaves, fog, rain and lightning. Lightning is synced with sound and light, and skipped for players indoors | One cause, many effects. Check where the player is |
| **Duvall Drive sound** ([Official](https://github.com/Roblox/creator-docs/blob/main/content/en-us/resources/the-mystery-of-duvall-drive/design-dark-soundscapes.md)) | There is always a more interesting sound further away. Rain sounds different on glass, plastic and roofs | Use sound to pull players onward |
| **Beyond the Dark** (Roblox showcase, [Official](https://github.com/Roblox/creator-docs/blob/main/content/en-us/resources/beyond-the-dark/sound-design.md)) | One 2D sound bed plus 50 placed 3D sounds. Walking up to a waterfall turns the general bed down | Local sound replaces the bed; it doesn't pile on top |
| **DOORS** ([wiki](https://doors-game.fandom.com/wiki/Rush)†) | Lights flicker for about two seconds before Rush arrives | Make the room itself the warning |
| **99 Nights in the Forest** ([review](https://games.gg/99-nights-in-the-forest/)) | Quiet clearings under bright skies by day; at night shadows deepen and the campfire's glow becomes a safe haven that keeps the Deer away | Let the player's action visibly change the world |
| **Grow a Garden** ([guide](https://beebom.com/grow-a-garden-weather-events/)) | Rain boosts the Wet mutation (2x sale value); thunderstorms apply the Shocked mutation (100x price) | Weather that matters, not just weather you see |
| **Fisch** ([wiki](https://fischipedia.org/wiki/Weather)) | Weather changes each day and night cycle and affects which fish bite | Give players a reason to look up |
| **Adopt Me** ([guide](https://www.bloxb.com/news/how-to-master-the-different-weather-in-adopt-me-weather-needs-update)†) | Rotating weather transforms the whole map | Reuse one map with several moods |

The pattern across them is this page's interpretation: **the world changes, players notice, and it affects what they do.** No source measured how much any of this improves retention.

## The five layers
Build them in this order and stop when the map feels right.

### 1. Sound bed
- **Bed:** one quiet, looping, non-positional sound per region. The world should never be fully silent.
- **Spots:** positional loops on things that would make noise, such as a stream, generator or flag.
- **One-shots:** a bird, creak or distant thunder [at random gaps over the bed](https://devforum.roblox.com/t/ambientsorcery%E2%80%99s-tutorial-1-creating-compelling-environmental-audio/3507022). Try 10-30 seconds apart. Vary pitch slightly and never repeat the last clip.
- **Free variety:** layer two loops of different lengths. A 5-second and a 6-second loop only repeat together every 30 seconds ([Official](https://github.com/Roblox/creator-docs/blob/main/content/en-us/resources/beyond-the-dark/sound-design.md)).
- **Large sources:** turn on `SoundService.VolumetricAudio` and put the sound in an invisible part the size of the source, such as rain across a whole roof.
- **Priority:** use a sidechain compressor so gameplay sounds turn ambience down ([Official](https://github.com/Roblox/creator-docs/blob/main/content/en-us/sound/groups.md)).
- **Streaming trap:** a sound inside a 3D object stops when that object streams out. Keep region beds somewhere persistent ([Official](https://github.com/Roblox/creator-docs/blob/main/content/en-us/workspace/streaming/techniques.md)).

### 2. Wind and sky, mostly free
- Set [`Workspace.GlobalWind`](https://github.com/Roblox/creator-docs/blob/main/content/en-us/environment/global-wind.md). It moves terrain grass, dynamic clouds, `Fire` and `Smoke`, plus any particles with `WindAffectsDrag` on and `Drag` above 0. The docs include a gust script.
- It does **not** move your trees or props. Those need layer 3.
- Terrain water already ripples. Adjust `WaterWaveSize` and `WaterWaveSpeed` with the weather.
- Shift `ClockTime`, `Atmosphere` and cloud cover slowly.

### 3. Local motion
| Thing | Cheapest good method |
|---|---|
| Bushes, signs, lanterns, small branches | Tag "Sway" and use the script below |
| Waterfall, conveyor, light shaft | `Beam` with a scrolling texture |
| Fan, windmill, distant clouds | One client script rotating tagged objects, as in [Duvall Drive](https://github.com/Roblox/creator-docs/blob/main/content/en-us/resources/the-mystery-of-duvall-drive/develop-a-moving-world.md) |
| A few hero trees | Skinned mesh sharing one looping animation |
| Birds, fish, butterflies | Simple meshes on a looping path, client only, never a `Humanoid` |

Roblox's team used skinned trees sparingly because skinned meshes weren't being instanced, so each one cost more. The docs say to check whether that has changed.

### 4. Particles
- Dust in light shafts, falling leaves, fireflies, breath in the cold, spray at a waterfall.
- Low rate, long life, small on screen. Fade in and out so nothing pops.
- Put them where players stop: spawn, shops, viewpoints and doorways.

### 5. Reactions
Pick **five** for a first release:
- [ ] Bushes rustle and drop leaves when you push through
- [ ] Birds scatter when you run at them, then return later
- [ ] Footsteps change with `Humanoid.FloorMaterial`; dust on dirt, splashes in shallows
- [ ] Lamps turn on at dusk, and nearby ones flicker before danger
- [ ] Hanging signs and shutters bang in strong wind
- [ ] Shop bell rings; the shopkeeper turns to face you
- [ ] Your truck's headlights catch dust or rain
- [ ] The world keeps a mark of what you did: a repaired sign, a lit beacon

Two rules: react within a fraction of a second, and never react the same way every time.

## Without killing performance

### Budget
Starting limits for a cheap Android phone. These are this knowledge base's suggestions, so measure and adjust.

| Item near the player | Start at |
|---|---|
| Swaying parts | 60 at most, falling to 10 when frame rate drops |
| Looping ambient emitters | 5-8, each about 5-15 particles a second |
| Ambient creatures | 10-15 simple meshes |
| Playing 3D ambient sounds | 6-8 |
| Shadow-casting local lights | 1-2 |

A phone emits at most [100 particles a second per emitter](https://github.com/Roblox/creator-docs/blob/main/content/en-us/effects/particle-emitters.md), against 400 elsewhere (**Official**).

### Rules that matter most
Based on Roblox's [performance guide](https://github.com/Roblox/creator-docs/blob/main/content/en-us/performance-optimization/improve.md) unless marked.
1. **Client only.** The server sends "storm started, strength 3". Each client makes its own leaves. Tweening on the server sends property changes to every player every frame.
2. **One script, many objects.** Tag objects with CollectionService. Never put a loop inside each prop.
3. **Nearest first, with a hard cap.** Far objects stay still, and nobody notices.
4. **Reuse the same mesh and texture IDs.** Identical meshes can share one draw call. Decals, textures and particles batch poorly.
5. **Avoid stacked transparency.** Fog cards, leaves and smoke overlapping on screen are a common way to slow a phone.
6. **Decoration is inert:** anchored, with `CanCollide`, `CanTouch` and `CanQuery` off, and `CastShadow` off on small or moving pieces.
7. **Change emitters in steps.** Property changes on emitters can be expensive. Roblox's own weather sample changes rain rate in [ten steps](https://github.com/Roblox/resources/blob/main/experiences/weather-island/src/ServerScriptService/WeatherSystem/RainField.luau), not every frame.
8. **Don't guess a mover.** `BulkMoveTo` helps when moving parts is a proven bottleneck; setting `CFrame` is usually fast enough ([Official](https://github.com/Roblox/creator-docs/blob/main/content/en-us/reference/engine/classes/WorldRoot.yaml)). For grass, the SkinnedGrass author [measured bone transforms about 3-4x faster than `BulkMoveTo`](https://devforum.roblox.com/t/skinnedgrass-performant-interactive-foliage/3364812) (2,000 bones 0.99 ms vs 2,000 MeshParts 3.43 ms), though static MeshParts were slightly cheaper than static skinned meshes.
9. **Respect `GuiService.ReducedMotionEnabled`.**

### Rain and storms
Roblox's MIT-licensed [weather-island](https://github.com/Roblox/resources/tree/main/experiences/weather-island) sample is a strong starting point. It schedules storms, brings in clouds and wind before rain, and stops rain under roofs.

**Don't ship its default world rain to phones untested.** It covers about 750 × 750 studs with 30-stud cells at 80 particles a second each. That is 625 emitters asking for 50,000 particles a second across the map (own arithmetic from its settings). The same sample includes a lighter screen-space rain overlay. A sensible split:

| Device | Rain |
|---|---|
| Low quality or phone | Screen overlay, rain sound, a few splashes near the player |
| High quality | The above, plus a small grid of world rain around the camera |

### The sway and rustle script
[AmbientMotion.client.luau](code/AmbientMotion.client.luau) handles wind sway, player rustle with optional leaves and sound, streaming, reduced motion and automatic back-off.
- **Checked:** it compiles, and a test with stand-in Roblox objects confirmed the cap, distance limit, rustle, back-off and reduced-motion behaviour.
- **Not checked:** it has never run in Roblox Studio or on a phone.

### Test it
1. Stand in the busiest spot and record frame rate with all ambience **off**, then **on**. Do this on the phone.
2. If ambience costs more than about 2 ms a frame, turn layers off one at a time to find the cause.
3. Use [Scene Analysis](https://github.com/Roblox/creator-docs/blob/main/content/en-us/performance-optimization/scene-analysis.md) to see draw calls and triangles for particles, shadows and transparent objects.
4. Stand still for 60 seconds. Something should happen that you didn't cause.
5. Watch the scene with sound off, then listen without looking. Each should still feel alive.

## Example: the storm-chasing map
One value drives everything: **storm strength near this player, 0 to 1**, worked out on each client from the storm's position.

| Strength | Sky and light | Motion | Sound | Reactions |
|---|---|---|---|---|
| 0-0.2 | Clear, warm | Light sway | Birds, insects | Birds scatter from the truck |
| 0.2-0.5 | Clouds build, colour drains | Grass flattens, leaves cross the road | **Birds stop**, wind rises | Farm lights turn on, animals face away |
| 0.5-0.8 | Dark, greenish | Signs swing, dust blows | Gusts, metal rattling, distant siren | Shutters bang, power lines spark |
| 0.8-1 | Debris hides the horizon | Small props tear loose | Roar masks most sound | Truck shakes, radio breaks up |

Birds going quiet is the cheapest and probably the best cue here. It needs no graphics and tells attentive players to look up.

## Prompt for Claude Code
> Add ambient life to [area], following `03-art-and-ui/living-maps.md`. The cause is [storm / nightfall / tide]. Add one sound bed, three spot sounds, two particle effects and three player reactions. Client only, one controller, using CollectionService tags. Stay within the page's budget table. Respect reduced motion. Give me one switch that turns all ambience off so I can compare frame rates.

## Common mistakes
- Everything moving at once, so nothing stands out
- Identical props swaying in time with each other
- A 10-second bird loop that players notice by the third repeat
- Effects placed evenly across the map, not where players stop
- Adding life before the game is fun. In a prototype, use a sound bed and nothing else

## Gaps
- No developer interviews explaining ambience in the hit games were found. Those rows rest on wikis, guides and reviews.
- No official per-scene limit for emitters or ambient sounds on phones was found.
- The budget table needs a real phone test.

## Related
[Effect recipes](../09-reference-library/effects/effect-recipes.md) · [Game feel and VFX](game-feel-and-vfx.md) · [Audio and licensing](audio-and-licensing.md) · [Lighting](lighting-and-atmosphere.md) · [Low-end mobile](../04-engineering-and-tools/performance-low-end-mobile.md)
