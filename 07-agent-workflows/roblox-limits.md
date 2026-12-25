# Roblox-specific limits

## Key takeaways
- Code can be split between agents and merged in Git. Maps, terrain and other place content mostly cannot.
- Treat each Studio window as a single-user resource.
- An agent can show that a feature works. It cannot show that the game is fun.
- Official Studio MCP docs were read from the creator-docs repository on 2026-12-25. Roblox changes these tools often.

## Files versus place content

| Content | Where it lives | Can agents work in parallel? |
|---|---|---|
| Luau code and typed config | Text files through Rojo or Script Sync | Yes, with separate file ownership |
| `.model.json`, `.rbxmx` | Text, but `.rbxmx` diffs can be large | One owner per file |
| `.rbxm`, `.rbxl` | Binary | No. One owner, reviewed in Studio |
| Terrain, lighting, layout, most meshes | Place file | No. One editor at a time |

Roblox's guidance for most teams using Git is [partially managed Rojo](https://create.roblox.com/docs/projects/rojo): Git owns code and config, and the place owns art and layout. Important consequences:
- Studio edits to Rojo-managed files are [overwritten on the next sync](https://create.roblox.com/docs/projects/rojo/partially-managed). An agent must not edit those scripts with Studio MCP's `multi_edit`.
- Rojo live sync [cannot set mesh IDs, terrain or CSG parts](https://create.roblox.com/docs/projects/rojo/fully-managed).
- A Git worktree does not contain map changes that exist only in the place file. Reverting a commit does not revert them either. Save a place version before an agent edits the map.

Choose one way to edit scripts, files or Studio, and put it in CLAUDE.md. For setup, see [the Claude Code workflow guide](../04-engineering-and-tools/claude-code-workflow.md).

## Sharing Studio

A [Studio window holds one place at a time](https://create.roblox.com/docs/studio/mcp). Two agents using the same window can stop each other's playtest or test the wrong code.

- **Default:** one agent uses Studio at a time. While the playtester runs, the main session does not edit synced files, change the place or press Play.
- **If you need two:** every MCP call takes a `studio_id`, so separate windows are officially supported. Give each worker its own worktree, saved place copy, Rojo port and Studio ID. [roblox-dev-kit](https://github.com/WojciechJelen/roblox-dev-kit#parallel-agents-with-separate-studio-instances) documents this setup.
- **Still shared:** cloud assets, account state and Studio's shared content folder, as the same project warns. So are data stores, if both copies use the same experience.
- **IDs change:** a window can get a new ID when its place closes. List the windows again and confirm the target.
- A DevForum report describes the MCP connection failing when a new Studio window opens while the server is running ([thread](https://devforum.roblox.com/t/studiomcp-fails-to-list-studio-instances-after-new-studio-window-opens-while-studiomcp-is-already-running/4729586), search snippet only).

## What agents can check through Studio MCP

The [official server](https://create.roblox.com/docs/studio/mcp) can start and stop play, run Luau, read the console, move the character, send keyboard and mouse input, take screenshots and record video.

| Agents check well | Agents check poorly | A person must judge |
|---|---|---|
| Errors in the console | Animation and visual polish | Fun, tension and pacing |
| Server state after an action | Subtle layout problems | Whether controls feel good |
| Purchase or reward logic, using test data | Drag, hold and complex timing | Whether a new player understands |
| Reaching a place, opening a menu | Real multiplayer behaviour | Humour, theme and appeal |
| Repeating a known sequence | Real phone performance | Whether friends want to play together |

### Known weaknesses
- **A pass can be wrong.** Roblox says its playtest agent may return Pass when other evidence shows failure ([announcement](https://devforum.roblox.com/t/studio-beta-studio-assistant-mcp-playtest-agent/4566767), search snippet only). Ask for evidence.
- **Roblox's playtest agent has limits.** The beta announcement listed a 50-turn limit, a daily cap and unreliable dragging and holding (same source, search snippet only). These may have changed.
- **Screenshots can miss things.** Users report missing BillboardGui, ProximityPrompt and top-bar UI in play mode ([thread](https://devforum.roblox.com/t/mcp-screencapture-omits-billboardgui-default-proximityprompt-and-roblox-top-bar-ui-during-play-mode/4736693), search snippet only). Look at the real screen before chasing a missing element.
- **Seeing helps, but not enough.** On GameDevBench (Godot), Claude Sonnet 4.5 went from about 34% to 45% with video feedback. Average success was 56% on gameplay tasks and 37% on 2D graphics ([ICML version](https://icml.cc/virtual/2026/67937), search snippet only).
- **Checks by code beat checks by eye.** In SWE-Game, executable checks matched human labels with 92.6% balanced accuracy, against 78.4% for a model judging video ([paper](https://arxiv.org/pdf/2609.33678), search snippet only). Prefer reading server state to judging a screenshot.

### Better automated checks
Studio has scripted services for [multi-client tests with up to 8 clients, device simulation and virtual input](https://create.roblox.com/docs/studio/testing-modes). Put stable checks in scripts using these, and let the playtester explore what scripts do not cover. The [Luau execution API](https://create.roblox.com/docs/projects/file-based-workflows) can run tests from CI.

## Your playtest

Agents make it easy to get many small changes that each pass but do not add up. For each build:
1. Play from the start without reading the change list. Note where you get bored or confused.
2. Play on a phone.
3. Then check the specific change.
4. Watch someone else play and say nothing.
5. Give the agent observations, such as "I waited eight seconds with nothing to do after the first sale", rather than "make it more fun".

## Safety
- Connected clients can read and change [any place you can open in Studio](https://create.roblox.com/docs/studio/mcp), not only the current one. Consider a separate Roblox account with access only to development places.
- `save_place` never publishes, but the separate Open Cloud tool [can change live game settings and products](https://create.roblox.com/docs/studio/mcp-open-cloud) if you enable those scopes. Leave write scopes off by default.
- Use a separate development experience. Data stores are [scoped to the experience](https://create.roblox.com/docs/projects/file-based-workflows), so a second place inside your live game still shares its data.
- Inspect scripts in any inserted free model before you run it.

## Sources
Opened (via the [creator-docs repository](https://github.com/Roblox/creator-docs)): Studio MCP, Open Cloud with MCP, testing modes, file-based workflows and the Rojo pages. Also the roblox-dev-kit README.

Search snippets only: DevForum threads, GameDevBench, SWE-Game.
