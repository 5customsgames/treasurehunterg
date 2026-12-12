import json,sys
from pathlib import Path
sys.path.insert(0,str(Path('outputs/treasure_hunter_fr').resolve()))
import thg_codec as c,thg_project as p
rom=Path('work/treasure_hunter_fr_alpha04.sfc').read_bytes();project=json.loads(Path('outputs/treasure_hunter_fr/projet_fr.json').read_text(encoding='utf-8'));assets={r['id']:r for r in project['assets']}
for name,body in [('battle_ten',c.encode('Adversaire : ')+bytes.fromhex('f81066')+c.encode('\nDix lettres, sans coupure.')),('battle_accent',c.encode('Adversaire : ')+bytes.fromhex('f8106b')+c.encode('\nNom avec accent initial.'))]:
 out=bytearray(rom);at=0x3f1000;assert out[at:at+len(body)+5]==b'\xff'*(len(body)+5)
 out[at:at+len(body)+5]=body+p.jump(0xa1bdd);out[0xa1bc3:0xa1bc8]=p.jump(at)
 Path('work/diagnostics',name+'.sfc').write_bytes(out)
out=bytearray(rom);out[0xa1bc3:0xa1bc8]=p.jump(assets['M015.message']['offset']);Path('work/diagnostics/menu_dynamic.sfc').write_bytes(out)
