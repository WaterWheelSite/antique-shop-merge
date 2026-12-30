# Game Profile — Antique Shop Merge — The Shop of Forgotten Things

Schema: `schemas/game-profile.schema.json` (skill). Profile version **1.0** · Date **2026-12-30** · Status **design baseline (Standard preset)**.

## Identity

- **Working title:** Antique Shop Merge — The Shop of Forgotten Things
- **Slug:** `antique-shop-merge`
- **Tagline (FACT-USER):** "Some treasures are valuable because they're rare. Others are valuable because someone, somewhere, still remembers them."
- **One-line concept:** A cozy, story-driven merge puzzle adventure in which Elliot restores broken antiques from his vanished grandfather's shop and uncovers the unfinished stories hidden inside them.
- **Source material:** User brief for Antique Shop Merge (FACT-USER). Names, town, shop, cast, 20 antiques, mechanics and numbers not supplied by the user are original design proposals recorded as `ASM`/`DEC`.
- **Repository:** `https://github.com/WaterWheelSite/antique-shop-merge` (private; `DEC-001`).
- **Evidence convention:** `FACT-USER`, `FACT-PROJECT`, `MEASURED`, `ASM`, `PROPOSAL`, `DEC`, `OQ`, `RSK`.

## Experience

- **Player fantasy:** You are Elliot Voss, a young restorer who inherits a dusty shop of broken objects and discovers that every object is a promise someone left unfinished. You mend the object, hear the story, and help it find its way home.
- **Player promise:** "Mend a forgotten thing, hear the story it kept, and watch a dusty shop become a museum of memories."
- **Core action:** Drag or tap to merge matching antique fragments into components, join the two completed halves (plus a Keepsake Thread on linked orders) into a restored antique, and hand it to its order card.
- **Core rule (Merge & Mend):** two pieces merge only when they are the same tier of the same repair lane for the same antique (`A1+A1 → A2`, `A2+A2 → A3`; likewise `B`); an assembly combines when its two completed lanes meet (`A3+B3 → Restored Antique`). Linked orders add `A3+B3 → Open Assembly`, then `Open Assembly + Keepsake Thread → Restored Antique`. The final `ANT-20` Legacy Assembly combines two linked sub-antiques.
- **Core loop (intention → action → system response → feedback → consequence → next decision):** "Which piece completes this story?" → tap the deterministic Parts Drawer for the next fragment; drag/tap matching pieces to merge → the rule engine returns a valid merge or a gentle refusal within 100 ms → squash/glint, rising pentatonic chime, fragment count update → restored antique travels to its order card; restoration sequence and two-line memory play; Patina and Journal entry are awarded; a shelf slot fills → choose the next order, place an order aside, replay a memory, or stop at a clean order boundary.
- **Win condition:** complete all 20 restoration orders across four chapters, view the closing beat, choose where to place the Voss Family Regulator (STB-029), and view the epilogue (STB-030).
- **Fail condition:** none. There is no timer, move limit, energy, star minimum or losing state (`DEC-007`). Progress is never lost: Undo, Set Aside and automatic tidy prevent dead ends.
- **Partial success:** an order can be Set Aside at any time and resumed later; Patina is awarded on order completion only. Clean Mend (+2 Patina) is an optional efficiency bonus for completing an order with the exact number of drawer taps listed on the card.
- **Session length (target, ASM-008):** 15–25 minutes (2–4 antiques plus story beats). Full play target: 2.5–3.5 hours across 20 antiques and 30 story beats.
- **Intended emotional / cognitive experience:** calm focus and tactile satisfaction (merge), curiosity and warmth (memory reveal), ownership and pride (shop visibly changing from dusty to restored), gentle mystery resolved without cynicism.
- **Natural stopping point:** every order completion, chapter completion, Journal visit and app pause. The game saves at every boundary and shows a non-pressuring "Next story" preview.

## Classification (axes kept separate)

| Axis | Value |
|---|---|
| Primary experience / genre | puzzle (merge / restoration) |
| Secondary genre influences | narrative adventure, cozy shop progression |
| Session model | short level-session grouped into chapter sittings; persistent shop |
| Content structure | 4 chapters × 5 handcrafted antique orders = 20 `ANT` units |
| Dimension | 2.5D (2D gameplay plane with 2D sprites rendered and shaded to read as soft 3D; no runtime 3D meshes) |
| Camera | fixed orthographic portrait stage: portrait gameplay canvas over a fixed 4-layer shop backdrop with gentle parallax |
| Art style / representation | hand-painted storybook / tactile cozy; 2D sprites, UI and VFX with the mandatory 2.5D look system (`art-assets.md`) |
| Interaction | tap, drag-and-drop, select-and-tap keyboard equivalent, scroll, button/navigation |
| Narrative | character-led linear storybook with object-memory vignettes; one binary final display choice, two warm epilogues |
| Complexity | layered: merge lanes → two active orders → thread-linked recipes → three drawers + Legacy Assembly |
| Platform and input | mobile portrait first (Android 8.0+, iOS 15+) + desktop (Windows 10+ 64-bit, macOS 12+); touch, mouse/keyboard; no gamepad at launch (`ASM-002`) |
| Business model | premium one-off; no ads, IAP, subscriptions, live ops, energy or timers (`ASM-004`, `DEC-005`) |
| Production scale | small team; 14–18 weeks to content-complete (`ASM-014`) |
| Preset | **Standard** (`ASM-001`; default rule — user did not name a preset) |

## Audience and constraints

- **Intended audience / age band:** 10+ and family-friendly cozy-puzzle and story players; reading age 10+ (`ASM-003`). Primary player types: **explorer** (mystery/story) + **relaxer** (tactile merge), secondary **collector/curator** (shop and Journal restoration).
- **Player Needs Profile:** top needs served — **curiosity** (what story is in this object?), **competence** (fair, legible merge and recipe mastery), **relatedness/ownership** (helping people and watching the shop become a museum). Intentionally not targeted: social comparison, leaderboards, competition, urgency/FOMO, spending-driven status, grind.
- **Why this player chooses it:** a short-session merge game that respects their time and intelligence, where each completed object closes a small emotional story and visibly improves the shop.
- **Thank You Test sentence:** "I am glad I played: the merging felt good, the stories stayed with me, and nothing pressured me to spend or hurry."
- **Age / safety considerations:** no violence, horror, profanity, gambling imagery, romance beyond family/platonic warmth, or user-generated content. Grief and family separation are handled gently in past tense; the ending is hopeful and reunites Elliot with Elias. Not child-directed; no ads, IAP, accounts, chat, external links or data collection. Target ESRB E / PEGI 3 (`ASM-019`, verify at submission).
- **Accessibility needs:** colour never the only signal; ≥4.5:1 normal text / ≥3:1 large text and essential UI; colour-blind-safe palette (protanopia/deuteranopia/tritanopia); 150% text scale; 48×48 dp targets; keyboard/focus play; screen-reader labels; high-contrast mode; reduced-motion mode; complete sound-off play; captions for story beats; flash ≤3/s; haptics toggle. Rules owned by `accessibility-localization.md`.
- **Team / skills (ASM-014):** 1 game/product designer, 1 Unity developer, 1–2 2D illustrators/UI artists, contract audio designer, part-time QA/playtest coordinator, producer/business owner. Budget assumptions in `release-legal.md` §2.
- **Time / budget constraints (ASM-014):** 14–18 weeks to content-complete; 2-day prototype in week 1; vertical slice by week 5; content lock by week 13; beta and launch prep weeks 14–18. USD 48k–68k internal-equivalent budget (ASM, verify with actual contractors).
- **Technical constraints:** Unity 6 LTS (6000.3 LTS, exact patch verified at project start), URP 2D Renderer, UGUI + TextMeshPro, Input System 1.x, local JSON save only, no online services, no runtime 3D meshes. 1080×1920 portrait reference, 9:16 to 9:21 mobile; desktop 9:16 centered stage with letterbox backgrounds.
- **Reuse opportunities:** org repositories `WaterWheelSite/unity-publishing-pipeline` (`CONFIGURE` for builds/release) and `WaterWheelSite/game-dev-unity-skills` (`REUSE` as reference); prior WaterWheelSite game packages provide document/validator patterns only. No reusable runtime code, Unity project, art or audio library was found in the new repository or the organization game repositories (`FACT-PROJECT`, `reuse-register.csv`). All runtime components and assets are `NEW`.

## Experience Hypothesis (falsifiable)

> "For cozy-puzzle and story players aged 10+, **Antique Shop Merge — The Shop of Forgotten Things** delivers the feeling of mending a forgotten object and helping its story find its way home, through a deterministic two-lane Merge & Mend board with a visible restoration and two-line memory for every antique, and succeeds if, in a moderated 5-player prototype playtest with target players, at least 4 of 5 understand the goal of each of the first two orders unaided, at least 4 of 5 can explain unprompted why matching pieces merge and what the Keepsake Thread is for after playing `ANT-11`, at least 4 of 5 say they want to restore the next antique, median enjoyment is at least 4/5, median perceived fairness is at least 4/5, and there are zero crashes or P0 blockers."

**One thing that must be fun:** the tactile, legible Merge & Mend "click" — two fragments become a recognizable component, the two components become a whole antique, and the story immediately pays off the effort. If the merging itself is not satisfying, no amount of story rescues the game.

**Largest design risk:** Merge & Mend becomes repetitive tapping rather than meaningful restoration; the story becomes a text tax between boards (`RSK-001`, `RSK-002`). Mitigation: only 20 curated antiques, each order 8–20 essential taps and 4–8 minutes; every order changes the recipe twist or board context; memory beats are two lines, skippable and replayable; hints are unlimited and free; no grind.

**Largest technical risk:** the board/drawer/recipe state machine or hint solver produces a soft lock or invalid hint when multiple orders, Keepsake Threads and legacy sub-antiques share one 7×9 board (`RSK-004`, `RSK-005`). Mitigation: pure-C# domain model, solved canonical plans for all 20 antiques, replay/hint validator, property-based reachability tests, deterministic no-physics rules.

**Smallest prototype:** a 2-day greybox Unity build covering the full loop with 3 orders — `ANT-01` (standard), `ANT-03` (standard with different art/recipe), and `ANT-11` (linked with Keepsake Thread) — on the 7×9 board with up to 2 active drawers, hint, undo, set aside, memory reveal, Journal stub, Settings and save/resume. No final art/audio; `TEMP-ASSET` placeholders. Test with 5 target players using the Gate 4 pass test in `test-notes.md` §5.

## Risks and unknowns

- **Assumptions (`ASM`):** 21 active assumptions in `registers/assumptions.md` (preset, platform, audience, premium model, content counts, board/drawer numbers, economy values, performance budgets, art/audio scope, prototype protocol, store price/rating).
- **Open questions (`OQ`):** 10 in `registers/open-questions.md`; `OQ-001` (prototype result) blocks Gate 4; `OQ-003..007` block release.
- **Key risks:** see `registers/risk-register.md` (`RSK-001`..`RSK-015`).

## Smallest prototype (Gate 4)

- **Scope:** 3 greybox orders (`ANT-01`, `ANT-03`, `ANT-11`) + full core flow (main menu → order card → board → drawer → merges → thread → restore → memory → Journal → next order / set aside → pause → settings → save/resume). `TEMP-ASSET` blocks named in `test-notes.md` §5. No final content beyond these three orders.
- **Success criteria (Gate 4 pass test, owned by `references/quality-gates-and-validation.md`):** ≥4/5 understand goal unaided; ≥4/5 want to restore the next antique; median enjoyment ≥4/5; median perceived fairness ≥4/5; zero crashes/P0 blockers; plus comprehension check for the Keepsake Thread (≥4/5 can explain it).
- **Test method:** 5 target players (cozy-puzzle/story players, at least one low-skill and one accessibility tester), moderated think-aloud, 30–40 minute session, consent recorded, notes stored without personal data, tasks and measures in `test-notes.md` §5. No prototype has been built or run yet: Gate 4 is **`HOLD — awaiting prototype test results`** (`OQ-001`).
