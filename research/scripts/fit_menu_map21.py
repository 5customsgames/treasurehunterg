import sys,struct,itertools
from pathlib import Path
sys.path.insert(0,'outputs/treasure_hunter_fr');from thg_lz import decompress,compress_optimal
source,n=decompress(Path('work/roms/en.sfc').read_bytes(),0x2f9bb2);base=bytearray(source)
for off in [0x144,0x444]:
 for y in [0,1]:struct.pack_into('<H',base,off+y*64+4,0x2222+y*16)
results=[]
for cols in itertools.permutations([0x27,0x2b,0x2c,0x2d]):
 data=bytearray(base)
 for y in [0,1]:
  for i,col in enumerate(cols):struct.pack_into('<H',data,0x5c4+y*64+i*2,0x2200+col+y*16)
 size=len(compress_optimal(data));results.append((size,cols))
print('best',sorted(results)[:6],'capacity',n)
