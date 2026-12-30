#!/usr/bin/env python3
"""Inject synchronized animation/audio tables into animation-audio.md."""
from __future__ import annotations

from pathlib import Path

import spec_media as SM

ROOT = Path(__file__).resolve().parents[1]
DOC = ROOT / ".docs" / "gameplan" / "animation-audio.md"


def cell(x) -> str:
    return str(x).replace("|", "\\|").replace("\n", " ").strip()


def row(vals) -> str:
    return "| " + " | ".join(cell(v) for v in vals) + " |"


def frame_rows() -> list[str]:
    rows = []
    for a in SM.FRAME_ANIMS:
        spec = a["sheet"]
        fps = int(spec.split(", ")[3].split()[0])
        frames = int(spec.split()[0])
        ms = round(frames / fps * 1000)
        is_char = a["id"].startswith("ANM-CHAR")
        loop = "Yes" if "loop" in spec and "no loop" not in spec else "No (once)"
        desc = a["prompt"]
        trigger = "Portrait visible on story/journal card" if is_char else ("Valid merge accepted" if a["id"].endswith("001") else "Memory reveal")
        layers = "portrait sprite frame" if is_char else "VFX sprite frames"
        interrupt = "Snap to frame 0 (loop) / hold last frame" if loop.startswith("Yes") else "Snap to last frame"
        reduced = "Static portrait (no breathing)" if is_char else ("Static ring + pip, no sheet" if a["id"].endswith("001") else "Static memory card + petal border")
        sound = "N/A (no voice)" if is_char else ("SFX-BRD-004" if a["id"].endswith("001") else "SFX-ORD-002")
        haptic = "N/A" if is_char else ("HAP-001" if a["id"].endswith("001") else "HAP-004")
        priority = "P1" if is_char else "P0"
        rows.append(row([a["id"], a["target"], trigger, desc, f"{ms} ms loop cycle" if loop.startswith("Yes") else f"{ms} ms once",
                         "Frame-stepped", loop, layers, interrupt, reduced, sound, haptic, priority]))
    return rows


def proc_rows() -> list[str]:
    rows = []
    for p in SM.PROC_ANIMS:
        rows.append(row([p["id"], p["target"], p["trigger"], p["desc"], p["dur"], p["ease"], p["loop"], p["layers"],
                         p["interrupt"], p["reduced"], p["sound"], p["haptic"], p["priority"]]))
    return rows


def sfx_rows() -> list[str]:
    rows = []
    for b in SM.SFX_BASES:
        rows.append(row([b["id"], b["target"], b["use"], b["desc"], "3 (v1, v2, v3)", b["dur"], b["pitch"], b["priority"],
                         b["mix"], b["sub"]]))
    return rows


def music_rows() -> list[str]:
    rows = []
    for m in SM.MUSIC_TRACKS:
        rows.append(row([m["id"], m["name"], m["when"], m["mood"], m["bpm"], m["key"], m["length"], m["loop"], m["fade"]]))
    return rows


def haptic_rows() -> list[str]:
    rows = []
    for h in SM.HAPTICS:
        rows.append(row([h["id"], h["event"], h["pattern"], h["strength"], h["support"], h["off"]]))
    return rows


def main() -> None:
    text = DOC.read_text(encoding="utf-8")
    text = text.replace("<!-- FRAME_ANIM_TABLE -->", "\n".join(frame_rows()))
    text = text.replace("<!-- PROC_ANIM_TABLE -->", "\n".join(proc_rows()))
    text = text.replace("<!-- SFX_TABLE -->", "\n".join(sfx_rows()))
    text = text.replace("<!-- MUSIC_TABLE -->", "\n".join(music_rows()))
    text = text.replace("<!-- HAPTIC_TABLE -->", "\n".join(haptic_rows()))
    assert "<!--" not in text, "unreplaced marker"
    DOC.write_text(text, encoding="utf-8")
    print("animation-audio.md tables injected:", len(frame_rows()), "frame,", len(proc_rows()), "proc,", len(sfx_rows()), "sfx bases,", len(music_rows()), "music,", len(haptic_rows()), "haptics")


if __name__ == "__main__":
    main()
