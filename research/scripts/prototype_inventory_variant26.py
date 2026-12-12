from pathlib import Path
import sys,struct,json
sys.path.insert(0,'outputs/treasure_hunter_fr');import thg_interface as u
from thg_lz import decompress,compress_optimal
r=Path('work/treasure_hunter_fr_alpha24_candidate.sfc').read_bytes();b=bytearray(r);f,_=decompress(r,u.FONT);f=bytearray(f);m,_=decompress(r,u.MAP);m=bytearray(m)
words=['ÉQUIPER','RETIRER','ENFILER','ENLEVER','REVÊTIR','BOIRE','UTILISER','MANGER','RELÂCHER','OUVRIR','DONNER','LANCER','JETER'];pool=[p+c for p in (0x40,0x60,0x80,0xa0) for c in range(16) if p+c>=0x44];groups=[tuple(pool[i*4:i*4+4]) for i in range(len(words))]
assert len(set(sum((list(g) for g in groups),[])))==52
for text,cols in zip(words,groups):u.paint(f,text,cols,True)
fpacked=compress_optimal(f);assert len(fpacked)<=u.FONT_CAPACITY;b[u.FONT:u.FONT+len(fpacked)]=fpacked
source_offsets=list(range(0x16a95,0x16abd,4));cursor=0x179b8;pointers={}
def codes(cols):return bytes((c//32)*16+0x40+c%16+1 for c in cols)
for off,cols in zip(source_offsets,groups):
 data=codes(cols)+b'\xff';assert r[cursor:cursor+len(data)]==b'\xff'*len(data);b[cursor:cursor+len(data)]=data;pointers[off]=0x8000+(cursor&32767);cursor+=len(data)
for off in range(0x16a63,0x16a95,2):
 old=0x10000+(struct.unpack_from('<H',r,off)[0]&32767)
 if old in pointers:struct.pack_into('<H',b,off,pointers[old])
b[0x16ac1:0x16ac5]=codes(groups[12][:3])+b'\xff'
for i,offset in [(10,0x170),(11,0x1e4),(12,0x1f0)]:
 for y in (0,1):
  for n,tile in enumerate(groups[i][:3]):struct.pack_into('<H',m,offset+y*64+n*2,0x2200+tile+y*16)
mpacked=compress_optimal(m);assert len(mpacked)<=u.MAP_CAPACITY;b[u.MAP:u.MAP+len(mpacked)]=mpacked
Path('work/diagnostics/alpha26_inventory_variant_all.sfc').write_bytes(b);Path('work/inventory_variant_all26.json').write_text(json.dumps(dict(words=words,columns=groups,font_hex=bytes(f).hex(),font_compressed=len(fpacked),map_compressed=len(mpacked),limitations=['Diagnostic globally substituted inventory font only.','Settings glyphs in44..A7 are temporarily borrowed; context switching and restoration are not implemented.','No product/editor changes yet; alpha24 remains the release.']),ensure_ascii=False,indent=2),encoding='utf-8');print('Wrote13-word4096-byte variant; compressed',len(fpacked))
