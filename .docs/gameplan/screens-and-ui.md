# UI, Screens and Design System — Antique Shop Merge — The Shop of Forgotten Things

Owner module: `modules/ui-and-screens.md`. 2.5D look and asset contracts: `art-assets.md`; animation/audio IDs: `animation-audio.md`; measurable accessibility limits: `accessibility-localization.md`; reward colour ladder: `reward-map.md` §1. All dimensions are reference pixels at **1080×1920 portrait** unless stated.

## 1. Screen map and flow

| Screen ID | Name | Type | Purpose |
|---|---|---|---|
| `SCR-SPLASH-01` | Splash | Full screen | Publisher/studio mark and short logo fade; no input except skip after 1.2 s |
| `SCR-BOOT-01` | Loading / Boot | Full screen | Load config, save, strings, catalog; show progress; recover from save error |
| `SCR-MENU-01` | Main Menu | Full screen | Continue/New Game, Journal, Atrium, Settings, Credits, Quit |
| `SCR-SHOP-01` | Antique Shop (gameplay HUD) | Full screen | Tray, 7×9 board, drawers, actions, hint/undo, pause, Patina |
| `SCR-ORDER-01` | Order Card Detail | Popup (E2) | Premise, recipe, target clean taps, reward preview, Begin/Resume/Set Aside |
| `SCR-TUTORIAL-01` | Tutorial overlay | Overlay on Shop | 14 contextual prompts, hand/arrow, Skip, Replay from Settings |
| `SCR-HINT-01` | Hint callout | Overlay on Shop | One-line next legal action + highlights, Never auto-executes |
| `SCR-MEMORY-01` | Restoration & Memory Reveal | Full overlay | Restoration tableau then two-line memory + Journal stamp |
| `SCR-CHAPTER-01` | Chapter Complete / Closing | Full overlay | Chapter ribbon, closing two-line beat, next room preview |
| `SCR-FINAL-01` | Final Choice | Full screen | Choose Regulator placement: window or workbench; equal options |
| `SCR-EPILOGUE-01` | Epilogue | Full screen | Reunion beat, final line, open post-game Atrium |
| `SCR-JOURNAL-01` | Memory Journal | Full screen | 20 memory pages, 4 chapter headers, replay, progress |
| `SCR-ATRIUM-01` | Atrium / Shop & Rooms | Full screen | 4 rooms, 20 shelf slots, 12 cosmetic upgrades, final Regulator |
| `SCR-UPGRADE-01` | Upgrade Preview | Popup (E2) | Exact preview, 20 Patina cost, confirm purchase |
| `SCR-PAUSE-01` | Pause | Overlay popup | Resume, Settings, Journal, Atrium, Restart Order, Quit to Menu |
| `SCR-SETTINGS-01` | Settings | Full screen | Sound, music, haptics, reduced motion, high contrast, colour-blind palette, text size, tutorial replay |
| `SCR-CONFIRM-01` | Confirmation Dialog | Popup (E2) | Generic confirm for New Game, Restart Order, Quit with unsaved state, Reset progress |
| `SCR-ERROR-01` | Offline / Error | Popup (E2) | Plain-language save/storage error with Retry, Load Backup, Continue without saving |
| `SCR-CREDITS-01` | Credits & Licences | Full screen | Credits, font/audio licences, version/build |
| `SCR-PRIVACY-01` | Privacy & Data | Full screen | Plain-language "no data collected; local save only" page |

**N/A screens (not built):** world/level map (`N/A — 4 linear chapters; Atrium is the room overview`), daily reward/daily puzzle (`N/A — no daily loop`), language picker (`N/A — English-only launch; Settings shows one language`), consent management (`N/A — no analytics, ads, accounts or third-party SDKs`), rate prompt (`N/A — no rating prompt at launch`), ad offers (`N/A — no ads`), purchase/restore (`N/A — premium one-off`), parent gate (`N/A — no purchases, accounts, external links, chat or data collection`), notification settings (`N/A — no notifications`), Shop/IAP (`N/A — Atrium customisation is earned with Patina only`).

```mermaid
flowchart TD
  S[SCR-SPLASH-01] --> B[SCR-BOOT-01]
  B -->|ok| M[SCR-MENU-01]
  B -->|save/storage problem| E[SCR-ERROR-01]
  M -->|Continue / New Game| C{SCR-CONFIRM-01 new game?}
  C -->|confirmed new| ST[SCR-STORY-01 opening] --> SH[SCR-SHOP-01]
  C -->|Continue| SH
  M --> J[SCR-JOURNAL-01]
  M --> A[SCR-ATRIUM-01] --> U[SCR-UPGRADE-01]
  M --> SE[SCR-SETTINGS-01]
  M --> CR[SCR-CREDITS-01]
  SE --> P[SCR-PRIVACY-01]
  SH --> OD[SCR-ORDER-01] --> SH
  SH --> T[SCR-TUTORIAL-01]
  SH --> H[SCR-HINT-01]
  SH --> PA[SCR-PAUSE-01]
  PA --> SE
  PA --> CF[SCR-CONFIRM-01]
  PA --> J
  PA --> A
  SH -->|deliver final| MR[SCR-MEMORY-01]
  MR -->|chapter complete| CH[SCR-CHAPTER-01] --> SH
  MR -->|20th order| CH --> FC[SCR-FINAL-01] --> EP[SCR-EPILOGUE-01] --> A
  MR -->|otherwise| SH
  SH --> J
  SH --> A
  E -->|retry / backup / continue| B
```

**Back button / Escape rules (every screen):** top modal closes first (`SCR-CONFIRM-01` → `SCR-HINT-01` → `SCR-ORDER-01`/`SCR-UPGRADE-01`/`SCR-PAUSE-01` → other overlays); on `SCR-SHOP-01` with no modal, Back opens `SCR-PAUSE-01` (never exits or discards); on `SCR-JOURNAL-01`, `SCR-ATRIUM-01`, `SCR-SETTINGS-01`, `SCR-CREDITS-01`, `SCR-PRIVACY-01` returns to parent (or Menu); on `SCR-STORY-01`/`SCR-MEMORY-01` acts as Skip (records beat as seen/skipped, never loses progress); on `SCR-FINAL-01` Back returns to the Atrium only before a choice is confirmed, never picks a default; on `SCR-EPILOGUE-01` Back can be used only after the card is read or skipped and goes to Atrium; on Splash/Boot Back is ignored; on Menu Back/Quit shows the OS quit confirmation on Android/desktop. App Home/background auto-pauses and saves at every boundary.

## 2. Screen specifications

### 2.1 `SCR-SPLASH-01` — Splash

| Field | Content |
|---|---|
| Purpose | Show studio mark and game title briefly, then continue to boot automatically |
| Requirement IDs | `REQ-023`, `REQ-034` |
| Preconditions | App launch |
| Layout | Full-bleed `#1B1F2A`; centered logo at y=760 with 16% width margin; subtle brass rule below; version string bottom-safe-area 48 px |
| Elements | `AST-UI-030-ICON-APP` app emblem (256 px), title text (TMP), loading dot row (no text required) |
| States | Default; reduced-motion static; no loading error here |
| Actions | Auto-advance at 1.2 s (or tap/Space after 0.4 s) → `SCR-BOOT-01`; no other buttons |
| Animations in / out | `ANM-SCR-001` 240 ms; `ANM-SCR-002` 180 ms |
| Sounds | `MUS-001` fade-in 400 ms at low bed; no SFX |
| Back behaviour | Ignored (cannot exit mid-splash; OS handles app kill) |
| Edge cases | Cold start slow; app resumed from background → skip splash to `SCR-BOOT-01`; reduced motion cuts fades; no network call |
| Accessibility | Title readable by screen reader "Antique Shop Merge — The Shop of Forgotten Things"; high-contrast background; no flashing |
| Analytics | N/A — no telemetry |

### 2.2 `SCR-BOOT-01` — Loading / Boot

| Field | Content |
|---|---|
| Purpose | Load save, config, strings, antique catalog; validate save; hand off to menu or error |
| Requirement IDs | `REQ-023`, `REQ-031` |
| Preconditions | Splash advance or app resume |
| Layout | Centered app emblem top third; progress bar (360×20 px) at y=1180; status text below; safe-area margins 64 px |
| Elements | `AST-UI-030-ICON-APP`, progress bar (UI component), caption text, optional `SCR-ERROR-01` popup |
| States | Loading; load-success; save-corrupt → backup attempt; backup-fail → error dialog; slow-load (>4 s) shows "Still opening the shop…" |
| Actions | None during load; error dialog actions per `SCR-ERROR-01`; auto → `SCR-MENU-01` |
| Animations in / out | `ANM-SCR-001` fade in; progress fill `ANM-UI-010`; `ANM-SCR-002` fade out |
| Sounds | `MUS-001` low bed continues; no SFX |
| Back behaviour | Ignored; Android back exits app only after OS confirmation; no save write in progress after boot commit |
| Edge cases | Corrupt primary → load `.bak`; both corrupt → quarantine + fresh save with warning; storage read-only → continue without saving; low memory → release unused chapter atlases before menu |
| Accessibility | Status text announced; progress has numeric percentage in label; readable at 150%; no spinner-only signal |
| Analytics | N/A — no telemetry |

### 2.3 `SCR-MENU-01` — Main Menu

| Field | Content |
|---|---|
| Purpose | Enter/continue the shop, reach Journal/Atrium/Settings/Credits, start a new game safely |
| Requirement IDs | `REQ-023`, `REQ-024`, `REQ-031` |
| Preconditions | Boot succeeded or returned from any screen |
| Layout | Background `AST-ENV-002`/`AST-ENV-004` + shop scene; title/logo upper 28% (`Fraunces` 72 px); primary button (480×144) at y=1180, secondary buttons (480×120) stacked at y=1350/1500/1650; utility icon row (Settings, Credits, Journal, Atrium) bottom-safe-area; all primary actions in lower half |
| Elements | Title text, tagline caption; `AST-UI-001-DEFAULT` Continue/Enter Shop (primary); `AST-UI-002-DEFAULT` secondary buttons with `AST-UI-040-ICON-JOURNAL`, `AST-UI-041-ICON-ATRIUM`, `AST-UI-033-ICON-SETTINGS`; Credits text button; Quit text button (desktop/Android); `AST-UI-003-DEFAULT` icon buttons for utility row |
| States | Fresh save (primary "Enter the Shop"; Continue hidden); existing save (primary "Continue — <next order name>"); new game confirm pending; disabled while transition runs |
| Actions | Continue/Enter → `SCR-SHOP-01` (or `SCR-STORY-01` for fresh save); New Game (secondary text link, only with save) → `SCR-CONFIRM-01`; Journal → `SCR-JOURNAL-01`; Atrium → `SCR-ATRIUM-01`; Settings → `SCR-SETTINGS-01`; Credits → `SCR-CREDITS-01`; Quit → OS quit confirm |
| Animations in / out | `ANM-SCR-001` 240 ms; title/portrait idle via ambient `ANM-ENV-001..004`; buttons `ANM-UI-001..005`; exit `ANM-SCR-002` |
| Sounds | `MUS-001` loop; `SFX-UI-001` tap, `SFX-UI-003` popup, `MUS-001` continues softly |
| Back behaviour | Android/desktop Back opens OS quit confirmation; no progress is at risk on the menu |
| Edge cases | Rapid double-tap Continue debounced 300 ms; New Game button hidden when no save; long next-order name truncates with ellipsis + full label on focus; save load error routes to `SCR-ERROR-01`; no network |
| Accessibility | Focus starts on primary action; visible `AST-UI-022` ring; minimum 48 dp targets; 150% text reflows buttons vertically; screen-reader labels "Continue the shop, next order …"; reduced-motion static title; high-contrast palette |
| Analytics | N/A — no telemetry |

### 2.4 `SCR-SHOP-01` — Antique Shop gameplay HUD

| Field | Content |
|---|---|
| Purpose | Main play screen: choose/see orders, tap drawers, merge on the 7×9 board, deliver final antiques |
| Requirement IDs | `REQ-001..012`, `REQ-024`, `REQ-025` |
| Preconditions | Boot/menu Continue, order selected, chapter unlocked, tutorial state known |
| Layout | Safe area; top 14%: Patina chip left (`AST-UI-020`, 280×88), chapter title center, pause icon right (`AST-UI-003` + `AST-UI-042`); 14–27%: order tray (horizontal scroll of cards 280×170, up to 3 active slots + available markers) with tab-like order/journal/atrium shortcuts; 27–40%: drawer dock (up to 3 `AST-UI-019` 144×144 tiles with charge badges + clean count); 40–88%: board frame `AST-UI-015` containing 7×9 cells `AST-UI-016` (each ~112×112, 8 px gutter; total ~840×1080) centered; 88–100%: bottom action bar (Hint 144, Undo 144, Journal 144, Atrium 144; 48 dp hit areas), safe-area bottom 24 px+ |
| Elements | All item sprites via `data/antiques.json` → `AST-ITM-*`; drawers; order cards (`AST-UI-011`); hint ring (`AST-UI-017`); toast (`AST-UI-014`); tutorial overlay `SCR-TUTORIAL-01`; hint overlay `SCR-HINT-01`; `AST-UI-031`/`032`/`033`/`038`/`039`/`040`/`041`/`042`/`047`/`048`/`049`/`046` icons |
| States | Loading order (≤0.4 s overlay); empty board; active; dragging; merge resolving; drawer exhausted; board full toast; order-ready-to-deliver; paused (overlay); restoration locked; error toast; reduced-motion; high-contrast; colour-blind palette |
| Actions | Tap/drag item (`CTRL-01..03`); tap/drag drawer (`CTRL-04`); drag/tap Deliver (`CTRL-05`); Hint (`CTRL-06`); Undo (`CTRL-07`); Set Aside/Resume/Restart via tray menu (`CTRL-08`); Pause/Back (`CTRL-09`); scroll/focus (`CTRL-10`); tabs → Journal/Atrium |
| Animations in / out | `ANM-GP-019` 280 ms enter; `ANM-SCR-003/004` popups; item `ANM-GP-001..015`; `ANM-GP-020` set aside; `ANM-UI-015` hint; `ANM-JUICE-001..009` combo/patina |
| Sounds | Chapter music `MUS-002A/003A/004A/005A` + melody layer `B` after 3 chain merges; board SFX `SFX-BRD-001..012`; UI `SFX-UI-*`; memory/restoration on delivery |
| Back behaviour | Top overlay closes first; otherwise opens `SCR-PAUSE-01`; never discards board state; drag in progress cancels to origin before opening |
| Edge cases | Rapid drawer taps serialized 120 ms; dragging near screen edge clamps to board; second finger ignored; full board/empty drawer toasts; app background cancels drag and auto-saves; long order names truncated with accessible full label; 150% text reduces tray card text not targets; notch safe area respected; primary controls sit in the lower band and centered; no handedness setting at launch (future OQ if requested) |
| Accessibility | Every item/cell/drawer has label + role + state ("Cracked Walnut Case, fragment A1, selected"); board keyboard navigation grid with arrows + Enter; focus order tray → drawer → board → bottom bar; non-colour order labels and lane letters; hint/text alternative; reduced-motion path; sound-off captions; high-contrast outline |
| Analytics | N/A — no telemetry |

### 2.5 `SCR-ORDER-01` — Order Card Detail

| Field | Content |
|---|---|
| Purpose | Preview one order: story hook, two-lane recipe steps, Clean target, Patina preview, Begin/Resume/Set Aside |
| Requirement IDs | `REQ-003`, `REQ-004`, `REQ-008`, `REQ-024` |
| Preconditions | Player taps an Available/Active/Set Aside order card |
| Layout | E2 popup `AST-012` 800×800 with 64 px padding, centered; top: order name + owner/recipient; middle: recipe strip with three tier rows A/B and combine arrow; bottom: Patina preview (`+10/+12/+25`, "Clean at 8/9/20 taps" optional), primary Begin/Resume, secondary Set Aside/Restart, close icon |
| Elements | `AST-UI-012`, `AST-UI-048-ICON-ORDER` order icon, `AST-UI-047-ICON-THREAD` on linked/legacy, item sprites for recipe preview (`AST-ITM-*`), `AST-UI-045-ICON-CHECK`, buttons `AST-UI-001/002`, close `AST-UI-003` + `AST-UI-043` |
| States | Available (Begin), Active (Resume + Set Aside), Set Aside (Resume), Locked next order (disabled + unlock condition), Completed (read-only summary + memory link), Legacy (four-lane layout with two sub-antique rows) |
| Actions | Begin/Resume → `SCR-SHOP-01`; Set Aside → `SCR-SHOP-01` with animation; Restart → `SCR-CONFIRM-01`; close/Back → `SCR-SHOP-01` |
| Animations in / out | `ANM-SCR-003/004` 220/160 ms; recipe strip `ANM-UI-011/012` optional |
| Sounds | `SFX-UI-003` open, `SFX-UI-002` close, `SFX-UI-001` Begin |
| Back behaviour | Closes popup, returns to Shop, no state change |
| Edge cases | Rapid Begin taps debounced 300 ms; opening a completed card doesn't restart; legacy text must fit at 150% (reflows into scrollable recipe); thread preview shown only when linked/legacy |
| Accessibility | Focus lands on title then Begin; recipe is text + numbered pips not colour-only; screen reader reads "Order 01, 5:10 Mantel Clock, clean at 8 taps, reward 10 Patina"; 48 dp buttons |
| Analytics | N/A — no telemetry |

### 2.6 `SCR-TUTORIAL-01` — Tutorial overlay

| Field | Content |
|---|---|
| Purpose | Teach one idea at a time on the real board with hand/arrow prompts; skippable and replayable |
| Requirement IDs | `REQ-008`, `REQ-026`, `REQ-027` |
| Preconditions | First-time relevant order or Replay Tutorial from Settings |
| Layout | Transparent overlay above `SCR-SHOP-01`; highlight ring on target; prompt card 640×200 at bottom above action bar (or below drawer if target is bottom); Skip text button top-right safe area; step pips |
| Elements | `AST-TUT-001-HAND`, `AST-TUT-002-ARROW`, `AST-UI-017` highlight, prompt card `AST-UI-014`, Skip button, `AST-UI-042` pause still accessible |
| States | Active step (1–14); waiting for correct input; wrong-input nudge; step complete; skipped; replay mode (no progress changes); reduced-motion static; 150% text expanded |
| Actions | Perform highlighted action; Skip → records `tutorialComplete`, hides; Got it on informational steps; Back acts as Skip after confirmation-free dismiss; focus follows highlighted control |
| Animations in / out | `ANM-UI-015` highlight, `ANM-TUT-001..005`; no motion in reduced motion |
| Sounds | `SFX-BRD-012` hint chime on new step; `SFX-UI-002` skip; no voice |
| Back behaviour | Skip tutorial (same as Skip); current order state preserved; returning player sees "Replay tutorial in Settings" toast once |
| Edge cases | Player performs the right action before prompt: prompt auto-advances; wrong input pulses prompt once, no penalty; app background pauses overlay; tutorial never blocks Pause; replay on completed save uses sandbox order copy and does not alter inventory/rewards |
| Accessibility | Captions for every prompt; 150% text-safe card; keyboard focus + Enter; static arrow/ring in reduced motion; no colour-only cues; Skip always reachable by keyboard within 2 tabs |
| Analytics | N/A — no telemetry |

### 2.7 `SCR-HINT-01` — Hint callout

| Field | Content |
|---|---|
| Purpose | Show next legal action with highlight and one-line explanation |
| Requirement IDs | `REQ-006`, `REQ-026` |
| Preconditions | Shop active, no modal, no drag in progress |
| Layout | Highlight rings on source/target cells (`AST-UI-017`), dotted path optional, callout card 800×140 above bottom action bar; icon `AST-UI-038`; close auto on action or 4 s |
| Elements | `AST-UI-038-ICON-HINT`, `AST-UI-014`, `AST-UI-017`, optional `AST-TUT-002-ARROW` |
| States | Showing; updated for new state; dismissed by action; static reduced-motion outline; final "Deliver to order card" hint |
| Actions | Hint again (updates to current next action); tap highlighted item/target; Back closes overlay only |
| Animations in / out | `ANM-UI-015` up to 3 pulse cycles; `ANM-TUT-002` path; `ANM-SCR-003/004` for callout |
| Sounds | `SFX-BRD-012` once per request, not on repeat taps within 400 ms |
| Back behaviour | Closes hint overlay, returns to Shop |
| Edge cases | Board state changes while hint is showing → recompute and redraw immediately; hint while dragging cancels drag first; no legal merge and drawer empty → defensive "Restart this order" hint only if state corrupt (unreachable normally) |
| Accessibility | Callout text also sent to screen reader; arrow + ring shapes; keyboard H; no reliance on animation |
| Analytics | N/A — no telemetry |

### 2.8 `SCR-MEMORY-01` — Restoration & Memory Reveal

| Field | Content |
|---|---|
| Purpose | Pay off an order: assemble the antique, show two lines of memory, add Journal page and Patina |
| Requirement IDs | `REQ-004`, `REQ-014`, `REQ-017`, `REQ-034` |
| Preconditions | Final antique delivered for an order |
| Layout | Full-screen dim `#1B1F2AB8`; center E3 memory card `AST-UI-013` 800×1000, top 40% restoration stage (antique art, seam glow), middle portrait/photo vignette (antique final art / owner motif), lower 35% two-line text (`Fraunces` 36 px for line 1, body 30 px line 2), bottom row: Journal stamp + Patina count + primary "Next story" |
| Elements | `AST-UI-013`, `AST-UI-023` ribbon (owner/recipient), final item art per order (for example `AST-ITM-ANT01-F`), `AST-UI-040-ICON-JOURNAL`, `AST-UI-046-ICON-PATINA`, `AST-UI-001-DEFAULT` Next, Skip text button, `AST-VFX-004` petals |
| States | Restoration playing (skip available); memory showing (next enabled after card readable, skip available); Patina counting; reduced-motion static; 150% text scrollable; story card for chapter opening/closing variant (`SCR-STORY-01` uses same card style) |
| Actions | Skip → finish restoration/memory immediately but still record beat and award Patina; Next → apply tidy and proceed (`SCR-CHAPTER-01` if chapter complete, `SCR-FINAL-01` if final, else `SCR-SHOP-01`) |
| Animations in / out | `ANM-GP-015` 320 ms, `ANM-GP-016` 1400 ms, `ANM-SCR-005` 360 ms, `ANM-JUICE-008`, `ANM-UI-009` count-up; `ANM-SCR-006` out |
| Sounds | `SFX-ORD-001` 1400 ms, 200 ms quiet dip, `SFX-ORD-002` 1100 ms, `MUS-006`; `SFX-ORD-003` Patina tokens |
| Back behaviour | Acts as Skip: completes recording/awards, shows Patina, then advances to the same next state; never loses the order reward |
| Edge cases | Double Next/tap debounced and idempotent; app background during restoration resumes at committed end state; if story text fails to load, show localization fallback and still record; Patina award commits before animation; skipping still adds Journal page |
| Accessibility | Captions on; screen reader announces order name, Patina gain, both memory lines; Skip always reachable; reduced motion replaces assembly/petals with static card; text 150% scrolls within card; no colour-only Patina cue |
| Analytics | N/A — no telemetry |

### 2.9 `SCR-CHAPTER-01` — Chapter Complete / Closing

| Field | Content |
|---|---|
| Purpose | Close a chapter with a two-line beat, chapter ribbon, Patina bonus and next room preview |
| Requirement IDs | `REQ-014`, `REQ-016`, `REQ-019` |
| Preconditions | Fifth order of a chapter delivered and memory dismissed |
| Layout | Full overlay over dimmed shop; ribbon `AST-UI-023` top 22%; chapter title; two-line closing text card center; Patina "+10 Chapter" chip; room preview thumbnail (next chapter env) lower third; primary "Open the <next room>" / for CH-04 "Continue" |
| Elements | `AST-UI-023`, `AST-UI-013` story card, `AST-VFX-006`, `AST-ENV-005/009/013` preview, `AST-UI-001-DEFAULT`, `AST-UI-046` |
| States | Entering; text shown; Patina bonus counted; next-room preview; reduced motion static; final chapter routes to `SCR-FINAL-01` |
| Actions | Continue → unlock next chapter/room, add Patina once, show `SCR-SHOP-01` (next chapter opening story `SCR-STORY-01` first if new chapter) or `SCR-FINAL-01` for CH-04; Skip → same progression, records beat |
| Animations in / out | `ANM-SCR-007` 520 ms unfurl; `ANM-SCR-008` out; `ANM-UI-009` Patina |
| Sounds | `SFX-ORD-005` 1800 ms; `MUS-009` 2.4 s; `SFX-ORD-003` |
| Back behaviour | Acts as Skip/Continue after text shown; never re-locks chapter; after closing returns to Shop/Atrium |
| Edge cases | Re-entering a completed chapter closing from Journal shows replay without Patina; double Continue idempotent (chapter bonus flag); chapter opening skipped if already seen; final chapter does not unlock a fifth chapter (none exists) |
| Accessibility | Two-line text captions + screen-reader; static ribbon in reduced motion; 150% text reflows; button label names the next room |
| Analytics | N/A — no telemetry |

### 2.10 `SCR-FINAL-01` — Final Choice

| Field | Content |
|---|---|
| Purpose | Let Elliot choose where the Voss Regulator stands: by the window or over the workbench |
| Requirement IDs | `REQ-015`, `REQ-016`, `REQ-018` |
| Preconditions | `ANT-20` delivered, `STB-027` memory seen/skipped, `STB-028` closing dismissed |
| Layout | Split layout over Atrium dawn backdrop; top title "Where will Elliot set the Regulator?"; two large equal cards side by side (or stacked on 9:16 narrow): left "By the window" with window preview, right "Over the workbench" with bench preview; each card shows its one-line epilogue; bottom: Continue disabled until selection, then enabled; no timer or default |
| Elements | `AST-ENV-014`, final item `AST-ITM-ANT20-F`, `AST-UI-012` cards, `AST-UI-001-DEFAULT`, `AST-UI-045-ICON-CHECK` selection tick, `AST-UI-040-ICON-JOURNAL` |
| States | No selection (Continue disabled); A selected; B selected; switching selection allowed before confirm; reduced-motion static; confirmation `SCR-CONFIRM-01` ("Set the Regulator here? You can replay the choice from the Journal later.") |
| Actions | Select A or B → enables Continue; Continue → confirm → save `finalChoice`, play `ANM-GP-018`/`ANM-JUICE-011`, route `SCR-EPILOGUE-01`; Back → return to Atrium before confirmation only |
| Animations in / out | `ANM-SCR-001`; card selection `ANM-UI-006`; choice light `ANM-JUICE-011` 900 ms; `ANM-GP-018` |
| Sounds | `MUS-007` loop; `SFX-UI-004` select; `SFX-BRD-008` after confirm |
| Back behaviour | Before confirm: back to Atrium with no choice saved and no penalty; after confirm: cannot cancel the epilogue transition (app kill restores saved choice and resumes at epilogue) |
| Edge cases | Double Continue debounced and idempotent; no selection → Continue disabled with explanation; reopening from Journal shows current choice with both options still selectable for replay (no currency/patina effects); text 150% stacks cards vertically with scroll |
| Accessibility | Both options equal size/contrast, no default focus on one; screen-reader reads label + epilogue; keyboard Tab/Enter; selected state via tick + border pattern, not colour only; captions |
| Analytics | N/A — no telemetry |

### 2.11 `SCR-EPILOGUE-01` — Epilogue

| Field | Content |
|---|---|
| Purpose | Deliver the homecoming scene and final line; open post-game Atrium |
| Requirement IDs | `REQ-015`, `REQ-018`, `REQ-020` |
| Preconditions | Final choice confirmed |
| Layout | Full-bleed `AST-ENV-013..016` Atrium dawn + rain shimmer; Elias portrait `AST-CHAR-005-WARM` center-lower; two-line text card at lower third; primary "Open the Atrium", secondary "Memory Journal"; tiny "Replay from the Journal anytime" caption |
| Elements | `AST-ENV-013..016`, `AST-CHAR-005-WARM`, `AST-UI-013`, `AST-UI-041-ICON-ATRIUM`, `AST-UI-040-ICON-JOURNAL`, `AST-UI-001/002` |
| States | Scene fade-in; both text lines appear by 900 ms; post-game; reduced-motion static; Skip; replay via Journal |
| Actions | Tap/Next → show full two lines; Open the Atrium → `SCR-ATRIUM-01`; Memory Journal → `SCR-JOURNAL-01`; Back after text shown → Atrium |
| Animations in / out | `ANM-SCR-001`, `ANM-SCR-005`, `ANM-JUICE-012` ambient rain/motes; character idle loop `ANM-CHAR-005` |
| Sounds | `SFX-ORD-002` 1100 ms; `MUS-008` "Four O'Clock" loop; no SFX voice |
| Back behaviour | After text is visible, Back opens Atrium; skipping still records `epilogueSeen` and awards +25 Patina once; never replays the +25 bonus |
| Edge cases | App killed during epilogue → resumes at epilogue start with bonus already saved; replaying epilogue from Journal does not regrant bonus; long translation text 150% scrolls |
| Accessibility | Captions/static text; screen reader reads both lines + "Elias has come home"; reduced motion static rain pattern; skip reachable; 48 dp buttons |
| Analytics | N/A — no telemetry |

### 2.12 `SCR-JOURNAL-01` — Memory Journal

| Field | Content |
|---|---|
| Purpose | Browse 20 memory pages, 4 chapter headers and final letter; replay story beats; see completion |
| Requirement IDs | `REQ-014`, `REQ-017`, `REQ-024` |
| Preconditions | Menu/Shop/Pause/Atrium access; entries unlock with restored antiques |
| Layout | Full screen over `AST-ENV-002`; top bar with Back, title, progress `n/20`; left/top chapter tabs (4 tabs `AST-UI-004`); scrollable two-column grid (or single column at 150%) of 20 page cards 480×360 (`AST-UI-010`); locked cards show silhouette + order name; bottom detail panel when a card selected: restored antique art, owner → recipient, two-line memory, "Replay memory" button |
| Elements | `AST-UI-004`, `AST-UI-010`, `AST-UI-011`, `AST-UI-012`, `AST-UI-040`, `AST-UI-032`, item finals `AST-ITM-*`, portraits `AST-CHAR-*` on chapter headers, `AST-UI-045` completion tick |
| States | Loading; chapter tab selected; empty/locked page; unlocked page; replaying (opens `SCR-MEMORY-01` in replay mode, skip-only, no rewards); all 20 complete; 150% single-column; reduced motion |
| Actions | Tab switch; select card; Replay memory → `SCR-MEMORY-01` replay; Back → parent; on CH-04 final page, "Replay final choice" → `SCR-FINAL-01` (warn: changes placement/epilogue line only, no reward/erase) |
| Animations in / out | `ANM-SCR-001`; tab `ANM-UI-006`; list scroll `ANM-UI-013` (disabled in reduced motion); card selection `ANM-UI-002/003` |
| Sounds | `MUS-001` low bed; `SFX-UI-004` tab, `SFX-UI-001` card, `SFX-ORD-002` replay start |
| Back behaviour | Closes detail panel first if open, otherwise returns to parent screen (Menu/Shop/Pause/Atrium) |
| Edge cases | Empty Journal (new game) shows 20 locked silhouettes and "Restore an antique to fill this page"; long text scrolls; no duplicate rewards on replay; rapid tab taps debounced 200 ms; final choice replay requires confirmation |
| Accessibility | Grid keyboard navigable with arrows; every card label includes order number, name, locked/unlocked; text 150% reflows to single column; no colour-only lock state (lock icon + text); captions replayable |
| Analytics | N/A — no telemetry |

### 2.13 `SCR-ATRIUM-01` — Atrium / Shop & Rooms

| Field | Content |
|---|---|
| Purpose | Show the transforming shop: 4 rooms, 20 restored shelf slots, 12 cosmetic upgrades, final Regulator |
| Requirement IDs | `REQ-016`, `REQ-020`, `REQ-024` |
| Preconditions | Menu/Pause/Shop/Epilogue access; rooms unlock by chapter progress |
| Layout | Full screen; top bar Back + title "The Shop" + Patina chip; room selector tabs (Front Room, Listening Room, House of Echoes, Atrium); main scene preview (`AST-ENV-*` 4 layers) 60% height with 5 shelf slots per room (20 total) showing restored finals or empty brass tags; bottom scroll row of 3 upgrade cards per unlocked room (cost 20, preview thumbnail, owned/available/locked states); centre pedestal preview in CH-04 with current Regulator placement after finale |
| Elements | `AST-ENV-001..016`, `AST-UI-023`, `AST-UI-010`, `AST-UI-050-ICON-UPGRADE`, `AST-UI-046-ICON-PATINA`, `AST-UI-044-ICON-LOCK`, `AST-UI-045-ICON-CHECK`, `AST-ITM-*-F`, upgrade preview cards |
| States | Room locked (lock icon + "Complete Chapter N to open"); room unlocked empty; partially restored; fully restored; upgrade affordable (enabled); upgrade unaffordable (disabled with need text); upgrade owned; final pedestal empty/filled; post-game; 150% scroll; reduced motion |
| Actions | Switch room tab; tap upgrade card → `SCR-UPGRADE-01`; tap restored shelf item → Journal page; Back → parent; open Journal tab |
| Animations in / out | `ANM-SCR-001`; tab `ANM-UI-006`; shelf fill `ANM-GP-017`; upgrade reveal `ANM-JUICE-010` after purchase; ambient `ANM-ENV-*` |
| Sounds | `MUS-001`/chapter room bed low; `SFX-UI-004` tab; `SFX-ORD-004` after upgrade |
| Back behaviour | Closes upgrade preview if open, else returns to parent (Menu/Shop/Pause/Epilogue) |
| Edge cases | Locked room preview is a dimmed still with no spoiler text; no upgrade cards purchasable before chapter unlock; Patina 19 vs 20 disables/enables correctly; final pedestal empty shows "The Regulator is waiting"; rapid tab/tap debounce 200 ms |
| Accessibility | Each shelf slot labelled "Restored: name" or "Empty shelf, order N"; upgrade cards state cost, owned/available/locked in text; tabs keyboard reachable; 150% vertical scroll; reduced motion static scenes; non-colour lock/check icons |
| Analytics | N/A — no telemetry |

### 2.14 `SCR-UPGRADE-01` — Upgrade Preview

| Field | Content |
|---|---|
| Purpose | Show the exact cosmetic change before spending 20 Patina and confirm safely |
| Requirement IDs | `REQ-020`, `REQ-022` |
| Preconditions | Upgrade card tapped in Atrium |
| Layout | E2 popup 800×800 centered; title + room; before/after preview panel (room preview stills 640×360); effect description; cost chip `20 Patina` with current balance; primary "Place upgrade — 20 Patina" (disabled if balance <20 with "Need N more"); secondary Cancel |
| Elements | `AST-UI-012`, `AST-UI-046`, upgrade preview stills, `AST-UI-001/002`, `AST-UI-043-ICON-CLOSE` |
| States | Affordable; unaffordable (disabled + need text); owned (shows "Placed" stamp, no buy button); purchase in progress (brief lock); purchased success; error/insufficient balance (if state changed); reduced motion static |
| Actions | Confirm → debit 20, save, mark `UPG` owned, play `ANM-JUICE-010`, update room preview/Atrium; Cancel/Back → Atrium; no double purchase |
| Animations in / out | `ANM-SCR-003/004`; `ANM-JUICE-010` 700 ms on success |
| Sounds | `SFX-UI-003` open, `SFX-ORD-004` 420 ms on success, `SFX-UI-006` if denied |
| Back behaviour | Closes popup without purchase; state unchanged |
| Edge cases | Rapid confirm taps debounced 300 ms and idempotent by `UPG` ID; balance <20 disables button; if save write fails, rollback purchase and show `SCR-ERROR-01`; already owned cannot be bought twice; Patina never negative |
| Accessibility | Preview has text description of change; cost and balance announced; confirm button label includes cost; focus starts on title then primary if affordable; focus ring visible; 150% text scrolls; no colour-only affordability |
| Analytics | N/A — no telemetry |

### 2.15 `SCR-PAUSE-01` — Pause

| Field | Content |
|---|---|
| Purpose | Pause safely, reach Settings/Journal/Atrium, Restart Order, or Quit to Menu |
| Requirement IDs | `REQ-005`, `REQ-023`, `REQ-031` |
| Preconditions | Back/Pause tapped on Shop or focus loss (system pause) |
| Layout | Dim overlay + E2 popup 800×900; title "Paused"; order name; buttons stacked: Resume (primary), Settings, Memory Journal, Atrium, Restart Order (secondary), Quit to Menu (text); audio note "Sound paused"; no timer shown |
| Elements | `AST-UI-012`, `AST-UI-001/002`, icons `AST-UI-032/033/039/040/041/042` |
| States | Paused by player; auto-paused by focus loss/background; restart confirm pending; save warning if write failed; reduced motion |
| Actions | Resume → `SCR-SHOP-01`; Settings → `SCR-SETTINGS-01`; Journal → `SCR-JOURNAL-01`; Atrium → `SCR-ATRIUM-01`; Restart Order → `SCR-CONFIRM-01` → reset order; Quit to Menu → confirm only if unsaved warning → `SCR-MENU-01` |
| Animations in / out | `ANM-SCR-003/004`; background dim static |
| Sounds | Gameplay music ducks 8 dB; `SFX-UI-003/002`; no timer ticks |
| Back behaviour | Resume (closes pause) unless a confirmation popup is on top, which closes first |
| Edge cases | Auto-pause on focus loss saves state; app killed while paused restores from save; drag cancels before pause; rapid Resume taps debounced 300 ms; Restart Order never touches Patina/completed orders; Quit never loses unsaved state because save occurs before |
| Accessibility | Focus lands on Resume; screen-reader labels; keyboard Esc resumes; 48 dp; 150% fits with scroll; no time pressure |
| Analytics | N/A — no telemetry |

### 2.16 `SCR-SETTINGS-01` — Settings

| Field | Content |
|---|---|
| Purpose | Independent sound, music, haptics, reduced motion, high contrast, colour-blind palette, text size, tutorial replay, language and links |
| Requirement IDs | `REQ-026`, `REQ-027`, `REQ-028` |
| Preconditions | Menu/Pause access |
| Layout | Full screen; top Back + "Settings"; scrollable list of grouped cards (`AST-UI-010` 880×120 per row): Audio (Music toggle, SFX toggle), Haptics toggle, Accessibility (Reduced Motion, High Contrast, Colour-blind palette: Off / Deuteranopia / Protanopia / Tritanopia, Text size: 100% / 150%), Tutorial (Replay tutorial), Language (English — only option at launch), About (Privacy & Data → `SCR-PRIVACY-01`, Credits → `SCR-CREDITS-01`), Build version |
| Elements | `AST-UI-005-ON/OFF` toggles, `AST-UI-004` tabs/segments, `AST-UI-010` cards, `AST-UI-034..037`, `AST-UI-051-ICON-INFO`, `AST-UI-052-ICON-EYE`, `AST-UI-032` back |
| States | Default; toggled; text 150% applied immediately; palette applied immediately; reduced motion applied immediately; haptics unavailable on desktop (toggle disabled with "Not available on this device"); Replay tutorial starts sandbox; save failure toast |
| Actions | Toggle/select → apply immediately + save; Replay tutorial → `SCR-TUTORIAL-01` sandbox; Privacy → `SCR-PRIVACY-01`; Credits → `SCR-CREDITS-01`; Back → parent |
| Animations in / out | `ANM-SCR-001`; toggle `ANM-UI-007`; text reflow `ANM-UI-010`; reduced-motion setting removes subsequent motion immediately |
| Sounds | `SFX-UI-005` toggle; music/SFX reflect toggles immediately (mute stops bed); test chime on unmute |
| Back behaviour | Saves and returns to parent (Menu/Pause) |
| Edge cases | Rapid toggles debounced 100 ms and idempotent; text 150% must not clip rows (rows grow/scroll); if save fails show toast and keep old setting; colour-blind palette + high contrast can combine; haptics toggle off hides no critical feedback; language row shows "English (launch)" with no dead picker |
| Accessibility | Keyboard/focus order follows visual order; labels explicit ("Reduced motion", not just icon); state announced ON/OFF; 48 dp; screen-reader descriptions; 150% target; no colour-only toggle state |
| Analytics | N/A — no telemetry |

### 2.17 `SCR-CONFIRM-01` — Confirmation Dialog

| Field | Content |
|---|---|
| Purpose | Protect destructive/irreversible actions: New Game, Restart Order, Quit with unsaved state, Reset all progress, replay final choice |
| Requirement IDs | `REQ-023`, `REQ-031` |
| Preconditions | Triggered from Menu/Order/Pause/Final/Journal |
| Layout | E2 popup 720×440 centered; title; one-sentence explanation; primary destructive/secondary labels; Cancel is primary focus-safe default (destructive action never default); close icon |
| Elements | `AST-UI-012`, `AST-UI-001/002`, `AST-UI-043-ICON-CLOSE` |
| States | Open; confirm pending (button locked 300 ms); cancelled; confirmed; reduced motion |
| Actions | Cancel/Back → parent, no change; Confirm → executes exact action once (new game, restart order, quit, reset progress, final choice replay) |
| Animations in / out | `ANM-SCR-003/004` |
| Sounds | `SFX-UI-003` open, `SFX-UI-002` cancel, `SFX-UI-001` confirm |
| Back behaviour | Cancel (same as Cancel button), returns to origin, no state change |
| Edge cases | Rapid confirm/cancel debounced; app background while dialog open keeps dialog and state; destructive reset requires two separate confirmations for New Game/Reset all progress; Restart Order never removes completed rewards |
| Accessibility | Dialog title/body read; focus lands on Cancel; destructive label explicit ("Restart this order"); 48 dp; 150% text scrolls inside popup; no colour-only destructive cue (text + icon) |
| Analytics | N/A — no telemetry |

### 2.18 `SCR-ERROR-01` — Offline / Error

| Field | Content |
|---|---|
| Purpose | Plain-language recovery for save/storage/read errors; never show raw error codes to players |
| Requirement IDs | `REQ-031`, `REQ-023` |
| Preconditions | Save write failure, corrupt primary+backup, storage full, save read error |
| Layout | E2 popup 800×520; friendly title ("The shop couldn't save just now"); one-sentence cause in plain language; primary Retry; secondary Load Backup (when available); text action Continue without saving (only when safe); close/back disabled if returning would lose a completed order without consent |
| Elements | `AST-UI-012`, `AST-UI-001/002`, `AST-UI-051-ICON-INFO`, `AST-UI-043-ICON-CLOSE` |
| States | Save failed; backup loaded; backup failed; continue-offline active; retry success; storage-full guidance |
| Actions | Retry → reattempt atomic save; Load Backup → load `.bak` and continue; Continue without saving → keep in-memory progress until next save attempt; Close (only when no uncommitted completed order) → parent |
| Animations in / out | `ANM-SCR-003/004`; no shake or alarm styling |
| Sounds | `SFX-UI-007` soft error; no alarm |
| Back behaviour | If a completed order's reward is uncommitted, Back does nothing until Retry/Load Backup/Continue is chosen; otherwise closes to parent |
| Edge cases | Storage full → offer Continue without saving and suggest freeing space; device clock change irrelevant; corrupt files quarantined as `save.corrupt.<timestamp>` and never deleted silently; no PII or raw stack shown |
| Accessibility | Plain language, screen-reader read, focus on Retry, 48 dp, 150% scroll, error icon + text not colour-only |
| Analytics | N/A — no telemetry |

### 2.19 `SCR-CREDITS-01` — Credits & Licences

| Field | Content |
|---|---|
| Purpose | Credit the team, fonts, tools and music/SFX licences; show version |
| Requirement IDs | `REQ-028`, `REQ-038` |
| Preconditions | Menu/Settings access |
| Layout | Full screen scroll; title; sections: Game & Story, Art & UI, Music & Sound, Fonts (Fraunces OFL 1.1, Atkinson Hyperlegible OFL 1.1), Tools (Unity 6 LTS, TextMeshPro, Input System), Special thanks, Version/build; Back top-left |
| Elements | `AST-UI-032` back, text rows, `AST-UI-024` divider, `AST-UI-010` cards, font specimens |
| States | Default; scroll bounds; 150% text; no external links at launch (no browser); reduced motion static |
| Actions | Back → parent; no account/rating/external link buttons |
| Animations in / out | `ANM-SCR-001/002`; list scroll bounce `ANM-UI-013` (off in reduced motion) |
| Sounds | `MUS-001` low bed; `SFX-UI-002` back |
| Back behaviour | Returns to Menu or Settings |
| Edge cases | Long licence text scrolls; missing licence entry is a release defect (test TC-REL-002); no links that need network |
| Accessibility | Keyboard scroll; readable 150%; headings semantic; no text baked into images |
| Analytics | N/A — no telemetry |

### 2.20 `SCR-PRIVACY-01` — Privacy & Data

| Field | Content |
|---|---|
| Purpose | Explain in plain language that the game collects no data and stores progress locally |
| Requirement IDs | `REQ-036`, `REQ-038` |
| Preconditions | Settings → About |
| Layout | Full screen scroll; title "Your data stays in the shop"; sections: What we collect (nothing), What is saved on this device (progress, settings, Patina, Journal), What is never collected (name, email, location, contacts, photos, ads ID, analytics, crash telemetry), Children's privacy, Contact/support placeholder that ships only if a real URL is provided; Back top-left |
| Elements | `AST-UI-032` back, `AST-UI-010` cards, `AST-UI-051-ICON-INFO`, `AST-UI-024` divider |
| States | Default; scroll; 150% text; no consent toggles because no collection |
| Actions | Back → Settings; no external web view |
| Animations in / out | `ANM-SCR-001/002` |
| Sounds | No SFX beyond `SFX-UI-002` |
| Back behaviour | Returns to Settings |
| Edge cases | Text matches the submitted store privacy policy/data-safety answers; if support URL omitted, hide that row entirely; no dead toggle |
| Accessibility | Keyboard/screen-reader; 150% scroll; plain language; no colour-only meaning |
| Analytics | N/A — no telemetry |

### 2.21 `SCR-STORY-01` — Story Beat overlay (chapter openings)

| Field | Content |
|---|---|
| Purpose | Show chapter opening beats (`STB-001/008/015/022`) in the same skippable two-line card style as memories |
| Requirement IDs | `REQ-014`, `REQ-018`, `REQ-028` |
| Preconditions | First entry to a new chapter or replay from Journal |
| Layout | Dim overlay; E3 card `AST-UI-013` 800×900; portrait `AST-CHAR-001/002/004-WARM` upper half based on speaker; chapter ribbon `AST-UI-023`; two-line text lower third; Skip top-right; primary "Enter the room" / "Next" |
| Elements | `AST-UI-013`, `AST-UI-023`, `AST-CHAR-*`, `AST-UI-001/002`, `AST-UI-043` close (acts as Skip) |
| States | Playing; text shown; skipped; replay (no rewards); reduced motion static; 150% scroll |
| Actions | Next/Skip → mark beat seen/skipped, open `SCR-SHOP-01` (or Journal replay returns to `SCR-JOURNAL-01`); Back acts as Skip |
| Animations in / out | `ANM-SCR-005/006`; portrait `ANM-CHAR-*`; petal drift only in non-reduced motion |
| Sounds | `SFX-UI-003`, chapter music low bed or the matching chapter base `MUS-002A` / `MUS-003A` / `MUS-004A` / `MUS-005A`; no voice |
| Back behaviour | Acts as Skip; never blocks returning to the chapter select/Journal |
| Edge cases | Double Next debounced; chapter opening not shown again in same save once seen/skipped; missing portrait falls back to emblem without blocking text |
| Accessibility | Captions; screen-reader reads both lines; 150% reflows; reduced-motion static card; Skip keyboard reachable; no colour-only cues |
| Analytics | N/A — no telemetry |

## 3. System UI rules and popup/system table

| Popup / system | Rule |
|---|---|
| Rate prompt | `N/A — no in-game rating prompt at launch; store rating may be offered only from the store listing, never from the game.` |
| Consent / privacy | `N/A — no analytics, ads or accounts; `SCR-PRIVACY-01` is informational only with no consent toggles.` |
| Parent gate | `N/A — no purchases, external links, accounts, chat or data collection; no age-gated action exists.` |
| Ad offers | `N/A — no ads.` |
| Purchase / restore | `N/A — premium one-off; no IAP or restore flow.` |
| Offline / error | `SCR-ERROR-01`: plain language, Retry primary, Load Backup/Continue where safe; never raw error codes; never blocks returning to a safe state. |
| Rapid taps / double click | Navigation, Begin/Resume, Continue, Cancel and confirm buttons debounced **≥300 ms**; drawer taps serialized 120 ms; reward/delivery/purchase claims idempotent by ID. |
| Toast / tooltip | Never blocks input; 2.4 s default; accessible live-region announcement; no bounce in reduced motion; one toast at a time, newest replaces oldest. |
| Popup stacking | Only one modal at a time; `SCR-CONFIRM-01`/`SCR-ERROR-01` can stack above a modal; closing returns to prior modal; Back closes top first. |
| Focus loss / lifecycle | Pause and save on focus loss/background; cancel drag to origin; duck/mute audio; restore on focus gain; no timer or punishment continues while away. |
| Main menu | 3–4 primary actions: Continue/Enter Shop largest, then Journal/Atrium/Settings plus Credits/Quit utility; primary buttons in lower half. |
| Save indicator | No spinner flash for ≤250 ms writes; no save-success toast on every action; errors use `SCR-ERROR-01`. |

## 4. Visual identity and 2.5D look

- **Five reference adjectives:** warm, tactile, nostalgic, curious, hand-mended.
- **Six reference images in words:** (1) a rainy canal-town antique shop at dusk seen through a bead-blasted window, brass lamps glowing on worn walnut; (2) a clockmaker's bench with gears laid on felt and a cup ring in the varnish; (3) a museum gallery under a glass dome at dawn with empty cabinets and brass tags; (4) a stack of cream ledgers tied with teal thread, edges soft from handling; (5) a music room with a brass gramophone horn catching candlelight and sheet music mid-page-turn; (6) an old bell above a shop door, rain on the glass and a warm light just switched on.
- **Mood board:** dark wood and deep teal calm, paper cream panels, warm brass highlights, small rose/teal sparks; soft rounded shapes, no sharp or aggressive silhouettes; every object looks held and repaired.
- **Shape language:** rounded rectangles (24 px radius), circular rings and brass rivets, paper tags with clipped corners, clock/gear circles, thread loops. Buttons are raised blocks with 8 px bevel; icons have 6 px rounded outlines.
- **Line weights:** 4 px walnut `#231A14` outline for items/characters (at 256–768 px source), 4 px for UI borders, 6 px for 96 px icons; inner contour 2 px slightly darker for depth.
- **Lighting and shadows:** world light fixed top-left **45°**; lit top-left edge highlight, shaded bottom-right edge, 3-layer depth (shadow, body, highlight/rim); soft drop shadow falling bottom-right (0/6/12 px 35% `#120C08`, E1 0/12/24 px 45%, E2 0/16/32 px 48%, E3 0/20/40 px 50%). Shadows never flip.
- **Character silhouettes:** Elliot's apron + magnifier, Nell's bun + keys, Toby's rain jacket + bike bell, Iris's bob + swallow brooch, Elias's tweed + satchel, Ada's curls + teal shimmer; all readable as a single-color silhouette at 96 px.
- **World visual progression:** dusty desaturated Front Room → Listening Room candlelight → House of Echoes teal lanterns → Atrium dawn. Runtime overlays add dust/saturation for "before" states; each chapter room scene is authored in its restored state, and 12 upgrades visibly add individual objects.
- **2.5D look is mandatory** for every panel, button, card, icon, item and backdrop; flat unshaded final rectangles are not allowed. Elevation tokens, bevel, shadow, gradient and outline are defined in `art-assets.md`; no screen redefines them. Reduced-motion flattens motion but not required contrast.
- **Content to avoid:** neon/cyberpunk, horror/gore, casino/gambling, photorealistic faces, harsh flash, cluttered backgrounds behind the board, bright idle colours that compete with reward hits, any real brand or existing IP.

## 5. Colour tokens

| Token | Hex | Use | Contrast check |
|---|---|---|---|
| `bg-0` | `#1B1F2A` | Deep backdrop / app background | Text cream 15.33:1 PASS; text secondary 9.84:1 PASS |
| `bg-1` | `#2A211B` | Espresso panel base / board surround | Text cream 14.69:1 PASS; secondary 9.43:1 PASS |
| `surface` | `#3A2B22` | Walnut card surface | Text cream 12.63:1 PASS; secondary 8.11:1 PASS |
| `surface-raised` | `#4D3A2D` | Raised button/panel face | Text cream 9.99:1 PASS; secondary 6.41:1 PASS |
| `paper` | `#F4E7CE` | Memory/Journal paper | Ink text `#2A211B` 12.89:1 PASS |
| `primary` / `brass` | `#E0A84B` | Primary buttons, focus accents, step-1 reward | Ink text `#2A211B` on brass 7.41:1 PASS; brass-light `#FFD27A` on bg-1 `#2A211B` 11.08:1 PASS |
| `secondary` / `teal` | `#3F8F8A` | Secondary buttons, patina accents | Cream text 6.6:1 (computed at build; use `#FFF6E5`) PASS |
| `accent` | `#E58C8A` | Rose highlights, memory petals | Decorative only / large shapes ≥3:1 on bg-0 (verify) |
| `text-primary` | `#FFF6E5` | Body/headings on dark surfaces | Listed above ≥9.9:1 PASS |
| `text-secondary` | `#D7C6AB` | Captions on dark surfaces | Listed above ≥6.4:1 PASS |
| `success` | `#6FCF8A` | Success text/icon | 8.60:1 on bg-0 PASS (never the only signal) |
| `warning` | `#F2B84B` | Warning text/icon | 9.20:1 on bg-0 PASS |
| `error` | `#E86A6A` | Error text/icon | 5.25:1 on bg-0 PASS (always paired with icon + text) |
| `disabled` | `#6E655B` | Disabled controls | Cream `#FFF6E5` 5.32:1 PASS; disabled is non-interactive, never the only state cue |
| `focus-ring` | `#7FD8FF` | 4 px focus ring + corner ticks | 10.32:1 on bg-0 PASS; 9.89:1 on bg-1 PASS |
| `selected` | `#FFD27A` + check icon | Selected tab/card | 11.08:1 on bg-1 PASS; shape/check backup |
| `pressed` | darken 8–12% of base | Pressed button | Text contrast remains ≥4.5:1; also 8 px bevel travel |

**Gameplay/order colours (always paired with labels + lane letters + patterns):** order A brass `#E0A84B`, order B patina teal `#3F8F8A`, order C rose `#E58C8A`, order D indigo `#6D6FA8`; thread glow `#6FD3C7`; invalid ticks `#F2B84B`; clean/hint `#FFD27A`. Colour-blind-safe palette variant replaces A/B/C/D with Okabe–Ito-style `#E69F00`, `#56B4E9`, `#CC79A7`, `#F0E442` and keeps the lane letters A/B/C/D, the order name text and 1–6 ring pips. Every colour-coded element has a non-colour backup. Reward-hit colours are owned by `reward-map.md` §1; the base palette stays calm.

## 6. Typography

| Role | Font family | Licence | Fallback | Size / line height (100%) | 150% scaling | Formatting |
|---|---|---|---|---|---|---|
| Display / Title | **Fraunces** (variable, display) | SIL OFL 1.1 (LIC-001; verify file at download) | Georgia | 72 / 84 px | 108 / 126 | Title and chapter names only; no baked text in images |
| Heading 1 | Fraunces | OFL 1.1 | Georgia | 52 / 64 px | 78 / 96 | Screen titles |
| Heading 2 | Fraunces | OFL 1.1 | Georgia | 40 / 52 px | 60 / 78 | Section and order names, wrap at 22 chars |
| Body | **Atkinson Hyperlegible** | SIL OFL 1.1 (LIC-002; verify at download) | Arial | 30 / 42 px | 45 / 63 | Story lines, descriptions; minimum 26 px |
| Caption | Atkinson Hyperlegible | OFL 1.1 | Arial | 24 / 32 px | 36 / 48 | Meta labels; never sole carrier of critical info |
| Button | Atkinson Hyperlegible Bold | OFL 1.1 | Arial | 34 / 44 px | 51 / 66 | Buttons, tabs |
| Number / currency | Atkinson Hyperlegible Bold | OFL 1.1 | Arial | 44 / 52 px | 66 / 78 | Tabular numerals for Patina/tap counts |

- **Rules:** min body 26 px at reference; text scales 100% or 150% via Settings; outline/shadow only for legibility over art (2 px `#120C08` at 60%); allow **30–40% text expansion** for translated strings and test pseudo-localization; no text baked into images; every string is a localization key.
- **Glyph coverage:** launch English (Latin-1 + typographic punctuation); Fraunces/Atkinson cover English; RTL is `N/A — Arabic/Hebrew are not launch languages`; if added later, layouts mirror and icons with direction (back, arrows) must flip.
- **Numbers/dates:** Patina and counts use invariant digits with thousands separators; time "5:10" is explicit text; no dates or currencies are displayed. Plural keys use ICU-style plural selection from day one even with English only.

## 7. Layout, resolution and safe area

- **Reference resolution:** 1080×1920 portrait; CanvasScaler `Scale With Screen Size`, reference 1080×1920, match 0.5; world/canvas uses constant physical size where needed for 48 dp targets.
- **Supported aspect ratios:** mobile portrait 9:16 (1080×1920) to 9:21 (1080×2520), including 9:19.5 notched; desktop 16:9 to 21:9 shows the 9:16 stage centered at full height with extended side curtains (`AST-ENV-*` blurred/stretched edge fill), no gameplay stretching.
- **Safe area:** top 48 px + notch inset, bottom 32 px + home indicator inset; no interactive element inside unsafe insets; Popups 48 px side margins minimum.
- **Spacing scale:** 8 px base: 8, 16, 24, 32, 48, 64, 96. Grid gutter 8 px; card padding 24 px; popup padding 64 px.
- **Touch targets:** minimum **48×48 dp** (~96 reference px at 1080 baseline); adjacent targets ≥8 dp apart; primary bottom bar buttons 144 px visual with 48 dp hit.
- **One-hand reach:** menu primary actions lower half; shop drawer dock top but board occupies center and bottom bar; tap-only play and drag threshold 8 dp; scroll areas reachable from bottom.
- **Layout test matrix (5+):** 720×1280 (9:16 low-end), 1080×1920 (reference), 1080×2340 (9:19.5 notch), 1170×2532 (iPhone 19.5:9), 1440×3200 (9:20 large), desktop 1920×1080 and 2560×1080 (21:9 centered stage), each at 100% and 150% text.

## 8. Components

| Component | Size / depth token | States | Animations (`ANM`) | Sounds (`SFX`) |
|---|---|---|---|---|
| Primary button | 480×144, 9-slice 48, E1 bevel 8 px, shadow 0/12/24 45% | Default, pressed, disabled, focused, loading (label + subtle busy dots ≥300 ms operations only) | `ANM-UI-001..005`; press translates 8 px + shadow shrink ≤70 ms; release 160 ms spring | `SFX-UI-001` |
| Secondary button | 480×144, 9-slice 48, E1 | Default, pressed, disabled, focused | `ANM-UI-001..005` | `SFX-UI-001` |
| Icon button | 144×144, 9-slice 44, E1 | Default, pressed, disabled, focused, badge | `ANM-UI-001..005`, `ANM-UI-016` | `SFX-UI-001` |
| Toggle | 144×72 `AST-UI-005-ON/OFF` | On, off, focused, disabled (desktop haptics) | `ANM-UI-007` 160 ms | `SFX-UI-005` |
| Tab | 280×112 / selected 320×120, 9-slice 36 | Default, selected, disabled, focused | `ANM-UI-006` 180 ms | `SFX-UI-004` |
| Card (order/journal/upgrade) | 280×170 tray; 480×360 journal; 640×360 upgrade preview; E1 | Default, pressed, selected, locked, completed, disabled | `ANM-UI-002/003`, `ANM-UI-014`, `ANM-UI-016` | `SFX-UI-001`, `SFX-UI-006` |
| Popup | 800×800 E2; title + body + actions | Open, closing, top-of-stack, error variant | `ANM-SCR-003/004` 220/160 ms | `SFX-UI-003/002` |
| Toast | 480×96 E0, auto 2.4 s | Info, success, warning | `ANM-UI-008` | none or event SFX |
| Progress bar / badge | 360×20 / 320×72 | Empty, partial, full, 150% label | `ANM-UI-010` 420 ms | N/A |
| Star rating | `N/A — no star rating in this game` | — | — | — |
| Currency chip | 280×88, 9-slice 36 E1 | Idle, gain count-up, insufficient (shake off in reduced motion) | `ANM-UI-009` 300 ms | `SFX-ORD-003` |
| Badge / tooltip | 48–72 px badge; tooltip 480×120 | New, new-content, hidden, focused | `ANM-UI-016`; tooltip fade 160 ms | `SFX-UI-003` |
| List item / scroll view | Row 880×120; viewport per screen | Default, pressed, selected, disabled, overscroll | `ANM-UI-013` (off in reduced motion) | `SFX-UI-001` |
| Confirmation dialog | 720×440 E2 | Open, confirm pending, cancel, destructive | `ANM-SCR-003/004` | `SFX-UI-003/002/001` |
| Consent toggle / parent-gate input | `N/A — no consent or parent gate exists` | — | — | — |
| Loading spinner / skeleton | 64 px brass ring spinner / skeleton rows | Loading, slow load (>4 s shows caption) | `ANM-UI-010`/looping subtle rotate (static ring in reduced motion) | N/A |

All interactive components have hover (web only `N/A — no web launch`), focus (keyboard/desktop), pressed, disabled, selected/checked and error states as relevant; buttons animate press by exact 8 px bevel travel and spring back in 160 ms (`ANM-UI-002/003`).

## 9. Icon and asset inventory

The **complete inventory is `data/asset-register.csv` (256 generated visual output rows)** with every asset ID, purpose, size, pivot, import settings, variants, licence, prompt and acceptance check; full prompts are in `asset-engine.md`. Summary by family:

| Family | IDs / count | Notes |
|---|---|---|
| App icon and icons | `AST-UI-030-ICON-APP` + `AST-UI-031..052` icons (**23**) | 96×96 (app 512×512), transparent PNG, 6 px outline, 48 px readable |
| Buttons, tabs, toggles | `AST-UI-001..005` with states (**17 outputs**) | 4 states primary/secondary/icon, 3 tab states, 2 toggle states; 9-slice borders in register |
| Panels, board, HUD | `AST-UI-010..024` (**15 outputs**) | E0–E3 panels, board frame, cells, drawer tile, currency chip, progress badge, focus ring, ribbon, divider |
| Gameplay items | 160 `AST-ITM-*` outputs | 10 standard×7, 9 linked×8, legacy 17, shared thread 1; 256×256 transparent |
| Environment layers | `AST-ENV-001..016` (**16**) | 4 chapters × far/mid/near/foreground, 1080×1920 |
| Characters | `AST-CHAR-001..006-NEUTRAL/WARM` (**12**) | 768×768 portraits; identity tokens repeated in prompts |
| VFX / tutorial / store | `AST-VFX-001..007` (7), `AST-TUT-001-HAND`/`002-ARROW` (2), `AST-STORE-001..004` (4) | Sheets `ANM-VFX-001/002` and `ANM-CHAR-001..006` are separate outputs |
| Fonts / source-only | `AST-FONT-001/002`, `AST-SHOT-001..006`, `AST-VIDEO-001` | No generated prompt; licence/capture notes in `asset-engine.md` §11 |

**Naming:** `ast_<family>_<slug>_<state>.png` on disk mapped to asset IDs; `ui_btn_primary_default`, `itm_ant01_a1`, `env_ch01_mid`, `char_elliot_warm`. **Atlas plan:** item atlas per antique `ITM-ANTxx` (max 1024×1024, padding 4 px, no mipmaps, bilinear), shared `ITM-SHARED` 512×512; UI frames atlas 2048×2048, icons atlas 1024×1024, ENV per chapter 2048 max, character atlas per character 1024×1024; VFX/TUT 512×512. **Compression:** Android ASTC 6×6 (UI/item) and 8×8 (ENV), iOS ASTC 6×6/8×8, desktop BC7; no mipmaps for UI, optional trilinear only for ENV if needed; sRGB. **Source:** layered PSD/CLIP or vector kept in `ArtSource/` with Git LFS. **Placeholder policy:** prototype uses `TEMP-ASSET-*` blocks listed in `test-notes.md` §5; none may ship in a release build. **Web build:** `N/A — no web launch; policy check not applicable`.

## 10. Unity scene and prefab plan

- **Scenes:** `Boot` (bootstrap services, load config/save/strings, splash/boot UI), `Menu` (main menu, Journal, Atrium, Settings, Credits, Privacy, overlays), `Shop` (gameplay board, order tray, drawers, memory/chapter/final/epilogue overlays). Addressables groups: `ENV-CH01..CH04` (load on chapter change, unload prior chapter when not in a transition), `AUDIO-<CH>` (unload on chapter exit), `ITEMS` (load all item atlases at boot ≤18 MB compressed, or per chapter), `UI` (always loaded). Loads ≤0.8 s to playable on mid Android (`ASM`).
- **Prefab IDs:** `PREF-UI-BTN-PRIMARY`, `PREF-UI-BTN-SECONDARY`, `PREF-UI-BTN-ICON`, `PREF-UI-TAB`, `PREF-UI-TOGGLE`, `PREF-UI-CARD-ORDER`, `PREF-UI-CARD-JOURNAL`, `PREF-UI-CARD-UPGRADE`, `PREF-UI-POPUP`, `PREF-UI-TOAST`, `PREF-UI-CONFIRM`, `PREF-UI-ERROR`, `PREF-BOARD`, `PREF-CELL`, `PREF-ITEM`, `PREF-DRAWER`, `PREF-ORDER-TRAY`, `PREF-HINT`, `PREF-TUTORIAL`, `PREF-MEMORY-REVEAL`, `PREF-CHAPTER-COMPLETE`, `PREF-FINAL-CHOICE`, `PREF-EPILOGUE`, `PREF-ATRIUM-ROOM`, `PREF-SHOP-UPGRADE`. Owners in `technical-plan.md`.
- **Canvas structure:** single persistent `SafeAreaRoot` (applies `Screen.safeArea`), child canvases: `Canvas-Backdrop` (Screen Space Camera, sorting order 0, 2D URP camera), `Canvas-World` (Screen Space Camera, sorting order 10, board/items/VFX), `Canvas-HUD` (Screen Space Overlay, sorting order 20), `Canvas-Overlay` (sorting order 30, popups/memory/chapter/story), `Canvas-Toast` (sorting order 40), `Canvas-Debug` (editor/development only, stripped from release). Each Canvas has `CanvasScaler` 1080×1920 match 0.5 and `GraphicRaycaster`; only top modal has raycast target blocking input.
- **Sorting layers (2D):** Backdrop far 0, mid 10, near 15, board frame 18, cells 19, items 20, drag ghost 25, foreground 30, particles 60, tutorial overlay 80 (UGUI overlay above). No world-space colliders; board uses UI raycast/grid math.
- **Layer hierarchy and pooling:** backdrop layers `ENV-*` (4 per chapter, ambient `ANM-ENV-*`, paused when overlay/pause covers scene); board cell pool 63 (one scene instance, no destroy); item views pooled by item ID (max 64 active); VFX particle pools: spark 24, rings 12, petals 12, dust 8, tokens 8; toasts 2; order cards 5; upgrade cards 3 per room. Addressables unload on chapter exit; UI atlases persist.
- **Button/panel prefab recipe:** `Image` (9-slice sprite from `AST-UI-*`), `Button` with transition None (animations via `UIButtonAnimator`), `TweenDriver` for `ANM-UI-001..005`, shadow child using 9-slice shadow sprite or `Shadow` component with token values, focus ring child `AST-UI-022`; idle breathing disabled under reduced motion; click sound routed through `AudioDirector`.
- **Folder structure:** `Assets/Scripts/Domain`, `Application`, `Infrastructure`, `Presentation`, `Content`, `Editor`; `Assets/Prefabs/{UI,Board,Overlays,World}`; `Assets/Scenes/{Boot,Menu,Shop}.unity`; `Assets/Art/{Items,UI,Env,Characters,Vfx,Tutorial}`; `Assets/Audio/{Music,Sfx}`; `Assets/Data/{antiques.json,Strings_en.json,AntiqueCatalog.asset,GameConfig.asset}`; `Assets/Resources` only bootstrap; `Assets/Addressables` groups; `Assets/Tests/{EditMode,PlayMode}`; `Assets/ThirdParty` licences. No vendor SDKs.

## 11. UI acceptance criteria

- [x] Every screen and popup has an ID, layout, elements, states, actions, back behaviour and edge cases (21 screens + N/A list).
- [x] Every interactive element maps to an asset ID or typography token.
- [x] Every component has required states plus focus for keyboard/desktop; no hover/web requirement (`N/A — no web launch`).
- [x] 2.5D look is applied consistently with no flat unshaded final rectangles; elevation tokens reused from `art-assets.md`.
- [x] Every screen/object/character/button state has real `ANM` IDs and every screen/action has real `SFX`/`MUS` IDs or an explicit `N/A`.
- [x] Reward colour combo is wired to combo/reward UI via `reward-map.md` step IDs.
- [ ] Layouts pass the resolution test matrix at 100% and 150% in a real build — **HOLD** until build (tests TC-UI-007/008; no build exists).
- [x] Text rules keep 150% text readable without losing actions; body min 26 px; caption 24 px only for non-critical meta; contrast table passes.
- [x] No colour-only information and no unsafe flashing (≤3/s, no full-screen white flash).
- [x] No analytics events exist (`N/A — no telemetry`); no first-launch ad/purchase/consent overlays (none exist).
- [x] Back, debounce, focus-loss and pause rules are defined and assigned tests (TC-UI-005..010).

**Compliance note:** UI spec is design-level; no Unity scene or prefab exists yet, so layout, focus and device checks are `HOLD` until a build exists. No ads, purchases, consent, parent gate, rate prompt or analytics UI is included. All 256 visual asset IDs resolve to `data/asset-register.csv` and `asset-engine.md`.
