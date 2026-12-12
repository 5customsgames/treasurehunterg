import sys
from pathlib import Path
sys.path.insert(0,'outputs/treasure_hunter_fr');from thg_lz import decompress
r=Path('work/roms/en.sfc').read_bytes();v=Path('work/emulation/alpha25_first_battle/snesVideoRam.bin').read_bytes()
for off in [0x2fa1e3,0x2f89be,0x2f941e]:
 d,n=decompress(r,off);print(hex(off),'decoded',len(d),'foundraw',hex(v.find(d)))
 for base in [0xc000,0xd000,0xe000,0xf000]:
  print(hex(base),sum(a!=b for a,b in zip(v[base:base+len(d)],d)))
