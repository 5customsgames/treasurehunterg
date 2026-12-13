from pathlib import Path
import sys,json,hashlib,struct
sys.path.insert(0,'outputs/treasure_hunter_fr')
import thg_interface as u
from thg_lz import decompress,compress_optimal
source=Path('work/roms/en.sfc').read_bytes();base=Path('work/treasure_hunter_fr_alpha29_candidate.sfc').read_bytes();rom=bytearray(base);font=bytearray(decompress(base,u.FONT)[0]);tilemap=bytearray(decompress(base,u.MAP)[0]);sf=decompress(source,u.FONT)[0];original=bytes(font)
for tile in [0x09,0x0c]:assert not any(font[tile*16:(tile+1)*16]+font[(tile+16)*16:(tile+17)*16])
fields=[('ALLIES','なかま','ALLIÉS',(0xc3,0xc4,0xc5),0x244),('STATS','しらべる','EXAMINER',(0x0c,0xc7,0xc8,0x09),0x2c4),('END TURN','おわり','FIN TOUR',(0xc9,0xca,0xcb,0xcc),0x344)]
for en,jp,fr,columns,at in fields:
 width,_=u.layout(fr,True);assert width<=len(columns)*8
 u.paint(font,fr,columns,True)
 for y in [0,1]:
  for n,tile in enumerate(columns):struct.pack_into('<H',tilemap,at+y*64+n*2,0x2200+tile+y*16)
assert font[0xc6*16:0xc7*16]==original[0xc6*16:0xc7*16] and font[0xd6*16:0xd7*16]==original[0xd6*16:0xd7*16]
assert tilemap[0xfb6:0xfb8]==decompress(base,u.MAP)[0][0xfb6:0xfb8]
a=compress_optimal(font);b=compress_optimal(tilemap);assert len(a)<=u.FONT_CAPACITY and len(b)<=u.MAP_CAPACITY,(len(a),len(b))
rom[u.FONT:u.FONT+u.FONT_CAPACITY]=a+b'\xff'*(u.FONT_CAPACITY-len(a));rom[u.MAP:u.MAP+u.MAP_CAPACITY]=b+b'\xff'*(u.MAP_CAPACITY-len(b))
rom[0x7fdc:0x7fe0]=bytes.fromhex('ffff0000');cs=sum(rom)&65535;struct.pack_into('<HH',rom,0x7fdc,cs^65535,cs)
Path('work/diagnostics/alpha30_battle_commands.sfc').write_bytes(rom)
Path('work/battle_commands_probe30.json').write_text(json.dumps({'sha256':hashlib.sha256(rom).hexdigest(),'fields':[{'english':en,'japanese':jp,'french':fr,'columns':cols,'map_offset':at,'width':u.layout(fr,True)[0]} for en,jp,fr,cols,at in fields],'font_compressed':len(a),'map_compressed':len(b),'preserved_opaque_map_word':0xfb6,'limits':['Prototype patches normal font only; inventory variant pages still belong to alpha29','Blank cells09/0C have no source static-map refs; dynamic consumers still need context tests','All other uses of original C6 glyph are preserved']},ensure_ascii=False,indent=2)+'\n',encoding='utf-8');print('Font',len(a),'map',len(b))
