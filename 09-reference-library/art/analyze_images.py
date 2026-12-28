"""Compare measured looks of Roblox icons and lead gallery images across styles, genres, and games that held or faded.

Usage:  python3 -I analyze_images.py <path to a clone of github.com/Sirrseals03/roblox-trend-tracker> [shuffles]
Standard library only. It reads the tracker's own measurements (data/thumbs/index.csv); it does not re-measure images.

Held / faded, fixed before looking at any image measure:
  window   the tracker's daily average players, first to last complete day in data/rollups
  peak     the game's best 7-day mean that ended at least 21 days before the window closes
  now      the mean of the last 7 days (missing days count as 0)
  include  peak of 1,000+
  held     now is at least 50% of peak        faded     now is at most 20% of peak
"""
import csv, glob, random, statistics as st, sys
from collections import Counter, defaultdict
from datetime import date, timedelta
from pathlib import Path

METRICS = ["brightness", "saturation", "colorfulness", "contrast", "busyness", "center_focus", "warm", "dark", "white"]
MIN_GROUP = 15
# Icons that showed a white hourglass countdown over the art. Found with a rough image match, then confirmed by eye
# (28 Dec 2026, tracker commit 4366c3b). There may be a few more. They measure the overlay, not the art.
HOURGLASS = set("""
5750914919 6726637224 6764180126 7436755782 7709344486 8834587397 9091133975 9491545867 9641502068
9867225552 9998576154 10199301628 10232049171 10419211403 10770433673 10771514327 10771586944 10772129687
10773435967 10775647403 10775691788 10776973448 10777546554 10777560701 10778616509 10778733030 10779095542
10781798986 10782193854 10786371548 994732206 10775250107 10772775125 9631240553 10776734644 10772137321
7750955984 10775482166 10769464063 10774759040 10775784518 10767709580 10416475193 10766620257 10774333764
10774224502 10777305926 10770466814 10778706496 10774582158 10779781467 2782489944 10779902594 10775685374
""".split())


def rows(path):
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def ranks(v):
    order = sorted(range(len(v)), key=v.__getitem__)
    out, i = [0.0] * len(v), 0
    while i < len(v):
        j = i
        while j + 1 < len(v) and v[order[j + 1]] == v[order[i]]:
            j += 1
        for k in range(i, j + 1):
            out[order[k]] = (i + j) / 2
        i = j + 1
    return out


def spread(r, labels):
    """Between-group share of rank variance (0 = groups identical, 1 = fully separated)."""
    tot, n = defaultdict(float), Counter(labels)
    for x, l in zip(r, labels):
        tot[l] += x
    mean = (len(r) - 1) / 2
    ss = sum((x - mean) ** 2 for x in r) or 1
    return sum(n[l] * (tot[l] / n[l] - mean) ** 2 for l in n) / ss


def shuffle_p(values, labels, reps, rng, strata=None):
    """Share of label shuffles with a spread at least as large as the real one."""
    r, labels = ranks(values), list(labels)
    real, hits = spread(r, labels), 0
    blocks = defaultdict(list)
    for i, s in enumerate(strata or [0] * len(labels)):
        blocks[s].append(i)
    for _ in range(reps):
        new = labels[:]
        for idx in blocks.values():
            pick = [labels[i] for i in idx]
            rng.shuffle(pick)
            for i, l in zip(idx, pick):
                new[i] = l
        hits += spread(r, new) >= real - 1e-12
    return real, (hits + 1) / (reps + 1)


def holm(ps):
    """Holm-adjusted p values: allows for having run many tests at once."""
    order, out, worst = sorted(range(len(ps)), key=ps.__getitem__), [0] * len(ps), 0
    for k, i in enumerate(order):
        worst = max(worst, min(1, ps[i] * (len(ps) - k)))
        out[i] = worst
    return out


def outcomes(root):
    daily = defaultdict(dict)
    for f in glob.glob(f"{root}/data/rollups/*/*/*.csv"):
        for r in rows(f):
            daily[r["universe_id"]][r["date"]] = float(r["avg_ccu"] or 0)
    days = sorted({d for v in daily.values() for d in v})
    d0, d1 = date.fromisoformat(days[0]), date.fromisoformat(days[-1])
    allday = [(d0 + timedelta(i)).isoformat() for i in range((d1 - d0).days + 1)]
    res = {}
    for u, v in daily.items():
        s = [v.get(d, 0) for d in allday]
        peak = max(sum(s[i:i + 7]) / 7 for i in range(len(s) - 21 - 7 + 1))
        now = sum(s[-7:]) / 7
        res[u] = (peak, now, now / peak if peak else 0)
    return res, days[0], days[-1]


def main():
    root, reps = Path(sys.argv[1]), int(sys.argv[2]) if len(sys.argv) > 2 else 2000
    rng = random.Random(27)
    games = {r["universe_id"]: r for r in rows(root / "data/games.csv")}
    style = {r["universe_id"]: r["art_style"] for r in rows(root / "data/styles.csv")}
    idx = {(r["universe_id"], r["kind"]): r for r in rows(root / "data/thumbs/index.csv") if r["idx"] == "0" and r["brightness"]}
    out, a, b = outcomes(root)
    print(f"window {a} to {b} | measured icons {sum(k[1]=='icon' for k in idx)} | measured lead images {sum(k[1]=='media' for k in idx)} | shuffles {reps}")
    icons = [u for u, k in idx if k == "icon"]
    big = [u for u in icons if out.get(u, (0, 0, 0))[1] >= 10000]
    print(f"hourglass icons: at least {sum(u in HOURGLASS for u in icons)} of {len(icons)}; among games averaging 10,000+ now: "
          f"{sum(u in HOURGLASS for u in big)} of {len(big)} (left out of every icon comparison below)")
    for u in HOURGLASS:
        idx.pop((u, "icon"), None)
    label = {}
    for u, (peak, now, ratio) in out.items():
        if peak >= 1000:
            label[u] = "held" if ratio >= .5 else "faded" if ratio <= .2 else "between"
    print("\nall tracked games with peak 1,000+:", dict(Counter(label.values())))
    print("of those, games with images    :", dict(Counter(label[u] for u, k in idx if k == "media" and u in label)))

    def compare(title, getter, strata=None, keep=None):
        tests = []
        for kind in ("icon", "media"):
            ids = [u for (u, k) in idx if k == kind and getter(u)]
            n = Counter(getter(u) for u in ids)
            ids = [u for u in ids if (n[getter(u)] >= MIN_GROUP and (keep is None or getter(u) in keep))]
            lab = [getter(u) for u in ids]
            for m in METRICS:
                val = [float(idx[(u, kind)][m]) for u in ids]
                e, p = shuffle_p(val, lab, reps, rng, [strata(u) for u in ids] if strata else None)
                med = {g: st.median(v for v, l in zip(val, lab) if l == g) for g in sorted(set(lab))}
                tests.append([kind, m, e, p, med, Counter(lab)])
        adj = holm([t[3] for t in tests])
        print(f"\n== {title}")
        shown = None
        for t, q in zip(tests, adj):
            if t[0] != shown:
                shown = t[0]
                print(f"-- {'icons' if shown == 'icon' else 'lead gallery images'}; group sizes:", dict(t[5].most_common()))
            print(f"{t[1]:13} separation {t[2]:.3f}  p {t[3]:.4f}  adjusted {q:.3f} {'unlikely to be chance' if q < .05 else 'no clear difference'} |",
                  "  ".join(f"{g} {v:.2f}" for g, v in t[4].items()))

    compare("Art style (labels were given by an AI looking at these same images)", lambda u: style.get(u))
    compare("Genre (Roblox genre_l1)", lambda u: games.get(u, {}).get("genre_l1"))
    compare("Held against faded, plain shuffle", label.get, keep={"held", "faded"})
    compare("Held against faded, shuffled only within the same genre", label.get, strata=lambda u: games.get(u, {}).get("genre_l1", ""), keep={"held", "faded"})


if __name__ == "__main__":
    main()
