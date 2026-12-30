#!/usr/bin/env python3
"""Deterministic 10,000-session Patina economy simulation (Standard preset evidence)."""
from __future__ import annotations

import json
import random
import statistics
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / ".docs" / "gameplan" / "data"
RUNS = 10_000
SEED = 20261230


def simulate() -> dict:
    antiques = json.loads((DATA / "antiques.json").read_text(encoding="utf-8"))["antiques"]
    econ = json.loads((DATA / "economy.json").read_text(encoding="utf-8"))
    upgrades = econ["upgrades"]
    rng = random.Random(SEED)
    # time estimates (minutes) retained with their ASM provenance; simulation converts to play-time distribution
    base_minutes = {"standard": 6.5, "linked": 8.0, "legacy": 14.0}
    results = []
    failures: list[str] = []
    for run in range(RUNS):
        strategy = "immediate" if run % 2 == 0 else "deferred"
        p_clean = rng.uniform(0.25, 0.90)
        speed = rng.uniform(0.80, 1.35)
        balance = 0
        earned_total = 0
        spent_total = 0
        min_balance = 0
        upgrades_bought: list[str] = []
        minutes = 0.0
        completed = 0
        for i, a in enumerate(antiques):
            chapters_done = {x["chapter"] for x in antiques[: i + 1]}
            # unlock upgrades for chapters reached before completing this order
            if strategy == "immediate":
                available = [u for u in upgrades if u["chapter"] in chapters_done and u["id"] not in upgrades_bought]
                while balance >= econ["upgradeCost"] and available:
                    u = available.pop(0)
                    balance -= u["cost"]
                    spent_total += u["cost"]
                    upgrades_bought.append(u["id"])
                    min_balance = min(min_balance, balance)
            clean = rng.random() < p_clean
            gain = a["basePatina"] + (econ["rewards"]["cleanBonus"] if clean else 0)
            completed += 1
            if completed % 5 == 0:
                gain += econ["rewards"]["chapterBonus"]
            balance += gain
            earned_total += gain
            minutes += base_minutes[a["type"]] * speed
            if a["type"] == "legacy":
                balance += econ["rewards"]["epilogueBonus"]
                earned_total += econ["rewards"]["epilogueBonus"]
        # deferred / end-of-game purchase sweep
        for u in upgrades:
            if u["id"] not in upgrades_bought and balance >= u["cost"]:
                balance -= u["cost"]
                spent_total += u["cost"]
                upgrades_bought.append(u["id"])
                min_balance = min(min_balance, balance)
        if completed != 20:
            failures.append(f"run {run}: completed {completed}")
        if min_balance < 0 or balance < 0:
            failures.append(f"run {run}: negative balance")
        if len(upgrades_bought) != 12:
            failures.append(f"run {run}: bought {len(upgrades_bought)} upgrades")
        if earned_total - spent_total != balance:
            failures.append(f"run {run}: ledger mismatch")
        results.append({
            "strategy": strategy, "p_clean": p_clean, "earned": earned_total, "spent": spent_total,
            "final_balance": balance, "min_balance": min_balance, "upgrades": len(upgrades_bought),
            "minutes": minutes,
        })
    minutes = sorted(r["minutes"] for r in results)
    earned = [r["earned"] for r in results]
    final = [r["final_balance"] for r in results]
    return {
        "schema": "economy-simulation/1",
        "runs": RUNS, "seed": SEED, "failures": failures[:20], "failure_count": len(failures),
        "all_completed": all(r["upgrades"] == 12 for r in results),
        "no_negative_balance": all(r["min_balance"] >= 0 for r in results),
        "all_12_upgrades_affordable": all(r["upgrades"] == 12 for r in results),
        "earned": {"min": min(earned), "p50": statistics.median(earned), "max": max(earned)},
        "final_balance": {"min": min(final), "p50": statistics.median(final), "max": max(final)},
        "minutes": {"min": round(minutes[0], 1), "p50": round(statistics.median(minutes), 1),
                    "p90": round(minutes[int(RUNS * 0.90)], 1), "max": round(minutes[-1], 1)},
        "assumptions": {"base_minutes": base_minutes, "clean_rate_range": [0.25, 0.90], "speed_range": [0.80, 1.35]},
        "pass": len(failures) == 0,
    }


if __name__ == "__main__":
    out = simulate()
    (DATA / "economy-simulation.json").write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(out, indent=2))
    raise SystemExit(0 if out["pass"] else 1)
