from pathlib import Path
import sys,struct
sys.path.insert(0,'outputs/treasure_hunter_fr');from thg_lz import decompress
r=Path('work/roms/en.sfc').read_bytes();m,_=decompress(r,0x2f9bb2)
for target in [0x22e,0x248,0x269,0x28e,0x2ae]:
 hits=[hex(i) for i in range(0,len(m)-1,2) if struct.unpack_from('<H',m,i)[0]&1023==target];print(hex(target),hits)
