# Templates

**Status: untested as a workflow.** No agent here has been run on a Roblox project or connected to Studio. On 2026-12-25 the agent files passed `claude plugin validate` in Claude Code 2.1.358, which checks file structure only, and the two hook scripts gave the expected result on sample inputs run by hand on Linux. Test them in a throwaway project first.

These files are examples and are deliberately not in a `.claude/` directory, so nothing here is active.

| File | Purpose |
|---|---|
| [agents/researcher.md](agents/researcher.md) | Read-only, sourced answers |
| [agents/reviewer.md](agents/reviewer.md) | Read-only defect, exploit and data-loss review |
| [agents/playtester.md](agents/playtester.md) | Functional checks through Studio MCP |
| [agents/feature-builder.md](agents/feature-builder.md) | Optional; one feature in a separate worktree |
| [hooks/protect_shared_files.py](hooks/protect_shared_files.py) | Stops the builder's Edit and Write tools changing shared files |
| [hooks/block_edit_luau.py](hooks/block_edit_luau.py) | Stops the playtester running Luau on the Edit data model |
| [task-handoff.md](task-handoff.md) | What a worker needs to know, and must report |
| [definition-of-done.md](definition-of-done.md) | Checks before a task counts as finished |

## Adapt them

1. Start with `reviewer` only. Add `playtester` when Studio MCP works, `researcher` when searches clutter your main session, and `feature-builder` last, if at all.
2. Copy the agents you want to `.claude/agents/` and the scripts to `.claude/hooks/` in your game repository. The hooks need Python on your PATH. On Windows the command is usually `python`, not `python3`: change it in the hook settings.
3. Match the playtester's tool names to your connection; check with `/mcp`. They are written for [Roblox's official Claude plugin](https://github.com/Roblox/roblox-studio-agent-plugin) on macOS. On Windows, replace `macos` with `windows`. For a manual entry named `Roblox_Studio`, use `mcp__Roblox_Studio__<tool>`. The names were built from the documented [plugin naming pattern](https://code.claude.com/docs/en/mcp), not seen in a live connection.
4. Edit `PROTECTED` in the first script to match your folders.
5. Accept the workspace trust dialog, otherwise [hooks in agent files are skipped](https://code.claude.com/docs/en/sub-agents).
6. Prove each guard works: ask the builder to edit the project file and the playtester to run Luau on Edit. Both should be refused.
7. For the reviewer, save the diff first, for example `git diff main...HEAD > tasks/<name>.diff`, because it has no shell.

## Known limits
- The builder has Bash, which can write files the hook does not see. Read the diff.
- The playtester can still reach live services through Luau or gameplay. Use a separate development experience with its own data.
- `onFailure: block` needs Claude Code 2.1.295 or later, per the [hooks reference](https://code.claude.com/docs/en/hooks). On older versions a crashed hook lets the call through.
- `model: sonnet` on the researcher is a cost choice, not a measured best setting.
