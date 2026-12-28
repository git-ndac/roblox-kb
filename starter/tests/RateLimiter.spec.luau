--!strict
local RateLimiter = require("../src/ReplicatedStorage/Shared/RateLimiter")

return function(t)
	t.test("allows a burst up to capacity, then refuses", function()
		local limiter = RateLimiter.new(5, 2)
		local allowed = 0
		for _ = 1, 50 do
			if limiter:allow("p", 100) then
				allowed += 1
			end
		end
		t.eq(allowed, 5, "50 calls in the same instant")
	end)

	t.test("refills over time", function()
		local limiter = RateLimiter.new(2, 1)
		t.eq(limiter:allow("p", 0), true)
		t.eq(limiter:allow("p", 0), true)
		t.eq(limiter:allow("p", 0), false)
		t.eq(limiter:allow("p", 1), true, "one token after one second")
	end)

	t.test("keys are independent and forget resets", function()
		local limiter = RateLimiter.new(1, 0.1)
		t.eq(limiter:allow("a", 0), true)
		t.eq(limiter:allow("b", 0), true)
		t.eq(limiter:allow("a", 0), false)
		limiter:forget("a")
		t.eq(limiter:allow("a", 0), true)
	end)

	t.test("a clock that goes backwards doesn't add tokens", function()
		local limiter = RateLimiter.new(1, 1)
		t.eq(limiter:allow("p", 10), true)
		t.eq(limiter:allow("p", 5), false)
	end)
end
