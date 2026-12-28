# Workflow by phase

## Key takeaways
- Start with one session and add helpers as risk grows. Most phases need one writer.
- Every phase ends with a decision you make after playing, not with an agent's report.
- Set the stop condition before starting, so a weak idea does not get endless polish.
- Pass work through files: a one-page design, task handoffs and commits.

This page owns how many agents and which roles to use in each phase. What to build and read in each phase, and the gate questions, are in [BUILD-A-GAME.md](../BUILD-A-GAME.md). This workflow is our recommendation, built from the evidence in [how-many-agents.md](how-many-agents.md). The time and attempt limits are suggested starting points, not measured values.

| Phase | Writers | Helpers | You decide |
|---|---|---|---|
| Idea | 0-1 | Up to 3 researchers, briefly | Which idea to prototype |
| Prototype | 1 | None | Fun enough to continue? |
| Vertical slice | 1 | Reviewer, playtester | Would strangers replay it? |
| Production | 1, sometimes 2 | Reviewer, playtester, researcher as needed | What to cut |
| Launch | 1 | Reviewer, playtester | Publish or hold |
| Live updates | 1 | Reviewer, playtester; read-only report | Keep, change or revert |

## The loop for each task

1. **You** state the player outcome.
2. **Main session** drafts the [handoff](templates/task-handoff.md). You correct the checks.
3. **Main session** builds, runs the scripts and commits.
4. **Reviewer** reads the diff if it touches shared systems. **Playtester** runs the checks. They can run together, because one reads files and the other uses Studio. The main session leaves both alone.
5. **Main session** fixes confirmed problems. After two rounds, stop and rethink the approach.
6. **You** play it, then accept, change or cut.

## 1. Idea
- **Setup:** main session. Researchers only for separate questions, such as comparable games, audience and platform rules.
- **Handoff out:** a [one-page design](../01-design-and-loops/one-page-design-doc-template.md) with the core loop, first minute, audience and riskiest assumption.
- **You decide:** pick one idea from two or three. Use the [genre guide](../02-genres-and-case-studies/genre-selection-guide.md).
- **Watch for:** agents that agree with everything. Ask for the strongest reason each idea will fail.
- **Stop when:** you can say what the player does repeatedly and why it might be fun. Avoid a long design document.

## 2. Prototype
- **Setup:** main session only. One throwaway place, basic parts, no saving or store.
- **Handoff:** short prompts in the same session. You play every few minutes and describe what felt wrong.
- **You decide:** continue, change or drop. Play it on a phone too.
- **Checks:** it runs and the loop can be repeated. Skip formal review; do not publish it.
- **Stop when:** you want another round without prompting, or three different versions of the loop have failed. Then change the idea instead of adding features.

## 3. Vertical slice
One short, finished-quality section: loop, UI, art style, sound, saving, first session.
- **Setup:** main session. Add the reviewer for remotes and saving, and the playtester for regression checks. Write skills for rules you keep repeating.
- **Handoff:** task files with acceptance checks. Commit shared types, remotes and data shapes now.
- **You decide:** art direction, feel, and whether testers come back.
- **Checks:** [definition of done](templates/definition-of-done.md), multi-client test, real phone, and people who have never seen it.
- **Stop when:** outside testers understand it without help and some choose to replay. If they do not, return to the prototype. More content will not fix it.

## 4. Production
- **Setup:** main session as builder and integrator. Allow one feature builder in a worktree when the [conditions](how-many-agents.md#rules-for-changing-the-number) hold. Bulk content goes through a fixed schema and a validation script.
- **Handoff:** interface first, then feature branches, then one merge at a time. Test after each merge.
- **You decide:** weekly, what to cut. Play the whole game, not only new parts.
- **Checks:** scripts on every commit, reviewer on shared systems, playtester on the main path.
- **Stop when:** the planned scope is done, or two builds are waiting for you. Pause new work until you have played them.

## 5. Launch
- **Setup:** feature freeze. One writer fixes bugs. Run the reviewer over all remotes, saving and purchases, and the playtester over the first session and store.
- **Handoff:** a release note with commit, place version, rollback version and known problems.
- **You decide:** publish. No agent should hold this permission.
- **Checks:** [launch checklist](../05-monetization-and-growth/launch-checklist-and-live-ops.md), [policy](../05-monetization-and-growth/policy-and-safety.md), real devices, a small test audience, one test purchase.
- **Stop when:** any purchase, data-loss or joining bug is open. Hold the launch.

## 6. Live updates
- **Setup:** one writer. A read-only session or scheduled job may summarise errors, reviews and [metrics](../05-monetization-and-growth/analytics-and-benchmarks.md).
- **Handoff:** one change with the metric it should move, how long to wait, and what would make you revert.
- **You decide:** what to change, prices and events, and when to roll back.
- **Checks:** old saves load, new and old servers can coexist during rollout, rollback is ready.
- **Stop when:** the revert condition is met. Roll back first and investigate afterward.
- **Watch for:** player reviews and chat are untrusted text. Do not give an agent that reads them permission to publish or edit.

## Handoffs that work
- Name the outcome, owned files, interfaces and checks. Anthropic says each subagent needs an [objective, output format, tool guidance and clear boundaries](https://www.anthropic.com/engineering/multi-agent-research-system). Vague instructions caused duplicate work and gaps.
- Agree on the checks before building. Anthropic's harness had the builder and evaluator settle a [contract first](https://www.anthropic.com/engineering/harness-design-long-running-apps), through files.
- Give the reviewer the result and criteria, not the history.
- A normal subagent [does not see your conversation](https://code.claude.com/docs/en/sub-agents), so put your decisions in the handoff.

## Sources
Opened: [Anthropic research system](https://www.anthropic.com/engineering/multi-agent-research-system), [Anthropic harness design](https://www.anthropic.com/engineering/harness-design-long-running-apps), [Claude Code subagents](https://code.claude.com/docs/en/sub-agents). The phase structure and limits are this knowledge base's judgement.
