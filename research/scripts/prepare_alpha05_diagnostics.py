import json,sys
from pathlib import Path
sys.path.insert(0,str(Path('outputs/treasure_hunter_fr').resolve()))
import thg_project as p
rows={r['id']:r for r in json.loads(Path('outputs/treasure_hunter_fr/projet_fr.json').read_text(encoding='utf-8'))['entries']}
for name,ident in [('alpha05_new_dialog','D0A84F9'),('alpha05_two_names','D0A5255')]:
 rom=bytearray(Path('work/treasure_hunter_fr_alpha05.sfc').read_bytes());rom[0xa1bc3:0xa1bc8]=p.jump(rows[ident]['offset']);Path('work/diagnostics',name+'.sfc').write_bytes(rom)
