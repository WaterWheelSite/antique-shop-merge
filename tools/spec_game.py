#!/usr/bin/env python3
"""Authoritative game content spec for Antique Shop Merge — The Shop of Forgotten Things."""
from __future__ import annotations

GAME_TITLE = "Antique Shop Merge — The Shop of Forgotten Things"
GAME_SLUG = "antique-shop-merge"
REPO = "https://github.com/WaterWheelSite/antique-shop-merge"
DATE = "2026-12-30"

CHAPTERS = [
    {
        "id": "CH-01",
        "title": "Dust & Brass",
        "room": "The Front Room",
        "active_slots": 1,
        "mechanic": "MECH-001",
        "mechanic_name": "Merge & Mend",
        "palette": "warm walnut #5A3825, tarnished brass #B08D57, dusty cream #E8D8BD, rain-blue #5B7C99",
        "light": "late-afternoon amber through rain-streaked shop glass",
    },
    {
        "id": "CH-02",
        "title": "The Listening Room",
        "room": "The Listening Room",
        "active_slots": 2,
        "mechanic": "MECH-002",
        "mechanic_name": "Two Restoration Drawers",
        "palette": "burgundy #6B2E3F, warm oak #7A4E2D, piano-ivory #EDE0C8, candle-gold #E0A84B",
        "light": "soft candle and gramophone-lamp glow across velvet and sheet music",
    },
    {
        "id": "CH-03",
        "title": "The House of Echoes",
        "room": "The House of Echoes",
        "active_slots": 2,
        "mechanic": "MECH-003",
        "mechanic_name": "Keepsake Thread",
        "palette": "deep teal #2F5D62, aged parchment #E6D5B3, brass #C9A45C, plum #6B3F57",
        "light": "cool stairwell light with warm brass lantern pools and drifting dust motes",
    },
    {
        "id": "CH-04",
        "title": "The Museum of Memories",
        "room": "The Atrium",
        "active_slots": 3,
        "mechanic": "MECH-004",
        "mechanic_name": "Three Drawers & Legacy Assembly",
        "palette": "museum green #355C55, glass-dome gold #E0C27A, mahogany #5A2E24, dawn rose #E8A6A0",
        "light": "clear dawn light through a glass dome with long soft shadows and floating dust",
    },
]

# Each antique: two repair lanes (A frame/case, B mechanism/detail) of three tiers.
# Standard orders: A3 + B3 -> F. Linked orders: A3 + B3 -> U; U + Thread -> F.
# ANT-20 (legacy): A/B -> U1 + Thread -> S1; C/D -> U2 + Thread -> S2; S1 + S2 -> F.
ANTIQUES = [
    {
        "id": "ANT-01", "chapter": "CH-01", "order": 1, "type": "standard",
        "name": "The 5:10 Mantel Clock", "final_name": "5:10 Mantel Clock",
        "owner": "Thomas Vale", "recipient": "Iris Vale", "base_patina": 10, "clean_taps": 8,
        "beat": "STB-002",
        "palette": "walnut brown #6B4226, brass #E0A84B, dial cream #F4E7CE, rain-blue #5B7C99",
        "motif": "round cream clock dial with Roman numerals, small brass finial, thin rain-streak enamel accents",
        "lanes": [
            {"key": "A", "names": ["Cracked Walnut Case", "Repaired Case", "Mantel Clock Case"]},
            {"key": "B", "names": ["Tarnished Gear", "Gear Pair", "Clock Movement"]},
        ],
        "u_name": None, "final_item": "ITM-ANT01-F",
        "story": "Thomas Vale stopped this clock at 5:10 so he would never miss the 5:10 again. Inside the case: 'For Iris — wait for me at the platform.'",
    },
    {
        "id": "ANT-02", "chapter": "CH-01", "order": 2, "type": "standard",
        "name": "The Paper Moon Music Box", "final_name": "Paper Moon Music Box",
        "owner": "Lily Chen", "recipient": "June Chen", "base_patina": 10, "clean_taps": 8,
        "beat": "STB-003",
        "palette": "cherrywood #7A4E2D, paper-gold #F2C879, moon-blue #8FA9C9, rose #E58C8A",
        "motif": "crescent-moon lid inlay, folded paper stars, tiny hand crank, a small comb of silver tines",
        "lanes": [
            {"key": "A", "names": ["Chipped Music Box Lid", "Fitted Lid", "Paper Moon Case"]},
            {"key": "B", "names": ["Bent Tine", "Tuned Comb", "Music Cylinder"]},
        ],
        "u_name": None, "final_item": "ITM-ANT02-F",
        "story": "Lily Chen sent this melody to her sister June, who left on the last boat before the canal froze. Thirty years later, June hums it back without knowing why.",
    },
    {
        "id": "ANT-03", "chapter": "CH-01", "order": 3, "type": "standard",
        "name": "The Bellows Camera", "final_name": "Bellows Camera",
        "owner": "Ada Voss", "recipient": "Elliot & Elias Voss", "base_patina": 10, "clean_taps": 8,
        "beat": "STB-004",
        "palette": "charcoal #3F3A36, leather #8A5A3C, brass #C9B18A, glass-teal #6FA3A0",
        "motif": "accordion bellows, large round lens, small salt-marsh reed charm tied to the strap, folded tripod foot",
        "lanes": [
            {"key": "A", "names": ["Torn Bellows", "Patched Bellows", "Camera Body"]},
            {"key": "B", "names": ["Cloudy Lens", "Polished Lens", "Lens Assembly"]},
        ],
        "u_name": None, "final_item": "ITM-ANT03-F",
        "story": "Ada Voss photographed the Salt Marsh Expedition with Elias laughing beside her. On the back: 'We don't keep what's valuable, Elliot. We keep what's unfinished.'",
    },
    {
        "id": "ANT-04", "chapter": "CH-01", "order": 4, "type": "standard",
        "name": "The Kettle That Sang", "final_name": "Kettle That Sang",
        "owner": "Samuel Okoro", "recipient": "Beatrice Okoro", "base_patina": 10, "clean_taps": 8,
        "beat": "STB-005",
        "palette": "copper #B5683A, brass #E0A84B, enamel green #3D4A44, steam-cream #F4E7CE",
        "motif": "round copper kettle, curved spout with a little whistle cap, dark bakelite handle, tiny heart-shaped steam vent",
        "lanes": [
            {"key": "A", "names": ["Dented Kettle Body", "Beaten Copper Body", "Copper Kettle"]},
            {"key": "B", "names": ["Loose Whistle Cap", "Fitted Whistle", "Singing Spout"]},
        ],
        "u_name": None, "final_item": "ITM-ANT04-F",
        "story": "Samuel Okoro repaired this kettle to ask Beatrice to marry him; she said yes before the water boiled. The note inside: 'Kettle's yours. So am I.'",
    },
    {
        "id": "ANT-05", "chapter": "CH-01", "order": 5, "type": "standard",
        "name": "The Blue Ribbon Locket", "final_name": "Blue Ribbon Locket",
        "owner": "Mara Nadir", "recipient": "Sana Nadir", "base_patina": 10, "clean_taps": 8,
        "beat": "STB-006",
        "palette": "silver #C7CCD4, ribbon-blue #4F7FB0, portrait-warm #E8C9A0, cream #F4E7CE",
        "motif": "oval silver locket, blue enamel ribbon, tiny hinged portrait frame with a warm painted face silhouette",
        "lanes": [
            {"key": "A", "names": ["Scratched Silver Case", "Polished Locket Case", "Locket Shell"]},
            {"key": "B", "names": ["Faded Portrait", "Restored Portrait", "Portrait Hinge"]},
        ],
        "u_name": None, "final_item": "ITM-ANT05-F",
        "story": "Mara Nadir left her locket for a daughter too young to remember her face. Sana has kept the same smile in every class photo since.",
    },
    {
        "id": "ANT-06", "chapter": "CH-02", "order": 6, "type": "standard",
        "name": "The Heartwood Violin", "final_name": "Heartwood Violin",
        "owner": "Anton Rusk", "recipient": "Mira Rusk", "base_patina": 10, "clean_taps": 8,
        "beat": "STB-009",
        "palette": "spruce-amber #8B4A2B, ebony #3B2417, maple #E8D3A2, string-ivory #D9C7A7",
        "motif": "curled violin scroll, f-holes, four fine strings, heart-shaped wood grain on the lower bout",
        "lanes": [
            {"key": "A", "names": ["Cracked Spruce Belly", "Fitted Belly", "Violin Body"]},
            {"key": "B", "names": ["Unstrung Neck", "Carved Neck", "String Assembly"]},
        ],
        "u_name": None, "final_item": "ITM-ANT06-F",
        "story": "Anton Rusk built this violin for his son Pavel, who left the same week it was finished. Pavel's granddaughter Mira plays the first note; the room seems to breathe.",
    },
    {
        "id": "ANT-07", "chapter": "CH-02", "order": 7, "type": "standard",
        "name": "The Rain Barrel Gramophone", "final_name": "Rain Barrel Gramophone",
        "owner": "Cora Bell", "recipient": "Devon Bell", "base_patina": 10, "clean_taps": 8,
        "beat": "STB-010",
        "palette": "oak #5C3A24, brass horn #D9A441, slate #2F2B2A, patina #7C9A92",
        "motif": "morning-glory brass horn, hand crank, dark vinyl grooves, painted rain droplets on the oak case",
        "lanes": [
            {"key": "A", "names": ["Warped Horn", "Reshaped Horn", "Brass Horn"]},
            {"key": "B", "names": ["Dusty Turntable", "Oiled Turntable", "Crank & Needle"]},
        ],
        "u_name": None, "final_item": "ITM-ANT07-F",
        "story": "Cora Bell recorded 'Lantern Quay' for the night shift at the canal lock. Her niece Devon finds the record still sounds like the tide coming in.",
    },
    {
        "id": "ANT-08", "chapter": "CH-02", "order": 8, "type": "standard",
        "name": "The Tin Soldier Drum", "final_name": "Tin Soldier Drum",
        "owner": "Wren Halloway", "recipient": "Owen Pike", "base_patina": 10, "clean_taps": 8,
        "beat": "STB-011",
        "palette": "toy-red #B5493C, tin #D8D2C4, navy #3E5C76, brass #E0A84B",
        "motif": "little tin soldier finial, rope tension, painted cream stars around a red drum shell, two wooden sticks crossed",
        "lanes": [
            {"key": "A", "names": ["Dented Tin Shell", "Hammered Shell", "Tin Drum Body"]},
            {"key": "B", "names": ["Slack Drumhead", "Tight Drumhead", "Tension Ropes"]},
        ],
        "u_name": None, "final_item": "ITM-ANT08-F",
        "story": "Wren Halloway left his drum for Owen, promising to return before the carnival ended. Owen kept the beat in his toy shop for fifty years; tomorrow he returns it with two tickets.",
    },
    {
        "id": "ANT-09", "chapter": "CH-02", "order": 9, "type": "standard",
        "name": "The Midnight Accordion", "final_name": "Midnight Accordion",
        "owner": "Jules Marchand", "recipient": "Celine Marchand", "base_patina": 10, "clean_taps": 8,
        "beat": "STB-012",
        "palette": "burgundy #7A2E3A, ivory keys #E8D8B8, midnight #2E3A45, bellows-paper #B8A27A",
        "motif": "pleated bellows, a short row of ivory piano keys, brass grille, small crescent-moon badge",
        "lanes": [
            {"key": "A", "names": ["Cracked Accordion Bellows", "Re-glued Bellows", "Accordion Bellows"]},
            {"key": "B", "names": ["Stuck Reed", "Tuned Reed", "Reed Board"]},
        ],
        "u_name": None, "final_item": "ITM-ANT09-F",
        "story": "Jules Marchand played this accordion for every crew that left Alderwick hungry. His granddaughter Celine sets the table for one more chair.",
    },
    {
        "id": "ANT-10", "chapter": "CH-02", "order": 10, "type": "standard",
        "name": "The Swan-Neck Harp", "final_name": "Swan-Neck Harp",
        "owner": "Elowen Pryce", "recipient": "Ada Voss", "base_patina": 10, "clean_taps": 8,
        "beat": "STB-013",
        "palette": "gilt #C9A66B, walnut #6B4226, string-cream #F4E7CE, swan-teal #7FA6A0",
        "motif": "elegant swan-neck scroll, fine gold strings, carved feather inlay along the forepillar",
        "lanes": [
            {"key": "A", "names": ["Splintered Frame", "Joined Frame", "Harp Frame"]},
            {"key": "B", "names": ["Missing String", "Restrung Set", "String Pillar"]},
        ],
        "u_name": None, "final_item": "ITM-ANT10-F",
        "story": "Elowen Pryce kept this harp for the student who never came to her final lesson. The student was Ada Voss. The song was for a boy who forgot how to sit still: Elias.",
    },
    {
        "id": "ANT-11", "chapter": "CH-03", "order": 11, "type": "linked",
        "name": "The Cartographer's Compass", "final_name": "Cartographer's Compass",
        "owner": "Edwin Marlow", "recipient": "The people of Alderwick", "base_patina": 12, "clean_taps": 9,
        "beat": "STB-016",
        "palette": "aged brass #B08D57, canal-blue #35586C, dial cream #F4E7CE, leather #8A5A3C",
        "motif": "engraved compass rose, folded map lines on the lid, needle shaped like a tiny canal boat",
        "lanes": [
            {"key": "A", "names": ["Dented Brass Case", "Burnished Case", "Compass Case"]},
            {"key": "B", "names": ["Stiff Needle", "Balanced Needle", "Compass Dial"]},
        ],
        "u_name": "Open Compass", "final_item": "ITM-ANT11-F",
        "story": "Edwin Marlow mapped a route under Lantern Quay that the old canal guides called the Thread. The needle points not north, but home.",
    },
    {
        "id": "ANT-12", "chapter": "CH-03", "order": 12, "type": "linked",
        "name": "The Cipher Writing Slope", "final_name": "Cipher Writing Slope",
        "owner": "Constance Pike", "recipient": "Nell Quill & the shop", "base_patina": 12, "clean_taps": 9,
        "beat": "STB-017",
        "palette": "mahogany #5A3825, inlay gold #D8B36A, leather green #3E5C4A, paper cream #F0E3C8",
        "motif": "slanted writing desk with a tiny hidden drawer, brass inkwell, cipher marks ruled along the edge",
        "lanes": [
            {"key": "A", "names": ["Loose Veneer Panel", "Glued Panel", "Writing Slope"]},
            {"key": "B", "names": ["Jammed Secret Drawer", "Freed Drawer", "Lock & Key"]},
        ],
        "u_name": "Open Writing Slope", "final_item": "ITM-ANT12-F",
        "story": "Constance Pike kept the first unclaimed-things ledger behind this desk. Her rule, in ink: 'Nothing is worthless once someone is willing to listen.'",
    },
    {
        "id": "ANT-13", "chapter": "CH-03", "order": 13, "type": "linked",
        "name": "The Porcelain Swallow Vase", "final_name": "Porcelain Swallow Vase",
        "owner": "Mei Lin", "recipient": "Lian", "base_patina": 12, "clean_taps": 9,
        "beat": "STB-018",
        "palette": "porcelain #F2EFE8, swallow-blue #3F7FA0, blossom-rose #E58C8A, gilt #D8B36A",
        "motif": "two swallows facing each other among plum blossoms, fine crackle glaze, slim gilded rim",
        "lanes": [
            {"key": "A", "names": ["Broken Porcelain Shard", "Joined Shard", "Vase Body"]},
            {"key": "B", "names": ["Chipped Rim", "Gilded Rim", "Swallow Motif"]},
        ],
        "u_name": "Open Swallow Vase", "final_item": "ITM-ANT13-F",
        "story": "Mei Lin fired two swallow vases; one crossed the sea with her sister, one stayed on the Quay. A letter tucked inside: 'When the swallows face each other, we are both home.'",
    },
    {
        "id": "ANT-14", "chapter": "CH-03", "order": 14, "type": "linked",
        "name": "The Lighthouse Lantern", "final_name": "Lighthouse Lantern",
        "owner": "Bram Tulley", "recipient": "Alderwick Lighthouse Trust", "base_patina": 12, "clean_taps": 9,
        "beat": "STB-019",
        "palette": "iron #3D4A52, flame-gold #E0A84B, fresnel glass #9FC6C2, rust #B5683A",
        "motif": "faceted fresnel lens, compact iron cage, small oil burner, tiny engraved wave band around the base",
        "lanes": [
            {"key": "A", "names": ["Rusted Lantern Frame", "Scraped Frame", "Lantern Body"]},
            {"key": "B", "names": ["Clouded Fresnel Lens", "Cleared Lens", "Oil Burner"]},
        ],
        "u_name": "Unlit Lantern", "final_item": "ITM-ANT14-F",
        "story": "Bram Tulley lit the lighthouse with this lantern for forty winters. A tag in his hand: 'For the shop that kept my boy's story safe.'",
    },
    {
        "id": "ANT-15", "chapter": "CH-03", "order": 15, "type": "linked",
        "name": "The Glass-Plate Projector", "final_name": "Glass-Plate Projector",
        "owner": "Ada & Elias Voss", "recipient": "Elliot Voss", "base_patina": 12, "clean_taps": 9,
        "beat": "STB-020",
        "palette": "walnut #4B3A2E, brass #D9B774, glass-blue #6E8FA8, film-red #E58C8A",
        "motif": "lantern-projector body, stack of glass slide plates, small hand crank, painted cone of dusty light",
        "lanes": [
            {"key": "A", "names": ["Cracked Wooden Hood", "Repaired Hood", "Projector Body"]},
            {"key": "B", "names": ["Brittle Film Gate", "Freed Gate", "Glass-Plate Carrier"]},
        ],
        "u_name": "Open Projector", "final_item": "ITM-ANT15-F",
        "story": "The glass slides show Elias and half of Alderwick carrying crates out of a flooded archive. They were not fleeing. They were making room for the stories to come home.",
    },
    {
        "id": "ANT-16", "chapter": "CH-04", "order": 16, "type": "linked",
        "name": "The Meridian Sundial", "final_name": "Meridian Sundial",
        "owner": "The Founders' Circle", "recipient": "Alderwick", "base_patina": 12, "clean_taps": 9,
        "beat": "STB-023",
        "palette": "warm stone #8C8478, brass #C9A45C, moss #6E8B6A, sun-cream #E7D7B4",
        "motif": "round stone pedestal, angled brass gnomon, engraved canal-meridian lines and tiny compass petals",
        "lanes": [
            {"key": "A", "names": ["Stained Stone Base", "Cleaned Base", "Sundial Pedestal"]},
            {"key": "B", "names": ["Tilted Brass Gnomon", "Aligned Gnomon", "Sundial Plate"]},
        ],
        "u_name": "Open Sundial", "final_item": "ITM-ANT16-F",
        "story": "The Founders' Circle set this sundial to mark the hour the Quay was saved from the great flood. The shadow falls on a door: the lighthouse gate.",
    },
    {
        "id": "ANT-17", "chapter": "CH-04", "order": 17, "type": "linked",
        "name": "The Steam Calliope", "final_name": "Steam Calliope",
        "owner": "Rosalie Hart", "recipient": "Pip Hart", "base_patina": 12, "clean_taps": 9,
        "beat": "STB-024",
        "palette": "carnival-red #B5493C, brass #E0A84B, navy #3E5C76, steam-cream #F0D8A8",
        "motif": "row of bright brass whistles, compact painted red boiler, tiny star pennants, curling steam puff",
        "lanes": [
            {"key": "A", "names": ["Clogged Whistle Pipe", "Cleared Pipe", "Calliope Whistles"]},
            {"key": "B", "names": ["Cracked Boiler Shell", "Patched Boiler", "Steam Chest"]},
        ],
        "u_name": "Open Calliope", "final_item": "ITM-ANT17-F",
        "story": "Rosalie Hart played this calliope to call the lost home from the fair. Her great-granddaughter Pip hears the first note and knows the route back to Alderwick.",
    },
    {
        "id": "ANT-18", "chapter": "CH-04", "order": 18, "type": "linked",
        "name": "The Whispering Typewriter", "final_name": "Whispering Typewriter",
        "owner": "Ines Vale", "recipient": "The Alderwick Courier", "base_patina": 12, "clean_taps": 9,
        "beat": "STB-025",
        "palette": "enamel black #2F3A3A, key brass #C9B18A, ribbon red #B5493C, paper #E8DCC6",
        "motif": "round glass-topped keys, carriage-return lever, red ink ribbon spools, tiny ink bottle charm",
        "lanes": [
            {"key": "A", "names": ["Rusted Key Stems", "Freed Key Stems", "Typebar Basket"]},
            {"key": "B", "names": ["Jammed Carriage", "Oiled Carriage", "Platen & Roller"]},
        ],
        "u_name": "Open Typewriter", "final_item": "ITM-ANT18-F",
        "story": "Ines Vale typed the first story about 'the shop of forgotten things' on this machine. She ended it: 'Some treasures are valuable because someone still remembers them.'",
    },
    {
        "id": "ANT-19", "chapter": "CH-04", "order": 19, "type": "linked",
        "name": "The Velvet Opera Glasses", "final_name": "Velvet Opera Glasses",
        "owner": "Iris's mother", "recipient": "Iris Vale", "base_patina": 12, "clean_taps": 9,
        "beat": "STB-026",
        "palette": "velvet plum #6B2E3F, gilt #D9B26A, lens-blue #3E5C76, pearl #F4E7CE",
        "motif": "folded opera glasses with a tasseled bridge, velvet case, tiny star-shaped screws, soft lens glint",
        "lanes": [
            {"key": "A", "names": ["Worn Velvet Barrel", "Rewrapped Barrel", "Opera Glass Barrel"]},
            {"key": "B", "names": ["Cloudy Lens", "Clarified Lens", "Hinge & Bridge"]},
        ],
        "u_name": "Open Opera Glasses", "final_item": "ITM-ANT19-F",
        "story": "Iris's mother watched every opening night from row four through these glasses. Iris lifts them to the Atrium and sees her mother's seat full of morning light.",
    },
    {
        "id": "ANT-20", "chapter": "CH-04", "order": 20, "type": "legacy",
        "name": "The Voss Family Regulator", "final_name": "Voss Family Regulator",
        "owner": "The Voss family", "recipient": "Elliot & Elias Voss", "base_patina": 25, "clean_taps": 20,
        "beat": "STB-027",
        "palette": "mahogany #5A2E24, brass #E0A84B, enamel #F4E7CE, patina teal #3F8F8A, plum #7A4B6B",
        "motif": "tall regulator clock, moon-phase dial, visible heart-shaped escapement, brass finial, engraved Voss moth emblem",
        "lanes": [
            {"key": "A", "names": ["Split Mahogany Case", "Joined Case", "Regulator Case"]},
            {"key": "B", "names": ["Broken Pendulum", "Balanced Pendulum", "Pendulum Assembly"]},
            {"key": "C", "names": ["Cracked Enamel Dial", "Restored Dial", "Regulator Dial"]},
            {"key": "D", "names": ["Worn Escapement", "Tempered Escapement", "Heart Movement"]},
        ],
        "u_name": "Open Regulator Case", "u2_name": "Open Heart Movement",
        "s1_name": "Cased Regulator", "s2_name": "Heart Movement",
        "final_item": "ITM-ANT20-F",
        "story": "The Voss Regulator's case holds Ada's final entry: 'We were never collectors. We were listeners.' / Beneath it, Elias's hand: 'Wind me at four, Elliot. I'll be home for tea.'",
    },
]

THREAD = {
    "id": "ITM-THREAD-01", "name": "Keepsake Thread",
    "palette": "teal #3F8F8A, glow #9BE8E0, gold #F2C879, cream #FFF6E5",
    "motif": "a small brass spool wound with luminous teal-gold thread, a star-shaped pin, and a loose curling end",
}

STORY_BEATS = [
    ("STB-001", "CH-01", "Opening", "SCR-STORY-01", "The deed says Voss & Ember, Antiques & Repairs. / The dust says nobody has mended anything here for twelve years."),
    ("STB-007", "CH-01", "Closing", "SCR-CHAPTER-01", "Five names. Five stories with no ending. / The shop bell rings, though the door is locked."),
    ("STB-008", "CH-02", "Opening", "SCR-STORY-01", "The Listening Room still smells of rosin and rain. / On the wall, Ada's ledger reads: 'To be mended: one hundred and twelve souls.'"),
    ("STB-014", "CH-02", "Closing", "SCR-CHAPTER-01", "Elias left twelve years ago with a caravan and a ledger of unfinished stories. / He has been returning them, one town at a time. The shop was never abandoned. It was waiting."),
    ("STB-015", "CH-03", "Opening", "SCR-STORY-01", "Upstairs, the door behind the rain opens onto Ada's House of Echoes. / Every object here is still waiting for someone to remember it."),
    ("STB-021", "CH-03", "Closing", "SCR-CHAPTER-01", "The last slide shows Ada and Elias under the shop, standing in a round room of cabinets. / The Atrium. And on the final case, a name Elliot knows: Voss."),
    ("STB-022", "CH-04", "Opening", "SCR-STORY-01", "The Atrium opens at dawn: a ring of empty cabinets under a glass dome. / Twenty places. Twenty stories. One empty pedestal at the centre."),
    ("STB-028", "CH-04", "Closing", "SCR-CHAPTER-01", "The pedestal is empty because the Voss story is not an object. It is what happens next. / Where will Elliot set the Regulator?"),
    ("STB-029", "CH-04", "Final Choice", "SCR-FINAL-01", "By the window: 'The shop will be a museum that still mends things.' / Over the workbench: 'The shop will be a workshop that never stops remembering.'"),
    ("STB-030", "CH-04", "Epilogue", "SCR-EPILOGUE-01", "At four o'clock, the Regulator chimes. The bell above the door rings. / Elias steps in out of the rain, carrying one last story. 'Where shall we put it?'"),
]

CHAPTER_OPENING = {"CH-01": "STB-001", "CH-02": "STB-008", "CH-03": "STB-015", "CH-04": "STB-022"}
CHAPTER_CLOSING = {"CH-01": "STB-007", "CH-02": "STB-014", "CH-03": "STB-021", "CH-04": "STB-028"}


def get_chapter(chapter_id: str) -> dict:
    return next(c for c in CHAPTERS if c["id"] == chapter_id)


def get_antique(antique_id: str) -> dict:
    return next(a for a in ANTIQUES if a["id"] == antique_id)


def item_id(antique_id: str, lane: str, tier: int) -> str:
    return f"ITM-{antique_id.replace('-', '')}-{lane}{tier}"


def items_for(antique: dict) -> list[dict]:
    """All gameplay item definitions for an antique, in stable order."""
    out: list[dict] = []
    for lane in antique["lanes"]:
        for i, name in enumerate(lane["names"], start=1):
            out.append({"id": item_id(antique["id"], lane["key"], i), "name": name, "lane": lane["key"],
                        "tier": i, "antique": antique["id"], "role": f"lane {lane['key']} tier {i}"})
    if antique["type"] == "linked":
        out.append({"id": f"ITM-{antique['id'].replace('-', '')}-U", "name": antique["u_name"],
                    "lane": "U", "tier": 0, "antique": antique["id"], "role": "open assembly"})
    elif antique["type"] == "legacy":
        for suffix, nm in (("U1", antique["u_name"]), ("U2", antique["u2_name"]),
                           ("S1", antique["s1_name"]), ("S2", antique["s2_name"])):
            out.append({"id": f"ITM-{antique['id'].replace('-', '')}-{suffix}", "name": nm,
                        "lane": suffix[0], "tier": 0, "antique": antique["id"],
                        "role": "open assembly" if suffix.startswith("U") else "legacy sub-antique"})
    final_name = antique["final_name"]
    out.append({"id": antique["final_item"], "name": final_name, "lane": "F", "tier": 4,
                "antique": antique["id"], "role": "restored antique"})
    return out


def drawer_sequence(antique: dict) -> list[str]:
    a, b = (item_id(antique["id"], "A", 1), item_id(antique["id"], "B", 1))
    t = THREAD["id"]
    if antique["type"] == "standard":
        return [a, b] * 5
    linked = [a, b, a, b, t, a, b, a, b, a, b]
    if antique["type"] == "linked":
        return linked
    if antique["type"] == "legacy":
        c, d = item_id(antique["id"], "C", 1), item_id(antique["id"], "D", 1)
        seq1 = [a, b, a, b, t, a, b, a, b, a, b]
        seq2 = [c, d, c, d, t, c, d, c, d, c, d]
        return seq1 + seq2
    raise ValueError(antique["type"])


def recipes(antique: dict) -> list[dict]:
    """Recipe list for one antique. Inputs are unordered; output is unique."""
    aid = antique["id"].replace("-", "")
    a2, a3 = item_id(antique["id"], "A", 2), item_id(antique["id"], "A", 3)
    b2, b3 = item_id(antique["id"], "B", 2), item_id(antique["id"], "B", 3)
    out = [
        {"inputs": [a1, a1], "output": a2} for a1 in [item_id(antique["id"], "A", 1)]
    ] + [
        {"inputs": [b1, b1], "output": b2} for b1 in [item_id(antique["id"], "B", 1)]
    ] + [
        {"inputs": [a2, a2], "output": a3},
        {"inputs": [b2, b2], "output": b3},
    ]
    if antique["type"] == "standard":
        out.append({"inputs": [a3, b3], "output": antique["final_item"]})
    elif antique["type"] == "linked":
        out.append({"inputs": [a3, b3], "output": f"ITM-{aid}-U"})
        out.append({"inputs": [f"ITM-{aid}-U", THREAD["id"]], "output": antique["final_item"]})
    elif antique["type"] == "legacy":
        c1, c2, c3 = (item_id(antique["id"], "C", i) for i in (1, 2, 3))
        d1, d2, d3 = (item_id(antique["id"], "D", i) for i in (1, 2, 3))
        out += [
            {"inputs": [c1, c1], "output": c2},
            {"inputs": [d1, d1], "output": d2},
            {"inputs": [c2, c2], "output": c3},
            {"inputs": [d2, d2], "output": d3},
            {"inputs": [a3, b3], "output": f"ITM-{aid}-U1"},
            {"inputs": [f"ITM-{aid}-U1", THREAD["id"]], "output": f"ITM-{aid}-S1"},
            {"inputs": [c3, d3], "output": f"ITM-{aid}-U2"},
            {"inputs": [f"ITM-{aid}-U2", THREAD["id"]], "output": f"ITM-{aid}-S2"},
            {"inputs": [f"ITM-{aid}-S1", f"ITM-{aid}-S2"], "output": antique["final_item"]},
        ]
    return out


def build_antiques_data() -> dict:
    """Full machine-readable data set written to data/antiques.json."""
    chapters = []
    for c in CHAPTERS:
        chapters.append({
            **c,
            "openingBeat": CHAPTER_OPENING[c["id"]],
            "closingBeat": CHAPTER_CLOSING[c["id"]],
            "antiques": [a["id"] for a in ANTIQUES if a["chapter"] == c["id"]],
        })
    antiques = []
    for a in ANTIQUES:
        antiques.append({
            "id": a["id"], "chapter": a["chapter"], "order": a["order"], "type": a["type"],
            "name": a["name"], "finalName": a["final_name"], "owner": a["owner"], "recipient": a["recipient"],
            "basePatina": a["base_patina"], "cleanTaps": a["clean_taps"], "memoryBeat": a["beat"],
            "finalItem": a["final_item"], "items": items_for(a), "drawerSequence": drawer_sequence(a),
            "recipes": recipes(a), "story": a["story"],
        })
    return {
        "schema": "antiques/1",
        "game": GAME_TITLE,
        "board": {"columns": 7, "rows": 9, "cells": 63},
        "thread": {"id": THREAD["id"], "name": THREAD["name"]},
        "chapters": chapters, "antiques": antiques,
    }


def canonical_plan(antique: dict) -> list[dict]:
    """Return a clean-tap canonical plan: tap, merge, ... deliver. Used as hint baseline."""
    seq = drawer_sequence(antique)[: antique["clean_taps"]]
    inv: dict[str, int] = {}
    plan: list[dict] = []
    recipe_by_pair: dict[tuple[str, str], dict] = {}
    for r in recipes(antique):
        key = tuple(sorted(r["inputs"]))
        recipe_by_pair[key] = r

    def try_merge() -> bool:
        # Priority: final/legacy combination first, then open assembly + thread, then same-lane pairs.
        priority = []
        for (x, y), r in recipe_by_pair.items():
            if inv.get(x, 0) >= 1 and inv.get(y, 0) >= 1 and (x != y or inv.get(x, 0) >= 2):
                out = r["output"]
                if out.endswith("-F") and "S1" not in out:
                    pr = 0
                elif out.endswith("-S1") or out.endswith("-S2"):
                    pr = 1
                elif out.endswith("-F"):
                    pr = 2
                elif out.endswith("-U") or out.endswith("-U1") or out.endswith("-U2"):
                    pr = 3
                else:
                    pr = 4
                priority.append((pr, x, y, out))
        if not priority:
            return False
        priority.sort(key=lambda t: (t[0], t[1], t[2]))
        _, x, y, out = priority[0]
        inv[x] -= 1
        inv[y] -= 1
        inv[out] = inv.get(out, 0) + 1
        plan.append({"action": "merge", "inputs": [x, y], "output": out})
        return True

    for item in seq:
        inv[item] = inv.get(item, 0) + 1
        plan.append({"action": "tap", "item": item})
        while try_merge():
            pass
    if antique["final_item"] not in inv:
        raise AssertionError(f"canonical plan did not complete {antique['id']}: {inv}")
    plan.append({"action": "deliver", "item": antique["final_item"]})
    return plan


if __name__ == "__main__":
    import json
    print(json.dumps(build_antiques_data(), indent=2, ensure_ascii=False)[:2000])


def split_story(text: str) -> list[str]:
    """Split an antique story into exactly two display lines."""
    if " / " in text:
        return text.split(" / ", 1)
    idx = text.find(". ")
    if idx == -1:
        idx = text.find(": ")
        if idx == -1:
            return [text, ""]
        return [text[: idx + 1], text[idx + 2 :]]
    return [text[: idx + 1], text[idx + 2 :]]


def all_story_beats() -> list[tuple]:
    rows = list(STORY_BEATS)
    for a in ANTIQUES:
        lines = split_story(a["story"])
        rows.append((a["beat"], a["chapter"], "Memory", "SCR-MEMORY-01", " / ".join(lines)))
    return sorted(rows, key=lambda r: r[0])
