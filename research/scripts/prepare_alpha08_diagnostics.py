import json,sys
from pathlib import Path
sys.path.insert(0,str(Path('outputs/treasure_hunter_fr').resolve()))
import thg_project as p
rows={x['id']:x for x in json.loads(Path('outputs/treasure_hunter_fr/projet_fr.json').read_text(encoding='utf-8'))['entries']}
for name,ident in [('alpha08_trap_dialog','D0AE81F'),('alpha08_hel_dialog','D0B2557'),('alpha08_mio_dialog','D0B4CDC')]:
 rom=bytearray(Path('work/treasure_hunter_fr_alpha08.sfc').read_bytes());rom[0xa1bc3:0xa1bc8]=p.jump(rows[ident]['offset']);Path('work/diagnostics',name+'.sfc').write_bytes(rom)
