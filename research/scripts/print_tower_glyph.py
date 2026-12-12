import sys
from pathlib import Path
sys.path.insert(0,'outputs/treasure_hunter_fr');from thg_lz import decompress
v,_=decompress(Path('work/roms/jp.sfc').read_bytes(),0x162fd9)
for tile in [0x87,0x97]:
 for y in range(8):
  row=[]
  for x in range(8):
   z=sum(((v[tile*32+(bit//2)*16+y*2+bit%2]>>(7-x))&1)<<bit for bit in range(4));row.append('##' if z else '  ')
  print(''.join(row))
