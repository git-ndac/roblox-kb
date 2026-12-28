# Live errors and monitoring

*Checked 27 Dec 2026 against Roblox's docs source. Nothing here has been run in Studio unless it says so.*

## Key takeaways
- The **Error Report** on the Creator Hub shows server and client Luau errors and warnings, with counts, first-seen version and stack traces ([docs][err]).
- Check it before and after every update. Filter "New errors since" to the previous version.
- Add **custom rules** (up to 100) to ignore known noise and group errors that differ only by a number or name ([docs][err]).
- In code, `ScriptContext.Error` sees server errors. The starter's `ErrorWatch` groups them and writes one warning a minute per group, so a spam loop shows as one line with a count.
- Errors are only half of it: also watch frame rate, memory and the [server crashes chart][crash], which keeps a memory snapshot of servers that ran out of memory.

## Where it is ([docs][err])
Creator Hub → Creations → your game → **Monitoring** → **Error Report**. Group-owned games need the group's analytics permission.

Filters:
- date range (1 hour, 1 day, 7 days, 30 days)
- place
- show version, which marks releases on the chart
- severity
- platform and OS, for client errors
- "new errors since" a version

The table shows count, severity, server or client, message, first seen and first seen version; expand a row for the stack trace.

**Custom rules:** regex or exact-string patterns, evaluated top to bottom. **Ignore** hides permanent noise. **Group** merges matching errors into one row with your name for it.

## In code

| Source | Sees | Use |
|---|---|---|
| `ScriptContext.Error` (server) | Uncaught errors in server scripts | Count and group; the starter's `ErrorWatch` |
| `ScriptContext.Error` (client) | That client's errors | Rarely worth sending to the server; the Error Report already has them |
| `LogService.MessageOut` | Everything printed, warned or errored | Debug tools; don't forward to analytics |
| `pcall` around engine calls | Expected failures (data stores, teleports, badges) | Retry or fail gracefully, and `warn` with context |

The starter's `ErrorWatch`:
- normalises each message by replacing numbers, quoted text and paths with `#`
- counts up to 50 distinct groups
- writes `[ErrorWatch] <message> x<count> in the last 60s` with `warn`

It uses `warn` rather than analytics because `AnalyticsService:LogCustomEvent` needs a player and server errors don't have one.

## After each update
1. Note the version number you published.
2. In the first hour, open Error Report with **Show version** on. Any new error that's growing: fix or roll back.
3. Next day, compare:
   - errors per version
   - the funnel steps
   - session length
   - server crashes; open an out-of-memory snapshot to see what filled memory ([docs][crash])
   - frame rate and memory on low-end phones

   The dashboards are described on [analytics and benchmarks](../05-monetization-and-growth/analytics-and-benchmarks.md).
4. Add an ignore or group rule for anything you've decided not to fix, so new problems stand out.

The full release routine is on the [launch checklist](../05-monetization-and-growth/launch-checklist-and-live-ops.md).

## Rolling back
Every publish creates a place version. If an update breaks saving or purchases, restore the previous version first, then investigate. Saved data written by the new version must still load in the old one. The starter refuses saves with a newer `version` instead of overwriting them, and kicks the player with "server updating" (`starter/src/ServerScriptService/PlayerData.luau`).

## Common mistakes
- Publishing on a Friday night with nobody watching the Error Report.
- A warning printed every frame, hiding real errors.
- Ignoring client errors because they "only affect one player". On a popular phone they affect thousands.
- A rollback that can't read data saved by the newer version.

## Gaps
We didn't find documented retention periods or sampling rates for the Error Report.

## Sources
[Error Report][err] · [Server crashes chart][crash]

[err]: https://github.com/Roblox/creator-docs/blob/main/content/en-us/production/analytics/error-report.md
[crash]: https://github.com/Roblox/creator-docs/blob/main/content/en-us/production/analytics/crashes.md
