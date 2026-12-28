--!strict
local Migrations = require("../src/ReplicatedStorage/Shared/Migrations")

return function(t)
	t.test("a save without a version is migrated and keeps its coins", function()
		local data: { [string]: any } = { coins = 5 }
		t.eq(Migrations.check(data), "migrate")
		Migrations.apply(data)
		t.eq(data.version, Migrations.CURRENT)
		t.eq(data.coins, 5)
		t.eq(Migrations.check(data), "current")
	end)

	t.test("a save with broken coins gets 0", function()
		local data: { [string]: any } = { coins = "lots" }
		Migrations.apply(data)
		t.eq(data.coins, 0)
	end)

	t.test("a newer save is reported and left untouched", function()
		local data: { [string]: any } = { version = Migrations.CURRENT + 1, coins = 9, extra = { 1, 2 } }
		local before = { version = Migrations.CURRENT + 1, coins = 9, extra = { 1, 2 } }
		t.eq(Migrations.check(data), "newer")
		t.deepEq(data, before)
	end)

	t.test("a nonsense version is invalid", function()
		t.eq(Migrations.check({ version = -1 }), "invalid")
		t.eq(Migrations.check({ version = 1.5 }), "invalid")
		t.eq(Migrations.check({ version = "1" }), "invalid")
	end)
end
