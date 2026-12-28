--!strict
-- Token bucket per key (usually a Player). Pure: the caller passes the time,
-- so tests can control it. Call `forget` when the key leaves, or memory grows.

local RateLimiter = {}
RateLimiter.__index = RateLimiter

type Bucket = { tokens: number, last: number }

export type RateLimiter = typeof(setmetatable(
	{} :: { capacity: number, perSecond: number, buckets: { [any]: Bucket } },
	RateLimiter
))

-- capacity: the most actions allowed in a burst. perSecond: how fast tokens come back.
function RateLimiter.new(capacity: number, perSecond: number): RateLimiter
	assert(capacity >= 1 and perSecond > 0, "capacity must be >= 1 and perSecond > 0")
	return setmetatable({ capacity = capacity, perSecond = perSecond, buckets = {} }, RateLimiter)
end

function RateLimiter.allow(self: RateLimiter, key: any, now: number): boolean
	local bucket = self.buckets[key]
	if bucket == nil then
		bucket = { tokens = self.capacity, last = now }
		self.buckets[key] = bucket
	end
	local elapsed = math.max(0, now - bucket.last)
	bucket.tokens = math.min(self.capacity, bucket.tokens + elapsed * self.perSecond)
	bucket.last = now
	if bucket.tokens < 1 then
		return false
	end
	bucket.tokens -= 1
	return true
end

function RateLimiter.forget(self: RateLimiter, key: any)
	self.buckets[key] = nil
end

return RateLimiter
