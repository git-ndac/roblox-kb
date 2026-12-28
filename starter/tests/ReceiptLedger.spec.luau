--!strict
local ReceiptLedger = require("../src/ReplicatedStorage/Shared/ReceiptLedger")

local function state(loaded: boolean, active: boolean, inData: boolean, inSaved: boolean): ReceiptLedger.State
	return { loaded = loaded, sessionActive = active, inData = inData, inSaved = inSaved }
end

return function(t)
	t.test("record keeps each ID once and drops the oldest past the limit", function()
		local ids = {}
		ReceiptLedger.record(ids, "a", 3)
		ReceiptLedger.record(ids, "a", 3)
		t.deepEq(ids, { "a" })
		for _, id in { "b", "c", "d" } do
			ReceiptLedger.record(ids, id, 3)
		end
		t.deepEq(ids, { "b", "c", "d" })
		t.eq(ReceiptLedger.has(ids, "a"), false)
	end)

	t.test("not loaded: Roblox should retry later", function()
		t.eq(ReceiptLedger.decide(state(false, false, false, false)), "NotProcessedYet")
	end)

	t.test("new receipt: grant it", function()
		t.eq(ReceiptLedger.decide(state(true, true, false, false)), "Grant")
	end)

	t.test("granted but not saved: wait, don't grant again", function()
		t.eq(ReceiptLedger.decide(state(true, true, true, false)), "WaitForSave")
	end)

	t.test("already saved: confirm without granting again", function()
		t.eq(ReceiptLedger.decide(state(true, true, true, true)), "Granted")
		t.eq(ReceiptLedger.decide(state(true, false, true, true)), "Granted")
	end)

	t.test("session ended while waiting: retry later, the saved copy decides next time", function()
		t.eq(ReceiptLedger.decide(state(true, false, true, false)), "NotProcessedYet")
	end)
end
