---
name: make-roblox-game
description: Runs the step-by-step route for making a whole Roblox game, from an empty folder to a live game, one phase at a time (setup, idea, toy, prototype, vertical slice, production, polish, launch, live). Use when the person wants to start a new Roblox game, continue or "move to the next stage" of one, set up a game repository from the starter project, run the polish pass, or get ready to launch. Reads the game's DESIGN.md Stage line to find the phase, does that phase's work, then stops and asks the person the phase's gate question. Not for single questions such as how to save data, price an item or write a remote; the roblox-kb skill handles those.
---

# Make a Roblox game

Runs `BUILD-A-GAME.md` one phase at a time. The knowledge base root is `${CLAUDE_SKILL_DIR}/../../..`; paths below start from it.

## Rules that hold in every phase
- Never say the game, a feature or a balance change is fun, balanced, ready or safe to publish. Say what you checked and what you didn't.
- Never publish, never touch the live game, never spend Robux. The person does those.
- Stop at the gate. Ask the gate question and wait for the answer. Don't start the next phase in the same turn.
- Read only the current phase's section of `BUILD-A-GAME.md` and the pages it names. Use the `roblox-kb` skill's table to find a page, and read its Key takeaways first.
- Follow the game repository's own `CLAUDE.md`. If it disagrees with the knowledge base, say so and ask.

## 1. Find where you are
1. **Which folder?** If the current folder contains `BUILD-A-GAME.md`, it's the knowledge base, not a game. Don't set up a game here. Ask: "Which folder is the game's repository? Start Claude Code there with `--add-dir` pointing at the knowledge base."
2. **Which phase?** Open `DESIGN.md` in the game repository and find the line matching `Stage:\s*(\w+)`. Use the first word after `Stage:`. If that word is followed by ` / ` (an unfilled list of options from an old template), treat the stage as unknown.

| Stage value | Phase in `BUILD-A-GAME.md` |
|---|---|
| no `DESIGN.md` and no `CLAUDE.md` or `lune` checks yet | Phase 0: Setup |
| no `DESIGN.md`, but setup done | Phase 1: Idea |
| `idea` | Phase 1: Idea |
| `toy` | Phase 2: Toy |
| `prototype`, or the old value `loop` | Phase 3: Prototype |
| `slice` | Phase 4: Vertical slice |
| `production` | Phase 5: Production |
| `polish` | Phase 6: Polish |
| `launch`, or the old value `small` (small release) | Phase 7: Launch |
| `live` | Phase 8: Live |
| anything else, or unknown | Ask one question: "Which stage is the game in?" with the options above |

3. Tell the person in one line: "You're in Phase N: <name>. Its goal is <goal>."

## 2. Do the phase
1. Open `BUILD-A-GAME.md` and read only `## Phase N: <name>`.
2. Open the pages under **Read**, one or two at a time, as each step needs them.
3. Do the **Agent** steps. Make the files under **Make** in the game repository, not in the knowledge base.
4. For code: work in the starter's structure (`src/`, `Shared/` for pure rules with specs in `tests/`, numbers in `Config`), run `lune run scripts/check` until it passes, then the Studio playtest steps that apply.
5. Record what you checked in `TESTED.md`: date, step, expected, actual.

### Phase 0 specifics: copying the starter
Ask first: "Copy the starter project from the knowledge base into this folder?"

After a yes:
1. List the files in `<kb>/starter/`, leaving out `TESTED.md`, `types/`, `build.rbxl`, `sourcemap.json`, `*.rbxl.lock` and `.git`.
2. For each file, check whether the same path already exists in the game folder.
3. Copy only the files that don't exist. Never overwrite.
4. Report two lists: copied, and conflicts (exists already, not copied). For each conflict, ask whether to keep the game's file, take the starter's, or merge.
5. Run `rokit install`, then `lune run scripts/check`, and report the result.

## 3. Stop at the gate
End your turn with:
1. **Done:** what you made or changed, with file names.
2. **Checked:** each check you ran and its result.
3. **Not checked:** what needs a person, a phone, two players or real data stores.
4. **Gate:** the phase's gate question, word for word, filled in.

When the person answers:
- **Move on:** change `Stage:` in `DESIGN.md` to the next value, and only then.
- **Loop back:** change `Stage:` to the phase named in that phase's loop-back rule.
- **Stay:** keep `Stage:` as it is.

## If asked to skip ahead
If the person asks to jump phases ("just make the whole game", "publish it"):
1. Say which phase the game is in and what its gate still needs.
2. Offer to do the current phase's work now.
3. Never publish or call the game ready. Those are the person's decisions.

## If something keeps failing
After two failed attempts at the same fix, stop. Describe what you tried and what happened, and ask how to proceed (see `07-agent-workflows/failure-modes-and-costs.md`).
