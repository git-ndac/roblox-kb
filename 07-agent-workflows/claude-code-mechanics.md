# Claude Code mechanics

## Key takeaways
- Subagents cover almost everything a solo developer needs. Agent teams are still experimental and off by default.
- Restrict tools with an allowlist. Prompts ask for behaviour; tool lists, permissions and hooks enforce it.
- Worktrees separate files. They do not separate Studio, cloud data or Rojo ports.
- Checked against the Claude Code docs on **2026-12-25**, with version 2.1.358 installed. Run `claude --version` and recheck before relying on a limit.

Setup of the main session, Rojo and Studio MCP is covered in [the Claude Code workflow guide](../04-engineering-and-tools/claude-code-workflow.md).

## Which feature for what

| Feature | Status | Use it for | Avoid it for |
|---|---|---|---|
| [Subagents](https://code.claude.com/docs/en/sub-agents) | Available | Research, review, playtests | Work that needs back-and-forth with you |
| [Skills](https://code.claude.com/docs/en/skills) | Available | Roblox rules, style guide, repeated procedures | Rules that must never be broken |
| [Hooks](https://code.claude.com/docs/en/hooks) | Available | Formatting, tests, blocking protected files | Judgement |
| [Worktrees](https://code.claude.com/docs/en/worktrees) | Available | A second file-based feature | Studio-only work |
| [Agent view](https://code.claude.com/docs/en/agents), `claude agents` | Research preview | Watching several background sessions | One-task work |
| [Agent teams](https://code.claude.com/docs/en/agent-teams) | **Experimental, off by default** | Competing bug theories, multi-angle review | Everyday building |
| [Dynamic workflows](https://code.claude.com/docs/en/workflows) | Available | Large audits and migrations | Small games |
| [Headless](https://code.claude.com/docs/en/headless), `claude -p` | Available | Scripted, read-only reports | Unattended publishing |
| [MCP](https://code.claude.com/docs/en/mcp) | Available | Studio access | Anything files and scripts do more simply |

## Subagents
- **Location:** `.claude/agents/` for the project, `~/.claude/agents/` for all projects.
- **Required fields:** `name` and `description`. Useful optional ones: `tools`, `disallowedTools`, `model`, `permissionMode`, `maxTurns`, `skills`, `mcpServers`, `hooks`, `isolation`.
- **Context:** a normal subagent starts fresh. It loads CLAUDE.md but not your conversation. A fork, started with `/subtask`, inherits the conversation, so it is a poor independent reviewer.
- **Omitting `tools` gives it everything available,** including MCP tools. List what it needs.
- **`Bash` can write files.** An agent with Bash is not read-only, even without Edit and Write.
- **A restriction like `Bash(git push *)` does not work in `disallowedTools`;** it removes Bash completely. Put it in `permissions.deny`.
- **They run in the background by default.** The main session can keep working, so tell it to leave Studio alone during a playtest.
- **They cannot ask you questions** with the question tool. Handoffs need to be complete.
- **Limits:** 64 at once, or 32 on machines with 4 GB of memory or less. Up to three layers of nesting. Omit `Agent` from `tools` to stop an agent spawning others.

## Skills
Move Roblox-specific procedures out of CLAUDE.md into skills. The docs advise keeping CLAUDE.md [under 200 lines](https://code.claude.com/docs/en/costs), because a skill's full text loads only when needed. Its name and description always load. For actions with side effects, set [`disable-model-invocation: true`](https://code.claude.com/docs/en/skills) so only you can start them. Name a skill in an agent's `skills` field to load it at startup.

Good first skills: remote validation, save-data changes, UI style, adding an item, economy simulation.

## Hooks
- `PostToolUse` on `Edit|Write`: format and lint.
- `PreToolUse`: block protected files or risky tools. **Exit code 2 blocks. Exit code 1 normally does not.**
- `Stop` or `SubagentStop`: return work that fails its checks. Avoid a check that can never pass.
- If a hook crashes, the action [normally continues](https://code.claude.com/docs/en/hooks). Set `"onFailure": "block"` on guards (version 2.1.295 or later).
- Hooks inside an agent file run only after you trust the workspace.

Examples: [templates/hooks](templates/README.md).

## Worktrees
- Start one with `claude --worktree <name>`, or set `isolation: worktree` on an agent.
- **They branch from the remote default branch by default, not from your current work.** Push the shared interfaces first, or set `worktree.baseRef` to `"head"` and commit them.
- Ignored files are missing. List needed ones in `.worktreeinclude`.
- Merging is still your job. Merge one, test, then merge the next.
- Claude Code blocks ordinary edits to the main checkout from a worktree, but [shell commands can still reach it](https://code.claude.com/docs/en/worktrees).

## Agent teams
Enable with `CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1`. Teammates message each other and can share a task list. Points from the [docs](https://code.claude.com/docs/en/agent-teams):
- **No worktree isolation for teammates.** Two editing one file overwrite each other.
- Once enabled, a named subagent can become a teammate without you asking.
- Task status can lag, teammates do not survive a resume, and they cannot run under `claude -p`.

For a solo developer, leave this off unless you are testing several theories about one hard bug.

## Headless runs
`claude -p` suits a repeatable read-only job, such as summarising error logs. Limit it with `--max-turns`, `--max-budget-usd` and `--allowedTools`.

```bash
claude -p "Group these errors by likely cause. Do not edit files." \
  --allowedTools "Read" --max-turns 15 --max-budget-usd 1 < errors.log
```

This command is an untested example. The budget cap uses an [estimate that can differ from your bill](https://code.claude.com/docs/en/cli-reference). Without `--bare`, a headless run [loads the project's hooks and MCP servers](https://code.claude.com/docs/en/headless) even in a folder you never trusted, so do not run it inside a downloaded repository.

## MCP and permissions
- Tool names follow `mcp__<server>__<tool>`. Servers from a plugin use [`mcp__plugin_<plugin>_<server>__<tool>`](https://code.claude.com/docs/en/mcp). For [Roblox's official plugin](https://github.com/Roblox/roblox-studio-agent-plugin) that should give `mcp__plugin_roblox-studio_macos__...` or `..._windows__...`. Confirm with `/mcp`; a hook written for the wrong name never runs.
- A server wildcard such as `mcp__Roblox_Studio__*` allows every Studio tool, including script edits and saves. Prefer named tools.
- Suggested settings: ask before `save_place`, `open_cloud_invoke` and `insert_asset`; deny force pushes and reads of secret files.
- Deny rules in settings apply to subagents as well as the main session.

## Sources
All opened 2026-12-25: [parallel approaches](https://code.claude.com/docs/en/agents), [subagents](https://code.claude.com/docs/en/sub-agents), [skills](https://code.claude.com/docs/en/skills), [hooks](https://code.claude.com/docs/en/hooks), [worktrees](https://code.claude.com/docs/en/worktrees), [agent teams](https://code.claude.com/docs/en/agent-teams), [workflows](https://code.claude.com/docs/en/workflows), [headless](https://code.claude.com/docs/en/headless), [permissions](https://code.claude.com/docs/en/permissions), [CLI reference](https://code.claude.com/docs/en/cli-reference), [costs](https://code.claude.com/docs/en/costs).
