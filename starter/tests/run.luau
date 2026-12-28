--!strict
-- Unit test runner for pure modules (no Roblox globals). From the project folder:
--     lune run tests/run
-- Each tests/*.spec.luau returns a function that receives `t` and registers cases:
--     return function(t)
--         t.test("adds", function() t.eq(1 + 1, 2) end)
--     end
-- Prints FAIL lines and a total. Exits 1 if any case fails; 0 specs is a pass.

local fs = require("@lune/fs")
local process = require("@lune/process")

local function describe(value: any): string
	if type(value) == "string" then
		return string.format("%q", value)
	end
	return tostring(value)
end

local function deepEqual(a: any, b: any): boolean
	if a == b then
		return true
	end
	if type(a) ~= "table" or type(b) ~= "table" then
		-- NaN is the only value not equal to itself
		return a ~= a and b ~= b
	end
	for key, value in a do
		if not deepEqual(value, b[key]) then
			return false
		end
	end
	for key in b do
		if a[key] == nil then
			return false
		end
	end
	return true
end

local passed, failed = 0, 0
local current = ""

local t = {}

function t.test(name: string, body: () -> ())
	local ok, err = pcall(body)
	if ok then
		passed += 1
	else
		failed += 1
		print(`FAIL {current} > {name}: {err}`)
	end
end

function t.eq(actual: any, expected: any, message: string?)
	if actual ~= expected and not (actual ~= actual and expected ~= expected) then
		error(`{message or "values differ"}: expected {describe(expected)}, got {describe(actual)}`, 2)
	end
end

function t.deepEq(actual: any, expected: any, message: string?)
	if not deepEqual(actual, expected) then
		error(`{message or "tables differ"}`, 2)
	end
end

function t.truthy(value: any, message: string?)
	if not value then
		error(message or "expected a truthy value", 2)
	end
end

local specs = {}
for _, name in fs.readDir("tests") do
	if string.sub(name, -10) == ".spec.luau" then
		table.insert(specs, name)
	end
end
table.sort(specs)

for _, name in specs do
	current = name
	local ok, register = pcall(require, `./{string.sub(name, 1, -6)}`)
	if not ok then
		failed += 1
		print(`FAIL {name}: could not load: {register}`)
	elseif type(register) ~= "function" then
		failed += 1
		print(`FAIL {name}: must return a function`)
	else
		local ran, err = pcall(register, t)
		if not ran then
			failed += 1
			print(`FAIL {name}: {err}`)
		end
	end
end

print(`{passed} passed, {failed} failed, {#specs} spec files`)
if #specs == 0 then
	print("0 tests")
end
if failed > 0 then
	process.exit(1)
end
