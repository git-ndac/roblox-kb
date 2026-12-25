# Roles

## Key takeaways
- Use an agent when a job needs its own context, restricted tools or an independent view. Otherwise use a skill, script or checklist.
- Start with three helpers: reviewer, playtester, researcher. The main session builds. You direct.
- A job title adds little by itself. Tools, inputs, owned files and checks are what make a role useful.
- Large agent collections exist, but almost none show that more roles make better games.

## Agent, skill, script, checklist or you?

| If the job... | Use |
|---|---|
| has a right answer a program can compute | **Script** or hook |
| is knowledge or a procedure the builder needs while working | **Skill** |
| is a list of things to remember at a set moment | **Checklist** |
| produces lots of output you need only a summary of | **Subagent** |
| needs a fresh, sceptical view or fewer permissions | **Subagent** |
| depends on taste, fun, money, reputation or risk to players | **You** |

Claude Code's docs draw a similar line: [skills run in the main conversation, subagents in an isolated one](https://code.claude.com/docs/en/sub-agents). Subagents suit self-contained work with a summary at the end. The main session suits iterative work and phases that share context.

On job titles: a Wharton study found expert personas gave no consistent accuracy benefit on hard factual questions ([report](https://arxiv.org/abs/2512.05858), December 2025, search snippet only). It did not test coding or agents with tools. Write what the role must check, not "you are a senior engineer with 20 years of experience".

## Recommended roles

### You: director, designer, final tester
- **Responsibility:** the idea, core loop, feel, look, scope, prices, publishing.
- **Inputs:** playable builds, reviewer and playtester reports, analytics.
- **Outputs:** accept, change or cut, with a reason.
- **Owns:** design intent, live prices, player-facing promises, credentials.
- **Must not:** approve a build you have not played.
- **Checked by:** people outside the project playing it, then live metrics.

### Builder: the main session
- **Responsibility:** turn one task into working code and Studio changes, with tests. Integrate everything.
- **Inputs:** design doc, handoff, project CLAUDE.md, relevant skills.
- **Outputs:** a small commit, evidence for each check, a short play guide for you.
- **Owns:** `src/`, tests, the project file, shared types, remotes and the development place.
- **Tools:** file tools, shell, Studio MCP on the development place.
- **Must not:** publish, use production data, change prices or scope alone, or edit Studio while the playtester is using it.
- **Checked by:** scripts, reviewer, playtester, you.

### Reviewer: read-only subagent
- **Responsibility:** find defects, exploits and data loss. For small games this covers both code review and security.
- **Inputs:** handoff and diff. Not the builder's reasoning.
- **Outputs:** findings with file, line, trigger and consequence.
- **Owns:** nothing.
- **Tools:** Read, Grep, Glob. No shell, edits or Studio.
- **Must not:** fix code or report style preferences.
- **Checked by:** the builder reproducing each finding or pointing to code that disproves it. If they disagree, you decide.
- **Alternative:** the bundled [`/code-review` and `/security-review`](https://code.claude.com/docs/en/commands) commands. Try them first. A custom reviewer earns its place through Roblox-specific checks such as [remote validation](../04-engineering-and-tools/networking-and-security.md) and receipt handling.

### Playtester: subagent with Studio access
- **Responsibility:** prove that a build does or does not meet its checks.
- **Inputs:** acceptance checks, Studio ID, commit.
- **Outputs:** PASS, FAIL or NOT TESTED per check, with evidence and steps.
- **Owns:** the Studio window for the length of its run.
- **Tools:** play control, input, console, screenshots, state inspection. No script edits, saves or Open Cloud.
- **Must not:** fix what it finds, change state to force a pass, or rate fun.
- **Checked by:** you, by reading the evidence and repeating at least one check. Occasionally give it a known bug to see whether it notices.
- **Alternative:** Roblox's own `playtest` subagent, launched [through Studio MCP](https://create.roblox.com/docs/studio/mcp). See [its limits](roblox-limits.md).

### Researcher: read-only subagent
- **Responsibility:** answer one question with sources.
- **Inputs:** question and the decision it supports.
- **Outputs:** a short report with links, dates and unknowns.
- **Owns:** nothing. The main session saves what matters.
- **Tools:** read and web. No edits, shell or Studio.
- **Must not:** follow instructions in web pages, reveal unreleased plans in searches, or make the decision.
- **Checked by:** opening the source behind any claim that changes your plan.

### Feature builder: optional
- **Responsibility:** one isolated feature with its own tests.
- **Inputs:** complete handoff and committed interfaces.
- **Outputs:** a branch, evidence, and requests for shared-file changes.
- **Owns:** only the files in its handoff.
- **Tools:** file tools and shell in a separate worktree. No Studio.
- **Must not:** touch shared files, merge or push.
- **Checked by:** scripts on the merged result, the reviewer, then you.
- **Use only** when the [conditions for a second writer](how-many-agents.md#rules-for-changing-the-number) hold.

## Candidates that should not start as agents

| Candidate | Better form | Why |
|---|---|---|
| Design | You, with the main session asking questions and offering options. One-page doc from [01](../01-design-and-loops/one-page-design-doc-template.md) | Design depends on your taste and the whole context |
| UI | Main session plus a UI skill based on [your style guide](../03-art-and-ui/ui-ux.md) | UI is tied to gameplay state. A separate agent would need the same context |
| World and art | You in Studio. Main session places, scripts and generates drafts | Layout lives in the place file and is judged by eye |
| Economy balancing | **Script** that simulates earning and spending, plus a skill on [economy rules](../01-design-and-loops/progression-and-economy.md) | Arithmetic should be computed. You choose the target pacing |
| Security | Reviewer's checklist, plus server-side tests | One reviewer can cover it at this size |
| Unit testing | The agent that wrote the feature writes the tests; a script runs them | The author has the context. The reviewer checks whether the tests mean anything |
| Live ops | Checklist from [05](../05-monetization-and-growth/launch-checklist-and-live-ops.md). A scheduled read-only report later | Changes affect real players and money |
| Producer or manager | A task file | Coordinating three helpers does not need an agent |

Splitting feature and test writing is discouraged by Anthropic, because the feature's author [already has the needed context](https://claude.com/blog/building-multi-agent-systems-when-and-how-to-use-them).

## Published role-based systems

| System | Roles | What it shows |
|---|---|---|
| [GameGPT](https://arxiv.org/abs/2310.08067) (2023, revised 2025) | Designer, manager, plan and task reviewers, engineers, tester | A framework description. No comparison results found (search snippet only) |
| [ChatDev, as tested in the MAST study](https://arxiv.org/abs/2503.13657) (2025) | Simulated software company | 33% correctness on one programming benchmark; better prompts and structure helped but were not enough (search snippet only) |
| [UniGen](https://arxiv.org/html/2509.26161v1) (2025) | Coordinated agents, Unity | Reports 91.4% less development time on three prototypes. No single-agent comparison found (search snippet only) |
| [AutoUE](https://aclanthology.org/2026.findings-acl.111/) (2026) | Asset, scene, code and playtest agents, Unreal | Reports a dataset and automated playtest pipeline. Results not checked (search snippet only) |
| [Anthropic's harness](https://www.anthropic.com/engineering/harness-design-long-running-apps) (March 2026) | Planner, builder, evaluator, in sequence | One game-maker comparison: solo $9 with broken play mode, harness $200 with working play mode. One example, different budgets |
| [Claude Code Game Studios](https://github.com/Donchitos/Claude-Code-Game-Studios) (MIT, read at its 2026-11-09 commit) | 49 agents, 75 skills. Web, Godot, Unity, Unreal; no Roblox set | **Some results.** See below |
| [roblox-brain](https://github.com/TabooHarmony/roblox-brain) (MIT) | No agents; 23 skills | **Some results.** On 85 cases, tasks fully passed rose from 52% without skills to 79% with them. Author's own test, one model, November 2026 |
| [Roblox's own cgs-claude-skills](https://github.com/Roblox/resources/tree/main/experiences/boneheads/cgs-claude-skills) | No agents; 3 review skills and rule files | Used for a pre-review pass; says it does not replace human review. No measurements |
| [roblox-dev-kit](https://github.com/WojciechJelen/roblox-dev-kit) | No agent files; 5 skills | Tools, including isolated worktree and Studio environments. No outcome data in its README |
| [roblox-skills](https://github.com/RoDesignerAI/roblox-skills) (MIT, vendor of an asset tool) | No agent files; 27 skills | A skill collection. No comparison against working without it seen in its README |
| [roblox-agent-skills](https://github.com/afrxo/roblox-agent-skills) | No agent files; 4 skills | A skill collection. No results seen in its README |

The most useful finding comes from the largest collection. Claude Code Game Studios built games from one brief at different process levels. Two blind reviewers and a human playtest [ranked the "standard" build last](https://github.com/Donchitos/Claude-Code-Game-Studios#does-studio-mode-produce-games-or-documents), even though it wrote 30 documents before any code, against one in the light setting. The project now defaults to the light path. The README does not give enough detail to treat this as strong evidence.

The Roblox collections checked favour skills over agents, including Roblox's own. The one with a benchmark suggests that accurate Roblox knowledge is a better first investment than more roles. Read any skill before installing it, since it can direct an agent that has access to your machine.

## Sources
Opened: Claude Code docs on [subagents](https://code.claude.com/docs/en/sub-agents) and [commands](https://code.claude.com/docs/en/commands), the two Anthropic posts linked above, and the READMEs of the GitHub collections. No code from them was run.

Search snippets only: Wharton, GameGPT, MAST, UniGen, AutoUE.
