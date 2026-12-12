from pathlib import Path
import sys,struct,json,hashlib
sys.path.insert(0,'outputs/treasure_hunter_fr');import thg_interface as u
from thg_lz import decompress,compress_optimal
source=Path('work/roms/en.sfc').read_bytes();out=bytearray(Path('work/treasure_hunter_fr_alpha22_candidate.sfc').read_bytes());font,_=decompress(out,u.FONT);font=bytearray(font);tilemap,_=decompress(out,u.MAP);tilemap=bytearray(tilemap)
u.PATTERNS['M']=('101','111','111','101','101','101','101')
def tight(text):
 points=set();cursor=0
 for ch in text:
  if ch==' ':cursor+=3;continue
  w,p=u.glyph(ch);points.update((cursor+x,y) for x,y in p);cursor+=w+1
 return cursor,points
u.layout=tight
fields=[('CURSEUR',(0xc0,0xc1,0xc2,0x4f)),('COMBAT',(0xcd,0xce,0xcf)),('MENU',(0xa4,0xa5,0xa6)),('DÉBUT',(0x4c,0x4d,0x4e)),('MÉMOIRE',(0xa0,0xa1,0xa2,0xa3)),('TOUCHES',(0x44,0x45,0x46,0x47)),('BASE',(0x8b,0x8c,0x8d)),('PERSO',(0x6d,0x6e,0x6f)),('SON',(0xab,0xac,0xad)),('STÉRÉO',(0x60,0x61,0x62,0x63)),('MONO',(0x65,0x66,0x67))]
for text,cols in fields:
 width,points=tight(text);assert width<=len(cols)*8,(text,width);u.paint(font,text,cols);print(text,width)
# Preserve old map references to the original blank4F tile by using the existing blank64.
for off in range(0,len(tilemap)-1,2):
 word=struct.unpack_from('<H',tilemap,off)[0]
 if word&1023 in (0x24f,0x25f):struct.pack_into('<H',tilemap,off,(word&~1023)+(0x264 if word&1023==0x24f else 0x274))
for addr,data,cap in [(u.FONT,font,u.FONT_CAPACITY),(u.MAP,tilemap,u.MAP_CAPACITY)]:
 packed=compress_optimal(data);print(hex(addr),len(packed),cap);assert len(packed)<=cap;out[addr:addr+len(packed)]=packed
first=bytes.fromhex('a1a2a370aeafb011116d6e6f11119192939400');second=bytes.fromhex('a1a2a37095969711116d6e6f11119192939400');stream=first+second+source[0x1d417:0x1d43c]
assert out[0x1d700:0x1d700+len(stream)]==b'\xff'*len(stream)
assert out[0x155d8:0x155e2]==bytes.fromhex('a9f58dd718a9d38dd818')
out[0x1d700:0x1d700+len(stream)]=stream;out[0x155d9]=0;out[0x155de]=0xd7
Path('work/diagnostics/alpha23_config_fr_probe.sfc').write_bytes(out)
Path('work/config_fr_prototype23.json').write_text(json.dumps(dict(fields=fields,source_stream_pc=0x1d3f5,new_stream_pc=0x1d700,stream_hex=stream.hex(),limitations=['Diagnostic only: reserve tile4F requires complete graphical-stream reference audit before production.','DÉBUT and MÉMOIRE follow original Japanese cursor behavior; SHOW in English means remember.']),ensure_ascii=False,indent=2),encoding='utf-8')
