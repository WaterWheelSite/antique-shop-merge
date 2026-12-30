# Accessibility and Localization — Antique Shop Merge — The Shop of Forgotten Things

Owner module: `modules/accessibility-and-localization.md`. This file owns the measurable accessibility and localization rules; UI layouts reference it (`screens-and-ui.md`), animation/audio it (`animation-audio.md`), gameplay it (`mechanics.md`), rewards it (`reward-map.md`). Target **WCAG 2.2 AA** for UI where applicable plus Android/iOS/desktop platform accessibility guidance. All checks are design-level until a build exists: build verification is **`HOLD`**.

## 1. Accessibility requirements (measurable)

| Area | Requirement | Measurement / acceptance | Test IDs |
|---|---|---|---|
| Colour and contrast | Normal text **≥4.5:1**; large text (≥24 px regular or ≥18.66 px bold at 1080 reference) and essential UI **≥3:1**; colour never the only signal | Check every token pair in `screens-and-ui.md` §5 (computed table: lowest text pair 5.25:1, lowest secondary pair 6.41:1; disabled text 5.32:1); contrast checker at build on all screens/states incl. high contrast; no information lost in grayscale | `TC-A11Y-001` |
| Colour-blind modes | Palette variant plus shape, letter/name or pattern backup for every colour-coded gameplay element | Settings offers Off / Deuteranopia / Protanopia / Tritanopia; lanes use letters A–D + order-name labels + 1–6 ring pips; test all four modes in protanopia/deuteranopia/tritanopia simulation on item tiers, order cards, thread sockets, combo rings, error/success | `TC-A11Y-002` |
| Sound-off play | Whole game completable with all sound off; every critical audio cue has a visual, text or haptic substitute | Complete a full order (standard + linked + legacy) with music and SFX off; verify substitutes table (`animation-audio.md` §5.2); no meaning only in sound | `TC-A11Y-009` |
| Reduced motion | Independent Settings toggle removes screen shake, zoom, rapid motion, parallax, idle breathing, overshoot, particles drift and bouncing prompts; replaces with static colour/outline/text | Compare all 85 animation rows' reduced-motion alternatives; no disallowed motion in frame review; setting persists and applies immediately; game completable with reduced motion on | `TC-A11Y-003` |
| Text size | Settings option for larger text at **150%** of body and UI text without clipping or losing actions | Measure 100% and 150% at all 5+ layout resolutions; body 30→45 px, buttons 34→51 px, captions 24→36 px; scroll/reflow where needed; no truncated action labels | `TC-A11Y-008` |
| Screen reader and semantics | Every interactive element has a label and role; state changes announced; story cards readable | Platform screen-reader pass (TalkBack, VoiceOver, NVDA/Narrator) across Menu, Shop board, Order, Journal, Atrium, Settings, Confirm and Error; board cells announce item name + lane + tier + state; Patina, hint, invalid and completion announced via live region | `TC-A11Y-007` |
| Keyboard and desktop navigation | Complete play and navigation by keyboard only with visible focus, logical order, no focus trap | Play Menu → Tutorial → Shop → order → merges → delivery → memory → Journal → Settings → Atrium → final choice using only arrows/Tab/Enter/Esc/H/U/Ctrl+Z; focus ring ≥4 px `#7FD8FF` with corner ticks; focus returns to origin after popup | `TC-A11Y-005` |
| Touch targets and one-hand play | Minimum **48×48 dp** targets; adjacent targets ≥8 dp apart; primary actions reachable one-handed on phones | Measure every interactive bound in a build at 720×1280 and 1080×2340; main menu primary actions in lower half; bottom action bar within thumb arc; drawer dock + board reachable in portrait | `TC-A11Y-006` |
| Haptics toggle | Independent on/off; haptics never the only feedback | Toggle test on supported Android/iOS; disabled with explanation on desktop; all `HAP-001..007` have non-haptic visual/text fallback (`reward-map.md`, `animation-audio.md` §5.3) | `TC-A11Y-006`, `TC-AUD-005` |
| High contrast | Optional high-contrast mode strengthens outlines, flattens backdrop gradients, raises text/UI contrast | Toggle in Settings; visual check in low-light and bright-light scenarios on device; all screens and board remain readable; high-contrast + colour-blind modes can combine | `TC-A11Y-001`, `TC-A11Y-002` |
| Photosensitivity | **No more than 3 flashes per second**; no full-screen white flash; brightest flash area ≤20% of screen | Frame-by-frame review of restoration, memory bloom, combo steps 4–6, chapter ribbon, final choice, epilogue; no flash sequence >3/s; reduced-motion static review | `TC-A11Y-004` |
| Captions and text alternatives | Story/memory cards carry persistent text captions; all critical sound cues have text/visual substitute | Review every `SFX`/`MUS` cue against sound-off substitutes; captions always on; no auto-hide before readable time; screen reader reads both lines | `TC-A11Y-009`, `TC-A11Y-007` |
| Accessible tutorial | Tutorial follows `mechanics.md` §6 with standard, sound-off, reduced-motion, 150% text and keyboard variants; skippable and replayable | Test TUT-001..014 with each mode; prompts have text, focus follows highlighted control, Skip reachable; replay is sandboxed | `TC-A11Y-007` |
| Pause and exit | Pause/leave safely without losing major progress from every screen | Navigate every screen with Back/Esc and Home/background; state saved; pause accessible in ≤1 action from Shop; confirmation only for destructive actions | `TC-UI-005`, `TC-A11Y-005` |
| Localization readiness | Every string uses a unique key; 30–40% expansion tested; fonts cover launch language; no baked text | Automated key-coverage check (no hard-coded UI/story text); pseudo-localization at 135% length across all screens; glyph check for English + punctuation; missing-key fallback tested | `TC-A11Y-010` |

**Accessibility is part of the Ethics Audit (`EQ-19`).** Settings contains independent **Music**, **SFX**, **Haptics**, **Reduced motion**, **High contrast**, **Colour-blind palette**, **Text size** and **Tutorial replay** (no single "accessibility mode" that bundles unrelated options).

## 2. Localization

### 2.1 Launch languages

| Language | Code | Launch? | Why selected | Font coverage | Notes |
|---|---|---|---|---|---|
| English (US/UK neutral) | `en` | **Yes — only launch language** (`ASM-010`) | User brief is English; Standard preset lists only the chosen launch set; small-team premium launch | Fraunces + Atkinson Hyperlegible cover Latin-1, punctuation, numerals | 30–40% expansion allowance and keyed strings preserve a clean path to add languages post-launch |

**Other languages:** `N/A at launch — no translations scheduled`. If added later, each language gets its own `Strings_<code>.json`, store metadata, in-context QA and age-appropriate content review; no partial/machine-only translation ships. **Right-to-left (Arabic/Hebrew):** `N/A — not launch languages`. If added later: mirror horizontal layouts, flip directional icons (back, arrows), use bidi-safe text and RTL-capable fonts, then re-run layout and screen-reader tests.

### 2.2 String keys and font coverage

- **Every string is keyed** in `Strings_en.json`; no text baked into images, cards, sprites or item art. Key families: `ui.*`, `screen.*`, `tutorial.*`, `story.stb-<id>.line1/.line2`, `antique.ant-<nn>.name`, `journal.ant-<nn>.title`, `order.*`, `hint.*`, `error.*`, `settings.*`, `credits.*`, `store.*` (store metadata handled in store listing, not runtime).
- **Examples:** `ui.menu.continue` = "Continue — {nextOrder}"; `story.stb-002.line1`; `hint.merge` = "Join {source} and {target}."; `error.save.title` = "The shop couldn't save just now".
- **Fonts:** `AST-FONT-001` Fraunces (display, SIL OFL 1.1, fallback Georgia); `AST-FONT-002` Atkinson Hyperlegible (body, SIL OFL 1.1, fallback Arial). Both include Latin-1 + typographic punctuation; verify downloaded font files and licences before build (`OQ-007`, LIC-001/002). Dynamic TMP SDF atlases include the full English glyph set and fallback.
- **Missing key behaviour:** development builds show `[key]` and log once; release falls back to English string if key has a fallback, otherwise `[key]` is a P1 defect caught by the key-coverage test before build. No silent empty text.
- **Pluralization:** ICU-style keys from day one even for English (`ui.taps.one` / `ui.taps.other`), e.g. "1 tap" vs "8 taps"; number formatting via `FormatNumber` (invariant digits, thousands separator for ≥1,000 in Patina if ever reached); time "5:10" is a localized string key, not a `DateTime` format.
- **Dates/currency:** no dates or real currency are shown. Patina is a fictional currency with a chip icon + number; no locale currency formatting is used.

### 2.3 Text expansion and pseudo-localization

- Allow **30–40% expansion** for body/button text; layout test uses a 135% pseudo-localized English string set with accented characters and longer synonyms (`[Pseudo] Cöntïnüé — Thé 5:10 Mäntél Clöck`), across all 21 screens at 100% and 150% text.
- Cards/buttons grow or scroll rather than clip; no button label truncates without an accessible full label; headings wrap to 2 lines; story lines wrap to 3 lines at 150% before scrolling card; no text overlaps art or safe-area edges.
- **Workflow:** key extraction from code/data → automated coverage check (every TMP text has a key, every key exists in `Strings_en.json`) → pseudo-localization test at 135% → translation (future) → in-context screenshot QA → store metadata localization (future). For English-only launch: key extraction, coverage, pseudo-loc and in-context QA still run.

### 2.4 Content check

- English copy is age-appropriate for 10+ (simple sentence case, no idioms or culture-specific puns that block future localization, no profanity, no scary or blaming language). Story text uses two short lines; tutorial uses imperative one-sentence prompts; errors use plain language with no raw codes.
- Accessibility captions are identical to story text (the story card is the caption); no separate audio description is needed because there is no voice-over, cutscene or critical timed visual-only event.
- Store listing text and privacy page are reviewed for the same reading level and honesty rules (`release-legal.md`).

## 3. Screen-reader and focus specifics

- **Board grid semantics:** each cell exposes `label = "<item name or 'Empty cell'>, column X, row Y>"`, `role = gridcell`/button equivalent, `state = selected|dragging|hint`; empty cells announce "Empty cell, column X, row Y"; the board announces its dimensions "Merging board, 7 columns, 9 rows".
- **Drawers announce:** "Parts Drawer for <order name>, <remaining> charges left, next: <item name>" (next item name can be shown as "next piece" if showing it spoils nothing — it is already deterministic; screen reader may announce it because sighted players see the spawn).
- **Hints/errors:** live region announces hint text, invalid reason, "Restored: <name>", "+10 Patina", "Clean Mend bonus, 2 Patina".
- **Focus order on Shop:** top bar → order tray → drawers → board in visual top-left row-major order for screen-reader consistency; selection landing rule stays bottom-right; announce coordinates explicitly → bottom action bar. After a popup closes, focus returns to the exact control that opened it; after delivery/restoration, focus goes to the primary Next button.
- **Keyboard board play:** arrow keys move focus cell-to-cell; Enter on an item selects it; arrows move selection ghost; Enter on a valid target merges/moves; Esc cancels selection/drag; H hint; U undo; number keys 1–3 focus drawer 1–3; D delivers when final selected; P/Esc pause. All shortcuts are documented in Settings/accessibility help card (not required for launch).
- **Screen-reader test devices:** Android TalkBack on low/mid device, iOS VoiceOver on notched iPhone, Windows Narrator/NVDA on desktop, macOS VoiceOver. No screen-reader-only mode required; the same UI is labelled.

## 4. Test and validation summary

- 10 accessibility test cases `TC-A11Y-001..010` cover contrast, colour-blind modes, reduced motion, photosensitivity, keyboard-only, touch/one-hand/haptics, screen reader + tutorial, text 150% + layout, sound-off playthrough and localization/pseudo-loc.
- Build/device execution is **`HOLD`** until a build exists (`OQ-001`, `OQ-008`); this file records design rules and measurable acceptance only.
- Accessibility is re-audited whenever a screen, token, animation, copy or control changes; Ethics `EQ-19` must remain PASS before release.

## 5. Acceptance criteria

- [x] Every accessibility item has a measurable acceptance criterion and a test case (`TC-A11Y-001..010`).
- [x] A sound-off playthrough and a reduced-motion playthrough are in the test plan (`TC-A11Y-009`, `TC-A11Y-003`).
- [x] Colour-blind variants, high-contrast option and photosensitivity review are specified (`TC-A11Y-001/002/004`).
- [x] Keyboard-only desktop flow and screen-reader labels are specified (`TC-A11Y-005/007`).
- [x] Launch languages (English only), fonts (OFL, fallback), RTL plan (`N/A` until added), expansion rule (30–40%) and string-key workflow are specified.
- [x] No text is baked into images; all strings use keys.
- [x] Settings contain independent sound, music, haptics and reduced-motion toggles (plus high contrast, palette, text size).
- [x] Touch targets (48 dp), focus order and one-hand play are specified and assigned tests (`TC-A11Y-006`); build measurement is HOLD.

**Compliance note:** accessibility and localization rules are complete at design level; no build, screen-reader session, contrast measurement on pixels, or pseudo-localization run has been executed yet. All are listed as HOLD verification items for Gate 6.
