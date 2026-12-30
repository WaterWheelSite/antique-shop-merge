# Level and Content Design — Antique Shop Merge — The Shop of Forgotten Things

Owner module: `modules/level-content-design.md`. Mechanics rules are owned by `mechanics.md`; story beats by `narrative.md`; reward feedback by `reward-map.md`; asset IDs by `art-assets.md`. Machine-readable content: `data/antiques.json` (schema `antiques/1`), generated from `tools/spec_game.py`; validator: `tools/verify_antiques.py`.

## 1. Structure

- **Chapters:** 4 — `CH-01 Dust & Brass` (Front Room), `CH-02 The Listening Room`, `CH-03 The House of Echoes`, `CH-04 The Museum of Memories` (Atrium).
- **Content units:** 5 antique orders per chapter → **20 launch orders** (`ANT-01`..`ANT-20`). Each order is one complete 4–14 minute restoration unit with exactly one memory beat.
- **Total launch content:** 20 orders, 20 memory beats + 4 chapter openings + 4 chapter closings + 1 final choice + 1 epilogue = **30 story beats** (`STB-001`..`STB-030`), 160 gameplay item definitions, 12 cosmetic upgrades, 4 shop rooms, 1 final display choice with two epilogues.
- **Estimated full play time:** 2.0–3.4 h (simulation median **162.8 min**, P90 **195.9 min**, min **120.8 min**, max **203.8 min**; `MEASURED` in the 10,000-run economy simulation, based on `ASM` base minutes 6.5/8.0/14.0 per standard/linked/legacy order; validate in playtest).
- **Active order slots:** 1 in `CH-01`, 2 in `CH-02` and `CH-03`, 3 in `CH-04` (`ASM-006`).
- **No energy, lives, timers, star gates or paid unlocks.** Every order is always completable with free hints, undo, set aside and restart.

### Content types (exact counts)

| Type | Definition | Count | Orders |
|---|---|---|---|
| `Tutorial` | Introduces a mechanic in a safe setting; tutorial prompts active; no timer | 4 | `ANT-01` (core), `ANT-06` (two drawers), `ANT-11` (Keepsake Thread), `ANT-16` (three drawers) |
| `Story` | A key reveal or character turn; the memory beat is the centrepiece | 3 | `ANT-03` (Ada's camera note), `ANT-08` (Wren & Owen), `ANT-19` (Iris's mother) |
| `Standard` | Practises known rules with a new antique chain; no brand-new verb | 7 | `ANT-02`, `ANT-07`, `ANT-09`, `ANT-12`, `ANT-14`, `ANT-17`, `ANT-18` |
| `Relax` | Consolidation order with no new rule pressure; low cognitive load, calm pacing | 2 | `ANT-04`, `ANT-13` |
| `Finale` | Chapter-closing order that consolidates the chapter's mechanic and unlocks the closing beat | 4 | `ANT-05`, `ANT-10`, `ANT-15`, `ANT-20` (Legacy Assembly) |
| `Bonus/spectacle` | Not used in launch scope | 0 | `N/A — no bonus mode; every order is part of the story` |
| `Daily puzzle` / `Endless` / `Sandbox` | Not part of this game | 0 | `N/A — no daily, endless or sandbox mode (Retention module N/A)` |

**Mechanics type (separate from content type):** `standard` recipe (10 charges, 8 clean taps) for `ANT-01..ANT-10`; `linked` recipe (11 charges, 9 clean taps, Keepsake Thread) for `ANT-11..ANT-19`; `legacy` recipe (22 charges, 20 clean taps, two linked sub-antiques) for `ANT-20`.

**Relief after ramps:** `ANT-04` (Relax) follows the first standard ramp; `ANT-05` is a gentle chapter finale; `ANT-10` consolidates two-drawer play before the midpoint reveal; `ANT-13` (Relax) follows the Thread introduction and hard ramp; `ANT-19` (Story, familiar linked recipe) precedes the `ANT-20` finale. New mechanics arrive at `ANT-01`, `ANT-06`, `ANT-11`, `ANT-16` and `ANT-20`, never faster than every 5 orders.

## 2. Difficulty curve (sawtooth, `ASM` targets to validate in playtest)

| Order range | Tier | New element | Target first-try completion | Avg. time (ASM) | Moves / time limit | Psych target | Notes |
|---|---|---|---|---|---|---|---|
| `ANT-01` | Tutorial | Merge & Mend, drawer, deliver | 95% | 6.5 min | None / none | "I get it"; confidence | Single order, prompts, 8 taps, 7 merges |
| `ANT-02` | Easy | No new rule; new art/names | 92% | 6.0 min | None | Repetition without boredom | Hint/undo tutorial (`TUT-007`) |
| `ANT-03` | Easy / Story | Clean Mend target; first family clue | 90% | 6.0 min | None | Curiosity; mastery | `TUT-008` clean bonus; `STB-004` |
| `ANT-04` | Medium / Relax | Set Aside; optional Patina/upgrade intro | 88% | 6.5 min | None | Calm autonomy | `TUT-009`; no new recipe rule |
| `ANT-05` | Easy finale | Chapter 1 consolidation; closing beat | 90% | 5.5 min | None | Warm closure, pride | Relief finale; first room complete |
| `ANT-06` | Tutorial / Easy | Two active drawers; `TUT-010` | 86% | 7.0 min | None | Planning begins | `ANT-06` + `ANT-07` can share board |
| `ANT-07` | Medium | Shared-board clutter management | 78% | 7.5 min | None | Focus, order | Two names with similar colours distinguished by labels |
| `ANT-08` | Medium / Story | `TUT-011` recipe transparency; memory payoff | 78% | 7.5 min | None | Relatedness | Chapter 2 midpoint warmth |
| `ANT-09` | Medium | Faster two-drawer interleaving | 74% | 8.0 min | None | Competence | Hints remain unlimited |
| `ANT-10` | Hard-ish finale | Chapter 2 consolidation + midpoint reframe | 75% | 8.0 min | None | Relief + revelation | `STB-014` reframes Elias's absence |
| `ANT-11` | Tutorial / Medium | Keepsake Thread; `A3+B3→U`, `U+Thread→F` | 78% | 8.0 min | None | Novelty, "aha" | `TUT-012`; thread at fixed tap 5 |
| `ANT-12` | Medium | Linked recipe with writing-slope theme | 74% | 7.5 min | None | Mastery | Thread shared; no new verb |
| `ANT-13` | Relax | Linked consolidation, lower pressure | 82% | 7.0 min | None | Calm curiosity | No new rule; `STB-018` |
| `ANT-14` | Medium / Hard | Linked + two drawers; lighthouse clue | 70% | 8.5 min | None | Focus, discovery | Thread at tap 5; hint names socket |
| `ANT-15` | Hard finale | Linked chapter finale; Atrium reveal | 68% | 9.0 min | None | Pride + awe | `STB-020/021`; two drawers |
| `ANT-16` | Tutorial / Medium | Three active drawers; `TUT-013` | 72% | 9.0 min | None | Planning, autonomy | Atrium opens; Set Aside encouraged |
| `ANT-17` | Medium / Hard | Three drawers, linked, room to breathe | 66% | 9.0 min | None | Competence | Calliope order; no new mechanic required |
| `ANT-18` | Hard | Three drawers, linked, longer attention | 62% | 9.0 min | None | Focus | Typewriter; hint/hold thread planning |
| `ANT-19` | Hard / Story | Familiar linked recipe before finale | 65% | 8.0 min | None | Relatedness, quiet before climax | `STB-026` Iris's mother; no new rule |
| `ANT-20` | Expert finale | Legacy Assembly: two linked sub-antiques + final combine | 55% | 14.0 min | None | Mastery, completion, awe | `TUT-014`; 22 charges, 20 clean taps; `STB-027/028` |

**Curve rationale:** first 10 orders average ≈84% target first-try completion (with unlimited hints), mid/late game 62–78%, finale 55% (never a pay gate; hints solve any stuck point). Targets are `ASM` and must be replaced with playtest data. Difficulty comes from recipe complexity and board triage, never from time pressure, randomness or resource scarcity.

## 3. Content unit specification and data format

**File:** `data/antiques.json`, schema version `antiques/1`. Every field below is validated by `tools/verify_antiques.py` and `tools/validate_package.py`.

| Field | Rule |
|---|---|
| `schema` | Must equal `antiques/1` |
| `game` | Exact game title |
| `board` | `{columns: 7, rows: 9, cells: 63}` |
| `thread` | `{id: "ITM-THREAD-01", name: "Keepsake Thread"}` |
| `chapters[]` | Exactly 4, IDs `CH-01`..`CH-04`, each with `title`, `room`, `active_slots` (1/2/2/3), `mechanic`, `openingBeat`, `closingBeat`, `antiques` (5 IDs) |
| `antiques[]` | Exactly 20, IDs `ANT-01`..`ANT-20` in order, each with: `id`, `chapter`, `order`, `type` (`standard`/`linked`/`legacy`), `name`, `finalName`, `owner`, `recipient`, `basePatina`, `cleanTaps`, `memoryBeat`, `finalItem`, `items[]`, `drawerSequence[]`, `recipes[]`, `story` |
| `items[]` | All gameplay items for that order: `id` (for example `ITM-ANT01-A1`), unique across the game, `name` non-empty, `lane`, `tier`, `role`; final item ID ends `-F` and is last |
| `drawerSequence[]` | Exact fixed sequence; length 10 standard / 11 linked / 22 legacy; every ID belongs to this order or is `ITM-THREAD-01`; deterministic, no duplicates beyond the allowed pattern |
| `recipes[]` | Binary recipes: each has exactly 2 input IDs and 1 output ID; inputs/outputs must exist in the order's items plus shared thread; output must not be a tier-1 item; every final item reachable |
| `cleanTaps` | 8 standard / 9 linked / 20 legacy; canonical plan must use exactly this many drawer taps and end in `deliver` |
| `basePatina` | 10 standard / 12 linked / 25 legacy |
| `memoryBeat` | Must resolve to an `STB` in `story.beats` and have exactly two lines |
| `story` | Two-sentence or " / "-split text; matches `data/antiques.json` and `narrative.md` |
| `economy` | Currencies, rewards, upgrade cost, 12 upgrades (`UPG-01`..`UPG-12`), clean taps, drawer charges; all upgrade IDs unique, cost 20 |
| `story.beats[]` | Exactly 30 beats `STB-001`..`STB-030`; each has `id`, `chapter`, `kind`, `screen`, `lines` (len 2), `maxTwoLines: true` |

**Validation (all automated):** unique ID; allowed type; chapter membership and order sequence; in-bounds item IDs; no overlapping `(lane,tier)` IDs; final recipe reachability; canonical clean plan completes with exactly `cleanTaps`; full drawer sequence also completes (leftovers allowed); 50 randomized tie-break merge orders per antique all complete; every recipe input/output exists; every story beat has two lines; every `memoryBeat` resolves; every `basePatina` matches type; no missing fields.

**Small data example (`ANT-11`, abridged):**

```json
{
  "id": "ANT-11", "chapter": "CH-03", "order": 11, "type": "linked",
  "name": "The Cartographer's Compass", "finalName": "Cartographer's Compass",
  "basePatina": 12, "cleanTaps": 9, "memoryBeat": "STB-016", "finalItem": "ITM-ANT11-F",
  "drawerSequence": ["ITM-ANT11-A1","ITM-ANT11-B1","ITM-ANT11-A1","ITM-ANT11-B1","ITM-THREAD-01",
                     "ITM-ANT11-A1","ITM-ANT11-B1","ITM-ANT11-A1","ITM-ANT11-B1","ITM-ANT11-A1","ITM-ANT11-B1"],
  "recipes": [
    {"inputs":["ITM-ANT11-A1","ITM-ANT11-A1"],"output":"ITM-ANT11-A2"},
    {"inputs":["ITM-ANT11-B1","ITM-ANT11-B1"],"output":"ITM-ANT11-B2"},
    {"inputs":["ITM-ANT11-A2","ITM-ANT11-A2"],"output":"ITM-ANT11-A3"},
    {"inputs":["ITM-ANT11-B2","ITM-ANT11-B2"],"output":"ITM-ANT11-B3"},
    {"inputs":["ITM-ANT11-A3","ITM-ANT11-B3"],"output":"ITM-ANT11-U"},
    {"inputs":["ITM-ANT11-U","ITM-THREAD-01"],"output":"ITM-ANT11-F"}
  ]
}
```

## 4. Example content — 8 fully specified orders (Standard sample requirement: 5–10)

Conventions: all boards are the same 7×9 grid; "empty layout" means all 63 cells empty at start, with the draw dock above the board. No order has a move/time limit or star rating. "Star thresholds" are replaced by the optional **Clean Mend** tap target (+2 Patina); there is no penalty for missing it. `VM` = verified canonical action count from `tools/verify_antiques.py` (drawer taps + merges + 1 deliver); all 8 and all other 12 orders pass the validator.

### 4.1 `ANT-01` — The 5:10 Mantel Clock (Tutorial, Easy, standard)

- **Goal:** build `Mantel Clock Case` (A3) and `Clock Movement` (B3), combine to `5:10 Mantel Clock`, deliver to order card. **Layout:** empty 7×9 board; one Parts Drawer dock; active slots 1. **Objects:** A lane `Cracked Walnut Case → Repaired Case → Mantel Clock Case`; B lane `Tarnished Gear → Gear Pair → Clock Movement`; drawer sequence `A1,B1` ×5. **Limits:** none. **Clean target:** 8 taps (+2 Patina); base 10 Patina; VM = 16 (8 taps, 7 merges, 1 deliver).
- **Intended solution:** tap 4×A1 and 4×B1 over 8 drawer taps; merge A1 pairs→A2→A3 (3 merges); merge B1 pairs→B2→B3 (3 merges); merge A3+B3→final; deliver. **Teaching purpose:** core rules and delivery. **Expected time:** 6.5 min `ASM`. **Memory:** `STB-002`. **Psych rationale:** competence from the first complete loop; clear cause/effect (Heuristic). **Format fit:** validates against `antiques/1`.

### 4.2 `ANT-03` — The Bellows Camera (Story, Easy, standard)

- **Goal:** `Camera Body` (A3) + `Lens Assembly` (B3) → `Bellows Camera`. **Layout:** empty board; one drawer; slots 1. **Objects:** `Torn Bellows → Patched Bellows → Camera Body`; `Cloudy Lens → Polished Lens → Lens Assembly`; sequence `A1,B1` ×5. **Limits:** none. **Clean target:** 8 taps (+2); base 10; VM = 16. **Intended solution:** same canonical 8-tap, 7-merge plan as `ANT-01` using camera IDs. **Teaching purpose:** clean bonus (`TUT-008`) and first family clue. **Expected time:** 6.0 min. **Memory:** `STB-004` (Ada and Elias; "what's unfinished"). **Psych rationale:** curiosity and narrative promise rewarded immediately (Limited). **Format fit:** two lanes, three tiers, memory beat resolves.

### 4.3 `ANT-05` — The Blue Ribbon Locket (Finale, Easy/Relax, standard)

- **Goal:** `Locket Shell` (A3) + `Portrait Hinge` (B3) → `Blue Ribbon Locket`. **Layout:** empty board; one drawer; slots 1; last order of CH-01. **Objects:** `Scratched Silver Case → Polished Locket Case → Locket Shell`; `Faded Portrait → Restored Portrait → Portrait Hinge`; sequence ×5. **Limits:** none. **Clean target:** 8 taps; base 10; VM = 16. **Intended solution:** canonical 8-tap standard plan. **Teaching purpose:** consolidation and chapter closure; no new rule. **Expected time:** 5.5 min. **Memory:** `STB-006`; closing `STB-007`. **Psych rationale:** calm closure and pride before the next room opens (Heuristic). **Format fit:** chapter finale; after delivery unlocks `STB-007` and CH-02.

### 4.4 `ANT-07` — The Rain Barrel Gramophone (Standard, Medium, standard)

- **Goal:** `Brass Horn` (A3) + `Crank & Needle` (B3) → `Rain Barrel Gramophone`. **Layout:** shared 7×9 board; two drawers (`ANT-06` and `ANT-07` may both be active); slots 2. **Objects:** `Warped Horn → Reshaped Horn → Brass Horn`; `Dusty Turntable → Oiled Turntable → Crank & Needle`; sequence ×5. **Limits:** none. **Clean target:** 8 taps; base 10; VM = 16. **Intended solution:** keep each order's items grouped by label; complete `ANT-07` with the standard 8-tap plan; or complete `ANT-06` first to free space. **Teaching purpose:** two-order planning without a new recipe; landing rule and Set Aside. **Expected time:** 7.5 min. **Memory:** `STB-010`. **Psych rationale:** autonomy in choosing which order to finish; manageable cognitive load (Heuristic). **Format fit:** shared-board multi-order test case TC-GP-015.

### 4.5 `ANT-11` — The Cartographer's Compass (Tutorial/Linked, Medium, linked)

- **Goal:** build `Compass Case` (A3) + `Compass Dial` (B3) → `Open Compass` (U); add `Keepsake Thread` → `Cartographer's Compass`; deliver. **Layout:** empty or shared board; one or two drawers; slots 2 (CH-03). **Objects:** `Dented Brass Case → Burnished Case → Compass Case`; `Stiff Needle → Balanced Needle → Compass Dial`; shared `Keepsake Thread`; `Open Compass`; final `Cartographer's Compass`. Drawer sequence: `A1,B1,A1,B1,T,A1,B1,A1,B1,A1,B1` (11 charges). **Limits:** none. **Clean target:** 9 taps (+2); base 12; VM = 18 (9 taps, 8 merges, 1 deliver). **Intended solution:** tap 9 times (4×A1, 4×B1, 1×Thread; thread arrives on tap 5); merge A→A2→A3 and B→B2→B3; A3+B3→`Open Compass`; `Open Compass`+Thread→final; deliver. Extra 2 charges leave 1×A1+1×B1, tidied on completion with no Patina. **Teaching purpose:** Keepsake Thread rule (`TUT-012`); stop at the Clean count. **Expected time:** 8.0 min. **Memory:** `STB-016`. **Psych rationale:** novelty/curiosity plus a clear "one thing missing" socket (Limited). **Format fit:** linked recipe: `A3+B3→U`, `U+Thread→F`; thread tap at position 5.

### 4.6 `ANT-15` — The Glass-Plate Projector (Finale, Hard, linked)

- **Goal:** `Projector Body` (A3) + `Glass-Plate Carrier` (B3) → `Open Projector` (U); + Thread → `Glass-Plate Projector`; deliver and view the Atrium reveal. **Layout:** shared 7×9 board; two drawers (`ANT-14` and `ANT-15` may both be active); slots 2. **Objects:** `Cracked Wooden Hood → Repaired Hood → Projector Body`; `Brittle Film Gate → Freed Gate → Glass-Plate Carrier`; shared Thread; `Open Projector`; final. Sequence 11 charges as linked pattern. **Limits:** none. **Clean target:** 9 taps; base 12; VM = 18. **Intended solution:** use hint to sequence thread and U; complete `ANT-15` with 9-tap linked plan; if board feels crowded, Set Aside `ANT-14`. **Teaching purpose:** combine two known rules (two drawers + Thread) with no new verb; chapter climax. **Expected time:** 9.0 min. **Memory:** `STB-020`; closing `STB-021`. **Psych rationale:** mastery and narrative awe; peak before chapter milestone (Heuristic). **Format fit:** linked recipe; chapter finale trigger.

### 4.7 `ANT-19` — The Velvet Opera Glasses (Story, Hard, linked)

- **Goal:** `Opera Glass Barrel` (A3) + `Hinge & Bridge` (B3) → `Open Opera Glasses` (U); + Thread → `Velvet Opera Glasses`; deliver. **Layout:** shared board; up to three drawers in CH-04 (slots 3); `ANT-19` available after `ANT-18`. **Objects:** `Worn Velvet Barrel → Rewrapped Barrel → Opera Glass Barrel`; `Cloudy Lens → Clarified Lens → Hinge & Bridge`; shared Thread; `Open Opera Glasses`; final. Sequence 11 charges. **Limits:** none. **Clean target:** 9 taps; base 12; VM = 18. **Intended solution:** with three drawers, Set Aside any not being mended; build A/B to A3/B3, U, thread, final; deliver. **Teaching purpose:** story payoff with mature board triage before the legacy finale; no new rule so load stays fair. **Expected time:** 8.0 min. **Memory:** `STB-026`. **Psych rationale:** relatedness (Iris's mother) and calm mastery before the final test (Limited/Heuristic). **Format fit:** linked recipe; three-slot shared board.

### 4.8 `ANT-20` — The Voss Family Regulator (Finale, Expert, legacy)

- **Goal:** build two linked sub-antiques: `Cased Regulator` (S1 = U1 + Thread from A/B lanes) and `Heart Movement` (S2 = U2 + Thread from C/D lanes), then combine `S1+S2 → Voss Family Regulator`; deliver, view memory, make final choice. **Layout:** shared board; up to three drawers (slots 3); `ANT-20` available after `ANT-19`. **Objects:** A lane `Split Mahogany Case → Joined Case → Regulator Case`; B lane `Broken Pendulum → Balanced Pendulum → Pendulum Assembly`; C lane `Cracked Enamel Dial → Restored Dial → Regulator Dial`; D lane `Worn Escapement → Tempered Escapement → Heart Movement`; shared Thread; `Open Regulator Case` (U1); `Open Heart Movement` (U2); `Cased Regulator` (S1); `Heart Movement` (S2); final `Voss Family Regulator`. Drawer sequence: 11-charge A/B linked pattern followed by 11-charge C/D linked pattern (22 charges; threads at taps 5 and 16). **Limits:** none. **Clean target:** 20 taps (+2); base 25; VM = 38 (20 taps, 17 merges, 1 deliver). **Intended solution:** tap first 11 charges and build A3/B3→U1→+T→S1; tap next 9 (to total 20; C/D 4 each + second Thread) and build C3/D3→U2→+T→S2; combine S1+S2→final; deliver. Remaining 1×A1+1×B1 from the first block are tidied (no Patina); extra 2 charges of C/D are tidied if tapped. **Teaching purpose:** all rules together; Legacy Assembly (`TUT-014`); final choice. **Expected time:** 14.0 min. **Memory:** `STB-027`; closing `STB-028`; final choice `STB-029`; epilogue `STB-030`. **Psych rationale:** mastery, ownership and emotional culmination; peak-end (Heuristic/Limited). **Format fit:** legacy recipe; `verify_antiques.py` 20-tap clean plan passes.

## 5. Content pipeline

- **Authoring:** `tools/spec_game.py` is the single source of truth for orders, lanes, recipes, drawer sequences, memory text and Patina. `tools/build_data.py` writes `data/antiques.json` and `data/economy.json`. In Unity, the same JSON is loaded into `AntiqueCatalog` ScriptableObjects/POCOs and validated at build time; designers edit data, not scene objects.
- **Automated validation:** `python tools/verify_antiques.py` must pass 20/20 with canonical clean plans, full sequences, 50 randomized tie-break replays per order and full-sequence randomized replays. It checks IDs, types, charges, clean taps, recipe closure, story beats and two-line text.
- **Human play check per order (before content lock):** designer playthrough at 100% and 150% text, sound off, reduced motion, two drawers active; verify the order reads clearly, the hint matches the intended next step, the memory text is two lines and the memory is recorded in the Journal; record actual completion time and errors.
- **Rejection criteria:** unsolvable or unreachable final; clean plan longer than `cleanTaps` or uses a different tap count; hint returns an illegal or unhelpful action; order exceeds 14 minutes in repeated playtests or feels like filler; two orders in a row share the same visual motif without a story reason; text exceeds two lines or is not age-appropriate; any mechanism that requires spending, luck, timers or a paid hint; memory text mismatch; duplicate item ID.
- **Production rate estimate (`ASM`):** one complete antique order (6–8 item arts + final art, two-line memory, data, validation, test) takes ≈2–3 designer/artist days for standard/linked and ≈4 days for legacy → **2 orders per week** for a small art/design pair; 20 orders ≈ 10–12 weeks including iteration, consistent with `release-legal.md` milestones.
- **Versioning and rollback:** `schema` field `antiques/1`; save stores `contentVersion` and `schemaVersion`. Content updates are additive or patch-only; a bad order can be rolled back by swapping the data package to the previous version while keeping save IDs stable. No live content server; updates ship as app updates.
- **Quality bar for release:** 20/20 validator PASS; all 20 orders human-played; all 30 story beats seen; no P0/P1 defects; hint coverage 100% in PlayMode; playtest difficulty targets within agreed tolerance; all asset prompts produced and final assets reviewed on device.

## 6. Post-launch content

`N/A — premium one-off with no live ops, events or content cadence (Monetization and Retention modules are NOT APPLICABLE).` Post-launch work is limited to bug fixes, accessibility/localization patches, store rating updates and optional paid expansion content only if separately approved through a new `DEC` and `OQ`. No timed events, daily puzzles, battle passes or energy systems are planned.

## 7. Acceptance checklist

- [x] Every order (`ANT-01`..`ANT-20`) has an ID, content type, mechanics type, memory beat, clean tap target, Patina value and canonical intended solution.
- [x] 20/20 orders pass the automated canonical + randomized replay validator (`MEASURED`, `verify_antiques.py`).
- [x] The 8 sample orders required by the Standard preset are specified in full (Tutorial, Story, Relax, Medium, Linked, Hard finale, Expert finale, Legacy).
- [x] Every hint action is generated from the same recipe data; no hint requires a purchase.
- [x] Difficulty curve shows ramps, relief orders and new mechanics spaced at least 5 orders apart.
- [x] No order requires a paid hint, purchase, energy or luck.
- [x] Relax orders have no fail state (the whole game has no fail state).
- [x] Target durations are labelled `ASM`; playtest validation is pending (`OQ-001`).
- [x] All orders are checked for solvability, soft locks and broken data at data level; Unity PlayMode checks remain `HOLD`.

**Compliance note:** all 20 orders are original; data validator passed 20/20 with zero errors. No live-ops, daily, bonus or paid-content mode is included. Human playtest of duration and clarity has not been executed (Gate 4 HOLD).
