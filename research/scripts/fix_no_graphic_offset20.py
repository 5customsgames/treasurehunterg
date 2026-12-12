from pathlib import Path
p=Path('outputs/treasure_hunter_fr/thg_graphics.py');s=p.read_text(encoding='utf-8').replace("'G006.message', 0x1916", "'G006.message', 0x1918");p.write_text(s,encoding='utf-8')
