--!strict
-- Remembers recent purchase IDs so a developer product is granted at most once,
-- even if Roblox delivers the same receipt again or the server crashes.
-- Follows ProfileStore's PurchaseId-cache pattern (docs/devproducts in its repository).
-- Pure: the engine code in Purchases asks `decide` what to do next.

local ReceiptLedger = {}

function ReceiptLedger.has(ids: { string }, purchaseId: string): boolean
	return table.find(ids, purchaseId) ~= nil
end

-- Adds an ID and drops the oldest ones beyond `max`. Changes `ids` in place.
function ReceiptLedger.record(ids: { string }, purchaseId: string, max: number)
	if ReceiptLedger.has(ids, purchaseId) then
		return
	end
	table.insert(ids, purchaseId)
	while #ids > max do
		table.remove(ids, 1)
	end
end

export type State = {
	loaded: boolean, -- the player's profile is loaded on this server
	sessionActive: boolean, -- the profile session hasn't ended
	inData: boolean, -- the ID is in profile.Data (granted, maybe not saved yet)
	inSaved: boolean, -- the ID is in profile.LastSavedData (granted and saved)
}

export type Decision = "NotProcessedYet" | "Grant" | "WaitForSave" | "Granted"

-- Grant: give the reward and record the ID together, with no yield between.
-- WaitForSave: already granted; return to this once the next save finishes.
-- Granted: tell Roblox PurchaseGranted. NotProcessedYet: Roblox will retry later.
function ReceiptLedger.decide(state: State): Decision
	if not state.loaded then
		return "NotProcessedYet"
	end
	if state.inSaved then
		return "Granted"
	end
	if not state.sessionActive then
		return "NotProcessedYet"
	end
	if state.inData then
		return "WaitForSave"
	end
	return "Grant"
end

return table.freeze(ReceiptLedger)
