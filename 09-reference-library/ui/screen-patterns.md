# Screen patterns

## Key takeaways
- Put the map top right, speed bottom centre and warnings top centre. On a phone that leaves both lower corners free for thumbs.
- Several popular games put speed, cash or a map in a lower corner. That suits PC but clashes with the thumbstick and jump button on a phone.
- Show danger and reward together wherever a player picks a storm, on the map and in any list.
- A storm warning needs four things: name, direction, time and one instruction.
- We found no image of a real seat or role picker, so that section is our own suggestion.

Ids such as `ui-001` point to [index.csv](index.csv), where each row says what evidence it rests on. Unless a line has an outside link, the advice is this knowledge base's judgement from those entries. Sizes and reserved zones are in [ui-ux.md](../../03-art-and-ui/ui-ux.md); build details are in [ui-specs.md](ui-specs.md).

## Minimap, radar and full map

| Layout | Suits | Examples |
|---|---|---|
| Square or round map, top right | Open map with moving targets. The commonest place among our entries (four of six corner maps) | Battle Royale kit (ui-008), Operation Z-Day (ui-009), Fated Realms (ui-010), Raycity RB (ui-004) |
| Map top left with compass strip | Mobile shooters; frees the right side for buttons | Free Fire Zone (ui-011) |
| Map bottom left | PC driving games only | Rideout Gang (ui-012) |
| Plain dark radar with dots | Few targets, no map art, cheapest to build | Operation Z-Day (ui-009) |
| Full-screen map with muted land | Planning which storm to chase | Run an Airline (ui-017), LINE UP! Metro Tycoon (ui-018) |
| One-line ruler | One dimension: depth, height, distance | +1 Leviathan Evolution (ui-019) |
| Map on a dashboard or tablet | Passenger job, atmosphere | Cross Country (ui-001), Beyond the Dark (ui-024) |

**What to copy for storm chasing**
- One pre-drawn image with icons on top, as in the [Battle Royale kit](https://github.com/Roblox/creator-docs/blob/main/content/en-us/resources/battle-royale/minimap-system.md) (**Official**, ui-008). Forum posters prefer this to drawing the world a second time in a ViewportFrame ([thread](https://devforum.roblox.com/t/how-to-efficiently-have-an-updating-minimap-system/1165623), **Community**, search snippet only, no benchmark found).
- Rough and precise tiers. Twisted's notes describe readings that get noisier away from radar sites, and player dots that refresh every five seconds (ui-013, search snippets only). Slow updates are both a game rule and a network saving.
- A cheap scanner that admits it can be wrong (ui-015), and two storm views that suit two crew jobs (ui-014, a PC game).
- Two outlines for one storm: where it is, and where it is heading (ui-008).
- Icons that stick to the map edge when the storm is out of range (ui-020).
- A place name above the map, so crews can talk about where to go (ui-022).
- A tool that cuts one large map render into tiles, if your map needs it (ui-021).

**North-up or rotating?** Start with north-up and a turning player arrow. Crews can say "north of the farm" and mean the same thing. An article on the subject says rotating maps suit following a path and fixed maps suit areas you cross repeatedly ([Game Developer](https://gamedeveloper.com/design/minimap-rotation), **Community**, search snippet only). Rotation also complicates clipping in Roblox; see [spec 1](ui-specs.md#1-minimap-with-rough-and-precise-tiers).

**Phone notes**
- Make the whole minimap one button that opens the full map. Do not put small buttons on its rim.
- On PC the default player list also sits top right. Hide it or move the map.
- Show level as a number inside the icon. Dots that differ only by colour fail for colour-blind players.

**Mistakes seen:** map under the thumbstick (ui-012), rim crowded with buttons (ui-004), overlapping labels (ui-017).

## Vehicle HUD

| Layout | Suits | Examples |
|---|---|---|
| Number plus stepped bar, one corner | PC racing | Driving Empire (ui-002) |
| Dials at bottom centre | Phones, because thumbs hold the lower corners | Police: District 911 (ui-003) |
| Part list with dot and percent | A truck that wears out and can be repaired | Cross Country (ui-001) |
| Three numbers: fuel, distance, speed | Shared vehicle with one long goal | Dead Rails (ui-006) |

**What to copy**
- Show at most speed, truck condition, data not yet banked, and the next action.
- Show part rows only when a part is hurt. A healthy truck needs one icon.
- Put vehicle health next to speed once the truck can be lost (ui-005).
- Guide the driver with one turn or distance pill and a marker in the world (ui-003, ui-004).

**Phone notes**
- Swap the control set on entering the truck. A-Chassis turns the default touch controls off and offers tap or tilt steering (ui-007).
- Forum feedback says gauges eat phone space and driving buttons belong near the left and right edges ([thread](https://devforum.roblox.com/t/feedback-on-my-a-chassis-mobile-support-system/1615623), **Community**, search snippet only).

**Mistakes seen:** speed in the bottom-right corner (ui-002, ui-004), tiny rows of switches (ui-003), readouts spread over four corners (ui-001).

**In-world meters:** Chase a Storm! promotes its game with a camcorder screen showing battery and recording state (ui-023). A device that shows risk and reward is a good idea; design a different device, since the theme is close to ours.

## Main HUD (on foot)
- **Survival layout:** bars top right, a few icons on each side, tools bottom centre, middle empty (ui-025). Best fit for the storm game outside the truck.
- **Simulator layout:** three or four big labelled buttons down the left side (ui-026). Suits a shop-heavy game such as snowball rolling.
- **Changing buttons:** swap the touch set with the player's state (ui-028).
- **Running tally:** small gains appear near the action, then fade (ui-027). Good for data points while filming.
- **Phone notes:** the bottom centre is the only free strip between the thumbs (ui-051).
- **Mistake seen:** cash at bottom left, under the thumbstick (ui-026).

## Shop
- **Before-the-run shop:** four cards, balance on top, one confirm button (ui-029). Suits single-chase supplies such as a repair kit.
- **Card:** icon, one plain sentence, price. Say "Owned" when it is.
- **Phone notes:** two columns of large cards beat a dense grid.
- **Avoid:** restock timers on paid items and pop-ups on top of pop-ups. Roblox's docs also warn against [stacked offers](https://github.com/Roblox/creator-docs/blob/main/content/en-us/production/game-design/contextual-purchases.md) (**Official**).

## Upgrade screen

| Layout | Suits | Examples |
|---|---|---|
| Vehicle picture with part icons | One truck, four to six parts | Midnight Racing: Tokyo (ui-031) |
| Single card, one button | One stat at a time | My Anime Mine (ui-032) |
| Old and new values side by side | Upgrades with a trade-off | Loot Pixel Dungeons (ui-033) |
| Dashboard with many panels | PC tuning games | Advanced Engine Simulator (ui-030) |

- Name the step on the button: "Upgrade tyres to 3".
- Say what it opens up: "Can chase level 3 storms".
- Show progress toward the next purchase, with both numbers.
- **Phone notes:** one part at a time. Use a sign or arrow as well as green for an increase.

## Inventory and index
- **Preview left, grid right, equipped strip visible** (ui-034). On phones use about three columns.
- **Locked items** show the exact requirement on the card (ui-035).
- **Group by place** (ui-036). A storm log could show type, best level reached and an empty outline for what is still unseen.

## Party, crew and seats
- **Choosing a job:** cards with danger pips and reward pips side by side (ui-037). Use the same pips on the map.
- **Forming a crew:** one large quick-play button beside the crew options (ui-038).
- **Finding crewmates:** Roblox's [Friends Locator](https://github.com/Roblox/creator-docs/blob/main/content/en-us/resources/modules/friends-locator.md) marks distant friends (ui-039, **Official**). Turn off its tap-to-teleport.
- **Seat picking:** no viewed image shows one. A forum post describes two buttons that swap pilot and gunner seats and reports the character left standing on the seat ([thread](https://devforum.roblox.com/t/switch-vehicle-seats-doesnt-seat-character-leaves-standing-above-seat/3220511), **Community**, search snippet only). Test seat swaps early.
- **Phone notes:** seat players first and let them change later. Never block the drive behind a menu.

## Round and event warnings
- **One line at top centre:** name plus countdown (ui-040). Put it on a dark backing; that game's yellow text fades into sky and fire.
- **Add an instruction:** "Tornado close. Drive south." (ui-041).
- **Drive everything from one stage table:** the kit's [storm](https://github.com/Roblox/creator-docs/blob/main/content/en-us/resources/battle-royale/the-storm.md) sets wait and move times per stage (**Official**).
- **Phone notes:** add an edge arrow, a sound and a short vibration. Never rely on sound alone.

## Reward and results
- **Order:** big number, change from best, short breakdown, one main button (ui-042, ui-043).
- **Crew report:** what was saved, what was lost, who did what (ui-044).
- **Phone notes:** let players skip the count-up, and keep the main button where the thumb already is.
- **Avoid:** results that hide the world while the storm can still hit the player.

## First-time guidance
- **Trail or arrow in the world** gets a new driver to the first storm before the map is explained (ui-046).
- **Spotlight one button** with a few words, only while parked (ui-045).
- **Skill bar taught in place,** next to the thumb that plays it (ui-047).
- **One short lesson per job** (ui-016).
- Timing and tutorial length are in [onboarding](../../01-design-and-loops/onboarding-first-minutes.md).

## Settings
Evidence here is thin. A short list is enough for a first version:
1. Steering: buttons or stick, plus an assisted option. Mobile racers outside Roblox offer such choices (ui-048).
2. Map: north-up or rotating, if you build both.
3. Units: mph or km/h.
4. Sound: music, effects, voice.
5. Camera shake: on, low, off.

Read the player's own Roblox settings first (ui-049).

## Mobile touch controls
- **Shape:** stick left, one dominant button right, smaller ones around it.
- **Same HUD, two devices:** hide key letters on touch (ui-050).
- **Driving:** hold buttons at both edges and nothing tappable between them.
- **Mistake seen:** tools, cash and timer all along the bottom edge (ui-050).

## Gaps
- Gallery images are promotional and shown to us at 384×216. They may not match the live game, and small text could not be read.
- We found no real image of a storm-chasing game's HUD, a seat picker or a settings screen.
- DevForum, wiki and guide pages could not be opened from this environment, so those rows are search snippets.
- No measured comparison of minimap positions or driving controls on phones was found.

## Sources
[index.csv](index.csv) lists every game and page. Official pages and forum threads are linked beside the claims they support.
