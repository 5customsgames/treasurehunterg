import sys
from pathlib import Path
sys.path.insert(0,str(Path('outputs/treasure_hunter_fr').resolve()))
import thg_codec as c,thg_project as p
rom=bytearray(Path('work/treasure_hunter_fr_alpha09.sfc').read_bytes());at=0x3f1000;body=c.encode('Trouvé : ')+bytes.fromhex('f81661')+c.encode('\nUn fruit pour gagner en force.');assert rom[at:at+len(body)+5]==b'\xff'*(len(body)+5);rom[at:at+len(body)+5]=body+p.jump(0xa1bdd);rom[0xa1bc3:0xa1bc8]=p.jump(at);Path('work/diagnostics/alpha09_fruit_nested.sfc').write_bytes(rom)
