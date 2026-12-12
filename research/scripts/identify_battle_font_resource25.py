from pathlib import Path
import sys
sys.path.insert(0,'outputs/treasure_hunter_fr');from thg_lz import decompress
r=Path('work/roms/en.sfc').read_bytes();v=Path('work/emulation/alpha25_first_battle/snesVideoRam.bin').read_bytes()
for off in [0x2f89be,0x2fa1e3]:
 f,_=decompress(r,off);c=bytes(x|(~f[i+1]&255) if i%2==0 else x for i,x in enumerate(f));print(hex(off),'conv diffs E000',sum(a!=b for a,b in zip(v[0xe000:0xf000],c)))
 for base in [0x0000,0x1000,0x2000,0x3000,0x4000,0x5000,0x6000,0x7000,0x8000,0x9000,0xa000,0xb000,0xc000,0xd000,0xe000,0xf000]:
  if v[base:base+4096]==c:print('EXACT',hex(base))
