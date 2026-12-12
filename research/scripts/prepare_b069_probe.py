import sys,json,struct
from pathlib import Path
sys.path.insert(0,'outputs/treasure_hunter_fr');import thg_codec as c,thg_project as p
r=bytearray(Path('work/treasure_hunter_fr_alpha18_candidate.sfc').read_bytes());v=json.loads(Path('outputs/treasure_hunter_fr/projet_fr.json').read_text(encoding='utf-8'));e=next(e for e in v['assets'] if e['id']=='B069.name');at=0x167f00;name=c.encode('J. <F8:0C00>')+b'\xff';assert r[at:at+len(name)]==b'\xff'*len(name);r[at:at+len(name)]=name;struct.pack_into('<H',r,e['pointer_offset'],0xff00)
at=0x3f1000;body=c.encode('Ennemi : <F8:104E>.');assert r[at:at+len(body)+5]==b'\xff'*(len(body)+5);r[at:at+len(body)+5]=body+p.jump(0xa1bdd);r[0xa1bc3:0xa1bc8]=p.jump(at);Path('work/diagnostics/alpha19_b069_probe.sfc').write_bytes(r)
