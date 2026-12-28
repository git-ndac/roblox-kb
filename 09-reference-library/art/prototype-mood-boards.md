# Prototype mood boards

## Key takeaways
- Four starting looks for the top concepts: storm chasing, ferry balancing, a player as bait, and snowball.
- Each board has one main colour, one hero colour, a camera height and a feeling, so the four prototypes stay visibly different.
- All use flat low-poly shapes, Soft lighting and small palettes, to suit a solo developer and weak phones.
- They are untested suggestions. Check each in a small beauty corner on a cheap phone before committing.

**These are suggestions, not findings.** Nothing here has been built or tested in Studio. Colours are starting points as RGB. Contrast figures use the web accessibility formula on the flat colours, before any lighting. Try each one in a small [beauty corner](../../03-art-and-ui/choosing-and-documenting-a-style.md) on a cheap phone.

All four use flat low-poly shapes, Soft lighting and small palettes, because those suit a solo developer and weak phones. IDs refer to [index.csv](index.csv).

## 1. Storm chasing
**In one line:** a small, toy-like orange truck under a very big sky.

| Use | RGB |
|---|---|
| Storm cloud | `72,82,104` |
| Bright gap at the horizon | `206,210,190` |
| Fields | `104,110,64` |
| Road | `58,60,66` |
| Truck | `240,140,50` with a `245,240,225` roof stripe |
| Data and goals | `90,225,235` |
| Safe hub | `255,205,120` |
| Danger | `235,45,95` with a white core |

The last four match [ColorRoles.luau](../../03-art-and-ui/code/ColorRoles.luau). If you change one, change both.

- **Shapes:** boxy truck with a rounded nose and oversized roof gear. Flat land broken by tall landmarks: silos, water tower, radio mast.
- **Show the storm type by outline, not colour:** thin leaning rope, clean cone, wide wedge; flat-topped cloud with bright forks; low rolling wall for dust.
- **Lighting:** one preset per storm. Tornado: grey-green and dim, with the pale horizon gap. Lightning: blue-violet, with short flashes and an option to reduce them. Dust: brown `136,88,56` with short view distance.
- **Check the truck in dust.** Orange on that brown is only about 2 to 1. The pale roof stripe is about 5 to 1, so keep the stripe and headlights visible from every angle.
- **Upgrades:** each one should change the truck's outline (mast, dish, side plates), so other players can see progress.
- **Icon idea:** truck racing towards us, crew leaning from its windows, wide funnel behind, cyan probe light in the foreground.
- **Look at:** art-002 (storm outlines), art-021 (one bright vehicle), art-023 (farm landmarks), art-018 (in-cab map), art-013 (crew in windows), art-061 (sick sky).
- **Avoid:** the camcorder framing, armoured vehicles and avatar pose in art-001; dark trucks on dark ground (art-024); stacked fog, dense Atmosphere and smoke together.

## 2. Ferry balancing
**In one line:** a cheerful toy ferry having a terrible day.

| Use | RGB |
|---|---|
| Deep sea | `38,92,112` |
| Foam and shallow water | `86,160,168` |
| Overcast sky | `188,200,204` |
| Deck | `140,104,70` |
| Hull | `196,62,48` with a `245,238,220` rail and waterline |
| Cargo | `240,190,60` |
| About to slide | `230,70,110`, plus a wobble or icon |

- **Shapes:** short, wide, top-heavy boat. Each passenger type has its own outline (tall, round, wide), so weight is readable without labels.
- **Tilt:** keep the horizon, straight rails and deck planks in view. Without straight lines, players can't judge the angle.
- **Lighting:** bright overcast at the start, darker sea mid-crossing, warm harbour lights ahead as the goal.
- **Hull and sea are close in brightness**, so the cream waterline does the separating. Keep it.
- **Icon idea:** ferry seen from the front at a steep tilt, with three odd passengers sliding to one side.
- **Look at:** art-033 (front view), art-013 (warm boat, cold sea), art-057 (cosy cabin), art-047 (teamwork by outline), art-055 (linked colours).
- **Avoid:** realistic water; weapons on deck; making every passenger the default avatar.

## 3. A player as bait
**In one line:** one small warm light above something enormous.

| Use | RGB |
|---|---|
| Deep water | `10,30,52` |
| Mid water | `24,80,104` |
| Surface | `96,178,186` |
| Bait player | `255,150,60` |
| Deck | `120,92,72` with `255,214,140` lamps |
| Creature eyes and tells | `210,255,120` |

- **Shapes:** small rounded boat. Creatures begin as plain dark outlines, with one glowing feature each. Reveal detail only when they get close.
- **Two moods, one scene:** warm and cluttered on deck, cold and empty below. Join them with a visible rope.
- **Lighting:** water darkens in clear steps with depth. The bait player carries the only warm light, which is about 4 to 1 against mid water.
- **Tells:** give each creature its own eye spacing and blink pattern, not just a colour.
- **Icon idea:** split waterline. Worried crew above, grinning player on a hook below, one huge eye behind.
- **Look at:** art-037 (hidden eye, depth ruler), art-032 (split waterline), art-038 (looking down), art-059 (one light per threat).
- **Avoid:** the lying-on-the-dock pose in art-036; pure black water; gore or close-up teeth in store images; price and rarity text.

## 4. Snowball
**In one line:** a snow globe village, about to be flattened.

| Use | RGB |
|---|---|
| Sunlit snow | `236,240,246` |
| Snow in shade | `150,176,214` |
| Rolled track | `98,128,178` |
| Sky | `120,190,226` |
| Pines | `40,84,72` |
| Targets and houses | `214,58,60` |
| Small pickups | `240,180,60` |

- **The main problem:** a white ball on white snow has almost no contrast (about 1.1 to 1). Fix it with a blue-shaded underside, a dark track behind it (about 4 to 1) and colourful things stuck to it.
- **Shapes:** chunky toy houses, round trees, thick fences. Use four clear size steps, so players can judge what they can swallow.
- **Growth:** show size with stuck objects, camera distance and track width, not only a number.
- **Lighting:** low side sun for long blue shadows that reveal the slope.
- **Out of season:** swap snow for mud, dough or slime early on, to check the palette logic still works.
- **Icon idea:** enormous ball with a chair, a fence and a startled snowman stuck in it, tiny village below.
- **Look at:** art-046 (small to large), art-042 (visible track), art-043 (red on ice blue), art-044 (coloured shadows), art-045 (one silly idea).
- **Avoid:** a white sky; pale grey props; a ball with a face like art-046.

## Keep them apart
| | Storm | Ferry | Bait | Snowball |
|---|---|---|---|---|
| Main colour | Slate | Teal | Navy | Ice blue |
| Hero colour | Orange | Red | Warm glow | Whatever is stuck on |
| Camera height | Low, chasing | Above the deck | Below the surface | Behind and rising |
| Feeling | Awe | Comic panic | Dread, then laughter | Mischief |

## Sources
Original suggestions, informed by the entries cited above and by the [lighting guide](../../03-art-and-ui/lighting-and-atmosphere.md).
