# Accessibility and localization

*Checked 27 Dec 2026 against Roblox's docs source. Nothing here has been run in Studio unless it says so.*

## Key takeaways
- Roblox exposes three player settings to read: `GuiService.PreferredTransparency`, `PreferredTextSize` and `ReducedMotionEnabled` ([docs][a11y]).
- Never carry meaning by colour alone or sound alone: add a symbol, text or a visual cue.
- `TextScaled` text ignores the player's text-size setting. Choose between fitting phones (`TextScaled`) and honouring that setting (fixed `TextSize` + `AutomaticSize`).
- Automatic translation is free: turn on text capture and translations in the game's localization settings. Players who turned on Automatic Translations then see captured text translated. Set `AutoLocalize = false` on names and other text that must not change ([docs][loc]).

## Player settings

| Setting (in Roblox's menu) | Property | What to do |
|---|---|---|
| Background Transparency | `GuiService.PreferredTransparency` (1 = default, 0 = fully opaque) | Multiply each panel's `BackgroundTransparency` by it; update on `GetPropertyChangedSignal`. Roblox's sample tags such panels and loops over them ([docs][a11y]) |
| Text Size | `GuiService.PreferredTextSize` (`Medium` default, up to `Largest`) | Applied by the engine, except where `TextScaled` is on or a `UITextSizeConstraint` caps it. Use `AutomaticSize` or `TextWrapped` so larger text has room |
| Reduce Motion | `GuiService.ReducedMotionEnabled` | Skip or shorten tweens, camera shake and flashing. Roblox's example sets tween time to 0 |

The starter project's settings menu has its own **Reduced motion** choice (Device setting / On / Off) that overrides the device value (`starter/src/ReplicatedStorage/Client/Feedback.luau`). It uses `TextScaled` throughout, so it does **not** follow Text Size; that's a known gap to fix before a polish pass if you need it.

## Checklist ([docs][a11y], with our additions marked *)
- **Text size:** body text readable on a small phone. Test with a blur or from arm's length.
- **Contrast:** light text on dark panels or the reverse. Avoid text over busy 3D scenes without a panel.
- **Colour:** about 5% of people have some colour blindness ([docs][a11y]). Pair team or rarity colours with a shape, icon or label.
- **Sound:** every sound that carries information (a timer, a ring, an enemy behind you) also has a visual cue.
- **Motion:** honour reduced motion; avoid full-screen flashes.
- \* **Input:** everything works with one thumb, and with a gamepad (see [input and devices](input-and-devices.md)).
- \* **Time pressure:** a way to pause or slow timed tutorial steps.

## Localization

### How it works ([docs][loc])
1. Set the **source language** and **supported languages** in the game's localization settings on the Creator Hub.
2. **Automatic Text Capture** collects strings from UI that players (or Studio testers) see. It can take a few days for strings to appear; Studio's text capture tool adds them within 1–2 minutes ([docs][auto]).
3. **Automatic translation** fills blank entries; manual translations always win ([docs][auto]).
4. Players see translations only if their account has **Automatic Translations** turned on.

Automatic capture skips the default leaderboard and chat, items a player owns, text inside images, and badge and pass names pulled from the platform ([docs][auto]).

### Writing text that translates
- Build sentences from keys with parameters, not by joining fragments: `"{count} coins"` translates; `tostring(count) .. " coins"` captures every number as a new string.
- Leave room: translated text is often longer than English. Avoid fixed-width buttons that fit the English word exactly.
- Turn off `AutoLocalize` on player names, NPC names and anything that must stay as-is.
- Text inside images is never translated: keep words out of icons and thumbnails, or use [image localization][script].

### From scripts
`LocalizationService:GetTranslatorForPlayerAsync(player)` returns a `Translator` with `FormatByKey(key, args)` and `Translate(context, text)`. It can fail on a bad connection; wrap it in `pcall` and retry ([docs][script]). Listen for the player changing language if you cache translated strings.

### Live translation of player text
A real-time translation Open Cloud API exists for dynamic text. It is rate limited to `600 + 1.5 × concurrent users` requests a minute per game, and all Open Cloud calls share 150 requests a minute per server ([docs][dyn]). Most games don't need it.

## Common mistakes
- Text baked into images and buttons.
- Concatenated sentences that can't be translated.
- Relying on red and green alone for wrong and right.
- `TextScaled` on everything, then promising large-text support.

## Gaps
No Roblox data was found on how many players turn on each setting, or on revenue from translated markets.

## Sources
[Accessibility guidelines][a11y] · [Localization overview][loc] · [Automatic translation][auto] · [Localize with scripting][script] · [Translate dynamic content][dyn]

[a11y]: https://github.com/Roblox/creator-docs/blob/main/content/en-us/production/publishing/accessibility.md
[loc]: https://github.com/Roblox/creator-docs/blob/main/content/en-us/production/localization/index.md
[auto]: https://github.com/Roblox/creator-docs/blob/main/content/en-us/production/localization/automatic-translations.md
[script]: https://github.com/Roblox/creator-docs/blob/main/content/en-us/production/localization/localize-with-scripting.md
[dyn]: https://github.com/Roblox/creator-docs/blob/main/content/en-us/production/localization/auto-translate-dynamic-content.md
