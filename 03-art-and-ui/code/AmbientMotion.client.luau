--!strict
-- Sways every nearby part tagged "Sway" in the wind and rustles it when the player pushes past.
-- Runs on the client only. One loop, a hard cap, and it backs off when the frame rate drops.
-- Setup: put this LocalScript in StarterPlayerScripts. Tag small ANCHORED parts "Sway" and set each pivot
-- where it should hinge (base of a bush, top of a sign). Optional children named "Rustle": a ParticleEmitter
-- with Enabled off, and a Sound. Not for skinned meshes or anything players stand on.

local CollectionService = game:GetService("CollectionService")
local GuiService = game:GetService("GuiService")
local Players = game:GetService("Players")
local RunService = game:GetService("RunService")

local TAG = "Sway"
local RADIUS = 120 -- studs from the camera
local MAX_ACTIVE, MIN_ACTIVE = 60, 10
local RESCAN_SECONDS = 0.5
local RUSTLE_RADIUS, RUSTLE_MIN_SPEED = 6, 4
local BASE_ANGLE = math.rad(3)

type Item = { part: BasePart, hinge: CFrame, unhinge: CFrame, phase: number, boost: number, distance: number }

local items: { [Instance]: Item } = {}
local active: { Item } = {}
local cap = MAX_ACTIVE
local smoothedDt = 1 / 60
local untilRescan = 0
local clock = 0

local function add(instance: Instance)
	if not instance:IsA("BasePart") or not instance.Anchored then
		return
	end
	items[instance] = {
		part = instance,
		hinge = instance.CFrame * instance.PivotOffset,
		unhinge = instance.PivotOffset:Inverse(),
		phase = math.random() * math.pi * 2, -- so neighbours never move together
		boost = 0,
		distance = 0,
	}
end

local function rest(item: Item)
	item.boost = 0
	item.part.CFrame = item.hinge * item.unhinge
end

local function rescan(eye: Vector3)
	-- Phones locked at 30 FPS sit between these limits, so their cap stays put.
	if smoothedDt > 1 / 24 then
		cap = math.max(MIN_ACTIVE, math.floor(cap * 0.75))
	elseif smoothedDt < 1 / 40 then
		cap = math.min(MAX_ACTIVE, cap + 5)
	end

	local near: { Item } = {}
	if not GuiService.ReducedMotionEnabled then
		for _, item in items do
			item.distance = (item.hinge.Position - eye).Magnitude
			if item.distance < RADIUS then
				table.insert(near, item)
			end
		end
		table.sort(near, function(a, b)
			return a.distance < b.distance
		end)
	end

	local keep: { [Item]: boolean } = {}
	local nextActive: { Item } = {}
	for index = 1, math.min(cap, #near) do
		nextActive[index] = near[index]
		keep[near[index]] = true
	end
	for _, item in active do
		if not keep[item] and items[item.part] then
			rest(item)
		end
	end
	active = nextActive
end

local function rustle(item: Item)
	if item.boost < 0.2 then -- also stops the sound repeating every frame
		for _, child in item.part:GetChildren() do
			if child.Name == "Rustle" then
				if child:IsA("ParticleEmitter") then
					child:Emit(6)
				elseif child:IsA("Sound") then
					child.PlaybackSpeed = 0.9 + math.random() * 0.2
					child:Play()
				end
			end
		end
	end
	item.boost = 1
end

CollectionService:GetInstanceAddedSignal(TAG):Connect(add)
CollectionService:GetInstanceRemovedSignal(TAG):Connect(function(instance)
	items[instance] = nil
	untilRescan = 0 -- drop it from the active list on the next frame
end)
for _, instance in CollectionService:GetTagged(TAG) do
	add(instance)
end

RunService.Heartbeat:Connect(function(dt: number)
	local camera = workspace.CurrentCamera
	if not camera then
		return
	end
	clock += dt
	smoothedDt += (dt - smoothedDt) * 0.05
	untilRescan -= dt
	if untilRescan <= 0 then
		untilRescan = RESCAN_SECONDS
		rescan(camera.CFrame.Position)
	end
	if #active == 0 then
		return
	end

	local character = Players.LocalPlayer.Character
	local root = character and character:FindFirstChild("HumanoidRootPart") :: BasePart?
	local walker = if root and root.AssemblyLinearVelocity.Magnitude > RUSTLE_MIN_SPEED then root.Position else nil
	local wind = math.clamp(0.4 + workspace.GlobalWind.Magnitude / 40, 0.4, 2)

	local parts: { BasePart } = table.create(#active)
	local cframes: { CFrame } = table.create(#active)
	for index, item in active do
		if walker and (item.hinge.Position - walker).Magnitude < RUSTLE_RADIUS then
			rustle(item)
		end
		item.boost *= math.exp(-2.5 * dt)
		local angle = BASE_ANGLE * (wind + item.boost * 3)
		local t = clock * (1.4 + item.boost * 6) + item.phase
		parts[index] = item.part
		cframes[index] = item.hinge * CFrame.Angles(math.sin(t) * angle, 0, math.cos(t * 0.7) * angle * 0.5) * item.unhinge
	end
	workspace:BulkMoveTo(parts, cframes, Enum.BulkMoveMode.FireCFrameChanged)
end)
