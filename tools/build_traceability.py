#!/usr/bin/env python3
"""Build registers/traceability.csv linking requirements and entity families."""
from __future__ import annotations

import csv
import re
from pathlib import Path

import spec_game as SG
import spec_media as SM
import spec_tests as ST
import spec_assets as SA

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / ".docs" / "gameplan"
OUT = BASE / "registers" / "traceability.csv"

FIELDS = ["entity_type", "entity_id", "requirement_id", "design_id", "system_id", "component_id",
          "asset_or_data_id", "test_id", "status", "evidence"]

# requirement -> (design, system, component, asset/data, extra status/evidence)
REQ_MAP = {
    "REQ-001": ("mechanics.md §3.1, §9", "GAME-DOMAIN-01", "GAME-DOMAIN-01", "data/antiques.json#recipes", ""),
    "REQ-002": ("mechanics.md §3.1, §2", "GAME-BOARD-01", "GAME-BOARD-01 + GAME-INPUT-01", "data/antiques.json#board", ""),
    "REQ-003": ("mechanics.md §3.2", "GAME-DRAWER-01", "GAME-DRAWER-01", "data/antiques.json#drawerSequence", "Data verified"),
    "REQ-004": ("mechanics.md §3.3, §3.6", "GAME-SESSION-01", "GAME-SESSION-01", "data/antiques.json#antiques", ""),
    "REQ-005": ("mechanics.md §3.3, §8", "GAME-SESSION-01", "GAME-SESSION-01 + GAME-UI-01", "N/A - no fail state", ""),
    "REQ-006": ("mechanics.md §7", "GAME-HINT-01", "GAME-HINT-01 + OBJ-013", "data/antiques.json#recipes", ""),
    "REQ-007": ("mechanics.md §7", "GAME-BOARD-01", "GAME-BOARD-01 + GAME-SESSION-01", "N/A - snapshot state", ""),
    "REQ-008": ("mechanics.md §6", "GAME-TUTORIAL-01", "GAME-TUTORIAL-01", "TUT-001..TUT-014", ""),
    "REQ-009": ("mechanics.md §3.1, §3.2", "GAME-SESSION-01", "GAME-SESSION-01 + GAME-BOARD-01", "data/antiques.json#chapters.active_slots", ""),
    "REQ-010": ("mechanics.md §3.1, §4", "GAME-DOMAIN-01", "GAME-DOMAIN-01", "ITM-THREAD-01; data/antiques.json#recipes", "Data verified"),
    "REQ-011": ("mechanics.md §3.1, §4", "GAME-DOMAIN-01", "GAME-DOMAIN-01", "data/antiques.json#ANT-20", "Data verified"),
    "REQ-012": ("mechanics.md §3.4", "GAME-ECONOMY-01", "GAME-ECONOMY-01", "data/economy.json#rewards.cleanBonus", "Simulated"),
    "REQ-013": ("levels.md §1, §3", "GAME-CONTENT-01", "GAME-CONTENT-01", "data/antiques.json", "Data verified"),
    "REQ-014": ("narrative.md §4, §7", "GAME-JOURNAL-01", "GAME-JOURNAL-01", "data/antiques.json#story", "Data verified"),
    "REQ-015": ("narrative.md §7", "GAME-SESSION-01", "GAME-JOURNAL-01 + GAME-UI-01", "data/antiques.json#story.finalChoice", ""),
    "REQ-016": ("levels.md §1; economy.md §4", "GAME-SESSION-01", "GAME-ECONOMY-01 + GAME-JOURNAL-01", "data/antiques.json#chapters", ""),
    "REQ-017": ("narrative.md §7", "GAME-JOURNAL-01", "GAME-JOURNAL-01", "AST-UI-010; AST-UI-040-ICON-JOURNAL", ""),
    "REQ-018": ("narrative.md §1, §4", "N/A - content rule", "GAME-CONTENT-01", "STB-001..STB-030", ""),
    "REQ-019": ("economy.md §2, §3", "GAME-ECONOMY-01", "GAME-ECONOMY-01", "data/economy.json", "Simulated"),
    "REQ-020": ("economy.md §5", "GAME-ECONOMY-01", "GAME-ECONOMY-01 + GAME-UI-01", "data/economy.json#upgrades", ""),
    "REQ-021": ("economy.md §3, §7", "GAME-ECONOMY-01", "GAME-ECONOMY-01", "data/economy-simulation.json", "Simulation PASS"),
    "REQ-022": ("economy.md §6", "GAME-ECONOMY-01", "GAME-ECONOMY-01 + GAME-SAVE-01", "data/economy.json", ""),
    "REQ-023": ("screens-and-ui.md §1, §2", "GAME-UI-01", "GAME-UI-01", "SCR-SPLASH-01..SCR-STORY-01", ""),
    "REQ-024": ("screens-and-ui.md §2.4", "GAME-UI-01", "GAME-UI-01 + GAME-INPUT-01", "AST-UI-015..AST-UI-024", ""),
    "REQ-025": ("screens-and-ui.md §4..§8; art-assets.md §3", "GAME-UI-01", "GAME-UI-01 + Game.Presentation", "AST-UI-*; AST-ENV-*", ""),
    "REQ-026": ("accessibility-localization.md §1, §3", "GAME-A11Y-01", "GAME-A11Y-01 + GAME-UI-01", "AST-UI-005; AST-UI-022; AST-UI-052-ICON-EYE", ""),
    "REQ-027": ("accessibility-localization.md §1", "GAME-A11Y-01", "GAME-A11Y-01 + GAME-AUDIO-01", "ANM-*; SFX-*; MUS-*; HAP-001..HAP-007", ""),
    "REQ-028": ("accessibility-localization.md §2", "GAME-LOC-01", "GAME-LOC-01", "AST-FONT-001; AST-FONT-002; Strings_en.json", ""),
    "REQ-029": ("narrative.md §4, §7", "N/A - content/a11y rule", "GAME-LOC-01 + GAME-UI-01", "STB-001..STB-030", "Data verified"),
    "REQ-030": ("technical-plan.md §1, §2", "GAME-CONTENT-01", "Game.Domain/Application/Infrastructure/Presentation", "data/antiques.json", ""),
    "REQ-031": ("technical-plan.md §3", "GAME-SAVE-01", "GAME-SAVE-01", "save.json; save.bak; schemaVersion 1", ""),
    "REQ-032": ("technical-plan.md §4; mechanics.md §5", "GAME-DOMAIN-01", "GAME-BOARD-01 + GAME-DRAWER-01", "data/antiques.json", "Data verified"),
    "REQ-033": ("technical-plan.md §5", "N/A - performance budget", "Game.Presentation", "data/asset-register.csv; build artifacts", ""),
    "REQ-034": ("animation-audio.md §2..§5", "GAME-AUDIO-01", "GAME-AUDIO-01 + GAME-VFX-01", "ANM-*; SFX-*; MUS-*; HAP-*", "Prompts verified"),
    "REQ-035": ("art-assets.md §2..§6", "GAME-CONTENT-01", "Game.Presentation (assets)", "data/asset-register.csv; AST-*", "Register verified"),
    "REQ-036": ("technical-plan.md §2, §3; release-legal.md §5.3", "GAME-SAVE-01", "GAME-SAVE-01", "save.json (local only)", ""),
    "REQ-037": ("test-notes.md §1..§7", "N/A - QA process", "GAME-TESTS-01 + TOOL-VALIDATOR-01", "test-notes.md; tools/*.py", "Cases specified"),
    "REQ-038": ("release-legal.md §1..§5", "N/A - release process", "ORG-PIPE-01", "registers/policy-register.md; LIC-001..LIC-012", ""),
    "REQ-039": ("ethics-audit.md; references/ethics.md", "N/A - ethics rule", "All active systems", "ETH-001..ETH-036", "Design PASS"),
    "REQ-040": ("asset-engine.md §0..§12", "N/A - prompt pack", "Game.Presentation (assets)", "asset-engine.md; data/asset-register.csv", "Prompts PASS"),
    "REQ-041": ("technical-plan.md §7", "N/A - build pipeline", "ORG-PIPE-01 + GAME-TESTS-01", "build artifacts", ""),
}


def tests_for(req: str, limit: int | None = None) -> str:
    ids = [t["id"] for t in ST.T if req in t["reqs"]]
    return "; ".join(ids if limit is None else ids[:limit])


def main() -> None:
    rows: list[dict] = []
    for n in range(1, 42):
        rid = f"REQ-{n:03d}"
        design, system, comp, asset, extra = REQ_MAP[rid]
        status = "Specified - build HOLD"
        if extra:
            status = extra + " - build HOLD"
        rows.append({"entity_type": "Requirement", "entity_id": rid, "requirement_id": rid, "design_id": design,
                     "system_id": system, "component_id": comp, "asset_or_data_id": asset,
                     "test_id": tests_for(rid), "status": status, "evidence": f"registers/requirements.md#{rid}"})
    # Antiques
    for a in SG.ANTIQUES:
        rows.append({"entity_type": "Antique", "entity_id": a["id"], "requirement_id": "REQ-013",
                     "design_id": f"levels.md §4/{a['id']}; data/antiques.json", "system_id": "GAME-SESSION-01",
                     "component_id": "GAME-CONTENT-01", "asset_or_data_id": f"{a['final_item']}; data/antiques.json#antiques[{a['id']}]",
                     "test_id": "TC-DAT-002; TC-GP-016; TC-CNT-001" if a["id"] <= "ANT-10" else "TC-DAT-002; TC-GP-017/018; TC-CNT-001",
                     "status": "Data verified - build HOLD", "evidence": f"verify_antiques.py {a['id']} clean {a['clean_taps']} taps"})
    # Story beats
    for beat_id, chapter, kind, screen, text in SG.all_story_beats():
        req = "REQ-015" if beat_id in ("STB-029",) else "REQ-014"
        test = "TC-NAR-003; TC-GP-018" if beat_id in ("STB-027", "STB-028", "STB-029", "STB-030") else "TC-NAR-001; TC-NAR-002"
        rows.append({"entity_type": "StoryBeat", "entity_id": beat_id, "requirement_id": req,
                     "design_id": f"narrative.md §4/{beat_id}", "system_id": "GAME-JOURNAL-01",
                     "component_id": "GAME-JOURNAL-01", "asset_or_data_id": f"data/antiques.json#story.beats[{beat_id}]",
                     "test_id": test, "status": "Data verified - build HOLD", "evidence": f"{kind} on {screen}; two lines"})
    # Chapters
    for ch in SG.CHAPTERS:
        rows.append({"entity_type": "Chapter", "entity_id": ch["id"], "requirement_id": "REQ-016",
                     "design_id": f"levels.md §1/{ch['id']}", "system_id": "GAME-SESSION-01",
                     "component_id": "GAME-ECONOMY-01", "asset_or_data_id": f"data/antiques.json#chapters[{ch['id']}]; AST-ENV-*",
                     "test_id": "TC-GP-016; TC-GP-017; TC-GP-018", "status": "Data verified - build HOLD",
                     "evidence": f"{ch['title']} / {ch['room']} / {ch['active_slots']} slots"})
    # Upgrades
    eco = SG.__dict__.get("_ECO_UPGRADES")
    # upgrades are owned by build_data.py; import lazily to avoid duplicate definitions
    import build_data as BD
    for u in BD.UPGRADES:
        rows.append({"entity_type": "Upgrade", "entity_id": u["id"], "requirement_id": "REQ-020",
                     "design_id": f"economy.md §5/{u['id']}", "system_id": "GAME-ECONOMY-01",
                     "component_id": "GAME-ECONOMY-01", "asset_or_data_id": f"data/economy.json#upgrades[{u['id']}]",
                     "test_id": "TC-ECO-003; TC-ECO-007", "status": "Specified - build HOLD", "evidence": u["effect"]})
    # Screens
    screens = ["SCR-SPLASH-01", "SCR-BOOT-01", "SCR-MENU-01", "SCR-SHOP-01", "SCR-ORDER-01", "SCR-TUTORIAL-01",
               "SCR-HINT-01", "SCR-MEMORY-01", "SCR-CHAPTER-01", "SCR-FINAL-01", "SCR-EPILOGUE-01", "SCR-JOURNAL-01",
               "SCR-ATRIUM-01", "SCR-UPGRADE-01", "SCR-PAUSE-01", "SCR-SETTINGS-01", "SCR-CONFIRM-01", "SCR-ERROR-01",
               "SCR-CREDITS-01", "SCR-PRIVACY-01", "SCR-STORY-01"]
    for s in screens:
        rows.append({"entity_type": "Screen", "entity_id": s, "requirement_id": "REQ-023",
                     "design_id": f"screens-and-ui.md §2/{s}", "system_id": "GAME-UI-01",
                     "component_id": "GAME-UI-01", "asset_or_data_id": "AST-UI-*; AST-ENV-*; AST-CHAR-*",
                     "test_id": "TC-UI-001; TC-UI-003; TC-UI-007", "status": "Specified - build HOLD", "evidence": "screens-and-ui.md"})
    # Reward rows
    for n in range(1, 21):
        dm = f"DM-{n:03d}"
        test = "TC-ANI-004; TC-ANI-005; TC-A11Y-003"
        if dm in ("DM-014", "DM-015", "DM-016"):
            test += "; TC-GP-014"
        rows.append({"entity_type": "RewardMoment", "entity_id": dm, "requirement_id": "REQ-034",
                     "design_id": f"reward-map.md §2/{dm}", "system_id": "GAME-VFX-01",
                     "component_id": "GAME-VFX-01 + GAME-AUDIO-01", "asset_or_data_id": "AST-VFX-*; ANM-JUICE-*; SFX-*",
                     "test_id": test, "status": "Specified - build HOLD", "evidence": "reward-map.md row"})
    # Visual assets
    inv = SA.build_asset_inventory()
    for a in inv:
        rows.append({"entity_type": "VisualAsset", "entity_id": a["id"], "requirement_id": "REQ-035",
                     "design_id": f"art-assets.md §5; asset-engine.md ({a['category']})", "system_id": "GAME-CONTENT-01",
                     "component_id": "Game.Presentation (asset)", "asset_or_data_id": a["id"],
                     "test_id": "TC-ART-001; TC-ART-002", "status": "Prompted - asset not produced",
                     "evidence": f"data/asset-register.csv#{a['id']}; asset-engine.md"})
    # ANMs
    for a in SM.FRAME_ANIMS:
        test = "TC-ANI-001" if a["id"].startswith("ANM-CHAR") or a["id"].startswith("ANM-VFX") else "TC-ANI-002"
        if a["id"] == "ANM-VFX-002":
            test = "TC-ANI-001; TC-ANI-005"
        rows.append({"entity_type": "Animation", "entity_id": a["id"], "requirement_id": "REQ-034",
                     "design_id": f"animation-audio.md §2.1; asset-engine.md Batch 6", "system_id": "GAME-VFX-01",
                     "component_id": "Game.Presentation", "asset_or_data_id": f"{a['id']} (sheet)",
                     "test_id": test, "status": "Prompted - not produced", "evidence": a["sheet"]})
    for p in SM.PROC_ANIMS:
        test = "TC-ANI-002"
        if p["id"].startswith("ANM-UI"):
            test = "TC-ANI-003" if p["id"] in ("ANM-UI-002", "ANM-UI-003", "ANM-UI-004", "ANM-UI-005", "ANM-UI-007") else "TC-ANI-002"
        if p["id"].startswith("ANM-JUICE"):
            test = "TC-ANI-004"
        if p["id"].startswith("ANM-TUT"):
            test = "TC-GP-020; TC-A11Y-003"
        if p["id"].startswith("ANM-ENV"):
            test = "TC-ANI-002; TC-A11Y-003"
        rows.append({"entity_type": "Animation", "entity_id": p["id"], "requirement_id": "REQ-034",
                     "design_id": f"animation-audio.md §2.6; asset-engine.md §10", "system_id": "GAME-VFX-01",
                     "component_id": "Game.Presentation", "asset_or_data_id": f"AST-* ({p['layers']})",
                     "test_id": test, "status": "Specified - build HOLD", "evidence": p["desc"]})
    # SFX variants
    for o in SM.sfx_outputs():
        base = o["base"]
        test = "TC-AUD-001"
        if base in ("SFX-ORD-002", "SFX-ORD-005"):
            test = "TC-AUD-001; TC-AUD-003"
        rows.append({"entity_type": "SFX", "entity_id": o["id"], "requirement_id": "REQ-034",
                     "design_id": f"animation-audio.md §3/{base}", "system_id": "GAME-AUDIO-01",
                     "component_id": "GAME-AUDIO-01", "asset_or_data_id": o["id"],
                     "test_id": test, "status": "Prompted - not produced", "evidence": f"{o['name']} ({o['desc']})"})
    # MUS
    for m in SM.MUSIC_TRACKS:
        test = "TC-AUD-002" if m["id"] not in ("MUS-006", "MUS-009", "MUS-010") else "TC-AUD-002; TC-AUD-003"
        rows.append({"entity_type": "Music", "entity_id": m["id"], "requirement_id": "REQ-034",
                     "design_id": f"animation-audio.md §4/{m['id']}", "system_id": "GAME-AUDIO-01",
                     "component_id": "GAME-AUDIO-01", "asset_or_data_id": m["id"],
                     "test_id": test, "status": "Prompted - not produced", "evidence": f"{m['length']}, {m['bpm']} BPM, {m['key']}"})
    # Haptics
    for h in SM.HAPTICS:
        rows.append({"entity_type": "Haptic", "entity_id": h["id"], "requirement_id": "REQ-027",
                     "design_id": f"animation-audio.md §5.3/{h['id']}", "system_id": "GAME-AUDIO-01",
                     "component_id": "GAME-AUDIO-01", "asset_or_data_id": h["id"],
                     "test_id": "TC-AUD-005", "status": "Specified - build HOLD", "evidence": h["event"]})
    # Mechanics
    mech = ["MECH-001", "MECH-002", "MECH-003", "MECH-004", "MECH-005", "MECH-006"]
    mech_req = ["REQ-001", "REQ-009", "REQ-010", "REQ-011", "REQ-007", "REQ-014"]
    mech_test = ["TC-GP-001", "TC-GP-015", "TC-GP-004", "TC-GP-007", "TC-GP-012", "TC-NAR-001"]
    for m, r, t in zip(mech, mech_req, mech_test):
        rows.append({"entity_type": "Mechanic", "entity_id": m, "requirement_id": r,
                     "design_id": f"mechanics.md §9/{m}", "system_id": "GAME-DOMAIN-01",
                     "component_id": "GAME-DOMAIN-01", "asset_or_data_id": "data/antiques.json",
                     "test_id": t, "status": "Specified - build HOLD", "evidence": "mechanics.md §9"})
    # Tutorials
    for n in range(1, 15):
        rows.append({"entity_type": "Tutorial", "entity_id": f"TUT-{n:03d}", "requirement_id": "REQ-008",
                     "design_id": f"mechanics.md §6/TUT-{n:03d}", "system_id": "GAME-TUTORIAL-01",
                     "component_id": "GAME-TUTORIAL-01", "asset_or_data_id": "AST-TUT-001-HAND; AST-TUT-002-ARROW",
                     "test_id": "TC-GP-019; TC-GP-020; TC-A11Y-007" if n <= 8 else "TC-GP-020; TC-A11Y-007",
                     "status": "Specified - build HOLD", "evidence": "mechanics.md §6"})
    # Unlocks
    for n in range(1, 12):
        rows.append({"entity_type": "Unlock", "entity_id": f"UNL-{n:03d}", "requirement_id": "REQ-016",
                     "design_id": f"economy.md §4/UNL-{n:03d}", "system_id": "GAME-ECONOMY-01",
                     "component_id": "GAME-SESSION-01", "asset_or_data_id": "data/economy.json",
                     "test_id": "TC-GP-016; TC-GP-017; TC-GP-018", "status": "Specified - build HOLD",
                     "evidence": "economy.md §4"})
    # Ethics rows
    for n in range(1, 37):
        rows.append({"entity_type": "EthicsAudit", "entity_id": f"ETH-{n:03d}", "requirement_id": "REQ-039",
                     "design_id": f"ethics-audit.md/ETH-{n:03d}", "system_id": "N/A - ethics rule",
                     "component_id": "All active systems", "asset_or_data_id": "N/A",
                     "test_id": "TC-ETH-001; TC-ETH-002; TC-ETH-003; TC-ETH-004",
                     "status": "Design PASS - build re-audit HOLD", "evidence": "ethics-audit.md row"})
    # Policy rows
    for n in range(1, 14):
        rows.append({"entity_type": "Policy", "entity_id": f"POL-{n:03d}", "requirement_id": "REQ-038",
                     "design_id": f"release-legal.md §1; registers/policy-register.md/POL-{n:03d}",
                     "system_id": "N/A - platform policy", "component_id": "N/A - policy",
                     "asset_or_data_id": "N/A", "test_id": "TC-REL-003",
                     "status": "Registered - verify before submission", "evidence": "registers/policy-register.md"})
    OUT.parent.mkdir(parents=True, exist_ok=True)
    with OUT.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS)
        w.writeheader()
        w.writerows(rows)
    print("traceability rows:", len(rows))


if __name__ == "__main__":
    main()
