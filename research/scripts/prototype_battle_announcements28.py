from pathlib import Path
import sys,json,hashlib,struct
sys.path.insert(0,'outputs/treasure_hunter_fr')
import thg_project as p
from thg_codec import Decoder,encode,french_font,special_tokens
base=Path('work/roms/en.sfc').read_bytes();rom=bytearray(Path('work/treasure_hunter_fr_alpha28_candidate.sfc').read_bytes());d=Decoder(base);cursor=0x3e0000;changes=[]
for start,text in [(0x277c0,'<F8:1E>Niveau de grille <F8:0401F30100>'),(0x27894,'<F8:1E>Éliminez tous les monstres !')]:
 source=d.decode(start);assert special_tokens(source['text'])==special_tokens(text);widths=p.encoded_widths(encode(text),base,french_font(base));assert len(widths)==1 and widths[0]<=192
 end=start+source['length']-1;raw=encode(text)+p.jump(end);assert rom[cursor:cursor+len(raw)]==b'\xff'*len(raw)
 rom[cursor:cursor+len(raw)]=raw;rom[start:end]=p.jump(cursor)+b'\x11'*(end-start-5);changes.append(dict(source=start,end=end,body=cursor,french=text,widths=widths));cursor=(cursor+len(raw)+15)&~15
rom[0x7fdc:0x7fe0]=bytes.fromhex('ffff0000');cs=sum(rom)&65535;struct.pack_into('<HH',rom,0x7fdc,cs^65535,cs)
Path('work/diagnostics/alpha28_announcements_probe.sfc').write_bytes(rom);Path('work/battle_announcements_probe28.json').write_text(json.dumps({'sha256':hashlib.sha256(rom).hexdigest(),'changes':changes,'limits':['Diagnostic fixed ROM allocation; integrate guarded fields and compiler allocator before release']},ensure_ascii=False,indent=2)+'\n',encoding='utf-8');print(changes)
