--!strict
-- Answers every press at once, in two channels: motion and sound
-- (knowledge base: 03-art-and-ui/game-feel-and-vfx.md). Motion is skipped when
-- reduced motion is on: the player's setting if set, otherwise the device setting.

local GuiService = game:GetService("GuiService")
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")
local TweenService = game:GetService("TweenService")

local ClientState = require(ReplicatedStorage.Client.ClientState)
local SoundPlayer = require(ReplicatedStorage.Client.SoundPlayer)

local Feedback = {}

-- Counts tweens played, in Studio only, so a playtest can prove reduced motion works.
-- Mirrored as the local player's DebugTweenCount attribute.
Feedback.debugTweenCount = 0

local PRESS = TweenInfo.new(0.06, Enum.EasingStyle.Quad, Enum.EasingDirection.Out)
local RELEASE = TweenInfo.new(0.12, Enum.EasingStyle.Back, Enum.EasingDirection.Out)

function Feedback.reducedMotion(): boolean
	local view = ClientState.get()
	local choice = view and view.settings.reducedMotion
	if choice ~= nil then
		return choice
	end
	return GuiService.ReducedMotionEnabled
end

-- Squash a button briefly and play the click sound.
function Feedback.press(button: GuiButton)
	SoundPlayer.play("Click")
	if Feedback.reducedMotion() then
		return
	end
	local scale = button:FindFirstChildOfClass("UIScale")
	if scale == nil then
		return
	end
	if RunService:IsStudio() then
		Feedback.debugTweenCount += 1
		Players.LocalPlayer:SetAttribute("DebugTweenCount", Feedback.debugTweenCount)
	end
	local down = TweenService:Create(scale, PRESS, { Scale = 0.92 })
	down.Completed:Once(function()
		TweenService:Create(scale, RELEASE, { Scale = 1 }):Play()
	end)
	down:Play()
end

return Feedback
