import sys,struct
sys.path.insert(0,'outputs/treasure_hunter_fr');from thg_lz import decompress
from pathlib import Path
r=Path('work/roms/en.sfc').read_bytes();patterns=[bytes.fromhex('ae02e9020002a402cb02ee02cb02'),bytes.fromhex('be02f9020002b402db02fe02db02')]
for p in patterns:
 print('raw',hex(r.find(p)))
 for off in [0x25ec28,0x2f8020,0x2f89be,0x162fd9,0x16363e,0x242c7d,0x25e449]:
  v,n=decompress(r,off);k=v.find(p)
  if k>=0:print(hex(off),hex(k))
