#!/usr/bin/env python3
"""Asset inventory and prompt construction for Antique Shop Merge."""
from __future__ import annotations

from spec_game import ANTIQUES, CHAPTERS, THREAD, get_chapter, item_id, items_for

STYLE_ADJ = "warm, tactile, nostalgic, curious, hand-mended"
LOOK = ("2D game art with soft 3D-like depth — fixed top-left light at 45 degrees, lit top-left edge highlight, "
        "shaded bottom-right edge, 3-layer depth (back shadow, body, highlight/rim), 8 px bevel for UI (4 px for items and icons), "
        "gentle 2-3 stop gradients, soft drop shadow falling bottom-right (0/6/12 px, 35% #120C08), "
        "4 px dark walnut outline #231A14 with rounded joins; stays 2D art, never a 3D render.")
PALETTE = ("base palette: ink #1B1F2A, espresso #2A211B, walnut #3A2B22, raised wood #4D3A2D, paper cream #F4E7CE, "
           "text cream #FFF6E5, brass #E0A84B, brass-light #FFD27A, patina teal #3F8F8A, teal glow #6FD3C7, "
           "rose #E58C8A, indigo #6D6FA8, moss #7FA66A, success #6FCF8A, error #E86A6A, focus #7FD8FF")
NEG_BASE = ("text, letters, numbers, watermark, signature, logo, existing IP or franchise characters, photorealism, "
            "3D-render look, extra limbs, cropped subject, off-palette colors, harsh strobe or flash, "
            "gambling/slot/casino imagery, blur, JPEG artifacts, duplicate objects, wrong object count, "
            "background where transparency is required, clashing shadow direction")
NO_TEXT = "no text, no letters, no numbers, no watermark, no signature"

LICENCE_ORIGINAL = "Original — project-owned; generated or commissioned for this project (LIC-003)"


def _item_prompt(antique: dict, item: dict) -> tuple[str, str, list[str]]:
    name = item["name"]
    role = item["role"]
    motif = antique["motif"]
    palette = antique["palette"] + ", outline #231A14, highlight cream #FFF6E5"
    aid = antique["id"]
    if item["id"] == antique["final_item"]:
        stage = ("complete restored antique: whole, display-ready, rich material highlights, a soft warm inner glow, "
                 "and its signature motif clearly readable; no price tag, no background")
        accept_extra = "whole antique matches its motif and reads as restored at 96 px"
    elif item["id"].endswith("-U"):
        stage = ("open assembly: the named open assembly shows a hollow round socket glowing patina teal #6FD3C7 at its centre, "
                 "with a soft incomplete shimmer inviting the Keepsake Thread; no text")
        accept_extra = "hollow teal socket is obvious at 96 px and visually matches ITM-THREAD-01"
    elif item["id"].endswith("-U1") or item["id"].endswith("-U2"):
        stage = ("open legacy assembly: the named open assembly has a hollow round patina-teal socket glowing #6FD3C7, "
                 "with one missing join that invites the Keepsake Thread; no text")
        accept_extra = "hollow teal socket is obvious at 96 px"
    elif item["id"].endswith("-S1") or item["id"].endswith("-S2"):
        stage = ("completed legacy sub-antique: self-contained and display-ready, with a delicate solid patina-teal seam "
                 "where the Keepsake Thread was joined and warm brass highlights")
        accept_extra = "reads as a finished sub-antique, distinct from its U form and final form"
    elif item["tier"] == 1:
        stage = ("fragment stage: visibly damaged and incomplete, with a clean break, crack or worn patch that suggests the missing part, "
                 "still recognizable as the named piece, muted dusty patina and 25% less saturation than the finished antique")
        accept_extra = "damage reads clearly; same silhouette family as higher tiers"
    elif item["tier"] == 2:
        stage = ("repaired component stage: the named component is complete and aligned, warm polished surface, "
                 "one small brass repair staple and a gentle highlight showing careful mending")
        accept_extra = "reads as repaired and complete, clearly more polished than tier 1"
    else:
        stage = ("finished subassembly stage: fully restored named subassembly, rich material highlight, "
                 "subtle warm glow at the edges, ready to join its partner; no open socket")
        accept_extra = "reads as a finished half, more complete than tier 2"
    subject = (f"Isolated gameplay item sprite for the cozy merge puzzle game Antique Shop Merge — The Shop of Forgotten Things: "
               f"{name}, {stage} for the antique order '{antique['name']}'. Signature motif of the antique: {motif}.")
    composition = ("single centered object on a transparent 256x256 canvas, 12% safe margin, crisp 3/4-front silhouette readable at 96 px, "
                   "no text, no frame, no background, no price tag.")
    output = (f"256x256 px transparent PNG sprite; pivot center; 100 PPU; bilinear filter; no mipmaps; "
              f"item atlas ITM-{aid.replace('-', '')}.")
    prompt = f"{subject} Style: {STYLE_ADJ} storybook style; {LOOK} Palette: {palette}. Composition: {composition} Output: {output}"
    accept = [f"Reads as '{name}' at 96 px", "Matches the antique motif and palette", "Transparent corners and 12% margin",
              "Top-left 45-degree light and 4 px #231A14 outline", accept_extra, "No baked text or frame"]
    return prompt, ", ".join([NEG_BASE, "UI frame, price tag, extra items, full scene"]), accept


def _thread_prompt() -> tuple[str, str, list[str]]:
    subject = ("Isolated gameplay item sprite for the cozy merge puzzle game Antique Shop Merge — The Shop of Forgotten Things: "
               "Keepsake Thread, a small brass spool wound with luminous teal-gold thread, a star-shaped pin, and a loose curling end. "
               "It is the shared key item that completes linked antiques: the thread should glow patina teal #3F8F8A and #9BE8E0 "
               "against warm brass #F2C879 so it is unmistakable on the board.")
    composition = ("single centered object on a transparent 256x256 canvas, 12% safe margin, crisp silhouette readable at 96 px, "
                   "no text, no frame, no background.")
    output = "256x256 px transparent PNG sprite; pivot center; 100 PPU; bilinear filter; no mipmaps; item atlas ITM-SHARED."
    prompt = f"{subject} Style: {STYLE_ADJ} storybook style; {LOOK} Palette: {THREAD['palette']}, outline #231A14. Composition: {composition} Output: {output}"
    accept = ["Teal-gold glow reads at 96 px", "Spool silhouette distinct from all antique fragments", "Transparent corners",
              "Top-left light, 4 px outline", "No baked text"]
    return prompt, ", ".join([NEG_BASE, "UI frame, antique, extra spools"]), accept


# ------------------------------------------------------------------ UI assets
UI_SPECS = [
    # id, name, type, size, state, used_in, subject
    ("AST-UI-001-DEFAULT", "Primary button - default", "UI 9-slice", "480x144 px, 9-slice 48", "Default", "SCR-MENU-01, SCR-ORDER-01, SCR-MEMORY-01, SCR-PAUSE-01, SCR-FINAL-01, SCR-CONFIRM-01",
     "raised brass-and-walnut primary button frame, warm brass face #E0A84B with light top-left bevel, dark walnut base, small brass corner rivets, center area left clear for runtime text, no label"),
    ("AST-UI-001-PRESSED", "Primary button - pressed", "UI 9-slice", "480x144 px, 9-slice 48", "Pressed", "SCR-MENU-01, SCR-ORDER-01, SCR-MEMORY-01",
     "pressed state of the brass-and-walnut primary button: face darkened 10%, bevel flattened, inner shadow at top edge, corner rivets unchanged, center clear"),
    ("AST-UI-001-DISABLED", "Primary button - disabled", "UI 9-slice", "480x144 px, 9-slice 48", "Disabled", "SCR-MENU-01, SCR-ORDER-01",
     "disabled state of the brass-and-walnut primary button: desaturated walnut-brown face #6E655B, muted highlight, flat bevel, no glow, center clear"),
    ("AST-UI-001-FOCUSED", "Primary button - focused", "UI 9-slice", "480x144 px, 9-slice 48", "Focused", "SCR-MENU-01, SCR-ORDER-01, SCR-MEMORY-01, SCR-SETTINGS-01",
     "same raised brass-and-walnut primary button with an extra 4 px high-contrast focus ring #7FD8FF around the outside and a small cream corner tick pattern, not colour-only, center clear"),
    ("AST-UI-002-DEFAULT", "Secondary button - default", "UI 9-slice", "480x144 px, 9-slice 48", "Default", "SCR-SETTINGS-01, SCR-JOURNAL-01, SCR-ATRIUM-01, SCR-PAUSE-01",
     "raised patina-teal and dark-oak secondary button: teal face #3F8F8A with a wood lower lip, soft top-left highlight, thin brass inlay line, center left clear, no label"),
    ("AST-UI-002-PRESSED", "Secondary button - pressed", "UI 9-slice", "480x144 px, 9-slice 48", "Pressed", "SCR-SETTINGS-01, SCR-PAUSE-01",
     "pressed teal secondary button: teal darkened 12%, bevel flattened, inner top shadow, brass inlay dimmed, center clear"),
    ("AST-UI-002-DISABLED", "Secondary button - disabled", "UI 9-slice", "480x144 px, 9-slice 48", "Disabled", "SCR-SETTINGS-01, SCR-JOURNAL-01",
     "disabled teal secondary button: grey-teal #5B6664, muted highlight, flat bevel, no inlay shine, center clear"),
    ("AST-UI-002-FOCUSED", "Secondary button - focused", "UI 9-slice", "480x144 px, 9-slice 48", "Focused", "SCR-SETTINGS-01, SCR-PAUSE-01",
     "teal secondary button with a 4 px #7FD8FF focus ring and tiny cream corner ticks, center clear"),
    ("AST-UI-003-DEFAULT", "Icon button - default", "UI 9-slice", "144x144 px, 9-slice 44", "Default", "SCR-SHOP-01, SCR-JOURNAL-01, SCR-SETTINGS-01, SCR-ATRIUM-01",
     "round raised brass-and-walnut icon button, no icon inside, soft top-left highlight, 8 px bevel, blank center icon area 72x72 px"),
    ("AST-UI-003-PRESSED", "Icon button - pressed", "UI 9-slice", "144x144 px, 9-slice 44", "Pressed", "SCR-SHOP-01",
     "pressed round icon button, bevel flattened, face darkened 10%, blank center icon area"),
    ("AST-UI-003-DISABLED", "Icon button - disabled", "UI 9-slice", "144x144 px, 9-slice 44", "Disabled", "SCR-SHOP-01",
     "disabled round icon button, desaturated brown-grey face, flat bevel, blank center icon area"),
    ("AST-UI-003-FOCUSED", "Icon button - focused", "UI 9-slice", "144x144 px, 9-slice 44", "Focused", "SCR-SHOP-01, SCR-SETTINGS-01",
     "round icon button with 4 px #7FD8FF focus ring and four cream corner ticks, blank center icon area"),
    ("AST-UI-004-DEFAULT", "Tab - default", "UI 9-slice", "280x112 px, 9-slice 36", "Default", "SCR-SHOP-01, SCR-JOURNAL-01, SCR-ATRIUM-01",
     "unselected wooden tab with dark walnut face, recessed look, thin top highlight, blank center for runtime label"),
    ("AST-UI-004-SELECTED", "Tab - selected", "UI 9-slice", "320x120 px, 9-slice 36", "Selected", "SCR-SHOP-01, SCR-JOURNAL-01, SCR-ATRIUM-01",
     "selected wooden tab raised 4 px above the baseline, warm raised wood face, brass underline and a small cream star pip at the top corner, blank center for runtime label"),
    ("AST-UI-004-DISABLED", "Tab - disabled", "UI 9-slice", "280x112 px, 9-slice 36", "Disabled", "SCR-SHOP-01",
     "locked wooden tab, dark grey-brown face, small brass lock pip at upper right, blank center for runtime label"),
    ("AST-UI-005-ON", "Toggle - on", "UI sprite", "144x72 px, transparent PNG", "On", "SCR-SETTINGS-01",
     "toggle switch in ON state: teal track #3F8F8A, raised brass knob on the right with a small cream check emboss, no text"),
    ("AST-UI-005-OFF", "Toggle - off", "UI sprite", "144x72 px, transparent PNG", "Off", "SCR-SETTINGS-01",
     "toggle switch in OFF state: dark walnut track #3A2B22, raised brass knob on the left with a small recessed dot, no text"),
    ("AST-UI-010", "Panel E0 - inlay card", "UI 9-slice", "512x512 px, 9-slice 40", "Default", "SCR-JOURNAL-01, SCR-ATRIUM-01, SCR-SETTINGS-01",
     "elevation-0 inset card panel, dark teal-brown face #243038, thin brass inlay border, subtle paper texture, soft 6 px shadow, blank center"),
    ("AST-UI-011", "Panel E1 - order card", "UI 9-slice", "640x480 px, 9-slice 44", "Default", "SCR-SHOP-01, SCR-ORDER-01",
     "elevation-1 order card panel, warm walnut frame with cream paper inset, small brass corner protectors, 12 px shadow, blank center for runtime content"),
    ("AST-UI-012", "Panel E2 - popup", "UI 9-slice", "800x800 px, 9-slice 52", "Default", "SCR-ORDER-01, SCR-UPGRADE-01, SCR-PAUSE-01, SCR-CONFIRM-01, SCR-ERROR-01",
     "elevation-2 popup frame, deep walnut and dark teal body, thick rounded brass border, small carved corner leaves, 16 px soft shadow, blank center"),
    ("AST-UI-013", "Panel E3 - memory card", "UI 9-slice", "800x1000 px, 9-slice 56", "Default", "SCR-MEMORY-01, SCR-STORY-01",
     "elevation-3 memory card frame, cream paper face framed in dark walnut and patina teal, fine art-deco corner fans, 20 px soft shadow, blank center for portrait and runtime text"),
    ("AST-UI-014", "Toast", "UI 9-slice", "480x96 px, 9-slice 32", "Default", "SCR-SHOP-01, SCR-SETTINGS-01, SCR-JOURNAL-01",
     "small floating toast bar, dark espresso face with a thin brass edge, soft 8 px shadow, blank center"),
    ("AST-UI-015", "Board frame", "UI 9-slice", "960x1280 px, 9-slice 56", "Default", "SCR-SHOP-01",
     "large merge-board frame, thick walnut and patina-teal border, brass corner brackets, recessed dark felt center area left blank so runtime board cells can be placed, soft 16 px shadow"),
    ("AST-UI-016", "Board cell - empty", "UI sprite", "112x112 px, transparent PNG", "Default", "SCR-SHOP-01",
     "rounded square empty board cell, dark felt inset #2A2320 with a thin aged-brass rim, subtle top-left inner shadow, a tiny stitched corner detail, no object"),
    ("AST-UI-017", "Board cell - highlight", "UI sprite", "112x112 px, transparent PNG", "Highlight", "SCR-SHOP-01, SCR-TUTORIAL-01",
     "rounded square board cell highlight overlay, bright brass #FFD27A rim, soft inner glow, four cream corner ticks so the cue is not colour-only, transparent center"),
    ("AST-UI-018", "Board cell - blocked / dust", "UI sprite", "112x112 px, transparent PNG", "Blocked", "SCR-SHOP-01",
     "rounded square dust-locked board cell: dark felt cell covered by a neat grey-beige dust cloth with crossed threads and a small brass tag, readable as temporarily covered, never scary"),
    ("AST-UI-019", "Drawer tile", "UI sprite", "144x144 px, transparent PNG", "Default", "SCR-SHOP-01",
     "small wooden Parts Drawer front with a brass label holder left blank, a round brass pull knob, top-left highlight and a soft shadow; no text or numbers"),
    ("AST-UI-020", "Currency chip", "UI 9-slice", "280x88 px, 9-slice 36", "Default", "SCR-SHOP-01, SCR-ATRIUM-01, SCR-UPGRADE-01",
     "compact Patina counter chip, dark teal face with a brass rim, a small round teal-patina coin emblem at the left, blank right area for runtime number"),
    ("AST-UI-021", "Progress badge", "UI 9-slice", "320x72 px, 9-slice 32", "Default", "SCR-SHOP-01, SCR-ATRIUM-01, SCR-JOURNAL-01",
     "slim progress badge with a dark wood face, tiny brass end caps, blank center for runtime progress fill and text"),
    ("AST-UI-022", "Focus ring", "UI 9-slice", "128x128 px, 9-slice 40", "Focused", "All keyboard-focusable controls",
     "standalone high-contrast focus ring, 4 px bright #7FD8FF stroke with 2 px dark #1B1F2A outer separator and four small cream corner ticks, transparent center, rounded corners"),
    ("AST-UI-023", "Chapter ribbon", "UI 9-slice", "640x160 px, 9-slice 40", "Default", "SCR-CHAPTER-01, SCR-MEMORY-01, SCR-JOURNAL-01",
     "unfurling parchment ribbon with folded walnut ends, brass edge trim and a small teal swallow emblem at the left, blank middle for runtime chapter name"),
    ("AST-UI-024", "Divider filigree", "UI sprite", "512x48 px, transparent PNG", "Default", "SCR-MENU-01, SCR-ORDER-01, SCR-JOURNAL-01, SCR-SETTINGS-01",
     "horizontal brass filigree divider, symmetrical curled ends with a tiny diamond at centre, transparent background, no text"),
    ("AST-UI-030-ICON-APP", "App icon", "App icon", "512x512 px, opaque PNG", "Default", "Store listing, device home screen",
     "app icon: a small warm antique shop window framed in walnut with a glowing brass mantel clock and a teal Keepsake Thread curling around its base, a soft dawn glow behind, simple bold silhouette readable at 48 px, no text or letters"),
    ("AST-UI-031-ICON-PLAY", "Icon - enter shop", "Icon", "96x96 px, transparent PNG", "Default", "SCR-MENU-01, SCR-ORDER-01",
     "simple icon of an open brass shop door with a small warm light beyond, thick rounded outline, readable at 48 px, no text"),
    ("AST-UI-032-ICON-BACK", "Icon - back", "Icon", "96x96 px, transparent PNG", "Default", "SCR-ORDER-01, SCR-JOURNAL-01, SCR-SETTINGS-01, SCR-PAUSE-01",
     "simple curved brass back arrow pointing left, thick rounded outline, small cream highlight, readable at 48 px, no text"),
    ("AST-UI-033-ICON-SETTINGS", "Icon - settings", "Icon", "96x96 px, transparent PNG", "Default", "SCR-MENU-01, SCR-PAUSE-01, SCR-SHOP-01",
     "simple brass cogwheel with a dark walnut center and rounded teeth, thick outline, readable at 48 px, no text"),
    ("AST-UI-034-ICON-SOUND", "Icon - sound effects", "Icon", "96x96 px, transparent PNG", "Default", "SCR-SETTINGS-01",
     "simple brass bell with two small sound arcs, thick rounded outline, readable at 48 px, no text"),
    ("AST-UI-035-ICON-MUSIC", "Icon - music", "Icon", "96x96 px, transparent PNG", "Default", "SCR-SETTINGS-01",
     "simple pair of joined brass music notes with a teal accent, thick rounded outline, readable at 48 px, no text"),
    ("AST-UI-036-ICON-HAPTIC", "Icon - haptics", "Icon", "96x96 px, transparent PNG", "Default", "SCR-SETTINGS-01",
     "simple rounded hand/phone vibration icon: a brass rounded rectangle with two soft wave lines on each side, readable at 48 px, no text"),
    ("AST-UI-037-ICON-MOTION", "Icon - reduced motion", "Icon", "96x96 px, transparent PNG", "Default", "SCR-SETTINGS-01",
     "simple leaf-and-wind icon with a calm horizontal pause bar, brass leaf on teal background, thick outline, readable at 48 px, no text"),
    ("AST-UI-038-ICON-HINT", "Icon - hint", "Icon", "96x96 px, transparent PNG", "Default", "SCR-SHOP-01",
     "simple glowing brass lightbulb with a tiny teal thread inside, thick rounded outline, readable at 48 px, no text"),
    ("AST-UI-039-ICON-UNDO", "Icon - undo", "Icon", "96x96 px, transparent PNG", "Default", "SCR-SHOP-01",
     "simple curved brass arrow looping back to the left, thick rounded outline, readable at 48 px, no text"),
    ("AST-UI-040-ICON-JOURNAL", "Icon - memory journal", "Icon", "96x96 px, transparent PNG", "Default", "SCR-SHOP-01, SCR-MEMORY-01",
     "simple open book with cream pages and a teal ribbon bookmark, brass cover corners, thick outline, readable at 48 px, no text"),
    ("AST-UI-041-ICON-ATRIUM", "Icon - shop and atrium", "Icon", "96x96 px, transparent PNG", "Default", "SCR-SHOP-01, SCR-JOURNAL-01",
     "simple glass dome over a small cabinet silhouette, brass ribs and teal glass highlight, thick outline, readable at 48 px, no text"),
    ("AST-UI-042-ICON-PAUSE", "Icon - pause", "Icon", "96x96 px, transparent PNG", "Default", "SCR-SHOP-01, SCR-TUTORIAL-01",
     "simple two rounded brass pause bars inside a dark walnut circle, thick outline, readable at 48 px, no text"),
    ("AST-UI-043-ICON-CLOSE", "Icon - close", "Icon", "96x96 px, transparent PNG", "Default", "SCR-ORDER-01, SCR-JOURNAL-01, SCR-PAUSE-01, SCR-SETTINGS-01",
     "simple rounded brass X with a dark walnut under-stroke, thick outline, readable at 48 px, no text"),
    ("AST-UI-044-ICON-LOCK", "Icon - locked", "Icon", "96x96 px, transparent PNG", "Default", "SCR-SHOP-01, SCR-ATRIUM-01, SCR-JOURNAL-01",
     "simple brass padlock with a dark walnut keyhole, thick rounded outline, readable at 48 px, no text"),
    ("AST-UI-045-ICON-CHECK", "Icon - check", "Icon", "96x96 px, transparent PNG", "Default", "SCR-ORDER-01, SCR-MEMORY-01, SCR-UPGRADE-01, SCR-SETTINGS-01",
     "simple rounded brass check mark with a cream highlight, thick outline, readable at 48 px, no text"),
    ("AST-UI-046-ICON-PATINA", "Icon - Patina coin", "Icon", "96x96 px, transparent PNG", "Default", "SCR-SHOP-01, SCR-ATRIUM-01, SCR-UPGRADE-01",
     "round patina-teal coin with a raised brass leaf-and-clock emblem, soft highlight, thick outline, readable at 48 px, no text"),
    ("AST-UI-047-ICON-THREAD", "Icon - Keepsake Thread", "Icon", "96x96 px, transparent PNG", "Default", "SCR-SHOP-01, SCR-TUTORIAL-01, SCR-JOURNAL-01",
     "small glowing teal thread loop threaded through a brass star pin, thick outline, readable at 48 px, no text"),
    ("AST-UI-048-ICON-ORDER", "Icon - restoration order", "Icon", "96x96 px, transparent PNG", "Default", "SCR-SHOP-01, SCR-ORDER-01",
     "simple cream paper order tag tied with brass twine and a small clock emboss, thick outline, readable at 48 px, no text"),
    ("AST-UI-049-ICON-DRAWER", "Icon - parts drawer", "Icon", "96x96 px, transparent PNG", "Default", "SCR-SHOP-01, SCR-TUTORIAL-01",
     "simple small wooden drawer with a round brass pull and a tiny glowing fragment peeking out, thick outline, readable at 48 px, no text"),
    ("AST-UI-050-ICON-UPGRADE", "Icon - shop upgrade", "Icon", "96x96 px, transparent PNG", "Default", "SCR-ATRIUM-01, SCR-UPGRADE-01",
     "simple brass lamp with a small teal sparkle above it, thick rounded outline, readable at 48 px, no text"),
    ("AST-UI-051-ICON-053-INFO", "Icon - info", "Icon", "96x96 px, transparent PNG", "Default", "SCR-SETTINGS-01, SCR-PRIVACY-01",
     "simple brass circle with a dark walnut lowercase i-like info glyph made of a dot and rounded bar (shape only, no readable text), thick outline, readable at 48 px"),
    ("AST-UI-052-ICON-EYE", "Icon - high contrast / visibility", "Icon", "96x96 px, transparent PNG", "Default", "SCR-SETTINGS-01",
     "simple stylised brass eye with a dark walnut pupil and cream highlight, thick rounded outline, readable at 48 px, no text"),
]
# Fix the info icon ID (kept as a stable, typo-free ID in output).
UI_SPECS = [tuple(("AST-UI-051-ICON-INFO",) + s[1:] if s[0] == "AST-UI-051-ICON-053-INFO" else s) for s in UI_SPECS]


def _ui_prompt(spec: tuple) -> str:
    aid, name, typ, size, state, used, subject = spec
    is_icon = typ == "Icon" or aid == "AST-UI-030-ICON-APP"
    look = ("Icon style: bold rounded 6 px dark walnut outline #231A14, simple readable silhouette at 48 px, "
            "top-left highlight and bottom-right shade, minimal inner detail; " if is_icon else "")
    if aid == "AST-UI-030-ICON-020":
        look = ""
    composition = ("single centered icon on a transparent 96x96 canvas with 8% margin, no text" if is_icon
                   else "one UI element centered with its full bounds visible, no placeholder labels inside")
    if aid.startswith("AST-UI-030"):
        composition = "square 512x512 opaque app icon composition, simple bold silhouette, no text, no rounded-mask baked in"
    output = f"{size}; transparent PNG" + (", 9-slice as specified" if "9-slice" in typ else "") + "; import as Sprite (2D and UI); bilinear; no mipmaps."
    return (f"UI asset for the cozy merge puzzle game Antique Shop Merge — The Shop of Forgotten Things, state '{state}': {subject}. "
            f"Used in {used}. Style: {STYLE_ADJ} storybook style; {look}{LOOK} Palette: {PALETTE}. "
            f"Composition: {composition} Output: {output}")


# ------------------------------------------------------------------ environment assets
ENV_SPECS = [
    ("AST-ENV-001", "CH-01 far layer - rain-streaked shop window", "far", "CH-01", "1080x1920", "2D layered backdrop", "SCR-SHOP-01, SCR-MENU-01, SCR-ATRIUM-01",
     "far background layer seen through the front-room window: Lantern Quay rooftops in soft rain-blue dusk, glowing warm windows, a distant clock tower and canal bridge; low contrast and slightly desaturated so the board and UI stay readable"),
    ("AST-ENV-002", "CH-01 mid layer - front room walls", "mid", "CH-01", "1080x1920", "2D layered backdrop with alpha", "SCR-SHOP-01, SCR-MENU-01, SCR-ATRIUM-01",
     "mid background layer: the Front Room of Voss & Ember, aged plaster walls, tall walnut shelving with empty brass-tagged shelf slots, a shop sign plaque left blank, warm dusty light from the left window; center kept calm for the 7x9 board overlay"),
    ("AST-ENV-003", "CH-01 near layer - counter and lamps", "near", "CH-01", "1080x1920", "2D layered foreground with alpha", "SCR-SHOP-01, SCR-ATRIUM-01",
     "near depth layer: the shop counter along the bottom and side edges, a brass counter bell, stacked repair boxes, two hanging brass lamps with soft glow, dust sheets; leave the central 72% unobstructed for UI"),
    ("AST-ENV-004", "CH-01 foreground layer - dust and rain", "foreground", "CH-01", "1080x1920", "2D layered foreground with alpha", "SCR-SHOP-01, SCR-MENU-01",
     "foreground atmosphere layer: sparse floating dust motes, tiny rain droplets on glass at the left edge, one small hanging brass shop bell at the top-right; low opacity, never covers the board center"),
    ("AST-ENV-005", "CH-02 far layer - Listening Room window", "far", "CH-02", "1080x1920", "2D layered backdrop", "SCR-SHOP-01, SCR-ATRIUM-01",
     "far background layer: a rain-blue window at night with soft candle reflections, silhouettes of canal roofs beyond, and faint musical staff lines etched on the glass"),
    ("AST-ENV-006", "CH-02 mid layer - Listening Room walls", "mid", "CH-02", "1080x1920", "2D layered backdrop with alpha", "SCR-SHOP-01, SCR-ATRIUM-01",
     "mid background layer: Listening Room in burgundy, oak and warm candle-gold, shelves holding empty instrument stands and blank record sleeves, framed sheet music with abstract notation, central area calm and uncluttered"),
    ("AST-ENV-007", "CH-02 near layer - gramophone and music stands", "near", "CH-02", "1080x1920", "2D layered foreground with alpha", "SCR-SHOP-01, SCR-ATRIUM-01",
     "near depth layer: a gramophone table with a brass morning-glory horn at the left, two music stands and a velvet chair at the edges, folded sheet music; keep the central 72% clear for UI"),
    ("AST-ENV-008", "CH-02 foreground layer - candle motes", "foreground", "CH-02", "1080x1920", "2D layered foreground with alpha", "SCR-SHOP-01",
     "foreground atmosphere layer: a few warm candle motes, soft golden specks, one curled sheet-music page corner at the bottom edge; low opacity, never covers the center"),
    ("AST-ENV-009", "CH-03 far layer - stairwell window", "far", "CH-03", "1080x1920", "2D layered backdrop", "SCR-SHOP-01, SCR-ATRIUM-01",
     "far background layer: tall stairwell window with rain outside, deep teal evening shadows and a faint warm lantern glow from below, geometric stair rail silhouette"),
    ("AST-ENV-010", "CH-03 mid layer - House of Echoes cabinets", "mid", "CH-03", "1080x1920", "2D layered backdrop with alpha", "SCR-SHOP-01, SCR-ATRIUM-01",
     "mid background layer: the House of Echoes, walls lined with tall archive cabinets, empty brass-tagged drawers, aged parchment labels left blank, several hanging brass lanterns with warm pools of light; calm center for the board"),
    ("AST-ENV-011", "CH-03 near layer - writing desk and projector table", "near", "CH-03", "1080x1920", "2D layered foreground with alpha", "SCR-SHOP-01, SCR-ATRIUM-01",
     "near depth layer: a slanted writing desk and a small glass-plate projector on a side table at the lower edges, folded map, brass inkwell, an unlit lantern; keep the central 72% clear"),
    ("AST-ENV-012", "CH-03 foreground layer - dust and light thread", "foreground", "CH-03", "1080x1920", "2D layered foreground with alpha", "SCR-SHOP-01",
     "foreground atmosphere layer: drifting dust motes and one thin soft ribbon of teal-gold light crossing an upper corner, a hanging key on a red thread at the far right; low opacity"),
    ("AST-ENV-013", "CH-04 far layer - glass dome dawn sky", "far", "CH-04", "1080x1920", "2D layered backdrop", "SCR-SHOP-01, SCR-ATRIUM-01, SCR-EPILOGUE-01",
     "far background layer: dawn sky seen through a great glass dome, soft rose and gold clouds, distant rooftops of Alderwick, thin rain streaks clearing; luminous but low-contrast behind UI"),
    ("AST-ENV-014", "CH-04 mid layer - Atrium curved walls", "mid", "CH-04", "1080x1920", "2D layered backdrop with alpha", "SCR-SHOP-01, SCR-ATRIUM-01, SCR-EPILOGUE-01",
     "mid background layer: the Atrium under a glass dome, curved museum-green walls, a ring of empty walnut display cabinets with brass tags left blank, glass-dome ribs and hanging warm pendant lamps; center kept calm for the board"),
    ("AST-ENV-015", "CH-04 near layer - cabinet ring and pedestal", "near", "CH-04", "1080x1920", "2D layered foreground with alpha", "SCR-SHOP-01, SCR-ATRIUM-01, SCR-EPILOGUE-01",
     "near depth layer: curved edges of the cabinet ring and the base of a central round pedestal at the bottom, small brass plaques left blank, potted fern at the far right; keep the central 72% clear for UI"),
    ("AST-ENV-016", "CH-04 foreground layer - pollen and rain sparkle", "foreground", "CH-04", "1080x1920", "2D layered foreground with alpha", "SCR-SHOP-01, SCR-EPILOGUE-01",
     "foreground atmosphere layer: soft pollen/dust motes catching dawn light, sparse rain sparkles outside the dome, two drifting paper petals; very low opacity, never covers the board center"),
]


def _env_prompt(spec: tuple) -> str:
    aid, name, layer, chapter, size, typ, used, subject = spec
    ch = get_chapter(chapter)
    prompt = (f"Background art for the cozy merge puzzle game Antique Shop Merge — The Shop of Forgotten Things, chapter {ch['id']} '{ch['title']}' ({ch['room']}): "
              f"{subject}. This is the '{layer}' depth layer of a 4-layer parallax stage. "
              f"Style: {STYLE_ADJ} storybook style; painterly 2D illustration with soft depth, lower contrast and less detail than UI, no characters; "
              f"{LOOK} Light: {ch['light']}. Palette: {ch['palette']} plus warm brass highlight and ink outline #231A14. "
              f"Composition: portrait 1080x1920 full-bleed layer; obey the parallax role (far = simple, low contrast; mid = room architecture; near = edge props only; "
              f"foreground = sparse transparent atmosphere); keep the central 72% calm and readable under a 7x9 board and UI panels; no text, no labels, no watermark. "
              f"Output: 1080x1920 px PNG" + (" with alpha" if layer != "far" else ", opaque") + f"; 100 PPU; trilinear filter; no mipmaps; atlas ENV-{chapter.replace('-', '')}.")
    accept = [f"Layer reads as {layer} for {chapter} '{ch['title']}'", "Central 72% calm enough for the board overlay",
              "Palette and lighting match chapter tokens", "No characters, text, or baked UI", "Seams and edges tile cleanly at 1080x1920"]
    return prompt, NEG_BASE, accept


# ------------------------------------------------------------------ characters
CHARACTERS = [
    ("CAST-01", "AST-CHAR-001", "Elliot Voss", "Elliot", "kind 24-year-old man with tousled dark brown hair, warm hazel eyes, an olive canvas apron over a cream rolled-sleeve shirt, and a small brass magnifying glass in his chest pocket", "curious, slightly uncertain half-smile, shoulders relaxed", "SCR-STORY-01, SCR-MEMORY-01, SCR-JOURNAL-01, SCR-EPILOGUE-01"),
    ("CAST-02", "AST-CHAR-002", "Nell Quill", "Nell", "capable 62-year-old bookbinder with silver-streaked auburn hair in a loose bun, round spectacles, a forest-green cardigan, a tea towel over one shoulder, and a ring of brass keys at her waist", "dry, fond half-smile, one eyebrow lifted", "SCR-STORY-01, SCR-MEMORY-01, SCR-JOURNAL-01, SCR-EPILOGUE-01"),
    ("CAST-03", "AST-CHAR-003", "Toby Fenwick", "Toby", "lanky 17-year-old courier with curly black hair, freckles, a mustard rain jacket, a canvas satchel strap, and a brass bike bell on his collar", "bright open grin, a little out of breath", "SCR-STORY-01, SCR-MEMORY-01, SCR-JOURNAL-01, SCR-EPILOGUE-01"),
    ("CAST-04", "AST-CHAR-004", "Iris Vale", "Iris", "composed 54-year-old museum curator with a silver bob, dark brown skin, round gold spectacles, a plum blazer over a cream blouse, and a tiny enamel swallow brooch", "calm, thoughtful expression with a guarded warmth", "SCR-STORY-01, SCR-MEMORY-01, SCR-JOURNAL-01, SCR-EPILOGUE-01"),
    ("CAST-05", "AST-CHAR-005", "Elias Voss", "Elias", "warm 72-year-old man with silver hair and a neatly trimmed beard, round brass-rimmed glasses, a tobacco tweed coat, a faded teal scarf, and a leather satchel strap", "gentle tired smile, rain on his shoulders, eyes crinkled", "SCR-EPILOGUE-01, SCR-STORY-01, SCR-CHAPTER-01"),
    ("CAST-06", "AST-CHAR-006", "Ada Voss", "Ada", "gentle 68-year-old woman with short white curls, warm brown eyes, a rose cardigan, and a brass clockmaker's loupe on a ribbon", "steady warm smile, faint translucent teal-gold shimmer at the edges of her silhouette", "SCR-STORY-01, SCR-MEMORY-01, SCR-JOURNAL-01"),
]


def _char_prompt(char: tuple, expression: str) -> str:
    cid, aid, full, short, identity, expr_note, used = char
    warm = expression == "warm"
    expr = ("soft warm smile, eyes bright with affection, open posture" if warm else expr_note)
    return (f"Character bust portrait for the story-driven game Antique Shop Merge — The Shop of Forgotten Things: {short} ({full}). "
            f"Identity tokens (repeat in every image): {identity}. Expression: {expr}. "
            f"Composition: waist-up 3/4 portrait, face centered in the upper third, warm eye contact, hands visible if natural, single figure, transparent background, no props beyond identity tokens, no text. "
            f"Style: {STYLE_ADJ} storybook illustration; {LOOK} Palette: {PALETTE}, plus character-specific colors from the identity tokens. "
            f"Output: 768x768 px transparent PNG, pivot center; 100 PPU; bilinear; no mipmaps; character atlas CHAR-{aid[-3:]}.")


# ------------------------------------------------------------------ VFX, tutorial, store
VFX_SPECS = [
    ("AST-VFX-001", "Merge spark", "256x256", "SCR-SHOP-01", "small five-point warm brass spark with three tiny rays and a cream core, transparent background, centered, no object"),
    ("AST-VFX-002", "Dust puff", "256x256", "SCR-SHOP-01, SCR-ATRIUM-01", "soft three-lobe beige dust puff with two tiny motes, low contrast, transparent background, centered"),
    ("AST-VFX-003", "Brass glint", "256x256", "SCR-SHOP-01, SCR-MEMORY-01", "clean four-point brass star glint with a soft cream halo, transparent background, centered, no object"),
    ("AST-VFX-004", "Memory petal", "256x256", "SCR-MEMORY-01, SCR-JOURNAL-01", "single cream paper petal with a blush-rose edge and a thin teal vein, gentle curve, transparent background, centered"),
    ("AST-VFX-005", "Patina coin", "128x128", "SCR-SHOP-01, SCR-ATRIUM-01", "round patina-teal token with a raised brass leaf-and-clock emblem, bright top-left highlight, transparent background, centered, no text"),
    ("AST-VFX-006", "Chapter ribbon burst", "512x512", "SCR-CHAPTER-01, SCR-FINAL-01", "radiating arc of five paper ribbon strips in brass, cream, teal and rose, small dust motes, no full-screen flash, transparent background, centered"),
    ("AST-VFX-007", "Rain shimmer", "512x512", "SCR-EPILOGUE-01, SCR-STORY-01", "soft diagonal rain streaks and tiny glass reflections in pale blue-cream, low opacity, transparent background, no scene"),
]
TUT_SPECS = [
    ("AST-TUT-001-HAND", "Tutorial hand", "256x256", "SCR-TUTORIAL-01", "friendly rounded pointing hand glove in cream with a brass cuff and teal seam, index finger extended, simple soft shading, transparent background, centered, no text"),
    ("AST-TUT-002-ARROW", "Tutorial arrow", "256x256", "SCR-TUTORIAL-01", "curved dashed guide arrow in cream and brass with a rounded arrowhead and small teal dots at the tail, thick outline, transparent background, centered, no text"),
]
STORE_SPECS = [
    ("AST-STORE-001", "Store feature graphic", "1024x500 px, opaque PNG", "All store listings",
     "wide store feature graphic: the cozy Voss & Ember antique shop window at dusk with a glowing brass mantel clock, a music box and a camera on display, teal thread of memory curling toward a glass-domed museum in the distance, title area left clear at the left third (no baked lettering)"),
    ("AST-STORE-002", "Store key art", "1920x1080 px, opaque PNG", "Store listing, press kit",
     "landscape key art: Elliot standing at the restored shop counter holding a glowing antique camera, surrounded by shelves of restored antiques, warm lamp light, a paper trail of memory threads leading to the Atrium dome, no baked text"),
    ("AST-STORE-003", "Press cover", "1200x630 px, opaque PNG", "Press kit, website",
     "press cover image: close-up of hands mending a walnut mantel clock on a wooden workbench, brass gears and a teal Keepsake Thread glowing between them, soft storybook shallow depth, no faces, no text"),
    ("AST-STORE-004", "Trailer thumbnail", "1280x720 px, opaque PNG", "Preview video thumbnail",
     "preview video thumbnail: split composition of the dusty shop on the left and the glowing restored Atrium museum on the right, a brass clock and teal thread at the center seam, eye-catching warm contrast, no text"),
]


def _simple_visual_prompt(prefix: str, used: str, subject: str, size: str, output: str, palette: str = PALETTE) -> str:
    return (f"{prefix} for the cozy merge puzzle game Antique Shop Merge — The Shop of Forgotten Things: {subject}. "
            f"Used in {used}. Style: {STYLE_ADJ} storybook style; {LOOK} Palette: {palette}. "
            f"Composition: single centered subject with safe margins, transparent background, no text, no watermark, no UI frame. "
            f"Output: {size} px {output}; 100 PPU; bilinear; no mipmaps.")


def build_asset_inventory() -> list[dict]:
    """Return all generated visual asset rows (256 outputs)."""
    rows: list[dict] = []
    # 160 antique item assets
    for antique in ANTIQUES:
        for item in items_for(antique):
            aid = "AST-" + item["id"].replace("ITM-", "ITM-")  # AST-ITM-ANT01-A1
            prompt, neg, accept = _item_prompt(antique, item)
            rows.append({
                "id": aid, "name": f"{antique['name']} - {item['name']} ({item['role']})", "category": "Item",
                "type": "Gameplay item sprite", "purpose": f"Board item for {antique['id']} ({item['role']})",
                "dimension": "2.5D", "representation": "sprite", "format": "PNG", "size": "256x256 px",
                "pivot": "center", "import_settings": "Sprite (2D and UI); 100 PPU; bilinear; no mipmaps; atlas ITM-" + antique["id"].replace("-", ""),
                "variants": [item["role"]], "licence": LICENCE_ORIGINAL, "source": "Generated/commissioned original",
                "slicing_or_atlas": "ITM-" + antique["id"].replace("-", ""), "sorting_or_occlusion": "Sorting Order 20; board layer; never overlaps popups",
                "acceptance": accept, "used_in": "SCR-SHOP-01, SCR-ORDER-01, SCR-MEMORY-01, SCR-JOURNAL-01, SCR-ATRIUM-01",
                "prompt": prompt, "negative": neg, "atlas": "ITM-" + antique["id"].replace("-", ""),
                "gameplay_id": item["id"], "antique_id": antique["id"],
            })
    # Shared thread asset
    prompt, neg, accept = _thread_prompt()
    rows.append({
        "id": "AST-ITM-THREAD-01", "name": "Keepsake Thread - shared key item", "category": "Item",
        "type": "Gameplay item sprite", "purpose": "Shared Keepsake Thread produced by linked drawers",
        "dimension": "2.5D", "representation": "sprite", "format": "PNG", "size": "256x256 px", "pivot": "center",
        "import_settings": "Sprite (2D and UI); 100 PPU; bilinear; no mipmaps; atlas ITM-SHARED",
        "variants": ["Tier 0 key item"], "licence": LICENCE_ORIGINAL, "source": "Generated/commissioned original",
        "slicing_or_atlas": "ITM-SHARED", "sorting_or_occlusion": "Sorting Order 20; board layer",
        "acceptance": accept, "used_in": "SCR-SHOP-01, SCR-ORDER-01, SCR-JOURNAL-01", "prompt": prompt, "negative": neg,
        "atlas": "ITM-SHARED", "gameplay_id": THREAD["id"], "antique_id": "SHARED",
    })
    # 55 UI assets
    for spec in UI_SPECS:
        aid, name, typ, size, state, used, subject = spec
        prompt = _ui_prompt(spec)
        neg = ", ".join([NEG_BASE, "readable label text baked into the frame, placeholder pseudo-copy, missing state styling"])
        rows.append({
            "id": aid, "name": name, "category": "UI", "type": typ,
            "purpose": f"UI component '{name}' in state {state}", "dimension": "2.5D",
            "representation": "ui" if typ != "Icon" and typ != "App icon" else "sprite", "format": "PNG",
            "size": size.split(",")[0].strip(), "pivot": "center", "import_settings": "Sprite (2D and UI); 100 PPU; bilinear; no mipmaps; atlas UI-" + ("ICON" if "ICON" in aid else "FRAME"),
            "variants": [state], "licence": LICENCE_ORIGINAL, "source": "Generated/commissioned original",
            "slicing_or_atlas": "UI-" + ("ICONS" if "ICON" in aid else "FRAMES"),
            "sorting_or_occlusion": "Screen-Space Overlay Canvas; UI layer per screen; blocks input only while modal popup",
            "acceptance": [f"Matches state '{state}'", "Exact dimensions and 9-slice borders" if "9-slice" in typ else "Exact dimensions and transparent corners",
                           "Palette and 2.5D lighting tokens match", "No baked label text" if typ != "App icon" else "Readable at 48 px",
                           "Top-left light; 8 px UI bevel or 4 px icon outline"],
            "used_in": used, "prompt": prompt, "negative": neg,
            "atlas": "UI-" + ("ICONS" if "ICON" in aid else "FRAMES"),
        })
    # 16 ENV assets
    for spec in ENV_SPECS:
        prompt, neg, accept = _env_prompt(spec)
        aid, name, layer, chapter, size, typ, used, subject = spec
        rows.append({
            "id": aid, "name": name, "category": "Environment", "type": typ,
            "purpose": f"{chapter} {layer} parallax layer", "dimension": "2.5D", "representation": "sprite", "format": "PNG",
            "size": size, "pivot": "center", "import_settings": "Sprite (Default); 100 PPU; trilinear; no mipmaps; max size 2048; atlas ENV-" + chapter.replace("-", ""),
            "variants": [f"{chapter} {layer}"], "licence": LICENCE_ORIGINAL, "source": "Generated/commissioned original",
            "slicing_or_atlas": "ENV-" + chapter.replace("-", ""),
            "sorting_or_occlusion": f"Backdrop sorting order {dict(far=0, mid=10, near=15, foreground=30)[layer]}",
            "acceptance": accept, "used_in": used, "prompt": prompt, "negative": neg,
            "atlas": "ENV-" + chapter.replace("-", ""),
        })
    # 12 CHAR assets
    for char in CHARACTERS:
        for expression, exp_label in (("neutral", "Neutral"), ("warm", "Warm")):
            aid = f"{char[1]}-{expression.upper()}"
            prompt = _char_prompt(char, expression)
            rows.append({
                "id": aid, "name": f"{char[2]} - {exp_label} portrait", "category": "Character",
                "type": "Character portrait", "purpose": f"{char[2]} story/journal portrait ({expression})",
                "dimension": "2.5D", "representation": "sprite", "format": "PNG", "size": "768x768 px", "pivot": "center",
                "import_settings": "Sprite (2D and UI); 100 PPU; bilinear; no mipmaps; character atlas CHAR-" + char[1][-3:],
                "variants": [expression], "licence": LICENCE_ORIGINAL, "source": "Generated/commissioned original",
                "slicing_or_atlas": "CHAR-" + char[1][-3:], "sorting_or_occlusion": "Story/Journal UI layer; portrait sits behind text card",
                "acceptance": [f"Identity matches {char[2]} tokens", f"Expression reads as {exp_label.lower()}",
                               "Transparent background and chest-up framing", "No text or extra limbs", "Top-left light; palette matches"],
                "used_in": char[6], "prompt": prompt, "negative": ", ".join([NEG_BASE, "extra characters, speech bubbles, text, changing outfit"]),
                "atlas": "CHAR-" + char[1][-3:], "character_id": char[0],
            })
    # 7 VFX
    for aid, name, size, used, subject in VFX_SPECS:
        prompt = _simple_visual_prompt("VFX sprite", used, subject, size,
                                       f"transparent PNG; pivot center; 100 PPU; bilinear; no mipmaps")
        rows.append({
            "id": aid, "name": name, "category": "VFX", "type": "VFX sprite", "purpose": name, "dimension": "2.5D",
            "representation": "vfx", "format": "PNG", "size": f"{size} px", "pivot": "center",
            "import_settings": "Sprite (2D and UI); 100 PPU; bilinear; no mipmaps; VFX atlas", "variants": ["single frame"],
            "licence": LICENCE_ORIGINAL, "source": "Generated/commissioned original", "slicing_or_atlas": "VFX",
            "sorting_or_occlusion": "Sorting Order 60; particles above board, below popups",
            "acceptance": ["Transparent background", "Centered and readable at 50% scale", "No full-screen white flash", "Palette matches reward steps"],
            "used_in": used, "prompt": prompt, "negative": ", ".join([NEG_BASE, "full scene, text, object art"]), "atlas": "VFX",
        })
    # 2 TUT
    for aid, name, size, used, subject in TUT_SPECS:
        prompt = _simple_visual_prompt("Tutorial UI sprite", used, subject, size, "transparent PNG; pivot center; bilinear; no mipmaps")
        rows.append({
            "id": aid, "name": name, "category": "Tutorial", "type": "Tutorial sprite", "purpose": name, "dimension": "2.5D",
            "representation": "ui", "format": "PNG", "size": f"{size} px", "pivot": "center",
            "import_settings": "Sprite (2D and UI); 100 PPU; bilinear; no mipmaps; TUT atlas", "variants": ["default"],
            "licence": LICENCE_ORIGINAL, "source": "Generated/commissioned original", "slicing_or_atlas": "TUT",
            "sorting_or_occlusion": "Sorting Order 80; tutorial overlay above board, below modal popups",
            "acceptance": ["Reads at 64 px", "High contrast on dark felt and paper", "No text", "Top-left light"],
            "used_in": used, "prompt": prompt, "negative": ", ".join([NEG_BASE, "realistic hand, text, cursor arrow"]), "atlas": "TUT",
        })
    # 4 STORE
    for aid, name, size, used, subject in STORE_SPECS:
        prompt = _simple_visual_prompt("Store artwork", used, subject, size.replace(" px, opaque PNG", ""),
                                       "opaque PNG; sRGB; bilinear; no mipmaps", palette=PALETTE + ", dawn-gold #E8C27A, rain-blue #5B7C99")
        rows.append({
            "id": aid, "name": name, "category": "Store", "type": "Store and launch artwork", "purpose": name,
            "dimension": "2.5D", "representation": "other", "format": "PNG", "size": size, "pivot": "center",
            "import_settings": "Not imported at runtime; sRGB PNG; bilinear; exported per store spec", "variants": ["default"],
            "licence": LICENCE_ORIGINAL, "source": "Generated/commissioned original", "slicing_or_atlas": "N/A",
            "sorting_or_occlusion": "N/A", "acceptance": ["Meets exact store dimensions", "No text baked in (copy added in store listing)",
                                                             "Shows only real game themes and assets", "Safe crop at thumbnail size"],
            "used_in": used, "prompt": prompt, "negative": ", ".join([NEG_BASE, "fake review badges, price tags, platform logos, text"]), "atlas": "N/A",
        })
    return rows


def counts() -> dict:
    inv = build_asset_inventory()
    by_cat: dict[str, int] = {}
    for a in inv:
        by_cat[a["category"]] = by_cat.get(a["category"], 0) + 1
    return {"total": len(inv), "by_category": by_cat}


if __name__ == "__main__":
    import json
    c = counts()
    print(json.dumps(c, indent=2))
    ids = [a["id"] for a in build_asset_inventory()]
    assert len(ids) == len(set(ids)), "duplicate asset IDs"
