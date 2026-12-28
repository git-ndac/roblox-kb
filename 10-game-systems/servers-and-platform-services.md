# Servers and platform services

*Checked 27 Dec 2026 against Roblox's docs source. Nothing here has been run in Studio unless it says so.*

## Key takeaways
- Teleport only from the server with `TeleportService:TeleportAsync(placeId, players, options)`, wrapped in `pcall` with retries, and handle `TeleportInitFailed` ([docs][tp]).
- For a private match server, put a fresh GUID in `TeleportOptions.ReservedServerId`. `ReserveServer` and `ReserveServerAsync` are **deprecated** ([reference][tpref]).
- Teleport data is visible to the client and unencrypted. Never send currency or items through it; load them from saved data in the new place ([docs][tp]).
- Cross-server features (matchmaking queues, global leaderboards, announcements) use MemoryStore and MessagingService. Both have quotas that grow with players; design for requests failing.
- Badges: award with `BadgeService:AwardBadgeAsync` from the server, inside `pcall`. 5 badges a day per game are free, then 100 Robux each ([docs][badges]).

## Do you need more than one server type?
Most first games don't: one place, public servers, everyone in the same loop. Add these only when the design needs them:

| Need | Tool |
|---|---|
| Lobby → match | Teleport to a reserved server per match |
| Friends in the same match | Teleport them together in one `TeleportAsync` call |
| Separate areas too big for one place | Places in the same experience, teleport between them |
| Global ranking | MemoryStore sorted map, or OrderedDataStore for permanent ranks |
| Server-wide announcement across servers | MessagingService |

## Teleports ([docs][tp])
- `TeleportAsync` works only on the server. The client-side `Teleport()` is deprecated.
- **Public server:** no options. **Specific public server:** `TeleportOptions.ServerInstanceId`. **Reserved server:** `ReservedServerId = HttpService:GenerateGUID(false)`; the first teleport with that ID creates the server, later ones with the same ID join it. **VIP server:** `VipServerId`.
- **Data:** `TeleportOptions:SetTeleportData(t)` before teleporting; read it with `Player:GetJoinData().TeleportData` on arrival. Treat it like a remote argument: validate it, never trust it.
- **Failures:** calls can throw (wrap in `pcall`, retry a few times with a delay) or fail later without an error (`TeleportService.TeleportInitFailed`). Roblox's sample `SafeTeleport` module does both.
- **Security:** "Access Control for Places" in Experience Settings decides who can teleport *into* a place. Lock places that must only be reached through your own teleports.
- **Studio:** teleports work in Test and Team Test; the destination opens as another test server. VIP teleports fail there because test servers have no owner.

Saving before a teleport: the player's session in the old server must end before the new server can load it. ProfileStore handles this by retrying the session start (see [data persistence](../04-engineering-and-tools/data-persistence.md)); expect a short wait on arrival and keep the loading screen up.

## MemoryStore ([docs][mem])
Fast, shared, temporary data. Three structures:
- **Queue:** matchmaking (players waiting, processed in order).
- **Sorted map:** leaderboards, auctions.
- **Hash map:** shared state by key; caching saved data.

Quotas:
- **Memory:** `64 KB + 1.2 KB × users` for the whole game. Once full, requests that add data fail until items expire or are removed.
- **Requests:** `1000 + 120 × concurrent users` request units a minute. `GetRangeAsync` costs one unit per item returned.
- **Expiry:** items default to 45 days ([best practices][membp]); set the shortest expiry that works.

Everything can fail or be evicted. Nothing that must be kept goes only in MemoryStore.

## MessagingService ([reference][msg])
Publish and subscribe to topics across servers. Delivery is **best effort, not guaranteed**.

| Limit | Value (subject to change) |
|---|---|
| Message size | 1 kB |
| Messages sent per server | 600 + 240 × players in that server, per minute |
| Messages received per topic | 40 + 80 × servers, per minute |
| Subscriptions per server | 20 + 8 × players in that server |

Use it for "something happened" signals (a global event starting), not for state that must arrive.

## Badges ([docs][badges], [reference][badgeref])
- Create on the Creator Hub: 5 free per game per 24 hours (GMT), then 100 Robux each; 512×512 icon.
- Award from a server `Script`: `pcall(BadgeService.AwardBadgeAsync, BadgeService, userId, badgeId)`. Rate limit `50 + 35 × users` a minute.
- Check ownership with `UserHasBadgeAsync`. For several badges use `GetUserBadgesAsync`; `CheckUserBadgesAsync` is deprecated.
- Use badges for milestones players are proud of, not for joining the game.

## Common mistakes
- Granting currency from teleport data.
- Teleporting without `pcall` or a failure handler, leaving players stuck.
- A matchmaking queue with no expiry, filling the memory quota.
- MessagingService used as if every message arrives.

## Gaps
Not covered: Open Cloud from outside Roblox, and server-authority networking for fast competitive games (see [networking and security](../04-engineering-and-tools/networking-and-security.md)).

## Sources
[Teleport between places][tp] · [TeleportService reference][tpref] · [Memory stores][mem] · [Memory store best practices][membp] · [MessagingService reference][msg] · [Badges][badges] · [BadgeService reference][badgeref]

[tp]: https://github.com/Roblox/creator-docs/blob/main/content/en-us/projects/teleport.md
[tpref]: https://github.com/Roblox/creator-docs/blob/main/content/en-us/reference/engine/classes/TeleportService.yaml
[mem]: https://github.com/Roblox/creator-docs/blob/main/content/en-us/cloud-services/memory-stores/index.md
[membp]: https://github.com/Roblox/creator-docs/blob/main/content/en-us/cloud-services/memory-stores/best-practices.md
[msg]: https://github.com/Roblox/creator-docs/blob/main/content/en-us/reference/engine/classes/MessagingService.yaml
[badges]: https://github.com/Roblox/creator-docs/blob/main/content/en-us/production/publishing/badges.md
[badgeref]: https://github.com/Roblox/creator-docs/blob/main/content/en-us/reference/engine/classes/BadgeService.yaml
