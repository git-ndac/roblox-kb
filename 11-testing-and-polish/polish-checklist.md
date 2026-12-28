# Polish checklist

*Written and checked 27 Dec 2026. The items come from the linked pages and Roblox's [onboarding][onb] and [UI/UX design][uiux] pages. Where to draw the line is our judgement.*

## Key takeaways
- "Polished" here means: every **Must** passes and at least 80% of the **Should** items pass. The 80% is our judgement.
- Each item names who checks it. **Script**: `lune run scripts/check`. **Agent**: Claude through Studio MCP. **Human**: a person at a computer. **Phone**: a person on a real cheap phone.
- An agent can tick Script and Agent items. It must not tick Human or Phone items, and must never call the game fun.
- Run this before the first public release and before every big update. Record results the way `starter/TESTED.md` does: date, item, result.

## How to use it
1. Copy the tables into the game's repository as `POLISH.md`.
2. Mark each item pass, fail or n/a, with a note for every fail.
3. Fix the Must fails first. A Must can only be n/a if the game lacks that feature.
4. Agents: run the Script and Agent items, write the results, then list the Human and Phone items for the person.

## 1. First 60 seconds
Owner page: [onboarding](../01-design-and-loops/onboarding-first-minutes.md).

| Level | Item | Who |
|---|---|---|
| Must | Loading screen shows within a second and never looks frozen; a "still loading" message after 15 s | Agent |
| Must | The player can act (move, tap, collect) within 10 seconds of the loading screen closing | Human |
| Must | The first reward lands in the first minute | Human |
| Must | No wall of text; teaching by pointing and doing | Human |
| Should | A stranger who never saw the game reaches the core loop without help | Human |
| Should | The first goal is visible on screen without opening a menu | Agent |

## 2. Feedback
Owner page: [game feel and VFX](../03-art-and-ui/game-feel-and-vfx.md). Every row of its feedback map is filled for every verb.

| Level | Item | Who |
|---|---|---|
| Must | Every tap or click answers within one frame, in at least two channels (motion, sound, particles, UI) | Human |
| Must | "It worked" is shown only after the server confirms (coins update from server data) | Agent |
| Should | Rare rewards feel bigger than common ones: louder, longer, unique colour | Human |
| Should | Failure says why in words ("Need 50 coins") | Agent |

## 3. UI
Owner pages: [UI/UX](../03-art-and-ui/ui-ux.md), [input and devices](../10-game-systems/input-and-devices.md).

| Level | Item | Who |
|---|---|---|
| Must | Nothing under the top bar, the thumbstick or the jump button, on a small phone and a tablet | Agent (screenshot) + Phone |
| Must | Every button at least 44 px on phone | Agent |
| Must | Every menu can be closed with touch, Esc and gamepad B | Agent + Human |
| Must | Every action works on touch, keyboard and gamepad | Human |
| Must | No placeholder text, "TODO", "Label" or default Roblox fonts left in | Agent |
| Should | One font family, one corner radius, colours by role from the style guide | Human |
| Should | Every list has an empty state ("No pets yet: hatch one at the egg") | Agent |
| Should | Loading, error and disabled states look different from normal | Human |

## 4. Sound
Owner pages: [audio and licensing](../03-art-and-ui/audio-and-licensing.md), [audio implementation](../10-game-systems/audio-implementation.md).

| Level | Item | Who |
|---|---|---|
| Must | Every sound is one you have the right to use, with proof kept | Human |
| Must | Separate music and effects volume, saved between sessions | Agent |
| Must | The game is playable muted | Human |
| Should | Ambience in every area; the five most common actions have sound | Human |
| Should | Repeated sounds vary in pitch or sample | Agent |

## 5. Look and readability
Owner pages: [color and attention](../03-art-and-ui/color-and-attention.md), [lighting](../03-art-and-ui/lighting-and-atmosphere.md).

| Level | Item | Who |
|---|---|---|
| Must | The player character, threats and goals are readable against the background at phone size | Phone |
| Should | A greyscale screenshot still shows what matters | Agent (screenshot) + Human |
| Should | Lighting and sky chosen on purpose, not the default baseplate | Human |

## 6. Performance
Owner page: [performance on low-end mobile](../04-engineering-and-tools/performance-low-end-mobile.md).

| Level | Item | Who |
|---|---|---|
| Must | 15 minutes on a cheap 2–4 GB Android phone in the busiest area without a crash, overheating or a memory climb | Phone |
| Must | Streaming on; client code copes with missing parts | Script + Agent |
| Should | Steady frame rate (target 60 FPS, never under 30, our judgement) on the cheap phone | Phone |
| Should | Large textures 512×512 or smaller | Human |

## 7. Stability and data
Owner pages: [data persistence](../04-engineering-and-tools/data-persistence.md), [networking and security](../04-engineering-and-tools/networking-and-security.md), [testing and QA](testing-and-qa.md).

| Level | Item | Who |
|---|---|---|
| Must | `lune run scripts/check` passes | Script |
| Must | Studio playtest script passes, with expected and actual written | Agent |
| Must | Leave and rejoin keeps progress (in a dev game with real data stores) | Human |
| Must | Every remote rejects bad arguments and spam | Agent |
| Must | Every purchase grants once, even if the receipt is replayed | Agent + Human |
| Must | No errors in the console during a 15-minute session | Agent + Human |
| Should | Tested with 2 players at once | Agent or Human |

## 8. Text and language
Owner page: [accessibility and localization](../10-game-systems/accessibility-and-localization.md).

| Level | Item | Who |
|---|---|---|
| Must | No spelling mistakes in UI or the store page | Human |
| Should | Sentences use parameters, not joined fragments; no words inside images | Agent |
| Should | Automatic text capture and translation turned on | Human |

## 9. Accessibility
Owner page: [accessibility and localization](../10-game-systems/accessibility-and-localization.md).

| Level | Item | Who |
|---|---|---|
| Must | Reduced motion respected (device setting or in-game toggle) | Agent |
| Must | No meaning carried by colour alone | Human |
| Should | Text readable at arm's length on a phone | Phone |
| Should | Panels honour Background Transparency | Agent |

## 10. Store page
Owner page: [discovery and store page](../05-monetization-and-growth/discovery-and-store-page.md).

| Level | Item | Who |
|---|---|---|
| Must | Icon and thumbnails show real gameplay and read at phone size | Human |
| Must | Title and description say what you do in the game in the first line | Human |
| Must | Content maturity questionnaire filled in; experience guidelines met ([policy](../05-monetization-and-growth/policy-and-safety.md)) | Human |
| Should | Developer products and passes have icons and clear names | Human |

## Sources
[Roblox onboarding][onb] · [Roblox UI/UX design][uiux]. Every other item comes from the owner page named above its table.

[onb]: https://github.com/Roblox/creator-docs/blob/main/content/en-us/production/game-design/onboarding.md
[uiux]: https://github.com/Roblox/creator-docs/blob/main/content/en-us/production/game-design/ui-ux-design.md
