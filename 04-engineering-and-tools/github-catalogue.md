# GitHub catalogue

*Snapshot from 25 Dec 2026. Dates are the last commit on the default branch; tags are the newest we saw. Licences were read from each repo.*

## Key takeaways
- For a solo developer using Claude Code, the shortlist is **Rojo, Rokit, StyLua, selene, luau-lsp, ProfileStore, Trove (in RbxUtil), and Roblox's official Claude plugin**.
- Many tutorials still teach dead tools: **Knit, Roact, TestEZ, Foreman/Aftman setups, ProfileService, DataStore2**.
- To learn from complete code, start with **Roblox/resources** (Plant, Boneheads).
- "Not archived" does not mean maintained. Read the verdict, not just the date.
- Check the licence before copying. No licence file means you have no permission to reuse the code.

**Verdicts** are our judgement: **Yes** = safe default; **When needed** = good, but only for a specific problem; **Caution** = young, quiet or awkward licence; **No** = superseded, unsupported or dead. "Not checked" means we did not confirm archived status on the repo page.

## Claude and AI

| Repo | What it does | Licence | Last commit (latest tag) | Archived | New projects? |
|---|---|---|---|---|---|
| [Roblox/roblox-studio-agent-plugin](https://github.com/Roblox/roblox-studio-agent-plugin) | Official plugin connecting Claude Code to Studio | MIT | 2026-11-09 (v0.2.3) | No | **Yes** |
| [Roblox/open-game-eval](https://github.com/Roblox/open-game-eval) | Roblox's benchmark and leaderboard for AI models on Studio tasks | MIT | 2026-10-05 | No | Reference |
| [Roblox/studio-rust-mcp-server](https://github.com/Roblox/studio-rust-mcp-server) | The old separate Studio MCP server, now built into Studio | MIT | 2026-04-03 | **Yes** | No |
| [Chrrxs/robloxstudio-mcp](https://github.com/Chrrxs/robloxstudio-mcp) | Third-party Studio MCP: multi-client tests, breakpoints, profiler, read-only edition | MIT | 2026-12-18 (v3.7.0) | No | Caution: only if the official one falls short |
| [christopher-buss/skills](https://github.com/christopher-buss/skills) | Community agent skills | MIT | 2026-11-14 | No | Caution: read before installing |
| [stackfox-labs/luau-skills](https://github.com/stackfox-labs/luau-skills) | Nine Luau and Roblox skills; very small project | MIT | 2026-05-27 | No | Caution |
| [wojciechjelen/roblox-dev-kit](https://github.com/wojciechjelen/roblox-dev-kit) | Claude Code plugin that installs a whole toolchain and strict template; very small project | MIT | 2026-10-26 | No | Caution: useful to read |
| [brockmartin/roblox-game-skill](https://github.com/brockmartin/roblox-game-skill) | Community game-making skill | **None found** | 2026-03-04 | Not checked | No, because of the licence |

## Tooling

| Repo | What it does | Licence | Last commit (latest tag) | Archived | New projects? |
|---|---|---|---|---|---|
| [rojo-rbx/rojo](https://github.com/rojo-rbx/rojo) | Syncs files into Studio and builds place files | MPL-2.0 | 2026-12-19 (v7.8.1) | No | **Yes** |
| [rojo-rbx/rokit](https://github.com/rojo-rbx/rokit) | Installs and pins tool versions | MIT | 2026-09-27 (v1.2.0) | No | **Yes** |
| [UpliftGames/wally](https://github.com/UpliftGames/wally) | Package manager | MPL-2.0 | 2026-10-12 (v0.3.2) | No | **Yes**, once you need packages |
| [JohnnyMorganz/luau-lsp](https://github.com/JohnnyMorganz/luau-lsp) | Editor support and command-line type checking | MIT | 2026-12-25 (1.71.0) | No | **Yes** |
| [Kampfkarren/selene](https://github.com/Kampfkarren/selene) | Linter that knows Roblox APIs | MPL-2.0 | 2026-11-30 (0.33.0) | No | **Yes** |
| [JohnnyMorganz/StyLua](https://github.com/JohnnyMorganz/StyLua) | Code formatter | MPL-2.0 | 2026-12-13 (v2.7.0) | No | **Yes** |
| [JohnnyMorganz/wally-package-types](https://github.com/JohnnyMorganz/wally-package-types) | Restores types for Wally packages | MIT | 2026-09-26 (v1.7.0) | No | With Wally |
| [lune-org/lune](https://github.com/lune-org/lune) | Runs Luau scripts outside Roblox | MPL-2.0 | 2026-11-30 (v0.11.2) | No | When needed |
| [pesde-pkg/pesde](https://github.com/pesde-pkg/pesde) | Newer package manager | MIT | 2026-12-23 (v0.7.6) | No | Caution: Wally is the one in Roblox's docs |
| [jackTabsCode/asphalt](https://github.com/jackTabsCode/asphalt) | Uploads assets and generates their IDs | MIT | 2026-12-21 (v2.0.2) | No | When needed |
| [Roblox/tarmac](https://github.com/Roblox/tarmac) | Older asset uploader | MIT | 2025-07-23 (v0.8.2) | No | Prefer Asphalt |
| [seaofvoices/darklua](https://github.com/seaofvoices/darklua) | Bundles and transforms Luau | MIT | 2026-07-13 (v0.19.0) | No | When needed |
| [roblox-ts/roblox-ts](https://github.com/roblox-ts/roblox-ts) | Write games in TypeScript | MIT | 2026-12-21 (v3.0.0) | No | When needed: only if you strongly prefer TypeScript |
| [Ransomwave/azul](https://github.com/Ransomwave/azul) | Two-way sync with Studio as source of truth | GPL-3.0 | 2026-12-25 (v2.7.0) | No | Caution: Script Sync is the official equivalent |
| [argon-rbx/argon](https://github.com/argon-rbx/argon) | Alternative to Rojo | Apache-2.0 | 2026-05-18 (2.0.29) | No | Caution |
| [kennethloeffler/rbx-merge](https://github.com/kennethloeffler/rbx-merge) | Readable diffs and merges for Roblox binary files | **None found** | 2026-09-12 (v0.2.0) | No | When needed |
| [Sleitnick/rbxcloud](https://github.com/Sleitnick/rbxcloud) | Command line for Open Cloud | MIT | 2025-03-23 (v0.17.0) | No | Caution: quiet |
| [Roblox/data-stores-batch-processor-cli](https://github.com/Roblox/data-stores-batch-processor-cli) | Bulk data store migrations and deletion | MIT | 2026-10-01 (v1.0.2) | No | When needed; test on a dev game first |
| [luau-lang/luau](https://github.com/luau-lang/luau) | The language itself | MIT | 2026-12-18 (0.751) | No | Reference |
| [luau-lang/lute](https://github.com/luau-lang/lute) | Official standalone Luau runtime | MIT | 2026-12-18 (nightlies) | No | Caution: early |
| [blake-mealey/mantle](https://github.com/blake-mealey/mantle) | Deploys game settings from config; README says no longer maintained | MIT | 2026-05-28 (v0.11.18) | No | No |
| [Roblox/foreman](https://github.com/Roblox/foreman) | Older tool installer | MIT | 2026-12-03 (v1.7.3) | No | No: use Rokit |
| [LPGhatguy/aftman](https://github.com/LPGhatguy/aftman) | Older tool installer | MIT | 2025-07-09 (v0.3.0) | Not checked | No: use Rokit |
| [rojo-rbx/remodel](https://github.com/rojo-rbx/remodel) | Older scripting tool | MIT | 2023 | **Yes** | No: use Lune |

## Player data

| Repo | What it does | Licence | Last commit (latest tag) | Archived | New projects? |
|---|---|---|---|---|---|
| [MadStudioRoblox/ProfileStore](https://github.com/MadStudioRoblox/ProfileStore) | Session-locked player saves | Apache-2.0 | 2025-07-31 | No | **Yes** |
| [leifstout/dataService](https://github.com/leifstout/dataService) | Saving plus replication to clients | MIT | 2026-02-25 | No | Caution: small |
| [paradoxum-games/lyra](https://github.com/paradoxum-games/lyra) | Saves with transactions across players | MIT | 2026-03-25 (v0.6.0) | No | Caution: README warns it is early |
| [nezuo/lapis](https://github.com/nezuo/lapis) | Session-locked saves; the author no longer maintains it | MIT | 2026-12-11 (v0.3.3) | No | No |
| [noahrepublic/DataKeep](https://github.com/noahrepublic/DataKeep) | Session-locked saves | MIT | 2025-09-14 (v7.0.0) | Not checked | Caution |
| [MadStudioRoblox/ProfileService](https://github.com/MadStudioRoblox/ProfileService) | Predecessor to ProfileStore | Apache-2.0 | 2024-10-13 | No | No |
| [Kampfkarren/Roblox](https://github.com/Kampfkarren/Roblox) | DataStore2; Roblox advises against it for new games | Custom | 2023-03-17 | No | No |

## Networking and replication

| Repo | What it does | Licence | Last commit (latest tag) | Archived | New projects? |
|---|---|---|---|---|---|
| [red-blox/zap](https://github.com/red-blox/zap) | Generates compact, type-checked remotes; rewrite under way, 0.6.x maintained | MIT | 2026-06-23 (v0.6.29) | No | When needed |
| [1Axen/blink](https://github.com/1Axen/blink) | Same idea as Zap; 1.0 in pre-release | MIT | 2026-09-19 (v1.0.0-pre.12) | No | When needed; v0.18.9 was the newest non-preview tag |
| [ffrostfall/ByteNet](https://github.com/ffrostfall/ByteNet) | Compact remotes with no build step | MIT | 2025-08-01 (v0.4.3) | No | Caution: quiet |
| [MadStudioRoblox/Replica](https://github.com/MadStudioRoblox/Replica) | Replicates server state to clients | Apache-2.0 | 2025-08-07 | No | When needed; pairs with ProfileStore |
| [Data-Oriented-House/Squash](https://github.com/Data-Oriented-House/Squash) | Packs data into buffers | MIT | 2026-01-03 (v5.0.0) | Not checked | When needed |
| [imezx/Warp](https://github.com/imezx/Warp) | Fast remotes; pre-release | MIT | 2026-10-10 (1.1.0-pre8) | No | Caution |
| [leifstout/networker](https://github.com/leifstout/networker) | Small networking wrapper | MIT | 2026-01-23 | Not checked | Caution |
| [littensy/remo](https://github.com/littensy/remo) | Typed remotes, mostly for roblox-ts | MIT | 2025-12-01 (v1.5.2) | Not checked | Caution |
| [roblox-aurora/rbx-net](https://github.com/roblox-aurora/rbx-net) | Older typed remotes for roblox-ts | MIT | 2025-01-30 | Not checked | Caution: quiet |
| [MadStudioRoblox/ReplicaService](https://github.com/MadStudioRoblox/ReplicaService) | Predecessor to Replica | Apache-2.0 | 2024-10-16 | Not checked | No |
| [red-blox/Red](https://github.com/red-blox/Red) | Older networking library | MIT | 2024-02 | **Yes** | No |

## Frameworks and entity systems

| Repo | What it does | Licence | Last commit (latest tag) | Archived | New projects? |
|---|---|---|---|---|---|
| [Ukendio/jecs](https://github.com/Ukendio/jecs) | Fast entity component system | MIT | 2026-12-04 (v0.11.0) | No | When needed: many similar entities |
| [centau/ecr](https://github.com/centau/ecr) | Entity component system | MIT | 2026-09-03 (v0.9.0) | No | When needed |
| [YetAnotherClown/planck](https://github.com/YetAnotherClown/planck) | Orders and schedules ECS systems | MIT | 2026-09-24 | Not checked | With an ECS |
| [PepeElToro41/replecs](https://github.com/PepeElToro41/replecs) | Replication for jecs | MIT | 2026-10-24 (v0.4.0-rc.5) | Not checked | Caution: pre-release |
| [Quenty/NevermoreEngine](https://github.com/Quenty/NevermoreEngine) | Very large, long-lived module collection | MIT | 2026-12-17 | No | When needed: has its own conventions to learn |
| [rbxts-flamework/core](https://github.com/rbxts-flamework/core) | Framework for roblox-ts | MIT | 2025-09-03 (v1.3.2) | No | Only with roblox-ts |
| [prvdmwrong/prvdmwrong](https://github.com/prvdmwrong/prvdmwrong) | Module lifecycle framework | MPL-2.0 | 2025-12-29 (v0.1.1-alpha) | Not checked | Caution: alpha |
| [matter-ecs/matter](https://github.com/matter-ecs/matter) | Older ECS | MIT | 2024-11-24 (v0.8.5) | No | No: quiet; use jecs |
| [Sleitnick/Knit](https://github.com/Sleitnick/Knit) | Once the most popular framework | MIT | 2024-07-31 (v1.7.0) | **Yes** | No |

## UI and state
**Conflict:** Roblox's [external tools page](https://github.com/Roblox/creator-docs/blob/main/content/en-us/projects/external-tools.md) still shows `jsdotlua/react` in its example, while Roblox now publishes its own `roblox/react`. We would use Roblox's.

| Repo | What it does | Licence | Last commit (latest tag) | Archived | New projects? |
|---|---|---|---|---|---|
| [Roblox/react-luau](https://github.com/Roblox/react-luau) | Roblox's React for Luau | MIT | 2026-12-18 (v17.1.3) | No | **Yes**, for complex UI |
| [centau/vide](https://github.com/centau/vide) | Small reactive UI library | MIT | 2026-10-26 (0.4.1) | No | When needed |
| [dphfox/Fusion](https://github.com/dphfox/Fusion) | Reactive UI library | MIT | 2026-02-01 (v0.3-beta) | No | Caution: long beta |
| [littensy/charm](https://github.com/littensy/charm) | Shared state | MIT | 2026-09-30 | No | When needed |
| [Roblox/signals](https://github.com/Roblox/signals) | Roblox's reactive state library | MIT | 2026-12-09 | No | When needed |
| [littensy/reflex](https://github.com/littensy/reflex) | Central state store | MIT | 2025-12-20 (v4.3.1) | No | When needed |
| [littensy/ripple](https://github.com/littensy/ripple) | UI animation springs and tweens | MIT | 2026-03-19 (v0.10.2) | No | When needed |
| [SirMallard/Iris](https://github.com/SirMallard/Iris) | Quick debug panels | MIT | 2026-10-19 (v2.5.1) | No | **Yes**, for debug tools |
| [flipbook-labs/flipbook](https://github.com/flipbook-labs/flipbook) | Preview UI components alone | MIT | 2026-12-23 (v2.9.0) | No | When needed |
| [PepeElToro41/ui-labs](https://github.com/PepeElToro41/ui-labs) | Preview UI components alone | GPL-3.0 | 2026-12-21 (v1.6.2) | No | When needed |
| [1ForeverHD/TopbarPlus](https://github.com/1ForeverHD/TopbarPlus) | Top bar icons | Custom, attribution | 2026-11-14 (v3.5.0) | No | When needed; read the licence |
| [jsdotlua/react-lua](https://github.com/jsdotlua/react-lua) | Older community React | MIT | 2024-12-04 (v17.2.1) | No | Prefer react-luau |
| [Roblox/rodux](https://github.com/Roblox/rodux) | Redux-style store | Apache-2.0 | 2026-12-01 | No | No for new work |
| [Roblox/roact](https://github.com/Roblox/roact) | Roblox's previous UI library | Apache-2.0 | 2023-12-12 | **Yes** | No |

## Utilities

| Repo | What it does | Licence | Last commit (latest tag) | Archived | New projects? |
|---|---|---|---|---|---|
| [Sleitnick/RbxUtil](https://github.com/Sleitnick/RbxUtil) | Trove (cleanup), Signal and other small modules | MIT | 2026-11-20 | No | **Yes** |
| [howmanysmall/Janitor](https://github.com/howmanysmall/Janitor) | Cleanup object | MIT | 2025-10-18 (v1.17.0) | No | Yes, or Trove; not both |
| [evaera/Cmdr](https://github.com/evaera/Cmdr) | In-game command console for testing and admin | MIT | 2026-10-10 (v1.13.1) | No | **Yes**; lock down permissions |
| [osyrisrblx/t](https://github.com/osyrisrblx/t) | Runtime type checks for remotes | MIT | 2025-03-11 (v3.0.0) | No | When needed |
| [stravant/goodsignal](https://github.com/stravant/goodsignal) | Custom signals | MIT | 2025-08-28 (v0.3.0) | No | When needed |
| [Data-Oriented-House/LemonSignal](https://github.com/Data-Oriented-House/LemonSignal) | Custom signals | MIT | 2026-07-13 | Not checked | When needed |
| [evaera/roblox-lua-promise](https://github.com/evaera/roblox-lua-promise) | Promises | MIT | 2023-10-15 (v4.0.0-rc.3) | No | Caution: quiet; `task` and `pcall` are often enough |
| [Swordphin/raycastHitboxRbxl](https://github.com/Swordphin/raycastHitboxRbxl) | Melee hitboxes | MIT | 2021-09-21 | No | Caution: old |
| [1ForeverHD/ZonePlus](https://github.com/1ForeverHD/ZonePlus) | Detects players entering areas | MIT | 2024-02-02 (v3.2.0) | No | Caution: quiet |
| [ryanlua/satchel](https://github.com/ryanlua/satchel) | Backpack replacement; README says v1 is unmaintained and points to Purse. Follow the author's own link: unlicensed look-alikes use that name | MPL-2.0 | 2026-12-12 (v1.4.1) | No | No |
| [Epix-Incorporated/Adonis](https://github.com/Epix-Incorporated/Adonis) | Admin system | MIT | 2026-12-12 (v287) | No | When needed |
| [nanoblox/hd-admin](https://github.com/nanoblox/hd-admin) | Admin system | Custom, source-available | 2026-09-24 | No | Caution: read the licence |
| [daily3014/rbx-cryptography](https://github.com/daily3014/rbx-cryptography) | Cryptography functions | MIT | 2026-12-23 | Not checked | Rarely needed |

## Testing and CI

| Repo | What it does | Licence | Last commit (latest tag) | Archived | New projects? |
|---|---|---|---|---|---|
| [Roblox/jest-roblox](https://github.com/Roblox/jest-roblox) | Roblox's test framework | MIT | 2026-12-08 | No | **Yes** |
| [christopher-buss/jest-roblox-cli](https://github.com/christopher-buss/jest-roblox-cli) | Runs those tests from a terminal, with output suited to AI agents | MIT | 2026-12-24 (v0.5.1) | No | Caution: young, but fits Claude Code well |
| [jsdotlua/jest-lua](https://github.com/jsdotlua/jest-lua) | Older community Jest | MIT | 2024-12-23 (v3.10.0) | No | Prefer jest-roblox |
| [Roblox/place-ci-cd-demo](https://github.com/Roblox/place-ci-cd-demo) | Example build, test and deploy pipeline | MIT | 2024-09-25 | **Yes** | Read only |
| [Roblox/testez](https://github.com/Roblox/testez) | Previous test framework | Apache-2.0 | 2023-01-30 (v0.4.2) | **Yes** | No |

## Templates and complete games
Popular games are almost never open source. The samples below teach structure, not what makes a hit.

| Repo | What it does | Licence | Last commit (latest tag) | Archived | New projects? |
|---|---|---|---|---|---|
| [Roblox/resources](https://github.com/Roblox/resources) | Plant, Boneheads, laser tag, NPC and dialogue samples; data and purchase packages; templates | MIT | 2026-12-19 | No | **Yes: start here** |
| [littensy/slither](https://github.com/littensy/slither) | Complete slither-style game in roblox-ts and React | MIT | 2025-12-01 (v1.5.1) | No | Read, if you know TypeScript |
| [christopher-buss/roblox-ts-project-template](https://github.com/christopher-buss/roblox-ts-project-template) | Heavy roblox-ts template; its README says most projects don't need it | MIT | 2026-12-20 | No | Caution |
| [rbxts-flamework/template](https://github.com/rbxts-flamework/template) | Flamework starter | **None found** | 2024-11-02 | No | Caution |
| [MayGo/maze-world](https://github.com/MayGo/maze-world) | Complete game on an old stack (Roact, Rodux, DataStore2) | MIT | 2024-11-25 | No | Read for structure only |
| [Vesteria/Vesteria](https://github.com/Vesteria/Vesteria) | A whole MMORPG; the Rojo conversion was never finished | Apache-2.0 | 2020-10-28 | No | Read only |
| [JamieFristrom/dungeonlife](https://github.com/JamieFristrom/dungeonlife) | Complete dungeon game | MIT + attribution | 2022-11-13 | **Yes** (Sept 2026) | Read only |
| [Roblox/desert-bus-2077](https://github.com/Roblox/desert-bus-2077) | Small official sample | MIT | 2021-06-07 | Not checked | Old |

## Lists and references

| Repo | What it does | Licence | Last commit (latest tag) | Archived | New projects? |
|---|---|---|---|---|---|
| [awesome-roblox/awesome-roblox](https://github.com/awesome-roblox/awesome-roblox) | The best maintained list of Roblox resources | CC0 | 2026-12-16 | No | **Yes** |
| [Roblox/creator-docs](https://github.com/Roblox/creator-docs) | Source of the official docs; clone it so Claude can search it offline | CC BY 4.0 | 2026-12-24 | No | **Yes** |
| [MaximumADHD/Roblox-Client-Tracker](https://github.com/MaximumADHD/Roblox-Client-Tracker) | Tracks API changes in each release | **None found** | 2026-12-18 | Not checked | Reference |
| [Loominagit/useful-roblox-resources](https://github.com/Loominagit/useful-roblox-resources) | Older link list | **None found** | 2024-06-18 | No | Dated |
| [JodeRBX/awesome-roblox](https://github.com/JodeRBX/awesome-roblox) | Dead list | **None found** | 2015 | Not checked | No |

## Before adding any dependency
1. Do I have the problem now, or am I guessing?
2. Is it archived, and does the README say "unmaintained"? The repo page shows both.
3. Does the licence allow use in a commercial game?
4. Could I replace it in a day if it died? Hide it behind one of your own modules, especially for saving.
5. Will Claude know the *current* version? Point it at the docs or source; old tutorials are heavily represented online.

## Common mistakes
- Judging by stars. Knit was the default recommendation for years and is archived.
- Installing two libraries for the same job.
- Letting an AI add packages without asking.
- Taking the newest pre-release tag for something that holds player data.

## Gaps
- `programthat/overengineered`, a possible large open-source game, turned up in search but could not be opened.
- The GitHub API was not reachable, so star counts and release pages were not collected consistently, and tag dates may differ from commit dates.
- We read READMEs and metadata, not whole codebases. Nothing was run.

## Sources
Every repo is linked in its row. Deprecation advice also comes from Roblox's [data store best practices](https://github.com/Roblox/creator-docs/blob/main/content/en-us/cloud-services/data-stores/best-practices.md) and [external tools page](https://github.com/Roblox/creator-docs/blob/main/content/en-us/projects/external-tools.md).
