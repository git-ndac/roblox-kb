# Colour and attention: Pixar's approach, applied to the whole game

Researched 28 December 2026. Most sources were opened on 27 Dec 2026; the few that could only be read as search excerpts are marked †. Claims about Roblox come from its docs, read in full. The game system below is this knowledge base's adaptation, not something Pixar published.

## Key takeaways
- **Contrast guides the eye, not any particular colour.** A bright object only stands out if its surroundings are quiet.
- **Give each loud colour one meaning** and use it nowhere else: world, UI, effects, map and store page.
- **Plan colour over time.** Let the world lose colour before danger and regain it at safety.
- **Films control the camera. You don't.** Your signals must work from any angle, so back colour with light, movement, shape and sound.
- **Test in greyscale.** If the important thing disappears, colour was doing all the work.

## What Pixar does

| Idea | Example | Source |
|---|---|---|
| Colour has two jobs: set emotion and steer where people look | Taught in Pixar's own lesson, using *Up* | [Khan Academy, Pixar in a Box](https://www.khanacademy.org/partner-content/hass-storytelling/storytelling-pixar-in-a-box/ah-piab-visual-language/v/color-visual)† |
| Light tells you where to look | Core purpose of lighting | [The Science Behind Pixar](https://sciencebehindpixar.org/pipeline/lighting) |
| Plan the whole film's colour first, as one strip of abstract colour blocks | Ralph Eggleston's colour script for *Toy Story*, in chalk pastel on black paper | [ColorSift](https://colorsift.com/articles/pixar-color-scripts-mapping-movie-emotion) |
| Plan with shapes, not detail | Lou Romano's *The Incredibles* script used flat, abstract blocks of colour | [MoMA](https://www.moma.org/audio/playlist/192/2575)† |
| Let one colour belong to one thing | A pink linked to Ellie in *Up* fades with the sunset | [Khan Academy](https://www.khanacademy.org/partner-content/hass-storytelling/storytelling-pixar-in-a-box/ah-piab-visual-language/v/color-visual)† |
| Saturation follows emotion | *Up* starts rich, drains after Ellie's death, then returns | [SlashFilm](https://www.slashfilm.com/503975/cool-stuff-lou-romanos-color-script-for-pixars-up/) |
| Separate worlds by temperature | *Ratatouille*: where the rats live is cool, yet Sharon Calahan kept warm tones in the dark | [AWN](https://www.awn.com/print/animationworld/ratatouille-pixar-style-bon-app-tit) |
| Hold colour back when it matters | On *Coco*, Danielle Feinberg describes cutting some serious scenes to one or two colours | [CU Independent](https://cuindependent.org/2017/11/13/boulder-shines-pixar-coco-arts/)† |
| Separate the subject from its background | Bright light behind a character outlines it | [Pixar RenderMan training](https://renderman.pixar.com/only-a-dream) |

Fan articles often give exact saturation percentages for Pixar films. No reliable source was found for those, so they are left out.

### Does it hold up outside film?
- Vision research finds that one differently coloured item is found quickly even in a crowd, but **the effect weakens when nearby colours are similar** ([summary in Frey et al. 2011](https://www.frontiersin.org/journals/human-neuroscience/articles/10.3389/fnhum.2011.00036/full)). Researchers disagree on how automatic it is.
- Differences in brightness and size also attract attention ([study](https://link.springer.com/article/10.1007/s00426-006-0077-z)†).
- Level designers warn that [the more things compete for attention, the less each one gets](https://www.gamedeveloper.com/design/level-design-lesson-17-color-contrast).
- Roblox gives the same advice: make a point of interest [contrast with its environment](https://github.com/Roblox/creator-docs/blob/main/content/en-us/tutorials/use-case-tutorials/vfx/create-volcanoes.md), and [movement stands out when everything else is still](https://github.com/Roblox/creator-docs/blob/main/content/en-us/tutorials/curriculums/core/building/create-basic-visual-effects.md) (**Official**).

## The system

### 1. Split colour into quiet, support and loud
| Tier | Share of the view | Saturation | Used for |
|---|---|---|---|
| Quiet | About 75% | Low | Ground, buildings, sky, scenery |
| Support | About 20% | Medium | Region identity, landmarks, props |
| Loud | 5% or less | High | Goal, danger, reward, player |

The shares are starting points to judge by eye, not measured rules.

### 2. Give each loud colour one job
Four or five roles are plenty. An example for the storm-chasing game:

| Role | RGB | Lightness (0-100) | Also signalled by |
|---|---|---|---|
| Ground (quiet) | `104,112,92` | 46 | Nothing |
| Goal and data | `90,225,235` | 83 | Slow pulse, ring shape, rising tone |
| Danger | `235,45,95` | 52 | White core, triangle, fast flash, low sound |
| Safe, home | `255,205,120` | 85 | Steady glow, house shape |
| Player's crew | `240,140,50` | 68 | Truck silhouette |

**This example shows why testing matters.** Danger is vivid, but its lightness is close to the ground's (52 against 46), so in greyscale it nearly vanishes. Goal and Safe are also nearly equal. That is why every role has a second signal.

Keep the values in one file, [ColorRoles.luau](code/ColorRoles.luau). World, UI and effects all read from it.

### 3. Write a colour script for the session
Do this before building the map. One row per stage:

| Stage | Feeling | Light | World colour | Loud colour on show |
|---|---|---|---|---|
| Garage | Safe, ready | Warm, soft | Full | Safe, Crew |
| Open road | Curious | Clear, slightly cool | Normal | Goal, far away |
| Approaching | Uneasy | Darker, greenish | Draining | Goal |
| In the storm | Fear | Dark, brief white flashes | Almost grey | Danger, Goal |
| Escape | Relief | A gap of warm sky ahead | Returning | Safe |
| Banking data | Pride | Warm | **Richest moment** | Goal turns into reward |

Paint each row as a simple block of 3-4 colours, side by side. If you can't tell the stages apart, players won't either.

## Apply it everywhere

### World and level design
- Build in grey first. Then colour **only** what the player needs, and see if a stranger finds the way.
- Put the strongest contrast at the goal, and make the route to it a series of smaller ones.
- Give each region one main colour, so players can say "meet in the red canyon".
- Mark climbable or usable things consistently. Yellow paint is highly visible, but [players may find it immersion-breaking](https://en.wikipedia.org/wiki/Yellow_paint_debate), so prefer a believable object: cloth, rope, a lamp or worn edges.
- Never use a loud colour for decoration. One cyan flower patch weakens every cyan goal.

### Lighting and weather
- Warm light means safety, cool light means exposure. Keep that promise.
- Put light **behind** important objects so their outline reads.
- Drain colour with a client-side `ColorCorrectionEffect`. Start around `Saturation` -0.3 at full danger; -1 is greyscale. Change it over seconds.
- Remember it also drains your Goal and Danger colours. Keep those bright and moving so they survive it.
- Shadows turn off at low quality levels, so never rely on shadow to point the way.

### Characters, vehicles and items
- Keep players and vehicles more saturated and lighter or darker than the ground, so they read at phone size.
- Put the most contrast where players should look: a creature's eyes, a boss's weak spot, the truck's sensor dish. Roblox's team did this with [glowing eyes on a dark creature](https://github.com/Roblox/creator-docs/blob/main/content/en-us/resources/beyond-the-dark/custom-characters.md) (**Official**).
- For rarity, change shape and effect as well as colour.
- Players choose their avatars, so you can't control their colours. Use an outline, marker or team item.

### Effects
- Colour by meaning, not by type. A dangerous lightning strike uses Danger; harmless background lightning is pale and dim.
- Bright centre, coloured edge. This keeps the hue readable against any sky.
- Only one large bright effect at a time. Dim other players' effects.
- `Highlight` is for the current target only, not every interactable.

### Interface
- One loud button per screen, for the action the player most likely came to do. Everything else is quiet.
- Use the **same** Goal colour on the objective text, map marker, world beacon and button.
- Keep Danger for real danger. Don't use it on sale badges or permanent notification dots.
- Put text on a solid dark or light panel. The example text on its panel has a contrast of about 15 to 1; the usual web guideline for small text is at least 4.5 to 1.
- Store UI colours as [style tokens](https://github.com/Roblox/creator-docs/blob/main/content/en-us/ui/styling/index.md) so one change updates every screen.

### Minimap
- Make the map itself the quietest thing on screen: two or three dull tones.
- Show type by **icon shape**, level by **size and number**, and danger by colour. Don't ask colour to carry all three.
- Only the disaster being tracked pulses.

### Rewards and big moments
- Save one look for the best rewards and never show it elsewhere.
- Go quiet first: a brief dim before the reveal makes it feel brighter without a bigger effect.
- After a big moment, return to calm. Constant intensity stops feeling intense.

### First five minutes
- For the first minute, show **one** loud colour in the world: the Goal.
- Introduce Danger the first time something can hurt the player, and make the first example obvious.

### Icon, thumbnails and trailer
- One subject, one loud colour, a quiet background. Check it at about 100 pixels wide.
- Use the game's real palette, so the first screen matches what players clicked.

### Shop
- Highlight a purchase because it suits the player, not with Danger colours or fake urgency. See [ethical monetization](../05-monetization-and-growth/pricing-and-ethical-monetization.md).

## Accessibility
- Over 5% of people have some form of colour blindness ([Official](https://github.com/Roblox/creator-docs/blob/main/content/en-us/production/publishing/accessibility.md)). **Never use colour alone.** Add shape, position, text, sound or movement.
- Avoid red against green as the only difference between safe and unsafe.
- Avoid rapid full-screen flashing, including lightning. Offer a setting to reduce it.
- Let players raise brightness without losing the mood.

## Five quick tests
Run them on screenshots from real play, on a phone.
1. **Greyscale:** can you still find the goal and the danger?
2. **Blur:** squint or blur the image. The first thing you notice should be the most important thing.
3. **Three seconds:** show a stranger the image, hide it, and ask what they'd do next.
4. **Turn around:** face a random direction. Is there still a clue about where to go?
5. **Sunlight:** check the screen outdoors at normal brightness.

For a greyscale view while playtesting, run this in the client's command bar. It affects only your screen:

```lua
local test = Instance.new("ColorCorrectionEffect")
test.Name = "GreyscaleTest"
test.Saturation = -1
test.Parent = workspace.CurrentCamera
-- remove it with: workspace.CurrentCamera.GreyscaleTest:Destroy()
```

It tests the 3D world. For UI, use a greyscaled screenshot or your phone's greyscale setting.

## Prompt for Claude Code
> Review this screen or area against `03-art-and-ui/color-and-attention.md`. List every loud colour and what it means. Flag colours used for two meanings, anything loud that isn't Goal, Danger, Safe, Reward or Player, and any signal that relies on colour alone. Suggest the fewest changes. Quieten the surroundings before making the target brighter. Read colours only from `ColorRoles`.

## Common mistakes
- Making the goal brighter when the real problem is a noisy background
- A rainbow interface where every button wants attention
- Copying a film's palette and skipping its restraint
- Grading the whole game at the end, so signals tuned earlier stop working
- Using the Goal colour on something that can't be used

## Gaps
- Pixar's lessons, interviews and art books couldn't be opened here. The best next step is watching the free Pixar in a Box colour and lighting lessons.
- No test was found showing that colour guidance improves retention in Roblox games.
- The example palette hasn't been seen in Studio or on a phone.

## Related
[Lighting](lighting-and-atmosphere.md) · [Choosing a style](choosing-and-documenting-a-style.md) · [UI and UX](ui-ux.md) · [Living maps](living-maps.md) · [Discovery and store page](../05-monetization-and-growth/discovery-and-store-page.md)
