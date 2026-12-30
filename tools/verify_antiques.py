#!/usr/bin/env python3
"""Validate data/antiques.json and replay canonical + stress order completions."""
from __future__ import annotations

import json
import random
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(Path(__file__).resolve().parent))
import spec_game as SG  # noqa: E402

DATA = ROOT / ".docs" / "gameplan" / "data" / "antiques.json"


def validate_static(data: dict) -> list[str]:
    errs: list[str] = []
    assert data["schema"] == "antiques/1"
    chapters = [c["id"] for c in data["chapters"]]
    if chapters != ["CH-01", "CH-02", "CH-03", "CH-04"]:
        errs.append("chapter order mismatch")
    ids = [a["id"] for a in data["antiques"]]
    if ids != [f"ANT-{i:02d}" for i in range(1, 21)]:
        errs.append(f"antique IDs mismatch: {ids}")
    item_ids: set[str] = {data["thread"]["id"]}
    for a in data["antiques"]:
        if a["chapter"] not in chapters:
            errs.append(f"{a['id']} unknown chapter")
        if a["type"] not in ("standard", "linked", "legacy"):
            errs.append(f"{a['id']} bad type")
        needed = a["cleanTaps"]
        expected = {"standard": 8, "linked": 9, "legacy": 20}[a["type"]]
        if needed != expected:
            errs.append(f"{a['id']} cleanTaps {needed} != {expected}")
        for it in a["items"]:
            if it["id"] in item_ids:
                errs.append(f"duplicate item id {it['id']}")
            item_ids.add(it["id"])
            if not it["name"]:
                errs.append(f"{it['id']} missing name")
        if a["finalItem"] != a["items"][-1]["id"] or not a["finalItem"].endswith("-F"):
            errs.append(f"{a['id']} final item mismatch")
        seq = a["drawerSequence"]
        expected_len = {"standard": 10, "linked": 11, "legacy": 22}[a["type"]]
        if len(seq) != expected_len:
            errs.append(f"{a['id']} drawer sequence len {len(seq)} != {expected_len}")
        known = {it["id"] for it in a["items"]} | ({data["thread"]["id"]} if a["type"] != "standard" else set())
        if any(x not in known for x in seq):
            errs.append(f"{a['id']} drawer sequence has unknown item")
        for r in a["recipes"]:
            if len(r["inputs"]) != 2:
                errs.append(f"{a['id']} recipe not binary: {r}")
            if r["output"] not in {it["id"] for it in a["items"]}:
                errs.append(f"{a['id']} recipe output unknown: {r['output']}")
            if any(x not in known for x in r["inputs"]):
                errs.append(f"{a['id']} recipe input unknown: {r}")
        if a["memoryBeat"] not in {b[0] for b in SG.all_story_beats()}:
            errs.append(f"{a['id']} memory beat unknown")
        if a["basePatina"] != {"standard": 10, "linked": 12, "legacy": 25}[a["type"]]:
            errs.append(f"{a['id']} basePatina mismatch")
    if len(item_ids) != 160:
        errs.append(f"expected 160 item ids, got {len(item_ids)}")
    return errs


def replay_order(antique: dict, taps: list[str], thread_id: str, rng: random.Random | None = None) -> str:
    """Simulate a legal draw + greedy legal merge sequence. Return inventory check."""
    inv: dict[str, int] = {}
    recipes = {}
    for r in antique["recipes"]:
        recipes[tuple(sorted(r["inputs"]))] = r["output"]
    # first build maps
    for item in antique["items"]:
        if item["tier"] == 1:
            pass

    def merge_once() -> bool:
        pairs = []
        for key, out in recipes.items():
            x, y = key
            if x == y and inv.get(x, 0) >= 2:
                pairs.append((key, out))
            elif x != y and inv.get(x, 0) >= 1 and inv.get(y, 0) >= 1:
                pairs.append((key, out))
        if not pairs:
            return False
        # Prefer outputs closer to final: F > S > U > tier-3 > lower.
        def score(pair_out: str) -> tuple:
            out = pair_out
            if out.endswith("-F"):
                return (0, out)
            if out.endswith("-S1") or out.endswith("-S2"):
                return (1, out)
            if out.endswith("-U") or out.endswith("-U1") or out.endswith("-U2"):
                return (2, out)
            if out.endswith("-3"):
                return (3, out)
            return (4, out)
        pairs.sort(key=lambda p: score(p[1]))
        if rng:
            # random tie-break among equally scored legal merges, to exercise alternate orders
            top = score(pairs[0][1])[0]
            tied = [p for p in pairs if score(p[1])[0] == top]
            key, out = rng.choice(tied)
        else:
            key, out = pairs[0]
        x, y = key
        inv[x] -= 1
        inv[y] -= 1
        inv[out] = inv.get(out, 0) + 1
        return True

    for item in taps:
        inv[item] = inv.get(item, 0) + 1
        while merge_once():
            pass
    if inv.get(antique["finalItem"], 0) != 1:
        raise AssertionError(f"{antique['id']} did not finish: inv={inv}, taps={len(taps)}")
    return antique["finalItem"]


def verify() -> dict:
    data = json.loads(DATA.read_text(encoding="utf-8"))
    errs = validate_static(data)
    if errs:
        raise AssertionError("; ".join(errs))
    rng = random.Random(20261230)
    by_id = {a["id"]: a for a in SG.ANTIQUES}
    clean_counts = {"standard": 0, "linked": 0, "legacy": 0}
    for ant in data["antiques"]:
        spec = by_id[ant["id"]]
        # 1) canonical clean plan uses exactly cleanTaps taps and ends with deliver
        plan = SG.canonical_plan(spec)
        taps = [p["item"] for p in plan if p["action"] == "tap"]
        if len(taps) != spec["clean_taps"]:
            raise AssertionError(f"{spec['id']} canonical taps {len(taps)} != {spec['clean_taps']}")
        replay_order(ant, taps, data["thread"]["id"])
        clean_counts[ant["type"]] += 1
        # 2) all 10/11/22 charges still complete (leftovers allowed)
        replay_order(ant, ant["drawerSequence"], data["thread"]["id"])
        # 3) 50 randomized tie-break merge orders on the clean taps must still complete
        for _ in range(50):
            replay_order(ant, taps, data["thread"]["id"], rng)
        # 4) full 22-charge replay with randomized merging must complete
        replay_order(ant, ant["drawerSequence"], data["thread"]["id"], rng)
    return {"antiques": len(data["antiques"]), "clean": clean_counts, "rewarded_random_replays": 20 * 51, "errors": 0}


if __name__ == "__main__":
    print(json.dumps(verify(), indent=2))
