#!/usr/bin/env python3
"""Authoritative 93 test cases for Antique Shop Merge (Standard preset)."""
from __future__ import annotations

ALL = "Android/iOS/Windows/macOS"
MOBILE = "Android/iOS"
DESKTOP = "Windows/macOS"
T = []


def t(tid, reqs, entities, area, pre, steps, expected, typ, prio, platforms=ALL):
    T.append({"id": tid, "reqs": reqs.split() if isinstance(reqs, str) else reqs, "entities": entities, "area": area,
              "pre": pre, "steps": steps, "expected": expected, "type": typ, "priority": prio, "platforms": platforms})


# ---------------------------------------------------------------- Gameplay (20)
t("TC-GP-001", "REQ-001 REQ-013", "ANT-01; ITM-ANT01-A1/A2/A3/B1/B2/B3", "Gameplay - merge grammar",
  "New game, ANT-01 active, empty board",
  "Tap drawer twice (A1,B1); spawn two more A1 and two more B1; merge A1+A1, B1+B1, then A2+A2, B2+B2",
  "A1+A1->A2, B1+B1->B2, A2+A2->A3, B2+B2->B3; each result replaces one input cell and clears the source; tier/recipe matches data/antiques.json",
  "automated", "P0")
t("TC-GP-002", "REQ-001 REQ-004", "ANT-01; ITM-ANT01-A3/B3/F", "Gameplay - assembly",
  "Board holds A3 and B3 for ANT-01",
  "Drag A3 onto B3; then tap final antique and tap Deliver button",
  "A3+B3 produces 5:10 Mantel Clock (ITM-ANT01-F); delivery opens restoration/memory; order state becomes Completed exactly once", "automated", "P0")
t("TC-GP-003", "REQ-001 REQ-002", "ANT-01; ANT-02; ITM-ANT01-A1/B1; ITM-ANT02-A1", "Gameplay - invalid merges",
  "ANT-01 and ANT-02 active; fragments A1 from each on board",
  "Drop ANT-01 A1 on ANT-01 B1; drop ANT-01 A1 on ANT-02 A1; drop A1 on A2; drop on occupied non-recipe cell; drop outside board",
  "Every invalid attempt is refused with no state change; item returns to origin; toast names the matching rule; combo resets; no cost or punishment", "automated", "P1")
t("TC-GP-004", "REQ-001 REQ-010", "ANT-11; ITM-ANT11-A3/B3/U/F; ITM-THREAD-01", "Gameplay - linked recipe",
  "ANT-11 active; A3, B3 and Keepsake Thread on board",
  "Merge A3+B3; verify Open Compass U; attempt Thread on A3 only; merge U+Thread",
  "A3+B3 -> ITM-ANT11-U Open Compass; only U+Thread -> ITM-ANT11-F; Thread does not merge with A3/B3 directly or with other orders' assemblies; hint names socket + Thread", "automated", "P0")
t("TC-GP-005", "REQ-003 REQ-012", "ANT-01; OBJ-002", "Gameplay - standard drawer",
  "ANT-01 active, empty board",
  "Tap drawer 10 times, recording spawn IDs and charge badge; restart order and tap exactly 8 times; complete and deliver; repeat with 9 taps then complete",
  "Spawn order is A1,B1 x5; badge counts 10->0; 8 taps give 4xA1+4xB1 and earn +2 Clean; 9 taps complete without Clean (+0) and leftover tidies; 11th tap shows empty-drawer feedback; no random output", "automated", "P0")
t("TC-GP-006", "REQ-003 REQ-010", "ANT-11; OBJ-002; ITM-THREAD-01", "Gameplay - linked drawer",
  "ANT-11 active, empty board",
  "Tap drawer all 11 times and record sequence; restart and complete with exactly 9 taps; deliver",
  "Sequence is A1,B1,A1,B1,Thread,A1,B1,A1,B1,A1,B1; Thread appears only at tap 5; 9 taps produce 4A1+4B1+1Thread and Clean +2; 11 taps still complete with leftovers tidied and no Patina", "automated", "P0")
t("TC-GP-007", "REQ-003 REQ-011", "ANT-20; OBJ-002; ITM-ANT20-A1..D3; ITM-ANT20-U1/U2/S1/S2/F", "Gameplay - legacy drawer",
  "ANT-20 active (after ANT-19), empty board, 3 slots",
  "Tap drawer 22 times and record sequence/thread positions; restart and complete with exactly 20 taps: build A3/B3, U1+Thread->S1; C3/D3, U2+Thread->S2; combine S1+S2->F; deliver",
  "Sequence is linked A/B (thread at tap 5) + linked C/D (thread at tap 16); 20 taps produce 5A1,5B1,4C1,4D1,2Threads; S1+S2 -> ITM-ANT20-F; Clean +2 awarded at exactly 20 taps; leftovers 1A1+1B1 tidy with no Patina; 38 canonical actions", "automated", "P0")
t("TC-GP-008", "REQ-002 REQ-003", "OBJ-001; OBJ-002; OBJ-003", "Gameplay - board and landing",
  "ANT-01 active, empty 7x9 board",
  "Tap drawer once; record landing cell; drag next spawn to a chosen empty cell; place item on occupied cell without recipe; fill cells near bottom-right and tap drawer again",
  "First spawn lands at row 1 col 7, then row 1 col 6; dragged drawer spawns at chosen cell; occupied non-recipe refused; one item per cell; board is 7x9=63 cells; no item ever leaves 63 cells", "automated", "P0")
t("TC-GP-009", "REQ-006", "OBJ-013; ANT-01; ANT-11; ANT-20", "Gameplay - hint accuracy",
  "Reachable states for ANT-01, ANT-11, ANT-20 including empty board, mid-lanes, U without Thread, final on board",
  "Tap Hint in each state; verify highlighted source/target and callout text; repeat 20 times",
  "Hint returns a legal action in priority order: deliver final, then legal merge, then spawn from drawer; highlights match callout; never auto-executes; unlimited taps; no purchase or cap", "automated", "P0")
t("TC-GP-010", "REQ-006", "OBJ-013; SCR-HINT-01", "Gameplay - hint lifecycle",
  "ANT-01 active with hint showing",
  "Tap Hint; before acting tap Hint again; then perform the suggested action; trigger another hint and press Back",
  "Repeated Hint recomputes same next action without stacking overlays; after the action hint clears; Back closes hint only; board input resumes; no state change from hint", "automated", "P1")
t("TC-GP-011", "REQ-006 REQ-032", "ANT-01..ANT-20; OBJ-013", "Gameplay - hint reachability",
  "All 20 antiques; canonical clean plans; random legal states from replay generator",
  "For each reachable state, call HintSolver; execute returned action unless deliver; repeat until final delivered; run 100 states per order",
  "Hints never return an illegal action; following hints always reaches completion for all 20 orders; defensive Restart hint never appears in reachable states; runs deterministic", "automated", "P0")
t("TC-GP-012", "REQ-007 REQ-032", "OBJ-001..003; CTRL-07", "Gameplay - undo and determinism",
  "ANT-01 active; make 12 board actions (spawns, moves, merges)",
  "Undo 10 times; attempt 11th; undo a spawn and check drawer charge/taps; compare state hash after replaying same action log 100 times",
  "Undo reverses exactly the last 10 actions including drawer charge/tap count; disabled at empty stack; no cost; 100 replays of same log produce identical state hashes", "automated", "P0")
t("TC-GP-013", "REQ-004 REQ-005 REQ-007", "OBJ-010; OBJ-011; ANT-07", "Gameplay - set aside and restart",
  "CH-02; ANT-07 active with A2, B1, drawer at 5 taps; ANT-06 also active",
  "Set Aside ANT-07; verify its cells clear and ANT-06 items remain; resume ANT-07; verify multiset/taps restored; Restart Order and confirm; cancel once",
  "Set Aside preserves ANT-07 item multiset, drawer taps and final items; no Patina/order loss; resume restores into deterministic free cells; Restart resets only that order after confirmation; cancel changes nothing", "automated", "P1")
t("TC-GP-014", "REQ-004 REQ-022", "OBJ-009; OBJ-010; CUR-01", "Gameplay - idempotent delivery",
  "ANT-01 final antique on board; Patina recorded",
  "Deliver final; during restoration tap Deliver/Next repeatedly; reload save and call delivery again for same order",
  "Order completes once; Patina posted once; second and later requests are no-ops; Journal page count stays 1; no duplicate animation reward; save shows Completed with base (and clean if earned) only once", "automated", "P0")
t("TC-GP-015", "REQ-009 REQ-013", "OBJ-011; ANT-06; ANT-07; ANT-16..18", "Gameplay - active slots",
  "CH-01, CH-02, CH-03, CH-04 saves",
  "In each chapter try to activate more orders than the slot limit; set one aside and start another; check board permits items from all active orders",
  "Active slot limit is 1 in CH-01, 2 in CH-02/CH-03, 3 in CH-04; attempts beyond limit are disabled with explanation; Set Aside frees a slot; board holds up to 3 orders' items without cross-merging", "automated", "P0")
t("TC-GP-016", "REQ-004 REQ-016 REQ-037", "CH-01; ANT-01..ANT-10; STB-002..014", "Gameplay - chapters 1-2 flow",
  "Fresh save",
  "Complete ANT-01..ANT-05 using hints where needed, dismiss memories, view/skip STB-007; repeat for ANT-06..ANT-10 and STB-014",
  "Orders unlock sequentially; CH-02 opens only after STB-007; 2 slots in CH-02; chapter bonus +10 once; Journal has 10 pages; all states persist across restart", "manual", "P0")
t("TC-GP-017", "REQ-004 REQ-010 REQ-016", "CH-03; ANT-11..ANT-15; STB-016..021", "Gameplay - chapter 3 flow",
  "Save at start of CH-03",
  "Complete ANT-11..ANT-15 with linked recipes; deliver; after ANT-15 view/skip STB-021",
  "Thread rule works for all 5 linked orders; CH-04 opens after STB-021; chapter bonus +10 once; Journal has 15 pages; no soft lock with 2 drawers", "manual", "P0")
t("TC-GP-018", "REQ-004 REQ-011 REQ-015 REQ-037", "CH-04; ANT-16..ANT-20; STB-022..030; CHOICE-01A/B", "Gameplay - full finale flow",
  "Save at start of CH-04; or full fresh-save run",
  "Complete ANT-16..ANT-19 with 3 slots; complete ANT-20 legacy; view/skip STB-027/028; choose CHOICE-01A, view epilogue; replay final choice from Journal as CHOICE-01B; view epilogue",
  "ANT-20 completes with two sub-antiques; final choice cannot be skipped/defaulted; CHOICE-01A places Regulator by window and shows matching epilogue line; replay CHOICE-01B updates placement and line with no reward/erase; epilogue +25 once; all 20 Journal pages", "manual", "P0")
t("TC-GP-019", "REQ-008", "TUT-001..006; ANT-01", "Gameplay - core tutorial",
  "Fresh save tutorial flag false; replay from Settings available",
  "Follow TUT-001..006 to complete ANT-01; start new game and skip tutorial at TUT-002; replay tutorial from Settings on completed save",
  "Prompts advance one idea at a time; Skip works from first prompt and persists tutorialComplete; returning-player auto-skip offered; replay uses sandbox copy and does not change real inventory/Patina/Journal", "manual", "P1")
t("TC-GP-020", "REQ-008 REQ-026", "TUT-007..014; ANT-02/03/04/06/08/11/16/20", "Gameplay - tutorial coverage and assist",
  "Saves reaching each tutorial trigger; keyboard and reduced motion on",
  "Trigger TUT-007..014 in order; make 3 invalid merges in a row; use Hint and Undo; complete one turn with reduced motion and 150% text",
  "Every prompt appears at correct first order; wrong input nudges gently and after 3 invalid attempts adds specific rule sentence + Hint pulse once; Skip reachable; 150% text fits; reduced motion shows static prompts; no ad/purchase prompt", "manual", "P1")

# ---------------------------------------------------------------- Data (4)
t("TC-DAT-001", "REQ-013 REQ-029 REQ-032", "data/antiques.json; ITM-*", "Data - schema and IDs",
  "Repository data files generated",
  "Run python tools/verify_antiques.py (static validation) and parse data/antiques.json",
  "Schema antiques/1 valid; 4 chapters x 5 orders = 20; 160 unique item IDs + shared thread; 10/11/22 charges; 8/9/20 clean taps; 30 story beats with exactly 2 lines; 12 upgrades unique at cost 20; zero errors", "automated", "P0")
t("TC-DAT-002", "REQ-001 REQ-003 REQ-032", "ANT-01..ANT-20; data/antiques.json", "Data - canonical replay",
  "data/antiques.json present",
  "Run python tools/verify_antiques.py canonical section; inspect per-order clean counts and final items",
  "20/20 canonical plans use exactly cleanTaps (8/9/20), every merge matches recipes, every plan ends with deliver of finalItem; 0 errors (MEASURED)", "automated", "P0")
t("TC-DAT-003", "REQ-032", "ANT-01..ANT-20; tools/verify_antiques.py", "Data - stress replay",
  "data/antiques.json present",
  "Run full-sequence replays and 50 randomized tie-break replays per order (1020) via verify_antiques.py",
  "All 20 full sequences complete with leftovers allowed; all 1020 randomized replays complete; 0 errors (MEASURED)", "automated", "P0")
t("TC-DAT-004", "REQ-030 REQ-032", "GAME-CONTENT-01; data/antiques.json", "Data - Unity loader validation",
  "Unity project exists with JsonCatalogLoader",
  "Load valid antiques.json in EditMode; load corrupt fixtures (missing recipe, unknown item, bad cleanTaps, duplicate ID); call loader",
  "Valid data loads into AntiqueCatalog with 20 orders; each corrupt fixture is rejected with specific ValidationReport error; game cannot enter shop on invalid content; no crash", "automated", "P0")

# ---------------------------------------------------------------- Content (5)
t("TC-CNT-001", "REQ-013", "CH-01..CH-04; ANT-01..ANT-20", "Content - structure counts",
  "levels.md and data/antiques.json",
  "Count chapters, orders per chapter, content types, mechanics types and item definitions",
  "4 chapters, 5 orders each, 20 total; content type counts Tutorial 4, Story 3, Standard 7, Relax 2, Finale 4; mechanics standard 10, linked 9, legacy 1; 160 unique item IDs", "automated", "P1")
t("TC-CNT-002", "REQ-014 REQ-029", "STB-001..STB-030", "Content - story beats",
  "narrative.md and data/antiques.json",
  "Compare every STB row in narrative.md with data story beats; check line count and chapter mapping",
  "30 beats match by ID, chapter, kind and two lines; every antique memoryBeat resolves; opening/closing IDs match; skip flags correct (29 skippable, STB-029 required choice)", "automated", "P1")
t("TC-CNT-003", "REQ-037", "ANT-01/03/05/07/11/15/19/20", "Content - sample completeness",
  "levels.md section 4",
  "Review each of 8 full sample specs for goal, layout, objects, limits, clean target, solution, teaching purpose, expected time, memory and psych rationale",
  "All 8 samples contain every required field; each solution matches data/antiques.json and validator counts; tutorial/easy/medium/hard/expert/relax/finale coverage present", "manual", "P2")
t("TC-CNT-004", "REQ-016 REQ-013", "CH-01..CH-04; MECH-001..004", "Content - curve and cadence",
  "levels.md section 2",
  "Review difficulty table and new-mechanic cadence against order order list",
  "New mechanics appear at ANT-01, 06, 11, 16, 20 (>=5 orders apart); relief orders ANT-04, ANT-13 and gentle finales present; no time/move/paid gates; target success ranges recorded as ASM", "manual", "P2")
t("TC-CNT-005", "REQ-013 REQ-020", "data/antiques.json; economy.json", "Content - data integrity",
  "Repository data files",
  "Check final item order/type/basePatina mapping; check upgrades count/cost/chapter; check no duplicate item/upgrade IDs",
  "Every finalItem is last item and ends -F; basePatina 10/12/25 by type; 12 upgrades at 20 Patina, 3 per chapter; no duplicate IDs; no placeholder text", "automated", "P1")

# ---------------------------------------------------------------- Narrative (4)
t("TC-NAR-001", "REQ-014 REQ-017 REQ-029", "STB-001..STB-030; SCR-MEMORY-01; SCR-STORY-01", "Narrative - skip and replay",
  "Mid-game save with some beats seen",
  "Play an order; skip memory card; check Journal; replay chapter opening and memory from Journal; skip another beat",
  "Skip records beat as skipped and still unlocks Journal page and rewards; replay shows same two lines with no rewards; every beat except STB-029 skippable; Journal replay count increments locally only", "manual", "P1")
t("TC-NAR-002", "REQ-014 REQ-017", "OBJ-015; SCR-JOURNAL-01; ANT-01..ANT-20", "Narrative - Journal pages",
  "Completed save (or progressively completed)",
  "Open Journal; inspect each of 20 pages; verify owner, recipient, restored item art, two-line memory; check 4 chapter headers",
  "20 pages unlock in order; each shows correct final art, owner -> recipient and exact two-line memory; locked pages show silhouette + name; 4 chapter headers show opening/closing replay; progress n/20 correct", "manual", "P1")
t("TC-NAR-003", "REQ-015 REQ-016", "CHOICE-01A; CHOICE-01B; SCR-FINAL-01; SCR-EPILOGUE-01; SCR-ATRIUM-01", "Narrative - final choice",
  "Save after ANT-20 memory; STB-028 shown",
  "On SCR-FINAL-01 verify Continue disabled; select A, confirm; observe Regulator placement, Atrium and epilogue line; replay from Journal and select B",
  "No default/timer; A puts Regulator by window and shows museum line; B puts it over workbench and shows workshop line; both lead to same epilogue STB-030 and post-game; replay changes only placement/line and does not alter currency, pages or upgrades", "manual", "P0")
t("TC-NAR-004", "REQ-018 REQ-014", "STB-001..STB-030; CHARACTERS CAST-01..CAST-06", "Narrative - continuity and tone",
  "narrative.md complete",
  "Read all 30 beats and cast table; verify every mystery box plant/recall/answer; check content against 10+ tone rules",
  "All four mystery boxes have plant/recall/answer; every character has want/flaw/change; no guilt, shame, panic, gore, profanity or blame; ending is hopeful reunion; two lines per beat confirmed", "manual", "P1")

# ---------------------------------------------------------------- Economy (7)
t("TC-ECO-001", "REQ-019", "CUR-01; UPG-01..UPG-12", "Economy - sources and sinks",
  "Fresh save",
  "Record Patina after each order (clean and non-clean), chapter closing, epilogue; buy every upgrade",
  "Start 0; base 10/12/25 by type; Clean +2 only at exact cleanTaps; chapter +10 once; epilogue +25 once; upgrades deduct 20 each; no other source or sink; cap 9999", "automated", "P0")
t("TC-ECO-002", "REQ-019 REQ-021", "CUR-01; ANT-01..ANT-20; UPG-01..UPG-12", "Economy - whole-game balance",
  "Simulation run (10,000 sessions) and ledger table",
  "Compare economy.md table row sums with data/economy.json; run simulate_economy.py; inspect JSON output",
  "Total earned 298-338, spent 240, final 58-98; 10,000 runs, 0 failures; all 20 completed; no negative; 12/12 upgrades affordable in all runs; min 298 >= 240; pass=true (MEASURED simulation)", "automated", "P0")
t("TC-ECO-003", "REQ-020 REQ-022", "CUR-01; UPG-01; SCR-UPGRADE-01", "Economy - upgrade boundaries",
  "Saves with Patina 19, 20, 21; upgrade unowned",
  "Open UPG-01 at each balance; attempt purchase; check balance, ownership and save",
  "At 19 button disabled with 'Need 1 more Patina', no purchase; at 20 purchase enabled, debit 20, balance 0, owned once; at 21 purchase leaves 1; balance never negative; preview matches applied change", "automated", "P0")
t("TC-ECO-004", "REQ-022", "CUR-01; OBJ-014; order/chapter/epilogue flags", "Economy - idempotency",
  "Save with Patina 100; one upgrade owned; ANT-01 completed",
  "Invoke BuyUpgrade(UPG-01) again; re-deliver ANT-01; re-enter CH-01/CH-02 closing overlays; reload/replay epilogue; send rapid duplicate confirm taps",
  "No duplicate debit or credit; balances and ownership unchanged on duplicates; rapid taps debounced 300 ms; chapter/epilogue bonuses never re-awarded; no exception", "automated", "P0")
t("TC-ECO-005", "REQ-012 REQ-022", "OBJ-002; OBJ-012; CUR-01", "Economy - anti-farming",
  "ANT-01 active; ANT-11 active with full drawer",
  "Complete ANT-01 after 8 taps and again after 10 taps (two runs); complete ANT-11 after 9 and after 11 taps; count Patina and leftovers",
  "Exact cleanTaps earns +2; extra taps earn 0 clean bonus and leftovers tidy with 0 Patina; no way to gain Patina by repeating taps; total per order capped at base+2", "automated", "P1")
t("TC-ECO-006", "REQ-022", "CUR-01; save data", "Economy - clock manipulation",
  "Save with Patina 100 at ANT-05 boundary",
  "Change device clock forward 30 days and backward 365 days; relaunch; complete next order; check Patina, unlocks, Journal, upgrades",
  "No daily/timer values exist; Patina, unlocks, Journal and upgrades unchanged by clock; next order awards normal Patina; no error or time gate", "manual", "P2")
t("TC-ECO-007", "REQ-020 REQ-021 REQ-022", "CUR-01; SAV; UPG-01..UPG-12", "Economy - overflow and interruption",
  "QA save near cap 9999; interrupted purchase/claim state",
  "Credit Patina to exceed 9999; kill app during upgrade purchase; relaunch; buy all 12 upgrades in a minimum-earn run",
  "Balance caps at 9999, no wrap/negative; interrupted purchase is either not owned with no debit or owned with one debit; minimum-earn run buys 12/12 and ends >=58; no soft lock", "automated", "P1")

# ---------------------------------------------------------------- UI (10)
t("TC-UI-001", "REQ-023", "SCR-SPLASH-01..SCR-PRIVACY-01 (21)", "UI - screen map",
  "Build at Menu with debug navigator (QA only)",
  "Open every one of the 21 screens/overlays from its real entry point; verify required elements and return path",
  "All 21 screens exist with correct IDs/titles, no dead ends, no missing asset/text, no raw errors; N/A screens (ad/purchase/consent/daily/notification/rate/parent gate) are absent", "manual", "P0")
t("TC-UI-002", "REQ-024 REQ-002", "SCR-SHOP-01; OBJ-010/011/013", "UI - HUD controls",
  "ANT-01 active; ANT-07 two-order save",
  "Use every control: tray card, drawer, item tap/drag, hint, undo, pause, Patina chip, Journal/Atrium icons, Deliver button; double-tap each button",
  "Every control responds within 100 ms visual feedback; navigation/confirm debounced >=300 ms; drawer taps serialized 120 ms; no double navigation or duplicate action", "automated", "P0")
t("TC-UI-003", "REQ-023", "All 21 screens; SCR-PAUSE-01; SCR-CONFIRM-01", "UI - back and navigation",
  "Save with active order, open popups",
  "On each screen press Esc/Android Back repeatedly; open Confirm above Pause and press Back; from Shop press Back with no modal",
  "Back closes top popup first, then returns to parent; Shop Back opens Pause (never exits/discards); Menu Back asks OS quit; final choice Back only before confirm; drag cancels before pause", "manual", "P0")
t("TC-UI-004", "REQ-024", "SCR-ORDER-01; SCR-HINT-01; SCR-CONFIRM-01; SCR-UPGRADE-01", "UI - popup stack and focus",
  "Keyboard/desktop and touch devices",
  "Open Order Detail, open Confirm from Restart, cancel; open Hint, dismiss; open Upgrade preview and close",
  "Only one modal active; Confirm stacks above modal; closing returns to prior modal; focus returns to exact origin control with visible ring; background controls do not receive input", "automated", "P1")
t("TC-UI-005", "REQ-005 REQ-023", "SCR-PAUSE-01; SYS-010", "UI - pause and lifecycle",
  "Mid-order save with combo active and drag in progress",
  "Press Pause; wait 10 s; resume; start drag then background app/lose focus; return; lock device/call interruption; resume",
  "Gameplay and combo window freeze while paused; drag cancels to origin; auto-pause and save on focus loss; audio ducks/mutes safely; resume restores exact state and no progress/time punishment", "manual", "P0")
t("TC-UI-006", "REQ-023 REQ-031", "SCR-CONFIRM-01; SCR-MENU-01; SCR-SETTINGS-01", "UI - destructive confirmations",
  "Save with progress; fresh save",
  "Tap New Game on existing save; cancel; confirm; on second reset confirm Reset all progress; cancel once; final choice replay confirm; rapid-tap Confirm",
  "Cancel changes nothing; destructive actions require explicit confirmation (New Game/Reset all progress two steps); Restart Order keeps completed Patina; rapid taps execute at most once; final choice replay only after confirm", "automated", "P0")
t("TC-UI-007", "REQ-025 REQ-024", "All screens; layout matrix 100%", "UI - layout test matrix",
  "Build with layout capture tool",
  "Capture all 21 screens at 720x1280, 1080x1920, 1080x2340, 1170x2532, 1440x3200, 1920x1080, 2560x1080 with 100% text",
  "No overlap, clipping, cut-off actions or unsafe-inset content; board stays centered 7x9; desktop shows centered portrait stage with curtains; all 48 dp targets reachable", "manual", "P1")
t("TC-UI-008", "REQ-025 REQ-028 REQ-026", "All screens; 150% text; pseudo-loc 135%", "UI - text scaling and expansion",
  "Build with 150% text and pseudo-localization enabled",
  "Capture all 21 screens across the same 7 viewports; interact with key actions on each",
  "Text scales to 150% without clipping/losing actions; pseudo-loc strings expand 135% and reflow/scroll; no button label cut off without accessible full label; no overlap with art", "manual", "P1")
t("TC-UI-009", "REQ-026", "GAME-UI-01; SCR-SHOP-01; SCR-JOURNAL-01", "UI - keyboard focus",
  "Desktop build with keyboard only",
  "Tab/arrow through Menu, Settings, Shop tray/drawers/board/actions, Journal grid, Atrium tabs/upgrades, Confirm/Error dialogs; Enter activates; Esc cancels",
  "Every control reachable in logical order; focus always visible (>=4 px ring + ticks); no focus trap; modal focus contained and restored; board playable with arrows+Enter", "manual", "P0", DESKTOP)
t("TC-UI-010", "REQ-023 REQ-031", "SCR-ERROR-01; toast; debounce", "UI - error and toast behaviour",
  "QA build with save-path fault injection",
  "Trigger storage-full save failure; open Error dialog; try Retry/Load Backup/Continue; trigger toast while popup open; rapid tap toast/close",
  "Plain-language dialog with Retry primary and safe alternatives; no raw error code; toast never blocks input, one at a time, 2.4 s; popup blocks background; repeated taps idempotent", "manual", "P1")

# ---------------------------------------------------------------- Accessibility (10)
t("TC-A11Y-001", "REQ-026", "All screens; colour tokens", "Accessibility - contrast and high contrast",
  "Build on device and desktop; colour probe",
  "Measure every text/background and essential UI pair from screens-and-ui.md section 5; toggle High Contrast; inspect all screens",
  "Normal text >=4.5:1, large/essential >=3:1; lowest listed pairs pass (error 5.25:1, disabled text 5.32:1, secondary 6.41:1); high contrast strengthens outlines and remains readable in low/bright light", "both", "P1")
t("TC-A11Y-002", "REQ-026", "Lane A-D; combo steps; order cards; thread socket", "Accessibility - colour-blind modes",
  "Build with palette setting Off/Deuteranopia/Protanopia/Tritanopia",
  "Switch each palette; inspect items, order cards, drawers, thread socket, combo rings, success/error states; simulate protanopia/deuteranopia/tritanopia",
  "Every colour-coded cue still distinguishable by letter/name/icon/pip/pattern; lanes show A-D and order name; combo shows 1-6 pips; no information depends on hue alone", "manual", "P1")
t("TC-A11Y-003", "REQ-027 REQ-026", "All 85 ANMs; Settings", "Accessibility - reduced motion",
  "Build with Reduced Motion toggle",
  "Toggle on; play ANT-01 and ANT-11; trigger merge chain, memory, chapter overlay, patina count, upgrade, final choice; compare with toggle off",
  "No shake, zoom, rapid motion, parallax, idle breathing, overshoot or drifting particles; static rings/outlines/text replace them; game fully completable; setting persists and applies immediately", "manual", "P1")
t("TC-A11Y-004", "REQ-027", "ANM-VFX; ANM-JUICE-001..006; ANM-GP-016; ANM-SCR-007; ANM-JUICE-011", "Accessibility - photosensitivity",
  "Capture 60 fps video of all flash/glow moments; reduced motion off",
  "Frame-by-frame review of restoration, memory bloom, combo steps 4-6, chapter ribbon, final choice, epilogue; count flashes per any 1 s",
  "No more than 3 flashes in any 1 s; no full-screen white flash; brightest flash area <=20% of screen; no strobing; memory bloom is one soft glow; colour-blind modes unaffected", "manual", "P1")
t("TC-A11Y-005", "REQ-026 REQ-002", "SCR-MENU-01; SCR-SHOP-01; SCR-ORDER-01; SCR-SETTINGS-01; SCR-ATRIUM-01", "Accessibility - keyboard-only full flow",
  "Desktop build, keyboard only, no mouse",
  "Complete ANT-01 using Tab/arrows/Enter/H/U/Esc; navigate menu, settings, journal, atrium, pause and confirm dialogs without mouse",
  "Full flow completes using keyboard only; focus visible at all times; no focus trap; board selection/drag alternative works; all buttons/links activatable with Enter/Space", "manual", "P0", DESKTOP)
t("TC-A11Y-006", "REQ-026 REQ-027", "SCR-MENU-01; SCR-SHOP-01; SCR-SETTINGS-01; HAP-001..007", "Accessibility - touch targets, one-hand, haptics",
  "Mobile build on 720x1280 and 1080x2340 devices",
  "Measure every interactive target; attempt Menu and ANT-01 one-handed; toggle haptics off and trigger merge/combine/memory/chapter/upgrade/Regulator",
  "All targets >=48x48 dp and >=8 dp apart; primary menu actions in lower half; bottom bar/board/drawers reachable one-handed; haptics toggle independent; off = no pulses while visual/text feedback remains; desktop toggle disabled with explanation", "manual", "P1", MOBILE)
t("TC-A11Y-007", "REQ-026 REQ-008", "TalkBack/VoiceOver/Narrator; TUT-001..014; board", "Accessibility - screen reader and tutorial",
  "Mobile and desktop builds with screen readers; fresh save",
  "Navigate menu, board, order card, Journal, Atrium, Settings, Confirm and Error with screen reader; run TUT-001..006 in standard, sound-off and reduced motion; verify labels/roles/states",
  "Every control has label+role; board cells announce item name, column/row, lane/tier, state; Patina, hint, invalid and completion announced; tutorial prompts readable in all modes and skippable; no unlabeled icons", "manual", "P1")
t("TC-A11Y-008", "REQ-026 REQ-028", "All screens at 100%/150% text", "Accessibility - text size and reflow",
  "Build with Text size 100% and 150%",
  "Switch to 150%; inspect all 21 screens at 5+ viewports; attempt primary action on each screen; measure body >=45 px equivalent",
  "Body text scales from 30 to 45 px; captions 24 to 36 px; no clipping/overlap; buttons remain tappable; long story/recipe/credits scroll; no action lost", "manual", "P1")
t("TC-A11Y-009", "REQ-027 REQ-037", "SFX-*; MUS-*; all critical cues; ANT-01/ANT-11/ANT-20", "Accessibility - sound-off playthrough",
  "Build with Music OFF and SFX OFF",
  "Complete one standard, one linked and legacy order; open memory, chapter, final choice and epilogue; verify substitutes for every critical cue",
  "Whole flow completable with sound off; every critical cue has visible text/icon/animation substitute; no meaning lost; no forced sound; captions always readable", "manual", "P0")
t("TC-A11Y-010", "REQ-028 REQ-029", "Strings_en.json; all screens; data/antiques.json", "Accessibility - localization readiness",
  "Build with pseudo-localization debug mode and key coverage tool",
  "Run key coverage (every TMP has key, every key exists); enable 135% pseudo-loc; capture all screens; check fonts/glyphs and baked-text rule on all art",
  "No hard-coded UI/story text; no missing keys; pseudo-loc expands 135% with reflow; Fraunces/Atkinson glyphs cover English and punctuation; no baked text in images; fallback behavior for missing key logged, not blank", "both", "P1")

# ---------------------------------------------------------------- Animation (5)
t("TC-ANI-001", "REQ-034", "ANM-CHAR-001..006; ANM-VFX-001/002", "Animation - frame sheets",
  "Build with 8 frame sheets imported",
  "Trigger each character idle on story/journal cards and both VFX sheets on merge/memory; inspect sheet grid, frame rate, loop/once behavior and interrupts",
  "All 8 sheets play correct frame counts at stated fps; idle loops seamlessly; VFX one-shots end on last frame; skip/interrupt lands on deterministic end state; no wrong-cell bleed", "manual", "P1")
t("TC-ANI-002", "REQ-034", "ANM-SCR-001..008; ANM-UI-001..016; ANM-GP-001..020; ANM-TUT-001..005; ANM-ENV-001..016", "Animation - procedural coverage",
  "Build with AnimationDirector and reduced motion toggle",
  "Trigger every screen/UI/board/tutorial/ambient animation; pause/background mid-animation; open popup over ambient; toggle reduced motion",
  "Every listed ANM triggers on its condition and reaches deterministic end state; interrupts/background pause cleanly; all 16 ambient layers loop only when Shop active and not paused; reduced motion uses listed static alternative", "manual", "P1")
t("TC-ANI-003", "REQ-034 REQ-024", "All button prefabs; ANM-UI-001..005", "Animation - button states",
  "Build on desktop keyboard and touch",
  "Inspect primary, secondary, icon, tab, toggle in default, focus, pressed, disabled, selected states; measure press travel and release",
  "Every button has idle ambient (off in reduced motion), focus ring, 8 px press down in <=70 ms with shadow shrink, 160 ms spring-back, disabled flatten, selected state; no colour-only state; no stuck pressed state", "both", "P1")
t("TC-ANI-004", "REQ-034 REQ-027", "ANM-JUICE-001..007; DM-003..009", "Animation - combo ladder and reduced motion",
  "ANT-01 board with 6 pre-built merges available",
  "Perform 6 valid merges within 4.0 s each; observe rings, pips, scale, nudge, pitch; let 4 s lapse; repeat with reduced motion on; trigger invalid merge",
  "Steps 1-6 escalate as reward-map table (rings 1-6, pips, C5-D5-E5-G5-A5-C6+D6); step 6 caps then resets; 4 s/invalid/completion resets to step 1; reduced motion shows static rings/pips with no nudge/particle drift; chain never changes Patina", "both", "P1")
t("TC-ANI-005", "REQ-034", "ANM-GP-015/016/018; ANM-SCR-005/007; ANM-JUICE-008..012", "Animation - payoff sequences",
  "Save before order completion, chapter close, final regulator and epilogue",
  "Skip restoration immediately; skip memory; watch chapter complete and final choice; check timings and end states",
  "Order timeline: delivery 320 ms, restoration 1400 ms, 200 ms quiet dip, memory 360 ms+1100 ms; skips land on final state with rewards recorded; no lose sequence exists; chapter/final/epilogue end states persist", "manual", "P1")

# ---------------------------------------------------------------- Audio (5)
t("TC-AUD-001", "REQ-034", "SFX-UI-001..007; SFX-BRD-001..012; SFX-ORD-001..005", "Audio - SFX and pitch ladder",
  "Build with QA audio log",
  "Trigger every SFX base and its 3 variants; verify duration/pitch/length against animation-audio.md; trigger 6 merge steps; trigger invalid/empty taps",
  "All 24 bases/72 variants exist and play matching length/pitch; variants rotate without immediate repeat within stated +/- range; merge pitch ladder C5-D5-E5-G5-A5-C6(+D6); no harsh buzzer; no clipping", "automated", "P1")
t("TC-AUD-002", "REQ-034", "MUS-001..010; A/B chapter layers", "Audio - music and adaptive layers",
  "Build in each chapter and menu/memory/final/epilogue",
  "Play menu; enter each chapter and reach chain step 3; idle 6 s; deliver order; open memory; open pause; change chapter",
  "MUS-001 menu loop; chapter base loops; melody layer fades in 400 ms at step 3 and out 600 ms after 6 s gap; memory MUS-006 crossfades; pause ducks 8 dB; chapter crossfade 800 ms; only one chapter pair loaded", "manual", "P1")
t("TC-AUD-003", "REQ-034", "SFX-ORD-002; SFX-ORD-005; MUS-006; mix groups", "Audio - mix, ducking and quiet dip",
  "Build with LUFS/peak meter and audio log",
  "Measure music tracks; trigger memory reveal and chapter fanfare; verify 200 ms quiet dip, 6 dB duck under SFX-ORD-002, 4 dB under SFX-ORD-005; measure peaks",
  "Music -16 LUFS +/-1 integrated, true peak <-1 dBTP; SFX peak <=-3 dBFS; quiet dip ~200 ms before DM-015; duck attack 80 ms/release 400 ms; no clipping; 16-voice cap with P0 priority preserved", "both", "P1")
t("TC-AUD-004", "REQ-034 REQ-027", "AudioDirector; focus loss; sound-off", "Audio - fallback, mute and focus",
  "Mobile and desktop builds",
  "Disable Music/SFX; lose focus/background/call during chapter music and during memory stinger; return; inspect voice limit by spamming merges",
  "Toggled channels silent immediately; focus loss mutes safely and restores 250 ms; interrupted P0 stinger resolves to end state; missing clip logs and continues without crash; voice steals lowest priority; whole game still playable muted", "manual", "P1")
t("TC-AUD-005", "REQ-034 REQ-027", "HAP-001..007; Settings > Haptics", "Audio - haptics map and toggle",
  "Supported Android/iOS device; desktop build",
  "Trigger each haptic event; toggle Haptics off and repeat; use desktop settings",
  "Each HAP fires only on its listed event with stated pattern/strength; off = none; visual/text feedback unaffected; never the only feedback; desktop toggle disabled with explanation; persistence across relaunch", "manual", "P2", ALL)

# ---------------------------------------------------------------- Save (6)
t("TC-SAV-001", "REQ-031 REQ-022", "GAME-SAVE-01; save.json", "Save - fields and triggers",
  "Fresh save; perform board actions, order completion, upgrade, setting change, story beat, pause, background",
  "Inspect save.json after each event; kill and relaunch; verify restored state",
  "Save contains schemaVersion, contentVersion, saveId, timestamps, settings, tutorial flags, chapterUnlocked, orders (active/set-aside), ordersCompleted, beatsSeen, finalChoice, epilogueSeen, patina, upgradesOwned; critical events write immediately; board changes debounce 250 ms; no PII fields", "automated", "P0")
t("TC-SAV-002", "REQ-031", "GAME-SAVE-01; SaveMigrations", "Save - migration chain",
  "Fixtures for schema v1, hypothetical v2, and unknown newer version",
  "Load v1 fixture; run migrations; load v2 fixture; load future version; inspect results",
  "v1 migrates to current with defaults (colourBlindMode Off, textScale 1.0, upgradesOwned []); all progress/IDs preserved; unknown newer version refuses safely with error dialog, never corrupts save; migration pure and repeatable", "automated", "P0")
t("TC-SAV-003", "REQ-031", "GAME-SAVE-01; save.json.tmp; save.bak", "Save - atomic write and kill mid-write",
  "QA fault injection to pause after temp write; save with valid existing file",
  "Kill process at each write stage (temp, backup, replace); relaunch; verify primary and backup",
  "Either old or new complete save loads; no partial/corrupt promotion; CRC valid; backup holds last good copy; at most one write queue; rapid saves leave final state correct", "automated", "P0")
t("TC-SAV-004", "REQ-031", "GAME-SAVE-01; SCR-ERROR-01", "Save - corruption recovery",
  "Saves with corrupt primary + valid backup; both corrupt; truncated file; wrong CRC",
  "Launch with each corruption; observe dialogs and loaded state; inspect quarantined files",
  "Corrupt primary falls back to backup with notice; both corrupt starts fresh after warning, quarantines files as save.corrupt.<timestamp> (max 2 kept), never crashes; backup choice preserves progress; no silent deletion", "automated", "P0")
t("TC-SAV-005", "REQ-031", "GAME-SAVE-01; SCR-ERROR-01", "Save - storage full and write failure",
  "QA build with fault-injected full disk/read-only directory",
  "Complete an order; attempt save; observe Error dialog; try Retry; choose Continue without saving; free space and Retry",
  "Last good save intact; completed order reward not double-posted; dialog offers Retry primary/Load Backup where safe/Continue without saving; no raw error codes; retry after space restored saves committed state once", "manual", "P1")
t("TC-SAV-006", "REQ-031", "SCR-MENU-01; SCR-CONFIRM-01; save data", "Save - reinstall, reset and clock",
  "Device with save at CH-02; QA clock control",
  "Uninstall/reinstall app; launch; verify fresh-state messaging; change clock forward/backward and relaunch; use New Game > Reset all progress with confirmations",
  "Reinstall starts fresh (no cloud/account claim); clock changes do not alter save/economy/unlocks; Reset requires two confirmations and wipes Patina/upgrades/Journal/orders completely; cancel preserves everything", "manual", "P2")

# ---------------------------------------------------------------- Performance (4)
t("TC-PRF-001", "REQ-033 REQ-030", "Shop scene; board; 3 drawers; combo chain", "Performance - FPS, memory, draws, GC",
  "Release build on low/mid/high Android and desktop; profiler",
  "Run a 10-minute representative session: ANT-20 with 3 drawers, 6-step chains, memory, chapter; record FPS, draw calls, memory, GC/frame",
  "Low Android: 60 target, never <30 FPS, draws <=80, working mem <=350 MB, GC <=128 B/frame; mid/high/desktop within their table budgets; no per-frame GC spikes in gameplay; 30-min p95 reported", "both", "P1")
t("TC-PRF-002", "REQ-033 REQ-037", "Boot/Menu/Shop; 30-minute loop", "Performance - 30-minute soak and thermal",
  "Release build on low/mid Android and desktop",
  "Run 30-minute scripted loop: menu -> order merges -> memory -> journal -> atrium -> repeat; record memory, FPS p95, battery drop, thermal status",
  "No leaks; memory stable within +/-10%; low Android p95 >=30 FPS, mid/desktop stable; battery drop <=8%/30 min on mid Android; device not throttling; no crash/ANR", "both", "P1", MOBILE + " + Windows")
t("TC-PRF-003", "REQ-033 REQ-041", "Build artifacts; Boot scene", "Performance - size and load times",
  "Release artifacts for Android/iOS/Windows/macOS",
  "Measure artifact sizes, cold start to interactive menu (5 runs), order load and chapter switch on each platform class",
  "Android <=150 MB, iOS <=180 MB, desktop <=250 MB; cold start low Android <=4.0 s, mid <=3.0 s, high <=2.5 s, desktop <=3.0 s; order load <=0.4 s; chapter load <=0.8-1.2 s per table; results recorded", "both", "P1")
t("TC-PRF-004", "REQ-033 REQ-005", "OBJ pools; Restart Order; low memory", "Performance - pooling, restart and memory warning",
  "QA build with low-memory simulation and Retry overlay",
  "Trigger Restart Order 20 times and memory 50 times; measure restart time and pool counts; simulate lowMemory; continue playing",
  "Restart Order to playable <=1.0 s; active item views <=64, rings <=12, sparks <=24, petals <=12, toasts <=2; no leak/duplicate objects; lowMemory releases non-current chapter groups and game remains stable", "automated", "P2")

# ---------------------------------------------------------------- Platform (4)
t("TC-PLT-001", "REQ-030 REQ-037 REQ-041", "Android build; AAB/APK", "Platform - Android",
  "Signed release candidate",
  "Install on low/mid/high Android; verify AAB/APK, minSdk 26, targetSdk current Play requirement, orientation portrait, back button, home/background, no permissions, 64-bit",
  "Installs and runs on all three device classes; portrait locked; back follows rules; lifecycle saves/resumes; no unnecessary permissions; AAB valid for Play; targetSdk verified at build (POL-002)", "manual", "P0", "Android")
t("TC-PLT-002", "REQ-030 REQ-037 REQ-041", "iOS build; notched iPhone/iPad", "Platform - iOS",
  "Signed TestFlight/archive build",
  "Install on notched iPhone and iPad; verify min iOS, safe areas/Dynamic Island, portrait, background/foreground, VoiceOver basics, App Store privacy answers",
  "Runs on iOS 15+ test devices; no content under notch/home indicator; lifecycle saves/resumes; app icon/screenshot dimensions match App Store; privacy Data Not Collected matches behavior (POL-004/005)", "manual", "P0", "iOS")
t("TC-PLT-003", "REQ-030 REQ-037 REQ-041", "Windows/macOS builds", "Platform - desktop",
  "Signed/notarized release candidates",
  "Install/run on Windows 10 64-bit and macOS 12+ (Intel + Apple Silicon); test window resize/fullscreen, focus loss, save path, quit, keyboard-only launch",
  "Builds run on all desktop targets; window/resize keeps 9:16 stage centered; focus loss pauses/mutes; saves to user AppData; quit/relaunch restores state; macOS notarization passes", "manual", "P0", DESKTOP)
t("TC-PLT-004", "REQ-036 REQ-041 REQ-030", "Release build; GAME_DEBUG; permissions/network", "Platform - release strip and privacy",
  "Release artifacts; source check",
  "Run DebugMenuStripperCheck and artifact string scan; attempt debug hotkey; inspect manifest permissions and network connections",
  "No debug menu/cheats, no GAME_DEBUG/DEVELOPMENT_BUILD symbols, no debug canvas in release; no INTERNET or sensitive permissions; no network calls on any platform; no telemetry/account/ads SDK; logs local only and sanitized", "both", "P0")

# ---------------------------------------------------------------- Art (2)
t("TC-ART-001", "REQ-035 REQ-025", "AST-* (256 visual rows); data/asset-register.csv", "Art - contract and look review",
  "data/asset-register.csv and produced assets",
  "Validate every register row against contract fields; review each asset at target size for 2.5D look, palette, outline, no baked text, readability",
  "256 rows have all required fields, correct size/atlas/pivot, acceptance checks; assets pass 2.5D light/bevel/outline/palette and readability at 96/48 px; no TEMP-ASSET in release; off-style assets rejected and regenerated", "both", "P1")
t("TC-ART-002", "REQ-040 REQ-035", "asset-engine.md; ACT-*; ANM-*; SFX-*; MUS-*", "Art - prompt pack coverage",
  "tools/build_assets.py and tools/validate_package.py",
  "Run asset engine build and coverage check; verify each AST/frame ANM/SFX variant/MUS has exactly one prompt row; procedural rows present; source-only listed; no TEMP-ASSET in asset-engine",
  "Coverage PASS: visual 256/256, frame ANM 8/8, SFX 72/72, MUS 14/14, procedural 77/77, source-only 9; Missing=0; prompt check failures=0; one row per output; no grouped/ranged rows", "automated", "P0")

# ---------------------------------------------------------------- Release (3)
t("TC-REL-001", "REQ-038", "Store assets; SCR-PRIVACY-01; age rating", "Release - store and rating checklist",
  "Release candidate and store submissions",
  "Check app icon, feature graphic, 6 screenshots, preview video, descriptions, keywords, privacy policy URL, data safety answers, ESRB/PEGI/IARC questionnaires on each store",
  "Every store asset meets current dimensions/limits (verified POL); real gameplay only; metadata honest (no guaranteed retention/revenue claims); privacy answers match no-data behavior; rating target ESRB E/PEGI 3 verified; upload accepted", "manual", "P0")
t("TC-REL-002", "REQ-038 REQ-028", "LIC-001..LIC-012; SCR-CREDITS-01", "Release - licences and credits",
  "Third-party list and in-game Credits",
  "Audit every font, audio, Unity package and tool against licence register; open Credits; check attribution/OFL text and version",
  "Every third-party item has author/source/type/licence/commercial use/attribution/proof/date; fonts Fraunces + Atkinson OFL files included; credits display font/audio/tool licences; no unlicensed asset; IP/trademark clearance recorded (OQ-006)", "manual", "P0")
t("TC-REL-003", "REQ-038 REQ-036 REQ-041 REQ-037", "registers/policy-register.md; release-legal.md", "Release - policy, privacy, rollback",
  "Policy register, privacy outline, release plan",
  "Verify each POL has real source URL, checked date, conservative value, owner and review date; review data inventory, staged rollout, rollback, 90-day plan",
  "All POL rows current before submission; privacy page/data inventory say no data collected and match build; staged rollout/rollback/kill-switch and 90-day plan documented; no open P0/P1; ethics audit all PASS; release sign-off recorded", "manual", "P0")

# ---------------------------------------------------------------- Ethics (4)
t("TC-ETH-001", "REQ-039 REQ-020", "All mechanics; CUR-01; no store/IAP", "Ethics - fairness and no paid advantage",
  "Release candidate/source",
  "Search build/source for loot boxes, paid spins, gacha, chance-based purchases, ads, IAP, energy, paid hints, pay-to-win, paywall; review economy and rewards",
  "None exist: no paid randomness, gambling visuals, pay-to-win, paywalled completion, energy or paid help; all rewards come from skill/time/discovery; game fully completable free after one-time purchase", "both", "P0")
t("TC-ETH-002", "REQ-039 REQ-018", "All copy; notifications (none); UI text", "Ethics - copy, urgency and guilt",
  "All strings and store copy",
  "Review every string for guilt/shame/scolding/fake urgency/fake scarcity/over-promising/guaranteed claims; verify no countdowns/timers/notifications",
  "No guilt, shame, panic, fake urgency/scarcity, misleading progress, near-miss manipulation, guaranteed retention/revenue claims or notifications exist; story tone warm; Thank You Test copy passes", "manual", "P1")
t("TC-ETH-003", "REQ-039 REQ-036", "SCR-SHOP-01; SCR-TUTORIAL-01; SCR-MEMORY-01; SCR-ERROR-01", "Ethics - forbidden moments and data",
  "Tutorial and gameplay save; network monitor",
  "Watch tutorial, gameplay, invalid input, restoration and any error; check for ad/purchase/consent prompts; monitor network and data writes",
  "No purchase prompts, ads, interstitials or upsells during gameplay/tutorial/error/restoration; no consent popup because no data collection; no network requests; save only local app data; children protected by absence of spending/social/data features", "manual", "P0")
t("TC-ETH-004", "REQ-039", "ethics-audit.md (ETH-001..ETH-036); EQ-01..EQ-21", "Ethics - full audit",
  "All features/screens/copy final for release",
  "Run Ethics Audit EQ-01..EQ-21 for every active mechanic, screen, reward and copy; check every row PASS or FIX with owner/date/re-audit; answer Thank You Test",
  "No open FIX; all 21 questions covered; evidence concrete; Thank You Test yes; audit re-run recorded before release; EQ-19 accessibility complete; EQ-20/21 satisfied with no ads/analytics", "manual", "P0")

assert len(T) == 93, len(T)
_ids = [x["id"] for x in T]
assert len(_ids) == len(set(_ids)), "duplicate test IDs"


def by_area() -> dict:
    out: dict[str, int] = {}
    for x in T:
        area = x["id"].split("-")[1]
        out[area] = out.get(area, 0) + 1
    return out


if __name__ == "__main__":
    print(len(T), by_area())
