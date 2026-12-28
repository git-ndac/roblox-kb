--!strict
-- Client entry point. Requiring a module only defines it; work starts in start().

local ReplicatedStorage = game:GetService("ReplicatedStorage")

local Client = ReplicatedStorage:WaitForChild("Client")
local ClientState = require(Client:WaitForChild("ClientState"))
local SoundPlayer = require(Client:WaitForChild("SoundPlayer"))
local InputSetup = require(Client:WaitForChild("InputSetup"))
local Hud = require(Client:WaitForChild("Hud"))
local SettingsMenu = require(Client:WaitForChild("SettingsMenu"))

ClientState.start()
SoundPlayer.start()
InputSetup.start()
Hud.start()
SettingsMenu.start()
