"""Build ../trait-web.html from trait-web.template.html and ../data. Standard library only."""
import csv, json, os
H = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(H, "..", "data") + "/"
graph = json.load(open(D + "trait_graph.json", encoding="utf-8"))
tags = {}
for r in csv.DictReader(open(D + "game_traits.csv", encoding="utf-8")):
    if r["value"] and float(r["value"]) == 1: tags.setdefault(r["universe_id"], []).append(r["trait_id"])
games = [dict(n=r["game"], k=r["genre"], d=r["created_date"], s=int(r["group"] == "successful"), c=round(float(r["ccu_median_window"])), t=tags.get(r["universe_id"], []))
         for r in csv.DictReader(open(D + "games.csv", encoding="utf-8"))]
keep = ("id", "label", "kind", "cluster", "definition", "n_success", "of_success", "n_comparison", "of_comparison", "gap")
data = dict(nodes=[{k: n[k] for k in keep} for n in graph["nodes"]], edges=[{k: e[k] for k in ("source", "target", "type", "weight", "sign", "evidence", "confidence")} for e in graph["edges"]], games=games)
page = open(os.path.join(H, "trait-web.template.html"), encoding="utf-8").read()
out = page.replace("/*DATA*/", json.dumps(data, ensure_ascii=False).replace("<", "\\u003c"))
open(os.path.join(H, "..", "trait-web.html"), "w", encoding="utf-8").write(out)
print(len(games), "games,", len(out) // 1024, "KB")
