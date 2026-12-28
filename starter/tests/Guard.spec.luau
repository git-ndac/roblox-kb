--!strict
local Guard = require("../src/ReplicatedStorage/Shared/Guard")

return function(t)
	t.test("finite rejects NaN, infinities and non-numbers", function()
		t.eq((Guard.finite(0 / 0)), false)
		t.eq((Guard.finite(math.huge)), false)
		t.eq((Guard.finite(-math.huge)), false)
		t.eq((Guard.finite("5")), false)
		t.eq((Guard.finite({})), false)
		t.eq((Guard.finite(3.5)), true)
	end)

	t.test("number enforces range, including negatives", function()
		t.eq((Guard.number(-1, 0, 1)), false)
		t.eq((Guard.number(1.01, 0, 1)), false)
		local ok, value = Guard.number(0.25, 0, 1)
		t.eq(ok, true)
		t.eq(value, 0.25)
	end)

	t.test("integer rejects fractions", function()
		t.eq((Guard.integer(2.5, 0, 10)), false)
		t.eq((Guard.integer(3, 0, 10)), true)
	end)

	t.test("string rejects long, non-string and invalid UTF-8", function()
		t.eq((Guard.string(string.rep("a", 21), 20)), false)
		t.eq((Guard.string(5, 20)), false)
		t.eq((Guard.string("\255\254", 20)), false)
		t.eq((Guard.string("hello", 20)), true)
	end)

	t.test("boolean accepts false as a valid value", function()
		local ok, value = Guard.boolean(false)
		t.eq(ok, true)
		t.eq(value, false)
		t.eq((Guard.boolean("yes")), false)
		t.eq((Guard.boolean(nil)), false)
	end)

	t.test("enum accepts only listed keys", function()
		local allowed = { Red = true, Blue = true }
		t.eq((Guard.enum("Red", allowed)), true)
		t.eq((Guard.enum("Green", allowed)), false)
		t.eq((Guard.enum(1, allowed)), false)
	end)

	local schema = {
		amount = Guard.field(function(v)
			return Guard.integer(v, 1, 99)
		end),
		note = Guard.field(function(v)
			return Guard.string(v, 10)
		end, true),
	}

	t.test("shape accepts a valid table and leaves optional fields out", function()
		local ok, clean = Guard.shape({ amount = 3 }, schema)
		t.eq(ok, true)
		t.deepEq(clean, { amount = 3 })
	end)

	t.test("shape rejects a present but invalid optional field", function()
		t.eq((Guard.shape({ amount = 3, note = 42 }, schema)), false)
	end)

	t.test("shape rejects missing required, unknown keys, non-tables and metatables", function()
		t.eq((Guard.shape({}, schema)), false)
		t.eq((Guard.shape({ amount = 3, extra = 1 }, schema)), false)
		t.eq((Guard.shape({ [1] = 3, amount = 3 }, schema)), false)
		t.eq((Guard.shape("amount", schema)), false)
		t.eq((Guard.shape(setmetatable({ amount = 3 }, {}), schema)), false)
	end)

	t.test("shape rejects NaN and negative amounts", function()
		t.eq((Guard.shape({ amount = 0 / 0 }, schema)), false)
		t.eq((Guard.shape({ amount = -5 }, schema)), false)
	end)

	t.test("shape rejects too many keys", function()
		local big = { amount = 1 }
		for i = 1, 40 do
			big[`k{i}`] = i
		end
		t.eq((Guard.shape(big, schema)), false)
	end)
end
