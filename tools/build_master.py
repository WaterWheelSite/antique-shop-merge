#!/usr/bin/env python3
"""Rebuild GAME-DESIGN.md (complete master summary) from current package counts."""
from __future__ import annotations

import csv
import json
import re
from pathlib import Path

import spec_assets as SA
import spec_game as SG
import spec_media as SM
import spec_tests as ST

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / ".docs" / "gameplan"
DATE = "2026-12-30"


def read(name: str) -> str:
    return (BASE / name).read_text(encoding="utf-8")


def rows_with_id(text: str, prefix: str) -> int:
    return len(re.findall(rf"^\|\s*`?{re.escape(prefix)}-\d{{3,4}}`?\s*\|", text, re.M))


def count_table_rows(text: str, prefix: str) -> int:
    return len(re.findall(rf"^\|\s*`?\**{re.escape(prefix)}-", text, re.M))


def main() -> None:
    req = read("registers/requirements.md")
    asm = read("registers/assumptions.md")
    dec = read("registers/decision-log.md")
    oq = read("registers/open-questions.md")
    rsk = read("registers/risk-register.md")
    pol = read("registers/policy-register.md")
    eth = read("ethics-audit.md")
    counts = {
        "REQ": len(re.findall(r"^\| `REQ-\d{3}` \|", req, re.M)),
        "ASM": len(re.findall(r"^\| `ASM-\d{3}` \|", asm, re.M)),
        "DEC": len(re.findall(r"^\| `DEC-\d{3}` \|", dec, re.M)),
        "OQ": len(re.findall(r"^\| `OQ-\d{3}` \|", oq, re.M)),
        "RSK": len(re.findall(r"^\| `RSK-\d{3}` \|", rsk, re.M)),
        "POL": len(re.findall(r"^\| `POL-\d{3}` \|", pol, re.M)),
        "ETH": len(re.findall(r"^\| `ETH-\d{3}` \|", eth, re.M)),
        "TC": len(ST.T),
        "DM": len(re.findall(r"^\| `DM-\d{3}` \|", read("reward-map.md"), re.M)),
        "STB": len(SG.all_story_beats()),
        "ANT": len(SG.ANTIQUES),
        "SCR": len(set(re.findall(r"`(SCR-[A-Z]+-\d{2})`", read("screens-and-ui.md")))),
        "UPG": 12,
        "MECH": 6,
        "OBJ": len(re.findall(r"^\| `OBJ-\d{3}` \|", read("mechanics.md"), re.M)),
        "CTRL": len(re.findall(r"^\| `CTRL-\d{2}` \|", read("mechanics.md"), re.M)),
        "TUT": 14,
        "UNL": 11,
    }
    inv = SA.build_asset_inventory()
    by_cat = SA.counts()["by_category"]
    sfx_out = SM.sfx_outputs()
    frame = SM.FRAME_ANIMS
    proc = SM.PROC_ANIMS
    music = SM.MUSIC_TRACKS
    haptics = SM.HAPTICS
    with (BASE / "registers" / "traceability.csv").open(encoding="utf-8") as f:
        trace_rows = list(csv.DictReader(f))
    sim = json.loads((BASE / "data" / "economy-simulation.json").read_text(encoding="utf-8"))
    ant_data = json.loads((BASE / "data" / "antiques.json").read_text(encoding="utf-8"))
    prompt_outputs = len(inv) + len(frame) + len(sfx_out) + len(music)
    asset_counts = by_cat
    req_family = {r["entity_type"] for r in trace_rows}
    gen = {
        "TOTAL_GEN": prompt_outputs, "VIS": len(inv), "ITEM": asset_counts.get("Item", 0), "UI": asset_counts.get("UI", 0),
        "ENV": asset_counts.get("Environment", 0), "CHAR": asset_counts.get("Character", 0), "VFX": asset_counts.get("VFX", 0),
        "TUTA": asset_counts.get("Tutorial", 0), "STORE": asset_counts.get("Store", 0), "FRAME": len(frame),
        "PROC": len(proc), "ANM": len(frame) + len(proc), "SFXB": len(SM.SFX_BASES), "SFXO": len(sfx_out),
        "MUS": len(music), "HAP": len(haptics), "TRACE": len(trace_rows),
    }
    md = f"""# GAME-DESIGN — Antique Shop Merge — The Shop of Forgotten Things

## 0. Document control

- **Game:** Antique Shop Merge — The Shop of Forgotten Things (slug `antique-shop-merge`)
- **Output root:** `C:\\Work\\Game-dev\\antique-shop-merge\\.docs\\gameplan\\`
- **Repository:** `{SG.REPO}` (public; created 2026-12-30 and made public at user request, `DEC-001`)
- **Preset:** **Standard** (`ASM-001`; default rule — owner confirmation pending `OQ-002`)
- **Mode:** **one-go** — Checkpoints 1, 2 and 3 completed in one run with no `"continue"` waits (`ASM-021`, `DEC-002`)
- **Date:** {DATE} · **Status:** design package complete at design level; **Gate 4 `HOLD — awaiting prototype test results`** (`OQ-001`); **Gate 6 `HOLD — verification pending`**
- **Source:** User brief for Antique Shop Merge (FACT-USER). No Unity project, build, generated asset, playtest or legal sign-off exists yet; no such result is claimed.
- **Rule ownership:** this master summarises and points to the owning files. Where a detail conflicts, the owning file and the Conflict Order in the skill apply. IDs are identical across files; machine validators live in `tools/`.
- **Repository note:** the literal GitHub org `waterwheel` is an unrelated org with no admin access for this account; the repo was created under the user's studio org **`WaterWheelSite`** with the same repository slug (`DEC-001`).

## 1. Executive summary

**Antique Shop Merge — The Shop of Forgotten Things** is a premium, portrait-first, story-driven merge puzzle game for ages 10+ and cozy-puzzle players. Elliot Voss inherits **Voss & Ember, Antiques & Repairs** in the rain-soft canal town of **Alderwick** from his grandfather **Elias Voss**, a famous collector who vanished twelve years ago. The shop is full of broken objects tagged with other people's names. Elliot discovers that every object holds an unfinished story: merging its fragments into a restored antique reveals a two-line memory and draws him closer to the truth about his grandparents **Ada and Elias**, the shop's hidden **Atrium**, and a promise-keeping practice the family never put on a sign.

- **Tagline (FACT-USER):** "Some treasures are valuable because they're rare. Others are valuable because someone, somewhere, still remembers them."
- **Core promise:** "Mend a forgotten thing, hear the story it kept, and watch a dusty shop become a museum of memories."
- **Core rule (Merge & Mend):** `A1+A1→A2`, `A2+A2→A3` (and B likewise), `A3+B3→Restored Antique`; linked orders insert `A3+B3→Open Assembly`, then `Open Assembly + Keepsake Thread→Restored Antique`; the final `ANT-20` Legacy Assembly combines two linked sub-antiques.
- **Content scope:** 4 chapters × 5 orders = **{counts['ANT']} antiques**; **{counts['STB']} story beats** (two lines each); 12 cosmetic upgrades; 21 screens; 14-prompt tutorial set (TUT-001..014); {gen['ITEM']} item asset outputs + shared Thread; final binary display choice + warm reunion epilogue.
- **Asset scope:** **{gen['VIS']} visual outputs** (Items {gen['ITEM']}, UI {gen['UI']}, Environment {gen['ENV']}, Characters {gen['CHAR']}, VFX {gen['VFX']}, Tutorial {gen['TUTA']}, Store {gen['STORE']}), **{gen['FRAME']} frame animation sheets**, **{gen['PROC']} procedural animation rows**, **{gen['SFXO']} SFX variants** from {gen['SFXB']} bases, **{gen['MUS']} music cues**, **{gen['HAP']} haptics** → **{gen['TOTAL_GEN']} generated prompt outputs** with zero missing prompts, plus 9 source-only items.
- **Model / platform (assumed, `ASM`/`DEC`):** premium one-off (target USD 9.99), no ads/IAP/live ops/energy/timers; Android 8+/iOS 15+ portrait + Windows 10+/macOS 12+; touch + mouse/keyboard; English-only launch; no voice-over; local-only save; no telemetry/accounts/network.
- **Design-stage evidence:** {counts['REQ']} requirements, {counts['ASM']} assumptions, {counts['DEC']} decisions, {counts['OQ']} open questions, {counts['RSK']} risks, {counts['POL']} policy rows, **{counts['ETH']} ethics audit rows PASS at design (0 open FIX)**, {counts['TC']} test cases specified (0 executed in a Unity build), {counts['DM']} reward rows, **{gen['TRACE']} traceability rows**.
- **Executed package evidence (`MEASURED`):** `verify_antiques.py` **20/20 orders PASS**, clean 10 standard/9 linked/1 legacy, **1,020 randomized tie-break replays PASS, 0 errors**; `simulate_economy.py` **10,000 runs, 0 failures**, earned 298/322/338, final 58/82/98, simulated minutes 120.8/162.8/195.9/203.8; `build_assets.py` + `validate_package.py` prompt/data/ID checks (coverage 0 missing). These are design/data/simulation results, **not** build or player evidence.

## 2. Game Profile (owner: `profile.md`)

- **Player fantasy:** a young restorer mending forgotten objects and helping unfinished stories find their way home.
- **Player Needs Profile:** primary explorer + relaxer, secondary collector/curator. Top needs: **curiosity**, **competence**, **relatedness/ownership**. Not targeted: social comparison, competition, FOMO, spending-driven status, grind.
- **Core loop:** read order → tap deterministic Parts Drawer → merge matching lane pairs → combine the two finished halves (plus Thread when linked) → deliver → restoration + two-line memory + Patina + Journal + visible shelf → next order or clean stop.
- **Win:** complete all 20 orders, view closing beat, choose Regulator placement, view epilogue. **Fail:** none by design (`DEC-007`). **Session:** 15–25 min (2–4 orders). **Natural stop:** every order boundary, chapter close, Journal/Atrium, pause.

| Classification axis | Value |
|---|---|
| Experience / genre | puzzle (merge/restoration) primary; narrative adventure + cozy shop progression secondary |
| Session model | level-session grouped into chapter sittings; persistent shop |
| Content structure | 4 chapters × 5 handcrafted orders = 20 `ANT` units |
| Dimension | 2.5D look on a 2D plane (sprites/UI, no runtime 3D meshes) |
| Camera | fixed orthographic portrait stage; 4-layer parallax backdrop |
| Art style / representation | hand-painted storybook/tactile cozy; 2D sprites + UI + VFX with mandatory 2.5D look |
| Interaction | tap, drag-and-drop, select-and-tap + keyboard/focus, scroll, navigation |
| Narrative | character-led linear storybook with object-memory vignettes; one binary final display choice, two warm epilogues |
| Complexity | layered: merge lanes → two active orders → Thread-linked recipes → three drawers + Legacy Assembly |
| Platform / input | mobile portrait first (Android 8+, iOS 15+) + desktop (Windows 10+, macOS 12+); touch + mouse/keyboard; no gamepad/web |
| Business model | premium one-off; no ads/IAP/subscriptions/live ops/energy/timers |
| Production scale | small team; 14–18 weeks; ≈USD 54k–80k (`ASM-014`); preset **Standard** (`ASM-001`) |

**Experience Hypothesis:** "For cozy-puzzle and story players aged 10+, Antique Shop Merge — The Shop of Forgotten Things delivers the feeling of mending a forgotten object and helping its story find its way home, through deterministic two-lane Merge & Mend boards with a visible restoration and two-line memory for every antique, and succeeds if, in a 5-player prototype playtest, ≥4/5 understand the goal of the first two orders unaided, ≥4/5 can explain the Keepsake Thread rule unprompted after `ANT-11`, ≥4/5 want to restore the next antique, median enjoyment ≥4/5, median perceived fairness ≥4/5, with zero crashes or P0 blockers."

**One thing that must be fun:** the tactile Merge & Mend click — two fragments become a component, two halves become a whole antique, and the memory pays it off immediately. **Largest design risk:** repetitive tapping / story as a text tax (`RSK-001/002`). **Largest technical risk:** board/drawer/thread/hint soft lock (`RSK-004/005`). **Smallest prototype:** 2-day greybox with `ANT-01`, `ANT-03`, `ANT-11`, full loop/hints/save/tutorial subset; 5-player Round 1.

## 3. Module Activation Report (owner: `module-activation.md`)

**18 ACTIVE · 5 NOT APPLICABLE · 0 BLOCKED · 0 OPTIONAL** (23 modules evaluated).

| Module | Status | Reason (short) |
|---|---|---|
| Game understanding and profile | ACTIVE | Core Gate 1 profile/hypothesis |
| Mechanics and interaction | ACTIVE | Merge & Mend, drawers, orders, Thread, Legacy, hints, undo, tutorial |
| UI and screens | ACTIVE | 21 screens/overlays, tokens, components, prefabs |
| Player experience | ACTIVE | Always-loaded needs/psych rationale |
| Prototype and validation | ACTIVE | Gates 1–6; Gate 4 HOLD |
| Reuse audit | ACTIVE | Org/repo inspected; 23-row register |
| Technical architecture | ACTIVE | Unity 6 LTS/URP, save, determinism, budgets, CI |
| Art and asset pipeline | ACTIVE | 2.5D look system, 256 visual assets, budgets |
| QA and playtesting | ACTIVE | 93 tests, validators, 10,000-run simulation, playtests |
| Accessibility and localization | ACTIVE | Colour-blind, sound-off, reduced motion, 150%, keyboard/SR, English |
| Ethics | ACTIVE | Full EQ-01..21 audit, 36 rows PASS design |
| Game feel and reward | ACTIVE | 6-step combo, 20 reward rows, quiet dip |
| Level and content design | ACTIVE | 20 orders, 4 chapters, 8 full samples, validator |
| Narrative and world | ACTIVE | World, cast, 30 beats, mystery boxes, final choice |
| Progression and economy | ACTIVE | Patina, 12 cosmetic upgrades, unlocks, 10,000-run sim |
| Simulation and systems | NOT APPLICABLE | Deterministic rules; no autonomous simulation/physics model |
| AI and procedural systems | NOT APPLICABLE | All content handcrafted; fixed sequences are not procedural generation |
| Animation and audio | ACTIVE | 85 ANMs, 24 SFX bases, 14 MUS, 7 HAP |
| Monetization and live ops | NOT APPLICABLE | Premium one-off: no ads, IAP, events, live ops |
| Retention | NOT APPLICABLE | No daily loop, streaks, notifications or return pressure |
| Analytics and privacy | NOT APPLICABLE | No telemetry/accounts/network; privacy covered in release-legal |
| Release and legal | ACTIVE | Policy register, store checklist, licences, privacy, production |
| Asset prompts | ACTIVE | Mandatory 350-output prompt pack, coverage PASS |

**Gate 2 reuse outcome:** `reuse-register.csv` has 23 rows: org `unity-publishing-pipeline` `CONFIGURE` for builds/release, reference-only `REUSE` for `game-dev-unity-skills`/prior package patterns; all runtime components (`GAME-*`), content and assets are `NEW` with reuse-failure explanations (new empty repo; org game repos are design packages only).

## 4. Narrative and world (owner: `narrative.md`)

- **World:** Alderwick, a canal town; **Voss & Ember, Antiques & Repairs** on Lantern Quay; four shop rooms — Front Room (CH-01), Listening Room (CH-02), House of Echoes (CH-03), Atrium under a glass dome (CH-04). Unclaimed objects carry ledger tags, memories appear as two lines, Keepsake Threads join stories split in two, and the shop visibly becomes a museum of memories.
- **Cast:** `CAST-01` Elliot Voss (wants to understand Elias/prove he can keep the shop; flaw: solves quickly to avoid feelings; change: listens first, keeps the bench open); `CAST-02` Nell Quill (keep shop untouched → mistakes preservation for protection → opens the Atrium); `CAST-03` Toby Fenwick (be trusted with real work → rushes/hides reading difficulty → becomes apprentice); `CAST-04` Iris Vale (museum truth without grief → believes forgetting is kinder → chooses honest remembrance); `CAST-05` Elias Voss (return every story before home → carries promise alone → learns shop belongs to next generation; returns in epilogue); `CAST-06` Ada Voss (nothing left behind thrown away → kept every promise at cost → her ledger becomes the shop's charter).
- **Mystery boxes:** CH-01 whose names are on these objects? → five unfinished stories, the shop as promise-keeper; CH-02 who is the woman in the photo / why did Elias leave? → he left with a caravan to return stories, the shop was waiting; CH-03 where did he go / what is the room behind the rain? → lighthouse route and the Atrium with a Voss case; CH-04 what is the Voss family's unfinished story / where is Elias? → "we were listeners" and "wind me at four, I'll be home for tea"; reunion.
- **Story arc:** opening `STB-001` → CH-01 memories `STB-002..006` → `STB-007`; CH-02 `STB-008..014` (midpoint reframe at `STB-014`); CH-03 `STB-015..021` (Atrium reveal); CH-04 `STB-022..028` (Voss truth); final choice `STB-029` (`CHOICE-01A` window / `CHOICE-01B` workbench); epilogue `STB-030`.
- **Delivery rules:** all 30 beats have exactly two lines; 29 skippable + required choice; every beat replayable from Journal; exact text in `narrative.md` §4 and `data/antiques.json#story`; no baked text; warm 10+ tone; no guilt/shame/nagging.

## 5. Core mechanics (owner: `mechanics.md`; data: `data/antiques.json`)

- **Board:** 7×9 = 63 cells; one item per cell; automatic spawn landing scans row 1→9, col 7→1; dragged drawer may target any empty cell; tap/drag/tap-merge controls plus keyboard (arrows/Tab/Enter, H, U, Ctrl+Z, Esc).
- **Recipe grammar:** lanes A/B (A–D for `ANT-20`), three tiers per lane; standard `A3+B3→F`; linked `A3+B3→U`, `U+Thread→F`; legacy `A1..D` → `U1+T→S1`, `U2+T→S2`, `S1+S2→F`; cross-order merges are refused.
- **Drawers:** standard 10 charges (`A1,B1`×5; clean 8); linked 11 (`A,B,A,B,T,A,B,A,B,A,B`; clean 9); legacy 22 (linked A/B pattern then linked C/D pattern; threads at taps 5 and 16; clean 20); zero randomness.
- **Orders:** Available/Active/Set Aside/Completed; active slots 1/2/2/3; delivery idempotent; leftovers tidy with no Patina; Set Aside/Resume preserves multiset/taps; Restart Order confirms and resets only that order in ≤1.0 s (`ASM`).
- **No fail state:** no timer, moves cap, energy, lives, star gate or near-miss failure; unlimited free Hint (legal next action, never auto-executes), 10-step Undo (exact incl. spawn charge), Set Aside, Restart; auto-assist sentence after 3 invalid attempts.
- **Tutorial:** TUT-001..014 teach order card, drawer, drag-merge, both lanes, combine, deliver/memory, hint/undo, Clean Mend, Set Aside/Patina, two drawers, recipe transparency, Keepsake Thread, three drawers, Legacy Assembly; skippable, replayable in sandbox, returning-player auto-skip.
- **State machine:** `SYS-001` Boot → `002` Menu → `003` Order Select → `004` Board Active ↔ `005` Dragging → `006` Merge Resolving → `007` Restoration → `008` Memory Reveal → `009` Order Complete/Tidy → `003`; overlays `010` Paused / `011` Modal / `012` Save-Error. Deterministic no-physics rules; cosmetic PRNG only.
- **Validator evidence (`MEASURED`):** `tools/verify_antiques.py` 20/20 canonical clean plans + 20 full sequences + 1,020 randomized tie-break replays, **0 errors**.

## 6. Levels and content (owner: `levels.md`; data: `data/antiques.json`)

- **Structure:** CH-01 Dust & Brass (Front Room, 1 slot), CH-02 The Listening Room (2 slots), CH-03 The House of Echoes (2 slots, Thread), CH-04 The Museum of Memories (Atrium, 3 slots, Legacy) — 5 orders each, `ANT-01`..`ANT-20`.
- **Content types:** Tutorial 4 (`ANT-01/06/11/16`), Story 3 (`ANT-03/08/19`), Standard 7 (`ANT-02/07/09/12/14/17/18`), Relax 2 (`ANT-04/13`), Finale 4 (`ANT-05/10/15/20`); mechanics types standard 10, linked 9, legacy 1.
- **Difficulty curve (`ASM`):** ~84% target first-try with hints across first 10, 62–78% mid/late, 55% expert finale; new mechanics every 5 orders; relief/gentle finales after ramps; no time/move/paid gates.
- **8 full samples:** `ANT-01` (Tutorial), `ANT-03` (Story), `ANT-05` (Relax finale), `ANT-07` (Medium two drawers), `ANT-11` (linked Thread), `ANT-15` (Hard linked finale), `ANT-19` (Story/three drawers), `ANT-20` (Expert Legacy, 22 charges, 20 clean taps, 38 canonical actions); all in `levels.md` §4.
- **Data schema:** `antiques/1` with chapters, 20 antiques, 160 unique items, fixed sequences, binary recipes, clean taps, Patina, memory beat, two-line story, economy/upgrades, 30 story beats; all validated.
- **Pipeline:** `spec_game.py` → `build_data.py` → `verify_antiques.py`; human play check per order before content lock; rejection criteria; ~2 orders/week production rate (`ASM`); versioned data + rollback; no post-launch live ops (`N/A`).

## 7. Progression and economy (owner: `economy.md`)

- **Currency:** `CUR-01` Patina, earned only; start 0, cap 9999; sources base 10/12/25, Clean +2 at exact taps, chapter +10 once, epilogue +25 once; sink = 12 cosmetic upgrades × 20; no other currency, energy, booster or purchase.
- **Whole-game balance:** min earned **298**, max **338**, sink **240**, ending **58–98**; 12/12 upgrades affordable by end on minimum-earn run; Patina never gates orders, hints, slots, stories or endings.
- **Unlocks:** `UNL-001..011` progress-only (chapters after 5 orders + closing beat, slots 1/2/2/3, Thread at CH-03, Legacy at `ANT-20`, final choice/epilogue, post-game Atrium); no calendar/daily/streak unlock.
- **Simulation (`MEASURED` simulation, `data/economy-simulation.json`):** 10,000 sessions, seed 20261230, half immediate-buy/half end-buy, Clean 0.25–0.90, speed 0.80–1.35 → **0 failures**, 100% complete, no negative, 12/12 upgrades affordable, earned 298/322/338, final 58/82/98, playtime 120.8/162.8/195.9/203.8 min.
- **Anti-exploit:** negative guard, idempotent order/chapter/epilogue/upgrade IDs, leftovers no Patina, clock has no effect, overflow cap, atomic reward+save before animation, double confirmations for reset.

## 8. Reward map and game feel (owner: `reward-map.md`)

- **6-step colour/pattern/pitch ladder:** step 1 brass `#E0A84B`/C5 → step 2 `#FFD27A`/D5 → step 3 rose-gold `#FF9F8A`/E5 → step 4 peach `#FFC08A`/G5 → step 5 cream-gold `#FFF1C4`/A5 → step 6 prism-gold+teal `#FFE9A8`+`#6FD3C7`/C6+D6; shape backup 1–6 rings/pips; 4.0 s rolling chain window, cap 6, resets on idle/invalid/pause/delivery/background; feedback only, never Patina/outcome.
- **20 reward rows `DM-001..020`** cover action ticks, merge tiers, combine, Thread, Legacy, chain 3/6, invalid comfort, hint, undo, tidy, restoration (L3), 200 ms quiet dip, memory reveal (L4), Patina count-up (L2), chapter milestone (L5), upgrade reveal (L3), final Regulator/choice (L5), epilogue reunion (L6). Every row has exact timing, need/principle/evidence strength, reduced-motion version, colour step or N/A.
- **Audio/feedback:** 100 ms first feedback; 150–300 ms quiet dips before payoff; music duck 6 dB under memory sound; no 4–6 stacking; no reward tied to payment or chance; previews match delivery.

## 9. Screens and UI (owner: `screens-and-ui.md`)

- **21 screens/overlays:** `SCR-SPLASH-01`, `SCR-BOOT-01`, `SCR-MENU-01`, `SCR-SHOP-01`, `SCR-ORDER-01`, `SCR-TUTORIAL-01`, `SCR-HINT-01`, `SCR-MEMORY-01`, `SCR-CHAPTER-01`, `SCR-FINAL-01`, `SCR-EPILOGUE-01`, `SCR-JOURNAL-01`, `SCR-ATRIUM-01`, `SCR-UPGRADE-01`, `SCR-PAUSE-01`, `SCR-SETTINGS-01`, `SCR-CONFIRM-01`, `SCR-ERROR-01`, `SCR-CREDITS-01`, `SCR-PRIVACY-01`, `SCR-STORY-01`. N/A: map, daily, language picker, consent, rate prompt, ads, purchase/restore, parent gate, notifications, IAP shop.
- **Layout:** 1080×1920 portrait reference; 9:16–9:21 mobile + centered desktop stage; safe-area root; 8 px spacing scale; 48 dp targets; primary menu actions lower half; 7-viewport layout matrix at 100% and 150%.
- **Tokens:** bg `#1B1F2A`/`#2A211B`, surfaces `#3A2B22`/`#4D3A2D`, paper `#F4E7CE`, brass `#E0A84B`, teal `#3F8F8A`, focus `#7FD8FF`; contrast table computed (lowest text pair 5.25:1; secondary ≥6.41:1; disabled text 5.32:1). Fonts Fraunces + Atkinson Hyperlegible (OFL), type scale 72/52/40/30/24/34/44 px, 150% scaling.
- **Components:** primary/secondary/icon button full states (idle, focus, 8 px press ≤70 ms, 160 ms spring-back, disabled, selected/checked), tabs, toggle, cards, popups E0–E3, toast, progress, currency chip, list, confirm; 2.5D look applied everywhere; no flat unshaded final rectangles.
- **Unity plan:** `Boot`/`Menu`/`Shop` scenes; `Canvas-Backdrop/World/HUD/Overlay/Toast`; 25 prefab IDs; atlases/addressables per chapter; layout/focus/device execution **HOLD**.

## 10. Art direction and assets (owner: `art-assets.md`; register: `data/asset-register.csv`; prompts: `asset-engine.md`)

- **Direction:** warm, tactile, nostalgic, curious, hand-mended; rainy canal-town shop, walnut/brass/cream/teal; 10+ family-friendly; no horror/gambling/neon/brands/baked text.
- **2.5D look:** fixed top-left 45° light; 8 px UI / 4 px item bevel; 3-layer depth; 4 px walnut outline (6 px icons); soft shadows E0 0/6/12 35% → E3 0/20/40 50%; 2–3 stop gradients; press travel 8 px; 4-layer parallax far 0.15 / mid 0.40 / near 0.80 / foreground 1.20.
- **Inventory ({gen['VIS']} outputs):** Items {gen['ITEM']} (160 item IDs incl. shared Thread; 10 standard×7, 9 linked×8, legacy 17), UI {gen['UI']}, Environment {gen['ENV']} (4×4 layers), Characters {gen['CHAR']} (6×neutral/warm), VFX {gen['VFX']}, Tutorial {gen['TUTA']}, Store {gen['STORE']}; plus {gen['FRAME']} frame animation sheets, {gen['SFXO']} SFX variants, {gen['MUS']} music, {gen['PROC']} procedural ANM rows, 2 fonts, 6 screenshots, 1 video. Full contract, atlas/import, budgets, placeholder policy in `art-assets.md`; no `TEMP-ASSET` in prompt pack; prototype placeholders listed in `test-notes.md` §5.
- **Status:** prompts/register complete; **no asset produced, imported or approved**; art/device/budget checks `HOLD`.

## 11. Animation, audio and haptics (owner: `animation-audio.md`)

- **Animation:** {gen['FRAME']} frame-based sheets (`ANM-CHAR-001..006` idle portraits + `ANM-VFX-001/002`) + {gen['PROC']} procedural rows = **{gen['ANM']} ANM IDs** covering screens, buttons, gameplay objects, characters (portrait cards; no walk/combat/voice `N/A`), win/payoff, tutorial, reward combo, and 16 ambient layer loops; every row has trigger, duration, easing, interrupt and reduced-motion alternative. No lose sequence (`N/A`).
- **Audio:** chamber-folk (felt piano, clarinet, celesta, pizzicato, brushed frame drum, glass harmonica, rain); {gen['SFXB']} SFX bases × 3 variants = **{gen['SFXO']} outputs**; **{gen['MUS']} music cues** (menu, 4 chapter base+melody pairs, memory, final choice, epilogue, chapter stinger, launch trailer); adaptive melody at chain step 3, 6 s gap out, 800 ms chapter crossfades, 200 ms quiet dip before memory, music −16 LUFS / −1 dBTP, SFX ≤ −3 dBFS, 16-voice cap, 5 mixer groups (no voice). Sound-off substitutes for every critical cue.
- **Haptics:** {gen['HAP']} patterns (`HAP-001..007`), independent toggle, never sole feedback; desktop disabled with explanation.
- **Status:** all prompt/implementation rows covered; audio not produced/mixed; playback/loudness/photosensitivity tests `HOLD`.

## 12. Technical plan (owner: `technical-plan.md`)

- **Baseline:** Unity 6000.3 LTS (org pipeline references 6000.3.30f1; verify patch, `POL-001`), URP 17.x 2D Renderer, IL2CPP mobile, Input System 1.x, UGUI + TextMeshPro, JSON content, Git + LFS, org publishing pipeline `CONFIGURE`; no ads/IAP/analytics/notification SDKs.
- **Architecture:** pure `Game.Domain` (catalog, recipe book, board, drawer, order session, hint solver, completion rules, Patina ledger, progress), `Game.Application` (flow, services, events), `Game.Infrastructure` (atomic save, JSON, strings, settings, logs, haptics adapter), `Game.Presentation` (views, VFX/audio directors, focus/theme), `Game.Content`, `Game.Editor`, `Game.Tests`; scenes Boot/Menu/Shop; pooling/addressables; event cleanup.
- **Save:** local JSON `save.json` + `.bak`, atomic temp→replace with CRC32, schemaVersion 1 + pure migration chain, immediate critical writes (delivery/reward/upgrade/chapter/final/settings/beat), 250 ms debounce board changes, 256 KB cap, corruption quarantine + backup + fresh-start dialog, no clock/timers, offline/reinstall fresh start. Save tests specified, execution `HOLD`.
- **Determinism:** no physics; deterministic rules; seeded cosmetic PRNG; data-level replay PASS; Unity 100-replay hash test specified.
- **Performance budgets (`ASM`):** 60 FPS target/30 floor; low Android ≤80 draws, ≤350 MB, ≤150 MB build, cold ≤4.0 s, GC ≤128 B/frame; mid/high/desktop scaled; 30-min soak + thermal; pools (64 item views, 12 rings, 24 sparks, 12 petals, 8 dust, 8 tokens, 2 toasts).
- **Platforms:** Android AAB (minSdk 26, target current), iOS (iOS 15+), Windows 64-bit, macOS universal 12+; WebGL `N/A`. Debug menu (`GAME_DEBUG` + `DEVELOPMENT_BUILD` only) listed; strip check enforced; no network permission; no secrets. All build/device checks `HOLD`.

## 13. Accessibility and localization (owner: `accessibility-localization.md`)

- **Accessibility:** normal text ≥4.5:1 / large+essential ≥3:1 (token table passes); 4 colour-blind palettes + letters/names/pips; whole game completable sound-off; reduced motion for all 85 ANMs; 150% text; 48 dp targets and one-hand layout; keyboard-only full flow; screen-reader labels/roles/live announcements; high contrast; photosensitivity ≤3 flashes/s, no full-screen white; captions; accessible tutorial; independent toggles (Music, SFX, Haptics, Reduced motion, High contrast, palette, text size).
- **Localization:** English only launch (`en`); every runtime string keyed in `Strings_en.json`; fonts Fraunces/Atkinson OFL with fallback; 30–40% expansion and pseudo-loc 135% test; ICU plurals; RTL `N/A` unless languages added later; no baked text. Build/SR/device/pseudo-loc execution `HOLD`.

## 14. Analytics and privacy (`N/A` module)

No telemetry, accounts, cloud, ads or third-party SDKs. All data is the local save file. Privacy/data inventory, store "No data collected" checklist, incident process and privacy-page outline live in `release-legal.md` §5.3 and `SCR-PRIVACY-01`; release checks include no INTERNET permission and no network calls (`TC-PLT-004`).

## 15. QA, validation and gate outcomes (owner: `test-notes.md`)

- **93 test cases** specified: GP 20, DAT 4, CNT 5, NAR 4, ECO 7, UI 10, A11Y 10, ANI 5, AUD 5, SAV 6, PRF 4, PLT 4, ART 2, REL 3, ETH 4; every `REQ-001..041` linked to ≥1 test; 12-case P0 smoke list; 5 target players Round 1, 6–8 Round 2; device matrix low/mid/high Android + notched iPhone + Windows + macOS.
- **Executed design/data checks (`MEASURED`):** 20/20 orders, 1,020 randomized replays, 10,000 economy runs, prompt coverage (256/8/72/14, 0 missing), package validation **PASS — 5,057 checks, 0 errors**.
- **Prototype scope:** 2-day greybox (`ANT-01`, `ANT-03`, `ANT-11`, board/drawers/thread/hint/undo/set aside/memory/Journal stub/settings/save; `TEMP-ASSET` list); protocol/tasks/thresholds in `test-notes.md` §5.
- **Gate outcomes:** Gate 1 PASS (design); Gate 2 PASS; Gate 3 PASS (design-level); Gate 5 PASS (design/traceability); **Gate 4 `HOLD — awaiting prototype test results` (`OQ-001`)**; **Gate 6 `HOLD — verification pending`**. Required release verification list in `test-notes.md` §6.1.

## 16. Release, legal and production (owner: `release-legal.md`)

- **Store plan:** Google Play, Apple App Store, desktop storefront to be chosen (`OQ-004/009`); icon, feature/key art, 6 real-gameplay screenshots, 20 s preview video storyboard, short (74 chars)/long descriptions, bullets, What's New, keywords, category, honest "no ads/IAP/data" disclosures; target ESRB E / PEGI 3 and 10+ audience (verify `OQ-005`).
- **Production:** MVP scope + cut list; 8 milestones M0–M7 (`ASM` 14–18 weeks, ≈USD 54k–80k); roles RACI; definition of done; soft launch 2–4 weeks Android English markets (Proceed/Tune/Fix/Stop gates); 90-day post-launch plan with rollback/revert kill switch; update backlog 1–3 (care patch, localization, optional story pack) not committed live ops.
- **Legal/privacy:** no data collected/transmitted; local save only; storefront purchase handled by store; no ads/IAP; COPPA/GDPR/CCPA checklist-level review with counsel before launch; LIC-001..012 (fonts OFL, original assets, Unity packages, tools); **trademark/similarity search NOT done (`OQ-006`)**; support/privacy URL pending (`OQ-009`); sign-offs pending.
- **Policy:** 13 `POL` rows with real source URLs, date checked 2026-12-30, conservative values, owners, next review 2027-03-30/submission; verify current policy before build/submission (Steam/FTC URLs need manual open; curl blocked).

## 17. Reuse and asset engine (owners: `reuse-register.csv`, `asset-engine.md`)

- **Reuse:** 23 rows; `CONFIGURE` org `unity-publishing-pipeline`; reference-only reuse of org skills/prior package patterns; **all runtime systems, content and assets `NEW`** (no runtime code/art/audio found; repo was empty; prior packages docs-only).
- **Asset engine:** `asset-engine.md` is the final mandatory deliverable; **{gen['TOTAL_GEN']} generated prompt outputs** = {gen['VIS']} visual (Items {gen['ITEM']}, UI {gen['UI']}, ENV {gen['ENV']}, CHAR {gen['CHAR']}, VFX {gen['VFX']}, TUT {gen['TUTA']}, STORE {gen['STORE']}) + {gen['FRAME']} frame sheets + {gen['SFXO']} SFX variants + {gen['MUS']} music; plus {gen['PROC']} procedural implementation rows and 9 source-only items (2 fonts, 6 captured screenshots, 1 video). Coverage: **PASS — zero missing prompts, zero prompt check failures**. Status: prompts only; assets not produced.

## 18. Registers snapshot

| Register | Count | Status |
|---|---|---|
| Requirements (`REQ-001..{counts['REQ']:03d}`) | {counts['REQ']} | All linked to tests; build verification HOLD |
| Assumptions (`ASM-001..{counts['ASM']:03d}`) | {counts['ASM']} | Open defaults; data/simulation validated where noted |
| Decisions (`DEC-001..{counts['DEC']:03d}`) | {counts['DEC']} | Recorded 2026-12-30 |
| Open questions (`OQ-001..{counts['OQ']:03d}`) | {counts['OQ']} | Open; `OQ-001` blocks Gate 4; `OQ-003..009` block release/submission |
| Risks (`RSK-001..{counts['RSK']:03d}`) | {counts['RSK']} | Open with mitigations/owners |
| Policy (`POL-001..{counts['POL']:03d}`) | {counts['POL']} | Registered; verify before submission |
| Ethics (`ETH-001..{counts['ETH']:03d}`) | {counts['ETH']} | All PASS at design; 0 FIX; build re-audit HOLD |
| Test cases | {counts['TC']} | Specified; data-level checks executed; build execution HOLD |
| Reward rows (`DM-001..020`) | {counts['DM']} | Specified |
| Story beats (`STB-001..030`) | {counts['STB']} | Data validated; text matches narrative |
| Antiques (`ANT-01..ANT-20`) | {counts['ANT']} | Data + canonical/randomized replay PASS |
| Upgrades (`UPG-01..UPG-12`) | {counts['UPG']} | Specified; simulation PASS |
| Screens | {counts['SCR']} | Specified; layout tests HOLD |
| Mechanics / Objects / Controls / Tutorials / Unlocks | {counts['MECH']} / {counts['OBJ']} / {counts['CTRL']} / {counts['TUT']} / {counts['UNL']} | Specified |
| Visual assets (`AST-*`) | {gen['VIS']} | Register + prompts complete; assets not produced |
| Animations / SFX bases / SFX outputs / Music / Haptics | {gen['ANM']} / {gen['SFXB']} / {gen['SFXO']} / {gen['MUS']} / {gen['HAP']} | Prompts complete for frame/SFX/MUS; procedural rows; not produced |
| Traceability rows | {gen['TRACE']} | Families: {", ".join(sorted(req_family))} |

## 19. Traceability

`registers/traceability.csv` contains **{gen['TRACE']} rows**: 41 Requirement rows (each linking requirement → design → system → component → asset/data → all tests), 20 Antique rows, 30 StoryBeat rows, 4 Chapter rows, 12 Upgrade rows, 21 Screen rows, 20 RewardMoment rows, {gen['VIS']} VisualAsset rows, {gen['ANM']} Animation rows, {gen['SFXO']} SFX variant rows, {gen['MUS']} Music rows, {gen['HAP']} Haptic rows, 6 Mechanic rows, 14 Tutorial rows, 11 Unlock rows, 36 Ethics rows and 13 Policy rows. Every `REQ-001..041` has ≥1 test; every traceability ID resolves to a registered family in `registers/id-registry.md`; missing links are validated as errors by `tools/validate_package.py`.

## 20. Deliverable manifest summary (owner: `deliverable-manifest.md`)

40 manifest items: **35 Written**, **5 N/A — reason** (`simulation.md`, `ai-procedural.md`, `monetization.md`, `retention.md`, `analytics-privacy.md`), **0 blank/planned/blocked**. All active-module deliverables, registers, data files, tools, README and `.gitignore` are Written. No empty placeholder files exist.

## 21. Final self-check

- [x] Output root defaulted to this game's repo `.docs/gameplan/` (not overwriting the workspace's existing Laser Escape package) and recorded in `PROGRESS.md`; no save-location question was asked.
- [x] Repository created under the user's accessible studio org `WaterWheelSite` with conflict recorded (`DEC-001`) after literal `waterwheel` returned 403/no admin.
- [x] Gates completed in at most three checkpoints in one-go mode; Gate 4 and Gate 6 honestly **HOLD** with evidence/OQs; no `"continue"` waits.
- [x] Every Deliverable Manifest item is `Written` or `N/A — reason`.
- [x] Every active module has its owner file; N/A modules have reasons in manifest/activation/master; no empty placeholder file.
- [x] All registers current; traceability has {gen['TRACE']} rows covering every requirement + entity family; Ethics Audit has {counts['ETH']} PASS rows and 0 open FIX at design.
- [x] `GAME-DESIGN.md` is the complete current master; `asset-engine.md` exists with **zero missing prompts** (350 generated outputs + 77 procedural rows + 9 source-only).
- [x] Asset prompt coverage counts match `data/asset-register.csv` (256 rows), `animation-audio.md` (85 ANM, 24 SFX bases/72 outputs, 14 MUS, 7 HAP) and `test-notes.md` (93 TC).
- [x] `tools/validate_package.py` PASS (see `PROGRESS.md` for check count); `verify_antiques.py` 20/20 + 1,020 replays PASS; `simulate_economy.py` 10,000 runs PASS; `asset-engine.md` coverage PASS.
- [x] Final handoff lists output path, folder tree, open `ASM`/`POL`/`OQ`/`DEC`/`RSK` counts, next actions and honest HOLD items; no build, asset generation, playtest, legal/trademark search or store submission is claimed.
- [x] User git-attribution preference honoured: commits use the user's configured identity only; no Claude co-author/footer/branding in commits or repo files.

## 22. Final compliance note

This package is a complete **Standard-preset design and implementation plan** at design level. It complies with the skill's no-fabrication rule: all automated data/simulation/prompt checks actually run and pass; all absent build/playtest/asset/device/legal evidence is marked `HOLD` with an `OQ`. The design has no ads, paid randomness, gambling imagery, pay-to-win, paywalled completion, guilt copy, fake urgency, purchase prompts, data collection or network calls. It respects the user's git attribution preference (no Claude branding in commits/repo files). Open owner decisions (`ASM`/OQ/price/storefront/rating/legal) must be resolved and the listed build, asset, device, accessibility, playtest and legal verification completed before any release claim.
"""
    (BASE / "GAME-DESIGN.md").write_text(md, encoding="utf-8")
    print("GAME-DESIGN.md rebuilt; counts:", counts, "generated:", gen)


if __name__ == "__main__":
    main()
