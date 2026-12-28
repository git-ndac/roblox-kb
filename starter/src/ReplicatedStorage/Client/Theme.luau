--!strict
-- Colours by meaning, plus fonts and sizes. Adapted from the knowledge base file
-- 03-art-and-ui/code/ColorRoles.luau. Rule: UI asks for a role, never its own colour.
-- Lives in Client/ because Color3 doesn't exist outside Roblox.

local Theme = {
	Panel = Color3.fromRGB(24, 28, 36),
	PanelSoft = Color3.fromRGB(40, 46, 58),
	Text = Color3.fromRGB(240, 242, 245),
	TextDim = Color3.fromRGB(170, 176, 186),
	Accent = Color3.fromRGB(90, 225, 235), -- the one thing to press next
	Reward = Color3.fromRGB(255, 205, 120), -- currency and rewards
	Danger = Color3.fromRGB(235, 45, 95),
	Disabled = Color3.fromRGB(120, 124, 132),

	Font = Enum.Font.BuilderSansBold,
	Corner = UDim.new(0, 12),
	-- Smallest touch target, in pixels (knowledge base: 03-art-and-ui/ui-ux.md).
	MinTouch = 44,
	Padding = 12,
}

return table.freeze(Theme)
