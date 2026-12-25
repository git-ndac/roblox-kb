# Starter stacks and learning path

*Checked 25 Dec 2026. The stack choices are our judgement, built on the linked docs. No stack was installed or run here.*

## Key takeaways
- **Solo with Claude Code (main pick):** Rojo + Git for scripts, Roblox's official Claude plugin for Studio, automatic checks, ProfileStore. Setup is in [claude-code-workflow.md](claude-code-workflow.md).
- **Complete beginner without an AI tool:** Studio only. Add nothing until you have finished something small.
- **Experienced programmer:** the main pick plus Wally packages, unit tests and CI.
- Whichever you choose, learn enough Luau to answer: *where does this run, who can lie to it, and what happens when it fails?*

## Stack 1: solo developer using Claude Code (recommended)

| Need | Use | Why |
|---|---|---|
| Edit code | Claude Code + VS Code, files in Git | Every AI change is a diff you can read and undo |
| Files → Studio | [Rojo, partially managed](https://github.com/Roblox/creator-docs/blob/main/content/en-us/projects/rojo/partially-managed.md) | Git owns code, the place owns art. Roblox recommends this for most teams that use Git |
| See and test in Studio | [Official Roblox Studio plugin](https://github.com/Roblox/roblox-studio-agent-plugin) | Playtests, console, screenshots, instance editing |
| Tool versions | [Rokit](https://github.com/rojo-rbx/rokit) | One file pins every tool |
| Catch mistakes | `--!strict`, `luau-lsp`, `selene`, `StyLua` | Cheap checks Claude can run itself |
| Saving | [ProfileStore](https://github.com/MadStudioRoblox/ProfileStore) | Session locking and autosave are easy to get wrong by hand |
| Remotes | Plain RemoteEvents, validated | Easier to review than generated networking code |
| UI | Built in Studio, or [react-luau](https://github.com/Roblox/react-luau) if the UI gets complex | Learn one approach, not three |
| Framework | None. ModuleScripts with `start()` | [Roblox's own pattern](https://github.com/Roblox/creator-docs/blob/main/content/en-us/scripting/locations.md); the popular Knit framework is archived |

**Simpler variant:** swap Rojo for [Script Sync](https://github.com/Roblox/creator-docs/blob/main/content/en-us/scripting/sync.md). This is what [Roblox's AI-editor guide](https://github.com/Roblox/creator-docs/blob/main/content/en-us/ai/coding-harness.md) uses, and its [workflow page](https://github.com/Roblox/creator-docs/blob/main/content/en-us/projects/file-based-workflows.md) points solo, single-place projects that way. You give up packages via Wally and simple command-line builds.

**Wait until you feel the pain before adding:** Wally, a networking library (Zap, Blink), an ECS (jecs), roblox-ts, CI, a fully managed Rojo project. Roblox says most teams [don't need fully managed](https://github.com/Roblox/creator-docs/blob/main/content/en-us/projects/file-based-workflows.md).

## Stack 2: complete beginner, no external tools
Studio's script editor, Studio's built-in **Assistant** (try [Plan mode, then Build](https://github.com/Roblox/creator-docs/blob/main/content/en-us/ai/build-with-assistant.md)), Version History as undo, and Roblox's [core curriculum](https://github.com/Roblox/creator-docs/blob/main/content/en-us/tutorials/curriculums/core/index.md).

Why: installing five command-line tools before knowing what a RemoteEvent is wastes your motivation. Move to Stack 1 when you want a history of changes, or when scripts outgrow what you can remember.

## Stack 3: experienced programmer
Stack 1, plus:
- **[Wally](https://github.com/UpliftGames/wally)** for packages, with [wally-package-types](https://github.com/JohnnyMorganz/wally-package-types) so types survive.
- **[jest-roblox](https://github.com/Roblox/jest-roblox)** for tests.
- **CI:** on each push run StyLua, selene, luau-lsp and `rojo build`. On release, publish to a *test* game first through the [place publishing API](https://github.com/Roblox/creator-docs/blob/main/content/en-us/projects/rojo/fully-managed.md). Roblox's [place-ci-cd-demo](https://github.com/Roblox/place-ci-cd-demo) shows the shape, but it is archived.
- **Optional:** [roblox-ts](https://github.com/roblox-ts/roblox-ts) if you strongly prefer TypeScript (most examples are in Luau); [jecs](https://github.com/Ukendio/jecs) for games with thousands of similar entities; [Zap](https://github.com/red-blox/zap) or [Blink](https://github.com/1Axen/blink) once bandwidth is a *measured* problem.

Unlearn: you do not control the process lifetime, clients are hostile by default, and a yield can happen inside most engine calls ending in `Async`.

## Learning path from zero, aimed at reviewing AI-written code
Move on when you can do the "prove it" without help. Times vary too much to promise.

| Stage | Learn | Prove it |
|---|---|---|
| 1. Studio and Luau | [Coding fundamentals 1-6](https://github.com/Roblox/creator-docs/blob/main/content/en-us/tutorials/fundamentals/coding-1/landing.md): properties, functions, conditions, loops, tables | Write, without AI, a part that changes colour and gives a point when touched |
| 2. A whole small game | [Core curriculum](https://github.com/Roblox/creator-docs/blob/main/content/en-us/tutorials/curriculums/core/index.md): build, script, save, publish | Publish a tiny game privately |
| 3. **Client and server** | [Client-server runtime](https://github.com/Roblox/creator-docs/blob/main/content/en-us/projects/client-server.md), [RemoteEvents](https://github.com/Roblox/creator-docs/blob/main/content/en-us/scripting/events/remote.md) | Say for any script where it runs, who sees its changes and what it can read |
| 4. **Hostile input** | [Client-server boundary](https://github.com/Roblox/creator-docs/blob/main/content/en-us/scripting/security/client-server-boundary.md) | Break your own shop from the client's command bar, then fix it |
| 5. **Failure and time** | [Data store best practices](https://github.com/Roblox/creator-docs/blob/main/content/en-us/cloud-services/data-stores/best-practices.md), yielding, `pcall` | Explain what happens if a save fails, or a player leaves mid-load |
| 6. Set up Stack 1 | [Workflow file](claude-code-workflow.md) | Claude makes a change, all checks pass, you explain every line of the diff |
| 7. Bigger systems | [Gameplay scripting curriculum](https://github.com/Roblox/creator-docs/blob/main/content/en-us/tutorials/curriculums/gameplay-scripting/index.md) (laser tag); read [Plant](https://github.com/Roblox/creator-docs/blob/main/content/en-us/resources/plant-reference-project.md) | Add a feature to a sample without breaking it |
| 8. Performance | [Performance file](performance-low-end-mobile.md) | Find the worst frame in your game and name its cause |

Already comfortable coding games with Claude Code? Skim 1-2 in a weekend-sized project, then slow down for **3, 4 and 5**. They differ most from single-player engines, and they are where a plausible-looking AI answer does the most damage.

**Learning with Claude instead of around it:** ask it to explain each decision and show the doc page behind it; predict what a diff does before asking; write one small script a week by hand.

## Ten questions for every AI diff
1. Is this Script, LocalScript or module running where I think it is?
2. Does the server accept any price, amount, damage or position from the client?
3. What if this remote is called 100 times a second, or with nil, NaN or a table?
4. Is there a yield between a check and the change it protects?
5. What happens if the player leaves halfway through?
6. If the load failed, could this overwrite real data?
7. Does every connection, thread and per-player table get cleaned up?
8. Will the client cope if this part has not streamed in?
9. Does it run every frame, and does it need to?
10. Are there new `:: any` casts, blanket `pcall`s or unfamiliar APIs?

## Common mistakes
- Collecting tools instead of finishing a game.
- Following a tutorial from before 2024 for Knit, Roact or DataStore2.
- Moving to an ECS or TypeScript to avoid learning client-server basics.

## Gaps
We found no measured comparison of these stacks (time saved, bugs avoided). Roblox's video guides were read as transcripts only.

## Sources
[File-based workflows](https://github.com/Roblox/creator-docs/blob/main/content/en-us/projects/file-based-workflows.md) · [Coding harness](https://github.com/Roblox/creator-docs/blob/main/content/en-us/ai/coding-harness.md) · [Build with Assistant](https://github.com/Roblox/creator-docs/blob/main/content/en-us/ai/build-with-assistant.md) · [Script locations](https://github.com/Roblox/creator-docs/blob/main/content/en-us/scripting/locations.md) · repositories in the [catalogue](github-catalogue.md)
