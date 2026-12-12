from pathlib import Path
import sys,struct,json
sys.path.insert(0,'outputs/treasure_hunter_fr');import thg_interface as u
from thg_lz import decompress,compress_optimal
b=bytearray(Path('work/diagnostics/alpha25_inplace_font_probe.sfc').read_bytes());r=Path('work/roms/en.sfc').read_bytes();meta=json.loads(Path('work/inventory_extended_font25.json').read_text(encoding='utf-8'));cols=meta['columns']
def source_codes(cs):return bytes((c//32)*16+0x40+(c%16)+1 for c in cs)
originals=[0x16a95,0x16a99,0x16a9d,0x16aa1,0x16aa5,0x16aa9,0x16aad,0x16ab1,0x16ab5,0x16ab9];cursor=0x17a60;pointers={}
for i,original in enumerate(originals):
 data=source_codes(cols[i])+b'\xff';assert r[cursor:cursor+len(data)]==b'\xff'*len(data);b[cursor:cursor+len(data)]=data;pointers[original]=0x8000+(cursor&32767);cursor+=len(data)
for off in range(0x16a63,0x16a95,2):
 old=0x10000+(struct.unpack_from('<H',r,off)[0]&32767)
 if old in pointers:struct.pack_into('<H',b,off,pointers[old])
# Discard has the same three-cell source width and retains its FF boundary.
b[0x16ac1:0x16ac5]=source_codes(cols[12][:3])+b'\xff'
m,_=decompress(b,u.MAP);m=bytearray(m)
for i,off in [(10,0x170),(11,0x1e4),(12,0x1f0)]:
 for y in (0,1):
  for n,c in enumerate(cols[i][:3]):struct.pack_into('<H',m,off+y*64+n*2,0x2200+c+y*16)
packed=compress_optimal(m);assert len(packed)<=u.MAP_CAPACITY;b[u.MAP:u.MAP+len(packed)]=packed
Path('work/diagnostics/alpha25_all_inventory_fr_probe.sfc').write_bytes(b);Path('work/inventory_pointer_probe25.json').write_text(json.dumps(dict(source_offsets=originals,new_pointers=pointers,table_pc=0x16a63,table_end=0x16a95,discard_pc=0x16ac1,static_refs=[0x170,0x1e4,0x1f0],map_compressed=len(packed)),indent=2),encoding='utf-8');print('Wrote13-word French inventory prototype; map',len(packed))
