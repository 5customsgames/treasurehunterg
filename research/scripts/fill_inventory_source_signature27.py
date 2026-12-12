from pathlib import Path
import hashlib
p=Path('outputs/treasure_hunter_fr/thg_inventory_commands.py');s=p.read_text(encoding='utf-8').replace('PLACEHOLDER',hashlib.sha256(Path('work/roms/en.sfc').read_bytes()[0x16a63:0x16ac5]).hexdigest());p.write_text(s,encoding='utf-8')
