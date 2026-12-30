# Module Activation Report — Antique Shop Merge — The Shop of Forgotten Things

- **Preset:** Standard (`ASM-001`; default rule, user did not name a preset).
- **Classification summary:** puzzle (merge/restoration) + narrative adventure; short level-session in chapter sittings; 4 chapters × 5 antiques; 2.5D look (2D plane, sprites, no 3D meshes); fixed orthographic portrait stage; touch + mouse/keyboard; mobile portrait + desktop; premium one-off; small-team production scale.
- **Experience Hypothesis:** for cozy-puzzle and story players aged 10+, the game delivers the feeling of mending a forgotten object and helping its story find its way home through deterministic two-lane Merge & Mend boards with a visible restoration and two-line memory for every antique; succeeds if the Gate 4 thresholds are met (≥4/5 understand goal, ≥4/5 want to continue, median enjoyment and fairness ≥4/5, zero crashes/P0).
- **Counts:** **18 ACTIVE**, **5 NOT APPLICABLE**, **0 BLOCKED** (23 modules evaluated).

Status definitions: `ACTIVE`, `OPTIONAL`, `NOT APPLICABLE`, `BLOCKED`.

| Module | Status | Reason | Inputs / dependencies | Deliverables | Validation |
|---|---|---|---|---|---|
| Game understanding and profile | ACTIVE | Core; Gates 1–6 | User brief, skill always-loaded references | `profile.md`, this report | Gate 1 checklist |
| Mechanics and interaction | ACTIVE | Core Merge & Mend, board, drawers, threads, legacy assembly, hints, undo, tutorial | `spec_game.py`, `profile.md` | `mechanics.md`, `data/antiques.json` | `verify_antiques.py` 20/20; TC-GP; Gate 4 HOLD |
| UI and screens | ACTIVE | 21 screens/overlays, HUD, design tokens, components, prefab plan | Mechanics, art, accessibility | `screens-and-ui.md` | TC-UI-001..010 |
| Player experience | ACTIVE | Always-loaded needs/rationale | User brief, psychology lens | Rationale in `profile.md`, `mechanics.md`, `reward-map.md` | Review |
| Prototype and validation | ACTIVE | Gates 1–6; Gate 4 pass test and release gate | `quality-gates-and-validation.md` | `test-notes.md` §5–§6, `PROGRESS.md` | Gate 4 **HOLD** (OQ-001); Gate 6 **HOLD** |
| Reuse audit | ACTIVE | Gate 2; org repos and workspace inspected | `reuse-first-architecture.md`, org listings | `reuse-register.csv` | Gate 2 checklist |
| Technical architecture | ACTIVE | Unity 6 project, save, determinism, performance, CI | Unity standards, mechanics | `technical-plan.md` | TC-SAV, TC-PRF, TC-PLT; build HOLD |
| Art and asset pipeline | ACTIVE | 2.5D look system, asset contract, 256 visual assets, budgets | Dimension guide, UI, spec | `art-assets.md`, `data/asset-register.csv` | TC-ART-001..002; asset coverage audit |
| QA and playtesting | ACTIVE | 90 test cases, data validators, economy simulation, playtest protocol | Mechanics, economy, all modules | `test-notes.md`, `tools/` | Validators run; build tests **HOLD**; TC coverage |
| Accessibility and localization | ACTIVE | Colour-blind, sound-off, reduced motion, 150% text, keyboard, English launch | Accessibility module, UI, animation | `accessibility-localization.md` | TC-A11Y-001..009; Gate 6 HOLD |
| Ethics | ACTIVE | Full EQ-01..21 audit for every active feature | Ethics rules, all features | `ethics-audit.md` | 36 ETH rows PASS at design; build re-audit HOLD |
| Game feel and reward | ACTIVE | 6-step colour combo, 20 reward rows, quiet dip, reduced-motion alternatives | `game-feel-and-reward.md` | `reward-map.md` | TC-ANI-001..005, TC-ETH-003 |
| Level and content design | ACTIVE | 20 handcrafted orders in 4 chapters, difficulty curve, 8 full samples, schema | `spec_game.py`, narrative | `levels.md`, `data/antiques.json` | `verify_antiques.py` 20/20 PASS (data) |
| Narrative and world | ACTIVE | Story-driven concept; cast, 30 beats, mystery boxes, final choice | User brief, antiques | `narrative.md` | TC-NAR-001..004; review |
| Progression and economy | ACTIVE | Patina soft currency, 12 cosmetic upgrades, unlocks, whole-game balance | Antiques, spec, economy module | `economy.md`, `tools/simulate_economy.py` | `simulate_economy.py` 10,000 runs PASS (MEASURED simulation); TC-ECO-001..007 |
| Simulation and systems | NOT APPLICABLE | Merge, drawer, order and economy rules are deterministic state machines; no autonomous simulation or physics model. Economy simulator is a QA tool, not a game system. | — | — | — |
| AI and procedural systems | NOT APPLICABLE | All 20 antiques, 30 story beats and all board states are handcrafted. Drawer order is a fixed deterministic sequence, not procedural generation; no adaptive AI or opponents. | — | — | — |
| Animation and audio | ACTIVE | Every screen, object, character, button, reward step and ambient layer needs motion/audio; sound-off and reduced-motion alternatives | Art, UI, mechanics | `animation-audio.md`, `asset-engine.md` | TC-ANI-001..005, TC-AUD-001..005 |
| Monetization and live ops | NOT APPLICABLE | Premium one-off (`ASM-004`, `DEC-005`): no ads, IAP, subscriptions, events or live ops. No vendor SDKs or ad placements exist. | — | — | — |
| Retention | NOT APPLICABLE | No daily loop, streaks, notifications, timed events or return pressure. The story closes at each order and chapter; players may return on their own schedule. | — | — | — |
| Analytics and privacy | NOT APPLICABLE | No telemetry, accounts, cloud, ads or third-party SDKs. All data stays in a local save file; privacy disclosure and data inventory are covered as a Standard checklist in `release-legal.md` §5. | — | — | — |
| Release and legal | ACTIVE | Standard preset requires a release/legal checklist, policy register, licences, privacy, production plan and risks | Technical, art, QA, policy templates | `release-legal.md`, `registers/policy-register.md` | TC-REL-001..003; release HOLD |
| Asset prompts | ACTIVE | Mandatory for every preset; every generated asset requires its own prompt | Art inventory, animation/audio specs, UI | `asset-engine.md` | Coverage audit PASS — zero missing prompts |

**Notes**
- Every conditional module has a status and a reason; no module is silently omitted.
- Multiplayer/network was not requested and does not exist in this game. No network module was activated and no networking is designed. Status: `N/A — not requested; this is a single-player offline game with no shared state`.
- `OPTIONAL`: 0. Any optional or cut feature is listed in `release-legal.md` §2 (cut list) and must not be built without a new `DEC`.
- `BLOCKED`: 0. Gate 4 and Gate 6 are **HOLD** (evidence missing), not blocked design work.
