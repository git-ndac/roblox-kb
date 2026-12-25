"""Step 2: python3 analyze.py. Needs only pandas and the files in ../data. Writes games.csv outcome columns, traits.csv, game_traits.csv,
trait_stats.csv, trait_pairs.csv, trait_graph.json and results.json."""
import json, os, random, itertools, math
import pandas as pd
from traits_spec import TRAITS
from mechanisms import MECH, OUTCOMES
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data") + "/"
# ---- success rule, fixed before tagging ----
BAR = 10_000        # median of daily average concurrent players, 6 Oct to 23 Dec 2026
MIN_PAIR, MIN_PHI = 8, 0.35   # co-occurrence edge rule
g = pd.read_csv(D + "games.csv").set_index("universe_id")
g["group"] = ["successful" if m >= BAR else "comparison" for m in g.ccu_median_window]
g["comparison_type"] = ["" if m >= BAR else "mid_sized_5k_to_10k" if m >= 5000 else "small_1k_to_5k" if m >= 1000 else "collapsed_under_1k" for m in g.ccu_median_window]
TR = [t["trait_id"] for t in TRAITS]; info = {t["trait_id"]: t for t in TRAITS}
sup = {(a, b): c for a, b, c in pd.read_csv(D + "text_support.csv").itertuples(index=False)}
cor = {(a, b): (c, e) for a, b, c, e in pd.read_csv(D + "tag_corrections.csv").itertuples(index=False)}
rows = []; seen = set()
for line in open(D + "tag_input.txt"):
    if line.startswith("#"): continue
    u, body = line.split("|"); u = int(u); seen.add(u); tk = body.split(); lowgame = "*" in tk; tk = [x for x in tk if x != "*"]
    yes = {x.rstrip("?"): x.endswith("?") for x in tk if x[0] not in "!~"}; no = {x[1:] for x in tk if x[0] == "!"}; unk = {x[1:] for x in tk if x[0] == "~"}
    assert not (set(yes) | no | unk) - set(TR), (u, (set(yes) | no | unk) - set(TR))
    for t in TR:
        s = sup.get((u, t))
        if info[t]["tagging"] == "rule": v, c, b = int(g.loc[u, "rule_" + t]), "high", "rule on Roblox API field or official text"
        elif (u, t) in cor: v, c, b = int(cor[u, t][0]), "high", "official product list: " + cor[u, t][1]
        elif t in unk: v, c, b = "", "", "unknown; left blank"
        elif t in yes: v, c, b = 1, ("medium" if yes[t] else "high") if s else ("low" if yes[t] or lowgame else "medium"), f"judgment, supported by official text '{s}'" if s else "judgment"
        else: v, c, b = 0, "low" if (t in no or s or lowgame) else "medium", "judgment" + (f"; official text contains '{s}' but not judged to meet the test" if s else "")
        rows.append((u, g.loc[u, "game"], t, v, c, b))
assert seen == set(g.index)
gt = pd.DataFrame(rows, columns=["universe_id", "game", "trait_id", "value", "confidence", "basis"]); gt.to_csv(D + "game_traits.csv", index=False)
M = pd.DataFrame(rows, columns=["u", "g", "t", "v", "c", "b"]).assign(v=lambda x: pd.to_numeric(x.v, errors="coerce")).pivot(index="u", columns="t", values="v").loc[g.index, TR]
lowyes = gt[(gt.value == 1) & (gt.confidence == "low")]
good = g.group == "successful"
def shares(mask_all, ok, col, X=M):
    a, b = X.loc[mask_all & ok, col].dropna(), X.loc[mask_all & ~ok, col].dropna(); return int(a.sum()), len(a), int(b.sum()), len(b)
pct = lambda n, d: round(n / d, 3) if d else None
ALL = pd.Series(True, g.index); old = g.stratum.str.startswith("A"); clean = g.data_quality_flag.isna()
strict = M.copy()
for u, _, t, *_ in lowyes.itertuples(index=False): strict.loc[u, t] = 0
st = []
for t in TR:
    s1, sn, c1, cn = shares(ALL, good, t); row = dict(trait_id=t, label=info[t]["label"], n_games=s1 + c1, n_tagged=sn + cn, n_success=s1, of_success=sn, n_comparison=c1, of_comparison=cn, share_success=pct(s1, sn), share_comparison=pct(c1, cn))
    row["gap"] = round(s1 / sn - c1 / cn, 3)
    for nm, mk, ok, X in (("gap_2024_chart_games", old, good, M), ("gap_newer_games", ~old, good, M), ("gap_without_flagged_games", clean, good, M), ("gap_bar_5k", ALL, g.ccu_median_window >= 5000, M), ("gap_bar_20k", ALL, g.ccu_median_window >= 20000, M), ("gap_dropping_low_confidence_yes", ALL, good, strict)):
        a, b, c, d = shares(mk, ok, t, X); row[nm] = round(a / b - c / d, 3)
    alt = [row[x] for x in row if x.startswith("gap_")]; row["same_sign_in_all_checks"] = all(x > 0 for x in alt) if row["gap"] > 0 else all(x < 0 for x in alt); st.append(row)
S = pd.DataFrame(st); S.sort_values("gap", ascending=False).to_csv(D + "trait_stats.csv", index=False)
# noise yardstick: shuffle the success labels and see how big gaps get by luck
random.seed(6); lab = list(good); big, mx = [], []
for _ in range(2000):
    random.shuffle(lab); p = pd.Series(lab, g.index); gp = (M[p].mean() - M[~p].mean()).abs(); big.append(int((gp >= .20).sum())); mx.append(gp.max())
pd.DataFrame(TRAITS).merge(S[["trait_id", "n_games", "n_tagged", "share_success", "share_comparison"]]).to_csv(D + "traits.csv", index=False)
P, E = [], []
for a, b in itertools.combinations(TR, 2):
    x = M[[a, b]].dropna(); ok = good[x.index]; na, nb, both, n = int(x[a].sum()), int(x[b].sum()), int((x[a] * x[b]).sum()), len(x)
    q = na * nb * (n - na) * (n - nb); phi = (n * both - na * nb) / math.sqrt(q) if q else 0; m = (x[a] * x[b]) == 1
    P.append(dict(a=a, b=b, n_both=both, n_a=na, n_b=nb, n=n, jaccard=round(both / (na + nb - both), 3) if na + nb else 0, phi=round(phi, 3), lift=round(both * n / (na * nb), 2) if na * nb else 0, n_success_with_both=int((m & ok).sum()), success_rate_with_both=pct(int((m & ok).sum()), both)))
    if both >= MIN_PAIR and phi >= MIN_PHI:
        E.append(dict(source=a, target=b, type="co_occurrence", weight=round(phi, 3), sign="+", directed=False, evidence=f"Together in {both} of {n} games ({na} have the first, {nb} the second); Jaccard {both/(na+nb-both):.2f}; {int((m & ok).sum())} of those {both} are successful. Computed by scripts/analyze.py", confidence="medium" if n >= 60 and both >= 12 else "low"))
P = pd.DataFrame(P).sort_values("phi", ascending=False); P.to_csv(D + "trait_pairs.csv", index=False)
# clusters read off the co-occurrence edges; a game belongs if it has at least three quarters of the cluster's traits
CL = {"collection_economy": ["persistent_power", "collection_chase", "random_rewards", "item_variants", "trading", "long_endgame", "limited_items"], "idle_plot": ["idle_income", "offline_progress", "rebirth", "number_growth", "one_input_core", "small_server"],
      "scare_run": ["fail_restart_run", "horror_tension", "chase_threat", "coop_need", "clip_moments"], "skill_arena": ["pvp", "skill_mastery", "short_rounds", "friend_group_play", "cosmetic_led", "borrowed_ip"], "social_stage": ["open_roleplay", "creative_expression", "show_off"]}
cluster_of = {t: c for c, ts in CL.items() for t in ts}; clusters = {}
for c, ts in CL.items():
    m = M[ts].sum(axis=1) >= math.ceil(.75 * len(ts)); clusters[c] = dict(traits=ts, needs=math.ceil(.75 * len(ts)), games=int(m.sum()), successful=int((m & good).sum()), successful_games=g.game[m & good].tolist(), comparison_games=g.game[m & ~good].tolist())
Q = P.merge(S[["trait_id", "gap"]], left_on="a", right_on="trait_id").merge(S[["trait_id", "gap"]], left_on="b", right_on="trait_id", suffixes=("_a", "_b"))
Q["expected"] = (Q.n_a * Q.n_b / Q.n).round(1); Q = Q[(Q.gap_a > 0) & (Q.gap_b > 0) & (Q.n_a >= 8) & (Q.n_b >= 8) & (Q.expected >= 3)]
Q["shortfall"] = Q.expected - Q.n_both; rare = Q[Q.shortfall > 1].sort_values("shortfall", ascending=False)[["a", "b", "n_both", "expected", "n_success_with_both"]].head(25)
rare.to_csv(D + "underused_pairs.csv", index=False)
wt = {"low": .3, "medium": .6, "high": .9}
for l in MECH.strip().splitlines():
    a, b, sign, c, ev = l.split("|"); E.append(dict(source=a, target=b, type="mechanism", weight=wt[c], sign=sign, directed=True, evidence=ev, confidence=c))
nodes = []
for r in st: nodes.append(dict(id=r["trait_id"], label=r["label"], category=info[r["trait_id"]]["category"], kind="trait", cluster=cluster_of.get(r["trait_id"]), definition=info[r["trait_id"]]["definition"], yes_test=info[r["trait_id"]]["yes_test"], **{k: r[k] for k in ("n_games", "n_tagged", "n_success", "of_success", "n_comparison", "of_comparison", "share_success", "share_comparison", "gap", "same_sign_in_all_checks")}))
for l in OUTCOMES.strip().splitlines():
    i, lb, df = l.split("|"); nodes.append(dict(id=i, label=lb, category="outcome", kind="outcome", cluster=None, definition=df, yes_test=None, **{k: None for k in ("n_games", "n_tagged", "n_success", "of_success", "n_comparison", "of_comparison", "share_success", "share_comparison", "gap", "same_sign_in_all_checks")}))
ids = {n["id"] for n in nodes}; assert len(ids) == len(nodes) and all(e["source"] in ids and e["target"] in ids and e["source"] != e["target"] for e in E)
keys = [(e["source"], e["target"], e["type"]) for e in E]; assert len(keys) == len(set(keys)), "duplicate edges"
meta = dict(title="Roblox success trait graph", snapshot="2026-12-24", sample=len(g), successful=int(good.sum()), comparison=int((~good).sum()), success_rule=f"Median daily average concurrent players of at least {BAR:,} between 2026-10-06 and 2026-12-23", co_occurrence_rule=f"both traits in at least {MIN_PAIR} games and phi >= {MIN_PHI}; weight = phi", mechanism_rule="hand-written claims; weight encodes confidence (low 0.3, medium 0.6, high 0.9), not effect size; sign '-' = works against, '0' = no direct effect", caution="Correlation in a small, non-random sample. Not evidence that adding a trait causes success.")
json.dump(dict(meta=meta, nodes=nodes, edges=E), open(D + "trait_graph.json", "w"), indent=1, ensure_ascii=False, allow_nan=False)
g.reset_index().to_csv(D + "games.csv", index=False)
# cohorts
c = pd.read_csv(D + "cohort_2024_chart.csv"); k = c[c.ccu_mean_28d.notna()].copy(); k["ratio"] = k.ccu_mean_28d / k.ccu_2024_10; k["age"] = (pd.Timestamp("2024-10-25") - pd.to_datetime(k.created_date)).dt.days / 365.25
def kept(x): return dict(n=len(x), median_ratio=round(x.ratio.median(), 2), kept_half=int((x.ratio >= .5).sum()), grew=int((x.ratio >= 1).sum()), lost_90pct=int((x.ratio <= .1).sum()))
n = pd.read_csv(D + "cohort_new_games.csv"); m = n[n.ccu_mean_dec17_23.notna()].copy(); m["ratio"] = m.ccu_mean_dec17_23 / m.ccu_nov18
kw = pd.read_csv(D + "keyword_crosscheck.csv"); kw["share_10k"] = (kw.n_10k_plus / kw.of_10k_plus).round(3); kw["share_small"] = (kw.n_300_to_9999 / kw.of_300_to_9999).round(3); kw["gap"] = (kw.share_10k - kw.share_small).round(3); kw.sort_values("gap", ascending=False).to_csv(D + "keyword_crosscheck.csv", index=False)
num = g.assign(fav_per_1k=g.favorites / g.visits * 1000, age_days=(pd.Timestamp("2026-12-24") - pd.to_datetime(g.created_date)).dt.days)
res = dict(meta=meta, groups=g.groupby(["stratum", "group"]).size().unstack(fill_value=0).to_dict("index"), comparison_types=g[~good].comparison_type.value_counts().to_dict(),
 medians={c: {k: float(v) for k, v in num.groupby("group")[c].median().round(3).items()} for c in ("like_ratio", "visits", "session_minutes_implied", "fav_per_1k", "age_days", "max_players")},
 billion_visits_but_below_bar=g[(g.visits >= 1e9) & ~good].game.tolist(), n_billion_visits=int((g.visits >= 1e9).sum()), traits_per_game={k: float(v) for k, v in M.sum(axis=1).groupby(g.group).median().items()},
 noise=dict(avg_traits_with_gap_20pts_by_luck=round(sum(big) / 2000, 1), p95_count=sorted(big)[1900], observed=int((S.gap.abs() >= .2).sum()), median_largest_gap_by_luck=round(sorted(mx)[1000], 2), p95_largest=round(sorted(mx)[1900], 2), observed_largest=float(S.gap.abs().max())),
 cohort_2024=dict(listed=len(c), matched=len(k), all=kept(k), top50=kept(k[k.rank_2024 <= 50]), under_1y=kept(k[k.age < 1]), y1_to_3=kept(k[(k.age >= 1) & (k.age < 3)]), over_3y=kept(k[k.age >= 3])),
 new_games=dict(listed=len(n), tracked=len(m), all=dict(median_ratio=round(m.ratio.median(), 2), kept_half=int((m.ratio >= .5).sum()), grew=int((m.ratio >= 1).sum()), lost_90pct=int((m.ratio <= .1).sum()), now_10k=int((m.ccu_mean_dec17_23 >= 1e4).sum()), was_10k=int((m.ccu_nov18 >= 1e4).sum())), top20=dict(median_ratio=round(m.nlargest(20, "ccu_nov18").ratio.median(), 2), kept_half=int((m.nlargest(20, "ccu_nov18").ratio >= .5).sum()))),
 top_earning=dict(successful=int(g[good].top_earning_rank_2026_11_25.notna().sum()), comparison=int(g[~good].top_earning_rank_2026_11_25.notna().sum()), top100_success=int((g[good].top_earning_rank_2026_11_25 <= 100).sum()), top100_comparison=int((g[~good].top_earning_rank_2026_11_25 <= 100).sum())),
 clusters=clusters, confidence=gt.groupby(["value", "confidence"]).size().rename("n").reset_index().astype(str).values.tolist(), completeness={c: int(g[c].notna().sum()) for c in g.columns}, edges=dict(pd.Series([e["type"] for e in E]).value_counts().items()))
json.dump(res, open(D + "results.json", "w"), indent=1, default=lambda x: x.item() if hasattr(x, "item") else str(x))
if __name__ == "__main__":
    print(json.dumps(res, indent=0, default=str)[:9000])
