# Agent workflows for making Roblox games

For a solo developer using Claude Code. Researched 2026-12-25. Tool names and limits here change often; recheck them before relying on them.

## How many agents?

**Run one agent that writes. Add up to two read-only helpers when a task needs them.** Define three helper roles, not a studio.

| | Default | Go up when | Go down when |
|---|---|---|---|
| Writing the game at one time | **1** (your main session) | 2, if the features share no files, their interfaces are already committed, and each has checks a script can run | Always 1 for the core loop, shared systems and anything in Studio |
| Read-only helpers at one time | **0-2** | 3-5 for research or review that splits into separate questions | 0 for small edits |
| Agents using one Studio window | **1** | Another agent needs its own Studio window, place copy and Rojo port | |
| Builds waiting for you to play | **1** | Do not raise it | Stop building until you have played it |
| Defined roles | **3 helpers** plus the main session | Add one after the same need comes up about three times | Remove any you have not used in a month |

No study found gives a best number for game development, and none tests Roblox. The numbers above are our judgement from this evidence:

- On paired coding tasks in one repository, two cooperating agents did worse than one agent doing both. In a small follow-up, success fell again at three and four agents.
- Anthropic and Cognition both advise against splitting ordinary coding across parallel writers. Both support separate research and review.
- Claude Code's docs suggest starting with 3-5 teammates for *agent teams*, on work that splits cleanly. That is a vendor starting point, not a measured optimum.
- You are the limit. Only a person can judge fun, and one person can play only so many builds.

Details and dissent: [how-many-agents.md](how-many-agents.md).

## Which roles?

| Role | Form | Main job |
|---|---|---|
| Director, designer and final tester | **You** | Decide what is fun, what ships, and what is cut |
| Builder | **Main session** | Design docs, gameplay code, UI code, integration, Studio edits |
| Reviewer | **Subagent, read-only** | Defects, exploits, data loss |
| Playtester | **Subagent, Studio MCP, no script edits** | Functional checks with evidence |
| Researcher | **Subagent, read-only** | Sourced answers without filling the main context |
| Feature builder | *Optional* subagent in a worktree | One isolated feature; production phase only |
| Economy, UI style, security rules, live ops | **Skill, checklist or script** | Repeatable knowledge, loaded when needed |
| World and art | **You**, with the main session and generation tools | Taste and layout |

Split work by *what each worker needs to know*, not by job title. A designer, programmer and tester passing one feature along lose information at each handoff. Details: [roles.md](roles.md).

## Start here

1. Set up one session with Rojo or Script Sync and Studio MCP (see [the setup guide](../04-engineering-and-tools/claude-code-workflow.md)).
2. Build the prototype with no custom agents.
3. Add the reviewer when you first write remotes, saving or purchases.
4. Add the playtester when you find yourself repeating the same functional checks.
5. Consider parallel builders only when work is waiting on code, not on you.

## Files

- [how-many-agents.md](how-many-agents.md): the evidence, disagreements, and rules for changing the number
- [roles.md](roles.md): full role definitions, what should not be an agent, and published role-based systems compared
- [workflow-by-phase.md](workflow-by-phase.md): setup, handoffs, decisions and stop conditions from idea to live updates
- [claude-code-mechanics.md](claude-code-mechanics.md): subagents, skills, hooks, worktrees, teams, headless runs and MCP
- [roblox-limits.md](roblox-limits.md): place files, shared Studio, what agents can and cannot verify
- [failure-modes-and-costs.md](failure-modes-and-costs.md): common failures, fixes and sourced cost figures
- [templates/](templates/README.md): agent files, guard hooks, handoff and definition of done (untested as a workflow)
- [using-this-knowledge-base.md](using-this-knowledge-base.md): connect this repository to your game's sessions, with a 10-minute test

## Evidence strength

| Claim | Strength |
|---|---|
| Parallel agents editing interdependent code do worse than one agent | Moderate: controlled benchmark, but older models and library code |
| Agent teams cost several times more tokens | Good on direction; multipliers vary by source and setup |
| A separate reviewer or tester helps | Moderate: vendor reports; gains depend on task difficulty |
| Heavier process does not make a better game | Weak: one project's own small test |
| Written Roblox knowledge (skills) helps an agent | Weak to moderate: one author's own benchmark |
| The exact numbers and roles recommended here | Judgement |

## Gaps

- Claims first read only in search results were marked "(search snippet only)". On 27 Dec 2026 every marked claim was rechecked; results are in `scripts/claim-audit-2026-12.csv`. No marks remain in this folder's topic pages.
- No controlled comparison of one versus several agents on a complete game was found.
- No measured limit was found for how many agents one developer can supervise.
