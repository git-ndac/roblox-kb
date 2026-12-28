--!strict
-- Checks values that arrive from clients. Pure: no Roblox globals, so Lune can test it.
-- Every check returns (ok, value). Compare `ok`, never the value, so a valid `false` passes.
-- Remote arguments are `unknown`: a client can send any type, NaN, huge strings or tables.

local Guard = {}

export type Check = (value: unknown) -> (boolean, any)
export type Field = { check: Check, optional: boolean }
export type Schema = { [string]: Field }

local MAX_SHAPE_KEYS = 32

function Guard.finite(value: unknown): (boolean, number)
	if type(value) ~= "number" or value ~= value or value == math.huge or value == -math.huge then
		return false, 0
	end
	return true, value
end

function Guard.number(value: unknown, min: number, max: number): (boolean, number)
	local ok, n = Guard.finite(value)
	if not ok or n < min or n > max then
		return false, 0
	end
	return true, n
end

function Guard.integer(value: unknown, min: number, max: number): (boolean, number)
	local ok, n = Guard.number(value, min, max)
	if not ok or n % 1 ~= 0 then
		return false, 0
	end
	return true, n
end

function Guard.string(value: unknown, maxLength: number): (boolean, string)
	if type(value) ~= "string" or #value > maxLength or utf8.len(value) == nil then
		return false, ""
	end
	return true, value
end

function Guard.boolean(value: unknown): (boolean, boolean)
	if type(value) ~= "boolean" then
		return false, false
	end
	return true, value
end

function Guard.enum(value: unknown, allowed: { [string]: any }): (boolean, string)
	if type(value) ~= "string" or allowed[value] == nil then
		return false, ""
	end
	return true, value
end

-- Builds a schema field. `optional` fields may be absent (nil), but never present and invalid.
function Guard.field(check: Check, optional: boolean?): Field
	return { check = check, optional = optional == true }
end

-- Checks a plain table against a schema. Rejects metatables, unknown or non-string keys,
-- too many keys, and any field that is present but invalid. Returns a fresh, clean table.
function Guard.shape(value: unknown, schema: Schema): (boolean, { [string]: any })
	if type(value) ~= "table" or getmetatable(value :: any) ~= nil then -- :: any because getmetatable wants a table
		return false, {}
	end
	local source = value :: { [any]: any }
	local count = 0
	for key in source do
		count += 1
		if count > MAX_SHAPE_KEYS or type(key) ~= "string" or schema[key] == nil then
			return false, {}
		end
	end
	local clean = {}
	for key, field in schema do
		local raw = source[key]
		if raw == nil then
			if not field.optional then
				return false, {}
			end
		else
			local ok, checked = field.check(raw)
			if not ok then
				return false, {}
			end
			clean[key] = checked
		end
	end
	return true, clean
end

return table.freeze(Guard)
