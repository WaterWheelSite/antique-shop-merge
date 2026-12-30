# Release, Legal and Production — Antique Shop Merge — The Shop of Forgotten Things

Owner module: `modules/release-and-legal.md` (Standard preset → checklist-level outputs). Platform rules live in `registers/policy-register.md` (`POL-001`..`POL-012`), risks in `registers/risk-register.md` (`RSK-001`..`RSK-015`), open questions in `registers/open-questions.md`, decisions in `registers/decision-log.md`. All policy limits and durations are `ASM`/unverified until checked at build/submission. No legal, trademark, age-rating or store review has been completed.

## 1. Policy register summary

Full table: `registers/policy-register.md` — 12 rows covering Google Play target API/store listing/data safety/families, Apple App Store review/screenshots/age rating/privacy, Steam/storefront assets (desktop storefront choice `OQ-004`), ESRB/PEGI/IARC rating, privacy law references (GDPR/CCPA/COPPA) and accessibility (WCAG 2.2). Each row records platform, rule, source URL, date checked (**2026-12-30**), conservative value, owner and next review date (**2027-03-30 or submission day, whichever first**). **Verify current platform policy before every submission**; if a limit is uncertain, use the conservative value and update the policy row and `DEC`.

## 2. Production plan and scope (Standard preset)

### 2.1 MVP scope

- 4 chapters × 5 antiques = **20 orders** (`ANT-01`..`ANT-20`), data-driven `antiques.json`
- **30 story beats** (`STB-001`..`STB-030`), 20 memory pages, 4 chapter openings/closings, final choice + epilogue
- **21 screens/overlays**, 7×9 board, deterministic drawers (10/11/22 charges), Thread + Legacy Assembly, Hint/Undo/Set Aside/Restart, tutorial TUT-001..014
- **12 cosmetic upgrades** (`UPG-01`..`UPG-12`) using Patina; full Patina ledger and save system
- 4 rooms in the Atrium; final choice (window/workbench) and post-game replay
- Accessibility: 150% text, high contrast, colour-blind palettes, reduced motion, sound-off complete, keyboard/focus, screen-reader labels, haptics toggle
- English launch; Android (portrait) + iOS + Windows + macOS; premium one-off (USD 9.99 target, `ASM-020`); no ads, IAP, analytics, notifications, accounts or network

### 2.2 Cut list (out of MVP; do not build without a new `DEC`)

| Cut item | Reason | Re-entry condition |
|---|---|---|
| Daily puzzle, streaks, notifications, events | Retention module N/A; premium cozy story; no pressure | New `DEC` + retention/ethics design |
| Ads, IAP, paid hints, energy, boosters, battle pass | Premium one-off (DEC-005); ethics rules 1–5 | New business-model `DEC` + ethics/policy review |
| Cloud save, accounts, leaderboards, achievements | Offline local-only; no data collection; no social need | New `DEC` + privacy/security design |
| Extra languages, voice-over, animated cutscenes | English-only Standard launch; budget; two-line story cards | Post-launch evidence + localization budget (OQ-010) |
| Gamepad, web/WebGL build, landscape mode | Portrait touch/mouse/keyboard launch; no web target | New platform `DEC` + policy/budget review |
| Chapter/level editor, sandbox, endless mode | Small-team scope; 20 handcrafted orders only | Post-launch backlog decision |
| 3D meshes, physics, battle/combat, multiplayer | Not the game; 2.5D look on 2D plane; single-player offline | Not planned |
| Store-specific pre-order/bundle/DLC | No store submission yet; price/desktop storefront open (OQ-003/004/009) | Store strategy decision |

### 2.3 Post-launch backlog (updates 1–3; not committed live ops)

`Monetization and Retention` are NOT APPLICABLE; this is a patch/backlog plan, not a live-operations calendar. Every item requires evidence, a new `DEC`, and full test/ethics review before build.

| Update | Window (ASM) | Candidate content | Go / no-go rule |
|---|---|---|---|
| Update 1 — Care patch | Weeks 5–8 after launch | P0/P1 hotfixes, crash/save fixes, accessibility refinements, QoL from reviews (e.g., keyboard shortcut help, text-size tuning), localization readiness fixes | Only if defect/review evidence shows a need; passes regression + smoke + save compatibility; no new paid features |
| Update 2 — Storefront/localization | Weeks 9–12 | Add 2–3 launch languages (e.g., Spanish, French, German) if sales/accessibility evidence supports; localize store metadata and strings with in-context QA | Go if translation budget approved and pseudo-loc/layout tests pass in all languages; no machine-only release |
| Update 3 — Optional story pack | After 90-day review | 3–5 bonus antiques + 1 bonus room as an optional paid expansion or free update, only if player demand and team capacity are evidenced | Requires new content data, art/audio prompts, 10+ new tests, ethics review, pricing/store decision; never modifies or gates the 20-story ending |

### 2.4 Definition of done

- **Feature:** requirement ID + acceptance criterion exist; domain logic tested EditMode; PlayMode flow works; accessibility/sound-off/reduced-motion variants; save/reload; no P0/P1; code reviewed; traceability row links REQ → system → test.
- **Order/antique:** data in `antiques.json` passes `verify_antiques.py`; human-played at 100% and 150%, sound-off, reduced motion, two/three drawers; hint valid; two-line memory matches `narrative.md`; item assets reviewed; target time recorded; TC-CNT/DAT update.
- **Screen:** ID, layout/zones, elements with asset IDs, states, actions, back behaviour, edge cases, animations/sounds, accessibility labels/focus; captured at 7 viewports/100% and 150%; keyboard + screen-reader pass; no dead end.
- **Asset:** in `data/asset-register.csv` with contract fields; prompt row in `asset-engine.md`; produced at exact spec; 2.5D/palette/outline/readability review; imported in real scene; no TEMP-ASSET; licence recorded.
- **Build:** compiles all 4 platforms; all P0/P1 smoke cases pass; data validators pass; no debug/cheat in release; size/perf budgets within table; save/migration tested; checksums + tag recorded; policy/ethics checks updated.

### 2.5 Roles and responsibilities (RACI-style; small team)

| Role | Deliverables | Approval authority |
|---|---|---|
| Product owner / game designer (A) | Brief, GDD, levels, narrative, economy, UI copy, test scripts, DEC/OQ | Scope, design baseline, content, pricing proposal |
| Unity developer (R) | Architecture, domain/application/infrastructure, UI, save, builds, CI | Technical design, code quality, release build |
| 2D illustrator / UI artist (R) | 256 visual outputs, 8 sheets, 2.5D look review, store art | Visual quality and asset acceptance |
| Audio designer (contract) (R) | 72 SFX outputs, 14 music tracks/layers, mix/loudness | Audio quality and mixer acceptance |
| QA / playtest coordinator (R) | 93 test cases, data validators, device matrix, Round 1/Round 2 notes | Defect severity, Gate 4/Gate 6 test evidence |
| Producer / business owner (A) | Schedule, budget, store accounts, policy register, store submissions, support | Budget, launch/rollback, store/price decisions |
| Legal / privacy reviewer (C/A) | Privacy page, terms, age-rating questionnaire, licence/IP review | Legal/privacy sign-off, trademark clearance |

### 2.6 Milestones (all durations `ASM-014`; no build exists, so all future milestones are HOLD)

| Milestone | Target window | Deliverable | Exit criteria | Dependencies |
|---|---|---|---|---|
| M0 — Prototype | Week 1 (2-day build + 2–3 days test) | Greybox 3 orders, 5-player Round 1 | Gate 4 PASS or fix/retest; no P0; evidence logged | Unity project bootstrap, 5 participants, consent |
| M1 — Design baseline sign-off | Week 1 | This package + approved decisions | All ACTIVE deliverables written; assumptions/OQs reviewed; scope frozen | Owner review of `ASM`/OQ |
| M2 — Vertical slice | Weeks 2–5 | CH-01 + CH-02 playable with representative final art/audio + save/UI/a11y | 3 orders complete end-to-end, save/reload, no P0/P1, performance near budget, Round 2 protocol ready | M0 pass, asset pipeline, first audio batch |
| M3 — Content production | Weeks 5–13 | All 20 orders, 30 beats, 12 upgrades, 4 rooms, final choice/epilogue; all 256 visuals, 8 sheets, 72 SFX, 14 music | 20/20 validator + human play; all assets reviewed/replaced TEMP; all screens at 150%; 0 open P0/P1 | M2, complete asset batch, contract audio, writing |
| M4 — Feature complete / Beta | Weeks 14–15 | All 93 tests executed; Round 2 complete; store assets; privacy/licences/IP draft | No open P0/P1; Gate 4 PASS; Round 2 thresholds met or fixed; 30-min soak on device matrix | M3, QA devices, store accounts |
| M5 — Soft launch | Weeks 16–17 (2–4 week window) | Android soft launch in 1–2 English markets | Crash-free ≥99.5%, tutorial completion ≥80%, rating ≥4.2 (ASM gates), no P0 | M4, store approval, support ready |
| M6 — Launch | Week 18 (target; `ASM`) | All platforms + store metadata localized English | All gates green; policy re-verified; sign-off recorded; rollback artifacts ready | M5 decision Proceed, store approvals |
| M7 — Post-launch 90 days | Weeks 1–12 after launch | Hotfixes, tuning, care patches, optional backlog | No open P0/P1; review cadence met; decisions documented | Launch, support channel |

### 2.7 Work breakdown and budget assumptions (`ASM`, verify with actual vendors)

- **Work streams:** design/content (writing 30 beats, data authoring, balancing); art/UI (256 visual outputs, sheets, store art); audio (72 SFX, 14 music, mix); engineering (domain/board/UI/save/tutorial/accessibility/builds); QA (validators, 93 tests, device matrix, playtests); release (store, policy, privacy, licences, support); marketing (store copy, 6 screenshots, 20 s video, press kit).
- **People time (`ASM`):** designer 14–18 weeks; Unity developer 14–18 weeks; illustrator/UI 8–12 weeks; contract audio 3–5 weeks equivalent; QA 4–6 weeks part-time; producer 2–3 weeks part-time; legal/privacy review 1 week.
- **Budget ranges (`ASM`, USD; internal-equivalent + out-of-pocket):** people time 40k–56k; audio contract 4k–7k; QA devices/test accounts 1.5k–3k; tools/infra (GitHub, LFS, cloud build runner, Python tooling) 0–600; store fees (Google Play one-time, Apple annual, desktop storefront if used) 0.2k–0.5k; legal/privacy/trademark search 1k–3k; contingency 15% (≈7k–10k). **Total ≈54k–80k USD** (`ASM`; depends on internal vs contract rates and whether a desktop storefront fee applies). No user-acquisition ad spend is planned for premium launch; any paid marketing is a separate business decision.
- **Build-start gate:** design baseline signed off (`DEC`), P0/P1 design gaps closed, assumptions/OQs reviewed, prototype pass criteria agreed. Any scope change after baseline goes to the Decision Log and re-runs affected requirements/tests/ethics. Gate 4 result is currently HOLD, so M2+ are not authorized until Round 1 evidence exists.
- **Risk register:** 15 active risks in `registers/risk-register.md` (core loop repetitive, story interrupts, board clutter, hint bug, soft lock, save loss, economy, low-end perf, 2.5D art consistency, asset volume, accessibility, policy/store, schedule, IP similarity, text expansion). Top 5 reviewed weekly by producer/designer/dev during M2–M5.
- **Documentation handoff / change control:** this package in `.docs/gameplan/` is the design baseline; IDs are stable; changes require editing the owning file, updating every occurrence, re-running validators and logging `DEC`. No silent rule duplication.
- **Sign-off table (pending):**

| Role | Name | Decision | Date | Exceptions with owner |
|---|---|---|---|---|
| Product owner / designer | Prepared by design agent for owner review | Pending | — | Assumptions `ASM-001..021`, OQs open |
| Unity developer | Not assigned | Pending | — | Technical plan HOLD until build |
| Art lead | Not assigned | Pending | — | Assets not produced |
| Audio lead | Not assigned | Pending | — | Audio not produced/mixed |
| QA lead | Not assigned | Pending | — | Build tests/playtests HOLD |
| Legal / privacy reviewer | Not assigned | Pending | — | Policy/trademark/rating review pending |

## 3. Store and launch assets (Standard checklist)

### 3.1 Platform checklist

| Platform | App icon | Feature/cover image | Screenshots | Video | Short/long description | Keywords/category | Age rating | Submission notes |
|---|---|---|---|---|---|---|---|---|
| Google Play | 512×512 PNG (`AST-UI-030-ICON-APP`), verify current (`POL-003`) | 1024×500 PNG/JPG (`AST-STORE-001`), verify | 2–8 phone screenshots, 16:9 or 9:16 portrait, 1080×1920 master (`AST-SHOT-001..006`), verify count/dimensions | Optional preview video; plan 20 s (`AST-VIDEO-001`), verify | Short ≤80 chars; full long description; What's New | Puzzle / Casual; 12–15 keywords, no competitor names | IARC questionnaire → target ESRB E / PEGI 3 (`ASM-019`, verify) | AAB, target API current, data safety "No data collected", privacy URL required, content rating, families not targeted; verify current (`POL-002/003/004`) |
| Apple App Store | 1024×1024 PNG (`AST-UI-030-ICON-APP`) | No separate feature graphic; app preview/promotional art (`AST-STORE-002/003`) | 6.7"/6.9" iPhone screenshots required (e.g., 1290×2796/1320×2868), optional iPad; verify current (`POL-005`) | Optional 15–30 s app preview (1920×1080 or 1080×1920), our 20 s plan | Subtitle ≤30 chars, promotional text ≤170, description ≤4000, What's New | Games / Puzzle; keywords field ≤100 chars | Apple age rating questionnaire → target 4+ (`ASM-019`, verify) | App Privacy "Data Not Collected", privacy URL, export compliance (no encryption beyond OS), Kids Category not targeted; verify current (`POL-005/006`) |
| Windows/macOS desktop storefront (OQ-004/009) | Icon/capsule per storefront (app icon exists; storefront capsule art to be derived) | Capsule/cover images per storefront (`POL-008`; Steam capsule sizes verify current) | 5–8 landscape screenshots 1920×1080 (`AST-SHOT-001..006` re-composed) | 20 s trailer | Short/long description, features, What's New | Casual / Indie / Puzzle | ESRB/PEGI or storefront questionnaire (target E/PEGI 3, verify) | Storefront choice open; Steam app fee/coming-soon rules verify (`POL-008`); notarization/signing for macOS; build ≤250 MB |

**Policy reminder:** every numeric asset limit above is **verify current platform policy** in `registers/policy-register.md` before submission; no limit is claimed as verified today beyond the recorded reference date.

### 3.2 Store copy (English launch; honest, no guaranteed claims)

- **Title / subtitle:** *Antique Shop Merge — The Shop of Forgotten Things*; short subtitle: "A cozy story of mending and memory."
- **Short description (≤80 chars):** "Mend forgotten antiques, hear their stories, and restore a dusty shop." (74 chars)
- **Long description:** "Elliot inherits a dusty antique shop from his grandfather, a famous collector who vanished twelve years ago. The objects inside look worthless — until he mends one and hears the story it kept. Merge broken fragments into finished antiques, join the two halves (sometimes with a Keepsake Thread), and watch each restored piece reveal a memory from someone's unfinished life. Across four rooms of the shop, restore 20 original antiques and help their stories find their way home. Every order is untimed and can be completed at your own pace, with free hints and undo. As the shelves fill, the shop grows from a shuttered front room into a museum of memories — and one last clock holds the truth about Elliot's own family. A gentle, hand-painted story about listening, mending, and the things worth keeping. Single-player, offline, one-time purchase. No ads, no in-app purchases, no energy timers." (≈160 words)
- **Feature bullets:** (1) 20 handcrafted antiques, each with a two-line memory and a visible shelf; (2) Merge & Mend: build two halves and join them — no fail states, timers or energy; (3) Keepsake Thread and Legacy Assembly twists for linked orders; (4) A shop that changes room by room, with 12 cosmetic restorations to place; (5) A 30-beat family mystery with a binary final display choice and a warm epilogue; (6) Accessible by design: 150% text, colour-blind palettes, reduced motion, sound-off play, keyboard support; (7) Premium and offline: no ads, no IAP, no data collection.
- **What's New template:** "First release — 20 antiques across four shop rooms, 30 story beats, full accessibility options, and the Voss family finale. Bug fixes: <list>."
- **Keywords (≤15; no competitor names):** antique, merge puzzle, cozy game, story game, restoration, organization, relaxing, offline, premium, mystery, family, museum, handmade, no ads, narrative.
- **Category:** Puzzle / Casual / Indie; **differentiation:** story-first curated restoration (20 objects, each with a written memory and a visible room) rather than endless generator/energy merge; no ads/IAP/energy; tactile 2.5D cozy art.
- **What's New / changelog and localized metadata:** English only at launch; if languages are added (Update 2), store metadata is localized by a human translator and checked against the same honesty/tone rules.
- **Trademark/similarity summary:** no trademark search has been performed. Names "Antique Shop Merge", "The Shop of Forgotten Things", "Voss & Ember" and character names require clearance before submission (`OQ-006`); visual/mechanical similarity review is pending. No existing game assets, names, plots or music are intentionally copied.

### 3.3 Screenshot plan (6 real-build screenshots; portrait masters 1080×1920, store-specific sizes derived)

| # | Asset ID | Screen/capture | Caption overlay | Feature proved | Crop / notes |
|---|---|---|---|---|---|
| 1 | `AST-SHOT-001` | Restored Front Room with first shelves + menu | "Some treasures are valuable because someone still remembers them." | Cozy shop, restoration progress | Real menu/Atrium capture; no fake UI |
| 2 | `AST-SHOT-002` | `ANT-01` merge board with drawer, tray, hint/undo | "Merge broken pieces into finished antiques." | Core Merge & Mend board and feedback | Real gameplay at 1080×1920; show clean UI, no debug |
| 3 | `AST-SHOT-003` | Memory reveal for `ANT-03` with two lines | "Every restored antique remembers someone." | Story payoff/memory card | Real memory overlay; text legible |
| 4 | `AST-SHOT-004` | `ANT-11` linked order with Keepsake Thread on board | "Join the halves with a Keepsake Thread." | Recipe twist | Real gameplay; hollow socket visible |
| 5 | `AST-SHOT-005` | Journal with 20 pages / several restored | "A museum of twenty stories." | Collection/ownership | Real Journal; show mixed locked/unlocked early or full late |
| 6 | `AST-SHOT-006` | Atrium with Regulator placed and an upgrade | "Bring the forgotten shop home." | Final world change/finale | Real Atrium; no fake ending claim beyond game |

Screenshots use real gameplay only; captions and device frames are added from real captures, never synthetic gameplay. English captions launch; localized captions only if metadata is localized.

### 3.4 Preview video storyboard (20 s; 15–30 s allowed; hook in first 3 s)

| Time | Visual (real gameplay/generated art) | On-screen text | Audio / music | Purpose |
|---|---|---|---|---|
| 0–3 s | Rainy shop bell, dusty Front Room, empty shelf, a hand flips the ledger open | "The shop was never full of junk." | Rain + `MUS-001` opening, `SFX-UI-003` | Hook/mystery |
| 3–7 s | Board: fragments merge into `Mantel Clock Case` and `Clock Movement`, A3+B3 peaks | "It was full of unfinished stories." | `SFX-BRD-004/005/006`, music builds to `MUS-010` | Show core merge fun |
| 7–11 s | Restoration tableau, memory card two lines, Shelves/Journal update | "Mend an antique. Hear the story it kept." | `SFX-ORD-001`, quiet dip, `SFX-ORD-002` | Story payoff |
| 11–15 s | `ANT-11` thread attaches, Listening Room doors open, two-drawer board | "Join the pieces. Restore the memories." | `SFX-BRD-007`, music lift | Novelty/variety |
| 15–18 s | Atrium with shelves filling, Regulator clock at 4:00, 12 cosmetic upgrades | "20 antiques. Four rooms. One family secret." | `MUS-010` resolve, clock chime | Scope/spectacle |
| 18–20 s | Game logo, icon, price/premium line "No ads. No in-app purchases. Play offline." | "Antique Shop Merge — The Shop of Forgotten Things" | Music tail / soft chime | Clear CTA and honest model |

### 3.5 Store asset list

| File (planned) | Source asset ID | Dimensions / format | Locale variants | Owner | Limit check |
|---|---|---|---|---|---|
| `icon_512.png` | `AST-UI-030-ICON-APP` | 512×512 PNG | none | Artist | Verify current store icon specs (`POL-003/005`) |
| `feature_google_1024x500.png` | `AST-STORE-001` | 1024×500 PNG | none (text-free) | Artist | Verify Google Play feature graphic limit (`POL-003`) |
| `keyart_1920x1080.png` | `AST-STORE-002` | 1920×1080 PNG | none | Artist | Desktop/store art; verify per storefront (`POL-008`) |
| `press_1200x630.png` | `AST-STORE-003` | 1200×630 PNG | none | Artist | Press/website |
| `trailer_thumb_1280x720.png` | `AST-STORE-004` | 1280×720 PNG | none | Artist | Video thumbnail |
| `screenshot_01..06.png` | `AST-SHOT-001..006` | 1080×1920 masters; export store-specific sizes | English captions; localize only if metadata localized | QA/artist | Real build only; verify count/orientation (`POL-003/005/008`) |
| `preview_20s.mp4` | `AST-VIDEO-001` + `MUS-010` | 1920×1080/1080×1920, 20 s, H.264/AAC | English captions | Producer | Verify duration/size limits (`POL-003/005/008`) |
| Store copy sheet | `release-legal.md` §3.2 | Short/long/What's New/keywords | English only | Designer/producer | Honest claims; no guaranteed metrics |

## 4. Soft launch, launch checklist and 90-day plan (Standard checklist)

### 4.1 Soft launch (Android, 1–2 English markets, 2–4 weeks; `ASM` gates, verify with real evidence)

- **Window/markets:** 2–4 weeks (stop early only at 4 weeks or ≥300 first-order completions, whichever is later; `ASM`) in Canada/Australia/New Zealand or similar English market; no paid UA needed for a premium soft launch; recruit 50–100 players via community/store listing if possible.
- **Metrics (health signals, not targets to maximise):** tutorial completion, first-order completion, order funnel completion (1/5/10/20), session length, crash-free sessions, store rating, refund rate, review sentiment, accessibility feedback, time per order vs `ASM`.
- **Decision gates (`ASM`):** **Proceed** if crash-free ≥99.5%, tutorial completion ≥80%, first-order completion ≥85%, store rating ≥4.2 (≥20 ratings), refund rate <3%, no P0/P1; **Tune** if any metric is 10–20% below gate with no P0/P1 (fix onboarding/timing/pricing message and re-check in 1–2 weeks); **Fix** if crash-free <99% or any P0/P1; **Stop/redesign** if positive sentiment <60% or concept comprehension fails in reviews/playtests. Decisions recorded in the Decision Log with evidence.
- **Support readiness:** store listing support contact/FAQ, review response owner, rollback artifact ready.
- **Exit criteria:** gate decision documented, defects triaged, launch checklist complete, policy re-verified.

### 4.2 Launch / update checklist

- [ ] All store assets (icon, feature/key art, 6 screenshots, 20 s video) in every launch format; sizes/limits verified in `POL` rows; real gameplay only.
- [ ] Store copy, What's New, keywords, category, price (USD 9.99 `ASM-020`, OQ-003) accurate and free of guaranteed retention/revenue claims.
- [ ] Privacy policy URL live, terms/EULA if required, data safety/App Privacy answers "No data collected", age-rating questionnaires complete (target ESRB E / PEGI 3, `ASM-019`), consent/ads/IAP disclosures state "none".
- [ ] Licences proven (LIC-001..LIC-012), trademark/IP clearance complete (OQ-006), credits/version visible in game.
- [ ] Soft-launch gates met or exceptions owner-approved; all P0/P1 closed; ethics audit all PASS; traceability complete; smoke 12 cases pass.
- [ ] Build artifacts signed/checksummed/tagged; rollback artifacts and support/incident process ready; staged rollout configured.
- [ ] Post-launch review cadence owner assigned; review responses within 3 business days (`ASM`); crash/rating monitoring set up.

### 4.3 90-day post-launch plan and rollback/kill switches

| Window | Activity | Rollback / kill switch | Review evidence |
|---|---|---|---|
| Weeks 1–2 | Monitor crash-free, ratings, refunds, P0/P1 reports; hotfix only high-severity issues | Halt staged rollout; re-publish previous artifact; no remote services to disable | Daily crash/rating summary; hotfix log |
| Weeks 3–4 | Tune order timings/hint clarity/onboarding if evidence shows confusion; never add pressure or paid help | Previous content/data package kept; save-compatible patch; revert if metrics worsen | Before/after funnel and review sentiment |
| Weeks 5–8 | Update 1 care patch (fixes, accessibility/QoL); decide localization based on demand | Revert to prior version; feature flags local build-time only | Defect trend, review themes, accessibility feedback |
| Weeks 9–12 | Update 2 localization or optional story pack only if approved by evidence/budget; post-90-day review | Revert store metadata/content update; keep old save migration path | Sales, sentiment, completion, accessibility; Go/No-Go for Update 3 |
| Ongoing | Reply to reviews within 3 business days (`ASM`); no fake urgency/guilt/paid-only progress; no events or gambling-style additions | — | Monthly review summary to product owner |

**Kill-switch note:** no live services, remote config or events exist; the effective kill switch is **stop rollout / revert release**. If a severe save or store issue is found, halt staged rollout, publish a fixed patch or previous artifact, and post a store note/support FAQ. Incident log records date, detection, impact, action, owner.

## 5. Legal, privacy and compliance

### 5.1 Ethics summary

Ethics Audit: `ethics-audit.md` — **36 rows, all PASS at design level, 0 open FIX** (build/copy re-audit remains HOLD until build). Hard rules 1–15 are satisfied by design: no paid randomness, no gambling look-alikes, no fake urgency, no pay-to-win, no paywalled completion, no guilt/shame, no punishment for absence, clear session stopping points, truthful near-miss (none exist), no purchase prompts during play/tutorial/failure, no ads, children protected, accessibility mandatory, consent N/A (no collection), no guaranteed claims. Compliance sign-off owner: product owner + legal/privacy reviewer (pending, §2.8). Re-run audit on any feature/screen/copy/price/economy change.

### 5.2 Age rating and content descriptors

- **Target audience:** general 10+ family-friendly; **not child-directed** for privacy regimes (no data collection, ads, IAP, accounts, chat, social features or external links, so COPPA/GDPR-K triggers are minimal; verify with counsel/`POL-012`).
- **Target ratings:** ESRB **E (Everyone)** and PEGI **3** (`ASM-019`; verify via actual questionnaires). Content notes: no violence, blood, gore, sexual content, nudity, profanity, drug/alcohol references, gambling, or scary imagery; mild themes: family separation, a grandfather's long absence, a grandmother remembered in past tense, a hopeful reunion.
- **Questionnaire prep:** disclose no interactive elements (no user interaction beyond local play, no purchases, no UGC, no location sharing, no personal info sharing, no unrestricted internet); music/SFX only, no voice; no ads; purchase price only. Submit IARC (Google Play) and Apple age-rating questionnaire; adjust target if either board differs. Store descriptors must match actual build.

### 5.3 Privacy policy and data inventory

| Data item | Purpose | Required? | Legal basis | Collected from | Shared with | Retention | Deletion method | Consent category | Child rule |
|---|---|---|---|---|---|---|---|---|---|
| Local save file (`save.json`/`save.bak`: progress, settings, Patina, Journal, tutorial flags, final choice) | Resume the player's single-player game on this device | Required for saving; never leaves device | Not transmitted; local app data (GDPR/CCPA personal-data sale/share: none) | Player's own device/app | **None** — no server, no third party | Until player deletes the app, resets progress, or OS clears app data | In-game New Game > Reset all progress with two confirmations, or uninstall app | None (no collection/transmission) | No PII; same local save; no behavioural advertising |
| Store purchase record | Processing the one-time purchase/refund | Purchase handled solely by storefront | Contract with storefront, not developer | Storefront account, not game | Storefront only | Per storefront policy | Per storefront account/store controls | None in game | Purchases by store account holder; no in-game purchase UI |
| Crash logs, analytics, ads ID, account, contacts, location, photos, microphone, camera | **Not collected** | N/A | N/A | None | None | None | N/A | None | No data collection |
| Support emails (if player contacts support) | Reply to player | Optional, player-initiated | Consent/legitimate interest | Player's email content | Support provider only | 12 months or as required, `ASM` verify legal | Email request | None in game | If minor, guardian handles; do not request child data |

- **Privacy policy outline (to publish at a real support URL before submission; `OQ-009`):** what the game is; **no data collected/transmitted**; local save details and how to delete; storefront purchase handled by store; no ads/analytics/third-party SDKs; children's privacy; changes to policy; contact. The in-game `SCR-PRIVACY-01` matches this outline.
- **Consent flow:** `N/A — no collection, ads or analytics; no consent popup required.` If any collection is ever added, rejection must be as easy as acceptance and not block play (`references/ethics.md` rule 14) and this file must be updated.
- **Regional:** GDPR (EU/UK), CCPA/CPRA (California), COPPA (US children) reviewed at checklist level; because no personal data is collected/transmitted by the game, obligations are limited to accurate disclosure and local save handling; **verify with qualified counsel before launch** (`POL-011`). No sale/share of personal information; no targeted advertising.
- **Data minimization:** no location, contacts, microphone, camera, photos, health, biometrics, advertising ID or device fingerprint; no permissions requested on Android beyond platform defaults (no INTERNET permission in release manifest; `TC-PLT-004`).
- **Retention/deletion:** save until app uninstall/reset; quarantined corrupt save files kept at most 2 locally, removed by uninstall/reset; support emails per table.
- **Incident process:** detect (review/QA/security report) → contain (halt rollout, publish fixed patch/previous artifact; no remote kill switch exists) → assess (data/purchase/legal impact; none expected with no collection) → notify owner/store/players if required → fix + test + document in incident log → update policy/ethics audit.

### 5.4 Ad and IAP disclosures

- **No ads, no in-app purchases, no subscriptions, no loot boxes, no paid randomness, no energy/timers.** Store listings state "No ads · No in-app purchases · Offline single-player · One-time purchase". There is no rewarded-ad continue, no paid hint, no purchase prompt, no restore-purchase flow. Prices are controlled by the storefront; refunds/support follow storefront policy and support contact. Disclosures match the build at submission; if the business model changes, a new `DEC`, ethics audit, policy review and disclosure update are mandatory before release.

### 5.5 Licence register

| Asset / Package ID | Name | Author / source | Type (font/audio/code/art/tool) | Licence | Commercial use? | Attribution? | Modification? | Proof / link | Verification date |
|---|---|---|---|---|---|---|---|---|---|
| `LIC-001` | Fraunces (variable font) | Undercase Type / Google Fonts (source: fonts.google.com/specimen/Fraunces) | Font | SIL Open Font License 1.1 (verify file at download) | Yes (OFL) | OFL notice/credits | Allowed under OFL (reserved name rules apply) | OFL.txt kept beside font; credits screen lists font | Verify at download (OQ-007) |
| `LIC-002` | Atkinson Hyperlegible | Braille Institute / Google Fonts (source: fonts.google.com/specimen/Atkinson+Hyperlegible) | Font | SIL Open Font License 1.1 (verify file at download) | Yes (OFL) | OFL notice/credits | Allowed under OFL | OFL.txt kept; credits screen | Verify at download (OQ-007) |
| `LIC-003` | Original game art, story, UI, SFX and music (`AST-*`, `STB-*`, `SFX-*`, `MUS-*`) | Project-owned; generated/commissioned for this project (contractors assign rights in writing) | Art/audio/story | Project-owned; no third-party IP; AI-generated content disclosed per store policy (verify `POL-013` note in policy register) | Yes | No third-party attribution required beyond credits | Project-owned | Contractor assignments, generation logs/prompts retained; `asset-engine.md` | On production; before release |
| `LIC-004` | Unity 6000.3 LTS editor/runtime | Unity Technologies | Engine/tool | Unity licence terms (Personal/Pro eligibility depends on revenue/funding; verify current terms) | Yes per Unity terms | Per Unity terms | Per Unity terms | Unity licence record kept by owner | At project start (`POL-001`) |
| `LIC-005` | Universal Render Pipeline (URP 17.x) | Unity Technologies | Code/package | Unity Companion License / Unity package terms | Yes with Unity | No | Allowed per terms | Package manifest + Unity licence | At project start |
| `LIC-006` | Input System 1.x | Unity Technologies | Code/package | Unity Companion License | Yes with Unity | No | Per terms | Package manifest | At project start |
| `LIC-007` | TextMeshPro / UGUI | Unity Technologies | Code/package | Unity Companion License | Yes with Unity | No | Per terms | Package manifest | At project start |
| `LIC-008` | Addressables 2.x (if used) | Unity Technologies | Code/package | Unity Companion License | Yes with Unity | No | Per terms | Package manifest | At project start |
| `LIC-009` | Unity Test Framework 1.4.x | Unity Technologies | Test code/package | Unity Companion License | Yes with Unity | No | Per terms | Package manifest | At project start |
| `LIC-010` | Git, Git LFS, GitHub | Open Source / GitHub | Tool (not shipped) | GPL/MIT/GitHub terms | N/A (tool) | Respect licences | N/A | Tool licence files | At project start |
| `LIC-011` | Python 3.12 standard library (validators/simulator) | Python Software Foundation | Tool (not shipped) | PSF License 2.0 | N/A (tool) | PSF notice | N/A | Python licence | 2026-12-30 |
| `LIC-012` | Audio generation/commissioning tools (if used) | Per-tool vendor | Tool | Per-tool commercial terms; verify before generating commercial audio | Must be verified | Per terms | Per terms | Licence records kept with audio masters | At audio production |

**AI-generated content note:** art/audio prompts may be executed with generative tools; confirm each tool's commercial terms and each storefront's current AI-content disclosure rules before release (`POL-013`, verify current). Record tool, version and date with master files. Human review/ownership remains with the project.

### 5.6 IP clearance

- **Trademark/name search:** **NOT DONE.** "Antique Shop Merge", "The Shop of Forgotten Things", "Voss & Ember", "Alderwick", "Lantern Quay" and character names must be searched in relevant trademark registers/store listings before submission (`OQ-006`). If conflict: rename in data/strings/art prompts and re-run tests (`DEC`).
- **Similarity check:** mechanics (two-lane merge + restoration stories) and art are original proposals; no existing game's assets, levels, story, character, UI or music are intentionally copied. Prior WaterWheelSite packages were used only as documentation/validator patterns (no content copied). A documented similarity review against current store listings is still pending before release.
- **Ownership:** contractor agreements must include IP assignment and moral-rights waivers where permitted; contributors' licence proofs kept with `ArtSource/`/`AudioSource/`.
- **No real people/brands:** character names, town, shop and antiques are fictional; any resemblance to real persons/businesses is unintended and should be checked in similarity review.

### 5.7 Terms, support and incident handling

- **Terms/EULA:** a short plain-language EULA/terms-of-use may be required by the storefront; outline: single-user licence, no warranty beyond storefront/consumer rights, no data collection, storefront handles purchases/refunds, governing law per owner counsel. Host at the same support domain as privacy (`OQ-009`); no in-game link needed if storefront lists it.
- **Support:** store listing support email/URL and FAQ (how to reset progress, where save lives, accessibility options, how to report a bug) required before submission (`OQ-009`); do not invent contact details in this package.
- **Security note:** no client secrets; no network permission; no PII in logs; no personal data in save; debug menu stripped; release artifacts signed and checksummed.
- **Incident process:** as §5.3 — detect, contain by halting rollout/reverting, assess, notify if required, fix/test, document. Review response within 3 business days (`ASM`).

## 6. Acceptance criteria

- [x] Every platform policy item has a `POL` row with source URL, date checked, owner and next review date (`registers/policy-register.md`; live verification before submission).
- [x] Store assets, copy, preview video storyboard and screenshot plan are specified per platform (Standard checklist).
- [x] Soft-launch plan has a 2–4 week window, metrics and Proceed/Tune/Fix/Stop gates (`ASM`).
- [x] MVP scope, cut list, roles, milestones, budget assumptions and a 15-row risk register exist (`registers/risk-register.md`).
- [x] Age rating target, privacy policy outline, data inventory, consent (`N/A — no collection`), children's rules and no-ads/no-IAP disclosures are specified.
- [x] Every third-party asset/package is in the licence register with source/licence/proof fields; audio proof pending production.
- [x] Trademark and similarity check is specified and honestly marked **not done** (`OQ-006`).
- [x] 90-day post-launch plan has rollback/kill switches and review cadence.
- [x] Legal/privacy sign-off owner is recorded; date is pending (not fabricated).
- [x] No store copy violates ethics rule 15 (no guaranteed retention, revenue or addiction claims).

**Compliance note:** production/release plan is checklist-level per Standard preset. No store submission, trademark search, age-rating questionnaire, legal review or policy live-check has been executed; these are open pre-release actions. The game collects no data, shows no ads, sells no IAP and requires no network, which minimises legal/privacy surface; verify current platform policy and obtain counsel sign-off before submission.
