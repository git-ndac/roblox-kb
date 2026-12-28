--!strict
local Config = require("../src/ReplicatedStorage/Shared/Config")
local Products = require("../src/ReplicatedStorage/Shared/Products")
local SettingsSchema = require("../src/ReplicatedStorage/Shared/SettingsSchema")

return function(t)
	t.test("config is valid", function()
		t.deepEq(Config.validate(), {})
	end)

	t.test("products have no errors; the placeholder ID is a warning", function()
		local errors, warnings = Products.validate()
		t.deepEq(errors, {})
		t.eq(#warnings, 1, "Coins100 still uses placeholder ID 0")
	end)

	t.test("placeholder product ID 0 is never found", function()
		t.eq(Products.byId(0), nil)
		t.truthy(Products.byKey("Coins100"))
	end)

	t.test("settings: valid request accepted, reducedMotion optional", function()
		local ok, clean = SettingsSchema.validate({ music = 0.2, sfx = 1, shake = 0 })
		t.eq(ok, true)
		t.eq(clean.reducedMotion, nil)
	end)

	t.test("settings: reducedMotion false is accepted", function()
		local ok, clean = SettingsSchema.validate({ music = 0.2, sfx = 1, shake = 0, reducedMotion = false })
		t.eq(ok, true)
		t.eq(clean.reducedMotion, false)
	end)

	t.test("settings: reducedMotion 'yes' rejects the whole request", function()
		t.eq((SettingsSchema.validate({ music = 0.2, sfx = 1, shake = 0, reducedMotion = "yes" })), false)
	end)

	t.test("settings: out of range, NaN, missing field and extra field rejected", function()
		t.eq((SettingsSchema.validate({ music = 2, sfx = 1, shake = 0 })), false)
		t.eq((SettingsSchema.validate({ music = 0 / 0, sfx = 1, shake = 0 })), false)
		t.eq((SettingsSchema.validate({ music = 0.5, sfx = 1 })), false)
		t.eq((SettingsSchema.validate({ music = 0.5, sfx = 1, shake = 0, coins = 1e9 })), false)
	end)

	t.test("defaults pass their own validation", function()
		t.eq((SettingsSchema.validate(SettingsSchema.defaults())), true)
	end)
end
