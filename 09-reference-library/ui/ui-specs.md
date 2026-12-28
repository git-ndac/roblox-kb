# UI build specs

## Key takeaways
- Six short specs for the storm-chasing prototype. Hand Claude Code one at a time.
- **These are this knowledge base's suggestions. None has been built or tested in Studio.** Treat every size and timing as a first guess.
- Class, property and enum names were checked against the [Roblox creator-docs repository](https://github.com/Roblox/creator-docs) in December 2026 (**Official**).
- The server decides storm positions, data, damage and prices. The UI only shows them.

## Shared rules
- **Test frame:** a small Android phone in landscape, about 705×280 px of safe space ([ui-ux.md](../../03-art-and-ui/ui-ux.md)). Pixel figures below refer to that frame.
- **Containers:** Scale size with `UISizeConstraint` and, for squares, `UIAspectRatioConstraint`. **Text and icons:** Offset sizes.
- **ScreenGuis:** `ScreenInsets = CoreUISafeInsets`, `ResetOnSpawn = false`. `DisplayOrder`: HUD 10, warnings 20, menus 30, results 40.
- **Touch check:** `UserInputService.PreferredInput == Enum.PreferredInput.Touch`. Listen for changes.
- **Player settings:** multiply panel transparency by `GuiService.PreferredTransparency`. Skip movement and pulses when `GuiService.ReducedMotionEnabled` is true. Do not use `TextScaled`.
- **Colour is never the only signal.** Add a number, shape or word. Take colours from [ColorRoles.luau](../../03-art-and-ui/code/ColorRoles.luau).
- **One config module** holds storm types, levels, colours, map size and part prices.

## 1. Minimap with rough and precise tiers
Based on Battle Royale kit (ui-008), Operation Z-Day (ui-009), Twisted (ui-013), Plum's Minimap (ui-020), Fallen Lineage (ui-037).

**Goal:** in one second the driver knows where the nearest storm is, how dangerous it is and whether the truck can handle it.

**Layout**

| Element | Place and size |
|---|---|
| `MapButton` (ImageButton) | Anchor (1, 0), position {1, -8}, {0, 8}. Size Scale (0.34, 0.34), aspect 1, min 92 px, max 220 px. About 95 px on the test frame |
| `Clip` (Frame) | Fills the button, `ClipsDescendants` on |
| `MapImage` (ImageLabel) | Inside `Clip`; one pre-drawn top-down image, muted colours |
| `Icons` (Frame) | Above `MapImage`, same size as `Clip` |
| `Caption` (TextLabel) | Under the map: "Tornado 3 · 850 m". 12 px bold on dark backing |

**Tiers**

| | Rough (start) | Precise (scanner upgrade, or within range) |
|---|---|---|
| Server sends | Position rounded to a 250-stud grid | Real position, heading and speed |
| How often | Every 5 seconds | Every second |
| Drawn as | Large soft circle with type icon and "2-3?" | Danger circle to scale, exact level, heading arrow, faint outline of where it will be in 30 seconds |
| Movement | Jumps to the next cell | Tween between updates |

**Rules**
- North-up. Only the player arrow turns.
- Round the position **on the server**. If the client gets the exact spot, a cheater can read it.
- Send positions from the server; do not look for the storm model on the client. With streaming on, a distant storm may not exist there.
- Send the whole visible storm list each time through an `UnreliableRemoteEvent`, so a lost message does not matter. Send tier changes through a `RemoteEvent`.
- Storms outside the map stick to its edge as smaller icons.
- Each type has its own shape: funnel, bolt, dust swirl. The level is a number inside.

**States:** normal; no storms ("Clear skies" and next storm time); too strong for this truck (padlock and outline, still visible); old data (no update for 12 seconds: fade to half and add "?"); inside danger circle (thick border, see spec 3).

**Full map:** tapping the minimap, M or D-pad up opens a square panel about 0.9 of the screen height with the same image and icons. Icons get a 44 px touch area. Tapping one shows type, danger pips, reward pips, distance and **Track**. Track adds a world marker and sets the caption. The truck keeps moving, so keep the pedals visible beside the panel. A second tap closes it.

**Position maths**
```lua
-- origin: world corner with the lowest X and Z. mapSize: studs along one edge.
-- MapImage: AnchorPoint (0, 0), its top edge drawn facing world -Z.
local function toMap(pos: Vector3): Vector2
	return Vector2.new((pos.X - origin.X) / mapSize, (pos.Z - origin.Z) / mapSize)
end
local me = toMap(playerPos)
mapImage.Size = UDim2.fromScale(zoom, zoom)
mapImage.Position = UDim2.fromScale(0.5 - me.X * zoom, 0.5 - me.Y * zoom)
arrow.Rotation = math.deg(math.atan2(look.X, -look.Z)) -- look: truck's LookVector

-- icon centre in Clip, held at the edge when out of range
local d = (toMap(stormPos) - me) * zoom
local reach = math.max(math.abs(d.X), math.abs(d.Y))
local limit = 0.44
if reach > limit then
	d *= limit / reach
end
icon.Position = UDim2.fromScale(0.5 + d.X, 0.5 + d.Y)
```

**Watch out**
- `ClipsDescendants` cannot clip by rounded corners or by a rotated parent, and clips rotated children only when `StarterGui.ClipsDescendantsSupportsRotation` is enabled in Studio's Properties ([GuiObject reference](https://github.com/Roblox/creator-docs/blob/main/content/en-us/reference/engine/classes/GuiObject.yaml), **Official**). Use a square map. For a round look, draw a frame image over it.
- `CanvasGroup` does clip to round corners, but uses extra texture memory and [can turn blank when memory runs out](https://github.com/Roblox/creator-docs/blob/main/content/en-us/reference/engine/classes/CanvasGroup.yaml) (**Official**). Avoid it for an always-on map.
- On PC, turn off the default player list with `StarterGui:SetCoreGuiEnabled(Enum.CoreGuiType.PlayerList, false)` or move the map.

**Done when:** a tester names the nearest storm's direction and level after a one-second look at a phone.

## 2. Truck HUD and touch driving
Based on Cross Country (ui-001), Driving Empire (ui-002), Police: District 911 (ui-003), A-Chassis (ui-007), Super Striker League (ui-028).

**Layout (driver, phone)**

| Zone | Elements |
|---|---|
| Bottom left | Steer left, steer right. Each Scale height 0.24, aspect 1, min 60, max 96 px, 12 px apart, 12 px from the edges |
| Bottom right | Gas (same size) at the corner; brake/reverse to its left, slightly smaller |
| Bottom centre | Pill about 190×44 px: speed number 24 px bold, unit 12 px, truck condition bar under it |
| Above the pill | Part warnings, only when a part is under 50%: icon, name, percent. Two rows at most |
| Top centre | One line: "Data 240, not banked" |
| Left, upper third | Exit truck. Hold 0.5 seconds; disabled above walking speed |
| Top right | Minimap |

**Passengers** keep the pill, data line and map, and get their job's buttons instead of pedals (spec 4).

**States:** condition good, worn under 50%, critical under 25% (icon change plus one sound), disabled ("Truck stuck. Repair 0/3"); pedal idle and pressed; keyboard or gamepad in use (hide touch buttons, show key hints for the first drive only).

**Input**
- Make an `InputContext` named Driving. Set `Enabled` when the player takes the driver seat; clear it on exit.
- Actions `Throttle` and `Steer`, both `Direction1D`. Keyboard and triggers use the binding's `Up` and `Down`. For stick steering, use a separate `Direction2D` action and read X.
- For touch, the docs list `InputBinding.UIButton` for `Bool` actions only. Either use `Bool` actions for the four buttons, or add a binding of type `Enum.InputBindingType.Scriptable` and call `binding:Fire(1)` on press and `binding:Fire(0)` on release ([Input Action System](https://github.com/Roblox/creator-docs/blob/main/content/en-us/input/input-action-system.md), **Official**).
- Set `GuiService.TouchControlsEnabled = false` while driving. Restore it on exit, on death and if the truck is destroyed.
- Release all inputs when a finger slides off a button, a menu opens or the app loses focus.
- Ease steering in over about 0.15 seconds, because buttons are all-or-nothing.
- `VehicleSeat` has its own speed bar: set `HeadsUpDisplay = false`. Also check that Roblox's default control script does not overwrite your throttle and steer values.

**Data flow:** the driver's client reads `AssemblyLinearVelocity.Magnitude` for speed and refreshes the text ten times a second at most. Condition and data come from the server as attributes on the truck.

**Done when:** a tester can hold gas and steer at the same time, and nothing important sits under a thumb.

## 3. Storm warning
Based on Build or Die (ui-040), Natural Disaster Survival (ui-041), Battle Royale kit (ui-008).

**Layout:** a banner at top centre (it covers the data line while shown), Scale width 0.46, min 280, max 520 px, 40 px high, on a near-black backing. Icon, one line of 16 px bold text, countdown at the right. An arrow sits on the screen edge pointing toward the storm.

| Level | Trigger | Banner | Extra |
|---|---|---|---|
| Watch | Storm appears | "Dust storm forming, west" | Shows 4 seconds, soft sound |
| Close | Storm will reach you within about 20 seconds | "Tornado close. Drive south. 0:18" | Edge arrow, siren once, one vibration |
| Danger | Inside the danger circle | "Get out! Truck taking damage" | Thick screen border, repeating sound, arrow pointing **out** |
| Safe | Left the circle for 3 seconds | "Clear. Bank your data" | Shows 3 seconds |

**Rules**
- One banner at a time; a higher level replaces a lower one.
- The server sets the level. The client counts down.
- Lightning needs its own cue: a ground marker about 1.5 seconds before the strike.
- Vibration: a `HapticEffect` with type `GameplayCollision`, then `:Play()`.
- With reduced motion on, use a steady border instead of a pulse. Never flash the whole screen quickly.
- The banner is not a button, so it cannot steal a tap.

**Done when:** with sound off, a tester turns the right way within two seconds of "Close".

## 4. Crew seat picker
Based on Fallen Lineage (ui-037), Bed Brawl (ui-038), SkyWatch Air Defence (ui-016), meowfishing (ui-047) (meter for the camera job). No seat picker was seen in any image, so this is the least supported spec.

**Flow**
1. The player taps the door prompt ("Ride", a `ProximityPrompt`) and is seated at once in the first free seat: driver, then scanner, camera, mechanic.
2. A small strip shows the seats. It folds away after 5 seconds or when the truck moves.
3. Tapping a free seat moves the player there. No confirm step.

**Layout:** a row of four cards, centred in the lower middle, Scale width 0.6, max 560 px, 72 px high. It covers the speed pill, which is why it folds away. Each card has a job icon, a one-word job, and the player's picture or "Free".

| Seat | Sees | Presses |
|---|---|---|
| Driver | Truck HUD | Steer, gas, brake |
| Scanner | Larger map | Hold to scan one storm; the whole crew gets the precise tier for 20 seconds |
| Camera | Frame guide with a data meter | Keep the storm in frame |
| Mechanic | Part list | Hold to repair a part while the truck is slow |

**Rules**
- A solo driver must be able to play: scanning is automatic but slower, and a roof camera films at a reduced rate.
- States per seat: free, taken, yours, asking to swap, locked (upgrade needed).
- Taking someone's seat sends a request that ends after 8 seconds. Only the owner's **Allow** swaps.
- The server checks the seat's `Occupant`, then calls `seat:Sit(humanoid)`. Test swaps while moving; forum posts report seating glitches.
- Use `Seat` for passengers and `VehicleSeat` for the driver only.

**Done when:** two new players are both doing something useful within 15 seconds of reaching the truck.

## 5. Upgrade screen
Based on Midnight Racing: Tokyo (ui-031), My Anime Mine (ui-032), Loot Pixel Dungeons (ui-033), Advanced Engine Simulator (ui-030). Only at the garage, with the truck parked.

**Layout:** a centred panel, Scale size (0.8, 0.86), max 900×560 px, solid backing.

| Zone | Elements |
|---|---|
| Top bar, 40 px | "Garage", data balance, close button (44 px) |
| Left 55% | Picture of the truck with four part buttons on it (tyres, engine, armour, scanner), 48 px each, with level pips |
| Right 45% | Part name; one plain sentence; two stat rows as "old → new" with ▲ or ▼; "Lets you chase: level 3"; buy button |

Buy button: full width of the right side, 48 px high, reading "Upgrade to 3 · 400 data".

**States:** can afford; cannot afford (gray, "Need 120 more", with a progress bar); top level ("Max"); waiting for the server (disabled, spinner); failed ("Not bought. Nothing was spent"); bought (part flashes once on the real truck, number updates).

**Rules**
- Open on the cheapest upgrade the player can afford.
- Show any trade-off: armour adds weight, so speed gets a ▼.
- The client sends only the part name. The server looks up the level and price, spends and saves.
- No Robux offer on this screen in the prototype.

**Done when:** a new player buys the first upgrade without help and can say what it changed.

## 6. Data banked screen
Based on Project : RUSHER (ui-042), My Football Academy Tycoon (ui-043), Lethal Company (ui-044), OUTBREAK (ui-027).

**When:** only after the truck reaches the garage. Losing the truck uses the same card with a different heading.

**Layout:** a centred card, Scale size (0.62, 0.8), max 640×460 px.
1. Heading: "Data banked" or "Truck lost".
2. Big number, 40 px, counting up for one second.
3. One line: "Best chase yet, +85" or "35 below your best".
4. Up to three rows: storm and level; closest distance; crew bonus.
5. Crew row: picture, job and one credit each, such as "Scanner: 4 scans".
6. Bar toward the next upgrade.
7. Main button "Chase again", 48 px high. Smaller button "Upgrade truck".

**States:** banked; truck lost ("Saved 40 of 160"); new best; solo (no crew row); reward not yet saved ("Saving…", buttons still work).

**Rules**
- Any tap finishes the count-up at once.
- The server banks before the card opens. Closing it early loses nothing.
- Each crew member gets their own card, and nobody waits for others.
- The [worked brief](../../01-design-and-loops/examples/storm-chasing-brief.md) starts with losing the whole unbanked load. If testers quit after a loss, try keeping part of it, as the "Saved 40 of 160" text shows.

**Done when:** a tester can say what they earned and what they want next within five seconds.

## Suggested build order
1. Specs 2 and 1 (rough tier only) with one placeholder storm on a flat map.
2. Spec 3, then spec 6. This closes the chase, escape and bank loop.
3. Spec 5 with one part, then the precise tier.
4. Spec 4 last, once driving alone is fun.

## Sources
Game evidence: [index.csv](index.csv). API names: [Roblox creator-docs](https://github.com/Roblox/creator-docs) class and enum reference, read December 2026. Phone measurements: [ui-ux.md](../../03-art-and-ui/ui-ux.md).
