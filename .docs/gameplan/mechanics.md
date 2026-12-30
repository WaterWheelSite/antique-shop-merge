# Mechanics and Interaction — Antique Shop Merge — The Shop of Forgotten Things

Owner module: `modules/mechanics-and-interaction.md`. Feedback timings and intensity levels are owned by `references/game-feel-and-reward.md`; screen layouts by `screens-and-ui.md`; antique instances and recipes by `levels.md` and `data/antiques.json`; save rules by `technical-plan.md`.

Conventions: every number is `ASM` unless it is a hard rule from an owning file or a `DEC`. Evidence labels follow the skill.

## 1. Core loop and play layers

**Core loop statement**

- **Intention:** "This antique is in pieces. Which piece completes its story?"
- **Action:** tap the deterministic Parts Drawer for the next fragment; drag or tap-select matching fragments to merge them; combine the two finished lanes (plus a Keepsake Thread on linked orders); deliver the finished antique to its order card.
- **System response:** the pure rule engine validates the merge against `data/antiques.json` within one frame; valid pair → next-tier item, invalid pair → gentle refusal; delivery validates the final recipe, locks the order, tidies leftovers and awards Patina once.
- **Feedback:** pickup lift and outline (≤100 ms), merge glint with rising pentatonic note, combo step 1–6, restoration assembly `ANM-GP-016`, memory card `ANM-SCR-005`, two-line memory and `SFX-ORD-002`.
- **Consequence:** the restored antique enters the Memory Journal and its Atrium shelf slot; Patina increases; the next order opens; the shop room looks less dusty.
- **Next decision:** start the next order, resume a Set Aside order, replay a Journal memory, buy an optional cosmetic upgrade, or stop at a clean order boundary.

```
Read order card -> Tap Parts Drawer -> Merge matching pairs (A1+A1 -> A2 -> A3; B likewise)
        ^                                          |
        |                                          v
  Next order / stop <- Memory + Journal <- Deliver final antique <- A3 + B3 (+ Keepsake Thread)
```

### Play layers

| Layer | Time scale | Goal | Core action | Feedback / reward | Needs served | Psych rationale and evidence strength |
|---|---|---|---|---|---|---|
| Micro | 0.1–3 s | Pleasant tactile action | Tap drawer, pick up, drop, merge | ≤100 ms lift/tick, merge glint, pentatonic note, light haptic | Competence; calm focus | Direct manipulation and immediate cause-effect feedback reduce uncertainty (`player-experience-principles.md` §4; Heuristic). |
| Order / level | 4–10 min | Complete one antique | 8–20 essential drawer taps, 7–14 merges, optional clean play, deliver | Restoration tableau, memory beat, Patina count-up, Journal page, Atrium slot | Competence; curiosity; relatedness | Flow and "aha" of two halves meeting; peak-end closure on a two-line story (`game-feel-and-reward.md` §4; Heuristic). |
| Session | 15–25 min | 2–4 orders and their stories; stop cleanly | Repeat order loop; optional Journal/upgrade visit | Order summaries, chapter ribbon at boundaries, visible shop change | Curiosity; ownership | Zeigarnik/closure: each order closes; a gentle chapter question opens the next (`player-experience-principles.md` §8; Limited). |
| Daily | 1 day | **N/A — no daily loop.** Retention module is not active; no streaks, timers, energy or notifications. | — | — | — | Missing days costs nothing. |
| Long-term | 2–3.4 h across weeks | Complete the Museum of Memories and choose the Regulator's place | Master all four recipe contexts across 20 antiques | Four chapter milestones, Journal of 20 stories, 12 cosmetic restorations, final choice + epilogue | Completion; autonomy; relatedness | Ownership and narrative transportation; visible world change reflects player effort (`player-experience-principles.md` §8; Heuristic/Limited). |

### Second-by-second loop (first minute, `ANT-01`)

| Time | Player | System |
|---|---|---|
| 0–3 s | Taps Continue; sees chapter opening (`STB-001`), skips or reads; Order Card `ANT-01` appears | `ANM-SCR-005` 360 ms; `SFX-UI-003`; Begin button focused |
| 3–7 s | Reads two-line premise: "Mend the 5:10 clock"; taps Begin | `SCR-ORDER-01` closes; board `ANM-GP-019` 280 ms; tutorial hand TUT-002 points at drawer |
| 7–10 s | Taps Parts Drawer | `SFX-BRD-003` 150 ms; first `Cracked Walnut Case` arcs to landing cell `ANM-GP-001`; charge badge 9/10 |
| 10–20 s | Taps drawer again; drags second copy onto first | Merge `ANM-GP-005` 280 ms; `SFX-BRD-004` C5→E5; combo step 1; item becomes `Repaired Case` |
| 20–90 s | Alternates A and B merges, guided by tutorial prompts | Each valid merge resolves ≤100 ms; tier-2→3 uses `SFX-BRD-005`; chain climbs to step 3–4 |
| 90–110 s | Drags `Mantel Clock Case` onto `Clock Movement` | `ANM-GP-006` 380 ms; `SFX-BRD-006`; warm chord; chain resets; `5:10 Mantel Clock` appears |
| 110–116 s | Drags final antique to order card | `ANM-GP-015` 320 ms; card seals; leftover 1A1+1B1 tidy (`ANM-GP-014`), no Patina |
| 116–123 s | Watches restoration + memory | `ANM-GP-016` 1.4 s; `SFX-ORD-001`; `SFX-ORD-002`; two-line memory STB-002; Patina +10 (or +12 clean) counts up |
| 123–130 s | Taps "Next story" or "Journal" | Save fires; next order card opens; natural stopping point |

### Minute-by-minute loop

Order card (5–10 s) → read recipe and story hook (5 s) → drawer taps and merges (3–7 min) → deliver + restoration + memory (8–12 s) → optional Journal/Atrium detour (0–60 s) → next order or stop. Median order time is 6.5 min for standard, 8 min linked, 14 min legacy (`ASM-008`; `MEASURED` only inside the economy model, to be validated in playtest).

### Session loop

Menu → 2–4 orders (15–25 min) → chapter beat if the fifth order is completed → save at boundary → optional Atrium upgrade or Journal replay → quit cleanly. The next-order preview is informational, never a countdown or guilt prompt.

**Natural stopping point:** the Order Complete / Memory Reveal afterglow, every chapter closing overlay, Journal/Atrium screens, and app pause. Progress is auto-saved at all of these points.

## 2. Controls

Input is mapped to intents (`GAME-INPUT-01`), never directly to device events. Keyboard play is first-class because desktop and accessibility are launch targets.

| Control ID | Action | Touch input | Mouse / keyboard / controller equivalent | Tolerance (drag threshold, snap distance, hit-box) | Feedback (animation, sound, haptic) | Edge case |
|---|---|---|---|---|---|---|
| `CTRL-01` | Select / pick up item | Tap an item | Left click + release, or focus cell with arrows/Tab and press Enter/Space | 48×48 dp minimum hit target; item lift starts after 80 ms press or immediately on tap-select; no 3 px micro-drag needed | `ANM-GP-002` 90 ms, `SFX-BRD-001`, outline | Tapping a third item while one is selected switches selection; tapping selected item deselects; rapid double-tap never duplicates |
| `CTRL-02` | Drag item to cell or item | Touch-drag | Mouse drag; keyboard: select with Enter, move focused cell with arrows, Enter drops | Drag threshold 8 px / 8 dp; drop target is the cell under pointer centre; anywhere on board, not adjacency | `ANM-GP-003`, `SFX-BRD-002/004/006/009` | Drop outside board cancels and returns item; multi-touch second pointer ignored; drag cancels on pause/background |
| `CTRL-03` | Tap-to-merge alternative | Tap item A, then tap matching item B | Keyboard select A, move to B, Enter | Same 48×48 dp; target cell gets highlight on hover/focus | Same as CTRL-02 valid merge | Selecting a non-matching item switches selection; no accidental move into occupied cell |
| `CTRL-04` | Tap / drag Parts Drawer | Tap drawer to spawn into next free landing cell; or drag drawer onto an empty cell | Click drawer; keyboard focus drawer + Enter; drag with mouse | 48×48 dp; drawer dock hit area 64 dp tall; invalid drop on occupied cell cancels | `ANM-GP-011`, `SFX-BRD-003`, charge badge bounce | No free cell → toast "Board full — merge or set aside an order"; zero charges → `ANM-GP-012`; rapid taps debounced 120 ms and processed in order |
| `CTRL-05` | Deliver antique | Drag final item onto order card; or select final and tap Deliver button | Mouse drag; keyboard focus Deliver button + Enter | Drop anywhere in order card rectangle; button 48 dp; enabled only when final exists | `ANM-GP-015`, `SFX-BRD-006`, `HAP-002` | Double delivery is idempotent; drag to wrong card refuses; delivery disabled during restoration |
| `CTRL-06` | Request hint | Tap Hint icon button | Click Hint; `H` key | 48×48 dp; unlimited | `ANM-UI-015`, `SFX-BRD-012`; callout text | Hint while dragging cancels drag first; repeated taps cycle no further than same next action; hint never auto-executes |
| `CTRL-07` | Undo last board action | Tap Undo | Click Undo; `U` or Ctrl+Z | 48×48 dp; up to 10 actions; no cost | `ANM-GP-013`, `SFX-BRD-010` | Undo disabled when stack empty or during modal/restoration; undo of spawn restores drawer charge and tap count |
| `CTRL-08` | Set Aside / Resume / Restart order | Order card menu → Set Aside; tray card → Resume; Pause → Restart Order | Mouse click; keyboard Enter on menu buttons | Buttons 48 dp; Restart requires confirmation | `ANM-GP-020`, `SFX-BRD-011`; confirm dialog | Set Aside while dragging cancels drag; Set Aside preserves item multiset and tap count; Restart Order clears order state after confirm, no Patina lost because order incomplete |
| `CTRL-09` | Back / pause | Tap Pause icon; system Back | Esc or Android Back; mouse Pause button | 48 dp | `ANM-SCR-003/004`, `SFX-UI-003/002` | Back closes the top popup first; in board with no popup opens Pause; never discards progress; Home/quit asks confirmation only if a drag/confirmation is active |
| `CTRL-10` | Navigate lists, tabs and focus | Scroll / tap tabs | Arrow keys, Tab/Shift+Tab, Page Up/Down, Home/End, Enter/Space; mouse wheel | Focus ring ≥2 px visible; scroll targets ignore overscroll bounce in reduced motion | `ANM-UI-004/006`, `SFX-UI-004` | Focus never trapped behind a modal; after popup closes focus returns to the origin control; focus order matches visual reading order |

No gamepad, gesture, rotation, multi-touch or long-press controls are used at launch (`N/A — not required`). Primary phone actions (drawer dock, board, bottom action bar) sit in the lower 70% of the 1080×1920 screen for one-hand reach (`screens-and-ui.md`).

## 3. Rules

### 3.1 Board and item grammar

- Board: **7 columns × 9 rows = 63 cells** (`ASM-006`). Cell `(col, row)` uses column 1–7 left→right, row 1–9 bottom→top. One item per cell.
- **Landing rule:** an automatic drawer spawn goes to the first free cell scanning row 1→9, then column 7→1 (lowest row, rightmost free cell). When the drawer is dragged, the player chooses any free cell.
- **Item families:** every antique order has two repair lanes (`A` = case/frame, `B` = mechanism/detail), each with three tiers: tier 1 fragment → tier 2 repaired component → tier 3 finished subassembly. `ANT-20` has four lanes (`A`, `B`, `C`, `D`).
- **Merge rule:** two items merge when they are the same lane and same tier of the same antique (`A1 + A1 → A2`, `A2 + A2 → A3`; `B1 + B1 → B2`, `B2 + B2 → B3`). Adjacency is **not** required; range is the whole board.
- **Assembly rule:** `A3 + B3` produces the Restored Antique directly on a **standard** order, or an Open Assembly (`U`) on a **linked** order.
- **Thread rule (CH-03 and CH-04 linked orders):** `Open Assembly (U) + Keepsake Thread → Restored Antique`. The shared `ITM-THREAD-01` is produced by the linked order's own drawer at fixed tap positions; it is bound to the active order that produced it for tidy/Set Aside purposes.
- **Legacy rule (`ANT-20` only):** `A3+B3 → U1`; `U1+Thread → S1 (Cased Regulator)`; `C3+D3 → U2`; `U2+Thread → S2 (Heart Movement)`; `S1+S2 → Voss Family Regulator`.
- **No cross-order merging:** items from different orders never match, even when names coincide visually (for example two "Cloudy Lens" fragments) because recipe keys include the antique ID.
- **Moves/delivery:** dropping on an empty cell moves the item; dropping on an occupied cell that is not a recipe pair refuses and returns the item; tapping a final antique then tapping Deliver (or dragging it to its card) completes the order.

### 3.2 Parts Drawer

| Order type | Charges | Fixed sequence (per charge) | Clean taps | Essential items used | Leftovers on clean completion |
|---|---|---|---|---|---|
| Standard | 10 | `A1, B1` × 5 | **8** | 4×A1 + 4×B1 | 1×A1 + 1×B1 (tidy, no Patina) |
| Linked | 11 | `A1, B1, A1, B1, Thread, A1, B1, A1, B1, A1, B1` | **9** | 4×A1 + 4×B1 + 1×Thread | 1×A1 + 1×B1 (tidy, no Patina) |
| Legacy | 22 | Linked-sequence for A/B (11), then the same pattern for C/D (11): `C1, D1, C1, D1, Thread, C1, D1, C1, D1, C1, D1` | **20** | 4×A1 + 4×B1 + 4×C1 + 4×D1 + 2×Thread | 1×A1 + 1×B1 (tidy, no Patina) |

- The sequence is fixed and visible only as the next spawn; there is no randomness. The drawer badge shows `remaining charges` and the order card shows `Clean at N taps`.
- Each tap spawns the next item in sequence if a free cell exists. A dragged drawer spawns at the chosen cell. Taps beyond `Clean` are allowed; leftover items are tidied at completion and award no Patina.
- Drawer charge state, item inventory and tap count are saved for active and Set Aside orders.

### 3.3 Win / lose / partial success

- **Order win:** `Restored Antique` for the active order is delivered to its order card. Exact testable predicate: `inventory[finalItem] >= 1` and delivery request references that order and item; delivery executes once (`order.state: Active → Completed`).
- **Chapter win:** all 5 orders in the chapter are Completed and the chapter closing beat (`STB-007/014/021/028`) has been viewed or skipped. Then the next chapter unlocks.
- **Game win:** all 20 orders Completed, final choice made (`CHOICE-01A` or `CHOICE-01B`), epilogue `STB-030` viewed or skipped.
- **Lose condition:** **none.** There is no timer, move cap, energy, star gate, fail screen or loss of progress (`DEC-007`). No "near-miss" failure prompt exists.
- **Partial success:** an order can be Set Aside and resumed; progress is preserved. Clean Mend is an optional +2 Patina bonus, never a gate.

### 3.4 Patina formula and boundaries

`OrderPatina = base(type) + cleanBonus`, where `base(standard)=10`, `base(linked)=12`, `base(legacy)=25`, and `cleanBonus = 2` when `drawerTaps == cleanTaps` at the moment of delivery, else `0`.

One-time bonuses: `+10` when a chapter closing beat is first viewed/skipped after five orders; `+25` when the epilogue is first viewed/skipped. Whole-game minimum earned = 298; maximum = 338; sinks = 12 upgrades × 20 = 240 (`economy.md`).

| Boundary | Value | Expected result |
|---|---|---|
| Upgrade cost threshold | Balance 20, cost 20 | Confirm button enabled; purchase deducts 20; balance 0; upgrade owned once |
| One below | Balance 19, cost 20 | Confirm button disabled; label shows "Need 1 more Patina"; no purchase |
| One above | Balance 21, cost 20 | Purchase succeeds; balance 1 |
| Duplicate claim | Buy same upgrade twice / deliver same order twice | Second request is a no-op; balance unchanged; single ownership |
| Clean boundary | 8 taps standard delivered | +2 clean bonus; 9 taps delivered → no bonus, still completes |
| Final choice | No option selected | Continue disabled; both options equally available, no default timer |

### 3.5 Combo / chain rules

- A **chain** is a sequence of valid merges. It starts at step 1 on the first valid merge; each subsequent valid merge within **4.0 s** (`ASM`) increments the step, capped at **6**. The window refreshes on each valid merge.
- Step 7 does not exist: at step 6 the next valid merge keeps the step at 6 until the 4 s gap, then resets to step 1.
- Reset conditions: 4.0 s without a valid merge, invalid merge, order completion/restoration, pause, popup, Set Aside, chapter change, app background.
- The chain affects **feedback only** (colour/pattern ring, particle count, pitch note, tiny nudge) — never Patina, item outcome or drop rates. It is skill-driven and deterministic. Colour/pattern/pitch values are owned by `reward-map.md` §2.

### 3.6 State model and transitions

| State ID | State | Entry condition | Exit condition / event | Notes |
|---|---|---|---|---|
| `SYS-001` | Boot | App launch | Config, save and strings loaded → `SYS-002` (or save-error dialog) | ≤4.0 s cold start target; no network |
| `SYS-002` | Main Menu | Boot complete / return from shop | Continue/New Game → `SYS-003`; Settings/Journal/Atrium open as overlays | Save loaded; Continue is primary when a save exists |
| `SYS-003` | Order Select | Enter shop or close overlay | Start/Resume order → `SYS-004`; chapter opening → `SCR-STORY-01` → `SYS-004` | Up to 1/2/2/3 active orders by chapter; tray shows available, active, Set Aside |
| `SYS-004` | Board Active | An order is active and no drag/modal | Tap/drag item → `SYS-005`; tap drawer → stays; deliver → `SYS-007`; pause → `SYS-010`; modal → `SYS-011` | Board accepts input; hint/undo/set aside available |
| `SYS-005` | Item Dragging | Pointer down + 8 dp move or select-drag | Drop valid → `SYS-006` (merge) or `SYS-004` (move); invalid → `SYS-004`; cancel/back → `SYS-004` | Input locked to one pointer; pause cancels drag |
| `SYS-006` | Merge Resolving | Valid recipe accepted | Resolve result, combo update, feedback schedule → `SYS-004` | ≤100 ms to first feedback; gameplay state committed immediately even if animation is interrupted |
| `SYS-007` | Restoration | Final item delivered | `ANM-GP-016` completes or is skipped → `SYS-008` | Idempotent reward ledger commit before animation; input blocked except Skip |
| `SYS-008` | Memory Reveal | Restoration finished | Memory card dismissed or skipped → `SYS-009` | Beat added to Journal regardless of skip; save |
| `SYS-009` | Order Complete / Tidy | Memory dismissed | Tidy leftovers, award Patina once, unlock next order → `SYS-003`; if chapter complete → `SCR-CHAPTER-01` → `SYS-003`; if final → `SCR-FINAL-01` | Clean bonus calculated from saved tap count; next-order preview shown |
| `SYS-010` | Paused | Pause/back/focus loss | Resume → `SYS-004`; Settings/Journal/Atrium → `SYS-011`; Restart Order → confirm → `SYS-004`; Quit to Menu → `SYS-002` | Auto-save on entry; audio ducks; timers frozen (only combo window) |
| `SYS-011` | Modal Overlay | Order/Journals/Atrium/Settings/Upgrade/Confirm/Hint/Error | Close → prior state | Stack discipline: top overlay only; back closes top; board input blocked |
| `SYS-012` | Save / Error Recovery | Save write failure, corrupt save, storage full | Retry / Load backup / Continue offline with warning → `SYS-002` or prior state | Plain-language dialog; raw errors only in sanitized logs; never loses a completed order |

**Simultaneous resolution order:** if a valid merge and an order delivery are requested in the same frame (for example a double-tap during animation), commit order is (1) merge, (2) delivery, (3) reward ledger; the input queue drops duplicate delivery requests. If a chapter completion and final order occur together, chapter bonus posts before the chapter overlay.

### 3.7 Edge cases

| Case | Rule |
|---|---|
| Zero drawer taps / empty board | Valid; hint highlights the drawer; Set Aside/Restart Order remain available |
| Board full | Cannot occur in normal play (maximum simultaneous items = 22 legacy + 11 + 11 = 44 < 63 cells), but if database corruption fills it: spawn refuses with a toast; merges remain available; Set Aside frees cells |
| No legal merge and drawer empty, final not built | Unreachable through legal actions. Defensive fallback: hint highlights "Restart Order"; restart confirmation resets that order; state logged as `ERR-BOARD-001` in QA builds only |
| Rapid drawer taps | Serialized queue at most one spawn per 120 ms; extra taps beyond charges show empty-drawer feedback; no duplicate items |
| Invalid merge | No state change; item returns; toast explains the lane/tier rule; combo resets; no penalty |
| Double delivery / double purchase | Idempotent by order/upgrade ID; ledger rejects duplicate with no balance change |
| Pause / app background mid-drag | Drag cancels to origin; state saves; combo resets; restore on resume |
| Pause / background during restoration | Restoration state and reward commit are already saved; on resume restoration finishes at its end state or skips to memory reveal |
| Android back / Esc | Closes top overlay → opens Pause → returns to Menu only via confirmed Quit; never discards an order |
| Device rotation | Portrait-only on mobile; rotation ignored; desktop resize reflows to reference canvas with no state loss |
| Storage full / write failure | Keep last good save; show `SCR-ERROR-01` with Retry and "Continue without saving"; no false success |
| Corrupted save primary | Load `save.bak`; if both corrupt, start fresh with warning and quarantine both files; never crash |
| Set Aside an order with final item on board | Allowed; final item stored and restored with the order; delivery still required on resume |
| Order completion with leftovers | Leftover items of that order (including its thread) tidy to the spare-parts jar with `ANM-GP-014`; no Patina; other orders untouched |
| Clock change | No timers, streaks, energy or daily rewards exist; save is unaffected by device clock; combo window is monotonic unscaled game time |

### 3.8 Restart and quit

- **Restart Order** lives in the Pause menu and the order card overflow menu; it requires a confirmation dialog ("Restart this order? Your progress on this order resets. Patina and completed stories are kept."). On confirm, the order resets to its initial state in ≤1.0 s (`ASM-013`). No completed reward is removed.
- **Quit to Menu** from Pause confirms only if an order has unsaved changes (normal play saves before the dialog, so usually no confirmation is needed). The app may be closed at any time; the last autosave is restored.
- **New Game** from the menu requires confirmation and a second explicit "Reset all progress" action; it never happens from an in-game button.

## 4. Objects, power-ups and obstacles

Physics column is `N/A — not a physics game; deterministic grid/state rules`. Counter-play is `N/A — no adversaries`. Earning/use/limit states how each object enters and leaves play.

| Object ID | Name | Category | First order | Behaviour and states | Physics values | Counter-play | Earning / use / limit | Psych rationale | Animation / sound IDs |
|---|---|---|---|---|---|---|---|---|---|
| `OBJ-001` | Board cell | Board | `ANT-01` | Empty → highlighted → occupied; 63 cells; one item per cell | N/A | N/A | Always present; never blocked in launch content | Clear spatial affordance; calm focus (Heuristic) | `ANM-GP-004/010`, `AST-UI-016/017` |
| `OBJ-002` | Parts Drawer | Generator | `ANT-01` | Docked above board; charges 10/11/22; `idle`, `tap-ready`, `exhausted`, `set-aside` | N/A | N/A | Spawns fixed sequence on tap; max one per order; retires when order completes | Predictable source removes luck and supports planning (Heuristic) | `ANM-GP-011/012`, `SFX-BRD-003`, `AST-UI-019` |
| `OBJ-003` | Tier-1 fragment | Merge item | `ANT-01` | Spawned; idle; selected; dragged; merges with identical fragment | N/A | N/A | 4 produced per lane per standard/linked set (5 charged); no purchase | Tactile starting point; visible damage invites mending (Heuristic) | `ANM-GP-001/002/003/005`, `SFX-BRD-003/004` |
| `OBJ-004` | Tier-2 component | Merge item | `ANT-01` | Result of two tier-1 items; merges with identical component | N/A | N/A | Created by merge; never spawned directly | Mid-goal clarity and progress (Limited) | `ANM-GP-005`, `SFX-BRD-004` |
| `OBJ-005` | Tier-3 subassembly | Merge item | `ANT-01` | Result of two tier-2 items; combines with the other lane's tier-3 item (+ Thread when linked) | N/A | N/A | Created by merge; one per lane | "Two halves" insight; completion pull (Heuristic) | `ANM-GP-005/006/007`, `SFX-BRD-005/006/007` |
| `OBJ-006` | Keepsake Thread | Key item | `ANT-11` | Shared `ITM-THREAD-01`; produced at fixed linked taps; merges only with an Open Assembly; resets nothing | N/A | N/A | 1 per linked order; 2 per legacy order; tidied if unused at completion; cannot be bought | Novelty/curiosity; marks story-link theme (Limited) | `ANM-GP-007`, `SFX-BRD-007`, `AST-ITM-THREAD-01`, `AST-UI-047-ICON-THREAD` |
| `OBJ-007` | Open Assembly (`U`, `U1`, `U2`) | Intermediate | `ANT-11` | Result of `A3+B3` (or `C3+D3`); waits for Thread; merges only with Thread | N/A | N/A | Created by merge; never spawned; cannot be delivered | Clear "one thing missing" cue; guided next step (Heuristic) | `ANM-GP-006`, `SFX-BRD-006`, `AST-ITM-ANT11-U` |
| `OBJ-008` | Legacy sub-antique (`S1`, `S2`) | Intermediate | `ANT-20` | Completed linked halves; each waits for its partner; combine into final | N/A | N/A | Created by `U + Thread`; two per legacy order | Long-arc mastery and culmination (Heuristic) | `ANM-GP-007/008`, `SFX-BRD-007/008` |
| `OBJ-009` | Restored Antique (final) | Goal item | `ANT-01` | Created by final recipe; selected; deliverable; not mergeable further | N/A | N/A | One per order; delivered once; leaves board on delivery | Completion and ownership (Research: ownership/endowment) | `ANM-GP-015/016/017`, `SFX-BRD-006/008`, `SFX-ORD-001` |
| `OBJ-010` | Order Card | Order UI | `ANT-01` | `Available`, `Active`, `Set Aside`, `Completed`; shows recipe, story hook, clean count, reward, Deliver/Resume/Set Aside | N/A | N/A | One card per antique; up to 5 per chapter | Goal clarity and next-step preview (Heuristic) | `ANM-GP-015/020`, `SFX-BRD-006/011`, `AST-UI-011` |
| `OBJ-011` | Order Tray | Board UI | `ANT-01` | Horizontal tray above board; active slots 1/2/2/3 by chapter; scrolls when needed | N/A | N/A | Always visible; no paid slots or expansion | Overview and autonomy in choosing what to mend (Heuristic) | `ANM-UI-006/013`, `SFX-UI-004` |
| `OBJ-012` | Spare-parts jar | Tidy sink | `ANT-01` | Appears only as tidy animation destination; stores no active items | N/A | N/A | Takes leftovers at completion; no Patina; cannot be reopened | Clean ending without punishing extra taps (Heuristic) | `ANM-GP-014`, `SFX-BRD-011` |
| `OBJ-013` | Hint ring / callout | Assist UI | `ANT-01` | Pulses around next legal inputs; static dotted outline in reduced motion; text states action | N/A | N/A | Unlimited free; never auto-executes | Autonomy-preserving help; competence (Limited) | `ANM-UI-015`, `SFX-BRD-012`, `AST-UI-038-ICON-HINT` |
| `OBJ-014` | Patina upgrade | Cosmetic unlock | `CH-01` | Locked → affordable → owned; 12 items at 20 Patina; cosmetic only | N/A | N/A | Earned only by orders/chapters/epilogue; bought in Atrium/Upgrade; one-time | Ownership and self-expression; no power (Heuristic) | `ANM-JUICE-010`, `SFX-ORD-004`, `AST-UI-050-ICON-UPGRADE` |
| `OBJ-015` | Journal entry | Collection | `ANT-01` | Locked silhouette → unlocked; page shows antique, owner, recipient, two-line memory, replay | N/A | N/A | One per restored antique; permanent; no paid pages | Narrative transportation and completion (Limited) | `ANM-SCR-005`, `SFX-ORD-002`, `AST-UI-040-ICON-JOURNAL` |
| `OBJ-016` | Atrium pedestal / display slots | World progression | `ANT-01` | Empty → filled as antiques restore; center pedestal holds final Regulator by window or bench choice | N/A | N/A | 20 slots + final choice; cosmetic upgrades sit around them | Visible world change; ownership (Heuristic) | `ANM-GP-017/018`, `ANM-JUICE-011`, `SFX-BRD-008` |

**Power-ups:** none. There are no boosters, purchasable helpers, timers, lives or paid items. Hint, Undo, Set Aside and Restart are free, always-available supports (`MECH-005`); they are not power-ups and never alter rewards except restoring the player's own state.

## 5. Physics and determinism

`N/A — not a physics game.` No Rigidbody, collider physics, raycast settling or random generation is used for gameplay. All outcomes follow deterministic grid/recipe state rules:

- Board is an array of 63 cells with stable item IDs; merge recipes are a lookup table from an unordered pair of item IDs to one output ID (`data/antiques.json`).
- Drawer output is a fixed sequence per order; `HintSolver` is deterministic: priority (1) deliver final if present, (2) legal merge with priority final/legacy → S → U → tier 3 → tier 2, tie-break by stable item ID, (3) spawn from drawer if charges remain, (4) fallback Restart prompt.
- Cosmetic randomness (particle direction, SFX variant shuffle) uses a seeded PRNG and never affects state. QA builds log the seed.
- State commits synchronously before animations; replaying the same action log from an initial order state produces the same final state on every device. Tests: `verify_antiques.py` 20/20 canonical + 1,020 randomized tie-break replays PASS (`MEASURED` data-level); Unity EditMode property tests are specified (TC-DAT-002, TC-GP-012).
- Low FPS, high-speed taps and resume: the input queue processes actions in order with 120 ms drawer debounce and a 6-action queue cap; when the queue is full additional taps are ignored (no lost state); paused/resumed state is serialized.

## 6. Tutorial and onboarding

Tutorial rules: learn by doing; one idea per prompt; no timer; no punishment; **Skip Tutorial** visible from step 1; saved `tutorialComplete` flag enables auto-skip for returning players on a new game; **Replay Tutorial** in Settings restarts the 14 prompts on a sandbox copy of `ANT-01` without touching real progress. All prompts use localization keys, 150% text-safe cards, captions, and static alternatives in reduced motion; keyboard focus follows the highlighted control.

| Tutorial ID | First order / trigger | Prompt text (exact) | Hand/arrow position | One idea taught | Safe practice moment | Exit condition | Accessibility variant |
|---|---|---|---|---|---|---|---|
| `TUT-001` | First launch, after `STB-001` | "Tap the order card to open your first restoration." | Hand taps `ANT-01` card in tray (center-top) | Order cards hold the goal and the story | No action can fail; card pulses until opened | Order card opened | Focus starts on card; Enter opens; static halo instead of hand |
| `TUT-002` | `ANT-01` board active | "Tap the Parts Drawer to take out the next fragment." | Hand taps drawer dock, top-left of board | Drawer is the only source of fragments | First fragment spawns into the landing cell | First tap lands | Text caption + arrow to drawer; Enter on focused drawer works |
| `TUT-003` | After first spawn | "Drag one fragment onto its matching piece to mend it." | Dotted path from first fragment to second spawn target | Same lane + same tier = merge | Player makes `A1+A1 → A2`; invalid drops just return | First merge resolves | Select with Enter, move with arrows, Enter to merge; hint button also available |
| `TUT-004` | After first merge | "Two repaired parts make a finished half. Make the A side whole." | Ring around remaining A fragments and `A2` pair when present | Tier ladder reaches A3 | Player builds `Mantel Clock Case`; no timer | A3 exists on board | Static ring labels 1-2-3 pip pattern; captions |
| `TUT-005` | A3 exists | "Now mend the B side, then join the two finished halves." | Path from `B` pieces to `B3`; then seam between A3 and B3 | Both lanes are needed; two halves make the antique | Player builds B3 and merges A3+B3 | Final clock exists | Keyboard path; hint highlights next legal merge |
| `TUT-006` | Final exists | "Deliver the restored clock to its order card." | Arrow from final item to `ANT-01` card / Deliver button | Completion and memory are the payoff | Restoration and two-line memory play; Patina counts up | Memory dismissed | Captions for memory; skip button; static tidied jar |
| `TUT-007` | `ANT-02` first active | "Stuck? Tap Hint for the next step. Made a slip? Tap Undo." | Hint and Undo buttons in bottom bar | Free help is always available and never penalized | Player uses Hint once and Undo once; state restores | Either both tried or player taps "Got it" | Focus order reaches buttons; H/U shortcuts announced |
| `TUT-008` | `ANT-03` first active | "Clean Mend: finish at 8 taps for +2 Patina. Extra pieces are tidied, never punished." | Badge `Clean at 8` on order card and drawer | Optional efficiency goal; no penalty for extra taps | Player completes order; clean or not | Order completed | Text + icon badge (not colour-only); 8-step pip pattern |
| `TUT-009` | `ANT-04` first active | "Need room? Set an order aside. Patina upgrades in the Atrium are optional and cosmetic." | Tray menu + Atrium icon | Autonomy and no-pressure economy | Player opens tray menu; may set aside/resume or skip | Player closes prompt or sets aside | Buttons keyboard reachable; 150% text fits |
| `TUT-010` | `ANT-06` first active (CH-02) | "Two drawers can be open now. Pieces only merge with their own order." | Two rings: one on each drawer; caption under cards | Multiple orders share one board without cross-merging | Player can tap both drawers; no cross-order merge allowed | Both drawers tapped once or prompt dismissed | Distinct order-colour labels plus name text; screen-reader announces order name |
| `TUT-011` | `ANT-08` first active | "Check the order card any time to see what each piece becomes." | Ring around order card recipe strip | Transparency of recipe and next step | Player opens order card detail and closes | Detail opened | Recipe shown as text + numbered shapes, not colour-only |
| `TUT-012` | `ANT-11` first active (CH-03) | "A Keepsake Thread is hidden in this drawer. Join the open halves, then add the thread." | Arrow to drawer at tap 5; later to hollow socket and thread token | Linked recipe: `A3+B3 → U`, then `U+Thread → antique` | Thread spawns on tap 5; player can test dropping it on wrong item (refused) | Final compass delivered | Thread icon + text label; socket has hollow vs solid pattern; captions |
| `TUT-013` | `ANT-16` first active (CH-04) | "Three drawers can be open here. Set aside what you are not mending yet." | Ring on tray and three drawer slots | Triaging multiple orders; no penalty to set aside | Player taps each drawer or opens tray menu | Prompt dismissed | Keyboard tray navigation; focus ring |
| `TUT-014` | `ANT-20` first active | "The Voss Regulator needs two linked halves: build the Cased Regulator, then the Heart Movement, then join them." | Rings on A/B lanes, then C/D lanes, then final combine | Legacy Assembly: two sub-antiques combine into the final | Player builds at least one sub-antique; hint guides | Final antique delivered | Step list with checkboxes and text; no reliance on colour |

First-10-orders coverage: `ANT-01` (TUT-001..006), `ANT-02` (TUT-007), `ANT-03` (TUT-008), `ANT-04` (TUT-009), `ANT-05` (no new prompt; consolidation), `ANT-06` (TUT-010), `ANT-07` (practice), `ANT-08` (TUT-011), `ANT-09` (practice), `ANT-10` (consolidation + chapter clue). Wrong input receives a gentle prompt pulse (`ANM-TUT-004`) and a specific rule sentence; no "wrong" buzzer and no timer.

## 7. Hints, undo and assist

- **Hint button:** bottom action bar (`SCR-SHOP-01`), keyboard `H`. **Unlimited and free**; no daily cap, no ad, no purchase. It highlights the next legal action in `HintSolver` priority order, shows a one-line callout (for example "Join the Mantel Clock Case and Clock Movement"), and pulses the relevant cells with rings and a dotted path. It never executes the action.
- **Hint validity:** generated from the same recipe graph and drawer sequence as play. For every reachable board state, `HintSolver` returns a legal action or the defensive Restart prompt. Tested by TC-GP-009..011 and the 20/20 canonical replay.
- **Undo:** up to **10** board actions, free; reverses spawn, move and merge exactly, including drawer charge/tap count. It does not undo delivery, memory reveal, purchases or story beats. No cost, no effect on clean bonus beyond restoring exact state. Empty stack disables the button.
- **Set Aside / Resume:** free; stores item multiset and drawer state per order; removes its items from the board; resumes into the same multiset in deterministic free cells. No Patina loss.
- **Restart Order:** free; resets one active order to its start after confirmation; completed orders and Patina never touched.
- **Auto-assist:** there is no fail count to trigger assistance because there is no fail state. Instead, after **3 consecutive invalid merge/drop attempts** on the same order, the next toast adds a rule-specific sentence and the Hint button gets one gentle pulse (`ANM-UI-015`). It never nags, never blocks, and is recorded in tutorial/assist flags only locally.
- **Paid hints:** `N/A — no purchases exist in this game`.

## 8. Failure and recovery

- **No fail state** (`DEC-007`): there is no lose screen, no lives, no countdown, no "1 move short". Near-miss messaging is `N/A`.
- **Stuck recovery:** Hint → Set Aside other orders → Restart Order. The player can always recover without spending money or losing completed progress.
- **Restart target:** Restart Order returns to playable board in **≤1.0 s** from confirmation (`ASM-013`), measured in TC-PRF-004.
- **Interruptions:** app background/call/focus loss auto-pauses (`SYS-010`) and saves. Returning restores the exact board/drawer state; a drag in progress cancels to origin. A restoration in progress resumes at its committed end state or skips to the memory reveal.
- **Error dialogs:** save failure/corruption uses `SCR-ERROR-01` with plain language, Retry, Load backup, and Continue offline; no raw error codes shown to players.
- **Kind next step after any error:** return to the last safe state with a clear primary action; never end on a cold or blaming screen.

## 9. Mechanic list and rationale

| Mechanic ID | Name | Description and rules | Introduced order | Mastery arc | Psych rationale (need, principle, evidence strength) | UX risk and mitigation |
|---|---|---|---|---|---|---|
| `MECH-001` | Merge & Mend | Two-lane pair merging, A3+B3 final assembly, deterministic 10-charge drawer, delivery to order card | `ANT-01` | First: follow prompts and merge pairs. Practice: plan drawer taps, build both lanes, manage cell space. Expert: finish in exact clean taps while setting up chain feedback. | **Competence** via clear rule mastery; **calm** via tactile direct manipulation; flow/sawtooth (`player-experience-principles.md` §3, §8; Heuristic). | Risk: repetitive tapping (`RSK-001`). Mitigation: 20 curated orders, max 22 taps, distinct item art, chain feedback, free hint/undo; playtest time-on-task. |
| `MECH-002` | Two Restoration Drawers | From `ANT-06`, up to two active orders share the board; each has its own drawer, sequence and items; no cross-order merges | `ANT-06` | First: open second order and notice matching names still do not merge. Practice: alternate orders, keep space. Expert: interleave clean runs for chain continuity. | **Autonomy** (choose what to mend next) and **competence** (planning); self-determination (`player-experience-principles.md` §8; Research for autonomy, Heuristic for load). | Risk: board clutter/confusion (`RSK-003`). Mitigation: order name labels, clear slot cap, Set Aside, landing rule, tutorial TUT-010; test with 2 drawers. |
| `MECH-003` | Keepsake Thread | From `ANT-11`, linked orders produce a Keepsake Thread at fixed taps; `A3+B3 → Open Assembly`, `Open Assembly + Thread → antique`; thread cannot be used elsewhere | `ANT-11` | First: spot the hollow socket and drag the thread. Practice: predict the tap-5 thread and build U first. Expert: hold thread or U for chain timing and clean-tap finish. | **Curiosity** and **novelty**; a rule-change that reframes the recipe as a story link (Limited). | Risk: rule overload (`RSK-002/003`). Mitigation: TUT-012, hollow socket shape cue, hint names exact action, one new idea at `ANT-11`. |
| `MECH-004` | Three Drawers & Legacy Assembly | From `ANT-16` three active orders; `ANT-20` requires two linked sub-antiques (`S1`, `S2`) that combine into the final Regulator | `ANT-16` / `ANT-20` | First: manage three drawers with Set Aside. Practice: build each legacy half separately. Expert: sequence taps and merges for a continuous chain and clean finish. | **Competence/mastery** and **completion**; culmination of all prior rules (`player-experience-principles.md` §8; Heuristic). | Risk: finale too long or confusing. Mitigation: 22 charges only once, 14-min base time, TUT-014, two sub-goals visible on card, hint priority; test in Round 2. |
| `MECH-005` | Free Assist Set | Unlimited Hint, 10-step Undo, Set Aside, Restart Order; auto-assist after 3 invalid attempts | `ANT-01` / `ANT-02` | First: use hint/undo once. Practice: set aside to declutter. Expert: rarely needed; still available. | **Autonomy** and **competence**; assistance preserves control and reduces frustration (Limited/Heuristic). | Risk: hints trivialize play. Mitigation: hints show one legal step, never auto-play; no reward penalty for using them; players who want challenge can ignore them. |
| `MECH-006` | Memory & Living Shop | Every delivery triggers restoration + two-line memory; Journal records 20 stories; Atrium shelves fill; Patina buys cosmetic room upgrades; final display choice + epilogue | `ANT-01` | First: watch first restoration. Practice: revisit Journal and upgrade rooms. Expert: complete all stories and choose the final display. | **Relatedness/ownership** and **curiosity**; narrative transportation and visible progress (`player-experience-principles.md` §8; Limited/Heuristic). | Risk: story interrupts flow (`RSK-002`). Mitigation: two lines max, skippable, replayable, restoration 1.4 s, captions; playtest story engagement. |

## 10. Prototype acceptance criteria

- [ ] Core Merge & Mend rule is explainable in one sentence and playable in the greybox prototype.
- [ ] Player goal, rules, feedback and consequence are clear for standard, linked and legacy orders.
- [ ] Delivery, hint, undo, set aside, pause, resume, save and exit paths work; no fail state exists by design.
- [ ] The one thing that must be fun (merge click + immediate story payoff) is the first thing tested.
- [ ] Every mechanic has a Psych Rationale, mastery arc, UX risk, mitigation and edge cases.
- [ ] No unsupported common merge-game feature (energy, paid boosters, loot boxes, timers, ads) is included.
- [ ] Gate 4 prototype pass test is executed and recorded; outcome **HOLD — awaiting prototype test results** (`OQ-001`) until then.

**Compliance note:** this file specifies only ACTIVE modules (mechanics, game feel references, accessibility constraints, progression hooks). It defines no ads, purchases, energy, timers, random rewards or gambling mechanics. `verify_antiques.py` passed 20/20 canonical replays and 1,020 randomized tie-break replays at data level; no Unity play-mode test has been run yet (HOLD).
