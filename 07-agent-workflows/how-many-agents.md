# How many agents

## Key takeaways
- Default: one writer, zero to two read-only helpers, one user of each Studio window.
- Parallel agents help with work that splits into independent questions. They hurt when pieces depend on each other, which is common in game code.
- No source found gives a best number for games. The defaults here are judgement.
- Your playtesting time caps useful output sooner than Claude Code's own limits do.

## What the evidence says

### Against several writers
- **CooperBench (January 2026), Measured.** Over 600 tasks gave agents compatible but overlapping features in one repository. GPT-5 and Claude Sonnet 4.5 reached about 25% success as a pair, roughly half the rate of one agent doing both features. Messaging reduced merge conflicts but did not raise overall success ([paper](https://arxiv.org/html/2601.13295), search snippet only). The authors' repository states that coordinating agents [perform much worse than a single agent](https://github.com/cooperbench/CooperBench) given the same total work.
- **More agents, lower success.** A separate 46-task sample reported 68.6% with two agents, 46.5% with three and 30.0% with four ([SAP write-up](https://www.sap.com/research/introducing-cooperbench-understanding-collaboration-between-ai-coding-agents), search snippet only). Do not compare these with the 25% figure; the tasks differ.
- **Google and MIT scaling study (December 2025), Measured.** Across 180 configurations, multi-agent setups gained 81% on a parallelizable finance task and lost 39-70% on sequential reasoning. Errors were amplified 17.2x with independent agents and 4.4x with a central coordinator. Adding agents tended to give diminishing or negative returns once one agent already passed about 45% ([paper](https://arxiv.org/html/2512.08296), search snippet only). These were not game tasks.
- **Same model in different roles.** A January 2026 paper reports that one agent playing each role in turn can match workflows whose agents share the same base model, at lower cost ([paper](https://arxiv.org/abs/2601.12307), search snippet only).

### For extra agents, in specific jobs
- **Research.** Anthropic's multi-agent research system beat a single agent by 90.2% on its internal evaluation, but the same post says most coding tasks have [fewer parallelizable parts](https://www.anthropic.com/engineering/multi-agent-research-system) than research (June 2025).
- **Checking.** Anthropic recommends a [verification subagent](https://claude.com/blog/building-multi-agent-systems-when-and-how-to-use-them) that gets the result and success criteria, not the build history (January 2026).
- **Review.** Cognition says its reviewer finds an average of 2 bugs per pull request, about 58% severe, and works best with no shared context ([post](https://cognition.ai/blog/multi-agents-working), April 2026, search snippet only). This is a vendor describing its own product.
- **Large jobs with a strong automatic check.** Sixteen agents wrote a 100,000-line C compiler for just under $20,000. When the remaining work became one large task, [all 16 hit the same bug](https://www.anthropic.com/engineering/building-c-compiler) and overwrote each other's fixes. It recovered by splitting the work against a known-good compiler (February 2026). A game has no equivalent known-good answer for "is this fun".

### Vendor guidance
- **Anthropic:** start with the simplest approach. Splitting by job type is ["often counterproductive"](https://claude.com/blog/building-multi-agent-systems-when-and-how-to-use-them); in one experiment, planner, implementer, tester and reviewer agents spent more tokens coordinating than working.
- **Claude Code docs:** for sequential work, same-file edits or many dependencies, use a single session or subagents. For agent teams, [start with 3-5 teammates](https://code.claude.com/docs/en/agent-teams); three focused ones often beat five scattered ones. Begin with research and review rather than parallel coding.
- **OpenAI:** summaries of its agent guide say to start with one agent and split when complexity requires it ([guide](https://openai.com/business/guides-and-resources/a-practical-guide-to-building-ai-agents/), search snippet only).

### Where sources disagree
- Cognition went from ["Don't Build Multi-Agents"](https://cognition.ai/blog/dont-build-multi-agents) to supporting extra agents that review or advise while one agent writes (search snippets only). That narrows its position rather than reversing it.
- Anthropic's three-agent harness built a working game maker where a solo run produced a broken one ([post](https://www.anthropic.com/engineering/harness-design-long-running-apps), March 2026). Its agents worked in turn, with one builder. With a newer model, the author removed parts of the harness and found the evaluator worthwhile only for work beyond what the model does reliably alone.
- Claude Code allows [64 subagents at once](https://code.claude.com/docs/en/sub-agents) on most machines. That is a safety limit, not a target.

Most of these results use models older than those available now. Coordination may have improved, but so has the single agent.

## Two different numbers

**Defined roles** cost little while idle, but each needs maintenance and can be picked at the wrong time. Three is enough to start.

**Agents running** each use tokens and produce something you must check. This is the number to control.

## Your capacity

Work backward from playtesting. An example with made-up numbers: if you have 90 minutes tonight and each change needs 15 minutes to play, adjust and accept, you can finish at most six. A second builder does not change that.

Industry reports point the same way. Bain's 2026 report says developers completed about 21% more tasks with AI while review time rose 91% ([summary](https://ciodive.com/news/bain-co-technology-AI-coding-deployment/831938), search snippet only). Practitioners range from "a couple" of sessions to [about a dozen](https://mergify.com/blog/how-agents-work-with-parallel-agents) (search snippet only). These are opinions from teams with strong automated tests.

## What splits well in a Roblox game

| Splits well | Keep with one writer |
|---|---|
| Researching separate questions | The core loop and its feel |
| Read-only audits, each with a different focus | Remotes, player data, shared types |
| Unit tests for finished pure functions | Combat, movement and camera, which affect each other |
| Bulk content that follows a fixed schema, such as item configs | Economy values, which form one system |
| Two features with no shared files or Studio objects | Anything in the same place file or Studio window |

## Rules for changing the number

Add a second writer only if all of these are true:
1. Code is the bottleneck. You are not behind on playtesting.
2. The features share no files, remotes, data schema or Studio objects.
3. Shared interfaces are committed before either starts.
4. Each feature has checks a script can run.
5. You could explain both changes after reading their diffs.

Go back to one writer when any of these happens:
- a merge needs more than trivial fixing
- both features pass alone but fail together
- two builds are waiting for you
- you approve something you did not understand

Test it on your own project: do two similar pairs of features, one pair in sequence and one in parallel. Record your own minutes, tokens and rework. That tells you more than any benchmark here.

## Sources
Opened: [Anthropic research system](https://www.anthropic.com/engineering/multi-agent-research-system), [Anthropic when to use multi-agent](https://claude.com/blog/building-multi-agent-systems-when-and-how-to-use-them), [Anthropic harness design](https://www.anthropic.com/engineering/harness-design-long-running-apps), [Anthropic C compiler](https://www.anthropic.com/engineering/building-c-compiler), [Claude Code agent teams](https://code.claude.com/docs/en/agent-teams), [Claude Code subagents](https://code.claude.com/docs/en/sub-agents), [CooperBench repository](https://github.com/cooperbench/CooperBench).

Search snippets only: the arXiv papers, SAP, Cognition, OpenAI, CIO Dive and Mergify links above.
