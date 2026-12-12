from pathlib import Path
import sys
sys.path.insert(0,'outputs/treasure_hunter_fr');from thg_lz import decompress
r=Path('work/roms/en.sfc').read_bytes();f,_=decompress(r,0x2f8020);v=Path('work/emulation/alpha27_compiled_battle_frog_fixed/snesVideoRam.bin').read_bytes()
for tile in [0xa1,0xa7,0xa9,0xe9]:
 a=f[tile*16:(tile+1)*16];b=v[0xd000+tile*16:0xd000+(tile+1)*16];print(hex(tile),'rawdiff',sum(x!=y for x,y in zip(a,b)))
for off in range(0x1035c,0x103c0,16):print(hex(off),r[off:off+16].hex(' '))
