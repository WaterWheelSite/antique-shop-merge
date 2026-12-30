# Animation, Audio and Haptics — Antique Shop Merge — The Shop of Forgotten Things

Owner module: `modules/animation-and-audio.md`. Feedback ladder, pitch scheme, quiet dip and colour combo timing are owned by `references/game-feel-and-reward.md`; measurable accessibility limits by `accessibility-localization.md`; asset prompts by `asset-engine.md` (Batches 6–8 and §10). All timings, pitches and mix values are `ASM` until playtested/mixed. Machine-readable spec: `tools/spec_media.py`.

## 1. Animation principles

- Feedback starts within **100 ms** of input for every action. Press-down uses the exact 8 px bevel travel in ≤70 ms; release springs back in 160 ms.
- Animate only what communicates state, character, input or payoff. Board items animate spawn, lift, drag, drop, merge, invalid return, undo, tidy and delivery; portraits animate idle breathing and wake; backdrops get slow ambient loops; buttons get idle/focus/press/release/disabled.
- Every animation has a **deterministic end state** and an interrupt rule; gameplay state commits synchronously before animation, so skipping, pausing or backgrounding can never leave half-applied state.
- Reward escalation follows the 6-step colour/pattern/pitch ladder in `reward-map.md` §1. Max intensity is never the resting state. Intensity 4–6 events are spaced with quiet dips.
- Reduced-motion alternatives are defined for every row (column in the tables below and §2.9); sound-off substitutes are defined for every critical cue (§5.4).
- 2.5D animation rules: buttons travel down exactly their 8 px bevel and recover; pressed shadow shrinks 4 px; card/popup scale 92→100% with E1→E2 shadow lift; items lift 12 px with shadow staying grounded (drag lag ≤60 ms, tilt ≤3°); squash-and-stretch 4–6% on drop/landing; idle breathing ≤1.5% scale; no animation rotates objects more than 6°; parallax factors are far 0.15, mid 0.40, near 0.80, foreground 1.20 (depth motion ≤24 px).
- Performance rules: 6 character idle sheets + 2 VFX sheets are frame-based; all other motion is procedural tween/Animator/shader on shared `AST-*` sprites. Pool limits: rings 12, sparks 24, petals 12, dust 8, tokens 8, toasts 2, order cards 5, item views 64; one `VfxDirector` update per frame; no per-frame GC allocation in gameplay; pause offscreen/paused layers and particle systems; max sprite sheet 2048×2048; 60 FPS target / 30 FPS floor.
- **Naming:** `ANM-<AREA>-<NNN>`; areas: `CHAR` (frame portraits), `VFX` (frame VFX), `SCR` (screens), `UI` (controls), `GP` (gameplay), `JUICE` (reward), `TUT` (tutorial), `ENV` (ambient). Suffixes `-sheet` are used on disk for sprite-sheet files, IDs stay stable.

## 2. Animation coverage

### 2.1 Frame-based sprite sheets (8 generated outputs)

| Anim ID | Target | Trigger | Description | Duration | Easing | Loop? | Layers | Interrupt behaviour | Reduced-motion alternative | Sound ID | Haptic | Priority |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ANM-CHAR-001 | Elliot portrait (idle) | Portrait visible on story/journal card | six-frame idle breathing loop of Elliot Voss, a kind 24-year-old man with tousled dark brown hair, warm hazel eyes, olive canvas apron over a cream rolled-sleeve shirt, a small brass magnifying glass in his chest pocket; expression shifts from curious to a small soft smile; shoulders rise and fall 6 px; no talking | 1000 ms loop cycle | Frame-stepped | Yes | portrait sprite frame | Snap to frame 0 (loop) / hold last frame | Static portrait (no breathing) | N/A (no voice) | N/A | P1 |
| ANM-CHAR-002 | Nell portrait (idle) | Portrait visible on story/journal card | four-frame idle loop of Nell Quill, a capable 62-year-old bookbinder with silver-streaked auburn hair in a loose bun, round spectacles, a forest-green cardigan, a tea towel over one shoulder and a ring of brass keys at her waist; she taps one finger on her folded arm and lifts an eyebrow; no talking | 800 ms loop cycle | Frame-stepped | Yes | portrait sprite frame | Snap to frame 0 (loop) / hold last frame | Static portrait (no breathing) | N/A (no voice) | N/A | P1 |
| ANM-CHAR-003 | Toby portrait (idle) | Portrait visible on story/journal card | four-frame idle loop of Toby Fenwick, a lanky 17-year-old courier with curly black hair, freckles, a mustard rain jacket with a canvas satchel strap, and a brass bike bell on his collar; he bounces slightly on his heels and grins; no talking | 667 ms loop cycle | Frame-stepped | Yes | portrait sprite frame | Snap to frame 0 (loop) / hold last frame | Static portrait (no breathing) | N/A (no voice) | N/A | P1 |
| ANM-CHAR-004 | Iris portrait (idle) | Portrait visible on story/journal card | four-frame idle loop of Iris Vale, a composed 54-year-old museum curator with a silver bob, dark brown skin, round gold spectacles, a plum blazer over a cream blouse, and a tiny enamel swallow brooch; she adjusts her glasses and her expression softens; no talking | 800 ms loop cycle | Frame-stepped | Yes | portrait sprite frame | Snap to frame 0 (loop) / hold last frame | Static portrait (no breathing) | N/A (no voice) | N/A | P1 |
| ANM-CHAR-005 | Elias portrait (epilogue idle) | Portrait visible on story/journal card | four-frame idle loop of Elias Voss, a warm 72-year-old man with silver hair and a neatly trimmed beard, round brass-rimmed glasses, a tobacco tweed coat, a faded teal scarf, and a leather satchel strap; rain glistens on his shoulders and he smiles as he catches his breath; no talking | 800 ms loop cycle | Frame-stepped | Yes | portrait sprite frame | Snap to frame 0 (loop) / hold last frame | Static portrait (no breathing) | N/A (no voice) | N/A | P1 |
| ANM-CHAR-006 | Ada portrait (memory shimmer) | Portrait visible on story/journal card | six-frame memory-portrait loop of Ada Voss, a gentle 68-year-old woman with short white curls, warm brown eyes, a rose cardigan, a brass clockmaker's loupe on a ribbon, and a faint translucent teal-gold shimmer at the edges; her smile is steady and her outline breathes softly like a remembered photograph | 1000 ms loop cycle | Frame-stepped | Yes | portrait sprite frame | Snap to frame 0 (loop) / hold last frame | Static portrait (no breathing) | N/A (no voice) | N/A | P1 |
| ANM-VFX-001 | Merge glint | Valid merge accepted | eight-frame merge glint effect: two small warm highlights pull together into a five-point brass star, bloom into a soft three-ring amber and cream halo, then settle into three tiny rising sparks; transparent background, centered, no object art | 500 ms once | Frame-stepped | No (once) | VFX sprite frames | Snap to last frame | Static ring + pip, no sheet | SFX-BRD-004 | HAP-001 | P0 |
| ANM-VFX-002 | Memory bloom | Memory reveal | twelve-frame memory bloom effect: a tiny teal thread of light opens into a paper-petal ring, six soft amber and rose petals drift outward, a gentle cream halo expands, and the effect dissolves into floating dust motes; transparent background, centered, never full-screen white, max 3 flashes per second | 1000 ms once | Frame-stepped | No (once) | VFX sprite frames | Snap to last frame | Static memory card + petal border | SFX-ORD-002 | HAP-004 | P0 |

### 2.2 Screen and popup transitions

All 21 screens use `ANM-SCR-001` (in, 240 ms fade + 12 px settle) and `ANM-SCR-002` (out, 180 ms fade + 8 px drift). Popups use `ANM-SCR-003` (92→100% scale + shadow lift, 220 ms) / `ANM-SCR-004` (160 ms out). Story/memory cards use `ANM-SCR-005` (360 ms slide + ribbon + portrait wake) / `ANM-SCR-006` (200 ms fold). Chapter overlay uses `ANM-SCR-007` (520 ms ribbon unfurl + stamp) / `ANM-SCR-008` (240 ms roll-away). Reduced motion replaces scale/slide with a static cut or ≤120 ms opacity change; no screen has zero transition.

### 2.3 Menu and UI, including mandatory button state set

- `ANM-UI-001` idle breathing highlight (3.2 s loop, 1.5% drift, ambient only — disabled in reduced motion).
- `ANM-UI-002` press-down: translate 8 px, shadow −4 px, highlight −12% in 70 ms; `ANM-UI-003` release: 160 ms spring-back with 3% overshoot; `ANM-UI-004` focus ring 4 px `#7FD8FF` with corner ticks and soft 600 ms pulse (static in reduced motion); `ANM-UI-005` disabled: highlight 35%, bevel flat 2 px (120 ms).
- Tab select `ANM-UI-006` (raise 4 px + underline growth 180 ms), toggle `ANM-UI-007` (knob 72 px + ON/OFF label 160 ms), toast `ANM-UI-008` (slide 16 px, hold 2.4 s), currency count-up `ANM-UI-009` (300 ms), progress fill `ANM-UI-010` (420 ms), panel open/close `ANM-UI-011/012` (220/180 ms), scroll bounce `ANM-UI-013` (220 ms; off in reduced motion), locked wiggle `ANM-UI-014` (two ±4° wiggles, 240 ms; replaced by static pulse), hint pulse `ANM-UI-015` (≤3 cycles, 600 ms; static ring), badge pop `ANM-UI-016` (280 ms).
- Every button/interactive control has all of: default, idle ambient (unless reduced motion), hover (`N/A — no web launch`), focus, pressed, release, disabled, selected/checked where relevant, error/locked where relevant. A colour-only state change is not allowed.

### 2.4 Gameplay objects, board and characters

- Every item type has idle (static resting sprite), spawn (`ANM-GP-001`), pick (`002`), drag (`003`), drop (`004`), merge (`005`), combine (`006`), thread attach (`007`), legacy combine (`008`), invalid (`009`), move (`010`), undo (`013`), tidy (`014`) and delivery (`015`) coverage via the shared item view; item-specific art is the tier/final sprite itself.
- Drawers: `ANM-GP-011` tap, `012` exhausted. Board: `019` enter. Order/tray: `020` set aside/resume. Restoration: `016` tableau; Atrium slot: `017`; final Regulator: `018`.
- **Characters:** no walk cycles, combat, carrying, jumping or skeletal rigs exist (`N/A — story portraits are bust cards, not traversable characters`). Each of the six characters has an idle sheet (`ANM-CHAR-001..006`), a neutral and warm portrait (`AST-CHAR-00x-NEUTRAL/WARM`), appears via `ANM-SCR-005` (portrait wakes, 360 ms), exits via `ANM-SCR-006` (200 ms), and reacts through `ANM-SCR-005` + a static warm expression for positive moments; there is no sad/begging reaction, no voice and no lip sync (`N/A — no voice-over`). Signature behaviours are static portrait cues defined in `narrative.md` §2 (magnifier, keys, bell, glasses, parcel, loupe) and reinforced by music motifs, not by character voice SFX.
- **Win and lose sequences:** win/order completion timeline = delivery 320 ms → restoration 1400 ms → **200 ms quiet dip** → memory card 360 ms + bloom 1100 ms → Patina count-up 300 ms → next button enabled. Lose sequence: `N/A — no fail state exists`. Invalid comfort uses `ANM-GP-009` (180 ms) and remains kind.
- **Reward moments:** `DM-014` restoration, `DM-015` memory reveal, `DM-016` Patina count-up, `DM-017` chapter ribbon + stamp, `DM-018` upgrade wipe + stamp, `DM-019` Regulator rise + dawn, `DM-020` epilogue rain/motes; all IDs in `reward-map.md`.
- **Tutorial:** `ANM-TUT-001` hand tap (≤2 loops), `ANM-TUT-002` dotted drag path (≤2 loops), `ANM-TUT-003` arrow bounce, `ANM-TUT-004` gentle wrong-input pulse, `ANM-TUT-005` skip fade; all have static reduced-motion versions and never block input except the highlighted target guidance.
- **Dopamine combo animations:** `ANM-JUICE-001..006` map one-to-one to reward-map steps 1–6; `ANM-JUICE-007` nudge (steps 4–6, off in reduced motion); `ANM-JUICE-008` memory petals; `009` Patina tokens; `010` upgrade wipe; `011` final choice dawn; `012` epilogue ambient. Each step's colour/hex, particle count, scale, duration and pitch are in `reward-map.md` §1.

### 2.5 Ambient layers (all background and foreground layers)

Each chapter has 4 ambient loops (`ANM-ENV-001..016`), one per far/mid/near/foreground layer: CH-01 far rain mist, mid lamp/curtain, near dust/shelves, foreground dust + droplets; CH-02 window light, candle flame, sheet pages, warm motes; CH-03 stairwell shadow, lantern pools, cabinet dust, dust + light thread; CH-04 dawn clouds, glass shafts, brass glints, pollen + rain sparkles. Opacity ≤18% for foreground layers, speed caps ≤12 px per 8 s for near layers, loops 6–50 s; paused when any overlay/pause covers the scene, off-screen, or reduced motion is on (static layer).

### 2.6 Procedural animations — complete contract (77 rows, no generated file)

These rows are the implementation contract for Unity; generated-file prompts exist only for the 8 frame sheets above. Every row has an interrupt rule and reduced-motion alternative. (The same rows appear in `asset-engine.md` §10.)

| Anim ID | Target | Trigger | Implementation | Duration (ms) | Easing | Loop | Layers | Interrupt rule | Reduced-motion alternative | Sound | Haptic | Priority |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ANM-SCR-001 | All screens | Screen becomes active | Canvas group fades 0->1 with a 12 px upward settle | 240 | OutCubic | No | UI | Snap to visible | Static cut-in, no fade | N/A | N/A | P1 |
| ANM-SCR-002 | All screens | Screen deactivates | Canvas group fades 1->0 with an 8 px upward drift | 180 | InCubic | No | UI | Snap to hidden | Static cut-out | SFX-UI-002 | N/A | P1 |
| ANM-SCR-003 | Popups and overlays | Push popup | Panel scales 92%->100% with shadow lifting E1->E2 | 220 | OutBack | No | UI, shadow | Finish to 100% | Crossfade only, no scale | SFX-UI-003 | N/A | P1 |
| ANM-SCR-004 | Popups and overlays | Pop popup | Panel scales 100%->94% and fades out | 160 | InCubic | No | UI, shadow | Snap to hidden | Fade out only | SFX-UI-002 | N/A | P1 |
| ANM-SCR-005 | Story beat overlay | Beat opens | Paper card slides up 40 px, ribbon unfurls 24 px, portrait wakes | 360 | OutCubic | No | UI, portrait | Skip to fully visible | Static card, text immediately readable | SFX-UI-003 | N/A | P1 |
| ANM-SCR-006 | Story beat overlay | Beat dismissed or skipped | Paper card folds down 24 px and fades | 200 | InCubic | No | UI | Snap to hidden | Fade out only | SFX-UI-002 | N/A | P1 |
| ANM-SCR-007 | Chapter complete overlay | Closing beat opens | Ribbon unfurls left-to-right, chapter stamp settles | 520 | OutBack | No | UI, VFX | Skip to end state | Static ribbon and stamp | SFX-ORD-005 | HAP-006 | P0 |
| ANM-SCR-008 | Chapter complete overlay | Closing beat closes | Ribbon rolls away, card lifts 20 px and fades | 240 | InCubic | No | UI | Snap to hidden | Fade out only | SFX-UI-002 | N/A | P1 |
| ANM-UI-001 | All buttons | Idle | Subtle 1.5% breathing highlight drift every 3.2 s; no layout move | 3200 | SineInOut | Yes | UI | Freeze at frame 0 | Static highlight | N/A | N/A | P3 |
| ANM-UI-002 | All buttons | Press down | Button translates down by its 8 px bevel, shadow shrinks 4 px, highlight dims 12% | 70 | OutCubic | No | UI, shadow | Release immediately from current offset | Color darken 8% only, no travel | SFX-UI-001 | N/A | P1 |
| ANM-UI-003 | All buttons | Release | Spring back 8 px with 3% overshoot, shadow and highlight restore | 160 | OutBack | No | UI, shadow | Settle to default | Instant color restore | N/A | N/A | P1 |
| ANM-UI-004 | Focusable controls | Keyboard/gamepad focus | 2 px focus ring fades in and softly pulses between 80% and 100% opacity | 600 | SineInOut | Yes | UI | Hold visible ring | Static 2 px high-contrast ring, no pulse | N/A | N/A | P1 |
| ANM-UI-005 | Disabled buttons | Disabled state | Highlight drops to 35%, bevel shadow flattens 2 px | 120 | OutCubic | No | UI | Snap to disabled | Static desaturated look | N/A | N/A | P2 |
| ANM-UI-006 | Tabs | Tab selected | Tab raises 4 px and brass underline grows from center | 180 | OutCubic | No | UI | Snap to selected | Static underline, no growth | SFX-UI-004 | N/A | P2 |
| ANM-UI-007 | Toggles | Value changes | Knob slides 72 px and track crossfades ON/OFF color and label | 160 | OutCubic | No | UI | Snap to final | Instant knob position and label change | SFX-UI-005 | N/A | P2 |
| ANM-UI-008 | Toast | Toast appears | Toast slides down 16 px, holds, fades after 2.4 s | 240 | OutCubic | No | UI | Dismiss at once | Static toast, same hold time | N/A | N/A | P2 |
| ANM-UI-009 | Patina chip | Patina changes | Number counts to new total over 300 ms; chip bumps 106% | 300 | OutCubic | No | UI | Snap to total | Instant number change | SFX-ORD-003 | N/A | P2 |
| ANM-UI-010 | Progress bars | Progress increases | Fill width eases to value with a 4 px gloss sweep | 420 | OutCubic | No | UI | Snap to value | Instant fill, no gloss | N/A | N/A | P2 |
| ANM-UI-011 | Panels and drawers | Panel opens | Height and alpha ease open from top anchor | 220 | OutCubic | No | UI | Snap open | Fade only | SFX-UI-003 | N/A | P2 |
| ANM-UI-012 | Panels and drawers | Panel closes | Height and alpha ease closed | 180 | InCubic | No | UI | Snap closed | Fade only | SFX-UI-002 | N/A | P2 |
| ANM-UI-013 | Scroll views | Scroll past bounds | Content nudges 12 px and springs back | 220 | OutBack | No | UI | Settle immediately | No overscroll bounce | N/A | N/A | P3 |
| ANM-UI-014 | Locked controls | Locked tap | Lock badge wiggles +/-4 degrees twice | 240 | SineInOut | No | UI | Stop and reset | Lock badge pulses once, no wiggle | SFX-UI-006 | N/A | P2 |
| ANM-UI-015 | Hint highlight | Hint requested | Hint ring pulses scale 1.0->1.06->1.0 with a dotted outline | 600 | SineInOut | Yes (max 3 cycles) | UI, VFX | Hold static ring for 2 s | Static dotted outline and arrow | SFX-BRD-012 | N/A | P1 |
| ANM-UI-016 | Badges | New content badge appears | Badge pops 0->110%->100% | 280 | OutBack | No | UI | Snap to 100% | Static badge | N/A | N/A | P2 |
| ANM-GP-001 | Board item | Spawned from drawer | Item pops from drawer mouth along a 180 ms arc, lands with 94% squash | 220 | OutCubic | No | world sprite, VFX | Place at destination instantly | Fade-in at destination | SFX-BRD-003 | N/A | P1 |
| ANM-GP-002 | Board item | Picked up | Item lifts 12 px, scales 108%, bright outline and deeper shadow | 90 | OutCubic | No | world sprite, shadow | Show lifted state | Outline only, no scale | SFX-BRD-001 | N/A | P1 |
| ANM-GP-003 | Board item | Dragged | Item follows pointer with 60 ms lag, subtle 3 degree tilt, shadow stays grounded | 60 | OutCubic | Yes while dragging | world sprite, shadow | Follow pointer directly | Follow pointer with no tilt or lag | N/A | N/A | P1 |
| ANM-GP-004 | Board item | Dropped on empty cell | Item settles 12 px with 94% squash and 80 ms recovery | 140 | OutBack | No | world sprite, shadow | Snap to cell | Instant snap | SFX-BRD-002 | N/A | P1 |
| ANM-GP-005 | Board items | Valid pair merge | Two items pull together 40 px over 80 ms, glint at midpoint, result item pops 112%->100% | 280 | OutCubic | No | world sprites, VFX | Resolve to result item | Crossfade to result and static ring | SFX-BRD-004/005 | HAP-001 | P1 |
| ANM-GP-006 | Board items | Assembly combine | A3 and B3 slide together, brass seam flashes once, held result scales 112% then settles | 380 | OutBack | No | world sprites, VFX | Resolve to result item | Result appears with static seam highlight | SFX-BRD-006 | HAP-002 | P1 |
| ANM-GP-007 | Linked assembly | Keepsake Thread attaches | Teal thread curls from token into hollow socket over 260 ms; socket closes solid | 320 | OutCubic | No | world sprites, VFX | Resolve to final item | Socket changes from hollow to solid, static thread icon | SFX-BRD-007 | HAP-002 | P0 |
| ANM-GP-008 | ANT-20 legacy merge | Two sub-antiques combine | Cased Regulator and Heart Movement orbit together, lock, and descend into final clock silhouette | 900 | InOutCubic | No | world sprites, VFX, UI | Resolve to final antique | Crossfade to final antique with static clock icon | SFX-BRD-008 | HAP-002 | P0 |
| ANM-GP-009 | Board items | Invalid merge/drop | Dragged item returns to origin along a 140 ms arc; target cell shows two amber corner ticks | 180 | OutCubic | No | world sprite, UI | Snap to origin | Instant return, static corner ticks | SFX-BRD-009 | HAP-003 | P2 |
| ANM-GP-010 | Board item | Moved to empty cell | Quick 100 ms hop with shadow trailing | 100 | OutCubic | No | world sprite, shadow | Snap to destination | Instant move | SFX-BRD-002 | N/A | P2 |
| ANM-GP-011 | Parts Drawer | Tapped with charges remaining | Drawer front slides 10 px, charge badge decrements with bounce | 150 | OutCubic | No | world sprite, UI | Snap to closed | Static drawer, badge update | SFX-BRD-003 | N/A | P1 |
| ANM-GP-012 | Parts Drawer | Tapped with zero charges | Drawer gives two small shakes and empty badge pulses | 240 | SineInOut | No | world sprite | Stop and reset | Empty badge highlights once, no shake | SFX-UI-006 | N/A | P2 |
| ANM-GP-013 | Board | Undo | Affected items rewind along dotted paths to prior cells | 180 | OutCubic | No | world sprites, UI | Apply undone state immediately | Instant state restore, brief highlight | SFX-BRD-010 | N/A | P2 |
| ANM-GP-014 | Leftover items | Auto-tidy at order completion | Items shrink into a labelled spare-parts jar icon with a dust puff | 260 | InCubic | No | world sprites, VFX, UI | Remove items | Instant removal, jar icon appears | SFX-BRD-011 | N/A | P2 |
| ANM-GP-015 | Order card | Final antique delivered | Antique arcs from board into the order card; card seals with brass check | 320 | OutCubic | No | world sprite, UI | Snap to delivered | Instant card seal | SFX-BRD-006 | HAP-002 | P0 |
| ANM-GP-016 | Memory reveal restoration | Order completed | Restored antique parts assemble in a 1.4 s tableau: base, mechanism, join, glint; then card turns | 1400 | InOutCubic | No | world sprite, VFX, UI | Skip to assembled antique | Static assembled antique then card | SFX-ORD-001 | HAP-004 | P0 |
| ANM-GP-017 | Atrium shelf slot | Antique restored | Restored antique fades into its display slot with a 260 ms outline glow | 260 | OutCubic | No | UI/scene | Place instantly | Static placement, brief outline | N/A | N/A | P2 |
| ANM-GP-018 | ANT-20 final regulator | Final antique delivered | Regulator clock rises onto the central pedestal; pendulum begins one slow swing; hands move to 4:00 | 1200 | InOutCubic | No | world sprite, VFX | Place at final state, hands at 4:00 | Static clock at 4:00 with banner | SFX-BRD-008 | HAP-007 | P0 |
| ANM-GP-019 | Shop screen | Shop opens / chapter changes | Board frame and order tray settle in with an 8 px upward slide | 280 | OutCubic | No | UI | Snap visible | Static appearance | SFX-UI-003 | N/A | P2 |
| ANM-GP-020 | Order / board | Order set aside or resumed | Order's items sweep into its tray card; tray card lifts 6 px when resumed | 260 | OutCubic | No | world sprites, UI | Apply final state at once | Instant tray state change | SFX-BRD-011 | N/A | P2 |
| ANM-JUICE-001 | Combo step 1 | First valid merge in a chain | Base amber glint ring 1, 1 particle | 180 | OutCubic | No | VFX | Complete ring | Static amber ring + '1' pattern pip | SFX-BRD-004 | HAP-001 | P2 |
| ANM-JUICE-002 | Combo step 2 | Second merge within 4 s | Amber-gold glint ring 2, 3 particles, item pulse 103% | 220 | OutCubic | No | VFX, world sprite | Complete | Static gold ring + 2 pips | SFX-BRD-004/005 | HAP-001 | P2 |
| ANM-JUICE-003 | Combo step 3 | Third merge within 4 s | Rose-gold ring 3, 5 particles, soft 2 px board nudge | 260 | OutCubic | No | VFX, board | Complete | Static rose ring + 3 pips | SFX-BRD-005 | HAP-001 | P2 |
| ANM-JUICE-004 | Combo step 4 | Fourth merge within 4 s | Peach-gold ring 4, 7 particles, 4 px nudge, pitch rises | 300 | OutCubic | No | VFX, board | Complete | Static peach ring + 4 pips | SFX-BRD-005/006 | HAP-002 | P2 |
| ANM-JUICE-005 | Combo step 5 | Fifth merge within 4 s | Cream-gold ring 5, 9 particles, 6 px nudge, item scale 114% | 340 | OutBack | No | VFX, board, world sprite | Complete | Static cream ring + 5 pips | SFX-BRD-006 | HAP-002 | P2 |
| ANM-JUICE-006 | Combo step 6 | Sixth merge within 4 s (cap) | Highest prism-gold and teal ring, 12 particles, 8 px nudge, peak chord; chain then resets to calm | 420 | OutBack | No | VFX, board, world sprite | Complete and reset | Static prism ring + 6 pips, no nudge | SFX-BRD-006 | HAP-002 | P2 |
| ANM-JUICE-007 | Board frame | Step 4-6 reward hit | Board frame nudges 6 px and returns (no rotation) | 220 | OutCubic | No | board | Stop at origin | No nudge; frame tint pulses once | N/A | N/A | P2 |
| ANM-JUICE-008 | Memory reveal | Memory card shown | 8 paper petals drift down behind card; static gradient glow | 3000 | Linear | No | VFX | Stop and clear | Static petal border pattern | N/A | N/A | P2 |
| ANM-JUICE-009 | Patina chip | Patina gained | 3 brass token sprites arc from order card to Patina chip and shrink | 420 | InCubic | No | VFX, UI | Snap tokens to chip | Instant counter update + +N label | SFX-ORD-003 | N/A | P2 |
| ANM-JUICE-010 | Upgrade reveal | Cosmetic upgrade purchased | Before/after wipe across the room preview, 280 ms, then stamp | 700 | InOutCubic | No | UI, scene | Snap to after | Static after preview + 'Placed' stamp | SFX-ORD-004 | HAP-005 | P2 |
| ANM-JUICE-011 | Final choice | Choice selected | Window side warms from moonlight to dawn over 900 ms | 900 | InOutSine | No | scene, UI | Snap to chosen lighting | Static warm color overlay | MUS-007 | N/A | P1 |
| ANM-JUICE-012 | Epilogue / post-game | Epilogue opens | Soft rain streaks drift outside the window; motes lift in the Atrium | 8000 | Linear | Yes | scene, VFX | Keep ambient | Static rain pattern, no motion | N/A | N/A | P3 |
| ANM-TUT-001 | Tutorial hand | Prompt points at a control | Hand taps target twice then rests; 28 px offset above target | 900 | OutCubic | Yes (2 loops max) | UI | Stop and hide | Static halo + arrow only | SFX-UI-001 | N/A | P1 |
| ANM-TUT-002 | Tutorial drag path | Prompt shows a drag merge | Dotted curved path draws from source to target over 700 ms with arrowhead | 700 | InOutCubic | Yes (2 loops max) | UI | Show complete path | Static dotted path + arrow | SFX-BRD-001 | N/A | P1 |
| ANM-TUT-003 | Tutorial arrow | Target needs attention | Arrow bounces 6 px toward target every 700 ms | 700 | SineInOut | Yes (while step active) | UI | Hide | Static arrow, no bounce | N/A | N/A | P2 |
| ANM-TUT-004 | Tutorial prompt | Wrong input during tutorial | Prompt border gives one soft pulse; no shake or scolding color | 260 | OutCubic | No | UI | Reset | Static highlight once | SFX-BRD-009 | HAP-003 | P2 |
| ANM-TUT-005 | Tutorial overlay | Skip tutorial | Hand and prompts fade out over 180 ms | 180 | OutCubic | No | UI | Hide at once | Instant hide | SFX-UI-002 | N/A | P2 |
| ANM-ENV-001 | CH-01 background layer 1 (far/mid/near/foreground) | CH-01 scene active | far rain mist drifts left 12 px over 40 s | 40000 | Linear | Yes | backdrop | Pause off-screen | Static layer, motion removed | N/A | N/A | P3 |
| ANM-ENV-002 | CH-01 background layer 2 (far/mid/near/foreground) | CH-01 scene active | mid shop lamps flicker softly and curtain sways 4 px | 8000 | Linear | Yes | backdrop | Pause off-screen | Static layer, motion removed | N/A | N/A | P3 |
| ANM-ENV-003 | CH-01 background layer 3 (far/mid/near/foreground) | CH-01 scene active | near shelves settle with tiny dust drift | 12000 | Linear | Yes | backdrop | Pause off-screen | Static layer, motion removed | N/A | N/A | P3 |
| ANM-ENV-004 | CH-01 background layer 4 (far/mid/near/foreground) | CH-01 scene active | foreground dust motes and rain-on-glass droplets drift down | 9000 | Linear | Yes | backdrop | Pause off-screen | Static layer, motion removed | N/A | N/A | P3 |
| ANM-ENV-005 | CH-02 background layer 1 (far/mid/near/foreground) | CH-02 scene active | far rain-blue window light breathes slowly | 16000 | SineInOut | Yes | backdrop | Pause off-screen | Static layer, motion removed | N/A | N/A | P3 |
| ANM-ENV-006 | CH-02 background layer 2 (far/mid/near/foreground) | CH-02 scene active | mid gramophone horn glints and candle flame sways 3 px | 6000 | SineInOut | Yes | backdrop | Pause off-screen | Static layer, motion removed | N/A | N/A | P3 |
| ANM-ENV-007 | CH-02 background layer 3 (far/mid/near/foreground) | CH-02 scene active | near music stands and sheet pages flutter gently | 10000 | SineInOut | Yes | backdrop | Pause off-screen | Static layer, motion removed | N/A | N/A | P3 |
| ANM-ENV-008 | CH-02 background layer 4 (far/mid/near/foreground) | CH-02 scene active | foreground warm dust motes drift upward | 9000 | SineInOut | Yes | backdrop | Pause off-screen | Static layer, motion removed | N/A | N/A | P3 |
| ANM-ENV-009 | CH-03 background layer 1 (far/mid/near/foreground) | CH-03 scene active | far stairwell shadow bands breathe over 30 s | 30000 | SineInOut | Yes | backdrop | Pause off-screen | Static layer, motion removed | N/A | N/A | P3 |
| ANM-ENV-010 | CH-03 background layer 2 (far/mid/near/foreground) | CH-03 scene active | mid lantern pools flicker softly and door curtain lifts 4 px | 7000 | SineInOut | Yes | backdrop | Pause off-screen | Static layer, motion removed | N/A | N/A | P3 |
| ANM-ENV-011 | CH-03 background layer 3 (far/mid/near/foreground) | CH-03 scene active | near archive cabinets show a faint dust drift | 12000 | SineInOut | Yes | backdrop | Pause off-screen | Static layer, motion removed | N/A | N/A | P3 |
| ANM-ENV-012 | CH-03 background layer 4 (far/mid/near/foreground) | CH-03 scene active | foreground dust motes and one slow thread of light move | 10000 | SineInOut | Yes | backdrop | Pause off-screen | Static layer, motion removed | N/A | N/A | P3 |
| ANM-ENV-013 | CH-04 background layer 1 (far/mid/near/foreground) | CH-04 scene active | far dawn clouds move 14 px over 50 s | 50000 | Linear | Yes | backdrop | Pause off-screen | Static layer, motion removed | N/A | N/A | P3 |
| ANM-ENV-014 | CH-04 background layer 2 (far/mid/near/foreground) | CH-04 scene active | mid glass-dome light shafts shimmer slowly | 14000 | Linear | Yes | backdrop | Pause off-screen | Static layer, motion removed | N/A | N/A | P3 |
| ANM-ENV-015 | CH-04 background layer 3 (far/mid/near/foreground) | CH-04 scene active | near cabinets and brass plaques catch gentle glints | 11000 | Linear | Yes | backdrop | Pause off-screen | Static layer, motion removed | N/A | N/A | P3 |
| ANM-ENV-016 | CH-04 background layer 4 (far/mid/near/foreground) | CH-04 scene active | foreground pollen/dust motes and soft rain outside drift | 10000 | Linear | Yes | backdrop | Pause off-screen | Static layer, motion removed | N/A | N/A | P3 |

### 2.7 2.5D and reduced-motion summary

- **2.5D:** pressed buttons move exactly 8 px; shadow shrinks 4 px; release overshoots 3%; cards scale 92→100% with elevation shadow lift; items lift 12 px with grounded shadow; squash/stretch 4–6%; tilt ≤3–6°; parallax 0.15/0.40/0.80/1.20; no animation breaks the top-left light or flips shadows.
- **Reduced motion removes/replaces:** all screen fades/slides → static cut or ≤120 ms opacity; all scale/overshoot/spring → instant state; all idle breathing, parallax, ambient loops and petal/dust drift → static image; all board nudges and shake → no movement, static ring/tint; hand/arrow bounce/pulse → static hand-off icon; combo rings/pips → static ring + pip count; Patina tokens → instant counter + text; upgrade wipe → static after preview; final dawn sweep → static overlay; memory assembly → static assembled antique. Kept: outlines, text, captions, sound, haptics, timing logic. Settings toggle applies immediately and persists.

### 2.8 Photosensitivity and motion safety

- No more than **3 flashes in any 1 s**; no full-screen white flash; the brightest flashes cover ≤20% of screen; memory bloom and restoration use a single soft glow, not strobing; combination of high contrast + reduced motion still passes frame-by-frame review.
- Motion never obscures the board or moves targets during drag; ambient layers are low-contrast; screen shake is replaced by a 6 px board nudge only at reward steps 4–6 and never occurs in reduced motion.
- **Review evidence:** frame-by-frame animation review is planned (TC-A11Y-004/TC-ANI-005); no build exists yet, so this is `HOLD` until review.

### 2.9 Animation naming and acceptance

- IDs stable `ANM-<AREA>-<NNN>`; disk files `anm_<area>_<nnn>_sheet.png`; sheets 100 PPU, bilinear, no mipmaps, transparent.
- Acceptance: every screen/overlay has at least one transition; every button has full state set; every item action has idle + action + spawn/remove where relevant; every ambient layer has a loop; every colour-combo step has animation + pitch pairing; every row has trigger, duration, priority, interrupt and reduced-motion substitute; no stuck animation in PlayMode tests (`TC-ANI-001..005`).

## 3. Audio direction and sound specification

**Mood and palette:** intimate **chamber-folk** for a rainy canal-town shop — felt piano, clarinet, celesta/glockenspiel, muted pizzicato strings, brushed frame drum, glass harmonica, soft rain bed, faint vinyl crackle and clockwork ticks. Tempo range **60–92 BPM**; keys mainly G/D/A/F major, E Dorian for the House of Echoes. No vocals, no lyrics, no harsh alarms, no buzzer, no gambling/slot jingles, no existing melodies. Character sound personality: no voice-over; Elliot = warm felt piano/brass pickup clicks, Nell = dry wood/key-ring ticks, Toby = small brass bell/pizzicato bounce, Iris = low strings/museum room tone, Elias = 4:00 clock chime + clarinet, Ada = glass harmonica shimmer.

**SFX table (24 bases × 3 variants = 72 outputs; variants are shuffled without immediate repeat, ± pitch range as listed):**

| Sound ID | Target / character | Action or state | Description | Variants | Length (ms) | Pitch range | Priority | Mix group | Sound-off visual substitute |
|---|---|---|---|---|---|---|---|---|---|
| SFX-UI-001 | All primary/secondary/tab buttons | Button activation | soft wooden-and-brass click with a tiny felt thump | 3 (v1, v2, v3) | 90 | 0 st; v2 +0.4 st, v3 -0.4 st | P1 | UI | Button visibly depresses 8 px and releases with check mark |
| SFX-UI-002 | Back, close, popup dismiss | Closing a screen or overlay | soft two-note descending felt pluck | 3 (v1, v2, v3) | 160 | G4->D4; variants +0/-0.3/-0.6 st | P1 | UI | Screen slides out; focus returns to origin with visible ring |
| SFX-UI-003 | Popups, panels, order cards | Opening an overlay | paper-and-wood whoosh with a small brass tick | 3 (v1, v2, v3) | 220 | 0 st; variants +/-0.4 st | P2 | UI | Panel scales in with shadow lift and focus ring |
| SFX-UI-004 | Orders / Journal / Atrium tabs | Switching tab | small card-flick with a muted wooden tap | 3 (v1, v2, v3) | 110 | 0 st; variants +/-0.3 st | P2 | UI | Selected tab raises 4 px and gains a brass underline |
| SFX-UI-005 | Settings toggles | Toggle on/off | tiny brass latch click; on has a slightly brighter second harmonic | 3 (v1, v2, v3) | 80 | 0 st; variants +/-0.3 st | P2 | UI | Knob moves; ON/OFF text label updates |
| SFX-UI-006 | Locked slots, disabled actions | Tapping a locked or unavailable control | muted wooden knock, low and non-harsh | 3 (v1, v2, v3) | 140 | -2 st fixed; variants +/-0.3 st | P2 | UI | Lock badge pulses once; reason toast appears |
| SFX-UI-007 | Invalid input, save warning | Non-punishing error feedback | soft muted string thud, no buzzer | 3 (v1, v2, v3) | 180 | 0 st; variants +/-0.3 st | P2 | UI | Error text and icon appear; field/button shakes gently (0 motion in reduced motion) |
| SFX-BRD-001 | Board items | Pick up an item | small felt lift with a faint brass ring | 3 (v1, v2, v3) | 90 | C5; variants +0/-0.3/-0.6 st | P1 | SFX | Item lifts 12 px, gets a bright outline and shadow deepens |
| SFX-BRD-002 | Board items | Place an item on an empty cell | muted wooden set-down with a tiny click | 3 (v1, v2, v3) | 100 | G4; variants +/-0.3 st | P1 | SFX | Item squashes to 94% for 80 ms and settles with cell highlight |
| SFX-BRD-003 | Parts Drawer | Tap a Parts Drawer for the next fragment | small drawer slide followed by a wooden tick | 3 (v1, v2, v3) | 150 | 0 st; variants +/-0.4 st | P1 | SFX | Drawer nudges open; item pops into the landing cell |
| SFX-BRD-004 | Board merge | A1+A1 -> A2 or B1+B1 -> B2 | two-note rising marimba and celesta figure | 3 (v1, v2, v3) | 180 | C5->E5; variants +0/-0.3/-0.6 st | P1 | SFX | Items pull together, flash with a 3-ring glint, and the new item pops with a label |
| SFX-BRD-005 | Board merge | A2+A2 -> A3 or B2+B2 -> B3 | rising celesta and felt-piano two-note figure with a soft brass shimmer | 3 (v1, v2, v3) | 220 | E5->G5; variants +0/-0.3/-0.6 st | P1 | SFX | Same pull-together plus larger glint ring and a small 'component complete' label |
| SFX-BRD-006 | Board merge | A3+B3 -> restored antique or open assembly | warm C-major add9 felt-piano and celesta chord with clockwork tick | 3 (v1, v2, v3) | 360 | C5/E5/G5; variants +0/-0.2/-0.4 st | P1 | SFX | Two halves slide together, brass seam flashes once, item scales to 112% and settles |
| SFX-BRD-007 | Linked assembly | Open Assembly + Keepsake Thread -> Restored Antique | silky rising gliss of glass chimes with a soft thread-pull | 3 (v1, v2, v3) | 320 | E5->B5 gliss; variants +/-0.3 st | P1 | SFX | Teal thread draws a visible looping line into the socket; socket changes from hollow to solid |
| SFX-BRD-008 | ANT-20 final combine | Cased Regulator + Heart Movement -> Voss Family Regulator | deeper clockwork chord with a warm low bell and two soft escapement ticks | 3 (v1, v2, v3) | 520 | G3/D4/G4/B4; variants +0/-0.2/-0.4 st | P0 | SFX | Clock halves orbit together, dial and heart escapement lock, full-screen warm glow (static card in reduced motion) |
| SFX-BRD-009 | Board merge refusal | Drop on a non-matching item or cell | soft double thunk, low and rounded, never a buzzer | 3 (v1, v2, v3) | 160 | D4->C4; variants +/-0.2 st | P2 | SFX | Item returns to origin; two amber corner ticks appear on the target cell; toast states the matching rule |
| SFX-BRD-010 | Undo button | Reverse last board action | soft reverse gliss with a paper flick | 3 (v1, v2, v3) | 180 | G5->C5; variants +/-0.3 st | P2 | SFX | Items rewind along a dotted path to their previous cells |
| SFX-BRD-011 | Tidy and Set Aside | Tidy leftovers or set an order aside | cloth sweep with a small clink of pieces into a tin | 3 (v1, v2, v3) | 260 | 0 st; variants +/-0.4 st | P2 | SFX | Leftover items fade into a labelled 'spare parts jar' icon; cells clear |
| SFX-BRD-012 | Hint button and hint highlight | Free hint requested | gentle two-note bell figure, invitational not alarming | 3 (v1, v2, v3) | 220 | G5->C6; variants +/-0.2 st | P2 | SFX | Hint outline pulses around the next valid piece/pair and a text callout states the action |
| SFX-ORD-001 | Order completion / restoration | Deliver the final antique to its order card | six-note D-major pentatonic celesta arpeggio over felt piano, soft clockwork tick and warm chord | 3 (v1, v2, v3) | 1400 | D5 E5 F#5 A5 B5 D6; variants +0/-0.2 st | P0 | SFX | Restoration timeline shows parts assembling; text banner 'Restored: <name>' |
| SFX-ORD-002 | Memory reveal | Memory card appears | glass-harmonica bloom with a single celesta note and breathy pad | 3 (v1, v2, v3) | 1100 | F4/A4/C5; variants +0/-0.2 st | P0 | SFX | Memory card slides in; caption text appears; teal pattern border grows around the card |
| SFX-ORD-003 | Patina counter | Patina awarded | three quick brass-token ticks rising in pitch, light and tactile | 3 (v1, v2, v3) | 260 | A5/C6/E6; variants +/-0.3 st | P2 | UI | Patina chip counts up visibly with +N label |
| SFX-ORD-004 | Shop upgrade | Cosmetic upgrade purchased | wooden latch click with a short shimmering major chord | 3 (v1, v2, v3) | 420 | C5/E5/G5; variants +/-0.2 st | P2 | SFX | Upgrade card stamps 'Placed'; room preview updates |
| SFX-ORD-005 | Chapter closing overlay | Closing story beat begins | short chamber-folk fanfare: clarinet, felt piano, brushed snare, three-note rising motif | 3 (v1, v2, v3) | 1800 | G major; variants +0/-0.1 st | P0 | SFX | Chapter ribbon unfurls; title and chapter progress shown |

## 4. Music system

| Music ID | Track / layer | When it plays | Mood | Tempo (BPM) | Key | Length | Loop points | Fade in / out (ms) |
|---|---|---|---|---|---|---|---|---|
| MUS-001 | The Shop at Dusk | Main menu, Settings, Journal, Atrium | cozy, expectant, gently mysterious | 80 | D major | 96 s loop | loop 0:00-1:36, seam at bar 32 | in 800 ms / out 600 ms |
| MUS-002A | Dust & Brass - Base | CH-01 gameplay, base layer | dusty, warm, curious | 72 | G major | 96 s loop | loop 0:00-1:36, seam at bar 28 | in 600 ms / out 500 ms |
| MUS-002B | Dust & Brass - Melody Layer | CH-01 gameplay, adaptive melody layer | hopeful, opening like a curtain | 72 | G major | 96 s loop | same 28-bar grid as MUS-002A | in 400 ms / out 500 ms |
| MUS-003A | The Listening Room - Base | CH-02 gameplay, base layer | warm, lilting, nostalgic | 84 | A major | 104 s loop | loop 0:00-1:44, seam at bar 36 | in 600 ms / out 500 ms |
| MUS-003B | The Listening Room - Melody Layer | CH-02 gameplay, adaptive melody layer | tender, remembering a song | 84 | A major | 104 s loop | same 36-bar grid as MUS-003A | in 400 ms / out 500 ms |
| MUS-004A | House of Echoes - Base | CH-03 gameplay, base layer | hushed, spacious, intriguing | 68 | E Dorian | 112 s loop | loop 0:00-1:52, seam at bar 32 | in 700 ms / out 600 ms |
| MUS-004B | House of Echoes - Melody Layer | CH-03 gameplay, adaptive melody layer | mysterious but kind, a thread being pulled | 68 | E Dorian | 112 s loop | same 32-bar grid as MUS-004A | in 450 ms / out 500 ms |
| MUS-005A | Museum of Memories - Base | CH-04 gameplay, base layer | dawn-lit, proud, resolved | 76 | C major | 104 s loop | loop 0:00-1:44, seam at bar 32 | in 700 ms / out 600 ms |
| MUS-005B | Museum of Memories - Melody Layer | CH-04 gameplay, adaptive melody layer | gentle triumph, homecoming | 76 | C major | 104 s loop | same 32-bar grid as MUS-005A | in 450 ms / out 500 ms |
| MUS-006 | What Remains | Memory reveal and Journal replay | tender, suspended, intimate | 60 | F major | 16 s loop | loop 0:00-0:12, tail 4 s | in 300 ms / out 700 ms |
| MUS-007 | Two Windows | Final choice screen | quiet, open, bittersweet-warm | 66 | D major | 48 s loop | loop 0:00-0:44, seam at bar 16 | in 800 ms / out 800 ms |
| MUS-008 | Four O'Clock | Epilogue and post-game Atrium | homecoming, warm rain, rest | 78 | G major | 64 s loop | loop 0:00-1:00, seam at bar 20 | in 900 ms / out 1000 ms |
| MUS-009 | Chapter Complete Stinger | Chapter closing overlay | gentle pride, a page turning | 72 | G major | 2.4 s one-shot | one-shot; tail fades naturally | in 50 ms / out 400 ms |
| MUS-010 | Launch Trailer | Store preview video and launch trailer only | warm, curious, inviting, building to a cozy resolve | 92 | D major | 30 s one-shot | one-shot; no loop | in 100 ms / out 900 ms |

- **Adaptive layers:** chapter base stems `MUS-002A/003A/004A/005A` loop continuously during board play. The matching melody stem `MUS-002B/003B/004B/005B` fades in over 400 ms when the chain reaches **step 3** (three valid merges inside the rolling window) and fades out over 600 ms after **6 s** with no valid merge, on order delivery, pause, chapter change, or app background. Melody stems are pre-aligned to the base grid (same bar count, same start); only one chapter pair is loaded at a time. `MUS-001` plays on all menu/Journal/Atrium/Settings/Credits screens; `MUS-006` plays under Memory Reveal and Journal replay; `MUS-007` on Final Choice; `MUS-008` on epilogue and post-game Atrium; `MUS-009` one-shot on chapter complete; `MUS-010` is store/trailer only.
- **Transitions:** Menu → Shop crossfades 600 ms; Shop → Memory ducks the chapter bed 6 dB over 80 ms and fades it out 400 ms as `MUS-006` fades in 300 ms; Memory → Shop fades `MUS-006` out 700 ms and resumes chapter base 500 ms; chapter change crossfades base+melody 800 ms; pause ducks current bed 8 dB over 120 ms and restores over 250 ms; focus loss mutes over 150 ms and restores over 250 ms on focus gain. `MUS-009` stinger ducks the bed 4 dB for 1800 ms.
- **Silence rules (quiet dip):** **200 ms** quiet dip (music ducked ≥12 dB and no SFX) immediately before `DM-015` memory reveal; `DM-014` restoration ends, dip holds 200 ms, then `SFX-ORD-002` + `MUS-006` enter. A 300 ms quiet gap precedes chapter milestone `DM-017`; 600 ms quiet before final delivery after `DM-007`; 300 ms quiet before `DM-019`.
- **Pause/focus:** pause ducks music 8 dB, pauses ambience loops, preserves track position; focus loss mutes all audio and restores safely; Android audio focus loss/regain and desktop app switch follow the same rule. Web audio unlock is `N/A — no web launch`.

## 5. Mixing, technical, sound-off and haptics

### 5.1 Mixer groups and loudness

| Mixer group | Default level (dB) | Contents | Notes |
|---|---|---|---|
| Master | 0 | All groups | Final limiter true peak −1 dBTP |
| Music | −4 | `MUS-*` base/melody/stingers | −16 LUFS integrated target (±1), ducked by SFX/recall rules |
| SFX | −2 | Board, memory, chapter, upgrade sounds (`SFX-BRD-*`, `SFX-ORD-*`) | Peaks ≤ −3 dBFS |
| UI | −3 | Buttons, toggles, tabs, errors, Patina (`SFX-UI-*`, `SFX-ORD-003`) | Priority duck not needed |
| Ambience | −8 | Rain/low room beds embedded in music or optional ambient loop | Paused/muted with music toggle |
| Voice | `N/A — no voice-over at launch` | — | No VO files, no VO group required |

- **Loudness:** music target **−16 LUFS integrated**, true peak below **−1 dBTP**; SFX peak ≤ **−3 dBFS**; verify per platform on device (`ASM`). Ducking: music **−6 dB** under `SFX-ORD-002` (attack 80 ms, release 400 ms); **−4 dB** under `SFX-ORD-005` (attack 60 ms, hold 1800 ms, release 350 ms); pause **−8 dB** (120/250 ms).
- **Voice limit and priority:** max **16 simultaneous voices** (12 SFX + 4 UI); priorities P0 (order/memory/chapter) > P1 (merge/drawer/pick) > P2 (UI/secondary) > P3 (ambient/loops); when full, steal the lowest-priority oldest non-P0 voice; same SFX base minimum **35 ms** spacing; variant rotation avoids immediate repeats. `N/A — character voice limits; no voice-over`.
- **Formats/import:** masters 48 kHz, music stereo WAV, SFX mono WAV; runtime music/loops Ogg Vorbis quality 0.5 (mobile) / 0.7 (desktop); SFX <200 ms as 48 kHz mono 16-bit PCM, longer SFX Ogg; loop metadata on `MUS-*` loops; normalize per loudness targets; stream music, decompress on load short SFX; audio memory budget ≤48 MB low-end Android, ≤64 MB mid, ≤96 MB desktop (`ASM`).
- **Audio focus:** mobile call/notification/other app → mute 150 ms, restore 250 ms on focus; desktop focus loss same; app background pauses and saves; resume never restarts a stinger mid-way (P0 stinger finishes at end state or is skipped to memory).
- **Sound-off mode:** independent Music and SFX toggles in Settings; with both off the whole game is completable: every critical cue has a visual/text substitute (SFX table column; animations in §2; reward map). Subtitles/captions are always on for story cards; no meaning is carried only by sound.

### 5.2 Sound-off critical cue substitutes (summary)

| Critical cue | Audio | Visual/text substitute |
|---|---|---|
| Valid merge | `SFX-BRD-004/005/006/007/008` + pitch step | Ring + pip count, item art change, result label |
| Invalid merge | `SFX-BRD-009` | Item returns, amber corner ticks, rule toast |
| Drawer spawn / empty | `SFX-BRD-003` / `SFX-UI-006` | Item appears + badge decrement / drawer shake + "Drawer empty" |
| Hint | `SFX-BRD-012` | Dotted ring + arrow + callout text |
| Order complete / memory | `SFX-ORD-001/002` + `MUS-006` | Restoration tableau, memory card text, Journal stamp, Patina count-up |
| Chapter complete | `SFX-ORD-005` + `MUS-009` | Ribbon, chapter title, "+10 Chapter", next-room preview |
| Final choice / epilogue | `MUS-007` / `MUS-008` + `SFX-ORD-002` | Card text, chosen side lit, captions, Elias portrait |
| Error/save warning | `SFX-UI-007` | Error icon + plain-language text |

### 5.3 Haptics map

| Haptic ID | Event | Pattern | Strength | Platform support | Off switch |
|---|---|---|---|---|---|
| HAP-001 | Valid merge (tier 1->2 or 2->3) | single light 18 ms pulse | Light (30%) | Mobile only; desktop N/A | Settings > Haptics toggle |
| HAP-002 | Assembly combine (A3+B3) or Thread link | two-beat light-medium 25 ms pulses, 60 ms apart | Medium (55%) | Mobile only | Settings > Haptics toggle |
| HAP-003 | Invalid merge or locked tap | one soft 20 ms low pulse | Light (25%) | Mobile only | Settings > Haptics toggle |
| HAP-004 | Memory reveal begins | soft swell: 20 ms, 40 ms, 20 ms over 420 ms | Light (35%) | Mobile only | Settings > Haptics toggle |
| HAP-005 | Upgrade purchase confirmed | single firm 30 ms pulse | Medium (50%) | Mobile only | Settings > Haptics toggle |
| HAP-006 | Chapter complete | gentle rising triple pulse 30/40/50 ms, 120 ms apart | Medium (55%) | Mobile only | Settings > Haptics toggle |
| HAP-007 | Final Regulator chime / epilogue | one low 60 ms pulse followed by two 30 ms pulses | Medium (50%) | Mobile only | Settings > Haptics toggle |

Haptics are optional, never the only feedback, and disabled by default on unsupported devices; the `Haptics` toggle is in Settings (persisted); desktop shows the toggle disabled with "Not available on this device".

### 5.4 Audio asset list and acceptance

- **Audio inventory:** 24 SFX bases × 3 variants = **72 SFX outputs**; **14 music tracks/layers** (`MUS-001`, `MUS-002A/B`, `MUS-003A/B`, `MUS-004A/B`, `MUS-005A/B`, `MUS-006`, `MUS-007`, `MUS-008`, `MUS-009`, `MUS-010`); **0 VO**; **7 haptics**. Every SFX variant and music cue has a prompt in `asset-engine.md` Batch 7 and Batch 8; source/licence register row LIC-003 (original/commissioned), with proof at delivery.
- **Acceptance:** every ANM/SFX/MUS/HAP ID triggers correctly in PlayMode (specified, not executed); durations/pitches match; variants rotate; chain pitch ladder works; music layers fade in/out on the trigger; quiet dip is 200 ms; ducking and mixer levels set; mute/sound-off playthrough passes; audio focus restores; no clipping/overload; reduced motion disables motion, not sound; all licences recorded; loudness verified on device.
- **Status:** prompts complete; no audio has been produced, imported or mixed yet. All audio/device checks are **`HOLD`** until build (TC-AUD-001..005, TC-ANI-001..005, TC-A11Y-001..009).

## 6. Acceptance checklist

- [x] Every animation and sound ID has trigger, duration/timing, priority and sound-off/reduced-motion substitute where relevant (8 frame rows + 77 procedural rows = 85 ANMs; 24 SFX bases/72 variants; 14 MUS; 7 HAP).
- [x] Every category that exists (screens, buttons, objects, characters, win/win-payoff, tutorial, ambient layers, combo steps) has real `ANM` IDs; absent categories (lose, walk/combat, voice) are explicitly `N/A — reason`.
- [x] Buttons have the full state animation set with exact ms timings and 8 px depth travel.
- [x] Every background/foreground layer has an ambient loop ID (`ANM-ENV-001..016`).
- [x] Every colour-combo step has an animation and pitch pairing (`ANM-JUICE-001..006` with C5–D5–E5–G5–A5–C6+D6).
- [x] Music layers, triggers, transitions, mixer groups, ducking, voice limit and mute are set.
- [x] Loudness target and per-platform verification are stated (`ASM`, HOLD).
- [x] Reduced-motion alternatives, photosensitivity limits and sound-off path are complete.
- [x] Haptics have a map, independent toggle and non-haptic fallback.
- [x] Licences are recorded for every sound, track and font (LIC-001/002/003 in `release-legal.md` §5.5).
- [x] Asset-engine coverage for frame sheets 8/8, SFX 72/72, music 14/14 and procedural implementation rows 77/77 — zero missing.

**Compliance note:** animation/audio design is complete at spec level; no assets or build exist, so playback, loudness, photosensitivity and accessibility checks are `HOLD`. No voice-over, ads audio, gambling jingle or purchased sound pack is used. All 85 ANM, 24 SFX bases, 14 music and 7 haptic IDs are original and traceable.
