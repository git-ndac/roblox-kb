# Input and devices

*Checked 27 Dec 2026 against Roblox's docs source. Nothing here has been run in Studio unless it says so.*

## Key takeaways
- Use the **Input Action System**: one `InputAction` per verb ("Sprint"), with an `InputBinding` per device (key, gamepad button, on-screen button). It's released; only `InputActionLabel` is still beta ([docs][ias]).
- Decide what to show from `UserInputService.PreferredInput`, not `TouchEnabled`: a touch-screen laptop reports `TouchEnabled = true` ([docs][index]).
- Every action must work on touch, keyboard and mouse, and gamepad. On touch it needs an on-screen button; on gamepad, every menu needs a selected button.
- Test gamepad with Studio's **Controller Emulator** and phones with the **Device Emulator**, then on a real cheap phone ([docs][gamepad]).

## The three objects

| Object | What it is | Key properties |
|---|---|---|
| `InputContext` | A group of actions that turn on and off together, e.g. `PlayContext`, `MenuContext` | `Enabled`, `Priority` (higher wins), `Sink` (stop lower contexts receiving the same input) |
| `InputAction` | One verb | `Type`: `Bool` (default; jump, shoot), `Direction1D` (throttle), `Direction2D` (move, camera), `Direction3D`, `ViewportPosition` |
| `InputBinding` | One input that drives its parent action | `KeyCode` (key, gamepad button, `Thumbstick2`, `MouseDelta`), or `UIButton` (an on-screen button), or `Up`/`Down`/`Left`/`Right` for composite directions; `Scale`, `PressedThreshold` |

Events on the action ([docs][ias]):
- `Pressed` and `Released` fire only for `Bool` actions, on the false-to-true and true-to-false changes.
- `StateChanged` fires for every type whenever the value changes.

Roblox recommends a folder `ReplicatedStorage.Inputs` holding at least one top-level context, even if you only ever have one ([docs][ias]). Bindings to the built-in character controls also appear in the Input Action Manager when `Workspace.PlayerScriptsUseInputActionSystem` is enabled (the default).

### A Bool action in code
The starter project builds its menu toggle like this (`starter/src/ReplicatedStorage/Client/InputSetup.luau`):

```lua
local context = Instance.new("InputContext")
context.Name = "PlayContext"
local toggle = Instance.new("InputAction")
toggle.Name = "ToggleSettings"
toggle.Type = Enum.InputActionType.Bool
-- one InputBinding per device: KeyCode.M and KeyCode.ButtonY
toggle.Pressed:Connect(function()
	if UserInputService:GetFocusedTextBox() then return end -- typing "m" in a text box
	openOrCloseMenu()
end)
```

Building in Studio's Explorer instead, as the docs do, works the same; pick one and stay with it.

## Detecting the device
`UserInputService.PreferredInput` is `KeyboardAndMouse`, `Gamepad`, `Touch` or `MicroGamepad`. It changes when the player picks up a different device, so listen with `GetPropertyChangedSignal("PreferredInput")` and swap prompts and button hints ([docs][index]).

Don't use:
- `TouchEnabled` as "is mobile". It's true on touch-screen laptops.
- `GetLastInputType()` for layout. It flickers as inputs arrive.

## Per device

| Device | Must have | Common miss |
|---|---|---|
| Touch | An on-screen button for every action (`InputBinding.UIButton`), at least 44 px; nothing under the thumbstick (bottom left) or jump button (bottom right) | Hover-only tooltips; tiny close buttons; text under the top bar |
| Keyboard and mouse | Keys shown on buttons; Esc closes menus | Keys that also fire while chat or a TextBox has focus |
| Gamepad | `GuiService.SelectedObject` set when a menu opens; every control `Selectable`; B or the open button closes | A menu you can't leave without a mouse |

Layout rules for sizes and safe areas live in [UI/UX](../03-art-and-ui/ui-ux.md); console rules in Roblox's [console guidelines][console].

**Haptics:** `HapticEffect` instances give rumble on supported gamepads and phones, including most iPhone, Pixel and Galaxy devices ([mobile docs][mobile]). Use them for hits and rewards, not for every button press.

## Testing
1. Studio: Controller Emulator for gamepad ([docs][gamepad]); the device emulator for screen sizes.
2. Through Studio MCP an agent can send keys with `user_keyboard_input` and check the result with `screen_capture`. It can't judge whether controls *feel* right.
3. A person on a real phone, every few builds. See the [polish checklist](../11-testing-and-polish/polish-checklist.md).

## Common mistakes
- Binding only keys, so phone players have no way to sprint.
- Checking `TouchEnabled` to hide keyboard hints.
- Hotkeys that fire while the player types in chat.
- Opening a menu on gamepad without selecting anything in it.

## Gaps
Not checked: how `InputContext` priority interacts with the default player scripts when `Sink` is on. Test it before relying on it.

## Sources
[Input Action System][ias] · [Input overview][index] · [Gamepad input][gamepad] · [Mobile input][mobile] · [Console guidelines][console]

[ias]: https://github.com/Roblox/creator-docs/blob/main/content/en-us/input/input-action-system.md
[index]: https://github.com/Roblox/creator-docs/blob/main/content/en-us/input/index.md
[gamepad]: https://github.com/Roblox/creator-docs/blob/main/content/en-us/input/gamepad.md
[mobile]: https://github.com/Roblox/creator-docs/blob/main/content/en-us/input/mobile.md
[console]: https://github.com/Roblox/creator-docs/blob/main/content/en-us/production/publishing/console-guidelines.md
