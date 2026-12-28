--!strict
-- Upgrades old saves one version at a time. Pure, so every step is unit tested.
-- Order on load (see PlayerData): check -> refuse newer saves -> apply -> Reconcile.
-- To change the save format: raise CURRENT, add STEPS[CURRENT], add a spec. Never edit an old step.

local Migrations = {}

Migrations.CURRENT = 1

-- STEPS[n] turns a version n-1 save into version n. It may only change `data`.
local STEPS: { [number]: (data: { [string]: any }) -> () } = {
	[1] = function(data)
		-- Version 0 is any save made before versions existed. Keep what it has.
		if type(data.coins) ~= "number" then
			data.coins = 0
		end
	end,
}

export type Status = "current" | "migrate" | "newer" | "invalid"

-- Reads the version without changing anything. A missing version counts as 0.
function Migrations.check(data: { [string]: any }): Status
	local version = data.version
	if version == nil then
		return "migrate"
	end
	if type(version) ~= "number" or version % 1 ~= 0 or version < 0 then
		return "invalid"
	end
	if version > Migrations.CURRENT then
		return "newer"
	elseif version < Migrations.CURRENT then
		return "migrate"
	end
	return "current"
end

-- Runs every step from the save's version up to CURRENT. Call only when check() says "migrate".
function Migrations.apply(data: { [string]: any })
	local from = if data.version == nil then 0 else data.version :: number
	for version = from + 1, Migrations.CURRENT do
		local step = STEPS[version]
		assert(step, `missing migration step {version}`)
		step(data)
		data.version = version
	end
end

return Migrations
