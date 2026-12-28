#!/usr/bin/env python3
"""Pacing check for "travel to a moving hazard, gather, bank before it gets you".

Plays many simulated sessions from one JSON file of numbers and reports when
things happen: first contact, first purchase, cycle time, how often players are
caught, when upgrades run out. Exits 1 if a target in the file is missed.

    python3 chase_sim.py ../examples/storm-chasing.json
    python3 chase_sim.py ../examples/storm-chasing.json --sweep truck.speed=70,90,110
    python3 chase_sim.py ../examples/storm-chasing.json --crew 4

Python 3.9+, no packages. Distances are studs, times are seconds.

What it does not know: whether driving is fun, terrain, traffic, lag, other
players, or how real people decide. Simulated players never idle or get lost,
so read times as lower bounds. It compares numbers; it does not prove a design.
"""
import argparse
import copy
import json
import math
import random
import statistics
import sys

STYLES = {"cautious": 0.5, "normal": 0.75, "greedy": 1.0}  # leaves at this share of a full load
SLOWEST_DRIVER = 0.75  # simulated players average between this and 1.0 of top speed
METRICS = (
    "first_contact_s", "first_purchase_s", "cycle_s", "drive_out_s", "drive_out_share", "caught_share",
    "longest_purchase_gap_first_15min_s", "all_upgrades_min", "stay_to_full_vs_leave_at_75pc", "solo_vs_crew_pay",
)
GAINS = ("speed", "capacity", "data_rate", "risk")


class ConfigError(Exception):
    pass


def positive(value, name):
    if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value) or value <= 0:
        raise ConfigError(f"{name} must be a number above 0, got {value!r}")


def validate(cfg):
    try:
        positive(cfg["map"]["size"], "map.size")
        if cfg["map"]["route_factor"] < 1:
            raise ConfigError("map.route_factor must be 1 or more (roads are never shorter than a straight line)")
        if not cfg["map"]["bank_points"]:
            raise ConfigError("map.bank_points needs at least one [x, z] point")
        if any(not 0 <= axis <= cfg["map"]["size"] for point in cfg["map"]["bank_points"] for axis in point):
            raise ConfigError("every map.bank_points entry must be inside the map")
        for key in GAINS:
            positive(cfg["truck"][key], f"truck.{key}")
        for key in ("choose_storm", "bank", "shop", "respawn"):
            positive(cfg["times"][key], f"times.{key}")
        for key in ("active_at_once", "respawn_after", "first_distance"):
            positive(cfg["hazards"][key], f"hazards.{key}")
        for h in cfg["hazards"]["types"]:
            for key in ("level", "weight", "speed", "life", "band", "value", "risk_per_s"):
                positive(h[key], f"hazard {h['id']}.{key}")
            if h["risk_growth_per_s"] < 0:
                raise ConfigError(f"hazard {h['id']}.risk_growth_per_s cannot be negative")
            if h["speed"] >= SLOWEST_DRIVER * cfg["truck"]["speed"] / cfg["map"]["route_factor"]:
                raise ConfigError(f"hazard {h['id']} outruns a slow driver in the starting truck; raise truck.speed or lower it")
        if not any(h["level"] == 1 for h in cfg["hazards"]["types"]):
            raise ConfigError("at least one hazard must be level 1, or new players have nothing to chase")
        for u in cfg["upgrades"]:
            positive(u["price"], f"upgrade {u['id']}.price")
            unknown = set(u) - {"id", "price", "level", *GAINS}
            if unknown:
                raise ConfigError(f"upgrade {u['id']} has unknown keys: {sorted(unknown)}")
        for name, band in cfg["targets"].items():
            if name not in METRICS:
                raise ConfigError(f"unknown target {name}; known targets are {', '.join(METRICS)}")
            if not band or set(band) - {"min", "max"}:
                raise ConfigError(f"target {name} needs min and/or max only")
        positive(cfg["crew"]["max"], "crew.max")
        if cfg["crew"]["bonus_per_extra_seat"] < 0:
            raise ConfigError("crew.bonus_per_extra_seat cannot be negative")
    except KeyError as err:
        raise ConfigError(f"missing key {err}") from None


def intercept_time(px, pz, hx, hz, vx, vz, speed, reach):
    """Seconds until something at (px, pz) can be within `reach` of a moving hazard.

    Solves |hazard(t) - start| = reach + speed * t. Assumes speed > hazard speed,
    which validate() enforces, so an answer always exists.
    """
    dx, dz = hx - px, hz - pz
    if math.hypot(dx, dz) <= reach:
        return 0.0
    a = vx * vx + vz * vz - speed * speed
    b = 2 * (dx * vx + dz * vz - reach * speed)
    c = dx * dx + dz * dz - reach * reach
    root = math.sqrt(b * b - 4 * a * c)
    return max(t for t in ((-b - root) / (2 * a), (-b + root) / (2 * a)))


class Hazard:
    def __init__(self, kind, x, z, angle, born, size):
        self.kind, self.x, self.z, self.born = kind, x, z, born
        self.vx, self.vz = kind["speed"] * math.cos(angle), kind["speed"] * math.sin(angle)
        self.ends = born + min(kind["life"], self._time_to_edge(size))

    def _time_to_edge(self, size):
        times = []
        for pos, vel in ((self.x, self.vx), (self.z, self.vz)):
            if vel > 1e-9:
                times.append((size - pos) / vel)
            elif vel < -1e-9:
                times.append(-pos / vel)
        return max(0.0, min(times))

    def at(self, t):
        return self.x + self.vx * (t - self.born), self.z + self.vz * (t - self.born)


def spawn(cfg, rng, now):
    kinds = cfg["hazards"]["types"]
    kind = rng.choices(kinds, [k["weight"] for k in kinds])[0]
    size = cfg["map"]["size"]
    x, z = rng.uniform(0.1, 0.9) * size, rng.uniform(0.1, 0.9) * size
    to_centre = math.atan2(size / 2 - z, size / 2 - x)
    return Hazard(kind, x, z, to_centre + rng.uniform(-1.2, 1.2), now, size)


def play(cfg, rng, leave_at, crew, minutes):
    """One simulated player. Returns a dict of measurements."""
    size, banks, times = cfg["map"]["size"], cfg["map"]["bank_points"], cfg["times"]
    truck = dict(cfg["truck"])
    level, queue = 1, sorted(cfg["upgrades"], key=lambda u: u["price"])
    crew_bonus = 1 + cfg["crew"]["bonus_per_extra_seat"] * (crew - 1)
    driving = rng.uniform(SLOWEST_DRIVER, 1.0)
    end = minutes * 60
    t, money, earned = 0.0, 0.0, 0.0
    x, z = banks[0]
    out = {"purchases": [], "cycles": [], "drives": [], "caught": 0, "runs": 0, "waiting": 0.0, "first_contact": None}

    first = min((k for k in cfg["hazards"]["types"] if k["level"] == 1), key=lambda k: k["value"])
    angle = rng.uniform(0, 2 * math.pi)
    fx = min(max(x + cfg["hazards"]["first_distance"] * math.cos(angle), 0), size)
    fz = min(max(z + cfg["hazards"]["first_distance"] * math.sin(angle), 0), size)
    active = [Hazard(first, fx, fz, angle + math.pi / 2, 0.0, size)]
    active += [spawn(cfg, rng, 0.0) for _ in range(int(cfg["hazards"]["active_at_once"]) - 1)]

    while t < end and (queue or t < 900):
        started = t
        t += times["choose_storm"]
        speed = truck["speed"] * driving / cfg["map"]["route_factor"]
        active = [h if h.ends > t else spawn(cfg, rng, max(t, h.ends + cfg["hazards"]["respawn_after"])) for h in active]
        best = None
        for h in active:
            if h.kind["level"] > level or h.born > t:
                continue
            hx, hz = h.at(t)
            drive = intercept_time(x, z, hx, hz, h.vx, h.vz, speed, h.kind["band"])
            stay = min(h.ends - t - drive, leave_at * truck["capacity"] / (truck["data_rate"] * crew_bonus))
            if stay < 5:
                continue
            rate = stay * h.kind["value"] / (drive * 2 + stay)  # assumes a similar drive back
            if best is None or rate > best[0]:
                best = (rate, h, drive)
        if best is None:
            t += 5
            out["waiting"] += t - started
            continue

        _, h, drive = best
        t += drive
        out["drives"].append(drive)
        out["runs"] += 1
        if out["first_contact"] is None:
            out["first_contact"] = t
        # Gather in one-second steps; danger rises the longer you stay.
        load, stayed, caught = 0.0, 0, False
        while load < leave_at * truck["capacity"] and t < h.ends:
            t += 1
            stayed += 1
            load = min(truck["capacity"], load + truck["data_rate"] * crew_bonus)
            danger = h.kind["risk_per_s"] * (1 + h.kind["risk_growth_per_s"] * stayed) * truck["risk"]
            if rng.random() < danger:
                caught = True
                break
        if caught:
            out["caught"] += 1
            t += times["respawn"]
            x, z = banks[0]
        else:
            hx, hz = h.at(t)
            x, z = min(banks, key=lambda b: math.dist(b, (hx, hz)))
            t += math.dist((x, z), (hx, hz)) / speed + times["bank"]
            money += load * h.kind["value"]
            earned += load * h.kind["value"]
            while queue and money >= queue[0]["price"]:
                item = queue.pop(0)
                money -= item["price"]
                t += times["shop"]
                out["purchases"].append(t)
                level = max(level, item.get("level", 1))
                for key in GAINS:
                    truck[key] *= item.get(key, 1)
        out["cycles"].append(t - started)
    out.update(earned_per_min=earned / (t / 60), finished=t / 60 if not queue else None)
    return out


def measure(cfg, players, seed, crew, minutes):
    runs = {
        style: [play(cfg, random.Random(f"{seed}/{style}/{i}"), share, crew, minutes) for i in range(players)]
        for style, share in STYLES.items()
    }
    normal = runs["normal"]
    med = statistics.median

    def longest_gap(r):
        # Includes the wait still in progress at 15 minutes, at its full length.
        stops = [0.0] + r["purchases"]
        gaps = [b - a for a, b in zip(stops, stops[1:]) if a < 900]
        return math.inf if stops[-1] < 900 and r["finished"] is None else max(gaps, default=0.0)

    result = {
        "first_contact_s": med(r["first_contact"] or math.inf for r in normal),
        "first_purchase_s": med(r["purchases"][0] if r["purchases"] else math.inf for r in normal),
        "cycle_s": med(c for r in normal for c in r["cycles"]),
        "drive_out_s": med(d for r in normal for d in r["drives"]),
        "drive_out_share": med(sum(r["drives"]) / sum(r["cycles"]) for r in normal if r["cycles"]),
        "caught_share": sum(r["caught"] for r in normal) / max(1, sum(r["runs"] for r in normal)),
        "longest_purchase_gap_first_15min_s": med(longest_gap(r) for r in normal),
        "all_upgrades_min": med(r["finished"] or math.inf for r in normal),
        "stay_to_full_vs_leave_at_75pc": med(r["earned_per_min"] for r in runs["greedy"]) / med(r["earned_per_min"] for r in normal),
    }
    return result, runs


def evaluate(cfg, players, seed, crew, minutes):
    result, runs = measure(cfg, players, seed, crew, minutes)
    if crew == 1 and cfg["crew"]["max"] > 1:
        # Compare the same upgrades and time, so this is pay per minute, not progress.
        flat = copy.deepcopy(cfg)
        flat["upgrades"] = []
        solo = measure(flat, players, seed, 1, 30)[1]["normal"]
        full = measure(flat, players, seed, cfg["crew"]["max"], 30)[1]["normal"]
        result["solo_vs_crew_pay"] = statistics.median(r["earned_per_min"] for r in solo) / statistics.median(
            r["earned_per_min"] for r in full
        )
    return result, runs


def verdicts(result, targets):
    rows = []
    for name, value in result.items():
        band = targets.get(name)
        if band is None:
            rows.append((name, value, "", "no target"))
            continue
        ok = band.get("min", -math.inf) <= value <= band.get("max", math.inf)
        text = " to ".join(str(band[k]) for k in ("min", "max") if k in band)
        if len(band) == 1:
            text = ("at least " if "min" in band else "at most ") + text
        rows.append((name, value, text, "ok" if ok else "MISS"))
    return rows


def set_path(cfg, path, value):
    node = cfg
    *parents, last = path.split(".")
    for key in parents:
        node = node[int(key)] if isinstance(node, list) else node[key]
    if isinstance(node, list):
        last = int(last)
    elif last not in node:
        raise ConfigError(f"no such setting: {path}")
    node[last] = value


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("config")
    parser.add_argument("--players", type=int, default=200, help="simulated players per style (default 200)")
    parser.add_argument("--minutes", type=int, default=240, help="give up after this much play (default 240)")
    parser.add_argument("--crew", type=int, default=1, help="people in the truck (default 1)")
    parser.add_argument("--seed", type=int, default=1)
    parser.add_argument("--sweep", metavar="KEY=V1,V2", help="compare values, e.g. truck.speed=70,90,110")
    args = parser.parse_args(argv)
    try:
        with open(args.config, encoding="utf-8") as fh:
            cfg = json.load(fh)
        validate(cfg)
        if args.players < 1 or args.minutes < 15 or not 1 <= args.crew <= cfg["crew"]["max"]:
            raise ConfigError("need players >= 1, minutes >= 15 and crew between 1 and crew.max")
        if args.sweep:
            path, _, raw = args.sweep.partition("=")
            values = [float(v) for v in raw.split(",")]
            columns = []
            for value in values:
                trial = copy.deepcopy(cfg)
                set_path(trial, path, value)
                validate(trial)
                columns.append(evaluate(trial, args.players, args.seed, args.crew, args.minutes)[0])
            print(f"{path:<38}" + "".join(f"{v:>10g}" for v in values))
            for name in columns[0]:
                marks = [verdicts({name: c[name]}, cfg["targets"])[0][3] == "MISS" for c in columns]
                print(f"{name:<38}" + "".join(f"{c[name]:>9.2f}{'*' if m else ' '}" for c, m in zip(columns, marks)))
            print("* misses its target")
            return 0
        result, runs = evaluate(cfg, args.players, args.seed, args.crew, args.minutes)
    except (OSError, ValueError, KeyError, IndexError, TypeError, ConfigError) as err:
        print(f"Cannot run: {err}", file=sys.stderr)
        return 2

    print(f"{args.players} simulated players per style, crew of {args.crew}, seed {args.seed}\n")
    rows = verdicts(result, cfg["targets"])
    for name, value, band, verdict in rows:
        print(f"{name:<38}{value:>9.2f}  {band:<16} {verdict}")
    print("\nstyle      leaves at   pay/min   caught   all upgrades (min)")
    for style, plays in runs.items():
        caught = sum(r["caught"] for r in plays) / max(1, sum(r["runs"] for r in plays))
        done = statistics.median(r["finished"] or math.inf for r in plays)
        pay = statistics.median(r["earned_per_min"] for r in plays)
        print(f"{style:<10} {STYLES[style]:>8.0%} {pay:>9.0f} {caught:>8.0%} {done:>12.0f}")
    print("\nMedian time each upgrade is bought (normal style, minutes):")
    for i, item in enumerate(sorted(cfg["upgrades"], key=lambda u: u["price"])):
        when = statistics.median(r["purchases"][i] / 60 if len(r["purchases"]) > i else math.inf for r in runs["normal"])
        print(f"  {item['id']:<18}{item['price']:>8}  {when:>6.1f}")
    return 1 if any(row[3] == "MISS" for row in rows) else 0


if __name__ == "__main__":
    sys.exit(main())
