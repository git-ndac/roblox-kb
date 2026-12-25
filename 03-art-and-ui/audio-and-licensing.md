# Audio and music licensing

## Key takeaways
- Start with ambience and the five most frequent action sounds. They change feel more than a music track.
- Roblox now steers creators to AudioPlayer, AudioEmitter and Wire; the docs discourage `Sound` for new work.
- The Creator Store has over 100,000 professional tracks and effects. It is the safest first source.
- "Royalty-free" or "Creative Commons" does not guarantee an upload survives moderation. Keep proof.
- Platform music deals usually cover play on Roblox only, not your trailer.

## Plan the soundscape
1. **Bed:** one 2D ambience per region.
2. **Spots:** 3D sounds on objects (fire, fan, water).
3. **Actions:** footsteps, tools, hits, UI.
4. **Rewards and warnings:** distinct and rare.
5. **Music:** sits under everything; silence is allowed.

- Roblox's Beyond the Dark used [one 2D bed plus 50 3D sounds, three music tracks and 10 scripted events](https://github.com/Roblox/creator-docs/blob/main/content/en-us/resources/beyond-the-dark/sound-design.md) (**Official**).
- Duvall Drive's team worked [ambience first, mixing realistic and abstract sounds](https://github.com/Roblox/creator-docs/blob/main/content/en-us/resources/the-mystery-of-duvall-drive/design-dark-soundscapes.md) (**Official**).

### Mix targets
Starting volumes from a [community guide](https://github.com/RoDesignerAI/roblox-skills/blob/main/plugins/roblox-skills/skills/roblox-audio/SKILL.md): Master 1, effects 0.7, UI 0.5, music 0.35.
Loudness order: rare reveal, rewards, hits, UI, music, ambience.

- Separate music, effects, UI, ambience and voice, each with a [player volume control](https://github.com/Roblox/creator-docs/blob/main/content/en-us/production/publishing/accessibility.md).
- Vary frequent sounds: 3-4 samples or about ±3% pitch.
- Limit simultaneous copies of the same sound.
- Check on a phone speaker (little bass), on headphones and muted. The game must stay playable muted.

## Set it up in Studio
**Official**, from [audio objects](https://github.com/Roblox/creator-docs/blob/main/content/en-us/audio/objects.md):

| Sound type | Chain |
|---|---|
| 2D (music, UI) | AudioPlayer → Wire → AudioDeviceOutput |
| 3D (world) | AudioPlayer → Wire → AudioEmitter; AudioListener → Wire → AudioDeviceOutput |

- **Silent 3D audio?** By default a listener is created only when voice chat is on. Set SoundService's ListenerLocation to Character or Camera.
- **Falloff:** set the emitter's distance curve. A tutorial uses full volume at 0 studs, 0.8 at 20, 0.4 at 40 and silence at 80.
- Existing `Sound` objects still have documentation and many tutorials. Do not mix both systems without a reason.

[Effects](https://github.com/Roblox/creator-docs/blob/main/content/en-us/audio/effects.md) worth learning:

| Effect | Use |
|---|---|
| Equalizer | Underwater, behind walls, radio |
| Reverb | Caves, halls |
| Compressor (sidechain) | Lower music under dialogue or local ambience |
| PitchShifter | Variation, slow motion |

## Upload rules
**Official**, from [audio assets](https://github.com/Roblox/creator-docs/blob/main/content/en-us/audio/assets.md):

| Rule | Value |
|---|---|
| Formats | mp3, ogg, wav, flac |
| Size and length | Under 20 MB and under 7 minutes |
| Sample rate | Up to 48 kHz |
| Upload quota per 30 days | 2,000 if ID-verified; 100 if not |
| Rights | You must legally hold them; uploads are moderated |

Songs used may be listed on the game page.

## Licensing
| Source | Safety | Check |
|---|---|---|
| Creator Store, Roblox or partner tracks | Highest | Works in your game *and* in a group-owned game |
| Your own recording or composition | High | Keep project files; no uncleared samples |
| Commissioned work | High with a contract | Written permission for Roblox upload, trailers and future games |
| Paid library | Depends | Interactive or game use, sublicensing to a platform, term length |
| Creative Commons | Medium | Avoid NonCommercial; follow attribution; moderation can still flag it |
| Other users' uploads | Low | Uploader may not own them |
| Popular songs, "no copyright" videos, game rips | Do not use | — |

**Partner catalogues** (terms can change; recheck)
- **Epidemic Sound and Symphonic:** a community guide says these have been free for in-game use [since 2 Dec 2026](https://github.com/RoDesignerAI/roblox-skills/blob/main/plugins/roblox-skills/skills/roblox-audio/SKILL.md). Epidemic's site says the arrangement [covers use on Roblox only](https://www.epidemicsound.com/blog/music-for-roblox/) (search snippet only). A trailer on YouTube or TikTok needs its own licence.
- **DistroKid:** [independent artists' tracks](https://devforum.roblox.com/t/3164792) (Sept 2024, search snippet only). The community guide warns that partner tracks must be acquired and groups may be unable to do so. Test in the final group-owned place.
- **Monstercat:** an older deal. A thread reports [a track that later stopped playing](https://devforum.roblox.com/t/audio-part-of-the-monstercat-deal-is-no-longer-playable-decoy-world/1692417) (search snippet only). Always have a fallback track.

**False takedowns happen.** Creators report [licensed](https://devforum.roblox.com/t/licensed-audio-removed-despite-proof-and-permission-%E2%80%93-no-way-to-restore/3631363) and [Creative Commons](https://devforum.roblox.com/t/roblox-removing-songs-licensed-under-creative-commons-attribution/2559774) audio being removed (**Community**, search snippets only).

Searching the Creator Store by keyword can also [surface ripped audio](https://github.com/RoDesignerAI/roblox-skills/blob/main/plugins/roblox-skills/skills/roblox-audio/SKILL.md) (**Community**). Check the uploader, not only the title.

### Licence log
Keep a table in the project (`assets/LICENSES.md`): title, Roblox asset ID, creator, source link, licence, date, proof file, places used, off-platform allowed (yes/no), fallback track.

This is practical guidance, not legal advice.

## AI audio
The community guide says Roblox offers [text-to-speech but no sound-effect or music generator](https://github.com/RoDesignerAI/roblox-skills/blob/main/plugins/roblox-skills/skills/roblox-audio/SKILL.md) (Dec 2026). For outside AI music tools, check commercial use, ownership and similarity to real songs before upload.

## Event-to-sound starter list
- **UI:** hover, press, open, close, error, purchase
- **Movement:** footsteps by material, jump, land
- **Core verb:** start, success, fail
- **Economy:** gain, spend, level up, rare
- **World:** region bed, weather, 3-5 spot sounds
- **Warning:** low health, timer ending, enemy wind-up

## Checklist
- [ ] Core actions have sound with variation
- [ ] Warnings are audible over combat and also visible
- [ ] Volume controls saved per player
- [ ] Missing audio does not break a script or cutscene
- [ ] Every ID is in the licence log
- [ ] Tested in the published, group-owned place by a non-owner
- [ ] Trailer music licensed separately

## Gaps
- Roblox's current music terms and help pages could not be opened. Read them before launch.
- No official loudness target for Roblox games was found.

## Sources
Official creator-docs pages above. Community: [roblox-audio skill](https://github.com/RoDesignerAI/roblox-skills/blob/main/plugins/roblox-skills/skills/roblox-audio/SKILL.md) (MIT, vendor-linked). DevForum and Epidemic Sound pages are search snippets only.
