# Getting started: a new game from an empty folder

*Written 28 Dec 2026 for Claude Code 2.1.358 on Windows. The phases themselves are in [BUILD-A-GAME.md](BUILD-A-GAME.md); this page only gets you to Phase 0.*

## Key takeaways
- **Never start Claude Code inside this knowledge base.** Make a new, empty game folder next to it and start Claude there with `--add-dir ..\roblox-kb`.
- **The fastest start:** do Part 1, then paste the one-line prompt in Part 2. Claude reads this page and takes it from there.
- **You can give Claude the link:** https://github.com/git-ndac/roblox-kb/blob/main/GETTING-STARTED.md. It still needs a local copy next to the game folder, because skills load only from disk; the "For Claude" steps clone it if it's missing.
- Claude stops at every phase's gate question. Answer it, then say "what's next for my game?"

## Part 1: what you do first (about 10 minutes)
1. **Two experiences on the Creator Hub** (create.roblox.com → Creations → New Experience): one for development (`MyGame (Dev)`) and one for the live game (`MyGame`). Note each one's place ID: the number in its URL.
2. **Open Roblox Studio** with the MCP connection on. Any place will do.
3. **In a new PowerShell window**, update the knowledge base, make the game folder next to it and start Claude:
   ```powershell
   cd C:\Users\caden\OneDrive\Desktop\claude\roblox-kb
   git pull
   cd ..
   mkdir my-game
   cd my-game
   claude --add-dir ..\roblox-kb
   ```
   Pick your own folder name instead of `my-game`. On a new computer, first clone the knowledge base next to where the game folder will go: `git clone https://github.com/git-ndac/roblox-kb`.

## Part 2: the prompt
Paste this, with the brackets filled in:

```
Read ../roblox-kb/GETTING-STARTED.md and follow "For Claude" to start a new game here.
Platform: [PC-first / phone-first]. Idea: [your idea, or "none yet"]. Time: [e.g. slice in 4 weeks].
```

If Claude was started without `--add-dir`, it asks to read `..\roblox-kb`; allow it.

**Or give it the link** (works from any empty folder, even with no local copy yet):
```
Read https://github.com/git-ndac/roblox-kb/blob/main/GETTING-STARTED.md and follow "For Claude" to start a new game here.
Platform: [PC-first / phone-first]. Idea: [your idea, or "none yet"]. Time: [e.g. slice in 4 weeks].
```

## Part 3: what happens next
| Step | Claude does | You do |
|---|---|---|
| Copy | Asks "Copy the starter project from the knowledge base into this folder?" | Say yes |
| Checks | Runs `rokit install`, then `lune run scripts/check`. It should end "All checks passed" | Nothing |
| `CLAUDE.md` | Asks for the name, a one-line pitch and the two place IDs | Give them |
| Studio | Runs `rojo build -o build.rbxl` (or `rojo serve`) | Open `build.rbxl` in Studio, or click Connect in the Rojo plugin |
| Gate 0 | Asks "Checks pass and Studio is connected to the dev place `<name>`. Is that the right place?" | Answer |
| Phase 1 | Offers 2–3 ideas, each with its biggest risk, and drafts `DESIGN.md` | Pick one and say what it must make players feel |

**Every later session:**
```powershell
cd C:\Users\caden\OneDrive\Desktop\claude\my-game
claude --add-dir ..\roblox-kb
```
Then type "what's next for my game?". Claude reads the `Stage:` line in `DESIGN.md` and carries on.

## For Claude
Follow these in order. The person is watching and answers the questions.

1. **Check the folder.** If the current folder contains `BUILD-A-GAME.md`, it is the knowledge base: stop and give the person Part 1, step 3. The game folder should be empty or nearly so.
2. **Find the knowledge base.** Look for `../roblox-kb/BUILD-A-GAME.md`. If it is missing, ask before cloning: "Clone https://github.com/git-ndac/roblox-kb next to this folder?" Clone with `git clone`; web tools can read pages but don't give you the skills or the starter files.
3. **Load the route.** If the `make-roblox-game` skill is available, use it. If not (Claude was started without `--add-dir`), read `../roblox-kb/.claude/skills/make-roblox-game/SKILL.md` and follow it by hand, with the knowledge base root at `../roblox-kb`. Use `../roblox-kb/.claude/skills/roblox-kb/SKILL.md` the same way to find pages. Tell the person that `claude --add-dir ..\roblox-kb` next time loads both skills by themselves.
4. **Phase 0: Setup**, as the skill describes. Ask before copying the starter. Never overwrite a file. Then:
   - `git init`. Commit with the identity the person gives, or ask for one; never guess an email address.
   - Build the place with `rojo build -o build.rbxl`, or run `rojo serve` for live sync. `build.rbxl` is not copied from the starter.
   - Confirm Studio is connected with the Studio MCP tools.
5. **Record the platform.** Write the person's platform choice in `CLAUDE.md` and, when Phase 1 makes `DESIGN.md`, under DECIDED. If it is **PC-first**, write that keyboard and mouse is the main input and that UI density and visuals are designed for desktop. Treat the knowledge base's phone-first defaults (touch buttons, low-end Android budgets) as checks on whether phones can still play, not as design rules. Ask whether phones should stay playable. If the platform wasn't given, ask.
6. **Stop at the gate.** End with Done, Checked, Not checked and the gate question, as the skill says. Don't start Phase 1 until the person answers.
7. **Never** publish, touch the live experience, spend Robux, or say the game is fun, balanced or ready.
