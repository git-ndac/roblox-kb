"""Step 1: build data/games.csv and the cohort files from public GitHub datasets.
Usage: python3 extract.py <dir holding the clones>. Needs pandas. Repos and commits are listed in 05-methodology-and-limits.md."""
import sys, re, glob, os, unicodedata, subprocess
import pandas as pd
SRC = sys.argv[1]; OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data")
T, K, N, D = (SRC + "/" + x + "/" for x in ("roblox-trend-tracker", "Roblox_Popular_Game_Analysis", "roblox-new-games-snapshot", "roblox-game-design"))
END = pd.Timestamp("2026-12-23"); START28 = END - pd.Timedelta(days=28)
norm = lambda s: re.sub("[^a-z0-9]", "", unicodedata.normalize("NFKD", re.sub(r"\[[^\]]*\]|\([^)]*\)|【.*?】", "", str(s))).lower())
r = pd.concat([pd.read_csv(f) for f in sorted(glob.glob(T + "data/rollups/2026/*/*.csv*"))])
r["date"] = pd.to_datetime(r.date); r = r[r.date <= END]
g = pd.read_csv(T + "data/games.csv").drop_duplicates("universe_id").set_index("universe_id")
w = r.groupby("universe_id").agg(ccu_median_window=("avg_ccu", "median"), days_tracked=("date", "nunique"), peak_window=("peak_ccu", "max"))
l = r[r.date > START28].groupby("universe_id").agg(ccu_mean_28d=("avg_ccu", "mean"), visits_28d=("visits_gained", "sum"), days_28d=("date", "nunique"))
e = r.sort_values("date").groupby("universe_id").tail(1).set_index("universe_id")
d = g.join(w).join(l).join(e[["date", "visits_end", "favorites_end", "up_votes", "down_votes", "like_ratio"]])
d["c"] = pd.to_datetime(d.created, format="ISO8601", utc=True); d["key"] = d.name.map(norm)
k = pd.read_csv(K + "roblox_games.csv").drop_duplicates("Name").copy()
num = lambda c: c.str.replace(",", "").astype("int64")
k["rk"] = k.Rank.str[1:].astype(int); k["act"] = num(k.Active); k["vis"] = num(k.Visits); k["key"] = k.Name.map(norm)
FIX = {32: 1782832995, 68: 4367208330, 92: 5422546686}  # titles changed too much to match automatically; checked by hand
def match(x, fuzzy):
    if x.rk in FIX: return FIX[x.rk]
    old = d[(d.c < "2024-11-01") & (d.visits_end >= x.vis * .98)]
    m = old[old.key == x.key] if len(x.key) > 2 else old[:0]
    if fuzzy and not len(m): m = old[old.key.map(lambda s: len(s) > 4 and (x.key.startswith(s) or s.startswith(x.key)))]
    return m.sort_values("visits_end").index[0] if len(m) else None
S, miss = [], []
for _, x in k[k.rk <= 100].iterrows():
    if x.rk <= 20 or x.rk % 4 == 0:
        u = match(x, True)
        if u: S.append((u, "A_2024_chart", x.rk, x.act, x.vis))
        else: miss.append((x.rk, x.Name, x.act))
got = {s[0] for s in S}
for tag, lo, hi, n in (("B_released_2024-10_to_2026-03", "2024-10-15", "2026-04-01", 20), ("C_released_2026-04_to_2026-09", "2026-04-01", "2026-09-26", 10)):
    q = d[(d.c >= lo) & (d.c < hi) & ~d.index.isin(got)].sort_values("visits_end", ascending=False).head(n)
    S += [(u, tag, i + 1, None, None) for i, u in enumerate(q.index)]
o = pd.DataFrame(S, columns=["universe_id", "stratum", "stratum_rank", "ccu_2024_10", "visits_2024_10"]).set_index("universe_id").join(d)
raw = pd.read_csv(T + "data/snapshots/2026/12/2026-12-24.csv"); raw = raw[raw.universe_id.isin(o.index)].sort_values("ts").groupby("universe_id").tail(1).set_index("universe_id")
# second collector, 2026-11-25 (MIT licence)
z = pd.read_csv(D + "data/games.csv", low_memory=False).drop_duplicates("universe_id").set_index("universe_id")
ch = pd.read_csv(D + "data/charts.csv", low_memory=False); te = ch[(ch.sort_id == "top-earning") & (ch.country == "all")]
print("top-earning filter sets", te.groupby("applied_filters").size().to_dict())
te = te[te.device == "computer"].groupby("universe_id")["rank"].min()
j = z.join(r[r.date == "2026-11-25"].set_index("universe_id")[["visits_end"]], how="inner"); j = j[j.visits_end > 0]; gap = (j.visits / j.visits_end - 1).abs()
print("collector agreement on visits, 25 Nov: n", len(j), "median gap", round(gap.median(), 5), "p95", round(gap.quantile(.95), 4))
desc = o.name.fillna("") + " " + o.description.fillna("")
seas = r"christmas|xmas|\bholiday|winter|santa|festive|merry|ubgmas|rivalsmas|[❄🎄🎅☃⛄🎁]"
rules = {"small_server": o.max_players <= 8, "redeem_codes": desc.str.contains(r"\bcodes?\b", case=False), "live_seasonal_event": desc.str.contains(seas, case=False, regex=True)}
clean = o.name.str.replace(r"\[[^\]]*\]|\((?!Anomaly)[^)]*\)", "", regex=True).str.replace(r"[^\w\s!'’+:.\-|&]", "", regex=True).str.replace(r"\s+", " ", regex=True).str.strip(" |")
clean[7219654364] = "[DUELS] Murderers VS Sheriffs"
sha = lambda p: subprocess.run(["git", "-C", p, "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
W, RS, RV = "https://en.wikipedia.org/wiki/", "https://rostats.io/records", "https://www.rolimons.com/game"
BB = "read via BoBlaire/roblox-ccu-tracker report"
PK = {994732206: (2781531, "2024-12-31", RV + "/2753915549", ""), 7326934954: (14153173, "", RV + "table", "date of peak not shown"), 7709344486: (25400000, "2025-10", W + "Steal_a_Brainrot", "rounded"),
 7436755782: (22300000, "2025-08-23", W + "Grow_a_Garden", "rounded"), 10563114921: (14313917, "2026-09-19", RS, "tracker window from Sep 2026"), 10035204815: (1550673, "2026-10-03", RS, "tracker window from Sep 2026; far above our hourly data"),
 9363735110: (4996032, "2026-01-24", RV + "/131623223084840", "disputed: another site says 1.25M"), 5836869368: (377836, "2024-07-21", RV + "/17017769292", ""),
 7018190066: (1000000, "2025-03", "https://rovitals.com/top", "about 1M, relayed second-hand"), 6931042565: (201000, "2024-12", "https://rblxstat.com/lists/record-breaking-roblox-games", "rounded"),
 6035872082: (678992, "since 2026-08-11", "https://rovitals.com/records", "tracker window only"), 66654135: (2240579, "2026-10-25", RV + "/142823291", "bot-inflated; " + BB), 383310974: (2071959, "2026-12-05", RV + "/920587237", "unconfirmed event spike; " + BB)}
FLAG = {66654135: "bot waves in 2026", 3317771874: "alt/AFK heavy; bot purge Aug 2026", 383310974: "AFK heavy; suspect surges", 601130232: "AFK heavy (macros)"}
f = pd.DataFrame(index=o.index)
f["game"] = clean; f["root_place_id"] = o.root_place_id; f["genre"] = o.genre_l1; f["subgenre"] = o.genre_l2; f["creator"] = o.creator_name
f["created_date"] = o.c.dt.strftime("%Y-%m-%d"); f["max_players"] = o.max_players; f["stratum"] = o.stratum; f["stratum_rank"] = o.stratum_rank
f["ccu_reading"] = raw.playing; f["ccu_reading_utc"] = raw.ts
f["ccu_mean_28d"] = o.ccu_mean_28d.round(); f["ccu_median_window"] = o.ccu_median_window.round(); f["window"] = "2026-10-06..2026-12-23"; f["days_tracked"] = o.days_tracked
f["visits"] = o.visits_end; f["favorites"] = o.favorites_end; f["up_votes"] = o.up_votes; f["down_votes"] = o.down_votes; f["like_ratio"] = o.like_ratio; f["totals_date"] = o.date.dt.strftime("%Y-%m-%d")
f["peak_ccu_window"] = o.peak_window; f["session_minutes_implied"] = (1440 / (o.visits_28d / o.days_28d / o.ccu_mean_28d)).round(1)
f["ccu_2024_10"] = o.ccu_2024_10.astype("Int64"); f["visits_2024_10"] = o.visits_2024_10.astype("Int64"); f["top_earning_rank_2026_11_25"] = te.reindex(o.index).astype("Int64")
for i, c in enumerate(["peak_ccu_alltime_reported", "peak_alltime_date", "peak_alltime_source", "peak_alltime_note"]): f[c] = [PK.get(u, ("",) * 4)[i] for u in f.index]
f["data_quality_flag"] = [FLAG.get(u, "") for u in f.index]
f["source_metrics"] = f"https://github.com/Sirrseals03/roblox-trend-tracker/tree/{sha(T)}/data"
f["source_2024"] = [f"https://github.com/DavidXu1721/Roblox_Popular_Game_Analysis/blob/{sha(K)}/roblox_games.csv" if a.startswith("A") else "" for a in f.stratum]
f["source_top_earning"] = f"https://github.com/blushneybusiness-glitch/roblox-game-design/blob/{sha(D)}/data/charts.csv"
for c, v in rules.items(): f["rule_" + c] = v.astype(int)
f.reset_index().to_csv(OUT + "/games.csv", index=False)
print("sample", len(f), "| chart entries with no tracker match:", miss)
# Which traits does official text (title, description, pass and product names) mention? Used to grade tag confidence.
p1 = pd.read_csv(T + "data/passes.csv")[["universe_id", "name"]]; p2 = pd.read_csv(D + "data/passes.csv", low_memory=False)[["universe_id", "name"]]; p3 = pd.read_csv(D + "data/products.csv", low_memory=False)[["universe_id", "name"]]
sell = pd.concat([p1, p2, p3]).dropna().drop_duplicates(); sell = sell[sell.universe_id.isin(o.index)]
KW = {"offline_progress": r"\boffline|while you.re away", "rebirth": r"rebirth|prestige", "trading": r"\btrading\b|\btrades?\b", "steal_or_loss": r"\bsteal|drop everything|\braid|\brob\b", "item_variants": r"mutation|variations|\btrait|\bshiny|\bsizes", "random_rewards": r"hatch|summon|\brolls?\b|\bspins?\b|crate|lucky|random",
 "pvp": r"\bpvp|1v1|5v5|6v6|1vs1|\bfight|murderer|killer|\braid", "coop_need": r"team up|cooperate|with friends", "chase_threat": r"escape|tsunami|run from|hide from|killer", "creative_expression": r"outfit|\bdraw|decorat|build your dream|record your", "horror_tension": r"horror|night shift|anomaly|scary|zombie|animatronic",
 "season_pass": r"battle ?pass|season pass|fastpass|premium pass|premium track|christmas pass", "limited_items": r"limited", "paid_power": r"\b\d+x\b|\bx\d|double|\bluck|multiplier|speed|treadmill|faster", "paid_disruption": r"admin (command|panel|pass)|player vacuum|jumpscare|\bnuke all|troll", "cosmetic_led": r"emote|outfit|cosmetic|\btrail|\baura|kill sound|\bskin",
 "collection_chase": r"collect|\brare|index\b", "number_growth": r"\+1 speed|level cap|max level|earn money|generate money|\bcash\b|\bexp\b", "idle_income": r"generates? money|earn money|every second|earn cash", "open_roleplay": r"roleplay|\brp\b", "short_rounds": r"\brounds?\b|\bmatch\b|\bduels?\b", "skill_mastery": r"\baim\b|combo|ranked|\bfps\b|feint"}
ROWS = []
for u in f.index:
    txt = desc[u] + " ; " + " ; ".join(sell[sell.universe_id == u].name.astype(str))
    for t, rx in KW.items():
        m = re.search(rx, txt, re.I)
        if m: ROWS.append((u, t, m.group(0)))
pd.DataFrame(ROWS, columns=["universe_id", "trait_id", "matched_text"]).to_csv(OUT + "/text_support.csv", index=False)
# cohort 1: what became of the October 2024 chart
C = []
for _, x in k[k.rk <= 300].iterrows():
    u = match(x, False); y = d.loc[u] if u else None
    C.append(dict(rank_2024=x.rk, name_2024=x.Name, ccu_2024_10=x.act, universe_id=u, created_date=y.c.strftime("%Y-%m-%d") if u else None, ccu_mean_28d=round(y.ccu_mean_28d) if u and y.ccu_mean_28d == y.ccu_mean_28d else None))
C = pd.DataFrame(C); C["universe_id"] = C.universe_id.astype("Int64"); C["ccu_mean_28d"] = C.ccu_mean_28d.astype("Int64")
C = C[C.universe_id.isna() | ~C.duplicated("universe_id")]; C.to_csv(OUT + "/cohort_2024_chart.csv", index=False)
# cohort 2: new games listed on 2026-11-18, five weeks later
n = pd.read_csv(glob.glob(N + "data/*.csv")[0]); pu = {int(a): u for u, a in d.root_place_id.dropna().items()}
wk = r[r.date > END - pd.Timedelta(days=7)].groupby("universe_id").avg_ccu.mean()
n["universe_id"] = n.place_id.map(pu).astype("Int64"); n["ccu_mean_dec17_23"] = n.universe_id.map(wk).round().astype("Int64")
n[["name", "genre", "place_id", "universe_id", "days_old", "playing_now", "ccu_mean_dec17_23"]].rename(columns={"playing_now": "ccu_nov18", "days_old": "days_old_nov18"}).to_csv(OUT + "/cohort_new_games.csv", index=False)
# cross-check: the tracker's automatic keyword tags over every tracked game at least 90 days old
t = pd.read_csv(T + "data/tags.csv"); b = d[(d.c < "2026-09-25") & (d.ccu_median_window >= 300)]
hi, lo = set(b[b.ccu_median_window >= 1e4].index), set(b[b.ccu_median_window < 1e4].index)
q = t[t.tag_type.isin(["feature", "mechanic", "formula"])].drop_duplicates(["universe_id", "tag"])
pd.DataFrame([dict(tag=a, tag_type=ty, n_10k_plus=len(hi & set(v.universe_id)), of_10k_plus=len(hi), n_300_to_9999=len(lo & set(v.universe_id)), of_300_to_9999=len(lo)) for (ty, a), v in q.groupby(["tag_type", "tag"])]).to_csv(OUT + "/keyword_crosscheck.csv", index=False)
print("cohort", len(C), int(C.ccu_mean_28d.notna().sum()), "| new", len(n), int(n.ccu_mean_dec17_23.notna().sum()), "| crosscheck", len(hi), len(lo))
