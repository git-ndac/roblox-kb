# Asset pipeline, sourcing and AI tools

## Key takeaways
- Hard limits: 20,000 triangles per mesh and 2,048 studs per dimension. Good budgets are far lower.
- Texture sizing is by physical size: 256 px for about 5 studs, 512 for 10, 1024 for 20. Official pages conflict on the maximum, so treat 1024 as the working ceiling.
- Reuse beats reduction. Copies sharing mesh and texture can be drawn together.
- Treat every free model as untrusted code until inspected.
- AI output still needs clean-up, a budget check and a licence record. You are responsible for it.

## Budgets

### Meshes
| Item | Limit | Source |
|---|---|---|
| Any mesh | 20,000 triangles | [Mesh specs](https://github.com/Roblox/creator-docs/blob/main/content/en-us/art/modeling/specifications.md), **Official** |
| MeshPart size | 2,048 studs per dimension; larger is scaled down | [Artist guide](https://github.com/Roblox/creator-docs/blob/main/content/en-us/onboarding/artists.md), **Official** |
| Avatar body for Marketplace | 10,742 triangles total | [Body specs](https://github.com/Roblox/creator-docs/blob/main/content/en-us/avatar/character-bodies/specifications.md), **Official** |
| Rigid accessory | 4,000 triangles | [Accessory specs](https://github.com/Roblox/creator-docs/blob/main/content/en-us/avatar/rigid-accessories/specifications.md), **Official** |
| Typical prop | usually under 3,000 triangles | [Export guide](https://github.com/RoDesignerAI/roblox-skills/blob/main/plugins/roblox-skills/skills/roblox-blender-export/SKILL.md), **Community** |

- Over-limit meshes are [decimated automatically](https://github.com/Roblox/creator-docs/blob/main/content/en-us/onboarding/artists.md). Reduce them yourself to control the result.
- In-game custom characters are not bound by the avatar Marketplace budgets.
- Whole scene: the docs give [under 1,000 draw calls and under 1,000,000 triangles](https://github.com/Roblox/creator-docs/blob/main/content/en-us/performance-optimization/design.md) as an *example* baseline, not a rule.

### Textures
| Object size | Guideline |
|---|---|
| about 5×5 studs | 256×256 |
| about 10×10 studs | 512×512 |
| about 20×20 studs | 1024×1024 |

Source: [texture specs](https://github.com/Roblox/creator-docs/blob/main/content/en-us/art/modeling/texture-specifications.md), **Official**. The same page gives a denser PBR guideline: 256 per 2-stud cube, 512 per 4, 1024 per 8.

**Conflict on maximum size**
- That page says up to 4096×4096 is supported, and also states a 1024×1024 maximum for texture maps.
- Announcements describe [4K texture rendering](https://devforum.roblox.com/t/4316229) (2026, search snippet only).
- A community guide reports a [2048 map staying gray in its client test](https://github.com/RoDesignerAI/roblox-skills/blob/main/plugins/roblox-skills/skills/roblox-blender-export/SKILL.md).
- Practical rule: ship 1024 or less. Use more only for a hero asset tested on real devices.

Memory rules (**Official**, [performance guide](https://github.com/Roblox/creator-docs/blob/main/content/en-us/performance-optimization/improve.md)):
- A 1024 map uses four times the memory of a 512 map. A smaller file size does not reduce memory.
- Aim for 512 or less on most images and under 256 on minor ones.
- Built-in materials use [far less memory than custom textures](https://github.com/Roblox/creator-docs/blob/main/content/en-us/performance-optimization/design.md).

## Blender to Studio
1. **Set units.** Unit System None, rotation in degrees ([Blender guide](https://github.com/Roblox/creator-docs/blob/main/content/en-us/art/blender.md)).
2. **Model clean.** Watertight, no n-gons, no zero-thickness faces, four or fewer bone influences per vertex ([specs](https://github.com/Roblox/creator-docs/blob/main/content/en-us/art/modeling/specifications.md)).
3. **Split by material.** One material per mesh; one UV set within 0-1.
4. **Name and place pivots.** Reimport matches [by mesh name](https://github.com/Roblox/creator-docs/blob/main/content/en-us/art/modeling/reimport.md), so renaming creates a new part.
5. **Freeze transforms**, check normals (OpenGL, Y+).
6. **Export.**
   - FBX: Limit to Selected Objects, Apply Scalings = FBX Unit Scale, Forward Z, Up Y. Default FBX settings import oversized.
   - glTF: no scale fix needed.
   - To carry textures in FBX: Path Mode Copy with Embed Textures; turn Add Leaf Bones off ([export guide](https://github.com/RoDesignerAI/roblox-skills/blob/main/plugins/roblox-skills/skills/roblox-blender-export/SKILL.md), **Community**).
7. **Import** with [File > Import](https://github.com/Roblox/creator-docs/blob/main/content/en-us/studio/importer.md) (.fbx, .gltf, .glb, .obj). Scale Unit = Stud. Leave Make Double Sided off unless needed; it costs more.
8. **Set part properties** (table below).
9. **Convert to a package** in the assets place, then insert it.
10. **Update with Reimport**, which keeps collision and render settings.

Alternative: the [Roblox Blender plugin](https://github.com/Roblox/roblox-blender-plugin) sends objects straight to Studio ([docs](https://github.com/Roblox/creator-docs/blob/main/content/en-us/art/modeling/roblox-blender-plugin.md)).

| Property | Default choice | Change when |
|---|---|---|
| CollisionFidelity | Box for small or background props | Hull for simple convex shapes; Default for concave ones; avoid Precise |
| RenderFidelity | Automatic | Performance for background items |
| CastShadow | Off for small props and distant foliage | On for large forms |
| CanTouch | Off | A script needs touch events |
| Anchored | On for scenery | It must move physically |

Collision options and costs: [meshes](https://github.com/Roblox/creator-docs/blob/main/content/en-us/parts/meshes.md).

## Texturing: which method?
| Need | Use |
|---|---|
| Large or repeating surface | MaterialVariant |
| Unique prop with its own UVs | SurfaceAppearance |
| Flat colour | Part or mesh colour, or a shared palette texture |
| Many colour versions | One near-white map plus `SurfaceAppearance.Color` |
| Modular buildings | Trim sheet |
| Pixel art | SurfaceAppearance with ResampleMode Pixelated |

- Leave metalness empty on non-metals. Duvall Drive's team also found colour and roughness maps could [drop one or two sizes with little visible loss](https://github.com/Roblox/creator-docs/blob/main/content/en-us/resources/the-mystery-of-duvall-drive/materialize-the-world.md) (**Official**).
- For foliage cutouts, keep MeshPart.Transparency at 0 with [AlphaMode Transparency](https://github.com/Roblox/creator-docs/blob/main/content/en-us/art/modeling/surface-appearance.md).

## Keep the scene cheap
- Reuse MeshParts with the same MeshContent and same texture so they [instance](https://github.com/Roblox/creator-docs/blob/main/content/en-us/performance-optimization/improve.md). Importing a whole map as one file can create duplicate IDs that break this.
- Avoid layered transparency (glass, foliage cards, smoke); it causes overdraw.
- Combine small static pieces late. One lesson merges [eight tower meshes into one draw call](https://github.com/Roblox/creator-docs/blob/main/content/en-us/tutorials/curriculums/environmental-art/optimize-your-experience.md).
- Consider [SLIM](https://github.com/Roblox/creator-docs/blob/main/content/en-us/workspace/streaming/slim.md) for static models. It creates merged, multi-detail versions and needs streaming on, Team Create, and a place saved to Roblox.

## Creator Store: use safely
**Benefits:** free, fast, good for blockouts. **Risks:** backdoors, stolen art, mismatched style, hidden cost.

Store rules [ban obfuscated code and remote loading](https://github.com/Roblox/creator-docs/blob/main/content/en-us/production/creator-store.md), but Roblox says [moderation is not a guarantee and popularity does not prove safety](https://github.com/Roblox/creator-docs/blob/main/content/en-us/scripting/security/third-party-vulnerabilities.md) (**Official**).

1. Check the asset page for script count, triangles, creator and ratings.
2. Insert into an **empty test place**, never the live game.
3. Search descendants for Script, LocalScript and ModuleScript. Delete them if you only want art.
4. If you keep scripts, read all of them. Scroll right for code hidden behind whitespace. Look for `require(number)`, `loadstring`, HttpService and obfuscated text.
5. Use [sandboxing](https://github.com/Roblox/creator-docs/blob/main/content/en-us/scripting/security/third-party-vulnerabilities.md): Workspace `SandboxedInstance` = Experimental, model `Sandboxed` on, and only the capabilities it needs. Be wary of Network, DataStore, AssetRequire, CapabilityControl and LoadString.
6. Check textures, collision and style fit.
7. Log it, then move it to the assets place.

## Rights and privacy
- Credit, not earning money, or having "found it online" [does not avoid infringement](https://github.com/Roblox/creator-docs/blob/main/content/en-us/production/publishing/ip-guidelines.md). AI-altered copies are still reportable. Repeat infringers can lose their accounts.
- Uploaded images, decals and meshes [default to Open Use unless you opt in to Asset Privacy](https://github.com/Roblox/creator-docs/blob/main/content/en-us/projects/assets/privacy.md). Open Use cannot be reversed. Choose before uploading original work.
- Free Creator Store assets are [shared for Roblox AI training with no opt-out](https://github.com/Roblox/creator-docs/blob/main/content/en-us/ai-data-sharing.md). For games and paid assets it is a setting, on by default for items published since 10 Jul 2024.

**Licence log columns:** asset name, Roblox ID, creator, source URL, licence and version, date obtained, proof (receipt or screenshot), changes made, where used.

## AI tools

### Built into Roblox (**Official**)
| Tool | Output | Notes |
|---|---|---|
| [Assistant `/generate_mesh`](https://github.com/Roblox/creator-docs/blob/main/content/en-us/assistant/guide.md) | Textured mesh from text *or* image | Select a Part to set the bounding box; plan segmentation if pieces must move. A staff Q&A put the ceiling at [20K triangles](https://github.com/Roblox/creator-docs/blob/main/content/en-us/videos/assistant-mcp-server-and-more-roblox-staff-q-a.md) |
| `/generate_procedural_model` | Adjustable part-based model | 50 per rolling 24 hours |
| [Texture Generator](https://github.com/Roblox/creator-docs/blob/main/content/en-us/studio/texture-generator.md) | Fast: 1K colour, under 30 s. Quality: 4K PBR, a couple of minutes | Describe surface, not shape |
| [Material Generator](https://github.com/Roblox/creator-docs/blob/main/content/en-us/studio/material-generator.md) | Tiling MaterialVariant | Ask for "grayscale" if you will tint it |
| [Studio MCP](https://github.com/Roblox/creator-docs/blob/main/content/en-us/studio/mcp.md) | Lets outside AI clients call mesh, material, model and animation generation | Review results in a test place |
| [`GenerateModelAsync`](https://github.com/Roblox/creator-docs/blob/main/content/en-us/parts/model-generation.md) | Player-prompted models in a live game | Schemas `Car5` and `Body1`; optional `MaxTriangles`; rate limited and moderated |

Player-facing AI must be [declared in the content questionnaire](https://github.com/Roblox/creator-docs/blob/main/content/en-us/generative-AI.md) and visibly disclosed. Extended AI interaction can require the Restricted (18+) rating.

### Third-party generators
All licence notes are search snippets only. **Read current terms before shipping.**
- **Meshy:** pricing docs describe [free-plan output as CC BY 4.0 with attribution, and paid as private](https://docs.meshy.ai/en/webapp/pricing). A [blog reading of its terms](https://marcandrews.com/?p=7868) says Meshy owns free-plan output. These conflict.
- **Tripo:** its own site describes the free tier as non-commercial.
- With third-party tools, [you are responsible for the content](https://github.com/Roblox/creator-docs/blob/main/content/en-us/generative-AI.md) (**Official**).

### AI clean-up checklist
- [ ] Triangles reduced to budget; hidden faces removed
- [ ] Scale, pivot and orientation fixed
- [ ] Texture reduced (4K output is rarely justified on a prop)
- [ ] No copied character, logo or readable text
- [ ] Palette matches the style guide
- [ ] Simple collision set
- [ ] Prompt, tool, plan and date logged

Best uses: background props, material variations, blockout stand-ins. Weak uses: hero characters, modular kits with exact joins, clean animation topology. This split is this KB's judgement.

## Common mistakes
- Importing a whole map as one file.
- 1024 maps on coins and cups.
- Precise collision on decoration.
- Leaving an old TextureID under a SurfaceAppearance.
- Trusting the emulator for memory; [it is not accurate for that](https://github.com/Roblox/creator-docs/blob/main/content/en-us/performance-optimization/test-on-hardware.md).

## Gaps
- The true texture ceiling per device class is unclear (conflict above).
- Third-party AI terms could not be opened.
- No independent quality benchmark of AI mesh tools for Roblox was found.

## Sources
Official creator-docs pages linked above (updated to 24 Dec 2026). Community: [RoDesignerAI/roblox-skills](https://github.com/RoDesignerAI/roblox-skills) (MIT, promotes its vendor's tools; its tests are self-reported). Search-snippet items are marked.
