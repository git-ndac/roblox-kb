--!strict
-- One source of truth for what each colour MEANS. Put it in ReplicatedStorage and require it everywhere.
-- Rule: no script, UI or effect may use its own bright colour. Ask for a role instead.
-- The values are an example palette for a storm-chasing game. Swap them for yours.

local ColorRoles = {
	-- Quiet: most of every view. Low saturation, middle lightness.
	Ground = Color3.fromRGB(104, 112, 92),
	Prop = Color3.fromRGB(96, 96, 100),

	-- Loud: only ever used for this meaning.
	Goal = Color3.fromRGB(90, 225, 235), -- go here, take this reading
	Danger = Color3.fromRGB(235, 45, 95), -- this will hurt you; always add a white core or a shape
	Safe = Color3.fromRGB(255, 205, 120), -- shelter, home, bank your data
	Player = Color3.fromRGB(240, 140, 50), -- the crew's truck and gear

	-- UI
	Panel = Color3.fromRGB(24, 28, 36),
	Text = Color3.fromRGB(240, 242, 245),
	Disabled = Color3.fromRGB(120, 124, 132),
}

return table.freeze(ColorRoles)
