--!strict
local ErrorKey = require("../src/ReplicatedStorage/Shared/ErrorKey")

return function(t)
	t.test("messages that differ only in numbers and names share a key", function()
		local a = ErrorKey.normalize("Workspace.Player123.Tool:12: attempt to index nil with 'Ammo'")
		local b = ErrorKey.normalize("Workspace.Player9.Tool:40: attempt to index nil with 'Clip'")
		t.eq(a, b)
	end)

	t.test("keys are cut to 80 characters", function()
		t.eq(#ErrorKey.normalize(string.rep("x ", 200)) <= 80, true)
	end)

	t.test("the counter tracks at most maxKeys groups, then uses 'other'", function()
		local counter = ErrorKey.newCounter(50)
		local keys = {}
		for i = 1, 60 do
			-- letters, not numbers, so each message is a different group
			keys[ErrorKey.add(counter, "failure kind " .. string.rep("z", i))] = true
		end
		local distinct = 0
		for _ in keys do
			distinct += 1
		end
		t.eq(distinct, 51, "50 groups plus 'other'")
		t.truthy(keys.other, "overflow goes to 'other'")
	end)

	t.test("take returns the count and resets it", function()
		local counter = ErrorKey.newCounter(5)
		local key = ErrorKey.add(counter, "boom 1")
		ErrorKey.add(counter, "boom 2")
		t.eq(ErrorKey.take(counter, key), 2)
		t.eq(ErrorKey.take(counter, key), 0)
	end)
end
