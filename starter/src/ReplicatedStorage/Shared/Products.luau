--!strict
-- Developer products (things bought with Robux that can be bought again).
-- Replace productId 0 with the ID from the Creator Hub (Monetization > Developer Products).
-- ID 0 is a placeholder: the server warns about it and the HUD refuses to prompt it.
-- Pure, so Lune can test it.

export type Product = { key: string, productId: number, name: string, coins: number }

local Products = {}

Products.list = {
	{ key = "Coins100", productId = 0, name = "100 Coins", coins = 100 },
} :: { Product }

function Products.byId(productId: number): Product?
	if productId == 0 then
		return nil
	end
	for _, product in Products.list do
		if product.productId == productId then
			return product
		end
	end
	return nil
end

function Products.byKey(key: string): Product?
	for _, product in Products.list do
		if product.key == key then
			return product
		end
	end
	return nil
end

-- Returns (errors, warnings). Errors break the game; warnings are placeholders to replace.
function Products.validate(): ({ string }, { string })
	local errors, warnings = {}, {}
	local ids, keys = {}, {}
	for _, product in Products.list do
		if keys[product.key] then
			table.insert(errors, `duplicate key {product.key}`)
		end
		keys[product.key] = true
		if product.productId % 1 ~= 0 or product.productId < 0 then
			table.insert(errors, `{product.key}: productId must be a whole number`)
		elseif product.productId == 0 then
			table.insert(warnings, `{product.key}: productId is the placeholder 0`)
		elseif ids[product.productId] then
			table.insert(errors, `{product.key}: productId {product.productId} is used twice`)
		end
		ids[product.productId] = true
		if product.coins <= 0 or product.coins % 1 ~= 0 then
			table.insert(errors, `{product.key}: coins must be a positive whole number`)
		end
	end
	return errors, warnings
end

return Products
