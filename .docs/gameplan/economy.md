# Progression and Economy — Antique Shop Merge — The Shop of Forgotten Things

Owner module: `modules/progression-and-economy.md`. Order rewards and cost numbers are also stored in `data/antiques.json` → `economy` and `data/economy.json`; simulation code is `tools/simulate_economy.py`; output is `data/economy-simulation.json` (`MEASURED` simulation evidence). Ethics rules are owned by `references/ethics.md`.

## 1. Progression goals and player choices

- **Moment-to-moment goal:** mend the active antique(s), optionally finish at the Clean tap count for +2 Patina, and read the memory it holds.
- **Chapter goal:** complete all 5 orders in a room, watch/skip the closing beat, open the next room and add active order slots/recipe mechanics.
- **Whole-game goal:** restore all 20 antiques, fill the Atrium, uncover the Voss family story, choose where to place the Regulator (`CHOICE-01A` by the window / `CHOICE-01B` over the workbench), and watch the epilogue reunion.
- **Player choices:** which available order to start/resume; which of up to 1/2/2/3 orders to keep active or Set Aside; whether to chase Clean Mend; when/which optional cosmetic upgrade to buy; final Regulator placement; whether to replay any Journal memory. No choice can make the game unwinnable, and no choice is sold for money.

## 2. Currency / resource table

| Currency ID | Name | Purpose | Sources | Sinks | Starting balance | Cap | Psych rationale |
|---|---|---|---|---|---|---|---|
| `CUR-01` | Patina | Cosmetic shop-restoration currency only; never gates orders, hints, stories, slots or endings | Order completion base (10 standard / 12 linked / 25 legacy); Clean Mend bonus +2; chapter closing bonus +10 once; epilogue bonus +25 once | 12 cosmetic upgrades `UPG-01`..`UPG-12` at 20 Patina each; no other sink | 0 | 9999 | Ownership and self-expression; earned by play, never sold (Heuristic for ownership; premium/no-purchase by DEC-005) |

No other currency, resource, energy, life, booster, paid gem, loot box or timed generator exists. **Patina is not purchasable** and has no real-money equivalent.

**Patina formula (authoritative):**

`OrderPatina = base(type) + (2 if drawerTapsAtDelivery == cleanTaps else 0)`, with `base(standard)=10`, `base(linked)=12`, `base(legacy)=25`; `cleanTaps = 8 / 9 / 20`.
`ChapterBonus = +10` once per chapter, posted after the fifth order when its closing beat is first viewed or skipped.
`EpilogueBonus = +25` once, posted after the final choice and epilogue first view/skip.
`WholeGameMin = 298`, `WholeGameMax = 338`, `TotalSink = 240`, `EndingMin = 58`, `EndingMax = 98`.

## 3. Full-game balance (all 20 orders, whole game)

All values are earned Patina; `Cum min` assumes **no** Clean bonuses, `Cum max` assumes **every** Clean bonus. Order time is the `ASM` base from the economy model (standard 6.5 min, linked 8.0 min, legacy 14.0 min).

| Order | Chapter | Type | Base | Clean + | Chapter + | Epilogue + | Cum min | Cum max | Base time (ASM) | Unlock / note |
|---|---|---|---|---|---|---|---|---|---|---|
| `ANT-01` | CH-01 | standard | 10 | 0–2 | 0 | 0 | 10 | 12 | 6.5 min | Start; Front Room; slots 1 |
| `ANT-02` | CH-01 | standard | 10 | 0–2 | 0 | 0 | 20 | 24 | 6.5 min | After `ANT-01` |
| `ANT-03` | CH-01 | standard | 10 | 0–2 | 0 | 0 | 30 | 36 | 6.5 min | Clean tracking tutorial |
| `ANT-04` | CH-01 | standard | 10 | 0–2 | 0 | 0 | 40 | 48 | 6.5 min | Set Aside tutorial |
| `ANT-05` | CH-01 | standard | 10 | 0–2 | 10 | 0 | 60 | 70 | 6.5 min | Chapter 1 finale → `STB-007` → CH-02 |
| `ANT-06` | CH-02 | standard | 10 | 0–2 | 0 | 0 | 70 | 82 | 6.5 min | CH-02; slots 2; Listening Room |
| `ANT-07` | CH-02 | standard | 10 | 0–2 | 0 | 0 | 80 | 94 | 6.5 min | Two-drawer practice |
| `ANT-08` | CH-02 | standard | 10 | 0–2 | 0 | 0 | 90 | 106 | 6.5 min | Two-drawer practice |
| `ANT-09` | CH-02 | standard | 10 | 0–2 | 0 | 0 | 100 | 118 | 6.5 min | Two-drawer ramp |
| `ANT-10` | CH-02 | standard | 10 | 0–2 | 10 | 0 | 130 | 150 | 6.5 min | Chapter 2 finale → `STB-014` → CH-03 |
| `ANT-11` | CH-03 | linked | 12 | 0–2 | 0 | 0 | 142 | 164 | 8.0 min | CH-03; House of Echoes; Keepsake Thread |
| `ANT-12` | CH-03 | linked | 12 | 0–2 | 0 | 0 | 154 | 178 | 8.0 min | Linked practice |
| `ANT-13` | CH-03 | linked | 12 | 0–2 | 0 | 0 | 166 | 192 | 8.0 min | Relax order |
| `ANT-14` | CH-03 | linked | 12 | 0–2 | 0 | 0 | 178 | 206 | 8.0 min | Linked ramp |
| `ANT-15` | CH-03 | linked | 12 | 0–2 | 10 | 0 | 200 | 230 | 8.0 min | Chapter 3 finale → `STB-021` → CH-04 |
| `ANT-16` | CH-04 | linked | 12 | 0–2 | 0 | 0 | 212 | 244 | 8.0 min | CH-04; Atrium; slots 3 |
| `ANT-17` | CH-04 | linked | 12 | 0–2 | 0 | 0 | 224 | 258 | 8.0 min | Three-drawer practice |
| `ANT-18` | CH-04 | linked | 12 | 0–2 | 0 | 0 | 236 | 272 | 8.0 min | Three-drawer ramp |
| `ANT-19` | CH-04 | linked | 12 | 0–2 | 0 | 0 | 248 | 286 | 8.0 min | Story before finale |
| `ANT-20` | CH-04 | legacy | 25 | 0–2 | 10 | 25 | 298 | 338 | 14.0 min | Legacy finale → `STB-027/028/029/030` |
| **Total** | | | **233** | **0–40** | **40** | **25** | **298** | **338** | **151.0 min (no speed factor)** | Whole-game balance closes exactly |

**Pacing checks**
- **No forced grind:** every order is a self-contained restoration with a fixed reward; no repeatable farming loop exists. Total content is 20 unique orders.
- **No soft lock:** Patina never unlocks orders, hints, slots, recipes, Journal pages or endings. Even with 0 Patina, all 20 orders and all 30 story beats are completable.
- **No negative balance:** purchases are disabled unless `balance >= 20`; the ledger commits with a guard; the 10,000-run simulation recorded zero negative balances.
- **No dead end:** after any spend, the remaining story orders still award Patina; minimum whole-game earnings (298) exceed total sink (240) by 58.
- **Free-player completion:** no purchases exist. Every upgrade can be bought by the end of a minimum-earning run (298 ≥ 240, 12/12 upgrades), and all are cosmetic; the story is never gated by Patina.
- **Optional-spender path:** `N/A — no purchases, no premium currency, no paid hints or boosters (DEC-005).` Revenue is the one-time purchase price before play; nothing in the economy is sold.
- **Endowed progress / visible progress:** Patina starts at 0 (giving currency would be unearned); visible progress is endowed instead through the shop's first open order card and the 0/20 Atrium shelf count. The midpoint Chapter 2 completion (`STB-014`) and Chapter 3 reveal (`STB-021`) act as progress landmarks. The next unlock is always shown as a shelf/room preview, not a countdown.

## 4. Unlock schedule

No unlock depends on real-world calendar time, notifications, streaks or spending. "Day 1 / Day 7 / Day 30" below are illustrative play-time equivalents: the game can be completed in one or two sittings (median ≈2.7 h) and nothing punishes returning later.

| Unlock ID | Feature / room / mechanic | Unlock condition | Cost | What the player sees before unlock | Psych purpose |
|---|---|---|---|---|---|
| `UNL-001` | CH-01 Front Room, `ANT-01`..`ANT-05`, 1 active slot, Journal | Start of new game | 0 | New Game/Continue on menu; sealed shop door | Clear starting point; curiosity |
| `UNL-002` | Free Hint, 10-step Undo, Pause, Settings | Start of new game | 0 | Bottom action bar | Autonomy; safety |
| `UNL-003` | Clean Mend tracking (+2 Patina) | Before `ANT-03`; taught by `TUT-008` | 0 | Order card badge "Clean at 8" | Optional mastery; no pressure |
| `UNL-004` | Set Aside / Resume order | Before `ANT-04`; taught by `TUT-009` | 0 | Button visible and enabled after prompt | Declutter autonomy |
| `UNL-005` | Atrium cosmetic track `UPG-01`..`UPG-03` (Front Room) | Start of CH-01 (purchasable when balance ≥ 20) | 20 Patina each | Room preview cards with "20 Patina" and exact visual preview | Ownership; self-expression |
| `UNL-006` | CH-02 Listening Room, `ANT-06`..`ANT-10`, 2 active slots, `UPG-04`..`UPG-06` | Complete `ANT-01`..`ANT-05` and view/skip `STB-007` | 0 | Chapter-1 closing overlay and locked double doors in Atrium | Chapter closure; next-step preview |
| `UNL-007` | CH-03 House of Echoes, `ANT-11`..`ANT-15`, Keepsake Thread rule, `UPG-07`..`UPG-09` | Complete `ANT-06`..`ANT-10` and view/skip `STB-014` | 0 | Stair door and ledger reveal in Chapter 2 closing | Novelty; midpoint momentum |
| `UNL-008` | CH-04 Atrium, `ANT-16`..`ANT-19`, 3 active slots, `UPG-10`..`UPG-12` | Complete `ANT-11`..`ANT-15` and view/skip `STB-021` | 0 | Atrium doors in Chapter 3 closing; `STB-022` opening | Awe; ownership |
| `UNL-009` | Legacy order `ANT-20` (Legacy Assembly, 22 charges) | Complete `ANT-16`..`ANT-19` | 0 | Empty central pedestal with a Voss nameplate | Mastery; culmination |
| `UNL-010` | Final choice `CHOICE-01A/B` and epilogue `STB-030` | Complete `ANT-20` and view/skip `STB-027`/`STB-028` | 0 | Closing overlay "Where will Elliot set the Regulator?" | Autonomy; closure |
| `UNL-011` | Post-game Atrium, Journal replay, remaining cosmetic upgrades | View/skip `STB-030` | 0 | Epilogue final line "Where shall we put it?" and open Atrium | Completion; gentle loop, no pressure |

**Day equivalents:** Day 1 (first 20–30 min): `UNL-001`..`UNL-005` and likely `UNL-006`; Day 3–7 equivalent (by 60–90 min): CH-03 and most of CH-04 (`UNL-007`/`UNL-008`); Day 30 equivalent (30 days later, any play time): nothing is missed, expired or locked — the player resumes at the saved boundary and can finish `UNL-009`..`UNL-011`. There are no daily rewards, streaks or calendar-gated features.

## 5. Upgrades, collection and restoration tree

All 12 upgrades are **cosmetic**, cost **20 Patina**, have max level **1**, require only the chapter to be unlocked (not owned currency), and never change rules, rewards, hints, slots or endings. The real choice is which room to beautify first; the preview shows the exact result before purchase.

| Upgrade | Room / chapter | Cost | Prerequisite | Effect (visible world change) | Free-player time to earn (ASM) | Trade-off / choice |
|---|---|---|---|---|---|---|
| `UPG-01` Brass Wall Sconces | Front Room / CH-01 | 20 | CH-01 unlocked | Two warm brass sconces on the Front Room walls | First upgrade affordable after `ANT-02` (~13 min min-earn) | Cosmetic; choosing it delays another cosmetic |
| `UPG-02` Restored Shop Sign | Front Room / CH-01 | 20 | CH-01 unlocked | Polished Voss & Ember sign with lit brass border | ~2 orders (~13 min) | Cosmetic |
| `UPG-03` Window Velvet Drape | Front Room / CH-01 | 20 | CH-01 unlocked | Patina-teal velvet drape at the front window | ~2 orders (~13 min) | Cosmetic |
| `UPG-04` Gramophone Lamp | Listening Room / CH-02 | 20 | CH-02 unlocked | Amber lamp beside the gramophone | ~2 orders (~14–16 min) | Cosmetic |
| `UPG-05` Sheet-Music Wall | Listening Room / CH-02 | 20 | CH-02 unlocked | Framed sheet-music prints with abstract notation | ~2 orders | Cosmetic |
| `UPG-06` Listening Chair | Listening Room / CH-02 | 20 | CH-02 unlocked | Restored burgundy velvet chair | ~2 orders | Cosmetic |
| `UPG-07` Lantern Stair | House of Echoes / CH-03 | 20 | CH-03 unlocked | Three hanging brass lanterns in the stairwell | ~2 orders (~16 min) | Cosmetic |
| `UPG-08` Archive Cabinet Glass | House of Echoes / CH-03 | 20 | CH-03 unlocked | Glass doors and brass labels on archive cabinets | ~2 orders | Cosmetic |
| `UPG-09` Writing Desk Inlay | House of Echoes / CH-03 | 20 | CH-03 unlocked | Brass cipher inlay on the writing slope | ~2 orders | Cosmetic |
| `UPG-10` Glass Dome Polish | Atrium / CH-04 | 20 | CH-04 unlocked | Cleaner dome ribs and dawn sparkle | ~2 orders (~16 min) | Cosmetic |
| `UPG-11` Dawn Pendant Lights | Atrium / CH-04 | 20 | CH-04 unlocked | Warm pendant lights around the cabinet ring | ~2 orders | Cosmetic |
| `UPG-12` Memory Thread Canopy | Atrium / CH-04 | 20 | CH-04 unlocked | Soft teal-gold threads strung between cabinets | ~2 orders | Cosmetic |
| **Total** | | **240** | | 12 visible cosmetic changes | Minimum-earn run ends with 58 Patina | No gameplay power; no purchase |

**Collection/restoration tree:** the 20 antique shelf slots in the Atrium unlock automatically as their orders complete (not bought). The Journal pages are automatic. The only optional tree is the 12-node cosmetic star above (three per room). The final choice (`CHOICE-01A/B`) changes the Regulator's Atrium placement and one epilogue line, not any currency or access.

## 6. Anti-exploit and integrity

| Risk | Rule / handling | Test |
|---|---|---|
| Negative balance | `TrySpend` requires `balance >= cost`; atomic ledger write; UI disables purchase one below threshold; invariant `balance >= 0` asserted in save load and tests | TC-ECO-001..003 |
| Double reward / double claim | Order completion keyed by `ANT` ID; chapter bonus keyed by `CH` ID; epilogue keyed once; upgrade purchase keyed by `UPG` ID; second request returns existing result without credit | TC-ECO-004, TC-GP-014 |
| Double deliver / rapid taps | Input queue drops duplicate delivery during restoration; order locks on first valid deliver; reward commit occurs before animation | TC-GP-014, TC-ECO-004 |
| Extra-tap farming | Extra drawer taps produce leftovers that are tidied with **no** Patina; Clean +2 is awarded only at exact `cleanTaps`; no other per-tap reward | TC-ECO-005, TC-GP-007 |
| Clock manipulation | No daily rewards, timers, energy, offline earnings or real-time streaks exist; device clock does not affect any economy value | TC-ECO-006 |
| Interrupted claim / app killed | Reward ledger and save commit atomically before the restoration animation; on relaunch the order is either uncompleted (replayable) or completed with reward posted exactly once; no half-posted state | TC-SAV-001..004 |
| Save tampering | Single-player offline game; no competitive or purchase integrity to protect. Save includes schema + checksum; tampered/corrupt data falls back to backup or fresh save with warning; debug menu stripped from release | TC-SAV-002..005 |
| Overflow | Balance capped at 9999; per-order gain ≤ 27; chapter/epilogue flags prevent repeat credit | TC-ECO-007 |
| Dominant strategy / inflation | One currency, fixed rewards, no repeatable orders, cosmetic-only sinks; no item or market to inflate; clean play is the only skill bonus (+2, capped once per order) | Simulation; TC-ECO-002 |
| New Game reset | Requires confirmation + second explicit reset; wipes save including Patina/upgrades/Journal; cannot be triggered from gameplay | TC-UI-006, TC-SAV-006 |

## 7. Whole-game balance evidence (economy simulator, `MEASURED`)

`python tools/simulate_economy.py` ran **10,000 sessions** (seed `20261230`), half "buy immediately when affordable" and half "buy at the end", with Clean probability uniform 0.25–0.90 and speed factor uniform 0.80–1.35 on the `ASM` base times. Results are saved in `data/economy-simulation.json`:

| Metric | Result |
|---|---|
| Runs / failures | 10,000 / **0** |
| All 20 orders completed | **100%** |
| No negative balance | **PASS** (minimum balance observed 0 at purchase boundaries; final min 58) |
| All 12 upgrades affordable by end | **PASS** (100% of runs; both strategies) |
| Patina earned | min **298**, median **322**, max **338** |
| Patina spent | 240 in all runs |
| Final balance | min **58**, median **82**, max **98** |
| Play time (base model) | min **120.8 min**, median **162.8 min**, P90 **195.9 min**, max **203.8 min** |
| Soft locks / dead ends | **0** |
| Economy simulator pass | **PASS** (simulation only; not a playtest of fun or real players) |

**Interpretation:** with cosmetic-only sinks and 100% order accessibility, the economy cannot soft-lock. The simulation is a deterministic balance check, not evidence of player enjoyment; the `ASM` time/speed assumptions are validated only in playtest (`OQ-001`).

## 8. Psych rationale and evidence

| Progression element | Need served | Principle | Evidence strength | Notes |
|---|---|---|---|---|
| Patina earned by restoring orders | Competence, ownership | Self-determination (autonomy/competence); ownership | Research (ownership partly Heuristic) | Player earns currency by visible craft, not payment or chance |
| Clean Mend optional +2 | Competence | Mastery / optimal challenge; reward prediction error | Limited / Heuristic | Small, optional, truthful; no penalty for missing it |
| Cosmetic-only upgrade tree | Autonomy, self-expression, ownership | Self-determination; visible world change | Heuristic | 12 choices, previews match delivery, no gameplay power |
| Chapter rooms and 20 shelf slots | Completion, ownership | Goal gradient; endowed-ish visible progress; Zeigarnik/closure | Limited / Heuristic | 0/20 counter from first restore; each chapter opens a new room |
| Journal of 20 memories | Relatedness, curiosity | Narrative transportation; collection | Limited / Heuristic | Replayable, skippable, no daily pressure |
| Final display choice (`CHOICE-01A/B`) | Autonomy, relatedness | Self-determination; identity expression | Limited / Heuristic | Both endings warm; neither gates content |
| No energy/timers/daily/streaks | Calm (anti-pressure) | Ethical engagement; no FOMO or punishment for absence | Research (for autonomy-supportive design) / Heuristic | Absence costs nothing; clear stopping points |

## 9. Acceptance criteria

- [x] Every currency, source and sink has an ID (`CUR-01`, formulas, `UPG-01`..`UPG-12`) and a test case (TC-ECO-001..007).
- [x] Whole-game balance table is complete through `ANT-20` and closes (min 298 / max 338 / sink 240 / ending 58–98).
- [x] Free-player completion is verified at data/simulation level: no purchase exists, no order is gated by Patina, all 12 cosmetics affordable by end.
- [x] Negative balances, double claims, clock manipulation, interrupted claims and overflow are handled.
- [x] Unlock schedule shows Day 1, Day 7 and Day 30 equivalents; no real-time gating exists.
- [x] Simulator run count (10,000) and pass criteria meet the Standard preset ("if economy exists") and are reported as `MEASURED` simulation results; no soft locks, no negative balances, intended time-to-unlock distribution recorded.
- [x] Every progression mechanic has a Psych Rationale and evidence strength.
- [x] No progression rule violates ethics rules 1–5: no paid randomness, no gambling look-alike, no fake urgency, no pay-to-win, no paywalled completion; no real-money purchases exist.

**Compliance note:** 10,000-run simulation PASS with 0 failures; economy is cosmetic-only and offline. No human playtest has validated time/pacing yet (Gate 4 HOLD, `OQ-001`).
