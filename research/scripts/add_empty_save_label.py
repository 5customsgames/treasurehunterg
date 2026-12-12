from pathlib import Path
p=Path('outputs/treasure_hunter_fr/thg_graphics.py');s=p.read_text(encoding='utf-8');s=s.replace("    ('G002.message', 0x18E6, 11, 0x0193, 'Now Saving!', 'Sauvegarde en cours', True),", "    ('G002.message', 0x18E6, 11, 0x0193, 'Now Saving!', 'Sauvegarde en cours', True),\n    ('G003.message', 0x0EDA, 7, 0x0200, 'No Data', 'Emplacement de sauvegarde vide', True),")
s=s.replace("    if ch == '!':\n        return 0x229B", "    flags = 0 if blank == 0x0200 else 0x2000\n    if ch == '!':\n        return flags + 0x029B").replace("return 0x229A", "return flags + 0x029A").replace("return 0x22B0 +", "return flags + 0x02B0 +")
p.write_text(s,encoding='utf-8')
