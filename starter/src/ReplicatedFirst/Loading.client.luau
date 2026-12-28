--!strict
-- Loading screen. Runs first, before the rest of the game has downloaded.
-- Stays until the game has loaded and the server says this player's data is ready
-- (the DataLoaded player attribute, which replicates, so it can't be missed).
-- After LoadingSlowSeconds it says so, instead of looking frozen.

local GuiService = game:GetService("GuiService")
local Players = game:GetService("Players")
local ReplicatedFirst = game:GetService("ReplicatedFirst")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local TweenService = game:GetService("TweenService")

local player = Players.LocalPlayer
ReplicatedFirst:RemoveDefaultLoadingScreen()

local screen = Instance.new("ScreenGui")
screen.Name = "Loading"
screen.IgnoreGuiInset = true
screen.ResetOnSpawn = false
screen.DisplayOrder = 100

local background = Instance.new("Frame")
background.Size = UDim2.fromScale(1, 1)
background.BackgroundColor3 = Color3.fromRGB(24, 28, 36)
background.Parent = screen

local message = Instance.new("TextLabel")
message.AnchorPoint = Vector2.new(0.5, 0.5)
message.Position = UDim2.fromScale(0.5, 0.5)
message.Size = UDim2.fromScale(0.6, 0.1)
message.BackgroundTransparency = 1
message.Font = Enum.Font.BuilderSansBold
message.TextColor3 = Color3.fromRGB(240, 242, 245)
message.TextScaled = true
message.Text = "Loading…"
message.Parent = background

screen.Parent = player:WaitForChild("PlayerGui")

local function ready(): boolean
	return game:IsLoaded() and player:GetAttribute("DataLoaded") == true
end

local slowSeconds = 15
task.spawn(function()
	local config = ReplicatedStorage:WaitForChild("Shared"):WaitForChild("Config")
	slowSeconds = (require(config :: ModuleScript) :: any).LoadingSlowSeconds -- :: any: required by path at run time
end)

local started = os.clock()
while not ready() do
	if os.clock() - started > slowSeconds then
		message.Text = "Still loading… If this takes much longer, rejoin."
	end
	task.wait(0.25)
end

if GuiService.ReducedMotionEnabled then
	screen:Destroy()
else
	local fade = TweenService:Create(background, TweenInfo.new(0.35), { BackgroundTransparency = 1 })
	TweenService:Create(message, TweenInfo.new(0.35), { TextTransparency = 1 }):Play()
	fade.Completed:Once(function()
		screen:Destroy()
	end)
	fade:Play()
end
