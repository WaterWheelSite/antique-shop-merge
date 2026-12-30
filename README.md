# Antique Shop Merge — The Shop of Forgotten Things

A cozy, story-driven merge puzzle game for ages 10+ in which **Elliot Voss** inherits a dusty antique shop from his vanished grandfather, mends broken antiques from old fragments, and hears the unfinished stories they kept.

> "Some treasures are valuable because they're rare. Others are valuable because someone, somewhere, still remembers them."

## Repository contents

This repository holds the complete **Standard-preset game design and implementation plan** under [`.docs/gameplan/`](.docs/gameplan/). It is a design package with validated data, prompt packs and Python validators — **not a Unity project or playable build**.

- **Start here:** [`.docs/gameplan/GAME-DESIGN.md`](.docs/gameplan/GAME-DESIGN.md) — complete master document with register snapshots, traceability summary and self-check.
- **Progress & next actions:** [`.docs/gameplan/PROGRESS.md`](.docs/gameplan/PROGRESS.md)
- **Deliverable manifest:** [`.docs/gameplan/deliverable-manifest.md`](.docs/gameplan/deliverable-manifest.md)
- **Asset prompt pack:** [`.docs/gameplan/asset-engine.md`](.docs/gameplan/asset-engine.md) — **350 generated prompt outputs** (256 visual, 8 frame animation sheets, 72 SFX variants, 14 music cues) + 77 procedural implementation rows + 9 source-only items; coverage PASS, zero missing prompts.
- **Machine-readable data:** [`.docs/gameplan/data/antiques.json`](.docs/gameplan/data/antiques.json), [`economy.json`](.docs/gameplan/data/economy.json), [`asset-register.csv`](.docs/gameplan/data/asset-register.csv), [`economy-simulation.json`](.docs/gameplan/data/economy-simulation.json).

### Design package map

| Area | File |
|---|---|
| Game profile, hypothesis, classification | [`profile.md`](.docs/gameplan/profile.md) |
| Module activation (18 active, 5 N/A, 0 blocked) | [`module-activation.md`](.docs/gameplan/module-activation.md) |
| Core loop, rules, controls, objects, tutorial, hints | [`mechanics.md`](.docs/gameplan/mechanics.md) |
| 4 chapters × 5 antiques, difficulty curve, 8 full samples, data format | [`levels.md`](.docs/gameplan/levels.md) |
| Cast, 30 story beats (exact two-line text), mystery boxes, final choice | [`narrative.md`](.docs/gameplan/narrative.md) |
| Patina currency, 12 cosmetic upgrades, unlocks, whole-game balance | [`economy.md`](.docs/gameplan/economy.md) |
| 6-step reward colour ladder and 20 reward rows | [`reward-map.md`](.docs/gameplan/reward-map.md) |
| 21 screens, UI tokens, components, Unity prefab plan | [`screens-and-ui.md`](.docs/gameplan/screens-and-ui.md) |
| Art direction, 2.5D look system, asset contract and budgets | [`art-assets.md`](.docs/gameplan/art-assets.md) |
| 85 animations, 24 SFX bases/72 variants, 14 music cues, 7 haptics | [`animation-audio.md`](.docs/gameplan/animation-audio.md) |
| Unity 6 LTS baseline, architecture, save, performance, CI | [`technical-plan.md`](.docs/gameplan/technical-plan.md) |
| Measurable accessibility and English-launch localization | [`accessibility-localization.md`](.docs/gameplan/accessibility-localization.md) |
| Ethics audit (`EQ-01`..`EQ-21`, 36 PASS rows at design, 0 open FIX) | [`ethics-audit.md`](.docs/gameplan/ethics-audit.md) |
| 93 test cases, coverage, prototype protocol, gate outcomes | [`test-notes.md`](.docs/gameplan/test-notes.md) |
| Store, legal, privacy, licences, production and 90-day plan | [`release-legal.md`](.docs/gameplan/release-legal.md) |
| Reuse audit (23 rows) | [`reuse-register.csv`](.docs/gameplan/reuse-register.csv) |
| Registers and 662-row traceability | [`registers/`](.docs/gameplan/registers/) |

## At a glance

- **Genre / view:** portrait-first 2.5D story puzzle; 1080×1920 stage, 7×9 merge board, fixed orthographic camera, 4-layer parallax shop backdrops.
- **Core rule (Merge & Mend):** two same-lane, same-tier fragments merge (`A1+A1→A2`, `A2+A2→A3`; B likewise); the two finished lanes join (`A3+B3→Restored Antique`). Linked orders add `A3+B3→Open Assembly`, then `Open Assembly + Keepsake Thread→Restored Antique`; the final `ANT-20` combines two linked sub-antiques.
- **Content:** 4 chapters / rooms, 20 antiques (`ANT-01`..`ANT-20`), 160 gameplay item definitions, 30 story beats, 14 tutorial prompts, 12 cosmetic upgrades, final display choice + epilogue, 21 screens.
- **Assets specified:** 256 visual outputs (160 items, 55 UI, 16 environment layers, 12 character portraits, 7 VFX, 2 tutorial, 4 store) + 8 frame sheets + 72 SFX variants + 14 music cues + 7 haptics + 77 procedural animations; 2 OFL fonts; 6 screenshots + 1 video source-only.
- **Model / platform (assumed):** premium one-off (target USD 9.99), no ads/IAP/energy/timers/live ops; Android 8+ / iOS 15+ portrait + Windows 10+ / macOS 12+; touch + mouse/keyboard; English-only launch; local-only save; no telemetry, accounts or network.
- **Accessibility:** no fail state; unlimited free hints/undo/set aside; colour-blind palettes + non-colour cues; 150% text; 48 dp targets; keyboard-only play; screen-reader labels; reduced motion; sound-off complete; photosensitivity limits; haptics toggle.
- **Ethics:** no paid randomness, gambling, fake urgency, guilt copy, purchase prompts, ads, data collection or pay-to-win; Thank You Test answered Yes at design.

## Status

- **Design package:** complete at design level (Gates 1, 2, 3 and 5; all active modules, data, registers and mandatory asset prompts).
- **Prototype result (Gate 4):** **`HOLD — awaiting prototype test results`** (`OQ-001`) — no prototype build or playtest has been run.
- **Release readiness (Gate 6):** **`HOLD — verification pending`** — no Unity build, generated assets, device tests, accessibility/playtest evidence, legal/trademark sign-off or store submission exists.
- **Data/simulation evidence (actually executed):** `verify_antiques.py` 20/20 orders + 1,020 randomized replays PASS, 0 errors; `simulate_economy.py` 10,000 runs PASS, 0 failures (earned 298–338, spent 240, ending 58–98); asset prompt coverage PASS 0 missing; `validate_package.py` PASS — 5,057 checks, 0 errors.
- **Next steps:** review `registers/assumptions.md` and `registers/open-questions.md`; bootstrap the Unity project; build the 2-day greybox prototype and run the 5-player Round 1 playtest; produce assets in prompt batches; then vertical slice and content production per `release-legal.md` §2.6.

## Validate the package

Requires Python 3.10+ (standard library only).

```powershell
python tools/build_data.py
python tools/build_assets.py
python tools/build_tests_doc.py
python tools/build_traceability.py
python tools/build_master.py
python tools/verify_antiques.py
python tools/simulate_economy.py
python tools/validate_package.py
```

`verify_antiques.py` validates `data/antiques.json` and replays every order's canonical clean plan, full drawer sequence and randomized tie-break merges. `simulate_economy.py` runs the deterministic 10,000-session Patina model. `validate_package.py` checks required deliverables, register counts, IDs, test coverage, ethics `EQ-01..21`, 20/20 content, the 10,000-run simulation, asset register, prompt coverage and traceability.

## Repository note

The repository is hosted under the user's studio organization **`WaterWheelSite`** (`https://github.com/WaterWheelSite/antique-shop-merge`, private). The literal GitHub org `waterwheel` is an unrelated organization that this account cannot administer (HTTP 403 on repo creation), so `WaterWheelSite` was used and the decision recorded as `DEC-001` in `.docs/gameplan/registers/decision-log.md`.

## Status labels

`FACT-USER`, `FACT-PROJECT`, `MEASURED`, `ASM`, `PROPOSAL`, `DEC`, `OQ`, `RSK` follow the gameplay skill's evidence convention. Numbers are `ASM` starting values unless measured; no build, asset generation, playtest or legal sign-off is claimed.
