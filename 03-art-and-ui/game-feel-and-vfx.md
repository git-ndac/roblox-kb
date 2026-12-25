# Game feel and VFX

## Key takeaways
- Answer every input at once in at least two channels: motion, sound, particles, UI, haptics or camera.
- Separate "I heard your tap" (instant, local) from "it worked" (after the server confirms).
- Scale feedback to importance. If common actions shake the screen, rare rewards feel flat.
- Use particle bursts, not constant streams. Overlapping transparency hurts phones most.
- Respect reduced motion, and never let an effect hide the threat.

## Feedback map
Fill one row for each verb in the game.

| Moment | Motion / camera | Particles / light | Sound | UI / haptic |
|---|---|---|---|---|
| Tap accepted | Button squash, wind-up starts | None | Soft click | UIClick |
| Common hit | Target recoil | Small burst | Short impact | Damage number |
| Critical or kill | Brief hit stop, small shake | Larger burst, light flash | Layered impact | Collision haptic |
| Pickup | Item flies to player | Sparkle | Rising chime | Counter pops |
| Rare reward | Slow reveal | Unique colour and shape | Loudest sting | Banner |
| Failure | Small sideways shake | None | Low, short tone | Reason in words |

- Structure adapted from [roblox-feel-audio-vfx](https://github.com/RoDesignerAI/roblox-skills/blob/main/plugins/roblox-skills/skills/roblox-feel-audio-vfx/SKILL.md) (**Community**).
- [Time contact feedback to actual contact, and success feedback to the confirmed result](https://github.com/guus6457/roblox-game-feel) (**Community**).

## Starting values
All **Community**; tune by feel.

| Technique | Start | Note |
|---|---|---|
| Hit stop | [0.05 s critical, 0.08 s kill; at most 0.25 s per second](https://github.com/RoDesignerAI/roblox-skills/blob/main/plugins/roblox-skills/skills/roblox-feel-audio-vfx/SKILL.md) | One blog suggests [0.04-0.06 s](https://astanahub.com/en/blog/sekret-khitov-v-roblox-chto-takoe-sok-skriptera) (search snippet only) |
| FOV punch | [+2 to +4 degrees](https://github.com/RoDesignerAI/roblox-skills/blob/main/plugins/roblox-skills/skills/roblox-feel-audio-vfx/SKILL.md) | One script should own FOV |
| Ultimate FOV | [Widen 10-20° over 0.6-1.5 s, release in 0.15-0.25 s](https://github.com/adnvli/vfxskill/blob/main/references/vfx-camera-world.md) | Reserve for big moves |
| Shake | Trauma value, squared, linear decay | Combine by maximum, not sum |
| UI pop | UIScale up slightly, settle in under 0.2 s | This KB's suggestion |
| Repeated sounds | [±3% random pitch](https://github.com/RoDesignerAI/roblox-skills/blob/main/plugins/roblox-skills/skills/roblox-audio/SKILL.md) | Stops the machine-gun effect |

## Camera
- Shake only for the local player's own actions or nearby large events.
- Prefer small rotation over position. Undo last frame's offset before adding the next, or [the view drifts](https://github.com/adnvli/vfxskill/blob/main/references/vfx-camera-world.md).
- [RbxCameraShaker](https://github.com/Sleitnick/RbxCameraShaker) (MIT, last updated 2023) has ready presets.
- Provide a shake slider. Turn shake and FOV punches off when `ReducedMotionEnabled` is true ([accessibility](https://github.com/Roblox/creator-docs/blob/main/content/en-us/production/publishing/accessibility.md), **Official**).

## Animation
1. **Anticipation, action, recovery.** Keep player wind-ups short and enemy wind-ups readable.
2. Fire hits, footsteps and trails from [animation events](https://github.com/Roblox/creator-docs/blob/main/content/en-us/animation/index.md) (**Official**), not guessed delays.
3. Set priorities so action animations override movement.
4. Ease UI and props with tweens or springs. Linear motion looks mechanical.
5. Add secondary motion (cape, ears, bobbing pickups) after timing feels right.

## Build a VFX hit in layers
1. **Core flash:** bright, tiny, 1-3 frames.
2. **Shape:** ring, slash or star that tells players which ability it was.
3. **Debris or sparks:** short, outward, gravity.
4. **Residue:** faint smoke or scorch, low count.
5. **Light:** one short-range PointLight fading quickly.
6. **Sound:** transient first, body second.

Design rules from a study of [published Roblox effects](https://github.com/adnvli/vfxskill/blob/main/references/vfx-design.md) (**Community**):
- Around five colours, often one hue. Saturated energy, desaturated matter.
- Basic skills are small and short. Ultimates are staged: charge, release, aftermath.
- Size impacts for the real camera distance, not the editor view.

## Particle settings
[ParticleEmitter docs](https://github.com/Roblox/creator-docs/blob/main/content/en-us/effects/particle-emitters.md), **Official**:

| Fact | Meaning for you |
|---|---|
| 400 particles/s per emitter; 100 on mobile | Effects must work at a quarter density |
| Lifetime at most 20 s | Loop long ambience |
| Overlapping transparent particles cost fill rate | Fewer, better-shaped particles |
| LightEmission 1 is additive | Black areas of a grayscale texture vanish |
| Flipbooks 2×2, 4×4, 8×8 or custom, at most 30 fps | Shut off on low-memory devices |

- Use `Emit(n)` for impacts and leave Enabled off.
- Fade Transparency in and out so particles do not pop.
- The effect must still read [with flipbooks off](https://github.com/RoDesignerAI/roblox-skills/blob/main/plugins/roblox-skills/skills/roblox-feel-audio-vfx/SKILL.md) (**Community**).

## Other tools
- **Beam / Trail:** lasers, slashes, speed lines.
- **Highlight:** selection and team outlines. The limit is [255 per client](https://github.com/Roblox/creator-docs/blob/main/content/en-us/effects/highlighting.md) and extras fail silently, so reuse a few.
- **HapticEffect:** [presets](https://github.com/Roblox/creator-docs/blob/main/content/en-us/input/mobile.md) for UI hover, click, notification, explosion and collision (**Official**). Keep pulses short and optional.
- **ColorCorrection flash:** damage or impact. Avoid rapid repeats.

## Readability and performance rules
- Give enemy attacks one reserved colour and shape that players' own effects never use.
- Reduce or hide other players' effects in crowded fights.
- Play cosmetic effects on clients. Send the event, not the particles.
- Pool and reuse emitters; clean up anything temporary, including looping shakes.
- Check at lowest and highest quality levels.

## Polish order for a small team
1. Input response and movement
2. Sound on the five most common actions
3. Hit or pickup reaction
4. UI press states and counters
5. Rare reward moment
6. Camera effects
7. Ambient life

This order is this KB's recommendation.

## Common mistakes
- Success effects before the server agrees, then a rollback.
- Several scripts changing FOV or shake at once.
- Smoke that hides the fight.
- Same reward effect for common and legendary.
- Hit stop that freezes the whole server rather than local visuals.

## Gaps
- Timing values come from individual authors. No controlled Roblox test linking them to retention was found.
- The mobile particle cap is documented, but no official total-per-scene budget was found.

## Sources
- Official creator-docs pages linked above.
- Community, opened: [vfxskill](https://github.com/adnvli/vfxskill) (MIT, Oct 2026), [roblox-skills](https://github.com/RoDesignerAI/roblox-skills) (MIT, vendor-linked, Dec 2026), [roblox-game-feel](https://github.com/guus6457/roblox-game-feel) (MIT), [RbxCameraShaker](https://github.com/Sleitnick/RbxCameraShaker) (MIT, 2023).
