# UI and UX

## Key takeaways
- Design for a phone in landscape first, then expand. Most Roblox sessions are on mobile.
- Use Scale and constraints for containers. Sizing content (text, padding, icons) by Offset is a common alternative to scaling everything.
- Keep interactive UI in the default safe area, and out of the lower corners where the thumbstick and jump button sit.
- Show only what the player needs now. A small community sample found about 11% HUD coverage in top games.
- Support text size, transparency and reduced-motion settings from the start.

## Phone-first layout

**What you really have** (**Community**, self-reported by [roblox-ui-layout](https://github.com/RoDesignerAI/roblox-skills/blob/main/plugins/roblox-skills/skills/roblox-ui-layout/SKILL.md)):

| Item | Value |
|---|---|
| Safe frame, Galaxy A06 preset | about 705×280 px |
| Safe frame, iPhone 17 Pro | about 750×323 px |
| Top bar | 58 px |
| Phone jump button | 70×70 px, 25 from right, 20 from bottom |
| Tablet jump button | 120×120 px |
| Keep clear, bottom right | 95×90 px |
| Keep clear, bottom left | 110×100 px |
| Dynamic thumbstick start area | left 40%, lower two-thirds |

The docs confirm the [reserved bottom-left and bottom-right zones and thumb reach](https://github.com/Roblox/creator-docs/blob/main/content/en-us/ui/position-and-size.md) (**Official**). Re-measure before relying on exact pixels.

**Placement map**

| Area | Put here | Avoid |
|---|---|---|
| Top centre | Objective, timer, round state | Long text |
| Top left / right | Currency, status | Covering the Roblox menu |
| Left middle | 3-5 menu buttons | Stacks reaching the thumbstick |
| Right, above jump | Main action, abilities | Rare menu items |
| Centre | Brief prompts, results | Permanent elements |
| Lower corners | Nothing | Everything |

For a minimap, truck HUD, warnings or seat picker, see the [UI build specs](../09-reference-library/ui/ui-specs.md).

Roblox's course suggests [objectives at the top, action in the centre and player state at the sides](https://github.com/Roblox/creator-docs/blob/main/content/en-us/tutorials/curriculums/user-interface-design/wireframe-your-layouts.md) (**Official**).

## Safe areas
Set [`ScreenGui.ScreenInsets`](https://github.com/Roblox/creator-docs/blob/main/content/en-us/ui/on-screen-containers.md) (**Official**):

| Value | Use for |
|---|---|
| CoreUISafeInsets (default) | Anything interactive |
| DeviceSafeInsets | Content that may sit under Roblox buttons but not the notch |
| TopbarSafeInsets | Items inside the top bar strip |
| None | Full-screen backgrounds only |

Use DisplayOrder to layer HUD, menu, pop-up and loading screens.

## Scaling
**Method**
1. Set AnchorPoint and Scale position so elements hold their edge or centre.
2. Give panels Scale size plus [UISizeConstraint](https://github.com/Roblox/creator-docs/blob/main/content/en-us/ui/size-modifiers.md) for minimum and maximum.
3. Add UIAspectRatioConstraint to icons and cards.
4. Use AutomaticSize for text-driven boxes, so longer translations fit.
5. Switch layouts by [ViewportDisplaySize](https://github.com/Roblox/creator-docs/blob/main/content/en-us/projects/cross-platform.md): Small (phones, tablets, handhelds), Medium (laptops, monitors), Large (TVs).
6. Check that constraints and layouts do not fight; constraints win.

**Where advice differs**
- Official pages recommend [Scale for cross-device sizing](https://github.com/Roblox/creator-docs/blob/main/content/en-us/projects/cross-platform.md).
- A community guide puts [containers in Scale but content in Offset, with a UIScale of about 1 / 1 / 1.5 for Small / Medium / Large](https://github.com/RoDesignerAI/roblox-skills/blob/main/plugins/roblox-skills/skills/roblox-ui-layout/SKILL.md), and says some Roblox engineers favour this.
- Recommendation: use the hybrid. Pure Scale makes text tiny on phones and huge on monitors.

## Sizes
| Element | Target | Source |
|---|---|---|
| Touch target | At least 9×9 mm | [UI course](https://github.com/Roblox/creator-docs/blob/main/content/en-us/tutorials/curriculums/user-interface-design/choose-an-art-style.md), **Official** |
| Touch target in pixels | At least 44 px hit area | [ui-layout](https://github.com/RoDesignerAI/roblox-skills/blob/main/plugins/roblox-skills/skills/roblox-ui-layout/SKILL.md), **Community** |
| Main action button | 14-17% of screen height | same |
| Panel | about 45% wide × 72% high on phones | same |
| HUD label | 12 px bold with stroke | same |
| Body text | 14 px | same |
| Text minimum | Never below 9 | [UITextSizeConstraint](https://github.com/Roblox/creator-docs/blob/main/content/en-us/ui/size-modifiers.md), **Official** |

A visible icon can be smaller than its hit area. Put a transparent button around it.

## HUD patterns
- **Budget:** the community sample measured a [median of 10.6% coverage across 23 frames from 20 top games](https://github.com/RoDesignerAI/roblox-skills/blob/main/plugins/roblox-skills/skills/roblox-ui-layout/SKILL.md), with a median of 5 menu buttons (8 in simulators). It is small; use it as a sense check.
- **Contextual controls:** show "Open" near a chest, then hide it ([UX guide](https://github.com/Roblox/creator-docs/blob/main/content/en-us/production/game-design/ui-ux-design.md)).
- **Conventions:** red X at top right closes; gray means disabled; a lock means locked. Reuse them.
- **Hierarchy:** one primary action per screen. Make secondary actions smaller or less saturated.
- **Diegetic UI:** put maps or meters on in-world screens with SurfaceGui, as in [Beyond the Dark](https://github.com/Roblox/creator-docs/blob/main/content/en-us/resources/beyond-the-dark/user-interface.md). Keep vital information on the HUD too.
- **States:** design normal, hover, pressed, disabled, loading, empty and error. Confirm irreversible actions.

## Visual style
- Limit theme colours and use near-black and near-white for text.
- Keep icons simple and distinct from the 3D scene. Use decorative fonts only for titles.
- Put text on a solid backing or add stroke. Test over bright sky, dark cave and busy foliage.
- Store colours, fonts and spacing in [StyleSheets](https://github.com/Roblox/creator-docs/blob/main/content/en-us/ui/styling/index.md) with tokens and themes.

These follow the [Roblox UI course](https://github.com/Roblox/creator-docs/blob/main/content/en-us/tutorials/curriculums/user-interface-design/choose-an-art-style.md) (**Official**).

| UI look | Fits |
|---|---|
| Chunky studs, thick black stroke | Simulator, tycoon, obby |
| Bright cartoon cards | Pet, collection, party |
| Dark flat panels | FPS, battlegrounds, driving |
| Soft dark, rounded | Social, roleplay |
| Themed frames (wood, metal, neon) | Story, RPG, horror |

Grouping adapted from [community style cards](https://github.com/RoDesignerAI/roblox-skills/blob/main/plugins/roblox-skills/skills/roblox-game-pipeline/assets/ui-styles/README.md) (MIT).

## Accessibility
Read player settings from [GuiService](https://github.com/Roblox/creator-docs/blob/main/content/en-us/production/publishing/accessibility.md) (**Official**):

| Setting | Do this |
|---|---|
| `PreferredTransparency` | Multiply panel BackgroundTransparency by it |
| `PreferredTextSize` | Let boxes grow. TextScaled text is **not** enlarged |
| `ReducedMotionEnabled` | Set tween time to 0 or use a fade; remove shake |

- Pair colour with shape, icon or text. Pair important sounds with a visual.
- Offer separate volume sliders for music, effects and voice.
- Avoid timed reading and rapid flashing.

## Console, PC and touch together
- Read [PreferredInput](https://github.com/Roblox/creator-docs/blob/main/content/en-us/projects/cross-platform.md) and update button hints live; players switch devices mid-session.
- Make every menu work with a gamepad: visible selection, sensible first focus, B to close.
- For TVs, use [larger text, TV-safe margins and few moves between items](https://github.com/Roblox/creator-docs/blob/main/content/en-us/production/publishing/console-guidelines.md).

## Process
1. List the player's questions per screen ("What do I do? What did I get?").
2. Wireframe in grayscale with touch controls and Roblox UI drawn in.
3. Test with a phone and a thumb.
4. Add style tokens, then motion and sound.
5. Test the smallest phone, a tablet, 1080p and a TV-sized view. Use the [Device Simulator](https://github.com/Roblox/creator-docs/blob/main/content/en-us/studio/device-simulator.md) (beta), then real hardware.

**Checklist**
- [ ] Objective understood within a few seconds by a new player
- [ ] Nothing interactive under the notch, top bar, thumbstick or jump button
- [ ] Longest number and longest translation fit
- [ ] Largest text setting still usable
- [ ] Every tap responds at once
- [ ] All menus close by button, gamepad and tapping again

## Common mistakes
- Building on a 1080p screen and shrinking.
- TextScaled everywhere, giving a different size on every label.
- Pop-ups during combat or in the first minute.
- Hiding core actions behind icons with no label.

## Gaps
- No large, independent study of HUD density or button size in Roblox games was found.
- DevForum scaling threads ([one](https://devforum.roblox.com/t/3074034), [two](https://devforum.roblox.com/t/3888004)) were seen as search snippets only.

## Sources
Official creator-docs pages above. Community: [RoDesignerAI/roblox-skills](https://github.com/RoDesignerAI/roblox-skills) (MIT, vendor-linked, self-reported measurements, Dec 2026).
