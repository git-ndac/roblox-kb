# Feel and sound

## Key takeaways
- Keep shakes, sounds and rewards in tables, not inside each effect. Then one person can tune the whole game.
- Give speed lines and wind sound gaps. Bursts feel stronger than a constant stream and cost less.
- Show the reward only after the server confirms it.
- Scale impact sound with speed, with a short cooldown. That alone makes dropped cargo funny.
- Warn by sound first: phone players may not be looking at the danger.

General rules (hit stop, layers, starting values) are in [Game feel and VFX](../../03-art-and-ui/game-feel-and-vfx.md). This page adds sources with numbers and the prototype-specific moments.

## Numbers from Roblox's own samples
All **Official** code, MIT, in [Roblox/resources](https://github.com/Roblox/resources), read 27 Dec 2026.

| Moment | Values used | Sample |
|---|---|---|
| Speed lines | Start at 21 studs/s, full at 28; bursts 0.12-0.4 s, gaps 0.35-0.7 s; at most 55% opaque | [glass-lake](https://github.com/Roblox/resources/tree/main/experiences/glass-lake) |
| Repeated push sound | Pitch ±7%, volume ±15%, never the same sample twice | glass-lake |
| Ambience swells | 20-50 s of silence between, 5 s fades | glass-lake |
| Impact sound | Silent under 12 studs/s, full at 60, cooldown 0.15 s | [boneheads](https://github.com/Roblox/resources/tree/main/experiences/boneheads) |
| Camera smoothing | 0.12 s; snaps if over 30 studs away | boneheads |
| Rain overlay | Three depth layers of 90, 55 and 28 streaks; 1.25 s fade | [weather-island](https://github.com/Roblox/resources/tree/main/experiences/weather-island) |

These suit those samples. Copy the relationships first, then tune.

## Camera shake
- Duvall Drive stores shakes [as data: time, size, and who feels it](https://github.com/Roblox/creator-docs/blob/main/content/en-us/resources/the-mystery-of-duvall-drive/foundational-gameplay-systems.md) (**Official**).
- [SpringShaker](https://github.com/nilleniumrust/SpringShaker) (Apache-2.0, 2026) and [RbxCameraShaker](https://github.com/Sleitnick/RbxCameraShaker) (MIT, last pushed 2023) are ready options.

Suggested table for the storm game (0-1 trauma, untested):

| Event | Trauma | Who |
|---|---|---|
| Rough road | 0.1 | Occupants |
| Lightning within 60 studs | 0.5 | Nearby |
| Debris near miss | 0.4 | Occupants |
| Inside the core | Rising 0.3 → 0.7 | Occupants |
| Data banked | 0 | Nobody: relief should feel still |

## Rewards and progress
- Order: sound, burst, number, icons to the counter, count-up. Timings are in [recipe 6](effect-recipes.md#6-reward-burst).
- [spr](https://github.com/fraktality/spr) (MIT) springs UI and can change target midway, which suits counters that rise again before settling.
- [ParticleEmitter2D](https://github.com/Roblox/creator-docs/blob/main/content/en-us/ui/2D-particle-emitters.md) puts particles in the UI but is marked beta (**Official**). Keep a plain fallback.
- **Banking by escaping:** let unbanked data pulse and tick while in danger. On escape, stop the wind sound sharply, leave half a second of quiet, then pay. Our suggestion.
- **Level-up or new truck part:** hold the truck still, fit the part with one heavy clunk, then let the player drive at once.

## Moments for each prototype
Suggestions from this knowledge base, untested.

| Prototype | Moment | Feel |
|---|---|---|
| Storm | First sight of the funnel | Radio crackle, birds stop, sky darkens; no music |
| Storm | Filming | Viewfinder frame, REC dot, footage value climbing with closeness |
| Ferry | Tilt nearing the limit | Creak rises in pitch; cargo squeaks before it slides |
| Ferry | Crate overboard | Slow slide, a pause, one splash |
| Bait | Something is near | Bubbles stop; the crew sees the line twitch, the bait sees an eye |
| Snowball | Swallowing an object | Pop, small size bump, object stays visible on the surface |

## Carrying and physics comedy
- [Boneheads](https://github.com/Roblox/resources/tree/main/experiences/boneheads) (MIT) is Roblox's co-op sample with carry, charge and throw.
- [RagdollService](https://github.com/Brawldude2/RagdollService) (MIT, Oct 2026) and [ragdoll-system](https://github.com/LeoStormer/ragdoll-system) (MIT, Jul 2026) cover falling over.
- Give control back quickly. We suggest 1.5 s of ragdoll at most, or losing control stops being funny.

## Fishing bites and reeling
- [Fishing-Fight-System](https://github.com/DanieiR/Roblox-Fishing-Fight-System) (**no licence**: read only) sends just press and release. The server replays the fight from the same seed and judges it.
- A bite needs stages: hint, twitch, bite. With one sudden cue, players on slow phones lose unfairly.

## Sound layers for a storm
| Layer | Where | Changes with |
|---|---|---|
| Wind bed: two loops of unequal length | 2D | Distance to storm |
| Tornado roar | 3D at the funnel | Tier; add low rumble close up |
| Rain on roof, window, ground | 3D near the player | Shelter |
| Engine | 3D at the truck | Speed raises pitch |
| Loose objects: rattles, sign squeaks | 3D | Wind strength |
| Radio and siren | Truck, towns | Warning stage |
| Thunder | 2D or 3D | Delayed by distance |

- Unequal loops: Beyond the Dark's [6 s and 5 s loops make 30 s of variation](https://github.com/Roblox/creator-docs/blob/main/content/en-us/resources/beyond-the-dark/sound-design.md) (**Official**).
- Surface-specific rain: Duvall Drive has [different rain for car, window and roof](https://github.com/Roblox/creator-docs/blob/main/content/en-us/resources/the-mystery-of-duvall-drive/design-dark-soundscapes.md) (**Official**).
- Engine: Raycer simply moves one loop's playback speed from 0.17 to 1.42. Enough for a prototype.
- Inside the truck, cut high frequencies with `AudioEqualizer`. The cab should feel safer than it is.
- Lower everything slightly under a warning by using a compressor. Set limits on total loudness: a storm at full volume hides the reward.
- Phone speakers lose low rumble. Add a mid-range rattle that carries the same message.

### Warning ladder
| Stage | Sound | Also shown |
|---|---|---|
| Watch | Soft radio line | Minimap icon |
| Near | Repeating tone | Direction arrow |
| Now | Fast tone, rising | Ground marker, haptic |

Do not imitate a real emergency alert tone. Players may take it seriously, and some countries restrict it (check before use).

## Safe sound sources
- Use the Creator Store first, and check each item's page. Upload rules and licence notes: [Audio and licensing](../../03-art-and-ui/audio-and-licensing.md).
- IDs found in repositories are not automatically cleared for you. The [buildthomas/Rain](https://github.com/buildthomas/Rain) and [roblox-car-pipeline](https://github.com/NamedAhmed/roblox-car-pipeline) projects both list sound IDs: test them and confirm their source.
- Keep a list: ID, name, creator, where used, date checked.

## Claude skills for effects
- [roclicks-skills](https://github.com/zriptic/roclicks-skills) (MIT) includes frame-by-frame effect capture for review.
- [roblox-vfxmith](https://github.com/Frxctured/roblox-vfxmith) (repo MIT) has about 1,200 written effect cards. Its separate effect pack and gallery belong to their original creators, so use the text only.
- Read any skill before installing it.

## Sources
Linked inline.

## Gaps
- No sound was listened to.
- Suggested tables here are untested.
