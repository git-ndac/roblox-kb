--!strict
-- Settings: music and effects volume, camera shake, reduced motion.
-- Uses - and + steps rather than sliders: they work the same with touch, mouse and gamepad.
-- Changes apply locally at once and are sent to the server once, when the menu closes.

local GuiService = game:GetService("GuiService")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local UserInputService = game:GetService("UserInputService")

local ClientState = require(ReplicatedStorage.Client.ClientState)
local Hud = require(ReplicatedStorage.Client.Hud)
local InputSetup = require(ReplicatedStorage.Client.InputSetup)
local NetNames = require(ReplicatedStorage.Shared.NetNames)
local SettingsSchema = require(ReplicatedStorage.Shared.SettingsSchema)
local Theme = require(ReplicatedStorage.Client.Theme)
local Ui = require(ReplicatedStorage.Client.Ui)

local SettingsMenu = {}

local STEP = 0.1
local REDUCED_MOTION_LABELS = { [0] = "Device setting", [1] = "On", [2] = "Off" }

local panel: ScrollingFrame
local draft: SettingsSchema.Settings = SettingsSchema.defaults()
local sentDraft: SettingsSchema.Settings? = nil
local refreshers: { () -> () } = {}

local function refresh()
	for _, refresher in refreshers do
		refresher()
	end
end

local function round(value: number): number
	return math.clamp(math.floor(value * 10 + 0.5) / 10, 0, 1)
end

local function same(a: SettingsSchema.Settings, b: SettingsSchema.Settings): boolean
	return a.music == b.music and a.sfx == b.sfx and a.shake == b.shake and a.reducedMotion == b.reducedMotion
end

type Level = "music" | "sfx" | "shake"

local function getLevel(field: Level): number
	if field == "music" then
		return draft.music
	elseif field == "sfx" then
		return draft.sfx
	end
	return draft.shake
end

local function setLevel(field: Level, value: number)
	if field == "music" then
		draft.music = value
	elseif field == "sfx" then
		draft.sfx = value
	else
		draft.shake = value
	end
end

local function stepperRow(order: number, label: string, field: Level): Frame
	local value = Ui.label("", { TextColor3 = Theme.Text })
	local function change(delta: number)
		setLevel(field, round(getLevel(field) + delta))
		refresh()
	end
	table.insert(refreshers, function()
		value.Text = `{math.floor(getLevel(field) * 100 + 0.5)}%`
	end)
	return Ui.create("Frame", {
		Name = label,
		LayoutOrder = order,
		Size = UDim2.new(1, 0, 0, Theme.MinTouch),
		BackgroundTransparency = 1,
	}, {
		Ui.create("UIListLayout", {
			FillDirection = Enum.FillDirection.Horizontal,
			VerticalAlignment = Enum.VerticalAlignment.Center,
			Padding = UDim.new(0, 8),
			SortOrder = Enum.SortOrder.LayoutOrder,
		}),
		Ui.label(label, {
			LayoutOrder = 1,
			Size = UDim2.fromScale(0.42, 1),
			TextXAlignment = Enum.TextXAlignment.Left,
		}),
		Ui.button("-", function()
			change(-STEP)
		end, { LayoutOrder = 2, Size = UDim2.new(0, Theme.MinTouch, 1, 0) }),
		Ui.create(
			"Frame",
			{ LayoutOrder = 3, Size = UDim2.fromScale(0.18, 1), BackgroundTransparency = 1 },
			{ value }
		),
		Ui.button("+", function()
			change(STEP)
		end, { LayoutOrder = 4, Size = UDim2.new(0, Theme.MinTouch, 1, 0) }),
	})
end

local function reducedMotionRow(order: number): Frame
	local button: TextButton
	button = Ui.button("", function()
		-- Cycle: device setting -> on -> off -> device setting
		if draft.reducedMotion == nil then
			draft.reducedMotion = true
		elseif draft.reducedMotion == true then
			draft.reducedMotion = false
		else
			draft.reducedMotion = nil
		end
		refresh()
	end, { Size = UDim2.fromScale(0.5, 1), LayoutOrder = 2 })
	table.insert(refreshers, function()
		local index = if draft.reducedMotion == nil then 0 elseif draft.reducedMotion then 1 else 2
		button.Text = REDUCED_MOTION_LABELS[index]
	end)
	return Ui.create("Frame", {
		Name = "ReducedMotion",
		LayoutOrder = order,
		Size = UDim2.new(1, 0, 0, Theme.MinTouch),
		BackgroundTransparency = 1,
	}, {
		Ui.create("UIListLayout", {
			FillDirection = Enum.FillDirection.Horizontal,
			VerticalAlignment = Enum.VerticalAlignment.Center,
			Padding = UDim.new(0, 8),
			SortOrder = Enum.SortOrder.LayoutOrder,
		}),
		Ui.label("Reduced motion", {
			LayoutOrder = 1,
			Size = UDim2.fromScale(0.45, 1),
			TextXAlignment = Enum.TextXAlignment.Left,
		}),
		button,
	})
end

function SettingsMenu.isOpen(): boolean
	return panel ~= nil and panel.Visible
end

function SettingsMenu.open()
	local view = ClientState.get()
	if view then
		draft = table.clone(view.settings)
	end
	sentDraft = table.clone(draft)
	refresh()
	panel.Visible = true
	if UserInputService.PreferredInput == Enum.PreferredInput.Gamepad then
		GuiService.SelectedObject = panel:FindFirstChild("Close", true) :: GuiObject?
	end
end

function SettingsMenu.close()
	if not SettingsMenu.isOpen() then
		return
	end
	panel.Visible = false
	GuiService.SelectedObject = nil
	if sentDraft == nil or not same(draft, sentDraft) then
		-- One request per visit to the menu, so the rate limit never drops the final value.
		ClientState.remote(NetNames.SaveSettings):FireServer(draft)
	end
end

function SettingsMenu.toggle()
	if SettingsMenu.isOpen() then
		SettingsMenu.close()
	else
		SettingsMenu.open()
	end
end

function SettingsMenu.start()
	local screen = Ui.screen("SettingsMenu", 10)
	-- A scrolling panel: on a landscape phone the screen is shorter than the content (about 324 px),
	-- so it scrolls there instead of pushing Close off the screen. The height cap matches the content.
	panel = Ui.create("ScrollingFrame", {
		Name = "Panel",
		Visible = false,
		AnchorPoint = Vector2.new(0.5, 0.5),
		Position = UDim2.fromScale(0.5, 0.5),
		Size = UDim2.fromScale(0.6, 0.9),
		BackgroundColor3 = Theme.Panel,
		BackgroundTransparency = 0.05,
		BorderSizePixel = 0,
		CanvasSize = UDim2.new(),
		AutomaticCanvasSize = Enum.AutomaticSize.Y,
		ScrollingDirection = Enum.ScrollingDirection.Y,
		ScrollBarThickness = 6,
		Selectable = false,
		Parent = screen,
	}, {
		Ui.corner(),
		Ui.sizeLimit(Vector2.new(300, 160), Vector2.new(520, 330)),
		Ui.create("UIPadding", {
			PaddingLeft = UDim.new(0, 16),
			PaddingRight = UDim.new(0, 16),
			PaddingTop = UDim.new(0, 12),
			PaddingBottom = UDim.new(0, 12),
		}),
		Ui.create("UIListLayout", { Padding = UDim.new(0, 8), SortOrder = Enum.SortOrder.LayoutOrder }),
		Ui.label("Settings", { LayoutOrder = 0, Size = UDim2.new(1, 0, 0, 36), TextColor3 = Theme.Accent }),
		stepperRow(1, "Music", "music"),
		stepperRow(2, "Sound effects", "sfx"),
		stepperRow(3, "Camera shake", "shake"),
		reducedMotionRow(4),
		Ui.button(
			"Close",
			SettingsMenu.close,
			{ Name = "Close", LayoutOrder = 5, Size = UDim2.new(1, 0, 0, 48) }
		),
	})

	Hud.onSettingsPressed(SettingsMenu.toggle)
	InputSetup.onToggleSettings(SettingsMenu.toggle)
	ClientState.onChange(function(view)
		if not SettingsMenu.isOpen() then
			draft = table.clone(view.settings)
			refresh()
		end
	end)
end

return SettingsMenu
