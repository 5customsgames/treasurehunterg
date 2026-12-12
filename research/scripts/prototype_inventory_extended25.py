from pathlib import Path
import sys,struct,json
sys.path.insert(0,'outputs/treasure_hunter_fr');import thg_interface as u
from thg_lz import decompress,compress_optimal
r=Path('work/treasure_hunter_fr_alpha24_candidate.sfc').read_bytes();b=bytearray(r);f,_=decompress(r,u.FONT);f=bytearray(f)+bytearray(4096)
words=['ÉQUIPER','RETIRER','ENFILER','ENLEVER','REVÊTIR','BOIRE','UTILISER','MANGER','RELÂCHER','OUVRIR','DONNER','LANCER','JETER'];groups=[]
for i,text in enumerate(words):
 cols=tuple(0x100+((i*4+c)//16)*32+(i*4+c)%16 for c in range(4));u.paint(f,text,cols,True);groups.append(cols)
packed=compress_optimal(f);print('extended font',len(f),'compressed',len(packed),'capacity',u.FONT_CAPACITY)
source0,n0=decompress(r,0x2f8020);new_font=0x2f8020+n0;capacity=0x2f941e-new_font;assert len(packed)<=capacity
print('Bounded repacking',hex(new_font),'capacity',capacity)
b[new_font:new_font+len(packed)]=packed;struct.pack_into('<H',b,0x2f8002,0x8000+(new_font&32767))
runs=[];start=None
for i in range(0x10000,0x18000):
 if r[i]==255:
  if start is None:start=i
 elif start is not None:
  if i-start>=8:runs.append((start,i-start))
  start=None
print('free runs',[(hex(a),n) for a,n in runs[-10:]])
addr=next(a+1 for a,n in runs if n>=8 and a>0x16ac5)
stream=bytes([0xc1,0xc2,0xc3,0xc4,255]);assert r[addr:addr+5]==b'\xff'*5;b[addr:addr+5]=stream;struct.pack_into('<H',b,0x16a65,0x8000+(addr&32767))
Path('work/diagnostics/alpha25_extended_font_probe.sfc').write_bytes(b);Path('work/inventory_extended_font25.json').write_text(json.dumps(dict(words=words,columns=groups,font_hex=bytes(f).hex(),packed_bytes=len(packed),probe_stream_pc=addr),ensure_ascii=False),encoding='utf-8');print('Wrote probe stream',hex(addr))
