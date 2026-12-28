# Audio implementation

*Checked 27 Dec 2026 against Roblox's docs source. Nothing here has been run in Studio unless it says so.*

## Key takeaways
- Build new audio from **audio objects**: `AudioPlayer` → `Wire` → output. Roblox now discourages `Sound`, `SoundGroup` and `SoundEffect` for new work ([docs][objects]). `Sound` isn't deprecated, so old code keeps working.
- 2D sound (music, UI): `AudioPlayer` → `Wire` → `AudioDeviceOutput`. 3D sound: `AudioPlayer` → `Wire` → `AudioEmitter`, heard through an `AudioListener` → `Wire` → `AudioDeviceOutput`.
- Give each player's volume setting its own `AudioFader` (Music, Effects) between the players and the output.
- Set an `AudioPlayer`'s `Asset`, not `AssetId`, which is deprecated ([reference][player]).
- What to make and where to get it legally: [audio and licensing](../03-art-and-ui/audio-and-licensing.md).

## The chains
**Official**, from [audio objects][objects]:

| Sound type | Chain |
|---|---|
| 2D (music, UI) | AudioPlayer → Wire → AudioDeviceOutput |
| 2D with volume groups | AudioPlayer → Wire → AudioFader "Music" or "Effects" → Wire → AudioDeviceOutput |
| 3D (world) | AudioPlayer → Wire → AudioEmitter (on a part); AudioListener → Wire → AudioDeviceOutput |

A `Wire` has `SourceInstance` and `TargetInstance`. Parent it anywhere sensible, e.g. under its target.

- **Silent 3D audio?** Set `SoundService.DefaultListenerLocation` to Character or Camera. The engine then creates a listener and an `AudioDeviceOutput` for each player ([docs][objects]).
- **Falloff:** set the emitter's distance curve. A Roblox tutorial uses full volume at 0 studs, 0.8 at 20, 0.4 at 40 and silence at 80.
- **Only one player should hear it** (UI clicks, a personal reward): create the objects from a LocalScript. Things the client creates don't replicate.
- Don't mix the old and new systems in one game without a reason.

## The starter's sound module
`starter/src/ReplicatedStorage/Client/SoundPlayer.luau` (passes the type check; not yet run in Studio):
- On start it builds `SoundService.UiAudio` on the client: one `AudioDeviceOutput` and two `AudioFader`s, `Music` and `Effects`.
- `SoundPlayer.play("Click")` lazily makes an `AudioPlayer` for that name from `Config.Sounds`, wires it to `Effects`, varies pitch by ±3% and plays it from the start.
- The faders follow the player's saved music and effects settings.
- A nil sound ID does nothing, so the game runs before you have sounds.

Add 3D sounds in the place (Studio) rather than in code when they belong to a spot in the map.

## Effects
[Effects][effects] sit in a chain like a fader. Worth learning:

| Effect | Use |
|---|---|
| `AudioEqualizer` | Underwater, behind walls, radio |
| `AudioReverb` | Caves, halls |
| `AudioCompressor` (sidechain) | Lower music under dialogue or local ambience |
| `AudioPitchShifter` | Variation, slow motion |

## Text to speech
`AudioTextToSpeech` turns text into audio, up to 300 characters per request ([docs][objects]). Wire it to an output like an `AudioPlayer`.

## Checks before release
- Every sound has a volume group the player controls.
- Game is playable muted: anything that warns by sound also shows something (see [accessibility](accessibility-and-localization.md)).
- Repeated sounds vary. No more than a few copies of one sound at once.
- Listen on a phone speaker and on headphones.

## Common mistakes
- 3D audio with no listener, so nothing plays.
- A UI click made on the server, so every player hears every click.
- Setting `AssetId` (deprecated) from old tutorials.
- Volume sliders that change a property no sound goes through.

## Sources
[Audio overview][overview] · [Audio objects][objects] · [Audio effects][effects] · [AudioPlayer reference][player]

[overview]: https://github.com/Roblox/creator-docs/blob/main/content/en-us/audio/index.md
[objects]: https://github.com/Roblox/creator-docs/blob/main/content/en-us/audio/objects.md
[effects]: https://github.com/Roblox/creator-docs/blob/main/content/en-us/audio/effects.md
[player]: https://github.com/Roblox/creator-docs/blob/main/content/en-us/reference/engine/classes/AudioPlayer.yaml
