--!strict
-- Runs every automatic check for this project. From the project folder:
--     lune run scripts/check
-- Works the same in PowerShell, Git Bash, macOS and Linux CI.
-- Stops at the first failing step, names it, and exits 1.

local fs = require("@lune/fs")
local net = require("@lune/net")
local process = require("@lune/process")

local DEFINITIONS_URL = "https://luau-lsp.pages.dev/globalTypes.None.d.luau"
local DEFINITIONS_FILE = "types/globalTypes.None.d.luau"
local VENDORED = "src/ServerScriptService/Packages/"

local function fail(step: string, detail: string?)
	print(`\nFAILED: {step}`)
	if detail and detail ~= "" then
		print(detail)
	end
	process.exit(1)
end

local function run(step: string, program: string, args: { string })
	print(`> {step}`)
	local ok, result = pcall(process.exec, program, args)
	if not ok then
		fail(step, `Could not start {program}. Run \`rokit install\` in this folder. ({result})`)
	end
	if not result.ok then
		fail(step, result.stdout .. result.stderr)
	end
end

-- Lists every .luau file under a folder, skipping vendored code.
local function luauFiles(folder: string, out: { string }): { string }
	for _, name in fs.readDir(folder) do
		local path = `{folder}/{name}`
		if fs.isDir(path) then
			luauFiles(path, out)
		elseif string.sub(name, -5) == ".luau" and string.find(path .. "/", VENDORED, 1, true) == nil then
			table.insert(out, path)
		end
	end
	return out
end

-- Deprecated or risky patterns an AI often writes. See the knowledge base page
-- 04-engineering-and-tools/claude-code-workflow.md, "Mistakes to look for".
local BANNED: { { pattern: string, why: string } } = {
	{ pattern = "[^%.%w_]wait%(", why = "use task.wait" },
	{ pattern = "^wait%(", why = "use task.wait" },
	{ pattern = "[^%.%w_]spawn%(", why = "use task.spawn" },
	{ pattern = "[^%.%w_]delay%(", why = "use task.delay" },
	{ pattern = "SetPrimaryPartCFrame", why = "use PivotTo" },
	{ pattern = "BodyVelocity", why = "use LinearVelocity" },
	{ pattern = "BodyPosition", why = "use AlignPosition" },
	{ pattern = "BodyGyro", why = "use AlignOrientation" },
	{ pattern = "FindPartOnRay", why = "use workspace:Raycast" },
	{ pattern = ":TweenPosition%(", why = "use TweenService" },
}

local function scanDeprecated()
	print("> deprecated API scan")
	local problems = {}
	for _, path in luauFiles("src", {}) do
		local lineNumber = 0
		for line in string.gmatch(fs.readFile(path) .. "\n", "([^\n]*)\n") do
			lineNumber += 1
			local code = string.gsub(line, "%-%-.*$", "")
			for _, rule in BANNED do
				if string.find(code, rule.pattern) then
					table.insert(problems, `{path}:{lineNumber}: {rule.why}`)
				end
			end
			if string.find(line, ":: any", 1, true) and not string.find(line, "--", 1, true) then
				table.insert(problems, `{path}:{lineNumber}: ':: any' needs a comment saying why`)
			end
		end
	end
	if #problems > 0 then
		fail("deprecated API scan", table.concat(problems, "\n"))
	end
end

local function ensureDefinitions()
	if fs.isFile(DEFINITIONS_FILE) then
		return
	end
	print("> download Roblox type definitions")
	local ok, response = pcall(net.request, DEFINITIONS_URL)
	if not ok or not response.ok then
		fail(
			"download Roblox type definitions",
			`Download {DEFINITIONS_URL} by hand and save it as {DEFINITIONS_FILE}.`
		)
	end
	if not fs.isDir("types") then
		fs.writeDir("types")
	end
	fs.writeFile(DEFINITIONS_FILE, response.body)
end

run("format (stylua)", "stylua", { "--check", "src", "tests", "scripts" })
run("lint (selene)", "selene", { "src" })
scanDeprecated()
run("sourcemap (rojo)", "rojo", { "sourcemap", "default.project.json", "--output", "sourcemap.json" })
ensureDefinitions()
run("types (luau-lsp)", "luau-lsp", {
	"analyze",
	"--platform=roblox",
	"--sourcemap=sourcemap.json",
	`--definitions=@roblox={DEFINITIONS_FILE}`,
	"--base-luaurc=.luaurc",
	`--ignore={VENDORED}**`,
	"src",
})
run("unit tests (lune)", "lune", { "run", "tests/run" })
run("build (rojo)", "rojo", { "build", "default.project.json", "-o", "build.rbxl" })
print("\nAll checks passed.")
