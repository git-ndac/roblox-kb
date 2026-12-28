--!strict
-- Every RemoteEvent name, in one place. The server creates them in ReplicatedStorage.Net.
-- S->C: server to client. C->S: client to server (always checked on the server).

return table.freeze({
	DataChanged = "DataChanged", -- S->C: { coins, settings } after load and after every change
	RequestSync = "RequestSync", -- C->S: no arguments; server answers with DataChanged
	SaveSettings = "SaveSettings", -- C->S: Settings table; server validates, saves, answers DataChanged
})
