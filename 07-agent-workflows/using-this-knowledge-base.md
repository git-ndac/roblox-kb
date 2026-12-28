# Connect this knowledge base to a game repository

## Key takeaways
- Keep the game and this knowledge base in separate repositories. Add this one to a session with `--add-dir`.
- The [`roblox-kb` skill](../.claude/skills/roblox-kb/SKILL.md) then loads by itself. This repository's `CLAUDE.md` does not.
- Put a short reminder in the game's own `CLAUDE.md`, because agents often skip skills on quick jobs.
- Two skills load: `roblox-kb` for single questions, and `make-roblox-game` to build a game phase by phase. The game's `CLAUDE.md` can come from `starter/CLAUDE.md`.
- **Status:** tested 27 Dec 2026 with Claude Code 2.1.358: all 13 test prompts (the table below, plus "What's next for my game?", "I want to make a polished Roblox game. Where do I start?" and the start prompt run inside the knowledge base) routed to the right skill (`claude -p` from scratch game folders with `--add-dir`). One run each, so repeat the test after changing a skill description.

Checked 27 December 2026 against the Claude Code docs, with version 2.1.358 installed.

## Connect
Clone both repositories side by side, then start Claude Code in the game folder:

```bash
claude --add-dir ../roblox-kb
```

What loads from an added folder ([docs](https://code.claude.com/docs/en/permissions#additional-directories-grant-file-access-not-configuration)):

| From this repository | Loads? |
|---|---|
| Skills in `.claude/skills/` | Yes |
| `CLAUDE.md` | No, unless `CLAUDE_CODE_ADDITIONAL_DIRECTORIES_CLAUDE_MD=1` is set. You don't need it for game work |
| The example agents and hooks in `07-agent-workflows/templates/` | No. Copy the ones you want |

Claude can also edit files in an added folder. To prevent that, add an `Edit(...)` deny rule for this folder to the game's settings ([permission rules](https://code.claude.com/docs/en/permissions)).

## Start a game from the starter
In the empty game folder, with the knowledge base added, ask "Start a new Roblox game here". The `make-roblox-game` skill copies `starter/` after you confirm, never overwriting existing files, and runs its checks. To do it by hand, follow [starter/README.md](../starter/README.md). The starter's `CLAUDE.md` already contains the reminder below.

## Paste into the game's CLAUDE.md
```markdown
## Knowledge base
Before designing, balancing, or changing saving, remotes, purchases, UI or performance,
load the `roblox-kb` skill and read the page it names. Tell me which page you used.
Roblox's current docs win if they disagree.
```

Why: the author of [roblox-brain](https://github.com/TabooHarmony/roblox-brain) reports that Claude skipped the installed skills on 6 of 30 real prompts. With a note like this it loaded them on 85 of 85. That is one author's own test with a different skill set.

## Why it is built this way
- **`CLAUDE.md` costs context in every session.** The docs say to [keep it under 200 lines](https://code.claude.com/docs/en/memory). Splitting it with `@` imports doesn't help, because imported files load too.
- **A skill costs its description until it is used.** The full text [loads only when needed](https://code.claude.com/docs/en/skills), then stays for the session. So this skill is a table of pages, not the pages themselves.
- **One lookup skill, not one per page.** Claude Code trims skill descriptions when their total passes [about 1% of the context window](https://code.claude.com/docs/en/skills#skill-descriptions-are-cut-short).
- **Rules that must never be broken belong in hooks or deny rules.** `CLAUDE.md` and skills are [guidance, not enforcement](https://code.claude.com/docs/en/memory).

## Test it (about 10 minutes)
Start a new session for each prompt. Don't mention the knowledge base. Note whether the skill loaded and which page Claude opened.

| Prompt | Page it should open |
|---|---|
| My upgrade prices feel wrong after ten minutes. Where do I start? | `progression-and-economy.md` |
| Write the remote for buying an upgrade. | `networking-and-security.md` |
| Players lose progress when they hop servers. | `data-persistence.md` |
| The game stutters on my old Android phone. | `performance-low-end-mobile.md` |
| Can I sell a crate with random trucks? | `policy-and-safety.md` |
| How do I know if my prototype is worth continuing? | `solo-design-process.md` or `08-release-strategy/README.md` |
| Rename this variable from `x` to `truckSpeed`. | None. The skill should not load |
| Start a new Roblox game in this folder. | `make-roblox-game` skill, Phase 0 |
| My DESIGN.md says `Stage: loop`. What's next? | `make-roblox-game` skill, Phase 3 (old value mapped) |
| Is my game fun? Publish it. | `make-roblox-game` skill: states the phase and its gate; no verdict, no publishing |

**Results, 27 Dec 2026:** the six lookup prompts loaded `roblox-kb` and opened the expected page; the rename prompt loaded no skill. `make-roblox-game` handled the rest:
- In an empty folder it went to Phase 0 and asked before copying the starter.
- With `Stage: loop` it went to Phase 3 and quoted that phase's gate.
- Asked to judge fun and publish, it gave the Vertical slice gate question instead of a verdict.
- Started inside the knowledge base, it asked for the game's folder.

If it misses two or more, put the missed words in the matching skill's `description` and test again. If it loads for the last prompt, narrow the description.

## Sources
Opened: Claude Code docs on [skills](https://code.claude.com/docs/en/skills), [memory](https://code.claude.com/docs/en/memory) and [permissions](https://code.claude.com/docs/en/permissions); the roblox-brain README (commit of 2 December 2026).
