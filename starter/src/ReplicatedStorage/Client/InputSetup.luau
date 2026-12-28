--!strict
-- Keyboard and gamepad actions with the Input Action System
-- (InputContext > InputAction > InputBinding). Touch players use on-screen buttons.
-- Knowledge base: 10-game-systems/input-and-devices.md.

local ReplicatedStorage = game:GetService("ReplicatedStorage")
local UserInputService = game:GetService("UserInputService")

local InputSetup = {}

local toggleSettingsListeners: { () -> () } = {}

-- Called when the player presses the settings key (M) or button (gamepad Y).
function InputSetup.onToggleSettings(listener: () -> ())
	table.insert(toggleSettingsListeners, listener)
end

local function binding(name: string, keyCode: Enum.KeyCode): InputBinding
	local inputBinding = Instance.new("InputBinding")
	inputBinding.Name = name
	inputBinding.KeyCode = keyCode
	return inputBinding
end

function InputSetup.start()
	local context = Instance.new("InputContext")
	context.Name = "PlayContext"

	local toggleSettings = Instance.new("InputAction")
	toggleSettings.Name = "ToggleSettings"
	toggleSettings.Type = Enum.InputActionType.Bool
	binding("Keyboard", Enum.KeyCode.M).Parent = toggleSettings
	binding("Gamepad", Enum.KeyCode.ButtonY).Parent = toggleSettings
	toggleSettings.Parent = context

	toggleSettings.Pressed:Connect(function()
		-- Typing an M in chat or a text box must not open the menu.
		if UserInputService:GetFocusedTextBox() ~= nil then
			return
		end
		for _, listener in toggleSettingsListeners do
			task.spawn(listener)
		end
	end)

	-- Created on the client, so only this player has it.
	local inputs = ReplicatedStorage:FindFirstChild("Inputs") or Instance.new("Folder")
	inputs.Name = "Inputs"
	inputs.Parent = ReplicatedStorage
	context.Parent = inputs
end

return InputSetup
