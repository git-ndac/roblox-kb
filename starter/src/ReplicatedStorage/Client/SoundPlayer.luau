--!strict
-- Plays UI sounds and music through two SoundGroups whose volumes follow the
-- player's settings. Asset IDs live in Shared/Config.Sounds; a nil ID is silent.
-- Only use sounds you have the right to use (knowledge base: 03-art-and-ui/audio-and-licensing.md).

local ReplicatedStorage = game:GetService("ReplicatedStorage")
local SoundService = game:GetService("SoundService")

local ClientState = require(ReplicatedStorage.Client.ClientState)
local Config = require(ReplicatedStorage.Shared.Config)

local SoundPlayer = {}

local musicGroup: SoundGroup
local effectsGroup: SoundGroup
local sounds: { [string]: Sound } = {}

local function soundFor(name: string, looped: boolean, group: SoundGroup): Sound?
	local id = (Config.Sounds :: { [string]: string? })[name]
	if id == nil then
		return nil
	end
	local sound = sounds[name]
	if sound == nil then
		sound = Instance.new("Sound")
		sound.Name = name
		sound.SoundId = id
		sound.Looped = looped
		sound.SoundGroup = group
		sound.Parent = SoundService
		sounds[name] = sound
	end
	return sound
end

-- Plays a one-shot sound effect by its Config.Sounds name. Does nothing if unset.
function SoundPlayer.play(name: string)
	if effectsGroup == nil then
		return
	end
	local sound = soundFor(name, false, effectsGroup)
	if sound then
		-- A small random pitch stops repeated clicks sounding mechanical.
		sound.PlaybackSpeed = 1 + (math.random() - 0.5) * 0.06
		sound:Play()
	end
end

function SoundPlayer.start()
	musicGroup = Instance.new("SoundGroup")
	musicGroup.Name = "Music"
	musicGroup.Parent = SoundService
	effectsGroup = Instance.new("SoundGroup")
	effectsGroup.Name = "Effects"
	effectsGroup.Parent = SoundService

	ClientState.onChange(function(view)
		musicGroup.Volume = view.settings.music
		effectsGroup.Volume = view.settings.sfx
	end)

	local music = soundFor("Music", true, musicGroup)
	if music then
		music:Play()
	end
end

return SoundPlayer
