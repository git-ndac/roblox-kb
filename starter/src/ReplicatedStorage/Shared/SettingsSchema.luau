--!strict
-- Player settings: defaults and the check the server runs on every SaveSettings request.
-- reducedMotion has three states: nil follows the device setting, true/false override it.
-- Pure, so Lune can test it.

local Guard = require("./Guard")

export type Settings = {
	music: number, -- 0 to 1
	sfx: number, -- 0 to 1
	shake: number, -- 0 to 1, camera shake strength for your effects
	reducedMotion: boolean?,
}

local SettingsSchema = {}

function SettingsSchema.defaults(): Settings
	return { music = 0.5, sfx = 0.8, shake = 1, reducedMotion = nil }
end

local function unit(value: unknown): (boolean, any)
	return Guard.number(value, 0, 1)
end

local SCHEMA: Guard.Schema = {
	music = Guard.field(unit),
	sfx = Guard.field(unit),
	shake = Guard.field(unit),
	reducedMotion = Guard.field(Guard.boolean, true),
}

-- Returns (ok, clean settings). Rejects the whole request if any field is wrong.
function SettingsSchema.validate(value: unknown): (boolean, Settings)
	local ok, clean = Guard.shape(value, SCHEMA)
	if not ok then
		return false, SettingsSchema.defaults()
	end
	return true, clean :: any -- :: any because Guard.shape returns a plain map checked against SCHEMA
end

return table.freeze(SettingsSchema)
