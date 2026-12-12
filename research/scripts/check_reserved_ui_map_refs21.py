import sys,struct
from pathlib import Path
sys.path.insert(0,'outputs/treasure_hunter_fr');from thg_lz import decompress
m,_=decompress(Path('work/roms/en.sfc').read_bytes(),0x2f9bb2)
for t in [0x222,0x227,0x22b,0x232,0x237,0x23b]:print(hex(t),sum((v&1023)==t for v in struct.unpack('<2040H',m)))
