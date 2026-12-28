# Icon and thumbnail patterns

## Key takeaways
- **No measured look clearly separated games that kept their players from games that faded.** Nothing here supports "bright thumbnails win".
- Genres do look different. Survival images are the darkest, so a clear bright subject stands out there.
- The strongest images we saw have one subject, one threat or goal, and one colour contrast.
- Never put a countdown over a new game's icon. It hides what the game is.

Image specs, content rules and testing advice are in the [store page guide](../../05-monetization-and-growth/discovery-and-store-page.md).

## Layouts worth trying
From images we viewed. These are ideas to test, not proven winners.

| Layout | How it works | Examples | Good for |
|---|---|---|---|
| Small hero, huge threat | Hero low and in front; threat fills the top or back | art-012, art-058, art-013 | Storm, bait |
| Before and after | Same camera in two gallery slots; one thing changes | art-001, art-046 | Storm, snowball |
| Split waterline | Deck above, danger below, in one frame | art-032 | Bait |
| Inside the vehicle | Pillars frame the road or hazard; hands show the job | art-018, art-008, art-028 | Storm |
| Looking down | Your own feet, then the drop | art-038 | Bait |
| Warm shelter, cold world | Lit cabin with faces, blue outside | art-057, art-013, art-029 | Ferry, storm |
| Low vehicle shot | Camera near the ground, body tilted, dust flying | art-020, art-022 | Storm |
| Show the mechanic | One highlighted object and a pointer | art-031, art-055 | Ferry |
| Three verbs | One word per gallery image, in play order | art-034, art-010 | Any |
| Repeating template | Fixed frame or pose, new content each update | art-053, art-036, art-035 | Updates |

## What we counted by eye
94 games, 356 images, tagged by one viewer in [image-tags.csv](image-tags.csv). A game counts if any of its images shows the feature. **The games were picked by hand, so don't read these as Roblox-wide shares.**

| Feature | Games of 94 |
|---|---|
| Game name or logo | 42 |
| Vehicle or vessel as the main subject | 34 |
| Default-looking Roblox avatar | 33 |
| Christmas dressing | 32 |
| Something much larger than the character | 30 |
| Exaggerated scared, angry or manic face | 24 |
| At least one image that looks in-engine | 21 |
| Caption beyond the name | 21 |
| First-person hands or cab | 16 |
| Money, odds or a number as a hook | 10 |
| Red arrow | 10 |
| Side-by-side comparison | 4 |

**What this suggests**
- Default avatars, red arrows and shocked faces are common in this sample, so they won't make a new game look distinctive.
- Only 21 games had an image that looked in-engine. One honest gameplay image could help set expectations.
- Several games use one art style for the icon and another in the gallery (art-040, art-061, art-048). It makes the promise confusing.

## What the measurements show
The tracker measures brightness, colour and clutter for each icon and first gallery image. We compared groups with a shuffle test: mix up the labels 5,000 times and see how often chance alone gives a gap this large. Results are adjusted for running many tests at once.

### Games that held and games that faded
We set these rules before looking at any image measure:
- **Window:** 6 October to 23 December 2026.
- **Included:** best 7-day average of 1,000+ players, ending at least three weeks before the window closed.
- **Held:** last 7 days at 50% or more of that peak. **Faded:** 20% or less.

| Measure (middle game) | Icon: held (412) | Icon: faded (145) | Gallery: held (423) | Gallery: faded (154) |
|---|---|---|---|---|
| Brightness | 0.49 | 0.49 | 0.48 | 0.51 |
| Saturation | 0.48 | 0.52 | 0.47 | 0.52 |
| Colourfulness | 0.54 | 0.57 | 0.48 | 0.57 |
| Contrast | 0.45 | 0.45 | 0.40 | 0.40 |
| Clutter | 0.21 | 0.21 | 0.21 | 0.23 |

**Result: no reliable difference.**
- **Icons:** none of nine measures passed.
- **Gallery images:** one of nine passed. Faded games were slightly more colourful (adjusted p = 0.03, borderline: a run with 2,000 shuffles gave 0.05), and the groups overlap almost completely.
- **Within genre:** when labels were shuffled only within the same genre, nothing passed in icons or gallery images. The colour gap may just reflect which genres fade faster.

### Genres and styles
Genre differences are bigger than chance on all nine measures, but modest. Genre accounts for about 11% of the variation in icon brightness.

| Genre | Icons | Brightness | Colourfulness | Clutter |
|---|---|---|---|---|
| Survival | 116 | 0.32 | 0.39 | 0.17 |
| Adventure | 74 | 0.41 | 0.42 | 0.19 |
| Shooter | 58 | 0.46 | 0.57 | 0.18 |
| Sports & Racing | 45 | 0.50 | 0.60 | 0.21 |
| Simulation | 472 | 0.51 | 0.66 | 0.23 |
| Obby & Platformer | 70 | 0.52 | 0.72 | 0.21 |

Styles also differ, as you'd expect. This is partly circular, because an AI gave the style labels by looking at these same images.

| Style | Icons | Brightness | Colourfulness | Clutter |
|---|---|---|---|---|
| Dark / gritty | 64 | 0.24 | 0.35 | 0.15 |
| Realistic | 101 | 0.43 | 0.43 | 0.20 |
| Anime | 48 | 0.48 | 0.51 | 0.25 |
| Classic studs | 36 | 0.50 | 0.54 | 0.18 |
| Voxel | 32 | 0.51 | 0.72 | 0.22 |
| Stylized | 204 | 0.52 | 0.58 | 0.21 |
| Bright simulator | 145 | 0.53 | 0.78 | 0.23 |

Low-poly and meme styles had too few games to compare.

### Countdown icons
At least 54 of 1,442 icons showed a white hourglass with a countdown or "NOW" over darkened art when captured. That includes 7 of the 174 games averaging 10,000+ players. We left them out of every icon comparison, because they measure the overlay instead of the art.

## Limits
- **Not a random sample.** The tracker saves images for the biggest games in each category plus a few fast risers. Faded games are under-represented: 21% of the games with images, against 43% of all tracked games that passed the same 1,000-player bar.
- **Images were saved after the outcome.** Icons change often, so a faded game's current icon may not be the one it had at its peak.
- **Christmas** affects many of them.
- **Averages miss meaning.** The measures can't see whether an image is clear, funny or honest. That may matter more.
- **No click data.** These numbers say nothing about how many people clicked.

Repeat it with `python3 -I analyze_images.py <path to tracker clone> 5000`. It takes a few minutes.

## Checklist for your own icon
- [ ] At 150×150, a stranger can name the subject and the danger or goal
- [ ] One subject takes most of the frame
- [ ] Subject and background still separate in greyscale
- [ ] It doesn't look like its closest rival when placed side by side
- [ ] Everything shown is in the game
- [ ] Icon and first gallery image look like the same game
- [ ] No countdown, price or rarity claim

## Sources
[roblox-trend-tracker](https://github.com/Sirrseals03/roblox-trend-tracker), commit `4366c3b` (no licence stated). Measures: [tracker/thumbs.py](https://github.com/Sirrseals03/roblox-trend-tracker/blob/main/tracker/thumbs.py).
