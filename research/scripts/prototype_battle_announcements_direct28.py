from pathlib import Path
import sys,json,hashlib,struct
sys.path.insert(0,'outputs/treasure_hunter_fr')
import thg_project as p
from thg_codec import Decoder,encode,french_font,special_tokens
base=Path('work/roms/en.sfc').read_bytes();rom=bytearray(Path('work/treasure_hunter_fr_alpha28_candidate.sfc').read_bytes());d=Decoder(base);cursor=0x27900;changes=[]
for start,text,operands in [(0x277c0,'<F8:1E>Niveau de grille  <F8:0401F30100>',(0x2778d,0x27792)),(0x27894,'<F8:1E>Éliminez tous les monstres !',(0x277a8,0x277ad))]:
 source=d.decode(start);assert special_tokens(source['text'])==special_tokens(text);widths=p.encoded_widths(encode(text),base,french_font(base));assert len(widths)==1 and widths[0]<=192
 raw=encode(text)+b'\xff';assert base[cursor:cursor+len(raw)]==rom[cursor:cursor+len(raw)]==b'\xff'*len(raw)
 rom[cursor:cursor+len(raw)]=raw;target=p.pc_to_cpu(cursor);assert target>>16==0x84
 assert base[operands[0]]==(p.pc_to_cpu(start)&255) and base[operands[1]]==(p.pc_to_cpu(start)>>8&255)
 rom[operands[0]]=target&255;rom[operands[1]]=target>>8&255;changes.append(dict(source=start,body=cursor,operands=operands,french=text,widths=widths));cursor=(cursor+len(raw)+15)&~15
rom[0x7fdc:0x7fe0]=bytes.fromhex('ffff0000');cs=sum(rom)&65535;struct.pack_into('<HH',rom,0x7fdc,cs^65535,cs)
Path('work/diagnostics/alpha28_announcements_direct.sfc').write_bytes(rom);Path('work/battle_announcements_direct28.json').write_text(json.dumps({'sha256':hashlib.sha256(rom).hexdigest(),'changes':changes,'limits':['Diagnostic fixed ROM allocation; integrate guarded fields and bank84 allocator before release']},ensure_ascii=False,indent=2)+'\n',encoding='utf-8');print(changes)
