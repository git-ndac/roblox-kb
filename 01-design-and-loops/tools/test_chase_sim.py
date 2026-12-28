#!/usr/bin/env python3
"""Tests for chase_sim.py. Run: python3 test_chase_sim.py"""
import contextlib
import copy
import io
import json
import math
import os
import random
import tempfile
import unittest

import chase_sim as sim

EXAMPLE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "examples", "storm-chasing.json")


def load():
    with open(EXAMPLE, encoding="utf-8") as fh:
        return json.load(fh)


def run(cfg, *args):
    with tempfile.TemporaryDirectory() as folder:
        path = os.path.join(folder, "c.json")
        with open(path, "w", encoding="utf-8") as fh:
            json.dump(cfg, fh)
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = sim.main([path, "--players", "150", *args])
        return code, out.getvalue(), err.getvalue()


class Intercept(unittest.TestCase):
    def test_still_target(self):
        self.assertAlmostEqual(sim.intercept_time(0, 0, 500, 0, 0, 0, 50, 100), 8)

    def test_target_running_away_and_coming_closer(self):
        self.assertAlmostEqual(sim.intercept_time(0, 0, 500, 0, 10, 0, 50, 100), 10)
        self.assertAlmostEqual(sim.intercept_time(0, 0, 500, 0, -10, 0, 50, 100), 400 / 60)

    def test_already_in_reach(self):
        self.assertEqual(sim.intercept_time(0, 0, 50, 0, 5, 5, 50, 100), 0)

    def test_random_cases_really_meet(self):
        rng = random.Random(3)
        for _ in range(2000):
            hx, hz = rng.uniform(-3000, 3000), rng.uniform(-3000, 3000)
            angle, v = rng.uniform(0, 7), rng.uniform(0, 40)
            vx, vz = v * math.cos(angle), v * math.sin(angle)
            t = sim.intercept_time(0, 0, hx, hz, vx, vz, 60, 150)
            if t > 0:
                self.assertAlmostEqual(math.hypot(hx + vx * t, hz + vz * t), 150 + 60 * t, places=4)


class HazardMovement(unittest.TestCase):
    def test_ends_at_map_edge(self):
        kind = {"speed": 10, "life": 1000}
        self.assertAlmostEqual(sim.Hazard(kind, 900, 500, 0.0, 5, 1000).ends, 15)


class Behaviour(unittest.TestCase):
    def test_same_seed_same_result(self):
        self.assertEqual(sim.evaluate(load(), 30, 7, 1, 240)[0], sim.evaluate(load(), 30, 7, 1, 240)[0])

    def test_more_danger_catches_more_players(self):
        risky = load()
        risky["truck"]["risk"] = 3
        self.assertGreater(
            sim.evaluate(risky, 60, 1, 1, 240)[0]["caught_share"], sim.evaluate(load(), 60, 1, 1, 240)[0]["caught_share"]
        )

    def test_higher_prices_take_longer(self):
        dear = load()
        for item in dear["upgrades"]:
            item["price"] *= 2
        a, b = sim.evaluate(load(), 60, 1, 1, 240)[0], sim.evaluate(dear, 60, 1, 1, 240)[0]
        self.assertGreater(b["all_upgrades_min"], a["all_upgrades_min"] * 1.5)

    def test_no_danger_means_nobody_is_caught(self):
        cfg = load()
        cfg["truck"]["risk"] = 1e-12
        cfg["upgrades"] = []
        plays = sim.play(cfg, random.Random(1), 1.0, 1, 30)
        self.assertEqual(plays["caught"], 0)
        self.assertGreater(plays["runs"], 5)

    def test_crew_bonus_of_zero_pays_solo_the_same(self):
        cfg = load()
        cfg["crew"]["bonus_per_extra_seat"] = 0
        self.assertAlmostEqual(sim.evaluate(cfg, 40, 1, 1, 240)[0]["solo_vs_crew_pay"], 1.0)


class CommandLine(unittest.TestCase):
    def test_example_meets_its_targets_solo_and_as_a_crew(self):
        for crew in ("1", "4"):
            code, out, err = run(load(), "--crew", crew)
            self.assertEqual(code, 0, out + err)

    def test_missed_target_exits_1(self):
        cfg = load()
        cfg["targets"]["first_purchase_s"] = {"max": 5}
        code, out, _ = run(cfg)
        self.assertEqual(code, 1)
        self.assertIn("MISS", out)

    def test_bad_input_exits_2_with_a_reason(self):
        cases = []
        for change in (
            lambda c: c["truck"].update(speed=30),
            lambda c: c["truck"].update(capacity=0),
            lambda c: c["truck"].update(speed="fast"),
            lambda c: c["map"]["bank_points"].append([9000, 0]),
            lambda c: c.pop("times"),
            lambda c: c["targets"].update(first_purchse_s={"max": 5}),
            lambda c: c["upgrades"][0].update(sped=2),
            lambda c: [h.update(level=2) for h in c["hazards"]["types"]],
        ):
            cfg = copy.deepcopy(load())
            change(cfg)
            cases.append(cfg)
        for cfg in cases:
            code, _, err = run(cfg)
            self.assertEqual(code, 2)
            self.assertIn("Cannot run:", err)

    def test_sweep(self):
        code, out, _ = run(load(), "--sweep", "truck.speed=80,120")
        self.assertEqual(code, 0)
        self.assertIn("cycle_s", out)
        self.assertEqual(run(load(), "--sweep", "truck.sped=80")[0], 2)


if __name__ == "__main__":
    unittest.main()
