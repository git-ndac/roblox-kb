--!strict
-- Developer product purchases. Grants each receipt at most once and only tells Roblox
-- "granted" after the grant is saved, following ProfileStore's PurchaseId-cache pattern
-- (docs/devproducts in its repository) and the knowledge base page
-- 04-engineering-and-tools/data-persistence.md.

local MarketplaceService = game:GetService("MarketplaceService")
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")
local ServerScriptService = game:GetService("ServerScriptService")

local Config = require(ReplicatedStorage.Shared.Config)
local Products = require(ReplicatedStorage.Shared.Products)
local ReceiptLedger = require(ReplicatedStorage.Shared.ReceiptLedger)
local Analytics = require(ServerScriptService.Analytics)
local PlayerData = require(ServerScriptService.PlayerData)

local Purchases = {}

local POLL_SECONDS = 0.5

local function stateFor(profile: any, purchaseId: string): ReceiptLedger.State
	if profile == nil then
		return { loaded = false, sessionActive = false, inData = false, inSaved = false }
	end
	local saved = profile.LastSavedData
	return {
		loaded = true,
		sessionActive = profile:IsActive(),
		inData = ReceiptLedger.has(profile.Data.receipts, purchaseId),
		inSaved = saved ~= nil and saved.receipts ~= nil and ReceiptLedger.has(saved.receipts, purchaseId),
	}
end

local function processReceipt(info: { [string]: any }): Enum.ProductPurchaseDecision
	local purchaseId = tostring(info.PurchaseId)
	local product = Products.byId(info.ProductId)
	if product == nil then
		warn(`[Purchases] unknown product {info.ProductId}; add it to Shared/Products`)
		return Enum.ProductPurchaseDecision.NotProcessedYet
	end
	local player = Players:GetPlayerByUserId(info.PlayerId)
	if player == nil then
		return Enum.ProductPurchaseDecision.NotProcessedYet
	end

	local waited = 0
	while true do
		local profile = PlayerData.getProfile(player)
		local decision = ReceiptLedger.decide(stateFor(profile, purchaseId))
		if decision == "Granted" then
			return Enum.ProductPurchaseDecision.PurchaseGranted
		elseif decision == "NotProcessedYet" then
			return Enum.ProductPurchaseDecision.NotProcessedYet
		elseif decision == "Grant" then
			-- Grant and record together, with no yield in between.
			local endingBalance = 0
			local granted = PlayerData.update(player, function(data)
				data.coins += product.coins
				ReceiptLedger.record(data.receipts, purchaseId, Config.ReceiptCacheSize)
				endingBalance = data.coins
			end)
			if not granted then
				return Enum.ProductPurchaseDecision.NotProcessedYet
			end
			profile:Save()
			Analytics.economy(
				player,
				Enum.AnalyticsEconomyFlowType.Source,
				product.coins,
				endingBalance,
				Enum.AnalyticsEconomyTransactionType.IAP,
				product.key
			)
			Analytics.funnelStep(player, "FirstPurchase")
		end
		-- "Grant" or "WaitForSave": wait for the save to include this purchase.
		if waited >= Config.ReceiptSaveWaitSeconds then
			return Enum.ProductPurchaseDecision.NotProcessedYet
		end
		task.wait(POLL_SECONDS)
		waited += POLL_SECONDS
	end
end

function Purchases.start()
	local errors, warnings = Products.validate()
	for _, message in errors do
		warn(`[Purchases] product error: {message}`)
	end
	if RunService:IsStudio() then
		for _, message in warnings do
			warn(`[Purchases] {message}. Replace it before publishing.`)
		end
	end
	MarketplaceService.ProcessReceipt = processReceipt
end

return Purchases
