#!/usr/bin/env python3
"""Validate the complete Antique Shop Merge design package (Python stdlib only)."""
from __future__ import annotations

import csv
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / ".docs" / "gameplan"
sys.path.insert(0, str(Path(__file__).resolve().parent))
import spec_game as SG  # noqa: E402
import spec_assets as SA  # noqa: E402
import spec_media as SM  # noqa: E402
import spec_tests as ST  # noqa: E402
import verify_antiques as VA  # noqa: E402

ERRORS: list[str] = []
CHECKS = 0


def ok(cond: bool, msg: str) -> None:
    global CHECKS
    CHECKS += 1
    if not cond:
        ERRORS.append(msg)


def read(rel: str) -> str:
    return (BASE / rel).read_text(encoding="utf-8")


# ---------------------------------------------------------------- files
REQUIRED = [
    "GAME-DESIGN.md", "PROGRESS.md", "profile.md", "module-activation.md", "reuse-register.csv",
    "mechanics.md", "reward-map.md", "ethics-audit.md", "test-notes.md", "screens-and-ui.md", "levels.md",
    "narrative.md", "economy.md", "art-assets.md", "animation-audio.md", "technical-plan.md",
    "accessibility-localization.md", "release-legal.md", "asset-engine.md", "deliverable-manifest.md",
    "data/antiques.json", "data/economy.json", "data/economy-simulation.json", "data/asset-register.csv",
    "registers/requirements.md", "registers/id-registry.md", "registers/assumptions.md", "registers/decision-log.md",
    "registers/open-questions.md", "registers/risk-register.md", "registers/policy-register.md", "registers/traceability.csv",
]
for rel in REQUIRED:
    ok((BASE / rel).is_file() and (BASE / rel).stat().st_size > 100, f"missing/empty required file: {rel}")
for rel in ["simulation.md", "ai-procedural.md", "monetization.md", "retention.md", "analytics-privacy.md"]:
    ok(not (BASE / rel).exists(), f"N/A deliverable should not exist: {rel}")

# ---------------------------------------------------------------- registers
req_md = read("registers/requirements.md")
reqs = re.findall(r"^\| `(REQ-\d{3})` \|", req_md, re.M)
ok(len(reqs) == 41 and reqs == [f"REQ-{i:03d}" for i in range(1, 42)], f"REQ IDs expected 41 in order, got {len(reqs)}")
asm_md = read("registers/assumptions.md")
asms = re.findall(r"^\| `(ASM-\d{3})` \|", asm_md, re.M)
ok(len(asms) == 21 and asms == [f"ASM-{i:03d}" for i in range(1, 22)], f"ASM count/order mismatch: {len(asms)}")
dec_md = read("registers/decision-log.md")
decs = re.findall(r"^\| `(DEC-\d{3})` \|", dec_md, re.M)
ok(len(decs) == 13 and decs == [f"DEC-{i:03d}" for i in range(1, 14)], f"DEC count/order mismatch: {len(decs)}")
oq_md = read("registers/open-questions.md")
oqs = re.findall(r"^\| `(OQ-\d{3})` \|", oq_md, re.M)
ok(len(oqs) == 10 and oqs == [f"OQ-{i:03d}" for i in range(1, 11)], f"OQ count/order mismatch: {len(oqs)}")
rsk_md = read("registers/risk-register.md")
rsks = re.findall(r"^\| `(RSK-\d{3})` \|", rsk_md, re.M)
ok(len(rsks) == 16 and rsks == [f"RSK-{i:03d}" for i in range(1, 17)], f"RSK count/order mismatch: {len(rsks)}")
pol_md = read("registers/policy-register.md")
pols = re.findall(r"^\| `(POL-\d{3})` \|", pol_md, re.M)
ok(len(pols) == 13 and pols == [f"POL-{i:03d}" for i in range(1, 14)], f"POL count/order mismatch: {len(pols)}")
for pol_line in [l for l in pol_md.splitlines() if re.match(r"^\| `POL-\d{3}` \|", l)]:
    ok("https://" in pol_line and "2026-12-30" in pol_line and "2027-03-30" in pol_line, f"POL row missing URL/date/review: {pol_line[:60]}")
eth_md = read("ethics-audit.md")
eth_rows = [l for l in eth_md.splitlines() if re.match(r"^\| `ETH-\d{3}` \|", l)]
ok(len(eth_rows) == 36, f"ETH rows expected 36, got {len(eth_rows)}")
ok(all("| PASS |" in l for l in eth_rows), "some ETH row is not PASS")
eqs_seen = set()
for l in eth_rows:
    eqs_seen.update(re.findall(r"`EQ-(\d{2})`", l))
ok(eqs_seen == {f"{i:02d}" for i in range(1, 22)}, f"EQ coverage incomplete: missing {sorted({f'{i:02d}' for i in range(1,22)} - eqs_seen)}")
ok("0 open FIX" in eth_md and "Thank You Test" in eth_md, "ethics audit summary/Thank You Test missing")
ok("| FIX |" not in eth_md, "open FIX token found in ethics audit")

# ---------------------------------------------------------------- tests
T = ST.T
ok(len(T) == 93 and len({t['id'] for t in T}) == 93, f"TC count/uniqueness mismatch: {len(T)}")
areas = {}
for t in T:
    a = t["id"].split("-")[1]
    areas[a] = areas.get(a, 0) + 1
expected_areas = {"GP": 20, "DAT": 4, "CNT": 5, "NAR": 4, "ECO": 7, "UI": 10, "A11Y": 10, "ANI": 5, "AUD": 5,
                  "SAV": 6, "PRF": 4, "PLT": 4, "ART": 2, "REL": 3, "ETH": 4}
ok(areas == expected_areas, f"TC area counts mismatch: {areas}")
tc_set = {t["id"] for t in T}
for t in T:
    ok(t["priority"] in ("P0", "P1", "P2", "P3") and t["type"] in ("manual", "automated", "both"), f"bad type/priority {t['id']}")
    ok(bool(t["steps"]) and bool(t["expected"]), f"empty steps/expected {t['id']}")
    for r in t["reqs"]:
        ok(r in reqs, f"{t['id']} references unknown requirement {r}")
for r in reqs:
    ok(any(r in t["reqs"] for t in T), f"requirement has no test: {r}")

# requirement test references resolve
def expand_tc(text: str) -> set[str]:
    found = set(re.findall(r"TC-[A-Z0-9]+-\d{3}", text))
    for area, start, end in re.findall(r"TC-([A-Z0-9]+)-(\d{3})\.\.(?:TC-[A-Z0-9]+-)?(\d{3})", text):
        for n in range(int(start), int(end) + 1):
            found.add(f"TC-{area}-{n:03d}")
    return found

req_tc_refs = expand_tc(req_md)
ok(not (req_tc_refs - tc_set), f"requirements.md references unknown tests: {sorted(req_tc_refs - tc_set)}")
for r in reqs:
    ok(r in req_md, f"missing REQ row {r}")

# tests doc contains all TC rows
test_notes = read("test-notes.md")
tdoc_tcs = re.findall(r"^\| `(TC-[A-Z0-9]+-\d{3})` \|", test_notes, re.M)
ok(len(tdoc_tcs) == 93 and set(tdoc_tcs) == tc_set, f"test-notes.md TC rows mismatch: {len(tdoc_tcs)}")

# ---------------------------------------------------------------- data / content
data = json.loads(read("data/antiques.json"))
ok(data["schema"] == "antiques/1" and len(data["antiques"]) == 20 and len(data["chapters"]) == 4, "antiques.json header/counts")
ok(len(data["story"]["beats"]) == 30, f"story beats expected 30, got {len(data['story']['beats'])}")
for b in data["story"]["beats"]:
    ok(len(b["lines"]) == 2 and all(x.strip() for x in b["lines"]), f"beat {b['id']} does not have 2 non-empty lines")
ok(data["board"] == {"columns": 7, "rows": 9, "cells": 63}, "board config mismatch")
ok(len(data["economy"]["upgrades"]) == 12 and all(u["cost"] == 20 for u in data["economy"]["upgrades"]), "upgrade config mismatch")
vv = VA.verify()
ok(vv["antiques"] == 20 and vv["errors"] == 0 and vv["clean"] == {"standard": 10, "linked": 9, "legacy": 1}, f"verify_antiques failed: {vv}")
ok(vv["rewarded_random_replays"] == 1020, "randomized replay count mismatch")
all_beats = SG.all_story_beats()
ok(len(all_beats) == 30 and all(len(x[4].split(" / ")) == 2 for x in all_beats), "spec story beat lines mismatch")
# narrative doc contains all STB rows and exact text (spot key beats)
narr = read("narrative.md")
narr_delivery = narr.split("## 4. Story delivery table")[1].split("## 5.")[0]
narr_stbs = re.findall(r"^\| `(STB-\d{3})` \|", narr_delivery, re.M)
ok(len(narr_stbs) == 30 and set(narr_stbs) == {f"STB-{i:03d}" for i in range(1, 31)}, f"narrative STB delivery rows mismatch: {len(narr_stbs)}")
for bid in ("STB-002", "STB-014", "STB-027", "STB-029", "STB-030"):
    ok(bid in narr, f"narrative missing {bid}")
ok("CAST-01" in narr and "CAST-06" in narr and "`CH-05`" not in narr and "`CH-06`" not in narr, "cast IDs not updated / chapter collision remains")
ok("| `CAST-0" in narr and narr.count("| `CAST-0") == 6, "narrative cast table should have 6 CAST rows")

# screens
scr_doc = read("screens-and-ui.md")
expected_screens = ["SCR-SPLASH-01", "SCR-BOOT-01", "SCR-MENU-01", "SCR-SHOP-01", "SCR-ORDER-01", "SCR-TUTORIAL-01",
                    "SCR-HINT-01", "SCR-MEMORY-01", "SCR-CHAPTER-01", "SCR-FINAL-01", "SCR-EPILOGUE-01", "SCR-JOURNAL-01",
                    "SCR-ATRIUM-01", "SCR-UPGRADE-01", "SCR-PAUSE-01", "SCR-SETTINGS-01", "SCR-CONFIRM-01", "SCR-ERROR-01",
                    "SCR-CREDITS-01", "SCR-PRIVACY-01", "SCR-STORY-01"]
screen_headings = re.findall(r"^### 2\.\d+ `(SCR-[A-Z]+-\d{2})`", scr_doc, re.M)
ok(screen_headings == expected_screens, f"screen specification headings mismatch: {len(screen_headings)} / {set(expected_screens) - set(screen_headings)}")
ok(len(expected_screens) == 21, "expected screen count")

# reward map
dm_md = read("reward-map.md")
dms = re.findall(r"^\| `(DM-\d{3})` \|", dm_md, re.M)
ok(len(dms) == 20 and dms == [f"DM-{i:03d}" for i in range(1, 21)], f"DM rows mismatch: {len(dms)}")
for l in [l for l in dm_md.splitlines() if re.match(r"^\| `DM-\d{3}` \|", l)]:
    cols = [c.strip() for c in l.strip("|").split("|")]
    ok(len(cols) == 14, f"DM row column count {len(cols)} for {cols[0]}")
    ok(cols[12] != "" and cols[11] != "", f"DM row missing reduced motion/need: {cols[0]}")

# ---------------------------------------------------------------- assets / prompts
inv = SA.build_asset_inventory()
inv_ids = [a["id"] for a in inv]
ok(len(inv_ids) == 256 and len(set(inv_ids)) == 256, f"inventory count/unique mismatch: {len(inv_ids)}")
cats = SA.counts()["by_category"]
ok(cats == {"Item": 160, "UI": 55, "Environment": 16, "Character": 12, "VFX": 7, "Tutorial": 2, "Store": 4}, f"asset category counts mismatch: {cats}")
with (BASE / "data" / "asset-register.csv").open(encoding="utf-8") as f:
    reg = list(csv.DictReader(f))
ok(len(reg) == 256, f"asset register rows {len(reg)} != 256")
required_cols = ["asset_id", "name", "category", "purpose", "dimension", "representation", "format", "size", "pivot",
                 "import_settings", "variants", "licence", "source", "generation_prompt", "acceptance_check",
                 "mesh", "rig", "lod", "collision", "materials_or_textures", "slicing_or_atlas", "sorting_or_occlusion", "status"]
ok(list(reg[0].keys()) == required_cols, "asset register header mismatch")
ok({r["asset_id"] for r in reg} == set(inv_ids), "asset register IDs differ from inventory")
for r in reg:
    ok(all(r[c].strip() for c in required_cols), f"asset register empty field in {r.get('asset_id')}")
    ok("warm, tactile, nostalgic, curious, hand-mended" in r["generation_prompt"] and "top-left" in r["generation_prompt"], f"asset prompt missing style/look tokens: {r['asset_id']}")
    ok(r["status"] == "Prompted - asset not produced", f"asset register unexpected status {r['asset_id']}")

eng = read("asset-engine.md")
ok("Total generated outputs | **350**" in eng, "asset-engine total outputs line != 350")
ok("Coverage result: PASS — zero missing prompts" in eng, "asset-engine coverage result missing")
ok("TEMP-ASSET-" not in eng, "TEMP-ASSET placeholder ID found in asset-engine")
visual_rows = {}
for l in eng.splitlines():
    m = re.match(r"^\| (AST-[A-Z0-9-]+) \|", l)
    if m:
        visual_rows.setdefault(m.group(1), 0)
        visual_rows[m.group(1)] += 1
        cols = [c.strip() for c in l.strip("|").split("|")]
        ok(len(cols) == 9, f"asset-engine visual row column count {len(cols)} for {m.group(1)}")
        ok("warm, tactile, nostalgic, curious, hand-mended" in cols[6] and "top-left" in cols[6] and "Palette" in cols[6], f"asset-engine visual prompt missing tokens: {m.group(1)}")
        ok(bool(cols[7]) and bool(cols[8]), f"asset-engine visual missing avoid/acceptance: {m.group(1)}")
ok(set(visual_rows) == set(inv_ids), f"asset-engine visual IDs mismatch: missing {len(set(inv_ids) - set(visual_rows))}, extra {len(set(visual_rows) - set(inv_ids))}")
ok(all(v == 1 for v in visual_rows.values()), "asset-engine duplicate visual prompt rows")
frame_ids = {a["id"] for a in SM.FRAME_ANIMS}
proc_ids = {p["id"] for p in SM.PROC_ANIMS}
sfx_ids = {o["id"] for o in SM.sfx_outputs()}
mus_ids = {m["id"] for m in SM.MUSIC_TRACKS}
eng_frame = re.findall(r"^\| (ANM-(?:CHAR|VFX)-\d{3}) \|", eng, re.M)
eng_proc = [x for x in re.findall(r"^\| (ANM-[A-Z]+-\d{3}) \|", eng, re.M) if x in proc_ids]
eng_sfx = re.findall(r"^\| (SFX-[A-Z]+-\d{3}-v\d) \|", eng, re.M)
eng_mus = re.findall(r"^\| (MUS-\d{3}[AB]?) \|", eng, re.M)
ok(len(eng_frame) == 8 and set(eng_frame) == frame_ids, f"asset-engine frame rows mismatch: {len(eng_frame)}")
ok(len(eng_proc) == 77 and set(eng_proc) == proc_ids, f"asset-engine proc rows mismatch: {len(eng_proc)}")
ok(len(eng_sfx) == 72 and set(eng_sfx) == sfx_ids, f"asset-engine SFX rows mismatch: {len(eng_sfx)}")
ok(len(eng_mus) == 14 and set(eng_mus) == mus_ids, f"asset-engine MUS rows mismatch: {len(eng_mus)}")
for sid in ("AST-FONT-001", "AST-FONT-002", "AST-SHOT-001", "AST-SHOT-006", "AST-VIDEO-001"):
    ok(sid in eng, f"asset-engine source-only missing {sid}")
# audio prompt token checks
sfx_rows = [l for l in eng.splitlines() if re.match(r"^\| SFX-[A-Z]+-\d{3}-v\d \|", l)]
ok(all("Duration:" in l and "Avoid:" in l and "dBFS" in l for l in sfx_rows), "SFX prompt missing duration/avoid/loudness")
mus_rows = [l for l in eng.splitlines() if re.match(r"^\| MUS-\d{3}[AB]? \|", l)]
ok(all("BPM" in l and "LUFS" in l and "Avoid:" in l for l in mus_rows), "MUS prompt missing BPM/LUFS/avoid")
frame_rows = [l for l in eng.splitlines() if re.match(r"^\| ANM-(?:CHAR|VFX)-\d{3} \|", l)]
ok(all("frames" in l and "transparent PNG" in l for l in frame_rows), "frame animation prompt missing layout/output")

# ---------------------------------------------------------------- traceability
with (BASE / "registers" / "traceability.csv").open(encoding="utf-8") as f:
    tr = list(csv.DictReader(f))
expected_header = ["entity_type", "entity_id", "requirement_id", "design_id", "system_id", "component_id",
                   "asset_or_data_id", "test_id", "status", "evidence"]
ok(list(tr[0].keys()) == expected_header, "traceability header mismatch")
ok(len(tr) == 662, f"traceability rows expected 662, got {len(tr)}")
by_type: dict[str, set] = {}
for r in tr:
    by_type.setdefault(r["entity_type"], set()).add(r["entity_id"])
    ok(bool(r["design_id"]) and bool(r["asset_or_data_id"]) and bool(r["test_id"]) and bool(r["evidence"]), f"traceability empty field {r['entity_type']}:{r['entity_id']}")
    for tid in expand_tc(r["test_id"]):
        ok(tid in tc_set, f"traceability {r['entity_id']} unknown test {tid}")
    for rid in re.findall(r"REQ-\d{3}", r["requirement_id"]):
        ok(rid in reqs, f"traceability {r['entity_id']} unknown req {rid}")
ok(by_type.get("Requirement") == set(reqs), f"traceability requirement IDs mismatch: {len(by_type.get('Requirement', set()))}")
ok(by_type.get("VisualAsset") == set(inv_ids), "traceability VisualAsset IDs mismatch")
ok(by_type.get("Animation") == frame_ids | proc_ids, "traceability Animation IDs mismatch")
ok(by_type.get("SFX") == sfx_ids, "traceability SFX IDs mismatch")
ok(by_type.get("Music") == mus_ids, "traceability Music IDs mismatch")
ok(by_type.get("RewardMoment") == set(dms), "traceability DM IDs mismatch")
ok(by_type.get("StoryBeat") == {f"STB-{i:03d}" for i in range(1, 31)}, "traceability STB IDs mismatch")
ok(by_type.get("Antique") == {f"ANT-{i:02d}" for i in range(1, 21)}, "traceability ANT IDs mismatch")
ok(by_type.get("Screen") == set(expected_screens), "traceability screen IDs mismatch")
ok(by_type.get("Upgrade") == {f"UPG-{i:02d}" for i in range(1, 13)}, "traceability UPG IDs mismatch")
ok(by_type.get("EthicsAudit") == {f"ETH-{i:03d}" for i in range(1, 37)}, "traceability ETH IDs mismatch")
ok(by_type.get("Policy") == {f"POL-{i:03d}" for i in range(1, 14)}, "traceability POL IDs mismatch")
ok(by_type.get("Haptic") == {h["id"] for h in SM.HAPTICS}, "traceability haptic IDs mismatch")

# ---------------------------------------------------------------- generated docs consistency
ids_md = read("registers/id-registry.md")
for fam in ["REQ-001", "ASM-001", "DEC-001", "OQ-001", "RSK-001", "POL-001", "ETH-001", "DM-001", "ANT-01",
            "STB-001", "CAST-01", "SCR-SPLASH-01", "ANM-CHAR-001", "SFX-UI-001", "MUS-001", "HAP-001", "LIC-001", "DEL-001"]:
    ok(fam in ids_md, f"id registry missing family marker {fam}")
ok("1 CONFIGURE, 3 REUSE reference-only, 19 NEW" in ids_md, "id registry reuse counts mismatch")
ok("CAST-01" in read("registers/id-registry.md") and "CH-01`..`CH-04" in ids_md, "id registry cast/chapter split missing")

manifest = read("deliverable-manifest.md")
del_ids = re.findall(r"^\| `(DEL-\d{3})` \|", manifest, re.M)
ok(len(del_ids) == 40 and del_ids == [f"DEL-{i:03d}" for i in range(1, 41)], f"manifest DEL rows mismatch: {len(del_ids)}")
manifest_rows = [l for l in manifest.splitlines() if re.match(r"^\| `DEL-\d{3}` \|", l)]
ok(all(("Written" in l or "N/A —" in l) for l in manifest_rows), "manifest row neither Written nor N/A")
ok(sum("N/A —" in l for l in manifest_rows) == 5, "manifest N/A row count != 5")
ok("40 items — 35 Written, 5 N/A — reason" in manifest, "manifest summary mismatch")

act = read("module-activation.md")
act_rows = [l for l in act.splitlines() if re.match(r"^\| .+ \| (ACTIVE|NOT APPLICABLE|OPTIONAL|BLOCKED) \|", l)]
ok(len(act_rows) == 23, f"module activation rows expected 23, got {len(act_rows)}")
ok(sum("| ACTIVE |" in l for l in act_rows) == 18, "ACTIVE module count != 18")
ok(sum("| NOT APPLICABLE |" in l for l in act_rows) == 5, "N/A module count != 5")
ok(sum("| BLOCKED |" in l for l in act_rows) == 0, "BLOCKED module count != 0")

# simulation
sim = json.loads(read("data/economy-simulation.json"))
ok(sim["runs"] == 10000 and sim["failure_count"] == 0 and sim["pass"] is True, "economy simulation not PASS/10000")
ok(sim["earned"]["min"] == 298 and sim["earned"]["max"] == 338 and sim["final_balance"]["min"] == 58 and sim["final_balance"]["max"] == 98, "economy simulation boundary values mismatch")
ok(sim["all_completed"] and sim["no_negative_balance"] and sim["all_12_upgrades_affordable"], "economy simulation flags false")
ok(round(sim["minutes"]["p50"], 1) == 162.8 and round(sim["minutes"]["p90"], 1) == 195.9, "economy simulation playtime medians mismatch")
eco = read("economy.md")
ok("298" in eco and "338" in eco and "240" in eco and "10,000" in eco, "economy.md missing key balance values")

# master / progress / readme
master = read("GAME-DESIGN.md")
for phrase in ["41 requirements", "93 test cases", "36 ethics audit rows", "350 generated prompt outputs", "662 traceability rows",
               "Gate 4 `HOLD — awaiting prototype test results`", "Gate 6 `HOLD — verification pending`", "CAST-01"]:
    ok(phrase in master, f"GAME-DESIGN.md missing phrase: {phrase}")
progress = read("PROGRESS.md")
for phrase in ["C:\\Work\\Game-dev\\antique-shop-merge\\.docs\\gameplan", "one-go", "HOLD — awaiting prototype test results", "HOLD — verification pending"]:
    ok(phrase in progress, f"PROGRESS.md missing: {phrase}")
readme = (ROOT / "README.md")
ok(readme.is_file() and "GAME-DESIGN.md" in readme.read_text(encoding="utf-8"), "README missing or does not link GAME-DESIGN.md")
ok((ROOT / ".gitignore").is_file(), ".gitignore missing")

# ID token scans across docs
doc_files = sorted(BASE.rglob("*.md"))
known = {
    "REQ": set(reqs), "ASM": set(asms), "DEC": set(decs), "OQ": set(oqs), "RSK": set(rsks), "POL": set(pols),
    "ETH": set(eth_rows and [f"ETH-{i:03d}" for i in range(1, 37)]), "LIC": {f"LIC-{i:03d}" for i in range(1, 13)},
    "DEL": set(del_ids), "UPG": {f"UPG-{i:02d}" for i in range(1, 13)}, "HAP": {h["id"] for h in SM.HAPTICS},
    "MUS": mus_ids, "STB": {f"STB-{i:03d}" for i in range(1, 31)}, "ANT": {f"ANT-{i:02d}" for i in range(1, 21)},
    "DM": set(dms), "MECH": {f"MECH-{i:03d}" for i in range(1, 7)}, "OBJ": {f"OBJ-{i:03d}" for i in range(1, 17)},
    "CTRL": {f"CTRL-{i:02d}" for i in range(1, 11)}, "SYS": {f"SYS-{i:03d}" for i in range(1, 13)},
    "UNL": {f"UNL-{i:03d}" for i in range(1, 12)}, "TUT": {f"TUT-{i:03d}" for i in range(1, 15)},
    "CAST": {f"CAST-{i:02d}" for i in range(1, 7)}, "CH": {"CH-01", "CH-02", "CH-03", "CH-04"},
    "TC": tc_set, "SCR": set(expected_screens), "ANM": frame_ids | proc_ids, "SFX": sfx_ids | {b["id"] for b in SM.SFX_BASES},
    "ITM": {it["id"] for a in SG.ANTIQUES for it in SG.items_for(a)} | {SG.THREAD["id"]},
    "CHOICE": {"CHOICE-01", "CHOICE-01A", "CHOICE-01B"},
}
patterns = {
    "REQ": r"\bREQ-\d{3}\b", "ASM": r"\bASM-\d{3}\b", "DEC": r"\bDEC-\d{3}\b", "OQ": r"\bOQ-\d{3}\b",
    "RSK": r"\bRSK-\d{3}\b", "POL": r"\bPOL-\d{3}\b", "ETH": r"\bETH-\d{3}\b", "LIC": r"\bLIC-\d{3}\b",
    "DEL": r"\bDEL-\d{3}\b", "UPG": r"\bUPG-\d{2}\b", "HAP": r"\bHAP-\d{3}\b", "MUS": r"\bMUS-\d{3}[AB]?\b",
    "STB": r"\bSTB-\d{3}\b", "ANT": r"\bANT-\d{2}\b", "DM": r"\bDM-\d{3}\b", "MECH": r"\bMECH-\d{3}\b",
    "OBJ": r"\bOBJ-\d{3}\b", "CTRL": r"\bCTRL-\d{2}\b", "SYS": r"\bSYS-\d{3}\b", "UNL": r"\bUNL-\d{3}\b",
    "TUT": r"\bTUT-\d{3}\b", "CAST": r"\bCAST-\d{2}\b", "CH": r"\bCH-\d{2}\b",
    "TC": r"\bTC-[A-Z0-9]+-\d{3}\b", "SCR": r"\bSCR-[A-Z]+-\d{2}\b", "ANM": r"\bANM-[A-Z]+-\d{3}\b",
    "SFX": r"\bSFX-[A-Z]+-\d{3}(?:-v\d)?\b", "ITM": r"\bITM-(?:ANT\d{2}-[A-Z]+\d?|ANTxx-[A-Z]+\d?|THREAD-01)\b",
    "CHOICE": r"\bCHOICE-01[AB]?\b",
}
unknown: dict[str, set] = {}
for f in doc_files:
    text = f.read_text(encoding="utf-8")
    for fam, pat in patterns.items():
        for tok in re.findall(pat, text):
            if tok not in known[fam]:
                unknown.setdefault(fam, set()).add((f.name, tok))
for fam, vals in unknown.items():
    ok(False, f"unknown {fam} IDs in docs: {sorted(vals)[:8]}")
ok(not unknown, "unknown ID tokens found in docs")

# placeholder scans
for f in doc_files:
    text = f.read_text(encoding="utf-8")
    for bad in ("TODO", "lorem ipsum", "PLACEHOLDER_ID"):
        ok(bad not in text, f"{bad} found in {f.name}")
    if f.name != "id-registry.md":
        ok("TBD" not in text, f"TBD found in {f.name}")
    for m in re.finditer(r"\bTEMP-ASSET-[A-Z0-9-]+", text):
        ok(f.name in ("test-notes.md", "art-assets.md", "release-legal.md", "deliverable-manifest.md", "GAME-DESIGN.md"),
           f"TEMP-ASSET placeholder ID in unexpected file: {f.name}")

# ---------------------------------------------------------------- summary
if ERRORS:
    print(f"FAIL: {len(ERRORS)} errors after {CHECKS} checks")
    for e in ERRORS[:60]:
        print(" -", e)
    sys.exit(1)
print(f"PASS: {CHECKS} checks, 0 errors")
print(f"counts: REQ={len(reqs)} ASM={len(asms)} DEC={len(decs)} OQ={len(oqs)} RSK={len(rsks)} POL={len(pols)} ETH={len(eth_rows)} TC={len(T)} DM={len(dms)} visual={len(inv)} trace={len(tr)}")
