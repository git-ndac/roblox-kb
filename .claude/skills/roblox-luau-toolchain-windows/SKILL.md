---
name: roblox-luau-toolchain-windows
description: Pinned Rokit toolchain, Lune unit-test runner and luau-lsp flags that were proven to work on this Windows machine for the roblox-kb starter project. Use when installing tools, writing or running the starter's checks or tests, or running the knowledge base checker on Windows.
---

# Roblox Luau toolchain on this Windows machine

## Rokit needs a project manifest
- Global shims exist in `~/.rokit/bin`, but `rojo --version` fails with "Failed to find tool 'rojo' in any project manifest file" until a `rokit.toml` lists it. Run tools from a folder with a manifest. (ran `rojo --version` in the repo root, 2026-12-27)
- This manifest installed and ran on 2026-12-27 (`rokit install --no-trust-check`, then each tool's `--version`):

```toml
[tools]
rojo = "rojo-rbx/rojo@7.8.1"
stylua = "JohnnyMorganz/StyLua@2.7.0"
selene = "Kampfkarren/selene@0.33.0"
lune = "lune-org/lune@0.11.2"
luau-lsp = "JohnnyMorganz/luau-lsp@1.71.0"
```

- Trust first, or install prompts: `rokit trust lune-org/lune JohnnyMorganz/luau-lsp rojo-rbx/rojo JohnnyMorganz/StyLua Kampfkarren/selene`. (same run)
- Wally: latest stable is 0.3.2; 0.4.0 tags are alpha. Not needed if ProfileStore is vendored. (https://api.github.com/repos/UpliftGames/wally/releases/latest)

## Lune unit tests (no Studio)
- Jest-Lua does not run under Lune; its README says it runs only inside Roblox. (https://github.com/jsdotlua/jest-lua)
- A plain runner works: `lune run run.luau` with `require("./src/Module")`, `pcall` per test, and `require("@lune/process").exit(1)` on failure. It printed the failing assertion with file and line and exited 1. (scratch test, 2026-12-27)
- Lune 0.11.2 has `process.exec(cmd, args)` (returns `ok`, `code`, `stdout`, `stderr`) and `process.create`; `process.spawn` is nil. `fs.readDir(path)` lists a folder. So the check script can be a Lune script that works on Windows and Linux. (ran 2026-12-27)
- Only pure modules can be tested this way: no `game`, `script`, `Instance` or services.
- Roblox supports require-by-string: `./` resolves from `script.Parent`, `../` from `script.Parent.Parent`, `@self/` from `script`, `@game/` from `game`. So `require("./Guard")` can serve both Roblox and Lune. (https://github.com/Roblox/creator-docs/blob/main/content/en-us/reference/engine/globals/LuaGlobals.yaml, lines 574-590)

## luau-lsp analyze
- Flags shown by `luau-lsp analyze --help` (1.71.0): `--sourcemap PATH`, `--definitions @NAME=PATH` (alias `--defs`), `--platform`, `--flag:KEY=VALUE`, `--ignore GLOB`, `--base-luaurc PATH`, `--settings PATH`, `--formatter`, `--no-strict-dm-types`. (ran 2026-12-27)
- 1.71 analyzes with the new type solver by default; `--flag:LuauSolverV2=false` restores the old one. (luau-lsp 1.71.0 release notes, via research 2026-12-27)
- Definitions: `https://luau-lsp.pages.dev/type-definitions/globalTypes.None.d.luau` redirects (302) to `/globalTypes.None.d.luau`, which returns 200. Use `curl -L`. (curl -sIL, 2026-12-27)
- Sourcemap: `rojo sourcemap default.project.json --output sourcemap.json`. (luau-lsp README)

## Python
- Installed via `winget install Python.Python.3.12` (3.12.10) at `C:/Users/caden/AppData/Local/Programs/Python/Python312/python.exe`. Shells opened before the install don't see it on PATH; call that path directly. (2026-12-27)
- `python scripts/check_kb.py` gave "82 pages checked, 0 problems" on commit b21a637. (ran 2026-12-27)

## CI
- `CompeyDev/setup-rokit@v0.2.2` (2026-12-18, MIT) installs Rokit tools in GitHub Actions; inputs `version`, `path`, `cache`, `token`. (https://github.com/CompeyDev/setup-rokit)
