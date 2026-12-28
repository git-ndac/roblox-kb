--!strict
-- Small helper for building UI in code, without a framework.
--     Ui.create("Frame", { Size = UDim2.fromScale(1, 1) }, { child1, child2 })
-- Layout rules (knowledge base: 03-art-and-ui/ui-ux.md): Scale sizes with a
-- UISizeConstraint, touch targets of at least 44 px, nothing interactive in the
-- bottom corners (thumbstick and jump button) or under the top bar.

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local Feedback = require(ReplicatedStorage.Client.Feedback)
local Theme = require(ReplicatedStorage.Client.Theme)

local Ui = {}

-- Creates an instance, sets properties, parents children. Returns it untyped for brevity.
function Ui.create(className: string, props: { [string]: any }, children: { Instance }?): any
	local instance: any = Instance.new(className :: any) -- :: any: className is a runtime string
	for key, value in props do
		if key ~= "Parent" then
			instance[key] = value
		end
	end
	for _, child in children or {} do
		child.Parent = instance
	end
	if props.Parent then
		instance.Parent = props.Parent
	end
	return instance
end

-- A ScreenGui that survives respawns and stays inside the safe area (top bar, notches).
function Ui.screen(name: string, displayOrder: number?): ScreenGui
	return Ui.create("ScreenGui", {
		Name = name,
		ResetOnSpawn = false,
		DisplayOrder = displayOrder or 0,
		ScreenInsets = Enum.ScreenInsets.CoreUISafeInsets,
		ZIndexBehavior = Enum.ZIndexBehavior.Sibling,
		Parent = Players.LocalPlayer:WaitForChild("PlayerGui"),
	})
end

function Ui.corner(): UICorner
	return Ui.create("UICorner", { CornerRadius = Theme.Corner })
end

function Ui.sizeLimit(min: Vector2, max: Vector2): UISizeConstraint
	return Ui.create("UISizeConstraint", { MinSize = min, MaxSize = max })
end

function Ui.label(text: string, props: { [string]: any }?): TextLabel
	local label = Ui.create("TextLabel", {
		Text = text,
		Font = Theme.Font,
		TextColor3 = Theme.Text,
		TextScaled = true,
		BackgroundTransparency = 1,
		Size = UDim2.fromScale(1, 1),
	}, { Ui.create("UITextSizeConstraint", { MinTextSize = 12, MaxTextSize = 28 }) })
	for key, value in props or {} do
		(label :: any)[key] = value -- :: any: property names come from the caller
	end
	return label
end

-- A button with press feedback, a minimum touch size and gamepad selection.
function Ui.button(text: string, onPress: () -> (), props: { [string]: any }?): TextButton
	local button = Ui.create("TextButton", {
		Text = text,
		Font = Theme.Font,
		TextColor3 = Theme.Panel,
		TextScaled = true,
		AutoButtonColor = true,
		BackgroundColor3 = Theme.Accent,
		Selectable = true,
		Size = UDim2.fromScale(1, 1),
	}, {
		Ui.corner(),
		Ui.sizeLimit(Vector2.new(Theme.MinTouch, Theme.MinTouch), Vector2.new(math.huge, math.huge)),
		Ui.create("UITextSizeConstraint", { MinTextSize = 12, MaxTextSize = 24 }),
		Ui.create("UIPadding", {
			PaddingLeft = UDim.new(0, 8),
			PaddingRight = UDim.new(0, 8),
			PaddingTop = UDim.new(0, 4),
			PaddingBottom = UDim.new(0, 4),
		}),
		Ui.create("UIScale", { Scale = 1 }),
	})
	for key, value in props or {} do
		(button :: any)[key] = value -- :: any: property names come from the caller
	end
	button.Activated:Connect(function()
		Feedback.press(button)
		onPress()
	end)
	return button
end

return Ui
