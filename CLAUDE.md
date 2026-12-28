# Roblox game development knowledge base

Reference pages for one solo developer building Roblox games with Claude Code. This repository holds notes, data and small Python tools. It is not a game: game code lives in its own repository. The exception is `starter/`, a Luau project that games copy on day one.

## Finding things
- Use the `roblox-kb` skill. It maps each task to the one or two pages to read. Don't read whole folders.
- CSV files are data to search, not to read in full: use Grep, or Python's `csv` module.
- Every topic page starts with "Key takeaways". Read those first, then only the section you need.

## Using what you find
- Nothing here has been run in Roblox Studio unless the page says so. Say so when you pass on code or setup steps.
- Pages carry a checked date. Before relying on a fee, policy, limit, price or tool version, check it in the current Roblox docs.
- "search snippet only" and † mean the source was never opened. Don't repeat those claims as fact.
- Numbers marked GUESS, Community or "our judgement" are starting points to test.

## Changing pages
- Read `CONTRIBUTING.md` first. Its sourcing rules are strict: cite only pages you opened, and never invent numbers, quotes or links.
- One topic lives on one page. Link to it instead of repeating it. If two pages disagree, fix one or state the conflict.
- `06-analytics-and-success-traits/` pages are generated. Edit `scripts/templates/`, then render again.
- When you add, rename or remove a page, update its folder's `README.md` and the table in `.claude/skills/roblox-kb/SKILL.md`.
- Finish with `python3 scripts/check_kb.py` (`python` on Windows), and fix every line it prints.
- Code in `starter/` must pass `lune run scripts/check`, run from `starter/`. Record Studio results in `starter/TESTED.md`.
- To build a game from start to finish, use the `make-roblox-game` skill and `BUILD-A-GAME.md`.
