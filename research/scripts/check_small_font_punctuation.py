import sys
from pathlib import Path
sys.path.insert(0,'outputs/treasure_hunter_fr');from thg_lz import decompress
v,_=decompress(Path('work/roms/en.sfc').read_bytes(),0x162fd9)
for i in range(0x90,0xa0):print(hex(i),any(v[i*32:(i+1)*32]),v[i*32:(i+1)*32].hex())
