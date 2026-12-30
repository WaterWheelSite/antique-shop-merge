#!/usr/bin/env python3
"""Write machine-readable antique, economy and story data."""
from __future__ import annotations

import json
from pathlib import Path

import spec_game as SG

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / ".docs" / "gameplan" / "data"

UPGRADES = [
    {"id": "UPG-01", "chapter": "CH-01", "name": "Brass Wall Sconces", "cost": 20, "effect": "Adds two warm brass sconces to the Front Room walls"},
    {"id": "UPG-02", "chapter": "CH-01", "name": "Restored Shop Sign", "cost": 20, "effect": "Polishes the Voss & Ember sign and lights its brass border"},
    {"id": "UPG-03", "chapter": "CH-01", "name": "Window Velvet Drape", "cost": 20, "effect": "Adds a patina-teal velvet drape to the front window"},
    {"id": "UPG-04", "chapter": "CH-02", "name": "Gramophone Lamp", "cost": 20, "effect": "Adds a warm amber lamp beside the gramophone"},
    {"id": "UPG-05", "chapter": "CH-02", "name": "Sheet-Music Wall", "cost": 20, "effect": "Hangs framed sheet-music prints with abstract notation"},
    {"id": "UPG-06", "chapter": "CH-02", "name": "Listening Chair", "cost": 20, "effect": "Restores the burgundy velvet listening chair"},
    {"id": "UPG-07", "chapter": "CH-03", "name": "Lantern Stair", "cost": 20, "effect": "Lights the stairwell with three hanging brass lanterns"},
    {"id": "UPG-08", "chapter": "CH-03", "name": "Archive Cabinet Glass", "cost": 20, "effect": "Adds clean glass doors and brass labels to the archive cabinets"},
    {"id": "UPG-09", "chapter": "CH-03", "name": "Writing Desk Inlay", "cost": 20, "effect": "Restores the writing slope's brass cipher inlay"},
    {"id": "UPG-10", "chapter": "CH-04", "name": "Glass Dome Polish", "cost": 20, "effect": "Cleans the Atrium dome ribs and adds dawn sparkle"},
    {"id": "UPG-11", "chapter": "CH-04", "name": "Dawn Pendant Lights", "cost": 20, "effect": "Hangs warm pendant lights around the cabinet ring"},
    {"id": "UPG-12", "chapter": "CH-04", "name": "Memory Thread Canopy", "cost": 20, "effect": "Strings soft teal-gold threads between the cabinets"},
]

ECONOMY = {
    "currencies": [{"id": "CUR-01", "name": "Patina", "start": 0, "cap": 9999, "purchasable": False}],
    "rewards": {"standardBase": 10, "linkedBase": 12, "legacyBase": 25, "cleanBonus": 2, "chapterBonus": 10, "epilogueBonus": 25},
    "upgradeCost": 20,
    "upgrades": UPGRADES,
    "cleanTaps": {"standard": 8, "linked": 9, "legacy": 20},
    "drawerCharges": {"standard": 10, "linked": 11, "legacy": 22},
}


def main() -> None:
    DATA.mkdir(parents=True, exist_ok=True)
    data = SG.build_antiques_data()
    data["economy"] = ECONOMY
    data["story"] = {
        "schema": "story/1",
        "beats": [{"id": i, "chapter": c, "kind": k, "screen": s, "text": t, "lines": SG.split_story(t) if " / " not in t else t.split(" / "), "maxTwoLines": True} for i, c, k, s, t in SG.all_story_beats()],
        "chapterOpening": SG.CHAPTER_OPENING,
        "chapterClosing": SG.CHAPTER_CLOSING,
        "finalChoice": {
            "id": "CHOICE-01",
            "options": ["CHOICE-01A", "CHOICE-01B"],
            "labels": ["By the window", "Over the workbench"],
            "epilogues": ["The shop will be a museum that still mends things.", "The shop will be a workshop that never stops remembering."],
        },
    }
    (DATA / "antiques.json").write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    (DATA / "economy.json").write_text(json.dumps(ECONOMY, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print("wrote antiques.json", len(data["antiques"]), "antiques; economy.json", len(UPGRADES), "upgrades")


if __name__ == "__main__":
    main()
