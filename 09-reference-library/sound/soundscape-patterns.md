# Soundscape patterns from top games

How the 25 top games in [games/](../games/README.md) use music, warnings and voice, collected from guides, wikis, Roblox write-ups and what is visible on screen. Researched 27-28 December 2026.

## Key takeaways
- **Not heard.** Claude can't hear video audio. Every line below rests on a source or a visible cue; see the evidence column in [index.csv](index.csv). Play the game with sound on before copying an idea.
- **Music follows the game state:** intermission, waves, boss, win and loss each get a track (Tower Defense Simulator, Forsaken, The Strongest Battlegrounds).
- **Music follows the world:** weather, time of day and area switch the track (Grow a Garden, Adopt Me!, Bee Swarm Simulator).
- **Threats sound before they are seen,** and each has its own signature (99 Nights in the Forest, Evade, Piggy, Forsaken).
- **Every key sound has a silent twin** on screen, because many players play muted (BedWars, Piggy, Dandy's World).
- **Licensing bites top games too:** Piggy replaced a theme over copyright; most Tower Defense Simulator music is commissioned.
- How to build the layers (bed, spots, actions, music) is on [Audio and licensing](../../03-art-and-ui/audio-and-licensing.md), [Living maps](../../03-art-and-ui/living-maps.md) and [Feel and sound](../effects/feel-and-sound.md). This page does not repeat them.

## 1. Music follows the game state
| Game | What changes | Row |
|---|---|---|
| Tower Defense Simulator | Separate music for intermission, ambient waves, boss, triumph and losing, plus tracks per map and mode | sound-023 |
| Forsaken | Each killer has a chase theme; Last Man Standing switches to a special version | sound-014 |
| The Strongest Battlegrounds | Each character's awakening (ultimate) brings its own track | sound-011 |

- **Borrow:** one track per phase, so players hear where the round is. Crossfade between them.
- **Watch:** a track longer than the phase it scores; cut or loop it cleanly.

## 2. Music follows the world
| Game | What changes | Row |
|---|---|---|
| Grow a Garden | Night, aurora and other weather each switch to a named track; admin events have their own | sound-015 |
| Adopt Me! | Event music has day and night versions; night turns more sinister | sound-004 |
| Bee Swarm Simulator | Each map area past a gate has its own track | sound-005 |

- **Borrow:** tie music changes to events players should notice, so the change is the announcement.

## 3. Threats announce themselves
| Game | Cue | Row |
|---|---|---|
| 99 Nights in the Forest | Rustling leaves before the Deer spawns nearby | sound-007 |
| Evade | Each Nextbot has its own proximity sound (snippet only) | sound-017 |
| Piggy | A chase theme plays when a chaser is near | sound-025 |
| Forsaken | Killer-specific chase themes | sound-014 |

- Roblox gave DOORS its 2026 Best Use of Audio award, saying sound there is "part of how players understand the world" ([Roblox newsroom, 12 Sep 2026](https://about.roblox.com/newsroom/2026/09/2026-roblox-innovation-awards)). DOORS is not in our 25, but it is the clearest official example of this pattern.
- **Borrow:** a warning before the threat arrives, and a counter the player holds (the flashlight in 99 Nights).
- **Watch:** loud screams for a young audience; test volume against the rest of the mix.

## 4. One motif, many versions
| Game | How | Row |
|---|---|---|
| Piggy | Related chasers use the same theme, pitched higher or deeper and distorted; one jumpscare sound edited per character | sound-025 |
| Forsaken | Skins can carry their own version of a killer's theme | sound-014 |

- **Borrow:** write one motif and vary pitch, filter and tempo per character. Cheap and recognisable.

## 5. Every key sound has a silent twin
| Game | Silent version | Row |
|---|---|---|
| BedWars | Icon card when a bed is destroyed | sound-020 |
| Dandy's World | Ping wheel instead of a mic | sound-009 |
| Murder Mystery 2 | One-click mute in the toolbar | sound-002 |
| Piggy | Cutscene subtitles (see [shot](../games/img/piggy/05-cutscene.jpg)) | - |

- Matches the rule in [Audio and licensing](../../03-art-and-ui/audio-and-licensing.md): the game must stay playable muted. See also pattern 12 in [games/patterns.md](../games/patterns.md).

## 6. Players make sound too
| Game | How | Row |
|---|---|---|
| Brookhaven RP | Horn and speaker tools in the top bar | sound-003 |
| Fisch | A paid Radio pass plays songs anywhere | sound-006 |
| Steal a Brainrot | An Alarm Bell item sends a phone notification on a steal | sound-012 |

- **Borrow:** give players noise as a toy, and give everyone else a way to mute it.

## 7. Voice is part of the mix
Store pages list voice chat as supported for most of the 25 games; the mic shows in the top bar in several captures.

| Game | Context | Row |
|---|---|---|
| Volleyball Legends | Teammates can call plays | sound-010 |
| Hypershot | Callouts over gunfire | sound-024 |
| Creatures of Sonaria | 75-player servers | sound-021 |
| Dress To Impress | 13-player contest | sound-016 |
| Dead Rails | 16-player co-op | sound-019 |
| Pet Simulator 99 | Mic switched off during a long grind | sound-013 |

- **Borrow:** leave room in the mix for voice (duck music under it) and test with voice on.

## 8. Music as an event
| Game | How | Row |
|---|---|---|
| Sol's RNG | A collaboration with the singer Ado, advertised in the store title and an event card | sound-018 |
| Grow a Garden | Admin weather events each bring a party track | sound-015 |

- **Watch:** licensed music usually covers play on Roblox only. See [Licensing](../../03-art-and-ui/audio-and-licensing.md#licensing).

## Licensing lessons
- **Piggy:** an early chase theme was based on a children's TV theme and was changed over copyright (fan wiki, sound-025).
- **Tower Defense Simulator:** the wiki says most of its music is by dedicated composers and is copyrighted (sound-023).
- **Grow a Garden:** uses classical pieces; the composition may be public domain, but a recording still has its own rights (sound-015).

## Gaps
- No developer post on audio was found for any of the 25 games. Fan wikis and guides change often; recheck before relying on them.
- Nobody listened. Add `played` rows when you do.

## Sources
Each row in [index.csv](index.csv) links its source. Pages opened for this page, 28 Dec 2026:
- [Tower Defense Simulator wiki: Soundtrack](https://tds.fandom.com/wiki/Soundtrack)
- [RobloxDen: Forsaken chase and LMS themes](https://robloxden.com/game-guides/forsaken/all-killer-chase-themes-in-forsaken) (26 Oct 2026)
- [rblxguide: The Strongest Battlegrounds awakening guide](https://rblxguide.com/games/the-strongest-battlegrounds/updates/awakening-guide) (30 Oct 2026)
- [Sportskeeda: Grow a Garden music list](https://www.sportskeeda.com/roblox-news/grow-garden-music-list) (3 Oct 2025)
- [RobloxDen: The Deer in 99 Nights in the Forest](https://robloxden.com/game-codes/99-nights-in-the-forest/guides/the-deer-in-99-nights-in-the-forest-everything-you-need-to-know) (19 May 2026)
- [Piggy wiki: Piggy](https://piggy.fandom.com/wiki/Piggy)
- [Pro Game Guides: Fisch Radio pass](https://progameguides.com/roblox/roblox-fisch-song-id-codes-radio-pass/) (17 Feb 2026)
- [rblxguide: Steal a Brainrot base defense](https://rblxguide.com/games/steal-a-brainrot/updates/steal-a-brainrot-base-defense-guide-2026) (25 Apr 2026)
- [Roblox newsroom: 2026 Innovation Awards](https://about.roblox.com/newsroom/2026/09/2026-roblox-innovation-awards) (12 Sep 2026)
