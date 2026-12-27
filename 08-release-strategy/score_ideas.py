"""Scores the ideas in ../game-concepts.md with the weights from the genre guide. Edit a score or weight and rerun: python3 score_ideas.py"""
import csv, os
W = dict(feel=3, variety=3, small_group=3, come_back=2, low_art=2, test_alone=2, clear=2, different=3)
I = {  # 1-5 each, in the order of W. Judgement calls, except that 'different' follows a check of tracked game titles and descriptions.
"Hold Back the Tide": (4,5,5,4,5,5,5,1), "Snowball": (5,4,5,3,4,5,5,3), "Last Ferry": (4,5,5,3,4,4,5,5), "Pack the Truck": (4,4,5,3,4,4,5,2),
"You Are the Bait": (4,4,5,3,4,4,5,5), "You're the Haunting": (3,4,5,3,3,5,5,5), "Drop It Clean": (4,4,4,3,4,5,5,4), "Storm Chasers": (4,4,5,4,2,4,5,2),
"Order Up": (4,4,5,2,4,4,5,4), "High-Rise Wash": (4,3,5,3,4,3,5,1), "Tidy Thief": (3,3,5,3,3,5,5,2), "One-Room Dungeon": (3,4,5,4,3,5,4,3),
"Under the Sofa": (4,3,4,4,3,5,4,4), "Don't Wake the Giant": (4,3,5,3,3,4,5,3), "Human Pinball": (4,3,3,3,5,4,5,5), "Runaway Food Truck": (4,4,4,3,3,3,5,3),
"Living Exhibit": (3,3,4,2,3,3,5,3), "Marble Siege": (3,4,4,3,3,5,4,1), "Rope Team": (4,3,3,2,5,2,5,1),
"Unbury It": (5,3,5,4,4,5,5,1), "Oversized Delivery": (4,4,5,3,4,3,5,3), "Keep the Light": (3,4,5,4,4,4,4,4), "Lost Property": (3,3,5,3,4,5,4,1), "One Swing": (5,4,2,3,5,2,5,1)}
assert all(len(v) == len(W) for v in I.values())
rows = sorted(((round(100 * sum(a * b for a, b in zip(v, W.values())) / (5 * sum(W.values()))), k, v) for k, v in I.items()), reverse=True)
with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "idea-scores.csv"), "w", newline="") as f:
    w = csv.writer(f); w.writerow(["idea", "score_of_100", *W]); [w.writerow([k, s, *v]) for s, k, v in rows]
for s, k, _ in rows: print(s, k)

# How much does the order depend on the weights? Count how often each idea is in the top 6 when every weight is redrawn from 1 to 3.
import random; random.seed(1); top = {k: 0 for k in I}
for _ in range(5000):
    w = [random.uniform(1, 3) for _ in W]
    for k in sorted(I, key=lambda k: -sum(a * b for a, b in zip(I[k], w)))[:6]: top[k] += 1
print("top-6 share with random weights:", {k: f"{n/50:.0f}%" for k, n in sorted(top.items(), key=lambda x: -x[1])[:11]})
