# Failure modes and cost control

## Key takeaways
- The common failures are vague tasks, shared files, unproven "done" claims and too many builds waiting for you.
- Fix failures with smaller tasks, ownership, scripts and evidence before adding an agent.
- Extra agents cost several times more tokens. Published multipliers range from about 3x to 15x and use different baselines.
- A checking pass can be cheap compared with building. Agents that talk to each other often are not.

## Failure modes

| Failure | How it looks | Fix |
|---|---|---|
| **Conflicting edits** | Work disappears or one feature breaks another | One writer. Otherwise separate files, separate worktrees, one merge at a time |
| **Clean merge, broken game** | Both branches pass alone and fail together | Commit interfaces first. Test the merged result |
| **Lost context** | The worker rebuilds something or ignores a decision | Use the [handoff](templates/task-handoff.md), including decisions already made |
| **Role relay** | Designer, coder and tester agents pass documents around | Keep one feature with one agent |
| **Errors that build up** | Later work depends on a wrong early assumption | Play and commit after each small step. Verify facts before building on them |
| **False "done"** | "All tests pass", with no output | Require evidence. Unproven checks count as not tested |
| **Lenient checker** | The tester notices a bug and excuses it | Pass or fail against written checks. Sometimes include a known bug |
| **Overeager reviewer** | Long lists of unlikely problems | Require a trigger and consequence. Drop unconfirmed items |
| **Tests bent to pass** | An assertion is weakened | Review test changes first. Keep key tests in protected files |
| **Studio collision** | Playtest stops, or tests old code | One user per window. Record commit and `studio_id` |
| **Sync overwrite** | Studio script edits vanish | Edit synced scripts only on disk |
| **Stale worktree** | The worker cannot find a new module | Push first, or set `worktree.baseRef` to `"head"`. State the base commit |
| **Endless loop** | The same fix is tried repeatedly | `maxTurns`, and stop after three identical failures |
| **Document pile** | Plans grow while nothing is playable | One-page design, then a build |
| **Feature pile** | Many working features, no reason to replay | No new feature while a build waits. Cut weekly |
| **Prompt injection** | A web page, free model or player message steers the agent | Read-only tools for untrusted text. No publishing or secrets |
| **Unsafe automation** | A live setting, price or save format changes | A person publishes. Separate development experience. Minimal Open Cloud scopes |

Evidence for several of these:
- Out of the box, Anthropic's evaluator [found real problems and then talked itself into approving them](https://www.anthropic.com/engineering/harness-design-long-running-apps). It took several rounds of tuning and still missed bugs.
- Verifiers may run a few tests and [declare victory early](https://claude.com/blog/building-multi-agent-systems-when-and-how-to-use-them). Name the full set of checks.
- In CooperBench, agents held wrong assumptions about a partner's work, duplicated effort and overwrote changes ([paper](https://arxiv.org/html/2601.13295), search snippet only).
- With a weak automatic check, an agent [solves the wrong problem](https://www.anthropic.com/engineering/building-c-compiler).

When something fails twice, ask which is missing: a clear outcome, a fact, a permission limit or a check. Fix that first.

## Cost figures

Each figure has its own baseline. Do not multiply them together or use them as a quote for your game.

| Figure | Source and date |
|---|---|
| Single agents use about 4x the tokens of chat; multi-agent systems about 15x chat | [Anthropic, June 2025](https://www.anthropic.com/engineering/multi-agent-research-system), research tasks |
| Multi-agent typically uses 3-10x the tokens of one agent for equivalent work | [Anthropic, January 2026](https://claude.com/blog/building-multi-agent-systems-when-and-how-to-use-them) |
| Agent teams use about 7x a standard session when teammates run in plan mode | [Claude Code docs, checked 2026-12-25](https://code.claude.com/docs/en/costs) |
| Game maker: $9 and 20 minutes solo; $200 and 6 hours with planner, builder and evaluator | [Anthropic, March 2026](https://www.anthropic.com/engineering/harness-design-long-running-apps), one example |
| Browser music app: $124.70 total, of which three checking passes cost $10.39, about 8% | Same post; percentage calculated here |
| C compiler: just under $20,000 with 16 agents | [Anthropic, February 2026](https://www.anthropic.com/engineering/building-c-compiler) |
| Claude Code in companies: about $13 per developer per active day and $150-250 per month on average; below $30 per active day for 90% of users | [Claude Code docs, checked 2026-12-25](https://code.claude.com/docs/en/costs), enterprise use |

The solo and harness game makers differed in budget and design, so the comparison does not prove that three agents are better than one agent with a $200 budget.

## Keeping costs down

1. **Stay with one session** for ordinary work.
2. **Set the task's checks first.** The docs recommend [specific prompts and verification targets](https://code.claude.com/docs/en/costs).
3. **Plan before large changes,** and stop early when the direction is wrong.
4. **Clear the session between unrelated tasks.** Long conversations are re-read with every request.
5. **Move procedures into skills.** One author's Roblox skill set scored slightly higher after being cut from about 1.2 MB to 222 KB, and [cost about 27% less](https://github.com/TabooHarmony/roblox-brain) on held-out cases (self-reported, November 2026).
6. **Let scripts check** formatting, types, schemas and economy arithmetic.
7. **Match the model to the job.** A cheaper model may suit searching. Keep a strong one for integration and review. Test this on your own work.
8. **Review by risk.** Always review saving, purchases and remotes. Colour changes need only your eyes.
9. **Prefer screenshots to video.** Roblox says screenshots are [much cheaper](https://create.roblox.com/docs/studio/mcp).
10. **Set limits:** `maxTurns` on agents, and `--max-budget-usd` on headless runs.
11. **Check `/usage` weekly.** On subscription plans it shows [how much came from subagents](https://code.claude.com/docs/en/costs).

Track two numbers per accepted feature: your minutes and token use. If an added agent does not lower the first or catch real defects, remove it.

## Sources
Opened: the four Anthropic posts linked above, [Claude Code costs](https://code.claude.com/docs/en/costs), [Roblox Studio MCP](https://create.roblox.com/docs/studio/mcp) (via creator-docs), [roblox-brain](https://github.com/TabooHarmony/roblox-brain).

Search snippet only: CooperBench paper.
