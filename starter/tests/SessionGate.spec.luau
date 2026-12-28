--!strict
local SessionGate = require("../src/ReplicatedStorage/Shared/SessionGate")

return function(t)
	t.test("a load stays current while the player stays", function()
		local gate = SessionGate.new()
		local token = gate:begin(1)
		t.eq(gate:isCurrent(1, token), true)
	end)

	t.test("leaving during a load makes it stale", function()
		local gate = SessionGate.new()
		local token = gate:begin(1)
		gate:leave(1)
		t.eq(gate:isCurrent(1, token), false)
	end)

	t.test("rejoining during an old load makes the old one stale", function()
		local gate = SessionGate.new()
		local first = gate:begin(1)
		gate:leave(1)
		local second = gate:begin(1)
		t.eq(gate:isCurrent(1, first), false)
		t.eq(gate:isCurrent(1, second), true)
	end)
end
