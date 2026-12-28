--!strict
-- Always-visible UI: coins at the top left, buttons at the middle right
-- (clear of the thumbstick, the jump button and the top bar).

local MarketplaceService = game:GetService("MarketplaceService")
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local ClientState = require(ReplicatedStorage.Client.ClientState)
local Products = require(ReplicatedStorage.Shared.Products)
local Theme = require(ReplicatedStorage.Client.Theme)
local Ui = require(ReplicatedStorage.Client.Ui)

local Hud = {}

local settingsListeners: { () -> () } = {}

function Hud.onSettingsPressed(listener: () -> ())
	table.insert(settingsListeners, listener)
end

-- Prompts a developer product. Refuses the placeholder ID 0 with a warning.
function Hud.promptProduct(key: string)
	local product = Products.byKey(key)
	if product == nil or product.productId == 0 then
		warn(`[Hud] product {key} has no real productId yet; set it in Shared/Products`)
		return
	end
	MarketplaceService:PromptProductPurchase(Players.LocalPlayer, product.productId)
end

function Hud.start()
	local screen = Ui.screen("Hud")

	local coins = Ui.label("…", {
		Name = "Coins",
		TextColor3 = Theme.Reward,
		TextXAlignment = Enum.TextXAlignment.Left,
	})
	Ui.create("Frame", {
		Name = "CoinsPanel",
		AnchorPoint = Vector2.new(0, 0),
		Position = UDim2.fromOffset(Theme.Padding, Theme.Padding),
		Size = UDim2.fromScale(0.22, 0.08),
		BackgroundColor3 = Theme.Panel,
		BackgroundTransparency = 0.2,
		Parent = screen,
	}, {
		Ui.corner(),
		Ui.sizeLimit(Vector2.new(140, Theme.MinTouch), Vector2.new(260, 64)),
		Ui.create("UIPadding", { PaddingLeft = UDim.new(0, 12), PaddingRight = UDim.new(0, 12) }),
		coins,
	})

	local function onSettings()
		for _, listener in settingsListeners do
			task.spawn(listener)
		end
	end

	local column = Ui.create("Frame", {
		Name = "Buttons",
		AnchorPoint = Vector2.new(1, 0.5),
		Position = UDim2.new(1, -Theme.Padding, 0.45, 0),
		Size = UDim2.fromScale(0.2, 0.3),
		BackgroundTransparency = 1,
		Parent = screen,
	}, {
		Ui.sizeLimit(Vector2.new(120, 2 * Theme.MinTouch + 8), Vector2.new(220, 160)),
		Ui.create("UIListLayout", {
			Padding = UDim.new(0, 8),
			HorizontalAlignment = Enum.HorizontalAlignment.Right,
			SortOrder = Enum.SortOrder.LayoutOrder,
		}),
	})

	local settingsButton = Ui.button("Settings", onSettings, {
		Name = "SettingsButton",
		LayoutOrder = 1,
		Size = UDim2.fromScale(1, 0.45),
		BackgroundColor3 = Theme.PanelSoft,
		TextColor3 = Theme.Text,
	})
	settingsButton.Parent = column

	local product = Products.list[1]
	local buyButton = Ui.button(`Buy {product.name}`, function()
		Hud.promptProduct(product.key)
	end, { Name = "BuyButton", LayoutOrder = 2, Size = UDim2.fromScale(1, 0.45) })
	buyButton.Parent = column

	ClientState.onChange(function(view)
		coins.Text = `{view.coins} Coins`
	end)
end

return Hud
