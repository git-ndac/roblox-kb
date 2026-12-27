"""Release-strategy counts from a clone of github.com/Sirrseals03/roblox-trend-tracker.
Usage: python3 -I analyze_releases.py <path to clone>. Needs pandas. The tracker only sees games that reached about 300 players at once."""
import sys, glob, pandas as pd
R = sys.argv[1] + "/data/"
g = pd.read_csv(R + "games.csv"); g = g[g.universe_id > 0].copy()
g["created"] = pd.to_datetime(g.created, errors="coerce", utc=True, format="ISO8601").dt.tz_localize(None)
r = pd.concat(pd.read_csv(f, usecols=["date", "universe_id", "samples", "avg_ccu", "visits_end"]) for f in glob.glob(R + "rollups/*/*/*.csv"))
r["date"] = pd.to_datetime(r.date); r = r[r.date <= "2026-12-23"].merge(g[["universe_id", "created"]])
r["age"] = (r.date - r.created).dt.days
print("days", r.date.min().date(), r.date.max().date(), "games", r.universe_id.nunique())
pct = lambda a, b: f"{a} of {b} ({100*a/b:.0f}%)" if b else "0 of 0"
now = r[r.date > "2026-12-16"].groupby("universe_id").avg_ccu.mean()

print("\nA. Young games: first tracked week against later weeks")
first = r.groupby("universe_id").agg(d0=("date", "min"), v0=("visits_end", "first"), age0=("age", "min"))
y = first[(first.age0.between(0, 30)) & (first.d0 > "2026-10-08") & (first.d0 <= "2026-11-18")]   # 5+ weeks follow-up; skips tracker start-up days
q = r[r.universe_id.isin(y.index)].merge(y[["d0"]], left_on="universe_id", right_index=True); q["wk"] = (q.date - q.d0).dt.days // 7
w = q[q.wk < 5].pivot_table(index="universe_id", columns="wk", values="avg_ccu", aggfunc="mean").reindex(range(5), axis=1).fillna(0)
w["peak_later"] = w[[1, 2, 3, 4]].max(axis=1); n = len(w)
print("games", n, "| peak week is the first:", pct(int((w[0] >= w.peak_later).sum()), n), "| later week at least 2x first:", pct(int((w.peak_later >= 2*w[0]).sum()), n), "| week 5 at least half of week 1:", pct(int((w[4] >= .5*w[0]).sum()), n))
for lo, hi in ((0, 500), (500, 1000), (1000, 3000), (3000, 1e9)):
    s = w[(w[0] >= lo) & (w[0] < hi)]; print(f"  week-1 average {lo:.0f}-{hi:.0f}:", len(s), "games; reached 3,000+ in weeks 2-5:", pct(int((s.peak_later >= 3000).sum()), len(s)), "; still 1,000+ in week 5:", pct(int((s[4] >= 1000).sum()), len(s)))

print("\nB. Creators")
m = g.merge(now.rename("now"), left_on="universe_id", right_index=True, how="left").fillna({"now": 0})
mx = r.groupby("universe_id").avg_ccu.max(); m["mx"] = m.universe_id.map(mx).fillna(0)
m["key"] = m.creator_type + m.creator_id.astype(str); m = m.sort_values("created"); m["prior"] = m.groupby("key").cumcount()
c = m.groupby("key").agg(games=("now", "size"), top=("now", "max"), tot=("now", "sum"))
print("creators", len(c), "| with 2+ tracked games", pct(int((c.games > 1).sum()), len(c)))
mm = c[(c.games > 1) & (c.tot >= 1000)]; print("multi-game creators with 1,000+ total players now:", len(mm), "| median share held by their biggest game:", round((mm.top/mm.tot).median(), 2))
n26 = m[(m.created >= "2026-01-01") & (m.mx > 0)]
for a, b, l in ((0, 0, "no earlier tracked game"), (1, 2, "1-2 earlier"), (3, 999, "3+ earlier")):
    s = n26[n26.prior.between(a, b)]; print("  2026 games by creators with", l, len(s), "| best day 5,000+:", pct(int((s.mx >= 5000).sum()), len(s)), "| 5,000+ now:", pct(int((s.now >= 5000).sum()), len(s)))
big = m[m.now >= 5000]; print("games at 5,000+ now", len(big), "| only tracked game of that creator:", pct(int((big.key.map(c.games) == 1).sum()), len(big)), "| owned by a personal account:", pct(int((big.creator_type == "User").sum()), len(big)))
