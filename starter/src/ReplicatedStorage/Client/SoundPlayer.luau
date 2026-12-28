--!strict
-- Plays UI sounds and music for this player only, with the audio object API that
-- Roblox recommends over Sound/SoundGroup:
--     AudioPlayer --Wire--> AudioFader "Music" or "Effects" --Wire--> AudioDeviceOutput
-- The faders' volumes follow the player's settings. Asset IDs live in
-- Shared/Config.Sounds; a nil ID is silent.
-- Knowledge base: 10-game-systems/audio-implementation.md. Only use sounds you have the
-- right to use (03-art-and-ui/audio-and-licensing.md).

local ReplicatedStorage = game:GetService("ReplicatedStorage")
local SoundService = game:GetService("SoundService")

local ClientState = require(ReplicatedStorage.Client.ClientState)
local Config = require(ReplicatedStorage.Shared.Config)

local SoundPlayer = {}

local root: Folder
local musicFader: AudioFader
local effectsFader: AudioFader
local players: { [string]: AudioPlayer } = {}

local function wire(source: Instance, target: Instance)
	local link = Instance.new("Wire")
	link.SourceInstance = source
	link.TargetInstance = target
	link.Parent = target
end

local function fader(name: string, output: AudioDeviceOutput): AudioFader
	local newFader = Instance.new("AudioFader")
	newFader.Name = name
	newFader.Parent = root
	wire(newFader, output)
	return newFader
end

local function playerFor(name: string, looping: boolean, group: AudioFader): AudioPlayer?
	local id = (Config.Sounds :: { [string]: string? })[name]
	if id == nil then
		return nil
	end
	local audio = players[name]
	if audio == nil then
		audio = Instance.new("AudioPlayer")
		audio.Name = name
		audio.Asset = id
		audio.Looping = looping
		audio.Parent = root
		wire(audio, group)
		players[name] = audio
	end
	return audio
end

-- Plays a one-shot sound effect by its Config.Sounds name. Does nothing if unset.
function SoundPlayer.play(name: string)
	if effectsFader == nil then
		return
	end
	local audio = playerFor(name, false, effectsFader)
	if audio then
		-- A small random pitch stops repeated clicks sounding mechanical.
		audio.PlaybackSpeed = 1 + (math.random() - 0.5) * 0.06
		audio.TimePosition = 0
		audio:Play()
	end
end

function SoundPlayer.start()
	-- Created by this client, so only this player hears it.
	root = Instance.new("Folder")
	root.Name = "UiAudio"
	local output = Instance.new("AudioDeviceOutput")
	output.Parent = root
	musicFader = fader("Music", output)
	effectsFader = fader("Effects", output)
	root.Parent = SoundService

	ClientState.onChange(function(view)
		musicFader.Volume = view.settings.music
		effectsFader.Volume = view.settings.sfx
	end)

	local music = playerFor("Music", true, musicFader)
	if music then
		music:Play()
	end
end

return SoundPlayer
