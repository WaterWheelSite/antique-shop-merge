# Art Direction and Asset Pipeline — Antique Shop Merge — The Shop of Forgotten Things

Owner module: `modules/art-and-asset-pipeline.md`; dimension rules: `references/dimension-and-camera-guide.md`; UI usage: `screens-and-ui.md`; animation/audio: `animation-audio.md`; full asset inventory: `data/asset-register.csv` (256 rows); mandatory prompts: `asset-engine.md`. All assets are original for this project (LIC-003); fonts are OFL (LIC-001/002). No visual or audio asset has been produced or approved yet.

## 1. Art direction

- **Visual pillars:** (1) *Mended, not perfect* — every object shows a visible repair, staple, seam or patched surface; (2) *Warm lamplight in a rainy town* — brass, walnut, cream paper and deep teal with rain-blue outside; (3) *A shop that remembers* — the environment fills, brightens and opens as stories complete; (4) *Tactile softness* — rounded shapes, soft bevels, touchable materials, no sharp or aggressive corners; (5) *Quiet mystery, never fear* — wonder and warmth, no horror, no menace.
- **Five reference adjectives:** **warm, tactile, nostalgic, curious, hand-mended**.
- **Six reference images in words:** (1) a rain-beaded antique-shop window at dusk with a brass mantel clock glowing inside; (2) a clockmaker's bench with loose gears on dark felt and a cup ring in old varnish; (3) an under-glass-dome museum gallery at dawn with empty cabinets and small brass tags; (4) a stack of cream ledgers tied with teal thread, page edges softened by years of hands; (5) a candlelit music room with a morning-glory gramophone horn and sheet music mid-turn; (6) a brass shop bell above a door with rain outside and one warm lamp just switched on.
- **Mood board / palette mood:** calm dark wood and deep teal for surfaces and backdrop; paper cream for reading and memories; brass as the main warm light; small rose, indigo and teal accents. The brightest, most saturated golds/teals are reserved for merge/restoration/memory reward hits (owned by `reward-map.md` §1), never the resting background.
- **Shape language:** rounded rectangles (24 px radius), circles and brass rivets, clipped-corner paper tags, clock/gear circles, thread loops. Character silhouettes use clear, distinct props (apron + magnifier, bun + keys, rain jacket + bell, bob + swallow brooch, tweed + satchel, curls + teal shimmer).
- **Material language:** walnut/mahogany wood with visible grain, aged brass with soft speculars, cream paper with fibre grain, patina teal copper/glass, enamel, velvet, porcelain with crackle glaze, wool tweed. Every material has a material-specific highlight shape and a darker inner contour; no plastic flatness except tiny icon fills.
- **Lighting:** one fixed **top-left 45°** key light for gameplay items, UI, characters and VFX. Each chapter backdrop uses its own described light source (window amber, candle/gramophone lamp, stairwell lantern, glass-dome dawn) but keeps the same top-left highlight convention on objects placed over it. Contact shadows always fall bottom-right.
- **Scale and camera relationship:** the game is portrait 1080×1920; the board is viewed straight-on with slight 3/4-front object views (items) and shallow stage perspective for backdrops; characters are bust portraits facing 3/4 toward the viewer at eye level; no world camera rotation.
- **World visual progression:** CH-01 Front Room starts dusty/desaturated (runtime dust overlay + 20% desaturation, removed as chapter restores); CH-02 Listening Room warm candlelight; CH-03 House of Echoes cool teal stairwell + warm lantern pools; CH-04 Atrium dawn through glass. Each restored antique appears on its shelf; each cosmetic upgrade adds a specific visible object.
- **Content to avoid:** horror/gore, neon/cyberpunk, gambling/casino/slot imagery, photorealistic faces, real brands/trademarks/existing IP, harsh white flash, clutter behind the board, baked text in art, aggressive angular UI, off-palette saturated background colours.
- **Age appropriateness:** 10+ family-friendly; no violence, no frightening figures, no suggestive content; grief is gentle and off-screen.

## 2. Dimension and representation

- **Dimension:** 2.5D look on a 2D plane — 2D sprites, UI and VFX shaded to read as soft, touchable 3D. No runtime 3D meshes, no 3D physics, no photogrammetry. Every visual asset carries the same 2.5D look tokens.
- **Asset contract:** every asset row in `data/asset-register.csv` records: Asset ID, name, category, purpose, dimension (`2.5D`), representation (`sprite`/`ui`/`vfx`/`other`), format, size, pivot, import settings, variants, licence, source, generation prompt, acceptance check, `mesh/rig/lod/collision = N/A — 2D sprite, no mesh/rig/LOD/collider`, materials/textures (baked painted sprite, no PBR), slicing/atlas, sorting/occlusion, status. The template/schema requires `asset_id`, `name`, `purpose`, `dimension`, `format`, `size`, `pivot`, `import_settings`, `variants`, `licence`, `acceptance_check`; all are present for all 256 rows; `data/asset-register.csv` mirrors the asset-engine list.
- **3D fields:** `N/A — 2D-only production; no 3D meshes, rigs, LODs or collision assets exist.` Character rigging, topology, IK and 3D material fields are not applicable.
- **2D fields:** all sprites record transparency, atlas, pivot, PPU, filter, compression and 9-slice borders where relevant; item sprites 256×256 pivot center; UI 9-slice borders listed per row; environment 1080×1920; characters 768×768; frame sheets per `animation-audio.md`.

## 3. The 2.5D look system (mandatory values)

| Rule | Specification (exact values used by art and Unity UI) |
|---|---|
| Faux lighting | Fixed key light from **top-left at 45°**. Every object, button, panel, icon and character draws a lit top-left edge highlight (`#FFF6E5` blended 35–55% toward the base color) and a shaded bottom-right edge (`#231A14` blended 25–35%); never flip the light per asset. |
| Bevels and extrusion | UI primary/secondary buttons, tabs, cards and popups: **8 px bevel** at 1080×1920 (top highlight 2 px `#FFD27A` at 60%, side/edge shadow 4 px `#2A211B` at 55%, bottom lip 4 px `#120C08`); small icons/items/board cells: **4 px bevel**; icon glyph outline 6 px. Pressed buttons travel down exactly 8 px and shrink the shadow by 4 px. |
| Layered depth | Every sprite is built from **3 visual layers minimum**: back shadow, body, highlight/rim (plus optional detail layer). Characters: shadow, hair/clothing body, face/highlight layer, rim. Backgrounds: 4 separate layers, not one flattened image. |
| Soft drop shadows | Bottom-right offset, colour `#120C08`: E0 **0/6/12 px 35%**; E1 **0/12/24 px 45%**; E2 **0/16/32 px 48%**; E3 **0/20/40 px 50%**. Blur radius equals the third value (12/24/32/40); no flat harsh dark outline as the only depth cue. |
| Gradients and gloss | 2–3 stop vertical or diagonal gradients on every large surface; soft specular highlight on brass/glass/velvet; subtle inner glow on interactive elements; flat solid fills restricted to tiny icons (<24 px) and particles. |
| Ink and outline | **4 px** dark walnut outline `#231A14` with rounded joins for items, characters, UI frames and icons (6 px on 96 px icons for legibility); darker 2 px inner contour for depth. Outline never disappears under reduced motion. |
| Perspective cues | Items: slight 3/4-front view (10–15° yaw); cards/popups: top face 8–12% taller than bottom, 3–6° tilt only on pressable elements; board cells are flat-on with a 4 px inner bevel; level/order cards have a soft squash perspective. No vanishing-point scene perspective needed on the board. |
| Texture and material | Subtle grain/noise on paper and wood, saturation falloff at backdrop edges, soft noise on fabric; material-specific highlights: brass = small hard specular + warm bounce; glass = cool rim + soft reflection streak; wood = long soft highlight along grain; velvet = broad low sheen; porcelain = crisp cream highlight. |
| Parallax and atmosphere | Each chapter backdrop has **4 layers**: far 0.15, mid 0.40, near 0.80, foreground 1.20 (`ASM-016`). Layers are separate `AST-ENV-*` sprites; parallax drift is tiny (≤24 px) and paused when any overlay/pause covers the scene and in reduced-motion mode. |
| Pressed / raised feel | Buttons look raised by 8 px; press translates down exactly 8 px, shadow shrinks 4 px, highlight dims 12% (`ANM-UI-002`, ≤70 ms); release springs back 8 px with 3% overshoot in 160 ms (`ANM-UI-003`); disabled flattens 2 px and drops highlight to 35%. |
| UI depth stack | **E0** inlay/toast: 0/6/12 px 35%, 4 px bevel, 2 px border; **E1** cards/buttons: 0/12/24 px 45%, 8 px bevel, 3 px border; **E2** popups: 0/16/32 px 48%, 8 px bevel + 2 px outer lip, 4 px border; **E3** memory/story cards: 0/20/40 px 50%, 8 px bevel + 4 px inner paper edge, 5 px border. Toasts sit at E0 but highest canvas layer; no flat unshaded final rectangles. |
| Consistency guard | Every prompt in `asset-engine.md` repeats the five adjectives, the top-left 45° look, 8/4 px bevel, 4/6 px outline, soft shadow token, palette and no-text rule. Art review checks all assets side by side in the actual board/popup at target resolution before approval. |
| Accessibility guard | Depth effects never carry meaning alone; focus ring 4 px `#7FD8FF`, selected/disabled/locked also use shape/icons/text; reduced-motion disables idle breathing, press overshoot, parallax, shake and particle drift while keeping static shading and outlines; no flash >3/s, no full-screen white flash; high-contrast mode strengthens outlines to 6 px and flattens backdrop gradients. |

**Depth build note for 9-slice UI:** each button/panel prefab uses (1) a 9-slice shadow sprite at E-token offset/blur/opacity, (2) the body 9-slice with baked bevel + gradient, (3) an optional highlight overlay 9-slice at 35–55% for idle/focus, (4) a separate focus-ring sprite `AST-UI-022` on top. Unity `Image.Type = Sliced`, `pixelsPerUnitMultiplier = 1`, border values from the asset register. This keeps all screens identical.

## 4. Asset production workflow

1. **Search first:** Gate 2 inspected the repo and WaterWheelSite org repositories; no reusable visual/audio library exists. All assets are `NEW`; no prior game art is copied.
2. **Check licence/source:** project-owned generated/commissioned art and audio recorded as LIC-003; fonts Fraunces and Atkinson Hyperlegible under SIL OFL 1.1 (LIC-001/002, verify files at download); tools listed in `release-legal.md` §5.5.
3. **Generate/create from shared tokens:** use `asset-engine.md` prompts in batches (items by chapter, UI, environment, characters, VFX/tutorial/store, animation sheets, SFX, music). Every prompt includes subject, style, palette, composition, output spec and negatives.
4. **Validate against the contract:** dimensions, transparency/opacity, palette hex closeness, outline width, top-left light, readable silhouette at 96 px (items) or 48 px (icons), no baked text, no extra/missing objects.
5. **Import and inspect in the real camera/UI:** check each asset on the 7×9 board, in `SCR-MEMORY-01` card, at 720×1280 and 1080×2340, at 150% text, in high-contrast and colour-blind palettes. Never approve from generator output alone.
6. **Animate/audio:** frame sheets per `animation-audio.md` and `asset-engine.md` Batch 6; procedural animations implemented in Unity; SFX/music mastered and checked in the mixer.
7. **Review and log:** two-person review (art lead + developer/designer); rejected work logged with reason and regenerated; acceptance checklist in each row. No asset is approved if it reads as a 3D render, has wrong light, or fails readability.
8. **Replace placeholders:** every `TEMP-ASSET` in the prototype is tracked and replaced before beta; none in release.

## 5. Inventory, budgets and import standards

**Inventory (256 generated visual outputs; full table in `data/asset-register.csv`):**

| Category | Count | Sizes / representation | Atlas |
|---|---|---|---|
| Gameplay items | 160 | 256×256 transparent PNG (10 standard×7, 9 linked×8, legacy 17, shared Thread 1) | `ITM-ANT01`..`ITM-ANT20`, `ITM-SHARED` (max 1024×1024 each, 512 shared, 4 px padding) |
| UI | 55 | Buttons/tabs/toggles 17, panels/HUD/frame/cells 15, icons 23 (96×96, app 512×512) | `UI-FRAMES` 2048×2048, `UI-ICONS` 1024×1024 |
| Environment | 16 | 1080×1920, 4 layers × 4 chapters | `ENV-CH01`..`ENV-CH04`, max 2048 |
| Characters | 12 | 768×768 transparent PNG, 6 characters × 2 expressions | `CHAR-001`..`CHAR-006`, 1024×1024 each |
| VFX | 7 | 128–512 px transparent PNG | `VFX` 1024×1024 or 512×512 |
| Tutorial | 2 | 256×256 transparent PNG | `TUT` 512×512 |
| Store | 4 | 1024×500, 1920×1080, 1200×630, 1280×720 opaque PNG | none (not runtime) |
| Animation sheets | 8 | 512×512 cells (6 char sheets, 1 VFX 256×256, 1 VFX 512×512) | per sheet |
| Audio | 86 outputs | 72 SFX variants + 14 music tracks/layers | streaming music, compressed SFX |
| Fonts / source-only | 9 items | 2 fonts, 6 captured screenshots, 1 preview video | N/A |

**Naming convention:** on disk `ast_<family>_<slug>_<state>.png` (for example `ast_ui_btn_primary_default.png`, `ast_itm_ant01_a1.png`, `ast_env_ch01_mid.png`, `ast_char_elliot_warm.png`); asset-engine IDs remain `AST-*`, `ANM-*`, `SFX-*-vN`, `MUS-*`; IDs never change with filenames.

**Atlas and import standards:**
- PPU **100** for sprites/UI; pivot center unless the register says otherwise; filter **bilinear** for items/UI/characters, **trilinear + no mipmaps** for 1080×1920 backdrops unless bleeding appears (then enable mipmaps only for ENV); compression **ASTC 6×6** for items/UI/characters on mobile, **ASTC 8×8** for ENV, **BC7** on desktop; sRGB; `Read/Write = Off`; `Generate Mip Maps = Off` (ENV exception only); max texture size 2048; sprite atlas padding 4 px, no rotation, tight packing off for 9-slice.
- **Texture memory budget (`ASM`):** ≤96 MB on low-end Android (items ~18 MB compressed, UI ~14 MB, ENV ~40 MB resident with current + next chapter loaded, characters ~8 MB, VFX/TUT ~4 MB, store excluded); unload previous chapter ENV/audio on chapter exit. Mid Android ≤120 MB; high ≤160 MB; desktop ≤260 MB.
- **Build-size budget (`ASM`):** ≤150 MB Android, ≤180 MB iOS, ≤250 MB Windows/macOS; audio streamed/compressed; store art excluded from runtime; check at build (`TC-PRF-003`).
- **Source files:** layered PSD/CLIP/AI or vector + original prompt/seed records kept in `ArtSource/` under Git LFS (`.png`, `.psd`, `.wav`, `.ogg`, `.fbx` as applicable); no flattened-only sources for UI/characters.
- **Web build:** `N/A — no web launch target; no WebGL budget or policy check is required (see policy register note).`
- **Placeholder policy:** prototype uses labelled greybox blocks named `TEMP-ASSET-<family>-<nn>` (list in `test-notes.md` §5). They must be replaced before beta; a release build containing any `TEMP-ASSET` is a P1 defect. `asset-engine.md` contains no `TEMP-ASSET`; all 350 generated outputs have prompts.

## 6. Asset review and acceptance

- **Per-asset acceptance check:** exact size/format/transparency; palette and top-left 45° light; bevel/outline values; readable at the stated minimum size; correct object count; no baked text; no cropped subject; no watermark; matches motif and tier (fragment damaged, repaired complete, subassembly finished, U hollow socket, S solid seam, F whole). Each row in `data/asset-register.csv` has its specific check.
- **Family acceptance:** all 160 items side by side read as one set and each tier-up is visibly more complete; all 55 UI states read as one 2.5D component family; all 16 ENV layers align and keep the central 72% calm; all 12 character portraits match identity tokens and silhouette; all 8 animation sheets align cells and loop/one-shot correctly; all 72 SFX variants share character and vary subtly; all 14 music tracks meet the loudness/loop rules.
- **Prompt pack audit:** `asset-engine.md` §12 records **256/256 visual prompts, 8/8 frame sheets, 72/72 SFX variants, 14/14 music, 77/77 procedural implementation rows; Missing = 0, Prompt check failures = 0**. This is prompt coverage, not asset production.
- **Art status:** `Prompted — assets not produced` for all 256 visual rows. Visual/device review, budget measurements and TEMP-ASSET replacement status are **HOLD** until a build and assets exist.

## 7. Acceptance checklist

- [x] Art direction (pillars, six references, shape/material/lighting/silhouette rules, camera relationship, world progression, content to avoid) is defined.
- [x] Every asset has full contract fields and a concrete acceptance check in `data/asset-register.csv`; 3D fields explicitly `N/A — 2D only`.
- [x] 2D assets record pivots, slicing/atlas, PPU, filter, compression and import settings.
- [x] 2.5D look is fully specified (light, bevel, 3-layer depth, shadow tokens, gradient, outline, perspective, texture, 4-layer parallax, press travel, E0–E3 stack, consistency and accessibility guards) and applied to all visual assets.
- [x] Naming, atlas plan, compression/resolution targets, budgets, source standard and placeholder policy are specified; web is `N/A`.
- [x] Assets are treated as new after Gate 2 audit; no reused art is claimed.
- [x] Every `TEMP-ASSET` has a replacement plan and none ships in release (none exist in the prompt pack; prototype placeholders listed in `test-notes.md` §5).
- [x] Reward colours reference `reward-map.md` §1; no flat unshaded final rectangles are allowed.

**Compliance note:** 256 visual assets, 8 sheets, 72 SFX variants and 14 music cues are fully specified with one prompt each; zero assets have been generated, imported or visually approved in a build yet. No external IP, real brand, gambling imagery or misleading store art is requested.
